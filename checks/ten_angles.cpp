// Pointwise price check. See the likelihood proof. Compile as C++17 with __int128.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <string_view>

namespace price {
using I = std::int64_t;
using W = __int128;
constexpr int bits = 47;
constexpr I Q = I(1) << bits, U = 1000000, V = 10000000000LL, Kden = 1200000;
constexpr int N = 5, E = 10, choices = 24;
using Sites = std::array<double, N>;
using Fields = std::array<I, 244>;

[[noreturn]] void reject(const std::string& message) {
    throw std::runtime_error(message);
}

I up(W n, I d) { // d > 0. C++ rounds signed division toward zero.
    return I(n <= 0 ? n / d : (n + d - 1) / d);
}
I mulDown(I x, I y) { return I((W(x)*y) >> bits); } // nonnegative only
I mulUp(I x, I y) { return I((W(x)*y + Q - 1) >> bits); }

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
            table[j] = {2*a,2*b+1}; // tail < 2 (1/3)^33 * 9/8 / 33
        }
        ln2 = table[256];
    }
    Bounds logInt(I n) const { // 1 <= n <= Q
        int e = 63 - __builtin_clzll(static_cast<unsigned long long>(n));
        I m = n << (bits - e), base = (m >> (bits - 8)) << (bits - 8);
        auto v = table[(base >> (bits - 8))-256];
        // The residual atanh argument is below 1/513.
        I l = I(W(m-base)*Q/(m+base)), h = l+1;
        I l3 = mulDown(mulDown(l,l),l), h3 = mulUp(mulUp(h,h),h);
        return {e*ln2.lo + v.lo + 2*(l+l3/3),
                e*ln2.hi + v.hi + 2*(h+(h3+2)/3)+2};
    }
    I negLog(I n) const { // upper bound on -ln(n/Q), 1 <= n <= Q
        int e = 63 - __builtin_clzll(static_cast<unsigned long long>(n));
        I m = n << (bits - e), base = (m >> (bits - 8)) << (bits - 8);
        auto v = table[(base >> (bits - 8))-256];
        I l = I(W(m-base)*Q/(m+base));
        return (bits-e)*ln2.hi - v.lo - 2*(l+mulDown(mulDown(l,l),l)/3);
    }
    I decay(I difference, I alpha) const { // exp(-difference * U / (alpha * Q))
        W n = W(difference)*U;
        if (n >= W(bits)*ln2.hi*alpha) return 1;
        I u = I(n/alpha);
        int k = int(u / ln2.hi);
        I r = u - k*ln2.hi, s = Q;
        // Even polynomial for exp(-r/Q). Alternating directed Horner.
        for (int j = 16; j; --j) {
            if (j%2 == 0) s = Q - (mulUp(r,s)+j-1)/j;
            else s = Q - mulDown(r,s)/j;
        }
        return (s + (I(1)<<k) - 1) >> k;
    }
};

struct Parameters {
    I eps, lambda, eta, a, alpha;
    explicit Parameters(const Fields& w, const Arithmetic& fixed)
        : eps(w[0]), lambda(w[1]), eta(w[2]), a(w[3]) {
        if (eps<=0 || eps > U || lambda<=0 || lambda >= U || eta<=0 || eta > U ||
            a<=0 || W(a)*Q >= W(eta)*fixed.ln2.lo)
            reject("parameter outside supported range");
        alpha=U-lambda;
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
    std::array<I,N> beta;
    Row(const Fields& w, const Parameters& p, const Arithmetic& fixed) {
        for (I x : w) if (x<0) reject("negative row field");
        I d = w[0];
        if (d > 100000) reject("d out of range");
        for (int k = 1; k <= 3; ++k)
            if (w[k] > p.a*(V/U)) reject("LL increment out of range");
        for (int i = 0; i < N; ++i) {
            if (w[4+i] > 100*V) reject("beta out of range");
            beta[i] = I(W(w[4+i])*Q/V);
        }
        for (int k = 9; k < 169; ++k)
            if (!w[k] || w[k] > V) reject("raw forecast out of range");
        for (int k = 169; k < 244; ++k)
            if (!w[k] || w[k] > 2*V) reject("height out of range");

        I sums[16][N]{};
        int raw = 9;
        for (int i = 0; i < N; ++i) for (int j = i+1; j < N; ++j)
            for (int r = 1; r < 16; ++r) if (((r>>i) ^ (r>>j)) & 1) {
                sums[r][j] += w[raw++]; // survivor i, loss j
                sums[r][i] += w[raw++];
            }
        if (raw != 169) reject("wrong forecast enumeration");
        I totalLog[16][N], heightLog[16][N];
        I scaleLog = fixed.logInt(V).hi;
        for (int r = 1; r < 16; ++r) for (int e = 0; e < N; ++e) {
            if (!sums[r][e]) reject("empty forecast");
            totalLog[r][e] = fixed.logInt(sums[r][e]).hi;
            heightLog[r][e] = scaleLog - fixed.logInt(w[169 + (r-1)*N+e]).lo;
        }
        I extra = up(W(p.a)*Q,U), reduced = up(W(p.a)*Q-W(p.eta)*fixed.ln2.lo,U);
        int idx = 0, lk = 1;
        raw = 9;
        for (int i = 0; i < N; ++i) for (int j = i+1; j < N; ++j) {
            auto& edge = edges[idx++];
            edge.i = i;
            edge.j = j;
            edge.k = j<2 ? 3*d : i<2 ? 400000-d : 200000+d;
            I increment = i<2 ? 0 : up(W(w[lk++])*Q,V);
            for (int r = 1; r < 16; ++r) if (((r>>i) ^ (r>>j)) & 1) {
                auto cost = [&](int e) {
                    I h = totalLog[r][e] - fixed.logInt(w[raw++]).lo;
                    return up(W(U+p.eps)*h + W(p.lambda)*heightLog[r][e], U);
                };
                I x = cost(j), y = cost(i);
                edge.pairs[edge.count++] = {x + increment,y + increment,3*r};
                if (i>=2) {
                    edge.pairs[edge.count++] = {x + extra,y + reduced,3*r+1};
                    edge.pairs[edge.count++] = {x + reduced,y + extra,3*r+2};
                }
            }
            if (edge.count != (i<2 ? 8 : 24)) reject("wrong edge enumeration");
            std::sort(edge.pairs.begin(),edge.pairs.begin()+edge.count,
                      [](Pair a, Pair b) { return a.x != b.x ? a.x > b.x : a.y > b.y; });
        }
        if (raw != 169 || lk != 4 || idx != E) reject("invalid field count");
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
            if (nh && c.a == coeff[hull[nh-1]].a) --nh;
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
                return {v.y,v.z,v.p,v.q,hull[k+1]};
            ++k;
        }
        auto c = coeff[hull[k]];
        double y = t*Q/double(c.a), z = s*Q/double(c.b);
        return {y,z,double(mx)/Q-alpha*std::log(y),double(my)/Q-alpha*std::log(z)};
    }
};

struct Stats {
    I nodes = 0, steps = 0, surplus = 101000000000000LL;
};
using Box = std::array<const Group*,E>;
using Proposals = std::array<Proposal,E>;

// The leaf check uses neither the proposed prices nor the proposed split.
// Quantize y and z, then verify every constraint using integers.
I quantize(double y) {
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
                if (y>z) y=std::max<I>(1,y-8);
                else z=std::max<I>(1,z-8);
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

bool readFields(std::istream& input, int count, Fields& w) {
    char line[16384];
    input.getline(line, sizeof line);
    if (input.bad()) reject("I/O error");
    if (input.eof()) {
        if (input.gcount()) reject("unterminated line");
        return false;
    }
    if (!input || input.gcount()<1) reject("overlong line or read failure");
    std::string_view s(line,std::size_t(input.gcount()-1));
    auto space = [](char c) {
        return c==' ' || c=='\t' || c=='\r' || c=='\v' || c=='\f';
    };
    int n = 0;
    std::size_t j = 0;
    while (j<s.size()) {
        if (space(s[j])) {
            ++j;
            continue;
        }
        if (n==count) reject("extra field");
        I amount=0;
        do {
            char c=s[j++];
            if (c<'0' || c>'9' || amount>100*V/10) reject("invalid integer");
            amount=amount*10+(c-'0');
        } while (j<s.size() && !space(s[j]));
        if (amount>100*V) reject("integer out of range");
        w[n++]=amount;
    }
    if (n!=count) reject("wrong field count");
    return true;
}
} // namespace price


// Bound the tilt and cover the posterior simplex.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <string>
#include <vector>

namespace {
using I = std::int64_t;
using W = __int128;
using V = std::array<I, 5>;
using price::reject;
constexpr I U = 1000000, R = 10000000000LL;
constexpr I B = I(1) << 45, P = I(6) << 56;
constexpr int maxDepth = 160;
I down(W x, I y) {
    if (y <= 0) reject("nonpositive denominator");
    W a = x/y-(x%y<0);
    if (a < -W(1000)*B || a > W(1000)*B) reject("fixed point range");
    return I(a);
}
I up(W x, I y) { return -down(-x,y); }

// B times log(n/d) from below.
I series(I n, I d) {
    if (!(d<=n && n<=2*d && d>0)) reject("mantissa");
    I r = down(W(B)*(n-d),n+d);
    I s = down(W(r)*r,B), power = r, total = 0;
    for (int i=1;i<=33;i+=2) {
        total += power/i;
        power = down(W(power)*s,B);
    }
    return 2*total;
}
const I ln2 = series(2,1);
I logLo(I n, I d) {
    if (n<=0 || d<=0 || n>P || d>P) reject("logarithm range");
    I z=0;
    while (n<d) { n*=2; z-=ln2+100; }
    while (n>=2*d) { d*=2; z+=ln2; }
    return z+series(n,d);
}
// Bounds on B times exp(-n/d) on [0,1].
std::pair<I,I> expMinus(I n,I d) {
    if (n<0 || n>d || d<=0 || d>R) reject("exponential range");
    I lo=B, hi=B;
    for(int k=18;k>0;k--) {
        I next=B-up(W(hi)*n,k*d);
        hi=B-down(W(lo)*n,k*d);
        lo=next;
    }
    return {lo-1,hi};
}

struct Terms {
    I d, floor, slope;
    V cost(const price::Fields& f, const price::Parameters& par, I z) const {
        const I lambda=par.lambda, eta=par.eta, a=par.a;
        if(f[0]!=d || d<0 || d>100000 || z<0 || z>=a*(R/U)) reject("axis or tilt");
        for(int j=1;j<=3;j++)
            if(f[j]!=0 && f[j]!=a*(R/U)) reject("unexpected low tilt");
        I aLo=expMinus(a,eta).first;
        I residualHi=expMinus(a*(R/U)-z,eta*(R/U)).second;
        I fee=up(-W(eta)*logLo(B-residualHi,B-aLo),U);
        I epsC=down(W(5)*par.eps*logLo(3,1),6*U);
        V result;
        for(int x=0;x<5;x++) {
            int k=0;
            W sum=0;
            for(int i=0;i<4;i++) for(int j=i+1;j<5;j++,k++) {
                I divisor=0;
                for(int cut=1;cut<16;cut++) if(((cut>>i)^(cut>>j))&1) {
                    auto h=&f[169+5*(cut-1)];
                    divisor=std::max(divisor,h[i]+h[j]);
                }
                I tilt=0;
                if(i>=2) {
                    if(x<2) tilt=z;
                    else if(x==i || x==j) tilt=f[k-6];
                    else tilt=std::min(f[1+(k-6)%3],f[1+(k-5)%3]);
                }
                I mass=j<2? 3*d : i<2? 400000-d : 200000+d;
                sum+=W(mass)*divisor*expMinus(tilt,lambda*(R/U)).second;
            }
            I norm=up(sum,3*U*R);
            // ln N <= N-1, an affine upper bound in d.
            result[x]=up(W(B)*f[4+x],R)+up(W(lambda)*(norm-B),U)
                + (x<2?0:up(W(fee)*(400000-d),600000))
                + up(W(B)*(5*floor+(x<2?3:-2)*slope),5*U)-epsC;
            if(std::abs(result[x])>110*B) reject("cost range");
        }
        return result;
    }
};

struct Plane { V left, right; };
struct Corner {
    V q;
    I h;
    explicit Corner(V a) : q(a) {
        if(std::accumulate(a.begin(),a.end(),I(0))!=P) reject("simplex normalization");
        W top=0;
        for(I x:a) if(x) top+=W(x)*logLo(P,x);
        h=down(top,P);
    }
};
using Region=std::array<Corner,5>;
Corner midpoint(const Corner& u,const Corner& v) {
    V q;
    for(int i=0;i<5;i++) {
        I sum=u.q[i]+v.q[i];
        if(sum%2) reject("inexact split");
        q[i]=sum/2;
    }
    return Corner(q);
}
I score(const V& v,const Corner& p) {
    W z=0;
    for(int i=0;i<5;i++) z+=W(v[i])*p.q[i];
    return up(z,P)-p.h;
}
bool sufficient(const V& v) {
    return *std::max_element(v.begin(),v.end())<=0;
}

// Try a convex combination of local upper bounds. Only the integer
// interpolated scores can accept. No certificate depends on convergence.
bool combine(const std::vector<V>& rows) {
    if(rows.size()<2) return false;
    V v=rows.front();
    for(const V& r:rows)
        if(*std::max_element(v.begin(),v.end())>*std::max_element(r.begin(),r.end())) v=r;
    for(int it=0;it<11;it++) {
        const V *take=nullptr;
        double low=0;
        for(const V& r:rows) {
            double dot=0;
            for(int i=0;i<5;i++) if(v[i]>0) dot+=double(v[i])*r[i];
            if(dot<low) {low=dot;take=&r;}
        }
        if(!take) return false;
        I a=0,b=65536;
        while(b-a>1) {
            I m=(a+b)/2;
            double d=0;
            for(int i=0;i<5;i++) {
                double delta=double((*take)[i]-v[i]);
                d+=delta*std::max(0.,double(v[i])+m*delta/65536.);
            }
            if(d==0) {a=m;break;}
            if(d<0) a=m;
            else b=m;
        }
        for(int i=0;i<5;i++)
            v[i]=up(W(a)*(*take)[i]+W(65536-a)*v[i],65536);
        if(sufficient(v)) return true;
    }
    return false;
}
struct Proof {
    std::vector<Plane> planes;
    I nodes=0, leaf=0, combined=0, maxSeen=0;
    bool same;
    bool visit(const Region& c,const std::vector<int>& candidates, int depth) {
        if(++nodes>300000000) reject("simplex node limit");
        maxSeen=std::max<I>(depth,maxSeen);
        // A point removed from the proposal list is never used to accept.
        // Tangent screening here need not be sharp or directed.
        double t[5]={}, y[5]={};
        for(const Corner& p:c) for(int i=0;i<5;i++) t[i]+=double(p.q[i])/P*.2;
        for(int i=0;i<5;i++) t[i]=t[i]>0?-std::log(t[i]):0.;
        for(int j=0;j<5;j++) {
            for(int i=0;i<5;i++) y[j]+=t[i]*double(c[j].q[i])/P;
            y[j]=B*y[j]-c[j].h+1.e-8*B;
        }
        std::vector<int> keep;
        std::vector<V> rows;
        keep.reserve(candidates.size());
        bool plausible[5]{};
        for(int u:candidates) {
            const auto& plane=planes[u];
            V r;
            bool useful=false;
            for(int i=0;i<5;i++) {
                r[i]=score(plane.left,c[i]);
                if(!same) r[i]=std::max(r[i],score(plane.right,c[i]));
                if(r[i]<=y[i]) useful=true;
                if(r[i]<=0) plausible[i]=true;
            }
            if(sufficient(r)) {++leaf;return true;}
            if(useful) {
                keep.push_back(u);
                if(keep.size()<=160) rows.push_back(r);
            }
        }
        if(keep.size()<=160 && std::all_of(plausible,plausible+5,[](bool x){return x;})
           && combine(rows)) {++combined;return true;}
        if(keep.empty() || depth==maxDepth) {
            std::cerr<<"Unproved simplex at depth "<<depth<<" with "<<keep.size()<<" prices\n";
            for(const auto& p:c) {
                for(I x:p.q) std::cerr<<" "<<std::setprecision(12)<<double(x)/P;
                std::cerr<<"\n";
            }
            return false;
        }
        // Heuristic only. Any exact midpoint split suffices for the proof.
        int iBest=0,jBest=1;
        double high=-1;
        for(int i=0;i<4;i++) for(int j=i+1;j<5;j++) {
            double diff=0;
            for(int k=0;k<5;k++) {
                double a=c[i].q[k],b=c[j].q[k];
                if(a+b>0) diff+=(a-b)*(a-b)/(a+b);
            }
            if(diff>high) {high=diff;iBest=i;jBest=j;}
        }
        Region child=c;
        auto mid=midpoint(c[iBest],c[jBest]);
        child[iBest]=mid;
        if(!visit(child,keep,depth+1))return false;
        child[iBest]=c[iBest];child[jBest]=mid;
        return visit(child,keep,depth+1);
    }
    void cover() {
        if(planes.empty()) reject("no prices");
        Region root={Corner({P,0,0,0,0}),Corner({P/2,P/2,0,0,0}),
                     Corner({0,0,P,0,0}),Corner({0,0,P/2,P/2,0}),
                     Corner({0,0,P/3,P/3,P/3})};
        std::vector<int> all(planes.size());
        std::iota(all.begin(),all.end(),0);
        if(!visit(root,all,0)) reject("posterior cover incomplete");
        if(nodes!=2*(leaf+combined)-1) reject("incomplete traversal");
    }
};

void parameters(const price::Fields& a) {
    if(a[0]!=3600 || a[1]<40000 || a[1]>250000 || a[2]<50000 || a[2]>400000 ||
       !a[3] || a[3]>a[1] || 4*a[1]<a[2] || 1000*a[3]<127*a[2] ||
       1000*a[3]>=381*a[2]) reject("unsupported parameters");
}
} // namespace

int main(int argc,char** argv) {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        if(argc!=1) reject("expected a complete proof on stdin");
        (void)argv;
        price::Arithmetic ar;
        price::Fields data{};
        if(!price::readFields(std::cin,4,data)) reject("missing constants");
        parameters(data);
        price::Parameters par(data,ar);
        if(!price::readFields(std::cin,7,data)) reject("missing endpoints");
        Terms a{data[1],data[2],data[3]},b{data[4],data[5],data[6]};
        I count=data[0];
        if(!count || count>1000000 || a.d>b.d || b.d>100000 ||
           std::max({a.floor,a.slope,b.floor,b.slope})>100000)
           reject("invalid interval");
        Proof proof;
        proof.same=a.d==b.d;
        if(proof.same && (a.floor!=b.floor || a.slope!=b.slope)) reject("two prices at one point");
        I nodes=0,steps=0;
        for(I j=0;j<count;j++) {
            if(!price::readFields(std::cin,244,data)) reject("missing row");
            price::Fields extra{};
            if(!price::readFields(std::cin,proof.same?1:6,extra)) reject("missing tilt");
            I z=extra[0];
            if(data[0]!=a.d) reject("left knot");
            auto read=[&](const Terms& d){
                price::Row row(data,par,ar);
                price::Checker check(par,ar,row);
                if(!check.verify()) {
                    std::cerr<<"Price "<<j+1<<" at "<<d.d<<" failed\n";
                    reject(check.reason);
                }
                nodes+=check.stats.nodes;steps+=check.stats.steps;
                return d.cost(data,par,z);
            };
            V left=read(a),right=left;
            if(!proof.same) {
                data[0]=b.d;
                for(int i=0;i<5;i++) data[4+i]=extra[1+i];
                right=read(b);
            }
            int idx[5]={0,1,2,3,4};
            auto order=[&](int i,int j) {
                return std::max(left[i],right[i])<std::max(left[j],right[j]);
            };
            std::sort(idx,idx+2,order);std::sort(idx+2,idx+5,order);
            Plane plane;
            for(int i=0;i<5;i++) {
                plane.left[i]=left[idx[i]];
                plane.right[i]=right[idx[i]];
            }
            proof.planes.push_back(plane);
        }
        if(price::readFields(std::cin,1,data)) reject("trailing data");
        std::cout<<"Priced "<<count<<" rows in "<<nodes<<" boxes and "<<steps<<" steps\n"<<std::flush;
        proof.cover();
        std::cout<<"COVERED "<<a.d<<" "<<b.d<<" "<<a.floor<<" "<<a.slope<<" "
                 <<b.floor<<" "<<b.slope<<" nodes "<<proof.nodes<<", single "<<proof.leaf
                 <<", mixtures "<<proof.combined<<", depth "<<proof.maxSeen<<"\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr<<"Unverified: "<<e.what()<<"\n";
        return 1;
    }
}
