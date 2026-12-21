#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <iostream>

#ifdef NDEBUG
#error Assertions required
#endif

// A computational proof on the normalized four-entry likelihood column.
// Doubles propose forecasts. Every accepted price uses integer arithmetic.
namespace {
using std::max;
using std::min;
using I = __int128_t;
constexpr int P = 1 << 18;
constexpr I L = I(1) << 56;
constexpr I W = I(1) << 50;

// A lower bound on L log(z/L) within 256 units for L <= z <= 2 L.
I core(I z) {
    assert(L <= z && z <= 2*L);
    I t = L*(z-L)/(z+L);
    I t2 = t*t/L, power = t, sum = 0;
    for (int k = 1; k <= 35; k += 2) {
        sum += power/k;
        power = power*t2/L;
    }
    return 2*sum;
}
const I log2lo = core(2*L);
const I alpha = core(3*L/2);
const I beta = log2lo - 2*(alpha + 256); // ln(8/9) = ln 2 - 2 ln(3/2)

// Bound L log(z/L) for a positive numerator or denominator.
I log_bound(I z, bool upper) {
    assert(0 < z && z <= L);
    int n = 0;
    while (z < L) { z *= 2; ++n; }
    return core(z) + (upper ? 256 : 0) - n*(log2lo + (upper ? 0 : 256));
}

struct Box {
    int lo[4], hi[4];
    int span(bool upper, bool mixed) const {
        int s = 0;
        for (int j = 0; j < (mixed ? 2 : 4); ++j)
            s += j == 0 || j == 3 ? (upper ? hi[j] : lo[j]) : -(upper ? lo[j] : hi[j]);
        return s;
    }
};

// Counts of the two classes on the two sides, smaller side first.
struct Axis { int n[2][2]; };
constexpr Axis axes[] = {
    {{{0,1},{2,2}}}, {{{0,2},{2,1}}}, {{{1,0},{1,3}}},
    {{{1,1},{1,2}}}, {{{2,0},{0,3}}}
};
constexpr Axis single[] = {
    {{{0,1},{1,3}}}, {{{0,2},{1,2}}}, {{{1,0},{0,4}}}, {{{1,1},{0,3}}}
};
struct Term {
    // For each orientation, cell index, row index and number of physical
    // survivors of these classes in that row.
    int cell[4], row[4], mult[4];
    // Coefficients multiplying beta, alpha and the interaction.
    int a[4], g[4], h;
    double trial[4];
    I lower[4];
};
using Forecast = double[16][4];

struct Case {
    int size1, size2, first, second, mode, count = 0;
    Term terms[16]{};
    Case(int d, int e, int k, int l, int m) :
            size1(d), size2(e), first(k), second(l), mode(m) {
        const Axis &a = d==1 ? single[k] : axes[k];
        const Axis &b = e==1 ? single[l] : axes[l];
        int total = 0;
        for (int u = 0; u < 4; ++u) for (int v = 0; v < 4; ++v) {
            int x[] = {u/2, u%2}, y[] = {v/2, v%2}; // endpoint classes
            if (!a.n[0][x[0]] || !a.n[1][x[1]] || !b.n[0][y[0]] || !b.n[1][y[1]])
                continue;
            Term &t = terms[count++];
            for (int j = 0; j < 4; ++j) {
                int i = j/2, r = j%2;
                t.cell[j] = 2*x[i] + y[r];
                t.row[j] = 4*j + 2*x[1-i] + y[1-r];
                t.mult[j] = a.n[i][x[i]] * b.n[r][y[r]];
                t.a[t.cell[j]] += 2;
                for (int p = 0; p < 2; ++p)
                    t.g[j] += (x[p]==i)*(r ? 5-e : e) + (y[p]==r)*(i ? 5-d : d);
            }
            total += t.mult[0]*t.mult[3];
            int f = x[0]+x[1], g = y[0]+y[1];
            t.h = !m ? 0 : 48*(1-f)*(1-g) - (m==2 && f+g==3 ? 18 : 0);
            if (d==1 && m) {
                // Index by second class size, mode, then f=1,2 and g=0,1,2.
                constexpr int prices[2][2][6] = {
                    {{0,25,-22,0,-22,25}, {0,34,-49,0,-49,21}},
                    {{10,0,-8,-4,0,20}, {0,0,-48,-8,0,20}}
                };
                assert(f>0 && (e==2 || g>0));
                t.h = prices[e-1][m-1][(f-1)*3+g];
            }
            for (int j = 0; j < 4; ++j) {
                int h = j == 0 || j == 3 ? t.h : -t.h;
                if (d!=e && j>=2) h=0;
                t.trial[j] = t.a[j]*std::log(8./9) + t.g[j]*std::log(1.5) + h/250.;
                t.lower[j] = t.a[j]*beta + t.g[j]*alpha + h*L/250 - 1;
            }
        }
        assert(total == ((k==0 || k==2) ? 4 : 6) * ((l==0 || l==2) ? 4 : 6));
    }

    // The numbered modes and all analytic cases are proved in the quadrant chapters.
    int special(const Box &z) const {
        int a = z.span(false,size1!=size2), b = z.span(true,size1!=size2);
        int cut = size2==1 ? 13*P/16 : P/2;
        if ((mode==0 && (a>cut || b< -cut)) ||
            (mode==1 && a> -cut && b<0) ||
            (mode==2 && a>0 && b<cut)) return 1;
        if (size1==1) {
            if (second==4) return 2;
            if (*std::min_element(z.lo,z.lo+4)*12 >= 11*P) return 3;
            if (size2==2 && second<3 && z.lo[second==2 ? 1 : 0]>=3*P/4 &&
                z.lo[second==2 ? 3 : 2]>=3*P/4 &&
                max(z.hi[second==2 ? 0 : 1],z.hi[second==2 ? 2 : 3])<=P/32) return 6;
            if (first==1 && min(z.lo[2],z.lo[3])>=15*P/16 &&
                max(z.hi[0],z.hi[1])<=P/32) return 7;
            if (size2==1 && second==1 && min(z.lo[1],z.lo[3])>=15*P/16 &&
                max(z.hi[0],z.hi[2])<=P/32) return 7;
            if (size2==2 && first==1 && second<3 && z.lo[second==2 ? 3 : 2]==P &&
                max(z.hi[0],z.hi[1])<=P/64 && z.hi[second==2 ? 2 : 3]<=P/64) return 8;
            return 0;
        }
        if (first==4 && (second==4 || mode!=2 || b<P/2)) return 2;
        if (*std::min_element(z.lo, z.lo+4)*12 >= 11*P) return 3;
        if (first==4 && second<3 && max(z.hi[second==2 ? 0 : 1],
                                         z.hi[second==2 ? 2 : 3]) <= P/64) return 4;
        for (int j = 0; j < 4; ++j) if (z.lo[j]==P) {
            bool isolated = true;
            for (int i = 0; i < 4; ++i) if (i!=j && z.hi[i]>P/256) isolated=false;
            if (isolated && mode && first<3 && second<3 &&
                (first==2)==(j/2==1) && (second==2)==(j%2==1)) return 5;
            for (int q = 1; q <= 2; ++q) {
                int k = q==1 ? first : second;
                if (k<3 && (k==2)==((j&(3-q))!=0) && z.lo[j^q]>=3*P/4 &&
                    max(z.hi[j^3],z.hi[j^(3-q)])<=P/32) return 6;
            }
        }
        return 0;
    }

    // At v=-1 a single forecast works on this whole box. Otherwise
    // certify the selected vertex, paying the interpolation charge.
    bool exact(const Box &z, int v, const Forecast &q) const {
        I weight[16][4], row[16]{};
        for (int i = 0; i < count; ++i) for (int j = 0; j < 4; ++j) {
            const Term &t = terms[i];
            if (!(q[i][j]>=0 && q[i][j]<=1)) return false;
            I w = 1 + I(q[i][j]*double(W));
            assert(1 <= w && w <= W+1);
            weight[i][j] = w;
            row[t.row[j]] += t.mult[j]*w;
        }
        for (int i = 0; i < count; ++i) {
            const Term &t = terms[i];
            I cost[4]{}, gap = 0;
            for (int j = 0; j < 4; ++j) {
                int c = t.cell[j];
                cost[c] += log_bound(row[t.row[j]], true) - log_bound(weight[i][j], false);
                if (v>=0) {
                    I d = z.hi[c]-z.lo[c], low = z.lo[c];
                    gap += low ? (d*d*L + 8*low-1)/(8*low) : 3*d*L/8;
                }
            }
            for (int j = 0; j < 4; ++j) {
                I diff = cost[j] - t.lower[j];
                bool upper = v<0 ? diff>0 : !(v & (1<<j));
                gap += diff*(upper ? z.hi[j] : z.lo[j]);
            }
            if (gap>0) return false;
        }
        return true;
    }

    // Search only. Iteration failure just asks for a finer subdivision.
    bool find(const Box &z, int v, int tries) const {
        double w[16], y[4], mass[16]{}, charge[16]{}, pen[4];
        Forecast q;
        for (int j = 0; j < 4; ++j) {
            y[j] = v<0 ? (z.lo[j]+z.hi[j])/(2.*P)
                        : ((v&(1<<j)) ? z.lo[j] : z.hi[j])/double(P);
            double d = (z.hi[j]-z.lo[j])/double(P);
            pen[j] = z.lo[j] ? d*d*P/(8.*z.lo[j]) : 3*d/8;
        }
        for (int i = 0; i < count; ++i) {
            const Term &t = terms[i];
            w[i] = 1;
            for (int j = 0; j < 4; ++j) {
                mass[i] += y[t.cell[j]];
                charge[i] += t.trial[j]*y[j] - pen[t.cell[j]];
            }
            if (v>=0 && !mass[i] && charge[i]<=0) return false;
        }
        for (int k = 0; k < tries; ++k) {
            double row[16]{}, worst = -1e20;
            for (int i = 0; i < count; ++i) for (int j = 0; j < 4; ++j) {
                const Term &t = terms[i];
                q[i][j] = y[t.cell[j]]*w[i];
                row[t.row[j]] += t.mult[j]*q[i][j];
            }
            for (int i = 0; i < count; ++i) {
                const Term &t = terms[i];
                double cost[4]{}, g = v<0 ? 0 : -charge[i];
                for (int j = 0; j < 4; ++j) {
                    if (!q[i][j]) continue;
                    q[i][j] /= row[t.row[j]];
                    cost[t.cell[j]] -= std::log(q[i][j]);
                }
                for (int j = 0; j < 4; ++j) {
                    double d = cost[j]-t.trial[j];
                    g += v<0 ? d*(d>0 ? z.hi[j] : z.lo[j])/P : cost[j]*y[j];
                }
                worst = max(worst,g);
                if (mass[i]>0) {
                    double step = (v<0 ? .85 : .92)*g/mass[i];
                    w[i] = max(1.e-90,w[i]*std::exp(std::clamp(step,-15.,15.)));
                }
            }
            if (worst < -1.e-9) return exact(z,v,q);
            if (worst>5 && k>2) return false;
        }
        return false;
    }

    bool vertices(const Box &z, int depth) const {
        int fixed = 0;
        for (int j = 0; j < 4; ++j) if (z.lo[j]==z.hi[j]) fixed |= 1<<j;
        for (int v = 0; v < 16; ++v)
            if (!(v&fixed) && !find(z,v,depth<8 ? 5 : depth<24 ? 16 : 32)) return false;
        return true;
    }
};

struct Counts {
    int n[9]{}, linear=0, knots=0, deep=0;
    void cover(const Case &c, Box z, int depth) {
        deep = max(deep,depth);
        int s = c.special(z);
        if (s) { ++n[s]; return; }
        if (c.find(z,-1,4)) { ++linear; return; }
        if (c.vertices(z,depth)) { ++knots; return; }
        int width=0, pos=-1;
        for (int j = 0; j < 4; ++j) if (z.hi[j]-z.lo[j]>width) {
            width=z.hi[j]-z.lo[j];
            pos=j;
        }
        if (width<2 || width%2) {
            std::cerr << "uncovered box " << c.first << " " << c.second << " " << c.mode << "\n";
            std::exit(1);
        }
        Box left=z;
        left.hi[pos] = z.lo[pos] += width/2;
        cover(c,left,depth+1);
        cover(c,z,depth+1);
    }
};
}

int main(int argc, char**) {
    if (argc!=1) return 2;
    for (int d : {2,1}) for (int e = d; e <= 2; ++e) for (int m = 0; m < 3; ++m) {
        Counts counts;
        for (int k = 0; k < 3+d; ++k) for (int l = 0; l <= (d==e ? k : 4); ++l) {
            Case c(d,e,k,l,m);
            for (int j = 0; j < 4; ++j) {
                Box z{{0,0,0,0},{P,P,P,P}};
                z.lo[j]=P;
                counts.cover(c,z,0);
            }
        }
        std::cout << d << "x" << e << " mode " << m << " linear " << counts.linear << " knots " << counts.knots
                  << " depth " << counts.deep << " special";
        for (int i = 1; i <= 8; ++i) std::cout << ' ' << counts.n[i];
        std::cout << '\n';
    }
}
