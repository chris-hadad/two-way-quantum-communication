// Conditional scores on a random ordering of marked coordinates.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I = int64_t;
using Row = vector<I>;
constexpr int N = 21, GMAX = 2048, D = 100000000;
constexpr I LIMIT = (1LL << N) * D / 3;
static_assert(2LL * GMAX * (N + 2) * LIMIT < INT64_MAX);
void check(bool b) {
    if (!b) {
        cerr << "Invalid input or state\n";
        exit(2);
    }
}
I read(I lo, I hi) {
    I x;
    check(bool(cin >> x) && x >= lo && x <= hi);
    return x;
}
I up(I x, I y) {
    check(x >= 0 && y > 0);
    return (x+y-1)/y;
}

struct Curve {
    Row vals;
    vector<int> link;
    Curve() = default;
    explicit Curve(Row x) : vals(std::move(x)), link(vals.size()) {
        int end = int(vals.size())-1;
        link[end] = end;
        for (int i = end-1; i >= 0; --i) {
            int a = i+1;
            while (a < end) {
                int b = link[a];
                if ((vals[a]-vals[i])*(b-a) > (vals[b]-vals[a])*(a-i)) break;
                a = b;
            }
            link[i] = a;
        }
    }
};
struct Group {
    const Curve *c;
    int count;
    I charge;
    int pos;
};

// For every v/G in one interval, use one price on the sum of positive
// predecessor offsets. The same price at both endpoints is essential.
Row previous(vector<Group> &g, int k, int G) {
    Row out(G+1);
    if (g.empty()) return out;
    for (int i=G;i>0;--i) {
        for (auto &x:g) x.pos=i;
        int budget=G-i;
        I p=0, q=1;
        for (;;) {
            p=0; q=1;
            int pick=-1;
            for (int z=0;z<int(g.size());++z) {
                auto &x=g[z];
                int a=x.pos, b=x.c->link[a];
                if (a==b) continue;
                I rate=x.c->vals[b]-x.c->vals[a]-x.charge*(b-a);
                if (rate*q>p*(b-a)) {
                    p=rate; q=b-a; pick=z;
                }
            }
            if (pick<0 || q*g[pick].count>=budget) break;
            budget-=q*g[pick].count;
            g[pick].pos+=q;
        }
        if (i==G)
            for (auto &x:g) p=max(p,x.c->vals[G]-x.c->vals[G-1]-x.charge);
        I right=p*(G-i),left=p*(G-i+1);
        for (auto &x:g) {
            I slope=p+x.charge*q;
            I best=x.c->vals[x.pos]*q-slope*(x.pos-i);
            check(best>=0);
            right+=x.count*best;
            left+=x.count*max(best-slope,x.c->vals[i-1]*q);
        }
        out[i]=max(out[i],up(right,k*q));
        out[i-1]=up(left,k*q);
    }
    return out;
}

struct Level {
    Row scalar,addition;
    I charge=0,cap=0;
    int peak;
};
struct Family {
    int n,m,G;
    vector<Level> all;
    I choose[N+1][N+1]{};
    Family() {
        n=read(1,N);
        m=read(0,n);
        G=read(2,GMAX);
        for (int k=0;k<=n;++k) {
            choose[k][0]=choose[k][k]=1;
            for (int j=1;j<k;++j) choose[k][j]=choose[k-1][j-1]+choose[k-1][j];
        }
        for (int a=0;a<=n-m;++a) {
            for (int b=0;b<=m;++b) {
                Level x;
                x.peak=0;
                for (int i=0;i<=G;++i) {
                    x.scalar.push_back(read(0,D/5));
                    x.peak=max(x.peak,int(x.scalar.back()));
                }
                all.push_back(std::move(x));
            }
        }
    }
    void transfer() {
        for (auto &x:all) {
            x.charge=read(0,LIMIT/G);
            x.cap=read(0,LIMIT);
            x.addition.clear();
            if (read(0,1)) {
                for (int i=0;i<=G;++i) x.addition.push_back(read(0,LIMIT));
            }
        }
    }
    void order() {
        int d=read(1,10),sz=1,len=0;
        vector<int> dims,base;
        for (int a=0;a<d;++a) {
            int v=read(1,n);
            dims.push_back(v); base.push_back(sz);
            len+=v; sz*=v+1;
            check(sz<=65536);
        }
        check(len==n && (!m || dims.back()==m));
        vector<Row> digit(sz);
        vector<vector<int>> levels(n+1);
        vector<I> fees(sz);
        I total=0,mass=0;
        for (int z=0;z<sz;++z) {
            int k=0;
            I w=1;
            for (int a=0;a<d;++a) {
                int v=z/base[a]%(dims[a]+1);
                digit[z].push_back(v);
                w*=choose[dims[a]][v];
                k+=v;
            }
            levels[k].push_back(z);
            fees[z]=read(0,D/5);
            mass+=w; total+=w*fees[z];
        }
        check(mass==(1<<n));
        vector<int> which(sz,-1);
        vector<Curve> before;
        Curve zero(Row(G+1,0));
        int cells=0;
        for (int k=0;k<=n;++k) {
            vector<Curve> now;
            now.reserve(levels[k].size());
            for (int z:levels[k]) {
                int b=m ? digit[z].back() : 0;
                const Level &t=all[(k-b)*(m+1)+b];
                vector<Group> groups;
                bool active=false;
                for (int a=0;a<d;++a) {
                    int count=digit[z][a];
                    if (!count) continue;
                    int j=which[z-base[a]];
                    check(j>=-1 && j<int(before.size()));
                    bool single=m && a==d-1;
                    groups.push_back({j==-1 ? &zero : &before[j],count,single ? 0 : t.charge,0});
                    if (j!=-1) active=true;
                }
                if (!active && fees[z]>=t.peak && t.addition.empty()) continue;
                Row score(G+1);
                if (active) {
                    score=previous(groups,k,G);
                    if (t.charge) {
                        for (auto &x:groups) x.charge=0;
                        auto flat=previous(groups,k,G);
                        for (int i=0;i<=G;++i) score[i]=max(score[i],flat[i]-t.cap);
                    }
                }
                I best=0;
                for (int i=0;i<=G;++i) {
                    I value=score[i]+choose[n][k]*max<I>(0,t.scalar[i]-fees[z]);
                    if (!t.addition.empty()) value+=t.addition[i];
                    best=max(best,value);
                    score[i]=best;
                }
                check(best<=LIMIT);
                if (best) {
                    which[z]=now.size();
                    now.emplace_back(std::move(score));
                }
                ++cells;
            }
            before=std::move(now);
        }
        cout << (before.empty() ? 0 : before[0].vals.back()) << " " << total << " " << cells << "\n" << flush;
    }
};
int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    for (;;) {
        int next=read(0,1);
        if (!next) break;
        Family f;
        for (;;) {
            int type=read(0,2);
            if (!type) break;
            if (type==2) f.transfer();
            else f.order();
        }
    }
    cin >> ws; check(cin.eof());
}
