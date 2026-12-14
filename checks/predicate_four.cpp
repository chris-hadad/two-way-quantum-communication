// Exhaustive four-flag certificate. Compile with C++17, unsigned __int128,
// and assertions enabled.
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <charconv>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <ctime>
#include <limits>
#include <numeric>
#include <set>
#include <system_error>
#include <utility>
#include <vector>

#ifndef CELLS
#define CELLS 32
#endif

namespace {
using namespace std;
using i64 = int64_t;
using u64 = uint64_t;
using u128 = unsigned __int128;
constexpr int D = CELLS;
constexpr int digits = 14;
constexpr int Q = 1 << digits;
constexpr i64 scale = 16LL*D*Q;
static_assert(D >= 2 && D <= 128 && D%2 == 0);
static_assert(16LL*2*D*16*Q < INT32_MAX);
using Clock = chrono::steady_clock;
const auto started = Clock::now();

bool over_budget(int budget) {
    return Clock::now()-started >= chrono::seconds(budget)
        || double(clock())/CLOCKS_PER_SEC >= budget;
}

int incomplete() {
    puts("INCOMPLETE time budget exceeded");
    return 2;
}

bool parse_number(const char* text, int low, int high, int& value) {
    const char* end = text + strlen(text);
    const auto result = from_chars(text, end, value);
    return result.ec == errc{} && result.ptr == end && low <= value && value <= high;
}

// Upper endpoint for Q*log2(n/d). For the normalized significand we use
// outward dyadic rounding at each squaring. All intermediate products fit.
int log_upper(int n, int d) {
    assert(n >= d && d > 0 && n < 65536);
    int b = 0;
    while(n >= 2*d) { d *= 2; ++b; }
    constexpr u64 S = u64(1) << 48;
    u64 x = (u128(n)*S + d-1)/d;
    for(int r=0; r<digits; ++r) {
        assert(S <= x && x <= 2*S);
        x = (u128(x)*x + S-1)/S;
        b *= 2;
        if(x >= 2*S) { x = (x+1)/2; ++b; }
    }
    assert(S <= x && x <= 2*S);
    return b + (x > S);
}

struct alignas(64) Row { int32_t score[2*D]; };
struct Table {
    vector<Row> row;
    array<unsigned,257> offset{};
    Table() {
        set<int> sizes;
        for(int a=1;a<=4;++a) for(int b=1;b<=4;++b)
            for(int c=1;c<=4;++c) for(int d=1;d<=4;++d)
                sizes.insert(a*b*c*d);
        for(int n:sizes) {
            offset[n] = row.size();
            for(int k=0;k<=n;++k) for(int h:{-1,1}) {
                Row r{};
                if((h>0 && k) || (h<0 && k<n)) {
                    int idx=0;
                    for(int u=1-D; u<D; u+=2) {
                        int L = log_upper((D+u)*k+(D-u)*(n-k), D+u*h);
                        assert(0 <= L && L <= 16*Q);
                        for(int j:{u-1,u+1}) r.score[idx++] = (D+j*h)*L;
                    }
                    assert(idx==2*D);
                } else r.score[0] = -1;
                row.push_back(r);
            }
        }
    }
};

using Side = pair<int,int>; // counts of zeros and ones
using Cut = array<Side,2>;
struct Axis {
    vector<vector<Cut>> by_pair;
    vector<Side> sides;
    explicit Axis(int size) {
        set<Side> distinct;
        for(int h=0;h<=size;++h) {
            // Order a mixed pair as 0,1. The other three sites may go anywhere.
            int rest1 = size-h, rest0 = 3-rest1;
            set<Cut> cuts;
            for(int a=0;a<=rest0;++a) for(int b=0;b<=rest1;++b) {
                Side left{a+(h<2),b+(h==2)};
                Side right{5-size-left.first,size-left.second};
                if(h!=1 && right<left) swap(left,right);
                cuts.insert({left,right});
                distinct.insert(left);
                distinct.insert(right);
            }
            by_pair.emplace_back(cuts.begin(),cuts.end());
        }
        sides.assign(distinct.begin(),distinct.end());
        assert(sides.size()==(size==1 ? 8 : 10));
    }
    int id(Side s) const {
        auto it = lower_bound(sides.begin(),sides.end(),s);
        assert(it!=sides.end() && *it==s);
        return int(it-sides.begin());
    }
};

int bit(int w,int i) { return (w>>(3-i))&1; }
using Four = array<int,4>;
vector<int> predicates(int k) {
    vector<array<int,16>> perms;
    Four p{{0,1,2,3}};
    do {
        bool ok=true;
        for(int i=0;i<4;++i) ok &= (i<k)==(p[i]<k);
        if(!ok) continue;
        array<int,16> map{};
        for(int w=0;w<16;++w) for(int i:p) map[w]=2*map[w]+bit(w,i);
        perms.push_back(map);
    } while(next_permutation(p.begin(),p.end()));
    vector<char> covered(65536,0);
    vector<int> out;
    // Normalize output by fixing bit 0 to zero, then mark a full orbit.
    for(int mask=0;mask<65536;mask+=2) {
        if(covered[mask]) continue;
        out.push_back(mask);
        for(const auto& map:perms) {
            int image=0;
            for(int i=0;i<16;++i) image |= ((mask>>i)&1)<<map[i];
            assert(!(image&1) && image>=mask);
            covered[image] = covered[image^65535] = 1;
        }
    }
    assert(count(covered.begin(),covered.end(),1)==65536);
    const int expected[]={1992,6528,9344,6528,1992};
    assert(out.size()==size_t(expected[k]));
    return out;
}

struct Group {
    Four key{};
    array<int,16> labels{};
    vector<array<uint16_t,16>> cuts;
};

struct Geometry {
    vector<Group> groups;
    vector<uint16_t> lo,hi;
    vector<int> size;
    int N=0, ncuts=0;
    explicit Geometry(int k) {
        vector<Axis> axes;
        int total_groups=1;
        N=1;
        for(int i=0;i<4;++i) {
            axes.emplace_back(i<k?1:2);
            N *= axes.back().sides.size();
            total_groups *= axes.back().by_pair.size();
        }
        assert(N<=10000);
        lo.resize(256*N);
        hi.resize(256*N);
        size.resize(N);
        for(int id=0;id<N;++id) {
            int rem=id;
            array<Side,4> box;
            for(int i=3;i>=0;--i) {
                int radix=axes[i].sides.size();
                box[i]=axes[i].sides[rem%radix];
                rem/=radix;
            }
            int count[16]={};
            for(int w=0;w<16;++w) {
                count[w]=1;
                for(int i=0;i<4;++i)
                    count[w] *= bit(w,i) ? box[i].second : box[i].first;
            }
            size[id]=accumulate(count,count+16,0);
            for(int m=1;m<256;++m) {
                int prev=m&(m-1), changed=0;
                for(int bit=m^prev; bit>1; bit>>=1) ++changed;
                lo[m*N+id]=lo[prev*N+id]+count[changed];
                hi[m*N+id]=hi[prev*N+id]+count[changed+8];
            }
            assert(lo[255*N+id]+hi[255*N+id]==size[id]);
        }
        for(int key=0;key<total_groups;++key) {
            Group g;
            int rem=key, nc=1;
            for(int i=3;i>=0;--i) {
                int radix=axes[i].by_pair.size();
                g.key[i]=rem%radix;
                rem/=radix;
                nc*=axes[i].by_pair[g.key[i]].size();
            }
            for(int v=0;v<16;++v) for(int i=0;i<4;++i)
                g.labels[v]=2*g.labels[v]+(g.key[i]==1?bit(v,i):g.key[i]/2);
            for(int cut=0;cut<nc;++cut) {
                int r=cut;
                array<Cut,4> cs;
                for(int i=3;i>=0;--i) {
                    const auto& opts=axes[i].by_pair[g.key[i]];
                    cs[i]=opts[r%opts.size()];
                    r/=opts.size();
                }
                array<uint16_t,16> ids{};
                for(int v=0;v<16;++v) for(int i=0;i<4;++i)
                    ids[v]=ids[v]*axes[i].sides.size()+axes[i].id(cs[i][bit(v,i)]);
                g.cuts.push_back(ids);
            }
            ncuts+=nc;
            groups.push_back(std::move(g));
        }
        int expected=1;
        for(int i=0;i<4;++i) expected*=i<k?7:11;
        assert(ncuts==expected);
    }
};

struct Price {
    i64 num=-1,den=1;
    int a=0,b=0,mask=0,k=0;
    Four key{};
    bool operator<(const Price& other) const {
        return num*other.den < other.num*den;
    }
    bool pass() const {return 25*num < 132*den*scale;}
    i64 flag_denominator() const {return 4*den*scale;}
    void print(const char* status) const {
        const i64 divisor = gcd(num,flag_denominator());
        printf("%s k=%d mask=%04x key=%d%d%d%d ticks=%d,%d upper_per_flag=%lld/%lld\n",
            status,k,static_cast<unsigned>(mask),key[0],key[1],key[2],key[3],a,b,
            (long long)(num/divisor),(long long)(flag_denominator()/divisor));
    }
};

struct Counts {
    i64 masks=0,groups=0,cuts=0,unresolved=0;
    void print() const {
        printf("cumulative masks=%lld groups=%lld cuts=%lld unresolved=%lld\n",
            (long long)masks,(long long)groups,(long long)cuts,(long long)unresolved);
    }
};

struct ClassResult {
    Price worst;
    Counts cumulative;
    vector<Price> unresolved;
};

Price intercept(const Row& maxima) {
    int m[D+1];
    m[0]=maxima.score[0]; m[D]=maxima.score[2*D-1];
    for(int j=1;j<D;++j) m[j]=max(maxima.score[2*j-1],maxima.score[2*j]);
    Price result;
    result.num=m[D/2];
    for(int i=0;i<D/2;++i) for(int l=D/2+1;l<=D;++l) {
        int a=2*i-D, b=2*l-D;
        i64 n=i64(b)*m[i]-i64(a)*m[l];
        if(n*result.den>result.num*(b-a)) {
            result.num=n; result.den=b-a; result.a=a; result.b=b;
        }
    }
    // Independently verify a feasible slope against both sides of every cell.
    i64 sn=0,sd=0;
    for(int j=2;j<=D;j+=2) {
        i64 q=i64(m[(j+D)/2])*result.den-result.num;
        if(!sd || sn*j<q*sd) {sn=q;sd=j;}
    }
    for(int i=0;i<2*D;++i) {
        int j=2*((i+1)/2)-D;
        assert(i64(maxima.score[i])*result.den*sd<=result.num*sd+j*sn);
    }
    return result;
}

Row all_cuts(int mask, const Group& group, const vector<const Row*>& by_box) {
    int h[16];
    for(int v=0;v<16;++v) h[v]=(mask>>group.labels[v])&1;
    Row best{};
    for(const auto& cut:group.cuts) {
        Row sums{};
        for(int v=0;v<16;++v) {
            const Row& r=*by_box[2*cut[v]+h[v]];
            assert(r.score[0]>=0);
            for(int i=0;i<2*D;++i) sums.score[i]+=r.score[i];
        }
        for(int i=0;i<2*D;++i) best.score[i]=max(best.score[i],sums.score[i]);
    }
    return best;
}
} // namespace

int main(int argc, char** argv) {
    setvbuf(stdout,nullptr,_IOLBF,0);
    int limit=0,only=-1,budget=300;
    if(argc>4 || (argc>1 && !parse_number(argv[1],0,numeric_limits<int>::max(),limit))
        || (argc>2 && !parse_number(argv[2],-1,4,only))
        || (argc>3 && !parse_number(argv[3],1,380,budget))) {
        fputs("Use predicate_four [limit [only [budget_seconds]]]\n"
              "A limit of 0 checks all masks. Use -1 for all classes or 0 through 4.\n"
              "The budget must be 1 through 380 seconds.\n",stderr);
        return 3;
    }
    Table tab;
    Price worst;
    Counts counts;
    vector<ClassResult> results;
    printf("D=%d Q=%d limit=%d only=%d\n",D,Q,limit,only);
    for(int k=0;k<=4;++k) {
        if(only!=-1 && k!=only) continue;
        Geometry geo(k);
        auto reps=predicates(k);
        vector<const Row*> lookup(2*geo.N);
        ClassResult result;
        int n=0;
        for(int mask:reps) {
            if(limit && n==limit) break;
            if(over_budget(budget)) return incomplete();
            ++n; ++counts.masks;
            for(int i=0;i<geo.N;++i) {
                int pos=geo.lo[(mask&255)*geo.N+i]+geo.hi[(mask>>8)*geo.N+i];
                const Row* r=tab.row.data()+tab.offset[geo.size[i]]+2*pos;
                lookup[2*i]=r;
                lookup[2*i+1]=r+1;
            }
            Price max_mask;
            for(const auto& g:geo.groups) {
                Price p=intercept(all_cuts(mask,g,lookup));
                if(max_mask<p) {
                    max_mask=p;
                    max_mask.key=g.key;
                    max_mask.mask=mask;
                    max_mask.k=k;
                }
            }
            if(!max_mask.pass()) {
                ++counts.unresolved;
                result.unresolved.push_back(max_mask);
            }
            if(result.worst<max_mask) result.worst=max_mask;
            counts.groups+=geo.groups.size();
            counts.cuts+=geo.ncuts;
        }
        if(worst<result.worst) worst=result.worst;
        result.cumulative=counts;
        results.push_back(std::move(result));
    }
    if(over_budget(budget)) return incomplete();

    // Only print class details after the selected sweep finishes, so a
    // time-budget exit has the same output at every interruption point.
    for(const auto& result:results) {
        for(const auto& unresolved:result.unresolved) unresolved.print("UNRESOLVED");
        result.worst.print("MAX_CLASS");
        result.cumulative.print();
    }
    const bool exhaustive = limit==0 && only==-1;
    if(exhaustive) {
        assert(counts.masks==26384 && counts.groups==1038792 && counts.cuts==174799760);
    }
    if(counts.unresolved) {
        puts("INCONCLUSIVE the grid did not certify the threshold");
        return 1;
    }
    if(!exhaustive) {
        worst.print("SUBSET_MAX");
    } else if(D==32) {
        assert(worst.num*3407872==4491473*worst.flag_denominator());
        worst.print("FULL_MAX");
    } else {
        worst.print("CUSTOM_GRID_MAX");
    }
    return 0;
}
