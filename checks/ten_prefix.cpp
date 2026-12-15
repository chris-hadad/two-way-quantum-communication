// Early positions. Integer tests, with numerical suggestions for positive prices.
// Positive weight arithmetic for the five-letter entropy cover.
#include <algorithm>
#include <array>
#include <charconv>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace cover {
using I=std::int64_t;
using Wide=__int128;
using Ray=std::array<I,5>;
using V=std::array<double,5>;
using P=std::array<int,5>;
constexpr I Q=10000000000000000LL;
inline void require(bool b,const char *s) { if(!b) throw std::runtime_error(s); }
inline I down(Wide x,I y) { return I(x/y-(x%y<0)); }
inline I up(Wide x,I y) { return -down(-x,y); }

struct Range { I lo,hi; };
Range mantissa(I n,I d) {
    // 1 <= n/d < 2, including 2 when evaluating ln 2.
    I z=I(Wide(n-d)*Q/(n+d)), z2=I(Wide(z)*z/Q);
    I u=z, s=0;
    for(int j=1;j<40;j+=2) {
        s+=u/j;
        u=I(Wide(u)*z2/Q);
    }
    return {2*s,2*s+161};
}
const Range ln2=mantissa(2,1);
Range logratio(I n,I d) {
    require(n>0 && d>0 && std::max(n,d)<=100*Q, "log domain");
    if(n<d) { auto t=logratio(d,n); return {-t.hi,-t.lo}; }
    int j=0;
    while(n>=2*d) {d*=2;++j;}
    auto u=mantissa(n,d);
    return {j*ln2.lo+u.lo,j*ln2.hi+u.hi};
}
} // namespace cover

namespace direct {
using namespace cover;
constexpr I D=1000000, K=6*D, W=100000000;
constexpr int DEN=1<<20;
std::vector<I> logs(DEN+1);
using Shape=std::array<I,9>;
using Pair=std::array<I,2>;
using Edges=std::array<I,10>;
using State=std::array<int,10>;
constexpr int x[10]={0,0,0,0,1,1,1,2,2,3};
constexpr int y[10]={1,2,3,4,2,3,4,3,4,4};

struct Knot {I d,r,e,b;};
struct Line {I s,h,l,c;};

Edges kernel(I d) {
    Edges k;
    Ray row{};
    for(int j=0;j<10;++j) {
        k[j]=y[j]<2? 15*d : x[j]<2 ? 5*(400000-d) : 5*(200000+d);
        row[x[j]]+=k[j];row[y[j]]+=k[j];
    }
    for(I sum:row)require(sum==K,"companion weights");
    return k;
}

// B is the set of sites on the survivor side, indexing all 31 subsets.
I cost(int survivor,int loss,int B,const Shape &weights) {
    int h=__builtin_popcount(unsigned(B&3)), l=__builtin_popcount(unsigned(B&28));
    require((B>>survivor)&1,"forecasts on wrong side");
    require(!((B>>loss)&1),"noncrossing forecast");
    I a=W,b=W;
    if(h && l) {
        int j=(loss<2 ? l-1 : 3+2*(h-1)+l-1);
        require(j>=0 && j<=6,"loss shape");
        a=weights[j];
        // When the complement is pure its type is already known from B.
        b=(h==1 && l<3 ? weights[6+l] : a);
        if(h!=1 || l>=3)
            require((h==2 && loss>=2) || (l==3 && loss<2),"ambiguous loss");
    }
    auto length=[&](I w){
        return logratio(h*w+l*W, survivor<2?w:W).hi;
    };
    return up(Wide(2509)*length(a)+Wide(425)*length(b),2925);
}

struct Policies {
    std::array<std::vector<Pair>,10> list;
    std::vector<State> masks;
    explicit Policies(const Shape &w) {
        for(int j=0;j<10;++j) {
            std::vector<Pair> raw;
            for(int B=1;B<31;++B)
                if(((B>>x[j])&1) && !((B>>y[j])&1))
                    raw.push_back({cost(x[j],y[j],B,w),cost(y[j],x[j],31^B,w)});
            require(raw.size()==8,"placements");
            for(auto p:raw) {
                if((x[j]<2)==(y[j]<2)) {
                    require(std::find(raw.begin(),raw.end(),Pair{p[1],p[0]})!=raw.end(),
                            "missing reversal");
                    if(p[0]<p[1])continue;
                }
                if(std::none_of(raw.begin(),raw.end(),[&](Pair r){
                    return r[0]>=p[0] && r[1]>=p[1] && r!=p;
                }))list[j].push_back(p);
            }
            auto &v=list[j];
            std::sort(v.begin(),v.end());
            v.erase(std::unique(v.begin(),v.end()),v.end());
            require(!v.empty(),"no choices");
            for(size_t q=1;q<v.size();++q)
                require(v[q-1][0]<v[q][0] && v[q-1][1]>v[q][1],"Pareto order");
            if(j>=1 && j<=6) require(v==list[1],"mixed symmetry");
            if(j>=7)require(v==list[7],"low symmetry");
        }
        State s{};
        enumerate(s,0);
        require(!masks.empty(),"no masks");
    }
    void enumerate(State &state,int j) {
        if(j==10) {masks.push_back(state);return;}
        int a=0,b=int(list[j].size())-1;
        if(j==2 || j==3 || j==5 || j==6) a=state[j-1];
        if(j>=4 && j<=6) b=state[j-3];
        if(j==8) a=state[7];
        if(j==9) b=state[8];
        for(int z=a;z<=b;++z) {state[j]=z;enumerate(state,j+1);}
    }
    std::vector<Ray> charges(const Edges &k) const {
        std::vector<Ray> out;
        out.reserve(masks.size());
        for(const auto &m:masks) {
            std::array<Wide,5> v{};
            for(int j=0;j<10;++j) {
                auto p=list[j][m[j]];
                v[x[j]]+=Wide(k[j])*p[0];v[y[j]]+=Wide(k[j])*p[1];
            }
            Ray row;
            for(int i=0;i<5;++i)row[i]=up(v[i],K);
            out.push_back(row);
        }
        return out;
    }
};

// Every attempted ray is converted to positive binary forecasts before scoring.
I envelope(const Ray &row,const Edges &k,I current) {
    V v{},scale{},rhs{};
    v.fill(1.);
    std::array<double,10> p{};
    for(int i=0;i<5;++i) scale[i]=std::exp(double(row[i])/Q);
    for(int j=0;j<10;++j)p[j]=double(k[j])/K;
    for(int round=1;round<=64;++round) {
        rhs.fill(0.);
        for(int j=0;j<10;++j) {
            double add=p[j]*std::log(v[x[j]]+v[y[j]]);
            rhs[x[j]]+=add;rhs[y[j]]+=add;
        }
        double t=0;
        for(int i=0;i<5;++i) {v[i]=std::exp(rhs[i])*scale[i];t+=v[i];}
        for(double &w:v)w/=t;
        if(round!=6 && round!=14 && round!=28 && round!=64) continue;
        std::array<Wide,5> z{};
        for(int j=0;j<10;++j) {
            double a=v[x[j]],b=v[y[j]];
            require(a>0 && b>0 && a<=1 && b<=1,"trial probabilities");
            int n=std::clamp(int(std::lround(DEN*a/(a+b))),1,DEN-1);
            z[x[j]]+=Wide(k[j])*logs[n];z[y[j]]+=Wide(k[j])*logs[DEN-n];
        }
        I result=-25*Q;
        for(int i=0;i<5;++i)result=std::max(result,row[i]+up(z[i],K));
        if(round==64 || result<=current)return result;
    }
    throw std::runtime_error("incomplete price");
}

I orientation(const Policies &p,const Knot &point,std::vector<Line> &lines) {
    Edges k=kernel(point.d);
    auto base=p.charges(k);
    I zero=-1;
    I target=logratio(5,1).lo+logratio(3,1).lo/390-point.e*(Q/D);
    for(auto &line:lines) {
        Ray offset;
        for(int i=0;i<5;++i) {
            I bias=(i<2?3:-2)*point.b*(Q/(5*D));
            offset[i]=bias-(Q/1000)*(line.s*(i<2)+line.h*(i==1)+line.l*(i==4));
        }
        I high=-25*Q;
        for(auto row:base) {
            for(int i=0;i<5;++i)row[i]+=offset[i];
            high=std::max(high,envelope(row,k,high));
        }
        I intercept=target-high;
        if(!line.s && !line.h && !line.l) {
            require(intercept>=0,"zero slope");
            zero=intercept;
            intercept=0;
        }
        // The carried value is the minimum over every knot so far in THIS band.
        line.c=std::min(line.c,intercept);
    }
    require(zero>=0,"no zero slope");
    return zero;
}

using Cell=std::array<Ray,3>;
int coverCell(const Cell &cell,const Edges &k,const Knot &pt,const std::vector<Line> &lines,
              int group,int depth) {
    require(depth<=42,"erasure depth");
    // All rays have sum one in units of 60*2^42.
    constexpr I N=I(60)<<42;
    Ray sum{};
    I lo=N,hi=0;
    for(auto v:cell) for(int i=0;i<5;++i){
        sum[i]+=v[i];lo=std::min(lo,v[i]);hi=std::max(hi,v[i]);
    }
    if(Wide(lo)*(2*D+25*pt.d)>=Wide(hi)*12*pt.r)return 1;
    Edges slope;
    for(int j=0;j<10;++j) {
        I num=sum[x[j]]+sum[y[j]];
        slope[j]=num?down(Wide(k[j])*logratio(5*num,6*N).lo,K):0;
    }
    std::array<I,3> need{};
    for(int i=0;i<3;++i) {
        const auto &v=cell[i];
        Wide dv=0,pa=0;
        for(I f:v) if(f)dv+=Wide(f)*logratio(5*f,N).hi;
        for(int j=0;j<10;++j)pa+=Wide(v[x[j]]+v[y[j]])*slope[j];
        need[i]=up(dv,N)-down(Wide(down(pa,N))*D,pt.r);
    }
    for(auto line:lines) {
        if(group==0?line.l!=0:line.h!=0)continue;
        bool pass=true;
        for(int j=0;j<3;++j) {
            const auto &v=cell[j];
            Wide linear=Wide(line.s)*(v[0]+v[1])+Wide(line.h)*v[1]+Wide(line.l)*v[4];
            I lower=line.c-up(linear*(Q/1000),N);
            if(need[j]>lower){pass=false;break;}
        }
        if(pass)return 1;
    }
    // Bisect a longest edge with respect to the squared-root distance proxy.
    double score=-1;
    int a=-1,b=-1;
    for(int i=0;i<3;++i)for(int j=0;j<i;++j) {
        double t=0;
        for(int h=0;h<5;++h) {
            double u=cell[i][h],v=cell[j][h];
            if(u+v>0)t+=(u-v)*(u-v)/(u+v);
        }
        if(t>score){score=t;a=i;b=j;}
    }
    Ray mid;
    I total=0;
    for(int i=0;i<5;++i) {
        mid[i]=(cell[a][i]+cell[b][i])/2;total+=mid[i];
    }
    require(total==N,"inexact split");
    Cell first=cell,second=cell;
    first[a]=mid;second[b]=mid;
    return coverCell(first,k,pt,lines,group,depth+1)+coverCell(second,k,pt,lines,group,depth+1);
}

int erasures(const Knot &pt,const std::vector<Line> &lines) {
    Edges k=kernel(pt.d);
    int count=0;
    for(int g=0;g<2;++g)
        for(int h=1;h<=(g==0?1:2);++h)
            for(int l=1;l<=(g==0?3:2);++l) {
                constexpr I N=I(60)<<42;
                Ray p,u{},v{};
                p.fill(N/5);
                for(int i=0;i<h;++i)u[i]=N/h;
                for(int i=0;i<l;++i)v[2+i]=N/l;
                count+=coverCell({p,u,v},k,pt,lines,g,0);
            }
    return count;
}

int verify() {
    for(int j=1;j<=DEN;++j)logs[j]=-logratio(j,DEN).lo;
    I all=0,checks=0,cells=0,knots=0;
    for(int band=1;band<=5;++band) {
        Shape w{};
        for(I &z:w){std::cin>>z;require(bool(std::cin) && z>0 && z<=2*W,"weight");}
        int ns=0,nk=0;
        std::cin>>ns>>nk;
        require(ns>0 && ns<=50 && nk>1 && nk<=20,"table lengths");
        std::vector<Line> lines;
        for(int j=0;j<ns;++j) {
            Line t{};std::cin>>t.s>>t.h>>t.l;
            require(bool(std::cin) && t.s>=-100 && t.s<=8000 && t.h>=0 && t.h<=8000 && t.l>=0 && t.l<=8000,
                    "slope ranges");
            t.c=100*Q;
            lines.push_back(t);
        }
        Policies shapes(w);
        std::cout<<"band "<<band<<" masks "<<shapes.masks.size()<<" slopes "<<ns<<std::endl;
        I last=-1;
        for(int h=0;h<nk;++h) {
            Knot p{};std::cin>>p.d>>p.r>>p.e>>p.b;
            require(bool(std::cin) && p.d>=0 && p.d<=D/10 && p.e>0 && p.e<D &&
                    p.b>=-D && p.b<=D && p.r>0 && p.r<=D/2,"bad point");
            require(h?p.d>all:p.d==all,"missing interval");
            require(p.r>=last,"retention decrease");
            all=p.d;last=p.r;
            auto slack=orientation(shapes,p,lines);
            int number=erasures(p,lines);
            cells+=number;checks+=ns*I(shapes.masks.size());++knots;
            std::cout<<"d "<<p.d<<" slack x 1e16 "<<slack<<" triangles "<<number<<std::endl;
        }
    }
    require(all==100000 && knots==18 && (std::cin>>std::ws).eof(),"coverage");
    std::cout<<"DIRECT OK. Knots "<<knots<<" masks and slopes "<<checks<<" triangles "<<cells
             <<std::endl;
    return 0;
}
}
int main() {
    try {return direct::verify();}
    catch(const std::exception &e){std::cerr<<"FAILED "<<e.what()<<"\n";return 1;}
}
