// Continuous dual comparison. Input scalar rows already cover every interval.
// Zero-based coordinate classes and masks in the original orientation.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <tuple>
#include <unordered_map>
#include <vector>
#ifdef NDEBUG
#error "Assertions are part of the comparison"
#endif
using namespace std;
using I = int64_t;
using Wide = __int128;
constexpr int dim = 10;
constexpr I unit = 100000000, limit = 90000000000000LL;
using Z = array<int,dim>;
using Values = vector<I>;
I choose[22][22];
I nstates, nrows;

int nextint() {
    int v;
    if (!(cin >> v)) throw runtime_error("truncated input");
    return v;
}

struct Curve {
    Values y;
    vector<int> succ;
    explicit Curve(Values values) : y(std::move(values)), succ(y.size()) {
        int g = int(y.size())-1;
        succ[g] = g;
        for (int a=g-1;a>=0;--a) {
            assert(y[a]>=0 && y[a]<=y[a+1] && y[a+1]<=limit);
            int b = a+1;
            while (b<g) {
                int c=succ[b];
                if ((y[b]-y[a])*(c-b) > (y[c]-y[b])*(b-a)) break;
                b = c;
            }
            succ[a]=b;
        }
    }
};
struct Group {
    const Curve* curve;
    int weight;
    bool balanced;
};
struct Move {
    I rise;
    int width;
};

// Price at the right knot, for every preceding segment on its left.
// cost is the balanced-predecessor charge in the sum before division by k.
Values continuation(const Group* groups, int count, int k, int grid, I cost) {
    assert(k>0 && cost>=0 && cost*grid<=limit);
    Values out(grid+1);
    Z pos{};
    for (int i=grid;i>=1;--i) {
        int budget = grid-i;
        Move price{0,1};
        if (i==grid) {
            for (int a=0;a<count;++a) {
                const auto &v=groups[a].curve->y;
                price.rise=max(price.rise,v[i]-v[i-1]-(groups[a].balanced?cost:0));
                pos[a]=i;
            }
        } else {
            fill_n(pos.begin(),count,i);
            while (true) {
                price={0,1};
                int arg=-1;
                for (int a=0;a<count;++a) {
                    const auto &cv=*groups[a].curve;
                    int u=pos[a];
                    if (u==grid) continue;
                    int v=cv.succ[u];
                    I gain=cv.y[v]-cv.y[u]-(groups[a].balanced ? cost*(v-u) : 0);
                    if (gain*price.width > price.rise*(v-u)) {
                        price={gain,v-u};
                        arg=a;
                    }
                }
                if (arg<0 || groups[arg].weight*price.width>=budget) break;
                budget-=groups[arg].weight*price.width;
                pos[arg]+=price.width;
            }
        }
        I right=price.rise*(grid-i), left=right+price.rise;
        for (int a=0;a<count;++a) {
            const auto &g=groups[a];
            const auto &cv=*g.curve;
            I slope=price.rise + (g.balanced ? cost*price.width : 0);
            I best=cv.y[pos[a]]*price.width - slope*(pos[a]-i);
            assert(best>=cv.y[i]*price.width);
            right+=g.weight*best;
            left+=g.weight*max(cv.y[i-1]*price.width,best-slope);
        }
        I den=price.width*k;
        out[i]=max(out[i],(right+den-1)/den);
        out[i-1]=(left+den-1)/den;
    }
    return out;
}

// A row of the transfer table. At the sources subtract the lesser of
// linear and flat charges. At the target add the piecewise linear cap.
struct Charge {
    I slope=0, flat=0;
    vector<I> add;
};

struct Table {
    int n, m, grid;
    map<pair<int,int>,Values> scalar;
    map<pair<int,int>,Charge> transfer;
    Table(int N,int M,int G,bool use) : n(N),m(M),grid(G) {
        assert(n>=1 && n<=21 && m>=0 && m<=n && grid>0 && grid<=480);
        for (int t=0;t<=n-m;++t) for (int j=0;j<=m;++j) {
            auto &row=scalar[{t,j}];
            for (int i=0;i<=grid;++i) {
                I v=nextint();
                assert(v>=0 && v<=unit/5);
                row.push_back(v);
            }
            transfer[{t,j}]={};
        }
        if (!use) return;
        assert(((n==21 && (m==1||m==2)) || (n==20 && m==1)) && grid%5==0);
        int K=m==1 ? 14 : 13, cap=m==1 ? 3 : 4;
        vector<pair<int,int>> fees=m==1 ? vector<pair<int,int>>{{11,1630},{12,1225}}
                                         : vector<pair<int,int>>{{9,400},{10,1100},{11,1450},{12,50}};
        if (n==20) fees={{10,1450},{11,2000},{12,1000}};
        I aggregate=0;
        for (auto [t,v]:fees) {
            const int k=t+m;
            auto &c=transfer.at({t,m});
            assert(t<=K && t*2>K);
            Wide P=Wide(1<<n)*(unit/1000000)*v*choose[n][k];
            I D=choose[n-m][t];
            c.slope=I(P*k/(D*grid));
            c.flat=I(P*t*cap/(D*5*K));
            assert(P*k<=Wide(limit)*D && P<=Wide(limit)*D);
            aggregate+=t*v;
        }
        Wide P=Wide(1<<n)*(unit/1000000)*aggregate*choose[n][K+m-1];
        I D=choose[n-m][K]*choose[m][m-1]*K*grid;
        assert(P*grid <= Wide(limit)*D);
        auto &c=transfer.at({K,m-1});
        for (int i=0;i<=grid;++i)
            c.add.push_back(I((P*min(grid-i,grid/5*cap)+D-1)/D));
    }
};
struct Key {
    int j, fee;
    Z prev;
    bool operator==(const Key& x) const {
        return j==x.j && fee==x.fee && prev==x.prev;
    }
};
struct Hash {
    size_t operator()(const Key& key) const noexcept {
        size_t h=key.j+key.fee*37U;
        for (int v:key.prev) h=h*1000003+v;
        return h;
    }
};

Curve update(const Key& key, const vector<Curve>& prev, int k, const Table& tab) {
    const int t=k-key.j, grid=tab.grid;
    const auto &r=tab.scalar.at({t,key.j});
    const auto &c=tab.transfer.at({t,key.j});
    Group groups[dim];
    int h=0;
    for (int a=0;a<dim;++a) {
        int code=key.prev[a]>>5, mul=key.prev[a]&31;
        if (!mul) continue;
        groups[h++]={&prev.at(code/2),mul,!(code%2)};
    }
    Values v(grid+1);
    if (k) v=continuation(groups,h,k,grid,0);
    if (c.slope || c.flat) {
        Values charged=continuation(groups,h,k,grid,c.slope);
        for (int i=0;i<=grid;++i) v[i]=max(v[i]-c.flat,charged[i]);
    }
    for (int i=0;i<=grid;++i) {
        v[i]+=choose[tab.n][k]*max<I>(0,r[i]-key.fee);
        if (!c.add.empty()) v[i]+=c.add[i];
        if (i) v[i]=max(v[i],v[i-1]);
    }
    return Curve(std::move(v));
}

struct Vertex {
    int table, flips, single;
};

struct Geometry {
    int d, n=0, size=1;
    Z z{}, stride{};
    vector<Z> digits;
    vector<vector<int>> byrank;
    vector<I> multiplicity;
    I mass=0;
    explicit Geometry(int count): d(count) {
        assert(d>0 && d<=dim);
        for (int i=0;i<d;++i) {
            z[i]=nextint();
            assert(0<=z[i] && z[i]<=21);
            n+=z[i]; stride[i]=size;
            assert(n<=21);
            size*=z[i]+1;
        }
        assert(size<60000 && n>0);
        digits.resize(size);
        byrank.resize(n+1);
        multiplicity.assign(size,1);
        for (int u=0;u<size;++u) {
            int k=0;
            for (int i=0;i<d;++i) {
                int v=digits[u][i]=u/stride[i]%(z[i]+1);
                k+=v;
                multiplicity[u]*=choose[z[i]][v];
            }
            byrank[k].push_back(u);
            mass+=multiplicity[u];
        }
        assert(mass==(1<<n));
        for (int i=0;i<=n;++i) {
            I weight=0;
            for (int u:byrank[i]) weight+=multiplicity[u];
            assert(weight==choose[n][i]);
        }
    }

    int reflected(int u, int mask) const {
        int v=u;
        for (int i=0;i<d;++i)
            if (mask>>i&1) v+=(z[i]-2*digits[u][i])*stride[i];
        return v;
    }

    pair<I,I> solve(const Table& tab,const Vertex& v,const vector<int>& W) const {
        assert(tab.n==n && int(W.size())==size);
        assert(v.flips>=0 && v.flips<(1<<d) && v.single>=0 && v.single<(1<<d));
        assert(reflected(0,v.single)>=0);
        int m=0;
        for (int i=0;i<d;++i) if (v.single>>i&1) m+=z[i];
        assert(m==tab.m);
        vector<Curve> prev;
        vector<int> ids(size,-1);
        I price=0;
        nstates+=size;
        for (int k=0;k<=n;++k) {
            vector<Curve> now;
            unordered_map<Key,int,Hash> index;
            for (int u:byrank[k]) {
                int to=reflected(u,v.flips);
                assert(reflected(to,v.flips)==u);
                int fee=W[to];
                assert(0<=fee && fee<=unit/5);
                price+=multiplicity[u]*fee;
                Key key{0,fee,{}};
                int h=0;
                for (int i=0;i<d;++i) {
                    int a=digits[u][i];
                    if (!a) continue;
                    int single=(v.single>>i)&1;
                    key.j+=a*single;
                    const int parent=ids[u-stride[i]];
                    assert(parent>=0 && size_t(parent)<prev.size());
                    int tag=2*parent+single;
                    int j=0;
                    for (;j<h;++j) if ((key.prev[j]>>5)==tag) break;
                    if (j==h) key.prev[h++]=tag<<5;
                    key.prev[j]+=a;
                }
                sort(key.prev.begin(),key.prev.begin()+h);
                auto [it,added]=index.emplace(key,int(now.size()));
                if (added) now.push_back(update(key,prev,k,tab));
                ids[u]=it->second;
            }
            nrows+=now.size();
            prev.swap(now);
        }
        assert(prev.size()==1);
        return {price,prev[0].y.back()};
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    for (int n=0;n<=21;++n) {
        choose[n][0]=choose[n][n]=1;
        for (int j=1;j<n;++j) choose[n][j]=choose[n-1][j-1]+choose[n-1][j];
    }
    map<int,Table> tabs;
    vector<int> tariff;
    int cmd;
    while (cin>>cmd) {
        if (cmd==0) {
            cout<<"END "<<nstates<<' '<<nrows<<'\n';
            return 0;
        }
        if (cmd==1) {
            int id=nextint(), n=nextint(), m=nextint(), g=nextint(), use=nextint();
            assert(!tabs.count(id));
            tabs.emplace(id,Table(n,m,g,use));
        } else if (cmd==2) {
            int size=nextint();
            assert(size>0 && size<60000);
            tariff.resize(size);
            for (auto &x:tariff) x=nextint();
        } else if (cmd==3) {
            Geometry shape(nextint());
            int count=nextint();
            assert(count>=1 && count<=4);
            vector<Vertex> jobs(count);
            for (auto &job:jobs) {
                job.table=nextint();job.flips=nextint();job.single=nextint();
            }
            int mode=nextint();
            vector<int> W(shape.size);
            if (mode==0) {
                for (auto &x:W) x=nextint();
            } else if (mode==1) {
                // Collapse the nine classes into four at center one.
                int special=nextint();
                assert(special>=0 && special<4 && shape.d==9 && shape.z[8]==1);
                for (int u=0;u<shape.size;++u) {
                    int loc=0;
                    for (int i=3;i>=0;--i) {
                        int b=(i==special);
                        loc=loc*(shape.z[i]+shape.z[i+4]+b+1)
                                +shape.digits[u][i]+shape.digits[u][i+4]+b*shape.digits[u][8];
                    }
                    W[u]=tariff.at(loc);
                }
            } else if (mode==2) {
                assert(count==4 && shape.d==9 && shape.z[8]==1);
                for (int u=0;u<shape.size;++u) {
                    array<int,3> ranks{};
                    int t=0,j=0;
                    for (int a=0;a<4;++a) {
                        const auto& h=shape.digits[shape.reflected(u,jobs[a].flips)];
                        if (a<3) ranks[a]=clamp(accumulate(h.begin(),h.end(),0),10,16)-10;
                        else {
                            t=min(15,accumulate(h.begin(),h.begin()+8,0));
                            j=h[8];
                        }
                    }
                    sort(ranks.begin(),ranks.end());
                    int loc=(((ranks[0]*7+ranks[1])*7+ranks[2])*2+j)*16+t;
                    W[u]=tariff.at(loc);
                }
            } else throw runtime_error("bad mode");
            I paid=-1;
            for (auto v:jobs) {
                auto [payment,residual]=shape.solve(tabs.at(v.table),v,W);
                if (paid==-1) {paid=payment;cout<<paid;}
                assert(paid==payment);
                cout<<' '<<residual;
            }
            cout<<'\n';
        } else if (cmd==4) {
            int k=nextint(),g=nextint(),h=nextint(),cost=nextint();
            assert(h>=1 && h<=dim && g>=1 && g<=480 && k>0 && k<=21);
            vector<Curve> rows;
            rows.reserve(h);
            Group groups[dim];
            int total=0;
            for (int a=0;a<h;++a) {
                int weight=nextint(),flag=nextint();
                assert(weight>0 && weight<=k && (flag==0||flag==1));
                Values vals(g+1);
                for (I &x:vals) x=nextint();
                rows.emplace_back(std::move(vals));
                groups[a]={&rows.back(),weight,flag==1};
                total+=weight;
            }
            assert(total==k);
            for (I x:continuation(groups,h,k,g,cost)) cout<<x<<' ';
            cout<<'\n';
        } else throw runtime_error("unknown command");
    }
    throw runtime_error("missing terminator");
}
