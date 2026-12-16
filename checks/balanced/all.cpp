// Uniform early proof for both extreme placements of the light edge.
// Companion probabilities have denominator Kden. Credits, sampling and
// signed site corrections have denominator M.
#define EARLY
#include "solver.hpp"
#include <numeric>

using Sites=array<I,5>;
using Kernel=array<I,10>;
constexpr int X[]={0,0,0,0,1,1,1,2,2,3};
constexpr int Y[]={1,2,3,4,2,3,4,3,4,4};
constexpr I M=27000000;
constexpr int max_lines=30;
using Intercepts=array<I,max_lines>;
struct Band {
    I weight[9], slopes[max_lines][2];
    int lines;
    void read() {
        for(I &v:weight) {cin>>v;check(cin && v>0 && v<=200000000,"weight");}
        cin>>lines;
        check(cin && 1<=lines && lines<=max_lines,"line count");
        for(int j=0;j<lines;++j) {
            auto &s=slopes[j];
            cin>>s[0]>>s[1];
            check(cin && s[0]>=-5000 && s[0]<=5000 && s[1]>=0 && s[1]<=5000,"slope");
        }
        check(slopes[0][0]==0 && slopes[0][1]==0,"missing origin");
    }
    I cost(int x,int y,int side) const {
        check((side&(1<<x)) && !(side&(1<<y)),"crossing");
        int h=__builtin_popcount(unsigned(side&3)),l=__builtin_popcount(unsigned(side&28));
        constexpr I unit=100000000;
        I w=unit,z=unit;
        if(h && l) {
            w=y<2?weight[l-1]:weight[3+2*(h-1)+l-1];
            z=h==1 && l<=2?weight[6+l]:w;
        }
        auto term=[&](I t){return nlog(x<2?t:unit).hi-nlog(h*t+l*unit).lo;};
        return up(W(2509)*term(w)+W(425)*term(z),2925);
    }
};

struct Instance {
    I x,rho,e;
    Kernel k;
    Sites b;
    void read(int placement) {
        cin>>x>>rho>>e;
        check(cin && 0<=x && x<=375000 && x%5==0,"edge numerator");
        check(M/8<rho && rho<M/5 && 0<e && e<M/100,"sampling or credit");
        for(I &v:b){cin>>v;check(cin && v>=-M/8 && v<=M/8,"bias range");}
        check(accumulate(b.begin(),b.end(),I(0))==0,"bias center");
        I a=x/5;
        k=placement==0 ? Kernel{a,400000-a,400000,400000,400000-a,400000,400000,
                                 200000+a,200000+a,200000-a}
                       : Kernel{a,400000-a,400000,400000,400000,400000-a,400000,
                                 200000+a,200000,200000};
        Sites sums{};
        for(int j=0;j<10;++j) {
            check(k[j]>=a && k[j]<=Kden/3,"kernel range");
            sums[X[j]]+=k[j]; sums[Y[j]]+=k[j];
        }
        for(auto t:sums)check(t==Kden,"kernel degrees");
    }
    // Sylvester's criterion on the basis e_j-e_4. Use integer units
    // Kden for entries of I+K-lambda I.
    bool positive(I lambda) const {
        I h[5][5]={};
        for(int i=0;i<5;++i) h[i][i]=Kden-lambda;
        for(int j=0;j<10;++j) h[X[j]][Y[j]]=h[Y[j]][X[j]]=k[j];
        for(int n=1;n<=4;++n) {
            array<int,4> p{0,1,2,3};
            W det=0;
            do {
                W term=1;
                for(int i=0;i<n;++i) {
                    int j=p[i];
                    for(int t=0;t<i;++t) if(p[t]>j) term=-term;
                    term*=h[i][j]-h[i][4]-h[4][j]+h[4][4];
                }
                det+=term;
            } while(next_permutation(p.begin(),p.begin()+n));
            if(det<=0)return false;
        }
        return true;
    }
    I lower_edge() const {
        I lo=0,hi=Kden;
        while(hi-lo>1) {
            I m=(lo+hi)/2;
            if(positive(m))lo=m;else hi=m;
        }
        check(positive(lo) && W(M)*lo>W(2*Kden)*rho,"curvature");
        return lo;
    }
};

struct Orientation {
    const Band &data;
    Edge edges[10];
    Group roots[10];
    explicit Orientation(const Band &band):data(band) {
        for(int j=0;j<10;++j) {
            int x=X[j],y=Y[j];
            vector<Point> opts;
            for(int m=1;m<31;++m) if((m&(1<<x)) && !(m&(1<<y)))
                opts.push_back({data.cost(x,y,m),data.cost(y,x,31^m)});
            edges[j].build(x,y,opts);
            roots[j].build(edges[j],0,edges[j].n-1);
        }
    }
    bool prove(const Instance &p,int j,I intercept,int smaller) const {
        I target=nlog(1).lo-nlog(5).hi+(nlog(1).lo-nlog(3).hi)/390-intercept;
        Problem prob{};
        for(int b=0;b<10;++b) {
            prob.groups[b]=roots+b;
            prob.weight[b]=p.k[b];
            prob.K[b]=double(p.k[b])/Kden;
        }
        for(int x=0;x<5;++x) {
            I discount=data.slopes[j][0]*(x<2)+data.slopes[j][1]*(x==smaller);
            prob.budget[x]=target+down(W(discount)*Q,1000)-up(W(Q)*(p.e+p.b[x]),M);
            prob.beta[x]=double(prob.budget[x])/Q;
        }
        return prob.prove(0,Pos{});
    }
    Intercepts choose(const Instance &p,Intercepts cap) const {
        Intercepts result{};
        for(int j=0;j<data.lines;++j) {
            I l=0,h=j?cap[j]:0;
            if(!prove(p,j,h,0)) {
                check(j!=0,"zero support");
                while(h-l>Q/1000000000) {
                    I t=(l+h)/2;
                    if(prove(p,j,t,0)) l=t;
                    else h=t;
                }
                result[j]=l;
            } else result[j]=h;
        }
        return result;
    }
    void verify(const Instance &p,const Intercepts &values,const Intercepts &cap) const {
        check(values[0]==0,"missing zero function");
        for(int j=0;j<data.lines;++j) {
            check(values[j]<=cap[j],"intercept increased");
            for(int s=0;s<(data.slopes[j][1]?2:1);++s)
                check(prove(p,j,values[j],s),"support failed");
        }
    }
};

constexpr I grid=I(60)<<41;
using Cell=array<Sites,5>;
struct Erasure {
    const Instance &p;
    const Band &data;
    const Intercepts &u;
    I nodes=0,curved=0,linear=0,lambda=0;
    int depth=0;
    static Bounds logratio(I n,I d) {
        check(n>0 && n<=Q && d>0 && d<=Q,"logratio");
        return {nlog(d).lo-nlog(n).hi,nlog(d).hi-nlog(n).lo};
    }
    void simplex(const Cell &v,int level) {
        ++nodes; depth=max(depth,level);
        I low=grid,high=0;
        Sites center{};
        for(auto &z:v) for(int i=0;i<5;++i) {
            low=min(low,z[i]); high=max(high,z[i]); center[i]+=z[i];
        }
        if(W(lambda)*M*low>=W(2*Kden)*p.rho*high) {++curved;return;}
        Kernel prices{};
        for(int b=0;b<10;++b) {
            I t=center[X[b]]+center[Y[b]];
            if(t && p.k[b]) prices[b]=down(W(p.k[b])*logratio(5*t,10*grid).lo,Kden);
        }
        Sites need{};
        for(int r=0;r<5;++r) {
            W D=0,A=0;
            for(auto f:v[r]) if(f) D+=W(f)*logratio(5*f,grid).hi;
            for(int b=0;b<10;++b) A+=W(v[r][X[b]]+v[r][Y[b]])*prices[b];
            need[r]=up(D,grid)-down(W(M)*down(A,grid),p.rho);
        }
        for(int j=0;j<data.lines;++j) {
            bool ok=true;
            for(int r=0;r<5;++r) {
                I h=v[r][0],k=v[r][1];
                I cost=up((W(data.slopes[j][0])*(h+k)+W(data.slopes[j][1])*min(h,k))*Q,
                          1000*grid);
                if(u[j]-cost<need[r]) {ok=false;break;}
            }
            if(ok){++linear;return;}
        }
        check(level<41,"erasure split too deep");
        int a=0,b=0;
        double best=0;
        for(int i=0;i<5;++i) for(int j=0;j<i;++j) {
            double w=0;
            for(int k=0;k<5;++k) {
                double x=v[i][k],y=v[j][k];
                if(x+y>0) w+=(x-y)*(x-y)/(x+y);
            }
            if(w>best) {best=w;a=i;b=j;}
        }
        check(a!=b,"degenerate split");
        Cell child=v;
        Sites avg{};
        for(int i=0;i<5;++i) {
            check(!((v[a][i]+v[b][i])%2),"inexact split");
            avg[i]=(v[a][i]+v[b][i])/2;
        }
        child[a]=avg; simplex(child,level+1);
        child[a]=v[a];child[b]=avg;simplex(child,level+1);
    }
    void verify() {
        lambda=p.lower_edge();
        array<int,5> order{0,1,2,3,4};
        do {
            Cell v{};
            for(int i=0;i<5;++i) for(int j=0;j<=i;++j) v[i][order[j]]=grid/(i+1);
            simplex(v,0);
        } while(next_permutation(order.begin(),order.end()));
        check(nodes==2*(curved+linear)-120,"erasure tree");
    }
};

int main() {
    clock_t start=clock();
    init();
    int n;
    cin>>n;
    check(cin && n>=1 && n<=6,"band count");
    I curved=0,linear=0,leaves=0,axes=0,min_slack=Q;
    int depth=0;
    for(int j=0;j<n;++j) {
        Band band;
        band.read();
        Orientation solver(band);
        int count;
        cin>>count;
        check(cin && count>=1 && count<=4,"endpoint count");
        for(int placement=0;placement<=1;++placement) {
            Intercepts cap;
            cap.fill(3*Q);
            I old=-1,rho=0;
            for(int i=0;i<count;++i) {
                Instance pt;
                pt.read(placement);
                check(pt.x>old && pt.rho>=rho,"wrong knot order");
                old=pt.x;rho=pt.rho;
                cerr<<"checking band="<<j+1<<" placement="<<placement<<" x="<<pt.x<<endl;
                auto values=solver.choose(pt,cap);
                stats=Stats{};
                solver.verify(pt,values,cap);
                cap=values;
                Erasure erasure{pt,band,cap};
                erasure.verify();
                ++axes;
                leaves+=stats.leaves;
                min_slack=min(min_slack,I(stats.slack/(100*Kden)));
                curved+=erasure.curved;linear+=erasure.linear;depth=max(depth,erasure.depth);
                cout<<"x="<<pt.x<<" placement="<<placement<<" lambda="<<erasure.lambda
                    <<" cuts="<<stats.leaves<<" slack="<<I(stats.slack/(100*Kden))
                    <<" curved="<<erasure.curved<<" tangent="<<erasure.linear
                    <<" depth="<<erasure.depth<<endl;
            }
        }
    }
    check((cin>>ws).eof() && !cin.bad(),"end of input");
    cout<<"PASS bands="<<n<<" kernels="<<axes<<" cuts="<<leaves<<" min_slack="<<min_slack
        <<" curved="<<curved<<" tangent="<<linear<<" depth="<<depth
        <<" cpu="<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
}
