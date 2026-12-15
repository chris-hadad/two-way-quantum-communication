// Independent finite verifier. Floating point proposes tangents only.
#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {
using I = int64_t;
using W = __int128;
using U = unsigned __int128;
constexpr I F = I(1)<<54, unit=1000000000000LL, A=31500000000LL;
constexpr int ends[6][2]={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
using Four=std::array<I,4>;
struct Pair { I x,y; };
struct Bound { I lo,hi; };
[[noreturn]] void fail(const std::string& s) {throw std::runtime_error(s);}
I up(U v,I den) {return I((v+den-1)/den);}
I floor_rat(I n,I den=unit) {return I(U(n)*F/den);}
I ceil_rat(I n,I den=unit) {return up(U(n)*F,den);}
I downmul(I a,I b){return I((U(a)*b)>>54);}
I upmul(I a,I b){return I((U(a)*b+F-1)>>54);}

// ln(n/d), 1 <= n/d <= 2. atanh tail < 1/F.
Bound mantissa(I n,I d) {
    I x=floor_rat(n-d,n+d), y=ceil_rat(n-d,n+d);
    I a=x, b=y, xx=downmul(x,x), yy=upmul(y,y), lo=0,hi=0;
    for (int i=1;i<=35;i+=2) {
        lo+=a/i; hi+=(b+i-1)/i;
        a=downmul(a,xx); b=upmul(b,yy);
    }
    return {2*lo,2*hi+1};
}
const Bound ln2=mantissa(2,1);
Bound loss(I n,I d) { // -ln(n/d), 0 < n <= d <= 15F
    if (n==d) return {0,0};
    int k=0;
    while (n<d) {n*=2; ++k;}
    auto m=mantissa(n,d);
    return {std::max<I>(0,k*ln2.lo-m.hi), k*ln2.hi-m.lo};
}
// Alternating exp(-n/d) polynomial of order m, with directed operations.
Bound exp_poly(I n,I d,int m) {
    Bound b{F,F};
    for (I i=m;i;--i) b={F-up(U(n)*b.hi,d*i), F-I(U(n)*b.lo/(d*i))};
    return b;
}
constexpr I lambdaScaled=200000000000LL; // lambda
const I d0lo=exp_poly(A,lambdaScaled,15).lo, d0hi=exp_poly(A,lambdaScaled,14).hi;
const I d0cost=loss(F-d0lo,F).lo;
const I Af=ceil_rat(A);

// Fixed point log table and certified residual ln(1+s), 0 <= s < 1/2048.
constexpr int bits=11;
constexpr I M=1<<bits;
struct Entry {I lo,hi,inv;};
std::array<Entry,M> make_table(){
    std::array<Entry,M> a{};
    for(I j=0;j<M;++j) {
        auto m=mantissa(M+j,M);
        a[j]={m.lo,m.hi,floor_rat(M,M+j)};
    }
    return a;
}
const auto tab=make_table();
template<bool upper=true> I fastloss(I n,int power=54) { // n/2^power in (0,1)
    int p=63-__builtin_clzll(n);
    I m=n<<(54-p), j=(m-F)>>(54-bits);
    auto t=tab[j];
    I s=downmul(m-F-j*(F/M),t.inv);
    // True residual times F lies in [s, s+2].
    if constexpr (upper) {
        I v=upmul(s,s), w=downmul(downmul(s,s),s);
        I lower=s-(v+1)/2+w/3-(upmul(v,v)+3)/4;
        return (power-p)*ln2.hi-t.lo-lower;
    } else {
        s+=2;
        I v=downmul(s,s), w=upmul(upmul(s,s),s);
        return (power-p)*ln2.lo-t.hi-(s-v/2+(w+2)/3);
    }
}

I dyadic(double p) {
    if (!(p>0)) return 1;
    if (p>=1) return F-1;
    return std::clamp<I>(I(F*p),1,F-1);
}
Pair normal(I t,I k=0) {return {fastloss(t)+k,fastloss(F-t)+k};}
Pair hl_price(I t,I r,I z) {
    if (!z) return normal(t);
    if (r<d0hi) return {fastloss(r)+z,fastloss(F-r)};
    auto b=normal(t);
    I x=fastloss(r), y=fastloss(F-r);
    return {std::max(b.x,x+(x+4)/5+z-floor_rat(A)),
            std::max(b.y,y+(y+4)/5-d0cost/5)};
}
Pair ll_price(I t,I r,I k) {
    auto b=normal(t,k);
    if (k==Af) return b;
    I x=fastloss(r), y=fastloss(F-r), v=std::max<I>(0,fastloss<false>(F+r,55));
    I a=std::max(b.x, x+Af+(x+4)/5-2*v/5);
    return {a,std::max({a,b.y,y+Af-(v+ln2.lo)/5})};
}

struct Leaf {
    I z,b,c;
    Four beta;
    Pair h[6][4]; // includes factor 6 K
};
using Fields=std::array<I,43>;
Leaf decode(const Fields& a) {
    for(int i=0;i<3;++i) if(a[i]>A) fail("bad tilt");
    Leaf l{};
    l.z=a[0]; l.b=a[1]; l.c=a[2];
    for(int u=0;u<4;++u) {
        if(a[u+3]>80*unit) fail("bad beta");
        l.beta[u]=a[u+3];
    }
    I H[4][16][4]={};
    int index=7;
    for(int v=0;v<4;++v) {
        int x[3],i=0;
        for(int u=0;u<4;++u) if(u!=v) x[i++]=u;
        for(int B:{3,5,6,7}) {
            int S=0;
            for(int j=0;j<3;++j) if(B&(1<<j)) S|=1<<x[j];
            I total=0;
            for(int u=0;u<4;++u) if(S&(1<<u)) {
                I p=a[index++];
                if(!p || p>unit) fail("bad h");
                total+=p;
                H[v][S][u]=up(U(loss(p,unit).hi)*10036,10000);
            }
            if(total!=unit) fail("h row sum");
        }
    }
    for(int e=0;e<6;++e) {
        int u=ends[e][0],v=ends[e][1],m=0;
        for(int S=1;S<16;++S) if ((S>>u&1) && !(S>>v&1))
            l.h[e][m++]={(u?1:2)*H[v][S][u],(u?1:4)*H[u][15^S][v]};
    }
    return l;
}

// Proposal only. At the same slope difference (log odds), the LL sharp
// tangent has odds 1/(a*g), g^5(2+a*g)=1. Approximate that root.
double ll_g(double a) {
    double g=.87055-.062*a;
    for(int i=0;i<3;++i) {
        double h=g*g; h*=h;
        g-=(h*g*(2+a*g)-1)/(h*(10+6*a*g));
    }
    return g;
}
const double odds=std::log(double(d0lo)/(F-d0lo));
// Approximate log odds where the ordinary and sharp lines coincide.
double cross(I k,bool hl) {
    if (k==A) return 64;
    if (hl&&!k) return 0;
    double lo=hl?odds:0,hi=40,x=double(k)/unit;
    for (int i=0;i<60;++i) {
        double mid=(lo+hi)/2, a=std::exp(-mid), d;
        if(hl) {
            double y=std::exp(-(mid+.2*odds+x)/1.2);
            d=1.2*std::log1p(y)+x-.0315-std::log1p(a);
        } else {
            double y=a*ll_g(a);
            d=.8*std::log1p(y)+.4*std::log1p(y*.5)+.0315-std::log1p(a)-x;
        }
        if(hl?d>0:d<0) lo=mid; else hi=mid;
    }
    return (lo+hi)/2;
}
struct Prices {
    I z,b,c;
    double hz,ch,cb,cc;
    Four base;
    explicit Prices(const Leaf& l):z(ceil_rat(l.z)),b(ceil_rat(l.b)),c(ceil_rat(l.c)),
            hz(double(l.z)/unit),ch(cross(l.z,true)),cb(cross(l.b,false)),cc(cross(l.c,false)) {
        for(int i=0;i<4;++i) base[i]=6*floor_rat(l.beta[i]);
    }
    // Propose points and obtain certified loss uppers; θ = log odds.
    Pair price(int e,double theta) const {
        if(e<3) {
            I t=dyadic(1/(1+std::exp(-theta)));
            if (!z) return normal(t);
            if (theta<=odds) return {fastloss(t)+z,fastloss(F-t)};
            double sharp=1.2*theta-.2*odds-hz;
            double m=std::min(sharp,std::max(ch,theta));
            I r=sharp==m?t:dyadic(1/(1+std::exp(-(m+.2*odds+hz)/1.2)));
            return hl_price(m==theta?t:dyadic(1/(1+std::exp(-m))),r,z);
        }
        I k=e==3?b:c;
        double m=std::abs(theta),a=std::exp(-m),crit=e==3?cb:cc;
        I t=dyadic(1/(1+a));
        Pair d;
        if(k==Af) d=normal(t,Af);
        else if(m<=crit) {
            d=ll_price(t,std::max<I>(F/2,dyadic(1/(1+a*ll_g(a)))),k);
        } else {
            double sharp=m-.2*std::log(2+a), y=std::exp(-std::max(crit,sharp));
            I r=sharp>=crit?t:dyadic(1/(1+y*ll_g(y)));
            d=ll_price(dyadic(1/(1+y)),std::max<I>(F/2,r),k);
        }
        if(theta<0) std::swap(d.x,d.y);
        return d;
    }
};

struct Audit {
    uint64_t masks=0,steps=0;
    int bad=-1;
    double gap=0;
};
bool verify_prices(const Leaf& l,Audit& audit) {
    Prices p(l);
    // Reuse already proved tangents within this leaf for the first trials.
    // The bin is only a proposal. Every integer mask sum is still checked.
    constexpr int resolution=128,span=24*resolution;
    Pair cache[3][2*span+1]={};
    for(int mask=0;mask<4096;++mask) {
        Four cap=p.base;
        for(int e=0;e<6;++e) {
            Pair h=l.h[e][(mask>>(2*e))&3];
            cap[ends[e][0]]-=h.x;
            cap[ends[e][1]]-=h.y;
        }
        double w[4];
        for(int u=0;u<4;++u) w[u]=(u?.6931471805599453:0)-double(cap[u])/(6*F);
        ++audit.masks;
        for(int it=0;;++it) {
            Four slack=cap;
            ++audit.steps;
            for(int e=0;e<6;++e) {
                int u=ends[e][0],v=ends[e][1];
                double theta=w[u]-w[v];
                Pair d;
                if(it<5 && std::abs(theta)<24) {
                    int key=span+int(theta*resolution);
                    auto& entry=cache[e<3?0:e==3?1:2][key];
                    if(!entry.x) entry=p.price(e,theta);
                    d=entry;
                } else d=p.price(e,theta);
                slack[u]-=(u?1:2)*d.x;
                slack[v]-=(u?1:4)*d.y;
            }
            I worst=*std::min_element(slack.begin(),slack.end());
            if(worst>=0) break;
            if(it>=4096) {
                audit.bad=mask;
                audit.gap=double(worst)/(6*F);
                return false;
            }
            double step=1.25;
            // Crossing two supporting lines can pin an edge's price across
            // a whole interval of odds. Occasionally extrapolate across it.
            if(it%32==31 && it<1024) {
                double spread=(double(*std::max_element(slack.begin(),slack.end()))-double(worst))/(6*F);
                if(spread>1e-8 && spread<.001) step=.08/spread;
            }
            for(int u=0;u<4;++u) w[u]-=step*(double(slack[u])-double(worst))/(6*F);
        }
    }
    return true;
}

constexpr I D=I(6)<<55;
using Cell=std::array<Four,4>;
constexpr Cell root={{{D,0,0,0},{0,D,0,0},{0,D/2,D/2,0},{0,D/3,D/3,D/3}}};
Four midpoint(const Four& a,const Four& b) {
    Four q;
    for(int i=0;i<4;++i) q[i]=(a[i]+b[i])/2;
    return q;
}

void check_vertices(const Leaf& l,const Cell& cell) {
    // All four scores are lower bounds, in units 1/(D F).
    constexpr I gamma=85000000000LL;
    auto gain=[](I s) {return I(U(85)*loss(12*F+s,15*F).lo/1000);};
    I z=exp_poly(l.z,gamma,14).hi;
    I b=exp_poly(l.b,gamma,14).hi, c=exp_poly(l.c,gamma,14).hi;
    I g=gain(b+c+std::max(b,c));
    Four slope={gain(3*z),g,g,gain(3*c)};
    for(int u=0;u<4;++u) slope[u]-=ceil_rat(l.beta[u]);
    slope[0]-=up(U(36)*ln2.hi,10000)+ceil_rat(85,10000);
    I constant=I(U(3)*loss(1,3).lo/1000)+floor_rat(2505,1000000);
    for(int j=0;j<4;++j) {
        W total=W(D)*constant;
        for(int u=0;u<4;++u) {
            I q=cell[j][u];
            if(q) total+=W(q)*(slope[u]+loss(q,D).lo);
        }
        if(total<0) fail("insufficient vertex bound at index "+std::to_string(j));
    }
}

int fields(const std::string& s,Fields& a) {
    if(s.empty()||s.size()>1024) fail("bad length");
    size_t i=0;
    int n=0;
    while(i<s.size()) {
        if(n>=43||s[i]<'0'||s[i]>'9') fail("bad token");
        auto r=std::from_chars(s.data()+i,s.data()+s.size(),a[n++]);
        if(r.ec!=std::errc{}) fail("bad integer");
        i=r.ptr-s.data();
        if(i==s.size()) break;
        if(s[i++]!=' '||i==s.size()) fail("bad separator");
    }
    return n;
}

std::string decimal(U n) {
    std::string s;
    do {s+=char('0'+n%10); n/=10;} while(n);
    std::reverse(s.begin(),s.end());
    return s;
}

struct Reader {
    std::istream& in;
    I line=0,leaves=0;
    int depth=0;
    bool read(Fields& a,int& count) {
        char buf[1026];
        if(!in.getline(buf,sizeof buf)) {
            if(in.eof()&&!in.bad()&&!in.gcount()) return false;
            fail("line too long or stream error");
        }
        ++line;
        count=fields(std::string(buf,in.gcount()-(in.eof()?0:1)),a);
        return true;
    }
    void tree(Cell cell,int level=0) {
        Fields a;
        int n;
        if(!read(a,n)) fail("missing subtree");
        if(n==1) {
            if(level>=55||a[0]>5) fail("bad split");
            int u=ends[a[0]][0],v=ends[a[0]][1];
            Four save=cell[v];
            cell[v]=midpoint(cell[u],cell[v]);
            tree(cell,level+1);
            cell[u]=cell[v];
            cell[v]=save;
            tree(cell,level+1);
            return;
        }
        if(n!=43) fail("expected leaf");
        Leaf l=decode(a);
        check_vertices(l,cell);
        Audit audit;
        if(!verify_prices(l,audit)) fail("insufficient prices at leaf "+std::to_string(leaves+1)+" mask "+std::to_string(audit.bad));
        ++leaves;
        depth=std::max(depth,level);
    }
    bool samples() {
        bool success=true;
        int n;
        Fields a;
        while(read(a,n)) {
            auto start=std::chrono::steady_clock::now();
            if(n!=43) fail("expected sample leaf");
            Audit audit;
            bool ok=verify_prices(decode(a),audit);
            auto ms=std::chrono::duration<double,std::milli>(std::chrono::steady_clock::now()-start).count();
            std::cout<<"PRICES_ONLY row="<<line<<" masks="<<audit.masks<<" trials="<<audit.steps<<" ms="<<ms;
            if(!ok) {
                success=false;
                std::cout<<" REJECT mask="<<audit.bad<<" gap="<<audit.gap;
            }
            std::cout<<"\n";
        }
        if(!line) fail("empty price sample");
        return success;
    }
};
}
int main(int argc,char** argv) {
    if(argc!=2 && !(argc==3 && std::string(argv[1])=="--prices")) {
        std::cerr<<"usage: vertex [--prices] FILE\n";
        return 2;
    }
    std::ifstream input(argv[argc-1],std::ios::binary);
    if(!input) {std::cerr<<"cannot read input\n"; return 2;}
    Reader r{input};
    try {
        if(argc==3) return r.samples()?0:1;
        r.tree(root);
        if(input.peek()!=std::char_traits<char>::eof() || input.bad() || !input.eof())
            fail("trailing data or stream error");
        std::cout<<"ACCEPT vertices and prices, leaves="<<r.leaves<<" records="<<r.line
                 <<" vertices="<<4*r.leaves<<" max_depth="<<r.depth
                 <<" masks="<<decimal(U(r.leaves)*4096)<<"\n";
        return 0;
    } catch(const std::exception& e) {
        std::cerr<<"REJECT record="<<r.line<<" completed_leaves="<<r.leaves<<' '<<e.what()<<"\n";
        return 1;
    }
}
