// Conditional d=2 support test for the positive orthant.
#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace ball {
using I=std::int64_t;
using Wide=__int128;
using Ray=std::array<I,5>;
using V=std::array<double,5>;
using P=std::array<int,5>;
constexpr I M=10000000000LL, Q=I(1)<<61;
constexpr I LIMIT=I(1)<<56;
void require(bool ok,const char *message) {
    if(!ok) throw std::runtime_error(message);
}
I down(Wide x,I y) { return I(x/y-(x%y<0)); }
I up(Wide x,I y) { return -down(-x,y); }

I integer(const char *&p,const char *end) {
    while(p!=end && (*p==' ' || *p=='\t')) ++p;
    if(p!=end && *p=='+') {
        ++p;
        require(p!=end && *p>='0' && *p<='9',"invalid sign");
    }
    I x=0;
    auto r=std::from_chars(p,end,x,10);
    require(r.ec==std::errc(),"invalid integer");
    p=r.ptr;
    require(p==end || *p==' ' || *p=='\t',"missing separator");
    return x;
}
I argument(const std::string& s) {
    const char *p=s.data(), *end=p+s.size();
    I x=integer(p,end);
    require(p==end,"trailing argument data");
    return x;
}
template<size_t N>
std::array<I,N> fields(std::istream& src) {
    std::string s;
    require(bool(std::getline(src,s)) && !src.eof(),"missing or unterminated line");
    if(!s.empty() && s.back()=='\r') s.pop_back();
    const char *p=s.data(), *end=p+s.size();
    std::array<I,N> v;
    for(I &x:v) x=integer(p,end);
    while(p!=end && (*p==' ' || *p=='\t')) ++p;
    require(p==end,"extra columns");
    return v;
}

// Groups are contiguous. starts[j] is the first site of j's group.
P groups(char mode) {
    if(mode=='A') return {0,0,2,2,2};
    if(mode=='B') return {0,0,2,3,3};
    require(mode=='U',"mode must be A, B or U");
    return {0,0,0,0,0};
}
void sortGroups(Ray& v,const P& starts) {
    for(int end=5;end;) {
        int first=starts[end-1];
        std::sort(v.begin()+first,v.begin()+end);
        end=first;
    }
}

// Enclose exp(-t/(2M)) in units 1/Q using the degree-20 Taylor
// polynomial, one unit for the tail, then outward squaring.
struct Range { I lo,hi; };
Range decay(I t) {
    require(t>=0 && t<=200*M,"exponent out of range");
    if(!t) return {Q,Q};
    I den=2*M;
    int count=0;
    while(t>den) {den*=2;++count;}
    I lo=Q,hi=Q;
    for(I j=20;j>0;--j) {
        I z=Q-up(Wide(hi)*t,j*den);
        hi=Q-down(Wide(lo)*t,j*den);
        lo=z;
    }
    lo=std::max(I(0),lo-1);
    for(int i=0;i<count;++i) {
        lo=I(Wide(lo)*lo>>61);
        hi=I((Wide(hi)*hi+Q-1)>>61);
    }
    require(lo>=0 && lo<=hi && hi<=Q,"decay bounds");
    return {lo,hi};
}

Range root(Wide n) {
    // A floating guess and a Newton step save time. Accept only a
    // checked integer bracket. Binary search also works without a guess.
    double estimate=std::sqrt(double(n));
    if(estimate>=1 && estimate<=2*double(LIMIT)) {
        I g=I(estimate);
        Wide m=(g+n/g)/2;
        if(m<=LIMIT+1) {
            I z=I(m);
            if(Wide(z)*z>n) --z;
            if(z>=0 && Wide(z)*z<=n && Wide(z+1)*(z+1)>n)
                return {z,z+(Wide(z)*z<n)};
        }
    }
    I l=0,h=LIMIT+1;
    while(h-l>1) {
        I m=(l+h)/2;
        if(Wide(m)*m>n) h=m;
        else l=m;
    }
    require(Wide(l)*l<=n && Wide(h)*h>n,"norm out of range");
    return {l,l+(Wide(l)*l<n)};
}

struct Vertex {
    Ray v,scaled{};
    I total=0,mass=0;
    Range norm{};
    V p{};
    explicit Vertex(const Ray& q):v(q) {
        for(I x:v) {require(x>=0 && x<=LIMIT,"invalid ray");total+=x;}
        require(total>0 && total<=LIMIT,"ray limit");
        I factor=LIMIT/total;
        mass=total*factor;
        Wide squared=0;
        for(int i=0;i<5;++i) {
            scaled[i]=v[i]*factor;
            squared+=Wide(scaled[i])*scaled[i];
        }
        norm=root(squared);
        for(int i=0;i<5;++i) p[i]=double(scaled[i])/norm.hi;
    }
    Wide dot(const Ray& a) const {
        Wide d=0;
        for(int i=0;i<5;++i) d+=Wide(scaled[i])*a[i];
        return d;
    }
};
using Simplex=std::array<Vertex,5>;

// Each row is scaled by exp(b/2) with b=min(0,min v). Thus the
// coefficients A=exp((b-v)/2) and D=exp(b/2) are all in [0,1].
struct Bound { Ray a{}; I d=0; };
bool works(const Simplex& s,const Bound& lower) {
    for(const auto& v:s)
        if(v.dot(lower.a)<Wide(v.norm.hi)*lower.d) return false;
    return true;
}
struct Row {
    Ray price;
    Bound lower;
    V a,p;
    double d,radius;
    Row(Ray raw,const P& starts):price(raw) {
        for(I x:price) require(x>=-100*M && x<=100*M,"price out of range");
        sortGroups(price,starts);
        I b=std::min(I(0),*std::min_element(price.begin(),price.end()));
        lower.d=decay(-b).hi;
        d=std::exp(double(b)/(2*M));
        double z=0;
        for(int i=0;i<5;++i) {
            lower.a[i]=decay(price[i]-b).lo;
            a[i]=std::exp(double(b-price[i])/(2*M));
            z+=a[i]*a[i];
        }
        double length=std::sqrt(z);
        radius=2*(1-d/length);
        for(int i=0;i<5;++i) p[i]=a[i]/length;
    }
    double value(const V& q) const {
        double s=-d;
        for(int i=0;i<5;++i) s+=a[i]*q[i];
        return s;
    }
};

struct Column {
    int id;
    V value;
    double center;
};
struct Basis {
    std::array<int,5> index{};
    Ray weight{};
    V lambda{};
    bool nonempty=false;
};

// Primal covering LP on five constraints. Prices and pivots are heuristics.
// With A[row][j] = shift + value[j]/scale, minimize sum(w) subject
// to sum_i w_i A[i] >= 1, w >= 0. The basic matrix uses -I slacks.
Basis propose(const std::vector<Column>& v) {
    constexpr double shift=1.25;
    const int n=int(v.size());
    double scale=1e-8;
    int first=0;
    for(int i=0;i<n;++i) {
        if(v[i].center>v[first].center) first=i;
        for(double x:v[i].value) scale=std::max(scale,std::abs(x));
    }
    double mult=1/scale;
    const V& a=v[first].value;
    int k=int(std::min_element(a.begin(),a.end())-a.begin());
    P basic{};
    std::array<V,5> inv{};
    for(int i=0;i<5;++i) {
        basic[i]=i==k ? first : n+i;
        inv[i][i]=-1;
        inv[i][k]=(i==k ? 1 : shift+a[i]*mult)/(shift+a[k]*mult);
    }
    Basis b;
    V x{};
    for(int pass=0;pass<40;++pass) {
        V y{};
        double obj=0;
        for(int i=0;i<5;++i) {
            x[i]=std::accumulate(inv[i].begin(),inv[i].end(),0.);
            if(basic[i]<n) {
                obj+=x[i];
                for(int j=0;j<5;++j) y[j]+=inv[i][j];
            }
        }
        if(!(obj>0 && std::isfinite(obj))) break;
        for(int j=0;j<5;++j) b.lambda[j]=std::max(0.,y[j]/obj);
        if(shift*obj<1-1e-12 || pass==39) break;
        int enter=-1;
        double gain=1e-12;
        for(int j=0;j<5;++j)
            if(-y[j]>gain) {gain=-y[j];enter=n+j;}
        for(int i=0;i<n;++i) {
            const V& c=v[i].value;
            double g=0;
            for(int j=0;j<5;++j) g+=y[j]*c[j];
            g=g*mult+shift*obj-1;
            if(g>gain) {gain=g;enter=i;}
        }
        if(enter<0) break;
        V col{},dir{};
        if(enter<n)
            for(int j=0;j<5;++j) col[j]=shift+v[enter].value[j]*mult;
        else col[enter-n]=-1;
        int pivot=-1;
        double ratio=1e50;
        for(int i=0;i<5;++i) {
            for(int j=0;j<5;++j) dir[i]+=inv[i][j]*col[j];
            if(dir[i]<=1e-13) continue;
            double t=std::max(0.,x[i])/dir[i];
            if(t<ratio) {ratio=t;pivot=i;}
        }
        if(pivot<0) break;
        basic[pivot]=enter;
        for(double& z:inv[pivot]) z/=dir[pivot];
        for(int i=0;i<5;++i) if(i!=pivot)
            for(int j=0;j<5;++j) inv[i][j]-=dir[i]*inv[pivot][j];
    }
    double sum=0;
    for(int i=0;i<5;++i) if(basic[i]<n) sum+=std::max(0.,x[i]);
    if(!(sum>0 && std::isfinite(sum))) return b;
    for(int i=0;i<5;++i) if(basic[i]<n && x[i]>0) {
        b.index[i]=v[basic[i]].id;
        b.weight[i]=std::llround(std::min(1.,x[i]/sum)*1e13);
        b.nonempty|=b.weight[i]>0;
    }
    return b;
}

struct Uncovered {};
struct Solver {
    const char mode;
    const P starts;
    explicit Solver(char m):mode(m),starts(groups(m)) {}
    std::vector<Row> rows;
    std::uint64_t steps=0,leaves=0,mixtures=0,scanned=0,limit=500000000;
    int depth=0;

    void read(std::istream& src) {
        I n=fields<1>(src)[0];
        require(n>0 && n<=1000000,"bad row count");
        rows.reserve(n);
        for(int j=0;j<n;++j) {
            try { rows.emplace_back(fields<5>(src),starts); }
            catch(...) { std::cerr<<"row "<<j+1<<"\n";throw; }
        }
        require(src.peek()==std::char_traits<char>::eof() && src.eof() && !src.bad(),
                "trailing data or read error");
    }

    // Check the ray against every row independently of pruning. On
    // a face we can ignore inactive sites when choosing the scale.
    void point(const Ray& q,bool show) const {
        Ray sorted=q;
        sortGroups(sorted,starts);
        for(int end=5;end;) {
            int first=starts[end-1];
            std::reverse(sorted.begin()+first,sorted.begin()+end);
            end=first;
        }
        Vertex u(sorted);
        Wide lo=-Wide(Q)*LIMIT-1,hi=lo;
        int row=0;
        for(int i=0;i<int(rows.size());++i) {
            const Ray& a=rows[i].price;
            I b=0;
            for(int k=0;k<5;++k) if(sorted[k]) b=std::min(b,a[k]);
            Range d=decay(-b);
            Wide l=-Wide(u.norm.hi)*d.hi,h=-Wide(u.norm.lo)*d.lo;
            for(int k=0;k<5;++k) if(sorted[k]) {
                auto term=decay(a[k]-b);
                l+=Wide(term.lo)*u.scaled[k];
                h+=Wide(term.hi)*u.scaled[k];
            }
            lo=std::max(lo,l);
            if(h>hi) {hi=h;row=i;}
        }
        I left=down(lo,u.mass),right=up(hi,u.mass);
        if(show || right<0) {
            std::cout<<"mode "<<mode<<" ray";
            for(I x:q) std::cout<<" "<<x;
            std::cout<<" sorted";
            for(I x:sorted) std::cout<<" "<<x;
            std::cout<<" upper row "<<row+1<<" scaled margin ["<<left<<", "<<right
                     <<"] / "<<Q<<"\n";
        }
        if(right<0) throw Uncovered{};
        if(show) require(left>=0,"point margin straddles zero");
    }

    bool verify(const Simplex& s,const Basis& b) const {
        if(!b.nonempty) return false;
        std::array<Wide,5> mix{};
        Wide rhs=0;
        I sum=0;
        for(int j=0;j<5;++j) if(b.weight[j]) {
            require(b.weight[j]>0 && b.weight[j]<=10000000000000LL,"invalid weight");
            require(b.index[j]>=0 && b.index[j]<int(rows.size()),"invalid row");
            sum+=b.weight[j];
            const auto& r=rows[b.index[j]].lower;
            for(int k=0;k<5;++k) mix[k]+=Wide(b.weight[j])*r.a[k];
            rhs+=Wide(b.weight[j])*r.d;
        }
        require(sum>0,"empty mixture");
        Bound lower;
        for(int i=0;i<5;++i) lower.a[i]=down(mix[i],sum);
        lower.d=up(rhs,sum);
        return works(s,lower);
    }

    int checkCell(const Simplex& s,std::vector<int>& ids,V& hint) const {
        // Enclose the spherical patch by a coordinate box for screening.
        V lo,hi,axis{};
        lo.fill(1);hi.fill(0);
        for(const auto& v:s) for(int j=0;j<5;++j) {
            lo[j]=std::min(lo[j],v.p[j]);hi[j]=std::max(hi[j],v.p[j]);
            axis[j]+=v.p[j];
        }
        double length=std::sqrt(std::inner_product(axis.begin(),axis.end(),axis.begin(),0.));
        double minProj=1;
        for(const auto& v:s)
            minProj=std::min(minProj,std::inner_product(axis.begin(),axis.end(),v.p.begin(),0.)/length);
        for(auto& x:hi) x=std::min(1.,x/minProj);
        std::vector<Column> mat;
        mat.reserve(ids.size());
        V best;best.fill(-1e60);
        std::array<int,6> anchor{};
        double bestCenter=-1e60;
        for(int id:ids) {
            const auto& r=rows[id];
            double dist=0;
            for(int j=0;j<5;++j) {
                double x=r.p[j]-std::clamp(r.p[j],lo[j],hi[j]);
                dist+=x*x;
            }
            if(dist>r.radius+1e-8) continue;
            V fee;
            bool good=true;
            double center=0;
            for(int j=0;j<5;++j) {
                fee[j]=r.value(s[j].p);
                if(fee[j]>best[j]) {best[j]=fee[j];anchor[j]=int(mat.size());}
                center+=fee[j];
                good&=fee[j]>=-1e-12;
            }
            if(good && works(s,r.lower)) return 1;
            if(center>bestCenter) {bestCenter=center;anchor[5]=int(mat.size());}
            mat.push_back({id,fee,center});
        }
        for(int j=0;j<5;++j) if(best[j]<-1e-12) point(s[j].v,false);
        require(!mat.empty(),"empty candidate set");
        if(mat.size()>12) {
            // Pruning can lose a proof, never supply one.
            std::array<Column,6> leaders;
            for(int j=0;j<6;++j) leaders[j]=mat[anchor[j]];
            auto cut=[&](const Column& c) {
                for(const auto& a:leaders) {
                    if(a.center<=c.center+1e-10) continue;
                    bool keep=false;
                    for(int j=0;j<5;++j) if(a.value[j]<c.value[j]+1e-12) {
                        keep=true;break;
                    }
                    if(!keep) return true;
                }
                return false;
            };
            mat.erase(std::remove_if(mat.begin(),mat.end(),cut),mat.end());
        }
        require(!mat.empty(),"empty LP");
        Basis lp=propose(mat);
        if(verify(s,lp)) return 2;
        hint=lp.lambda;
        ids.clear();
        for(const auto& v:mat) ids.push_back(v.id);
        return 0;
    }

    void walk(const Simplex& s,std::vector<int> ids,int n) {
        require(steps<limit,"cell limit");
        ++steps;
        if((steps&((1<<20)-1))==0) stats(std::cerr);
        depth=std::max(depth,n);
        scanned+=ids.size();
        V hint{};
        int z=checkCell(s,ids,hint);
        if(z) {
            ++leaves;
            mixtures+=z==2;
            return;
        }
        int first=0,last=1;
        double best=-1;
        for(int i=0;i<5;++i) for(int j=i+1;j<5;++j) {
            double d=0;
            for(int k=0;k<5;++k) {
                double x=s[i].p[k],y=s[j].p[k];
                d+=(x-y)*(x-y);
            }
            double t=d*(.1+std::min(1.,hint[i])*std::min(1.,hint[j]));
            if(t>best){first=i;last=j;best=t;}
        }
        require(n<180,"depth limit");
        // Exact interior ray on the chosen edge. Both children are required.
        const auto &a=s[first],&b=s[last];
        I x=1,y=1;
        while(3*x*a.total<2*y*b.total) x*=2;
        while(3*y*b.total<2*x*a.total) y*=2;
        Ray r;
        I g=0;
        for(int i=0;i<5;++i) {
            r[i]=x*a.v[i]+y*b.v[i];
            g=std::gcd(g,r[i]);
        }
        require(g>0,"zero ray");
        for(I &i:r) i/=g;
        Vertex mid(r);
        auto child=s;
        child[first]=mid;
        walk(child,ids,n+1);
        child[first]=s[first];child[last]=mid;
        walk(child,std::move(ids),n+1);
    }

    void cover() {
        auto prefix=[&](int i) {
            Ray q{};
            for(int j=starts[i];j<=i;++j) q[j]=1;
            return Vertex(q);
        };
        Simplex s={prefix(0),prefix(1),prefix(2),prefix(3),prefix(4)};
        std::vector<int> ids(rows.size());
        std::iota(ids.begin(),ids.end(),0);
        walk(s,std::move(ids),0);
        require(steps==2*leaves-1,"partition count");
    }
    void stats(std::ostream& out) const {
        out<<"mode "<<mode<<" rows "<<rows.size()<<" steps "<<steps<<" leaves "<<leaves
           <<" maxdepth "<<depth<<" mixed "<<mixtures<<" scanned "<<scanned<<"\n";
    }
};

int run(int argc,char **argv) {
    require(argc>=2 && std::string(argv[1]).size()==1,"expected mode A, B or U");
    Solver solver(argv[1][0]);
    const char *path=nullptr;
    bool justPoint=false;
    Ray ray{};
    for(int i=2;i<argc;) {
        std::string key=argv[i++];
        if(key=="--point" && i+5<=argc && !justPoint) {
            justPoint=true;
            for(I &x:ray) x=argument(argv[i++]);
        } else if(key=="--limit" && i<argc) {
            I n=argument(argv[i++]);
            require(n>0 && n<=500000000,"invalid limit");
            solver.limit=std::uint64_t(n);
        } else if(!path && !key.empty() && key[0]!='-') path=argv[i-1];
        else throw std::runtime_error("usage: ball A|B|U [file] [--point w0 w1 w2 w3 w4] [--limit N]");
    }
    auto start=std::chrono::steady_clock::now();
    if(path) {
        std::ifstream src(path);
        require(src.is_open(),"open failed");
        solver.read(src);
    } else solver.read(std::cin);
    try {
        if(justPoint) {
            solver.point(ray,true);
            std::cout<<"POINT ONLY\n";
            return 0;
        }
        solver.cover();
    } catch(const Uncovered&) {
        solver.stats(std::cout);
        std::cout<<"UNCOVERED\n";
        return 2;
    } catch(...) {solver.stats(std::cerr);throw;}
    auto elapsed=std::chrono::steady_clock::now()-start;
    solver.stats(std::cout);
    std::cout<<std::chrono::duration<double>(elapsed).count()<<" s\n"
             <<"COVERED d=2 mode "<<solver.mode<<" (conditional on prices and symmetries)\n";
    return 0;
}
}
int main(int argc,char **argv) {
    try {return ball::run(argc,argv);}
    catch(const std::exception& ex){std::cerr<<"UNRESOLVED: "<<ex.what()<<"\n";return 1;}
}
