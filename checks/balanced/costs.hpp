// Directed certificates for both local inequalities in damping/joint-cost.md.
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <memory>
#include <stdexcept>
#include <string>

namespace costs {
using I = std::int64_t;
using Params = std::array<I,5>;
using Kernel = std::array<I,10>;
using H = std::array<I,5>;
using Fields = std::array<I,219>;
struct Result {
    bool ok = false;
    I nodes = 0, steps = 0, surplus = 0;
    std::string reason;
    double excess = 0;
    std::array<double,5> f{};
    std::array<int,10> representative{};
};

namespace detail {
using W = __int128;
constexpr int bits = 54;
constexpr I Q = I(1) << bits, U = 1000000, V = 10000000000LL;
constexpr I Kden = 1200000, Pden = Kden*5/2;
constexpr int N = 5, E = 10, choices = 24;
using Sites = std::array<double, N>;

[[noreturn]] inline void reject(const std::string& message) {
    throw std::runtime_error(message);
}
inline void checkRange(I x, I limit, const char* field) {
    if (x < -limit || x > limit) reject(field);
}
inline I up(W n, I d) { // d > 0, signed division toward zero.
    return I(n <= 0 ? n / d : (n + d - 1) / d);
}
inline I mulDown(I x, I y) { return I((W(x)*y) >> bits); } // nonnegative only
inline I mulUp(I x, I y) { return I((W(x)*y + Q - 1) >> bits); }

struct Bounds { I lo, hi; };
struct Arithmetic {
    std::array<Bounds,257> table;
    Bounds ln2;
    Arithmetic() {
        for (int j = 0; j <= 256; ++j) {
            // ln(1+j/256) = 2 atanh(j/(512+j)).
            I l = Q*j/(512+j), h = up(Q*j,512+j);
            I ll = mulDown(l,l), hh = mulUp(h,h), a = 0, b = 0;
            for (int m = 1; m <= 31; m += 2) {
                a += l/m;
                b += up(h,m);
                l = mulDown(l,ll);
                h = mulUp(h,hh);
            }
            table[j] = {2*a,2*b+1};
        }
        ln2 = table[256];
    }
    Bounds logQ(I n) const { // ln(n/Q), 1 <= n <= 5Q
        int e = 63 - __builtin_clzll(static_cast<unsigned long long>(n));
        int top = std::max(bits,e);
        I m = n << (top-e), base = (m >> (top-8)) << (top-8);
        auto v = table[(base >> (top-8))-256];
        I l = I(W(m-base)*Q/(m+base)), h = l+1;
        I ll = mulDown(l,l), hh = mulUp(h,h);
        I l3 = mulDown(ll,l), h3 = mulUp(hh,h);
        I l5 = mulDown(ll,l3), h5 = mulUp(hh,h3);
        int k = e-bits;
        return {k*(k<0 ? ln2.hi : ln2.lo) + v.lo + 2*(l+l3/3+l5/5),
                k*(k<0 ? ln2.lo : ln2.hi) + v.hi + 2*(h+(h3+2)/3+(h5+4)/5)+1};
    }
    I negLog(I n) const { return -logQ(n).lo; }
    I decay(I difference, I alpha) const { // exp(-difference * U / (alpha * Q))
        W n = W(difference)*U;
        if (n >= W(bits)*ln2.hi*alpha) return 1;
        I u = I(n/alpha);
        int k = int(u / ln2.hi);
        I r = u - k*ln2.hi, s = Q;
        for (int j = 16; j; --j) {
            if (j%2 == 0) s = Q - (mulUp(r,s)+j-1)/j;
            else s = Q - mulDown(r,s)/j;
        }
        return (s + (I(1)<<k) - 1) >> k;
    }
    // Upper bound on scale * ln(sum exp(x_i/scale)).
    I lse(const I* x, int count, I scale) const {
        I largest = *std::max_element(x,x+count);
        if (count==1) return largest;
        I sum = 0;
        for (int i=0; i<count; ++i) sum += decay(largest-x[i],scale);
        return largest + up(W(scale)*logQ(sum).hi,U);
    }
    // Bounds on (1-exp(-u))/u, u=n/d in (0,ln 2).
    static I ratio(I n, I d, bool upper) {
        I u = upper ? I(W(n)*Q/d) : up(W(n)*Q,d);
        I s = Q;
        for (int j = upper ? 17 : 16; j>=2; --j) {
            if ((j%2 == 1) == upper) s = Q - (mulUp(u,s)+j-1)/j;
            else s = Q - mulDown(u,s)/j;
        }
        return s;
    }
    I penalty(I a, I t, I eta) const { // a,t in units 1/V
        if (t==0) return 0;
        I d = eta*(V/U);
        I logRatio = logQ(a).hi - logQ(a-t).lo
                   + logQ(ratio(a,d,true)).hi - logQ(ratio(a-t,d,false)).lo;
        return up(W(eta)*logRatio,U);
    }
    // Add gamma * p_b * exp(value/gamma) in units 1/(Q U Pden).
    // Exceeding either cap always fails the row.
    bool addTerm(W& sum, I k, I gamma, I value) const {
        if (!k) return true;
        W factor = W(k)*gamma, x;
        if (value<=0) x = decay(-value,gamma);
        else {
            W num = W(value)*U;
            if (num > W(60)*ln2.lo*gamma) return false;
            I y = up(num,gamma);
            I j = up(y,ln2.lo);
            x = W(decay(j*ln2.lo-y,U)) << j;
        }
        constexpr W limit = W(240)*Q*U*Pden;
        if (x > (limit-sum)/factor) return false;
        sum += x*factor;
        return true;
    }
};

struct Parameters {
    I eps, lambda, gamma, eta, a, alpha, ell;
    Kernel kernel;
    H h;
    Parameters(const Params& p, const Kernel& k, I l, const H& bias, const Arithmetic& ar)
        : eps(p[0]), lambda(p[1]), gamma(p[2]), eta(p[3]), a(p[4]),
          ell(l), kernel(k), h(bias) {
        if (eps<=0 || eps>U || lambda<=0 || lambda>=U || gamma<=0 || gamma>U ||
            eta<0 || eta>U || a<0 || (a && W(a)*Q >= W(eta)*ar.ln2.lo))
            reject("parameter outside supported range");
        alpha=U-lambda;
        checkRange(ell,V,"target out of range");
        I total=0;
        for (I z : h) {
            checkRange(z,V,"site correction out of range");
            total += z;
        }
        if (total) reject("site correction is not centered");
        I sums[N]{};
        int b=0;
        for (int i=0; i<N; ++i) for (int j=i+1; j<N; ++j) {
            I n = kernel[b++];
            if (n<0 || n>Kden) reject("invalid edge mass");
            sums[i] += n;
            sums[j] += n;
        }
        for (I n : sums) if (n!=Kden) reject("invalid kernel row sum");
    }
};

struct Pair { I x, y; int code; };
struct Edge {
    int i, j, count = 0;
    I k;
    std::array<Pair,choices> pairs;
};
struct Row {
    std::array<Edge,E> edges;
    H beta{};
    Kernel shifts{};
    int oversized = -1;
    Row(const Fields& w, const Parameters& p, const Arithmetic& ar) {
        for (int i=0; i<5; ++i) checkRange(w[i],100*V,"v out of range");
        for (int i=5; i<165; ++i) checkRange(w[i],80*V,"c out of range");
        for (int i=165; i<215; ++i) checkRange(w[i],20*V,"z out of range");
        I a = p.a*(V/U), t = w[215];
        if (t<0 || (a ? t>=a : t!=0)) reject("t out of range");
        for (int i=216; i<219; ++i)
            if (w[i]<0 || w[i]>a) reject("k out of range");

        I inc[N][N]{}, cost[N][N][16]{};
        I extra = up(W(p.a)*Q,U), reduced = up(W(p.a)*Q-W(p.eta)*ar.ln2.lo,U);
        int b = 0, raw = 5, lk = 216;
        for (int i=0; i<N; ++i) for (int j=i+1; j<N; ++j) {
            auto& edge = edges[b];
            edge.i = i;
            edge.j = j;
            edge.k = p.kernel[b++];
            if (i>=2) inc[i][j] = inc[j][i] = w[lk++];
            I increment = up(W(inc[i][j])*Q,V);
            for (int r = 1; r < 16; ++r) if (((r>>i) ^ (r>>j)) & 1) {
                cost[i][j][r] = w[raw++];
                cost[j][i][r] = w[raw++];
                I x = up(W(cost[i][j][r])*Q,V), y = up(W(cost[j][i][r])*Q,V);
                edge.pairs[edge.count++] = {x + increment,y + increment,3*r};
                if (i>=2 && a) {
                    edge.pairs[edge.count++] = {x + extra,y + reduced,3*r+1};
                    edge.pairs[edge.count++] = {x + reduced,y + extra,3*r+2};
                }
            }
            if (edge.count != (i>=2 && a ? 24 : 8)) reject("wrong edge enumeration");
            std::sort(edge.pairs.begin(),edge.pairs.begin()+edge.count,
                      [](Pair x, Pair y) { return x.x != y.x ? x.x > y.x : x.y > y.y; });
        }
        if (raw != 165 || lk != 219 || b != E) reject("invalid field count");

        // Enforce (1) for every second edge, even one with p_b=0.
        for (b=0; b<E; ++b) {
            int i=edges[b].i, j=edges[b].j;
            shifts[b]=-101*Q;
            for (int r=1; r<16; ++r) if (((r>>i) ^ (r>>j)) & 1) {
                I xs[2][N], scores[2];
                int counts[2]{};
                for (int x=0; x<N; ++x) {
                    int side=(r>>x)&1;
                    int e=side==((r>>i)&1) ? j : i;
                    I rawSum = cost[x][e][r] + w[165+E*x+b];
                    xs[side][counts[side]++] = up(-W(rawSum)*Q,V);
                }
                for (int d=0; d<2; ++d) scores[d]=ar.lse(xs[d],counts[d],U+p.eps);
                shifts[b]=std::max(shifts[b],ar.lse(scores,2,p.lambda));
            }
        }
        I penalty = ar.penalty(a,t,p.eta);
        I credit = I(W(5)*p.eps*ar.logQ(3*Q).lo/(6*U));
        for (int x=0; x<N; ++x) {
            W sum=0;
            I high=0;
            for (b=0; b<E; ++b) {
                const auto& edge=edges[b];
                int i=edge.i, j=edge.j;
                if (x>=2 && i<2 && j==x) high+=edge.k;
                I d=0;
                if (i>=2) {
                    if (x<2) d=t;
                    else if (x==i || x==j) d=inc[i][j];
                    else d=std::min(inc[x][i],inc[x][j]);
                }
                I adjusted = up(W(w[165+E*x+b]-d)*Q,V)+shifts[b];
                if (!ar.addTerm(sum,edge.k,p.gamma,adjusted)) {
                    oversized=x;
                    return;
                }
            }
            I rawBudget=w[x]-10*(p.ell+p.h[x])+p.gamma*(V/U);
            beta[x]=-up(-W(rawBudget)*Q,V) + credit - up(sum,Pden*U)
                   - up(W(high)*penalty,Kden);
        }
    }
};

// Proposal machinery. Each group is an interval in the sorted choices.
// Its full coefficient list is retained even if the search drops a point.
struct Point { I a, b; };
struct Vertex { double high, low, y, z, p, q; };
struct Proposal {
    double y, z, p, q;
    int split = -1;
};
struct Group {
    int begin, end, nh = 0;
    I mx, my;
    std::array<Point,choices> coeff;
    std::array<int,choices> hull;
    std::array<int,choices> cuts;
    std::array<Vertex,choices> vertices;

    Group(const Edge& edge, int l, int r, const Parameters& par, const Arithmetic& ar)
        : begin(l), end(r), mx(edge.pairs[l].x), my(edge.pairs[l].y) {
        for (int u=l; u<r; ++u) {
            mx = std::max(mx,edge.pairs[u].x);
            my = std::max(my,edge.pairs[u].y);
        }
        for (int u=l; u<r; ++u) {
            auto p = edge.pairs[u];
            coeff[u] = {ar.decay(mx-p.x,par.alpha),ar.decay(my-p.y,par.alpha)};
            auto c = coeff[u];
            if (nh && c.b <= coeff[hull[nh-1]].b) continue;
            // Do not require rounded upper exponentials to be monotone.
            while (nh && c.a >= coeff[hull[nh-1]].a) --nh;
            while (nh >= 2) {
                auto a = coeff[hull[nh-2]], b = coeff[hull[nh-1]];
                W area = W(b.a-a.a)*(c.b-b.b) - W(c.a-b.a)*(b.b-a.b);
                if (area > 0) break;
                --nh;
            }
            hull[nh++] = u;
        }
        for (int k=0; k+1<nh; ++k) {
            auto a = coeff[hull[k]], b = coeff[hull[k+1]];
            W det = W(a.a)*b.b-W(a.b)*b.a;
            if (det <= 0) reject("invalid proposal hull");
            double y = double(b.b-a.b)*Q/double(det);
            double z = double(a.a-b.a)*Q/double(det);
            double alpha = double(par.alpha)/U;
            // Keep near-duplicates of each binding choice on its own side.
            // This proposal only selects the split, never omits a choice.
            auto contrast = [&](int u) { return edge.pairs[u].x-edge.pairs[u].y; };
            I middle = (contrast(hull[k])+contrast(hull[k+1]))/2;
            int cut = hull[k]+1;
            while (cut<hull[k+1] && contrast(cut)>middle) ++cut;
            cuts[k]=cut;
            vertices[k] = {y*double(a.a)/Q, y*double(b.a)/Q, y, z,
                           double(mx)/Q-alpha*std::log(y), double(my)/Q-alpha*std::log(z)};
        }
    }
    Proposal suggest(double t, double s, double alpha) const {
        int k = 0;
        while (k+1<nh) {
            const auto& v = vertices[k];
            if (t >= v.high) break;
            if (t > v.low)
                return {v.y,v.z,v.p,v.q,cuts[k]};
            ++k;
        }
        auto c = coeff[hull[k]];
        double y = t*Q/double(c.a), z = s*Q/double(c.b);
        return {y,z,double(mx)/Q-alpha*std::log(y),double(my)/Q-alpha*std::log(z)};
    }
};

struct Stats {
    I nodes = 0, steps = 0, surplus = 300000000000000LL;
};
using Box = std::array<const Group*,E>;
using Proposals = std::array<Proposal,E>;

// The leaf check uses neither the proposed prices nor the proposed split.
// Quantize y and z, then verify every constraint using integers.
inline I quantize(double y) {
    if (!(y > 0 && y <= 2)) return 0;
    I n = std::min<I>(Q,I(y*Q));
    return n + (n<Q/100);
}

struct Checker {
    const Parameters& par;
    const Arithmetic& ar;
    const Row& row;
    double alpha;
    std::array<std::unique_ptr<Group>, E*choices*(choices+1)> cache{};
    Stats stats;
    std::string reason;
    Sites failedWeights{};
    std::array<int,E> representative{};
    double estimatedExcess = 0;

    Checker(const Parameters& p, const Arithmetic& fixed, const Row& input)
        : par(p), ar(fixed), row(input), alpha(double(p.alpha)/U) {}

    const Group* group(int e, int l, int r) {
        if (l<0 || l>=r || r>row.edges[e].count) reject("invalid subset");
        auto& g = cache[(e*choices+l)*(choices+1)+r];
        if (!g) g = std::make_unique<Group>(row.edges[e],l,r,par,ar);
        return g.get();
    }
    bool certify(const Box& box, const Proposals& offers) {
        std::array<W,N> left;
        for (int i=0; i<N; ++i) left[i] = W(Kden)*row.beta[i];
        for (int e=0; e<E; ++e) {
            const auto& edge = row.edges[e];
            const auto& g = *box[e];
            I y = quantize(offers[e].y), z = quantize(offers[e].z);
            if (!y || !z) return false;
            auto fits = [&]() {
                for (int u = g.begin; u < g.end; ++u) {
                    auto p = g.coeff[u];
                    if (W(p.a)*y + W(p.b)*z > W(Q)*Q) return false;
                }
                return true;
            };
            if (!fits()) {
                // Keep small coordinates positive when one endpoint is near zero.
                if (y>z) y=std::max<I>(1,y-128);
                else z=std::max<I>(1,z-128);
                if (!fits()) return false;
            }
            I xPrice = g.mx + up(W(par.alpha)*ar.negLog(y),U);
            I yPrice = g.my + up(W(par.alpha)*ar.negLog(z),U);
            left[edge.i] -= W(edge.k)*xPrice;
            left[edge.j] -= W(edge.k)*yPrice;
        }
        W margin = *std::min_element(left.begin(),left.end());
        if (margin < 0) return false;
        stats.surplus = std::min(stats.surplus,I(margin*1000000000000LL/(W(Q)*Kden)));
        return true;
    }

    // Approximate maximization over normalized positive weights.
    static void normalize(Sites& f) {
        double top = *std::max_element(f.begin(), f.end());
        for (double& x : f) x = std::max(1e-26,x/top);
    }
    void move(Sites& f, const Proposals& offers, const Sites& g, double mean) const {
        int pivot = int(std::max_element(f.begin(),f.end()) - f.begin());
        double a[N][N]{};
        Sites rhs{};
        for (int e=0; e<E; ++e) if (offers[e].split < 0) {
            const auto& edge = row.edges[e];
            int i=edge.i, j=edge.j;
            double m = alpha * double(edge.k)/Kden/(f[i]+f[j]);
            a[i][i] += m*f[j];
            a[i][j] -= m*f[j];
            a[j][j] += m*f[i];
            a[j][i] -= m*f[i];
        }
        for (int i=0; i<N; ++i) {
            a[i][i] += .035;
            rhs[i] = g[i]-mean;
            a[pivot][i] = 0;
        }
        a[pivot][pivot]=1;
        rhs[pivot]=0;
        for (int i=0; i<N; ++i) for (int j=i+1; j<N; ++j) {
            double ratio = a[j][i]/a[i][i];
            for (int k=i+1; k<N; ++k) a[j][k] -= ratio*a[i][k];
            rhs[j] -= ratio*rhs[i];
        }
        for (int i=N-1; i>=0; --i) {
            for (int j=i+1; j<N; ++j) rhs[i] -= a[i][j]*rhs[j];
            rhs[i] /= a[i][i];
        }
        for (int i=0; i<N; ++i) {
            double limit = std::clamp(2.*std::abs(g[i]-mean),.4,6.);
            double delta = std::clamp(rhs[i],-limit,limit);
            f[i] *= std::exp(delta);
        }
        normalize(f);
    }

    // The pointwise score for a single assignment can suggest that the
    // search will fail. This path can reject, never certify.
    double estimate(const Box& box, const Sites& f) {
        double value=0, norm=0;
        for (int i=0; i<N; ++i) {
            norm += f[i];
            value -= f[i]*double(row.beta[i])/Q;
        }
        for (int e=0; e<E; ++e) {
            const auto& edge = row.edges[e];
            double a = f[edge.i], b = f[edge.j], best = -1e100;
            for (int u=box[e]->begin; u<box[e]->end; ++u) {
                const auto& p = edge.pairs[u];
                double v = a*double(p.x)+b*double(p.y);
                if (v>best) {
                    representative[e] = p.code;
                    best = v;
                }
            }
            value += double(edge.k)/Kden*(best/Q-alpha*(a*std::log(a/(a+b))
                                                     +b*std::log(b/(a+b))));
        }
        estimatedExcess = value/norm;
        failedWeights=f;
        return estimatedExcess;
    }
    bool visit(Box box, Sites f) {
        if (++stats.nodes > 1000000) {
            reason = "node limit";
            return false;
        }
        int splitEdge = -1, cut = -1;
        Proposals offers;
        double mean = 0, hi = 0;
        for (int step=0; step<48; ++step) {
            ++stats.steps;
            Sites g;
            for (int i=0; i<N; ++i) g[i] = -double(row.beta[i])/Q;
            int vertices = 0;
            for (int e=0; e<E; ++e) {
                const auto& edge = row.edges[e];
                int i = edge.i, j = edge.j;
                if (!edge.k) {
                    // The edge contributes zero to the budget. Use a
                    // strictly feasible point for its normalized masks,
                    // still checked by the same integer comparisons.
                    offers[e] = {.25,.25,0,0};
                    continue;
                }
                double sum=f[i]+f[j], k=double(edge.k)/Kden;
                auto p = offers[e] = box[e]->suggest(f[i]/sum,f[j]/sum,alpha);
                g[i] += k*p.p;
                g[j] += k*p.q;
                vertices += (edge.k && p.split >= 0);
            }
            hi = *std::max_element(g.begin(),g.end());
            if (hi <= 1e-10 && certify(box,offers)) return true;
            double sum = 0;
            mean = 0;
            for (int i=0; i<N; ++i) {
                mean += f[i]*g[i];
                sum += f[i];
            }
            mean /= sum;
            if (vertices && (mean > 0 || step >= (stats.nodes==1 ? 22 : 10) || hi-mean < 1e-12)) {
                double waste = -1, total = 0;
                for (int e=0; e<E; ++e) {
                    const auto& edge = row.edges[e];
                    const auto& offer = offers[e];
                    if (!edge.k || offer.split < 0) continue;
                    double a=f[edge.i], b=f[edge.j];
                    double best = -1e100;
                    for (int u=box[e]->begin; u<box[e]->end; ++u) {
                        const auto& p = edge.pairs[u];
                        best = std::max(best,(a*double(p.x)+b*double(p.y))/Q);
                    }
                    double gap = double(edge.k)*(a*offer.p+b*offer.q-best
                                 + alpha*(a*std::log(a/(a+b))+b*std::log(b/(a+b))));
                    total += gap;
                    if (splitEdge<0 || gap>waste) {
                        splitEdge = e;
                        cut = offer.split;
                        waste = gap;
                    }
                }
                if (total < mean*sum*Kden && estimate(box,f)>1e-9) {
                    reason="positive estimated excess";
                    return false;
                }
                break;
            }
            if (mean > 1e-12 || hi-mean < 1e-13 || step==47) break;
            move(f,offers,g,mean);
        }
        if (splitEdge < 0) {
            estimate(box,f);
            reason = "proposal did not certify";
            return false;
        }
        int l = box[splitEdge]->begin, r = box[splitEdge]->end;
        if (!(l<cut && cut<r)) reject("invalid split");
        box[splitEdge] = group(splitEdge,l,cut);
        if (!visit(box,f)) return false;
        box[splitEdge] = group(splitEdge,cut,r);
        return visit(box,f);
    }
    bool verify() {
        Box box;
        for (int e=0; e<E; ++e) box[e] = group(e,0,row.edges[e].count);
        Sites f;
        for (int i=0; i<N; ++i) f[i] = std::exp(-double(row.beta[i])/Q);
        normalize(f);
        return visit(box,f);
    }
};

} // namespace detail

class Verifier {
    detail::Arithmetic ar;
    detail::Parameters par;
public:
    Verifier(const Params& p, const Kernel& k, I ell, const H& h)
        : ar(), par(p,k,ell,h,ar) {}
    Result check(const Fields& fields) const {
        Result r;
        detail::Row row(fields,par,ar);
        if (row.oversized>=0) {
            r.reason="exponential exceeds supported range";
            r.f[row.oversized]=1;
            return r;
        }
        detail::Checker check(par,ar,row);
        r.ok=check.verify();
        r.nodes=check.stats.nodes;
        r.steps=check.stats.steps;
        if (r.ok) r.surplus=check.stats.surplus;
        else {
            r.reason=check.reason;
            r.excess=check.estimatedExcess;
            r.f=check.failedWeights;
            r.representative=check.representative;
        }
        return r;
    }
};
} // namespace costs
