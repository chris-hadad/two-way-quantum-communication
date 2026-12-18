// Five flags. Use checks/real_lines.py for the compiler arguments.
// All tests and search choices use integer arithmetic.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I=long long;
using Wide=__int128;
constexpr I S=100000000;
constexpr int DEPTH=45;
constexpr I DEN=60LL<<DEPTH;
using V=array<I,5>;
using Vertices=array<V,5>;
using Form=array<V,2>;

int band_id,J;
I tilt,L;
long long cells,leaves,slabs,trials,sides;
int deepest,cap=150000;
template<class T> I down(T value,T divisor) {
    assert(divisor>0);
    auto x=value/divisor-(value%divisor<0);
    assert(x>=-200000000000000000LL && x<=200000000000000000LL);
    return I(x);
}
template<class T> I up(T value,T divisor){return -down(-value,divisor);}
I mul(I a,I b){return down(a*b,S);}
I mulup(I a,I b){return up(a*b,S);}
I divlo(I a,I b){return down(a*S,b);}
I divhi(I a,I b){return up(a*S,b);}

// Fixed-point bounds for exp(x). One table interval has width 1/10000.
constexpr I U=100000000000000LL;
constexpr int O=240000, END=32000;
I lo_exp[O+END+1],hi_exp[O+END+1];
void tabulate(){
    lo_exp[O]=hi_exp[O]=U;
    for(int k:{-1,1}){
        I low=U+k*10000000000LL+500000+k*16+(k<0?-1:0);
        I high=low+1;
        for(int j=O+k;j>=0&&j<=O+END;j+=k){
            lo_exp[j]=down(Wide(lo_exp[j-k])*low,Wide(U));
            hi_exp[j]=up(Wide(hi_exp[j-k])*high,Wide(U));
        }
    }
}
I expup(I x){
    x=max(x,-24*S);
    assert(x<=3*S);
    I i=down(x,10000LL),j=x-10000*i;
    return mulup(up(hi_exp[i+O],U/S),S+j+1);
}
I explo(I x){
    if(x< -24*S)return 0;
    assert(x<=3*S);
    I i=down(x,10000LL),j=x-10000*i;
    return mul(down(lo_exp[i+O],U/S),S+j);
}
I logdown(I x){
    I l=-2*S,r=3*S;
    assert(expup(l)<=x);
    while(l+1<r){
        I m=(l+r)/2;
        if(expup(m)<=x)l=m;else r=m;
    }
    return l;
}
I logup(I x){
    I l=-2*S,r=3*S;
    assert(explo(r)>=x);
    while(l+1<r){
        I m=(l+r)/2;
        if(explo(m)>=x)r=m;else l=m;
    }
    return r;
}
I integer_sqrt(I n){
    I l=0,r=S+1;
    while(l+1<r){
        I m=(l+r)/2;
        if(m*m<=n)l=m;else r=m;
    }
    return l;
}
constexpr I FEE=424500, Q=-1500000, GAMMA=75000000;
I floor_cost(I h){return S-divhi(87,92)+down(h*87,1954LL);}
struct row {int n,i,p,w,r;};
struct band {int lo,hi,L; vector<row> rows;};
vector<band> bands={
{ 0 , 90 , 0 ,{ {1,0,-27313,0,0},{2,0,-27313,0,0},{3,0,18970,0,0},{4,0,-27313,0,62176},{5,1,-123,0,0} }},
{ 90 , 117 , 8 ,{ {1,0,-30724,8000,0},{1,1,-34100,16166,0},{2,0,-28965,4000,0},{2,1,-34100,15157,-32500},{3,0,17986,2667,0},{3,1,18878,0,0},{4,0,-27313,0,71386},{4,1,-1007,0,-59063},{5,1,-17089,3200,-80173} }},
{ 117 , 150 , 22 ,{ {1,0,-34100,18057,0},{1,1,-34100,18057,0},{2,0,-32117,11000,0},{2,1,-34100,15339,-24889},{3,0,16264,7333,0},{3,1,18718,2,-37},{4,0,-18847,0,65939},{4,1,-2797,952,-63764},{5,1,-26214,8800,-91069} }},
{ 150 , 1000 , 41 ,{ {1,0,-34100,18252,0},{1,1,-34100,15577,0},{2,0,-34100,21000,0},{2,1,-34100,15512,-14599},{3,0,13804,14000,0},{3,1,12856,6062,0},{4,0,9124,5938,0},{4,1,-5400,4053,-61519},{5,1,-31363,16672,-93091} }},
};
struct Price {int n,active; I slope,w,normal,single;};
vector<Price> prices;
vector<row> originals;
string tree;
void add_price(row a) {
    band &b=bands[band_id];
    I p=a.p*100LL,w=a.w*100LL,r=a.r*100LL;
    assert(w>=0 && a.n>=1 && a.n<=5);
    I upper=logup(up(4*S+expup(20*w),5LL));
    I lower=logdown(down(4*S+explo(20*w),5LL));
    I sigma=up(upper,4LL),c=Q+5*p/2;
    if(explo(c+down(lower,4LL))<92000000 || expup(c+sigma)>104000000)return;
    I cost=-FEE-c-sigma-up(r*(r>0?b.hi:b.lo),1000LL);
    Price z={a.n,a.i,divlo(p,GAMMA),divlo(w,GAMMA),
             divlo(cost,GAMMA),divlo(cost+r,GAMMA)};
    for(I h:{0LL,S/2,10*S,107*S}){
        I basic=floor_cost(h)+mul(h,z.slope);
        if(basic+min(z.normal,z.single+mul(h,z.w))<0)return;
    }
    prices.push_back(z);
    originals.push_back(a);
}
void setup(){
    int prior=0;
    for(const auto& b:bands){
        assert(b.lo==prior && b.hi>b.lo && b.L>=0 && b.L<=41);
        prior=b.hi;
    }
    assert(prior==1000 && bands.size()==4 && bands[0].L==0);
    band &b=bands[band_id];
    L=divhi(b.L*100000LL,GAMMA);
    tilt=S-divlo(Q+36900LL*b.L,GAMMA);
    assert(tilt+L<=105600000);
    if(band_id==3)add_price({4,0,9390,5550,0});
    for(auto a:b.rows)add_price(a);
    if(band_id==3){
        for(row a:vector<row>{
            {2,0,-34300,20500,0},{2,0,-34300,19500,0},{2,0,-34200,18000,0},
            {2,1,-32000,14000,0},{3,0,12000,13250,0},{3,1,9500,4700,0},
            {4,0,8500,5700,0},{4,1,-3500,4000,-32000},{4,1,-15000,10000,-34000},
            {4,1,0,5600,-25000},{4,0,0,8600,0},{4,0,-7500,11500,0}})add_price(a);
    }
    if(band_id>0){
        for(auto [p,w,r]:vector<array<int,3>>{
            {-5000,0,-40000},{-11000,3000,-37000},{-9000,1000,0},
            {-2000,0,0},{5000,0,0},{10000,3000,0},{-14000,4400,38000}})
            add_price({4,J<4,p,w,r});
    }else{
        for(int p:{-16000,-8000,8000,-21000})
            for(int r:{0,32000})add_price({4,0,p,0,r});
    }
    if(band_id==2&&J==4){
        for(int p:{0,-5000,-12000,-17500,3000,7000}){
            for(int r:{0,18000,36000,-18000,-33000}){
                add_price({4,J<4,p,0,r});
                add_price({4,J<4,p,4300,r});
            }
        }
    }
    if((band_id==1&&J==4)||(band_id==2&&J==0)){
        for(auto [p,w,r]:vector<array<int,3>>{
            {-23081,0,53759},{-25913,1000,56118},{-17500,0,46000},
            {-10500,0,30000},{-8000,0,12000},{-8000,0,-42000},
            {-12000,0,-48000},{-10000,2000,-51000},
            {-16000,3000,-45000},{-12000,0,-30000},{-1000,0,-26000},
            {0,0,0},{3000,0,0}})add_price({4,J<4,p,w,r});
    }
    assert(!prices.empty());
}
struct Simplex {
    Vertices low,high;
    V l{},u{},mean{};
    V center{};
    Simplex(const Vertices& t){
        l.fill(S);
        for(int v=0;v<5;v++){
            I sum=0;
            for(int i=0;i<5;i++){
                I x=t[v][i];
                assert(x>=0 && (i==0||x<=t[v][i-1]));
                sum+=x;
                low[v][i]=down(Wide(x)*S,Wide(DEN));
                high[v][i]=up(Wide(x)*S,Wide(DEN));
                l[i]=min(l[i],low[v][i]);
                u[i]=max(u[i],high[v][i]);
                center[i]+=x;
            }
            assert(sum==DEN);
        }
        for(int i=0;i<5;i++)mean[i]=down(Wide(center[i])*S,Wide(5)*DEN);
    }
};
struct Slab {I l,h;};
int count1(int a){return __builtin_popcount(a);}
int first(int a){assert(a);return __builtin_ctz(a);}
I beta_lower(const Simplex& d,int v,int i,I t){
    return mul(t>=0?d.low[v][i]:d.high[v][i],t);
}

// Bound the log-sum root from below and above and pick a trial tangent point.
// Alpha is already rounded up. Shift is charged only at J, zero elsewhere.
struct Roots {I low,high,guess;};
Roots bracket(const Simplex& d,Slab s,int mask,const V& alpha,I cmin,I cmax){
    I end[3];
    for(int k=0;k<3;k++){
        const V& u=k==0?d.l:k==1?d.u:d.mean;
        I c=k==1?cmin:cmax,h=k==0?s.h:k==1?s.l:(s.l+s.h)/2;
        I a=max(0LL,-c),b=4*S;
        // Direct check at 4 gives an initial upper bound.
        assert(c>=-S/10&&h>=S/2);
        assert(4*expup(105600000-390000000)<S/2);
        int steps=((band_id==1&&J==4)||(band_id==2&&J==0))?21:11;
        for(int it=0;it<steps;it++){
            I x=(a+b)/2,y=0;
            for(int m=mask;m;m&=m-1){
                int i=first(m);
                if(u[i]==0)continue;
                I z=x+(i==J?c:0);
                assert(z>=0);
                if(k==1)y+=expup(alpha[i]-divlo(z,u[i]));
                else y+=explo(alpha[i]-divhi(z,u[i]));
            }
            if(y>h)a=x;else b=x;
        }
        end[k]=k==0?a:k==1?b:(a+b)/2;
    }
    return {end[0],end[1],end[2]};
}

Form half(const Simplex& d,Slab s,int mask,const V& chi,I alt,bool second){
    sides++;
    V alpha{},B{},base{},simple{};
    I cmin=0,cmax=0,cm=0;
    for(I c:chi){cmin=min(cmin,c);cmax=max(cmax,c);cm+=c;}
    cm/=5;
    for(int m=mask;m;m&=m-1){
        int i=first(m);
        I t=second?(alt>=0?alt:max(0LL,L-divlo(-alt,max(1LL,d.u[i])))):(i==J?L:0);
        alpha[i]=tilt+t;
        assert(alpha[i]<=105600000);
    }
    Form out;
    I mid=(s.l+s.h)/2;
    if(count1(mask)==1){
        int i=first(mask);
        static I known[5200],key[5200];
        I ind=mid*512/S;
        assert(ind>0&&ind<5200);
        if(key[ind]!=mid){key[ind]=mid;known[ind]=logdown(mid);}
        I g=known[ind]+S-alpha[i];
        for(int k=0;k<2;k++){
            I h=k?s.h:s.l;
            for(int v=0;v<5;v++)
                out[k][v]=beta_lower(d,v,i,S-mid+mul(h,g))+mul(h,chi[v]);
        }
        return out;
    }
    // The third and fourth ranks in the highest band can use the
    // perspective of exp(-chi/beta) on the tested name.
    const bool pivot=band_id==3&&(J==2||J==3)&&!second&&d.l[J]>=8000000;
    V extra{};
    auto [kl,kh,center]=bracket(d,s,mask,alpha,cmin,cmax);
    I coeff=0,jlow=0,jhigh=0;
    for(int m=mask;m;m&=m-1){
        int i=first(m);
        if(!d.u[i])continue;
        I a=alpha[i];
        if(i==J&&pivot){
            I high=divhi(kh,d.l[i]);
            I x=clamp(divlo(center,d.mean[i]),S/2,148000000LL);
            if(x>S && (high>5*S || mul(x,x)+mul(S-x,high)<mulup(high,expup(x-high))))x=S;
            I b=-10*S;
            for(int v=0;v<5;v++){
                I bottom=chi[v]>=0?d.high[v][i]:d.low[v][i];
                I top=chi[v]>=0?d.low[v][i]:d.high[v][i];
                I hi=expup(a-x-divlo(chi[v],bottom));
                I lo=explo(a-x-divhi(chi[v],top));
                extra[v]=mulup(mulup(mulup(x,x),hi),d.high[v][i]);
                b=max(b,mulup(S-x,x>S?lo:hi));
            }
            coeff+=b;
            simple[i]=S-expup(a-S);
            continue;
        }
        I low=min(26*S,max(0LL,divlo(kl+(i==J?cmin:0),d.u[i])));
        I high=d.l[i]?divhi(kh+(i==J?cmax:0),d.l[i]):100*S;
        if(low>170000000){
            base[i]=mulup(low,expup(a-low));
        }else{
            I x=clamp(divlo(center+(i==J?cm:0),max(1LL,d.mean[i])),S/2,148000000LL);
            if(x>S && (high>5*S || mul(x,x)+mul(S-x,high)<mulup(high,expup(x-high))))
                x=S;
            base[i]=mulup(mulup(x,x),expup(a-x));
            B[i]=mulup(S-x,x>S?explo(a-x):expup(a-x));
            coeff+=B[i];
        }
        if(i==J){
            jlow=explo(a-high);
            jhigh=expup(a-low);
        }
        simple[i]=S-expup(a-S);
    }
    V av{},mass{},direct{};
    for(int v=0;v<5;v++){
        for(int m=mask;m;m&=m-1){
            int i=first(m);
            mass[v]+=d.low[v][i];
            direct[v]+=beta_lower(d,v,i,simple[i]);
            av[v]+=mulup(base[i],d.high[v][i]);
        }
        av[v]+=extra[v]+mulup(chi[v],B[J]-(chi[v]<0?jhigh:jlow));
    }
    // Three valid forms. Choose a single method for this entire half.
    I avg=0;
    Form coarse,free_mass;
    for(int k=0;k<2;k++){
        I h=k?s.h:s.l;
        for(int v=0;v<5;v++){
            coarse[k][v]=mass[v]-mulup(kh,h);
            free_mass[k][v]=direct[v]+mul(min(0LL,chi[v]),h);
            if(coeff>=s.l-1000000){out[k][v]=coarse[k][v];continue;}
            I val=av[v]*coeff<0?
                up(Wide(av[v])*(mid*mid-coeff*h),Wide(mid-coeff)*(mid-coeff)):
                up(av[v]*h,h-coeff);
            out[k][v]=mass[v]-max({val,0LL,mulup(-chi[v],h)});
            avg+=coarse[k][v]-out[k][v];
        }
    }
    if(avg>0)out=coarse;
    I gain=0,peak=0;
    for(int k=0;k<2;k++)for(int v=0;v<5;v++){
        I q=free_mass[k][v]-out[k][v];
        peak=max(peak,q);
        gain+=q;
    }
    if(2*peak+gain>0 || (peak>10 && gain>-200000))out=free_mass;
    assert(s.h<=3*S || s.l>=3*S);
    assert(s.h<=6*S || s.l>=6*S);
    for(int k=0;k<2;k++){
        I h=k?s.h:s.l;
        I scalar=floor_cost(h)-(s.l>=3*S&&s.l<6*S?800000:0);
        assert(scalar>0);
        for(int v=0;v<5;v++){
            I mark=mul(mass[v],scalar)+mul(h,min(0LL,chi[v]));
            out[k][v]=min(out[k][v],mark);
        }
    }
    return out;
}

I test(const Simplex& d,Slab s,int cut,Price p,int lambda){
    trials++;
    int opp=cut^31;
    bool single=count1(cut)==1;
    V chi{};
    if(!single&&lambda>=0)for(int v=0;v<5;v++)
        chi[v]=p.w-mulup(up(L*lambda,2LL),d.high[v][first(opp)]);
    Form x=half(d,s,cut,chi,0,false);
    I alt=single?L:lambda<0?(p.w?-p.w:L):up(L*(2-lambda),2LL);
    Form y=half(d,s,opp,V{},alt,true);
    I worst=100*S;
    for(int k=0;k<2;k++){
        I h=k?s.h:s.l;
        I offset=single?p.single+mul(h,p.w):p.normal;
        for(int v=0;v<5;v++)worst=min(worst,x[k][v]+y[k][v]+offset+mul(h,p.slope));
    }
    return worst;
}
bool slab(const Simplex& d,Slab s,int cut,Price p){
    slabs++;
    I z=test(d,s,cut,p,2);
    if(z>=0)return true;
    if(L>0&&count1(cut)>1)
        for(int t:{-1,0,1})if(test(d,s,cut,p,t)>=0)return true;
    if(s.h-s.l<600000||z< -12000000||(s.h-s.l<6400000&&z< -1600000))return false;
    I m=(s.h+s.l)/2;
    return slab(d,{s.l,m},cut,p)&&slab(d,{m,s.h},cut,p);
}
bool prove(const Simplex& d,int i){
    Price p=prices[i];
    static int recent_cut[100],recent_level[100];
    assert(i<100);
    // Try a previously failed slab first. Every successful price must
    // still cover all 15 cuts and 19 initial slabs at this simplex.
    int covered=0;
    auto check=[&](int m,int h){
        covered++;
        if(slab(d,{h*S/2,(h+1)*S/2},m,p))return true;
        recent_cut[i]=m;recent_level[i]=h;return false;
    };
    if(recent_cut[i]&&!check(recent_cut[i],recent_level[i]))return false;
    for(int m=1;m<31;m++)if(m>>J&1){
        for(int h:{4,5,3,6,7,2,1,8,9,10,11,12,13,14,15,16,17,18,19}){
            if(m==recent_cut[i]&&h==recent_level[i])continue;
            if(!check(m,h))return false;
        }
    }
    assert(covered==15*19);
    return true;
}
void partition(Vertices t,int depth=0){
    deepest=max(depth,deepest);
    if(++cells>cap){cerr<<"unfinished "<<cells<<" "<<trials<<" "<<clock()<<endl;exit(3);}
    Simplex d(t);
    vector<pair<I,int>> order;
    I scores[6]{};
    for(int n=1;n<=5;n++)for(int k=0;k<n;k++)scores[n]-=2*integer_sqrt(d.mean[k]*S/n);
    for(int i=0;i<int(prices.size());i++){
        Price a=prices[i];
        order.push_back({scores[a.n]+(int(J<a.n)!=a.active?S/10:0),i});
    }
    sort(order.begin(),order.end());
    // Scores affect search order only. No row assumes a support size.
    for(auto [_,i]:order)if(prove(d,i)){
        auto p=originals[i];
        tree+=to_string(p.p)+" "+to_string(p.w)+" "+to_string(p.r)+"\n";
        leaves++;return;
    }
    if(depth>=DEPTH){
        cerr<<"failed at "<<cells<<" "<<trials<<endl;
        for(I x:d.mean)cerr<<x<<" ";
        cerr<<endl;
        exit(2);
    }
    int left=-1,right=-1;
    Wide best=0;
    for(int i=0;i<5;i++)for(int j=0;j<i;j++){
        Wide ds=0;
        for(int k=0;k<5;k++){
            I v=t[i][k]-t[j][k];
            ds+=Wide(v)*v;
        }
        if(ds>best){best=ds;left=i;right=j;}
    }
    assert(best>0);
    Vertices a=t;
    for(int i=0;i<5;i++){
        I sum=t[left][i]+t[right][i];
        assert(!(sum&1));
        a[left][i]=t[right][i]=sum/2;
    }
    tree+="s "+to_string(left)+" "+to_string(right)+"\n";
    partition(a,depth+1);partition(t,depth+1);
}
int main(int argc,char** argv){
    assert(argc==3||argc==4);
    band_id=stoi(argv[1]);J=stoi(argv[2]);
    assert(band_id>=0&&band_id<4&&J>=0&&J<=4);
    assert(band_id||J==4);
    if(argc==4)cap=stoi(argv[3]);
    tabulate();setup();
    Vertices t{};
    for(int j=0;j<5;j++)for(int i=0;i<=j;i++)t[j][i]=DEN/(j+1);
    partition(t);
    assert(cells==2*leaves-1);
    cerr<<"pass "<<band_id<<" "<<J<<" "<<cells<<" "<<leaves<<" "
        <<deepest<<" "<<slabs<<" "<<trials<<" "<<sides<<" "<<prices.size()<<endl;
    cout<<tree;
}
