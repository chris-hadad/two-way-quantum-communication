// Integer sums on groups of identical axes. C++17, no floating point.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using I = int64_t;
constexpr int N = LEN;
static_assert(N==9 || N==11);
constexpr int levels=11;
constexpr I LIMIT = N==9 ? 3269000000LL: 13400000000LL;
int chooseN[13][13];

void check(bool ok, const string& why) {
    if (!ok) throw runtime_error(why);
}
template<typename T> T read() {
    T value;
    if (!(cin >> value)) throw runtime_error("truncated input");
    return value;
}
I price() {
    I p = read<I>();
    check(p >= 0 && p <= 1000000000LL, "price out of range");
    return p;
}
I exact(I v, int n) {
    if (n <= 0 || v % n) throw runtime_error("noninteger marginal");
    return v/n;
}
int power(int a, int n) {
    int x = 1;
    for (int i = 0; i < n; ++i) x *= a;
    return x;
}
struct Axis {
    int a, b, c, d;
    int code() const {return 1000*a + 100*b + 10*c + d;}
};
using Layout = array<int, N>;
vector<Axis> alphabet;
string name(const Layout& t) {
    string s;
    for (int i : t) s += to_string(alphabet[i].code());
    return s;
}
struct Group {
    Axis axis;
    int first, n, hot;
    struct Option {int volume, proxy, multiplicity, room, warm;};
    Option choices[N+1];
};
struct Cube {
    Group groups[N]{};
    int g = 0;
    int highs[N]{};
    explicit Cube(const Layout& t, int mask = 0) {
        for (int i = 0; i < N; ++i) {
            int h = mask >> (2*i) & 3;
            if (!i || t[i] != t[i-1] || h != groups[g-1].hot) {
                auto& group = groups[g++];
                group.first = i;
                group.n = 0;
                group.axis = alphabet[t[i]];
                group.hot = h;
            }
            groups[g-1].n++;
        }
        for (int i = 0; i < g; ++i) {
            auto& group = groups[i];
            auto [a,b,c,d] = group.axis;
            int n = group.n;
            for (int h = 0; h <= n; ++h) {
                int l = n-h;
                group.choices[h] = {power(a,l)*power(b,h), power(c,l)*power(d,h),
                    chooseN[n][h], (a>c)*l + (b>d)*h, (group.hot&1)*l + (group.hot>>1)*h};
            }
        }
    }
    template<class F> void visit(F& fn, int i = 0, int b = 1, int m = 1,
                                 int w = 1, int n = 0, int h = 0) {
        if (i == g) {
            if (b >= (N==9?2916:18000)) fn(min(N==9?5832:34992,b),N==9?clamp(m,1536,8748):clamp(m,9216,55296),w,n,h);
            return;
        }
        for (int k = 0; k <= groups[i].n; ++k) {
            highs[i] = k;
            auto z = groups[i].choices[k];
            visit(fn,i+1,b*z.volume,m*z.proxy,w*z.multiplicity,n+z.room,h+z.warm);
        }
    }
};

// The singleton and pair sums need only first and second moments of
// the high counts. Keep weights integral until division by orbit size.
struct Pair {
    int j = -1, k = -1, fixed = 0, high = 0;
    Pair() = default;
    Pair(int u, int v) : j(min(u,v)), k(max(u,v)) {
        fixed = (1 << (j/2)) | (1 << (k/2));
        high = ((j&1) << (j/2)) | ((k&1) << (k/2));
    }
};

// First equal-axis permutations, then their stabilizer after fixing p.
// A bucket supplies its first two distinct positions as representatives.
template<class F>
void each_pair(const Cube& c, Pair p, F visit) {
    struct Bucket {int count = 0, first = 0, second = 0, low = 0;};
    Bucket buckets[N]{};
    int n = 0;
    for (int i = 0; i < c.g; ++i) {
        int index[3] = {-1,-1,-1};
        auto& group = c.groups[i];
        for (int j = group.first; j < group.first+group.n; ++j) {
            int color = (p.fixed >> j & 1) ? 1+(p.high >> j & 1) : 0;
            if (index[color] < 0) index[color] = n++;
            Bucket& b = buckets[index[color]];
            if (b.count == 0) b.first = j;
            if (b.count == 1) b.second = j;
            ++b.count;
            b.low = 0;
        }
    }
    for (int i = 0; i < n; ++i) for (int j = 0; j <= i; ++j) {
        auto a = buckets[i], b = buckets[j];
        if (i == j && a.count < 2) continue;
        for (int x = a.low; x <= 1; ++x) for (int y = b.low; y <= (i == j ? x : 1); ++y) {
            Pair q(2*a.first+x,2*(i == j ? a.second : b.first)+y);
            if (p.fixed == q.fixed && (p.high == q.high || (p.high ^ q.high)==p.fixed)) continue;
            int multiplicity = i == j ? a.count*(a.count-1)/(x == y ? 2 : 1) : a.count*b.count;
            visit(q,multiplicity);
        }
    }
}

using Row = array<I,9>;
Row coefficients(Row q) {
    auto [ss,sl,sx,ls,ll,lx,xs,xl,xx] = q;
    return {xx,sx-xx,lx-xx,xs-xx,xl-xx,
            ss-sx-xs+xx,sl-sx-xl+xx,ls-lx-xs+xx,ll-lx-xl+xx};
}
struct Joint {
    Row values[1 << N];
    int index[1 << N];
    I labeled = 0, tries = 0, maximum = -1;
    Pair left, right;
    // Transform the price tensor into sums conditional on fixed high
    // sites. A k-site condition in a group has C(n-k,h-k) extensions.
    template<class Lookup> void build(Cube& c, Lookup lookup) {
        int step[N], size = 1;
        for (int i = 0; i < c.g; ++i) {
            step[i] = size;
            auto& g = c.groups[i];
            for (int j = g.first; j < g.first+g.n; ++j) index[1 << j] = size;
            size *= 1+g.n;
        }
        index[0] = 0;
        for (int v = 1; v < (1 << N); ++v)
            index[v] = index[v & (v-1)] + index[v & -v];
        fill_n(values,size,Row{});
        auto assign = [&](int b, int m, int, int n, int h) {
            int z = 0;
            for (int i = 0; i < c.g; ++i) z += step[i]*c.highs[i];
            values[z] = coefficients(lookup(b,m,n,h));
        };
        c.visit(assign);
        for (int i = 0; i < c.g; ++i) {
            int n = c.groups[i].n, s = step[i];
            for (int start = 0; start < size; start += (n+1)*s) {
                for (int k = 0; k < n; ++k) for (int h = k+1; h <= n; ++h) {
                    int weight = chooseN[n-k][h-k];
                    for (int u = 0; u < s; ++u) {
                        Row& a = values[start+k*s+u];
                        const Row& b = values[start+h*s+u];
                        for (int j = 0; j < 9; ++j) a[j] += weight*b[j];
                    }
                }
            }
        }
    }
    I sum(int col, int sites, int high) const {
        int low = sites ^ high;
        I ans = 0;
        for (int u = low; ; u = (u-1)&low) {
            I term = values[index[u | high]][col];
            ans += __builtin_parity(unsigned(u)) ? -term : term;
            if (!u) return ans;
        }
    }
    I cross(int col, int common, int sites, int a, int b) const {
        return ((a ^ b)&common) ? 0 : sum(col,sites,a | b);
    }
    I evaluate(Pair p, Pair q) const {
        int a = p.high, b = p.fixed ^ a, x = q.high, y = q.fixed ^ x;
        int common = p.fixed & q.fixed, sites = p.fixed | q.fixed;
        I value = values[0][0] + sum(2,p.fixed,b) + sum(4,q.fixed,y)
                + cross(8,common,sites,b,y);
        if (p.fixed) value += sum(1,p.fixed,a) + cross(6,common,sites,a,y);
        if (q.fixed) value += sum(3,q.fixed,x) + cross(7,common,sites,b,x)
                            + cross(5,common,sites,a,x);
        return value;
    }
    void add(Pair p, Pair q, int weight) {
        I value = evaluate(p,q);
        if (value < 0) throw runtime_error("negative joint sum");
        if (value > maximum) {maximum = value; left = p; right = q;}
        ++tries;
        labeled += weight;
    }
    void run(const Cube& c) {
        each_pair(c,Pair{},[&](Pair p, int np) {
            each_pair(c,p,[&](Pair q, int nq) { add(p,q,np*nq); });
        });
        int p = 2*N*(N-1);
        check(labeled == p*(p-2), "joint orbit mismatch");
    }
};

Layout read_layout() {
    Layout t;
    int last = 0;
    for (int& i : t) {
        int code = read<int>();
        while (last < int(alphabet.size()) && alphabet[last].code() != code) ++last;
        check(last < int(alphabet.size()), "unknown or unsorted axis");
        i = last;
    }
    return t;
}
using Prices = map<array<int,4>,Row>;
Prices read_prices() {
    int rows = read<int>();
    check(rows > 0, "no joint rows");
    Prices prices;
    for (int i = 0; i < rows; ++i) {
        array<int,4> key;
        for (int& x : key) x = read<int>();
        Row row;
        for (I& v : row) v = price();
        check(prices.emplace(key,row).second, "duplicate joint row");
    }
    return prices;
}
void calculate(Joint& joint, const Layout& t, int mask, const Prices& prices, bool paired=false) {
    check(mask >= -1 && mask < 1 << (2*N), "bad hot mask");
    Cube c(t,max(0,mask));
    joint.build(c,[&](int b,int m,int n,int h) {
        if (paired) {
            check(N==9,"unexpected adjacent price");
            h=-2;
            n=0;
            for (int i=c.g-1;i>=0;--i) n=n*10+c.highs[i];
        } else if (mask == -1 || m==(N==9?1536:9216)||m==(N==9?8748:55296)) n=h=-1;
        auto row = prices.find({b,m,n,h});
        if (row == prices.end()) throw runtime_error("missing joint price");
        return row->second;
    });
    joint.run(c);
}

using Band = pair<Layout,int>;
using Three = array<I,3>;
using Masses = array<Three,levels>;
map<pair<int,int>,Masses> simple;
Prices joint[levels];
set<Band> missing;
I active=0, classes=0, attempts=0, jointCases=0, placements=0, layouts=0;
I peakSingle=-1, peakJoint=-1;
set<pair<int,int>> seen;

struct Moments {
    I base=0, a=0, x=0;
    I sa[N]{}, sx[N]{}, both[N][N]{};
    void update(const Cube& c, int weight, const Three& v) {
        auto [s,l,mixed]=v;
        base+=l*weight;
        I d=(s-l)*weight, e=(mixed-l)*weight;
        a+=d;
        x+=e;
        for (int i=0;i<c.g;i++) {
            int h=c.highs[i];
            if (!h) continue;
            sa[i]+=d*h;
            sx[i]+=e*h;
            I z=(d-2*e)*h;
            for (int j=0;j<i;j++) both[i][j]+=z*c.highs[j];
            both[i][i]+=z*(h-1);
        }
    }
    I maximum(const Cube& c) {
        I best=-1;
        int count=0;
        for (int i=0;i<c.g;i++) {
            auto& gi=c.groups[i];
            sa[i]=exact(sa[i],gi.n);
            sx[i]=exact(sx[i],gi.n);
            for (int j=0;j<=i;j++) {
                auto& gj=c.groups[j];
                if (i==j && gi.n<2) continue;
                I term=exact(both[i][j],gi.n*(gj.n-(i==j)));
                for (int y=0;y<=1;y++) for (int z=0;z<=(i==j?y:1);z++) {
                    I d=term, hi=sa[i]-2*sx[i], hj=sa[j]-2*sx[j];
                    if (!y && !z) d+=a-2*x-hi-hj;
                    else if (!y) d=hj-d;
                    else if (!z) d=hi-d;
                    I total=base+(y?sx[i]:x-sx[i])+(z?sx[j]:x-sx[j])+d;
                    if (total<0) throw runtime_error("negative first sum");
                    best=max(best,total);
                    count+=i==j ? gi.n*(gi.n-1)/(y==z?2:1) : gi.n*gj.n;
                    attempts++;
                }
            }
        }
        check(count==2*N*(N-1),"first orbit mismatch");
        return best;
    }
};

void screen(const Layout& t) {
    ++layouts;
    Cube c(t);
    Moments moments[levels];
    auto visit=[&](int b,int m,int w,int,int) {
        ++classes;
        active+=w;
        auto key=make_pair(b,m);
        seen.insert(key);
        const auto& cols=simple.at(key);
        for (int j=0;j<levels;j++) moments[j].update(c,w,cols[j]);
    };
    c.visit(visit);
    for (int j=0;j<levels;j++) {
        I v=moments[j].maximum(c);
        if (v<=LIMIT) {
            peakSingle=max(peakSingle,v);
            continue;
        }
        ++jointCases;
        Joint detail;
        calculate(detail,t,-1,joint[j]);
        placements+=detail.tries;
        if (detail.maximum<=LIMIT) peakJoint=max(peakJoint,detail.maximum);
        else check(missing.emplace(t,j).second,"duplicate failure");
    }
}

void enumerate(Layout& a,int i=0,int first=0) {
    if (i==N) {screen(a);return;}
    for (int j=first;j<int(alphabet.size());j++) {
        a[i]=j;
        enumerate(a,i+1,j);
    }
}
void global_tables() {
    int keys=N==9?74:87;
    for (int j=0;j<levels;j++) {
        set<pair<int,int>> added;
        check(read<int>()==keys,"basic size");
        for (int k=0;k<keys;k++) {
            int b=read<int>(),m=read<int>();
            auto key=make_pair(b,m);
            check(added.insert(key).second,"duplicate basic price");
            simple[key][j]={price(),price(),price()};
        }
        check(int(simple.size())==keys,"inconsistent basic keys");
        joint[j]=read_prices();
        check(int(joint[j].size())==keys,"joint size");
        for (auto [b,m]:added)
            check(joint[j].count({b,m,-1,-1})==1,"joint keys");
    }
}

void detailed() {
    int count=read<int>();
    check(count>=0 && count==int(missing.size()),"wrong number of fallback cases");
    for (int j=0;j<count;j++) {
        auto t=read_layout();
        int band=read<int>();
        check(missing.erase({t,band})==1,"unexpected fallback");
        int mode=read<int>();
        check(-1<=mode && mode<=2,"invalid mode");
        int size=read<int>();
        check(size>0 && size<=100000,"fallback length");
        for (int item=0;item<size;item++) {
            int mask=read<int>();
            Joint full;
            calculate(full,t,mask,read_prices(),mode==2);
            cout<<"case "<<j<<" "<<item<<" "<<full.tries<<" "<<full.maximum<<"\n";
        }
    }
    check(missing.empty(),"untested fallback");
}

int main(int argc,char**) try {
    check(argc==1,"unexpected argument");
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    for (int i = 0; i <= N; ++i) {
        chooseN[i][0] = chooseN[i][i] = 1;
        for (int j = 1; j < i; ++j) chooseN[i][j] = chooseN[i-1][j-1]+chooseN[i-1][j];
    }
    for (int a : {1,2}) for (int c = 1; c <= a; ++c)
        for (int d = 1; d <= 5-a; ++d) alphabet.push_back({a,5-a,c,d});
    global_tables();
    Layout t{};
    enumerate(t);
    check(seen.size()==simple.size() && layouts==(N==9?48620:167960),"screen coverage");
    cout<<"stages "<<N<<" "<<layouts<<" "<<classes<<" "<<active<<" "<<attempts
        <<" "<<peakSingle<<" "<<jointCases<<" "<<placements<<" "<<peakJoint
        <<" "<<missing.size()<<"\n";
    detailed();
    string extra;
    check(!(cin>>extra) && cin.eof(),"invalid ending");
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<'\n';
    return 2;
}
