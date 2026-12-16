// C++17, single-threaded. Exact upper coefficients, exhaustive splitting,
// and integer acceptance. Search floating point never certifies a leaf.
#include <algorithm>
#include <array>
#include <charconv>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using I = int64_t;
using W = __int128;
constexpr I Q = I(1) << 52, T = 10000000000LL;
constexpr I Kden=1200000;
#ifdef EARLY
constexpr I G=100;
#else
constexpr I G=73;
#endif
constexpr double g = G/100.;
constexpr int N = 24;

[[noreturn]] void fail(const char *what) {
    cerr << "ERROR " << what << '\n';
    exit(2);
}
void check(bool ok, const char *what) { if (!ok) fail(what); }
I up(W n, I d) { return I(n / d + (n % d > 0)); }
I down(W n, I d) { return I(n / d - (n % d < 0)); }
struct Bounds { I lo, hi; };

// Natural log of 1 + i/B via 18 terms of 2 atanh(i/(2B+i)).
// The positive tail is < 1/R even at i=B. All intermediate values here
// are nonnegative, with products in signed 128-bit integers.
constexpr int B = 65536;
Bounds tab[B+1];
I recip[B];
void init() {
    constexpr I R = I(1) << 58;
    for (int i=0; i<=B; ++i) {
        I a = I(W(i)*R/(2*B+i)), b = up(W(i)*R,2*B+i);
        I l=a, h=b, lo=0, hi=0;
        for (int j=1; j<=35; j+=2) {
            lo += 2*(l/j);
            hi += 2*up(h,j);
            l = I((W(l)*a/R)*a/R);
            h = up(W(up(W(h)*b,R))*b,R);
        }
        tab[i] = {lo/(R/Q),up(hi+1,R/Q)};
        if (i<B) recip[i] = I(W(Q)*Q/(Q+i*(Q/B)));
    }
}

// Q times log(Q/u). Normalize by an exact shift. With m=A+delta,
// t <= Q*delta/A <= t+2 by the two floors. The cubic remainder of
// x - x^2/2 for x=delta/A has magnitude <= Q/(3 B^3) < 6 in Q units.
Bounds nlog(I u) {
    check(u>=1 && u<=Q, "log domain");
    int k = __builtin_clzll(u)-11;
    I m = u << k;
    int i = int((m-Q)/(Q/B));
    I delta = m-(Q+i*(Q/B));
    I t = I(W(delta)*recip[i]/Q);
    I lower = t-up(W(t)*t,2*Q);
    I upper = t-I(W(t)*t/(2*Q))+8;
    return {k*tab[B].lo-tab[i].hi-upper, k*tab[B].hi-tab[i].lo-lower};
}

// q/Q bounds exp(-diff/(g Q)) from above. The exact check is
// g log(Q/q) <= diff/Q. q=Q is always a valid fallback.
I coefficient(I diff) {
    check(diff>=0 && diff<=40*Q, "exponential range");
    if (!diff) return Q;
    double est = Q*exp(-double(diff)/(g*Q))*(1+2e-13);
    check(isfinite(est) && est>=0 && est<=2*Q, "coefficient proposal");
    I q = min(Q,I(est)+1);
    while (q<Q && W(G)*nlog(q).hi > W(100)*diff)
        q = min(Q,q+1+q/1000000000000LL);
    return q;
}

struct Point { I x,y; };
W cross(Point a, Point b, Point c) {
    return W(b.x-a.x)*(c.y-b.y)-W(b.y-a.y)*(c.x-b.x);
}
struct Line { Point p; double x,y,a,b; };
struct Edge {
    int x,y,n;
    Line l[N];
    I A[N][N],D[N][N];
    double X,Y;
    void build(int i, int j, vector<Point> raw) {
        x=i; y=j; n=0;
        check(raw.size()==(x<2 || G==100 ? 8:24), "cut count");
        for (auto p:raw)
            check(-2*Q<=p.x && p.x<=38*Q && -2*Q<=p.y && p.y<=38*Q, "point range");
        sort(raw.begin(),raw.end(),[](Point a, Point b) {
            return a.x==b.x ? a.y>b.y : a.x<b.x;
        });
        for (Point p:raw) {
            if (n && l[n-1].p.x==p.x) continue;
            while (n && l[n-1].p.y<=p.y) --n;
            while (n>=2 && cross(l[n-2].p,l[n-1].p,p)>=0) --n;
            l[n++].p=p;
        }
        // Explicitly check that every input option is dominated by a
        // retained point or a convex combination of two retained points.
        for (Point p:raw) {
            bool ok=false;
            for (int k=0;k<n;++k) {
                Point b=l[k].p;
                if (b.x>=p.x && b.y>=p.y) ok=true;
                if (k && l[k-1].p.x<=p.x && p.x<=b.x &&
                    cross(l[k-1].p,b,p)<=0) ok=true;
            }
            check(ok,"hull coverage");
        }
        X=double(l[n-1].p.x)/Q; Y=double(l[0].p.y)/Q;
        for (int k=0;k<n;++k) {
            auto &r=l[k];
            r.x=double(r.p.x)/Q; r.y=double(r.p.y)/Q;
            r.a=exp((r.x-X)/g); r.b=exp((r.y-Y)/g);
            for (int m=k;m<n;++m) {
                A[m][k]=coefficient(l[m].p.x-r.p.x);
                D[k][m]=coefficient(r.p.y-l[m].p.y);
            }
        }
    }
};

// The approximate dual contour supplies proposals for two support slopes.
// A tied constraint also suggests a split of the group's index interval.
struct Piece { double left,right,s,t; int split; };
struct Opt { double s,t; int split; };
struct Group {
    const Edge *e;
    int lo,hi,n,idx[N];
    Piece knots[N];
    void build(const Edge &edge,int a,int b) {
        check(0<=a && a<=b && b<edge.n, "group range");
        e=&edge; lo=a; hi=b; n=0;
        for (int k=lo;k<=hi;++k) {
            auto &t=e->l[k];
            while (n>=2) {
                auto &u=e->l[idx[n-2]], &v=e->l[idx[n-1]];
                if ((v.a-u.a)*(t.b-v.b)<(t.a-v.a)*(v.b-u.b)) break;
                --n;
            }
            idx[n++]=k;
        }
        for (int k=0;k+1<n;++k) {
            auto &r=e->l[idx[k]], &h=e->l[idx[k+1]];
            double u=r.b-h.b, v=h.a-r.a, w=h.a*r.b-r.a*h.b;
            int split=idx[k];
            const double target=(r.x-r.y+h.x-h.y)/2;
            while(split+1<idx[k+1] && e->l[split+1].x-e->l[split+1].y<=target)++split;
            knots[k]={r.a*u/(r.b*v), h.a*u/(h.b*v),
                      e->X-g*log(u/w), e->Y-g*log(v/w), split};
        }
    }
    Opt query(double f,double h,double sx,double sy) const {
        int k=0;
        while (k+1<n) {
            auto &z=knots[k];
            if (f<z.left*h) break;
            if (f<=z.right*h) return {z.s,z.t,z.split};
            ++k;
        }
        auto &r=e->l[idx[k]];
        return {r.x+sx,r.y+sy,-1};
    }
};

struct Stats {
    I nodes=0, leaves=0, iterations=0, rejected=0, failed=0;
    int depth=0, tightRow=-1, tightD=-1;
    W slack=W(1)<<90;
} stats;
struct Pos { double l[5]; };
struct Problem {
    int row,d;
    I budget[5], weight[10]; // Q units rounded down, and Kden*K exactly
    double beta[5], K[10];
    const Group *groups[10];

    // This is the only successful terminal test. Check every retained
    // option in the current Cartesian product, using only integers after
    // the proposals. Slopes below are in units of 1/(100Q).
    static I propose(I origin, double slope) {
        double u = Q*exp((double(origin)/Q-slope)/g)*(1-1e-12);
        return (u>=0 && u<=2*Q) ? clamp(I(u),I(1),Q) : 0;
    }
    bool accept(const Opt opts[10]) const {
        W left[5]={};
        for (int h=0;h<10;++h) if (weight[h]) {
            const Group &q=*groups[h];
            const Edge &e=*q.e;
            I X=e.l[q.hi].p.x, Y=e.l[q.lo].p.y;
            I u=propose(X,opts[h].s), v=propose(Y,opts[h].t);
            if (!u || !v) return false;
            for (int j=q.lo;j<=q.hi;++j)
                if (W(e.A[q.hi][j])*u + W(e.D[q.lo][j])*v > W(Q)*Q) return false;
            left[e.x] += W(weight[h])*(W(100)*X+W(G)*nlog(u).hi);
            left[e.y] += W(weight[h])*(W(100)*Y+W(G)*nlog(v).hi);
        }
        W slack=W(1)<<90;
        for (int i=0;i<5;++i) slack=min(slack,W(100*Kden)*budget[i]-left[i]);
        if (slack < W(100*Kden)*Q/100000000000LL+1) return false;
        if (slack<stats.slack) {
            stats.slack=slack; stats.tightRow=row; stats.tightD=d;
        }
        ++stats.leaves;
        return true;
    }

    bool prove(int depth,Pos pos) {
        ++stats.nodes;
        stats.depth=max(stats.depth,depth);
        int cut=-1,split=-1;
        double f[5];
        // Inexact regularized Newton search in log likelihood coordinates.
        // No pruning is permitted on the basis of this iteration alone.
        for (int iter=0;iter<50;++iter) {
            ++stats.iterations;
            Opt opts[10];
            double M[5][6]={},v[5];
            for (int i=0;i<5;++i) { v[i]=-beta[i]; f[i]=exp(pos.l[i]); }
            double gap=-1;
            cut=-1;
            for (int h=0;h<10;++h) if (weight[h]) {
                auto &q=*groups[h];
                auto &e=*q.e;
                int x=e.x,y=e.y;
                double a=f[x], b=f[y], qsum=log(a+b), sx=g*(qsum-pos.l[x]), sy=g*(qsum-pos.l[y]);
                Opt o=q.query(a,b,sx,sy);
                opts[h]=o;
                v[x]+=K[h]*o.s; v[y]+=K[h]*o.t;
                if (o.split>=0) {
                    double z=-1e8;
                    for (int j=q.lo;j<=q.hi;++j) z=max(z,e.l[j].x*a+e.l[j].y*b);
                    double val=K[h]*((o.s-sx)*a+(o.t-sy)*b-z);
                    if (val>gap) { gap=val; cut=h; split=o.split; }
                } else {
                    double m=K[h]*g/(a+b);
                    M[x][x]+=m*b; M[x][y]-=m*b;
                    M[y][y]+=m*a; M[y][x]-=m*a;
                }
            }
            for (double r:v) check(isfinite(r),"nonfinite search");
            double mx=*max_element(v,v+5), mn=*min_element(v,v+5);
            if (mx < -1e-10) {
                if (accept(opts)) return true;
                ++stats.rejected;
            }
            if (cut>=0 && ((mn>0 && iter>=2) || mx-mn<1e-9 || iter>10)) break;
            if (mx-mn<1e-11 || iter>=49) break;
            double rho=max(1e-8,min(.02,(mx-mn)*.05));
            for (int i=0;i<5;++i) { M[i][i]+=rho; M[i][5]=v[i]; }
            for (int i=0;i<5;++i) for (int j=i+1;j<5;++j) {
                double t=M[j][i]/M[i][i];
                for (int k=i+1;k<=5;++k) M[j][k]-=t*M[i][k];
            }
            double dl[5];
            for (int i=4;i>=0;--i) {
                double z=M[i][5];
                for (int j=i+1;j<5;++j) z-=M[i][j]*dl[j];
                dl[i]=z/M[i][i];
                check(isfinite(dl[i]),"nonfinite Newton proposal");
            }
            double ma=*max_element(dl,dl+5), mi=*min_element(dl,dl+5);
            double fac=min(1.,2.5/(ma-mi+1e-10));
            for (int i=0;i<5;++i) pos.l[i]+=(dl[i]-ma)*fac;
            double m=*max_element(pos.l,pos.l+5);
            for (double &a:pos.l) a=max(-100.,a-m);
        }
        if (cut==-1) {
            double gap=-1;
            for (int h=0;h<10;++h) if (weight[h] && groups[h]->lo<groups[h]->hi) {
                auto &q=*groups[h];
                double z=K[h]*(f[q.e->x]+f[q.e->y]);
                if (z>gap) { gap=z; cut=h; split=(q.lo+q.hi)/2; }
            }
        }
        if (cut==-1) return false;
        Group child;
        auto *parent=groups[cut];
        check(parent->lo<=split && split<parent->hi, "invalid split");
        groups[cut]=&child;
        child.build(*parent->e,parent->lo,split);
        bool ok=prove(depth+1,pos);
        child.build(*parent->e,split+1,parent->hi);
        ok=ok && prove(depth+1,pos);
        groups[cut]=parent;
        return ok;
    }
};
