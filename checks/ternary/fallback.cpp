// Two saved flags. Cut-dependent forecasts for endpoints and difficult intervals.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using I = int64_t;
constexpr I L=I(1)<<35;
constexpr unsigned bit(int i){return 1u<<i;}
int pop(unsigned m){return __builtin_popcount(m);}
bool has(unsigned m,int i){return (m&bit(i))!=0;}

// Lower log table at j/2^14. See the arithmetic section of ternary-checks.md.
I table[32769];
void logs(){
    for(I j=16384;j<=32768;j++){
        I a=j-16384,b=j+16384,p=L*a/b;
        for(int k=1;k<=31;k+=2){
            table[j]+=2*(p/k);
            p=p*(a*a)/(b*b);
        }
    }
}
I low(I x){
    assert(x>0 && x<=(I(1)<<57));
    int e=63-__builtin_clzll(x);
    I u=e<=30 ? (x<<(30-e)) : (x>>(e-30));
    I j=u>>16, a=j<<16;
    return e*table[32768]+table[j]+L*(u-a)/a-64;
}
I high(I x){return low(x)+10000;}
struct Rectangle{
    int x[4];
} rect[100];
struct Cut{
    int a[36],n=0;
    unsigned box[4]={};
} cuts[225];
void setup(){
    int n=0;
    for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)
    for(int k=0;k<5;k++)for(int l=k+1;l<5;l++)
        rect[n++]={{5*i+k,5*i+l,5*j+k,5*j+l}};
    assert(n==100);
    int r=0,count[100]={};
    for(unsigned f=1;f<32;f++)if(pop(f)<=2)
    for(unsigned g=1;g<32;g++)if(pop(g)<=2){
        Cut& c=cuts[r++];
        for(int x=0;x<25;x++)c.box[2*has(f,x/5)+has(g,x%5)]|=bit(x);
        unsigned rows[25]={};
        for(int i=0;i<100;i++){
            auto &p=rect[i].x;
            if(has(f,p[0]/5)==has(f,p[2]/5)||has(g,p[0]%5)==has(g,p[1]%5))continue;
            assert(c.n<36);
            c.a[c.n++]=i;
            count[i]++;
            for(int h=0;h<4;h++){
                int e=p[3-h];
                assert(!has(rows[e],p[h]));
                rows[e]|=bit(p[h]);
            }
        }
        for(int e=0;e<25;e++){
            int t=2*has(f,e/5)+has(g,e%5);
            assert(rows[e]==c.box[3-t]);
        }
        assert(c.n==pop(f)*(5-pop(f))*pop(g)*(5-pop(g)));
    }
    assert(r==225);
    for(int v:count)assert(v==64);
}

#include <cstring>
#include <string>
unsigned transpose(unsigned mask){
    unsigned m=0;
    for(int j=0;j<25;j++)if(has(mask,j))m|=bit(5*(j%5)+j/5);
    return m;
}
vector<unsigned> representatives(){
    array<int,5> p={0,1,2,3,4};
    vector<array<unsigned,32>> cols;
    do{
        array<unsigned,32> m{};
        for(int i=0;i<32;i++)for(int j=0;j<5;j++)if(has(i,j))m[i]|=bit(p[j]);
        cols.push_back(m);
    }while(next_permutation(p.begin(),p.end()));
    assert(cols.size()==120);
    auto minimal=[&](unsigned mask,unsigned best){
        for(auto &m:cols){
            array<unsigned,5> z;
            for(int j=0;j<5;j++)z[j]=m[(mask>>(5*j))&31];
            sort(z.begin(),z.end());
            unsigned y=0;
            for(auto a:z)y=y*32+a;
            if(y<best)return false;
        }
        return true;
    };
    vector<unsigned> out;
    for(unsigned a=0;a<32;a++)for(unsigned b=a;b<32;b++)
    for(unsigned c=b;c<32;c++)for(unsigned d=c;d<32;d++)for(unsigned e=d;e<32;e++){
        unsigned m=((((a*32+b)*32+c)*32+d)*32+e);
        if(pop(m)<=12 && minimal(m,m) && minimal(transpose(m),m))out.push_back(m);
    }
    return out;
}
struct Trial{double cost[36],w[36];};
Trial z[2][225];

namespace continuum {
constexpr int D=65536;
constexpr int first=D/8192;
constexpr I ceilingWeight=I(1)<<37;
int mark[100], labels[25];
I rounded(I n,I d){assert(n>0 && d>0);return 1+(n-1)/d;}
int trials=0,accepted=0,worst=0;
int b[2][25];
bool paid(int t,I charge){
    for(int i=0;i<25;i++){
        b[0][i]=labels[i]==1?t:(labels[i]==2?D:0);
        b[1][i]=D-b[0][i];
    }
    int m[2][100]={};
    double fixedCost[2][100]={};
    for(int s=0;s<2;s++)for(int a=0;a<100;a++)for(int x:rect[a].x){
        int n=b[s][x];
        m[s][a]+=n;
        if(n)fixedCost[s][a]+=n*log(double(n));
    }
    auto certifyKnot=[&](){
        I mx[2][100]={};
        for(int s=0;s<2;s++)for(int r=0;r<225;r++){
            auto &c=cuts[r]; auto &v=z[s][r];
            I w[36],d[25]={};
            for(int j=0;j<c.n;j++){
                int a=c.a[j];
                assert(v.w[j]>=0 && v.w[j]<=1);
                w[j]=max(I(1),I(ceilingWeight*v.w[j]));
                assert(w[j]<=ceilingWeight);
                auto &p=rect[a];
                for(int i=0;i<4;i++)d[p.x[3-i]]+=b[s][p.x[i]]*w[j];
            }
            for(auto &n:d)if(n)n=high(n);
            for(int j=0;j<c.n;j++){
                int a=c.a[j];
                auto &p=rect[a];
                I total=0;
                for(int i=0;i<4;i++){
                    int n=b[s][p.x[i]];
                    if(n)total+=n*(d[p.x[3-i]]-low(n*w[j]));
                }
                assert(total>=0);
                mx[s][a]=max(mx[s][a],total);
            }
        }
        for(int a=0;a<100;a++)
            if(mx[0][a]+mx[1][a]+mark[a]*charge>4*D*low(6))
                return false;
        return true;
    };
    for(auto &side:z)for(auto &v:side)fill(v.w,v.w+36,1.);
    for(int step=0;step<=16;step++){
        trials++;
        double mx[2][100]={};
        for(int s=0;s<2;s++)for(int r=0;r<225;r++){
            auto &c=cuts[r]; auto &v=z[s][r];
            double d[25]={};
            for(int j=0;j<c.n;j++){
                auto &p=rect[c.a[j]];
                for(int i=0;i<4;i++)d[p.x[3-i]]+=b[s][p.x[i]]*v.w[j];
            }
            for(auto &n:d)if(n>0)n=log(n);
            for(int j=0;j<c.n;j++){
                int a=c.a[j];
                auto &p=rect[a];
                double cost=-fixedCost[s][a]-m[s][a]*log(v.w[j]);
                for(int i=0;i<4;i++)cost+=b[s][p.x[i]]*d[p.x[3-i]];
                v.cost[j]=cost;
                mx[s][a]=max(mx[s][a],cost);
            }
        }
        double gain[100];
        bool pass=true;
        for(int a=0;a<100;a++){
            double extra=mark[a]*double(charge)/L;
            gain[a]=(mx[0][a]+mx[1][a]+extra)/(4*D)-log(6.);
            pass&=gain[a]<0;
        }
        if(pass && certifyKnot()){
            accepted++;
            worst=max(worst,step);
            return true;
        }
        for(int s=0;s<2;s++)for(int r=0;r<225;r++){
            auto &c=cuts[r]; auto &v=z[s][r];
            double sum=0;
            for(int j=0;j<c.n;j++){
                int a=c.a[j];
                if(m[s][a])v.w[j]*=exp((v.cost[j]-mx[s][a])/m[s][a]+gain[a]);
                sum+=v.w[j];
            }
            for(int j=0;j<c.n;j++)v.w[j]/=sum;
        }
    }
    return false;
}
bool neutral(unsigned mask){
    for(auto &c:cuts)if(c.n==36){
        bool constant=true;
        for(auto box:c.box)if((box&mask) && (box&~mask))constant=false;
        if(constant)return true;
    }
    return false;
}

// For a deterministic table the entire four-corner mass pays a
// hundredth of a nat. A marked subset can only reduce this debit.
void deterministic(){
    auto masks=representatives();
    assert(masks.size()==1507);
    fill(mark,mark+100,4);
    vector<unsigned> ties;
    for(unsigned mask:masks){
        if(neutral(mask)){ties.push_back(mask);continue;}
        for(int i=0;i<25;i++)labels[i]=has(mask,i)?2:0;
        assert(paid(0,rounded(L*D,100)));
    }
    assert((ties==vector<unsigned>{0,99,231,1023,7399,3248028}));
    assert(accepted==1501);
    printf("deterministic %d gaps of 1/100, %zu neutral, %d max updates\n",
           accepted,ties.size(),worst);
}

int special=0;
bool endpoint(unsigned mask){
    // At an endpoint any tie under unit weights must leave the
    // absent sign's quadrant at the changing corner monochromatic.
    int mx[2][100]={},mixed[2][100]={};
    for(int s=0;s<2;s++)for(auto &c:cuts){
        int d[25]={};
        for(int j=0;j<c.n;j++){
            auto &p=rect[c.a[j]];
            for(int i=0;i<4;i++)d[p.x[3-i]]+=int(has(mask,p.x[i])==bool(s));
        }
        for(int j=0;j<c.n;j++){
            int a=c.a[j];
            auto &p=rect[a];
            int prod=1;
            bool danger=false;
            for(int i=0;i<4;i++){
                int n=d[p.x[3-i]];
                if(has(mask,p.x[i])==bool(s))prod*=n;
                else if(labels[p.x[i]]==1 && n>0)danger=true;
            }
            mx[s][a]=max(mx[s][a],prod);
            if(danger)mixed[s][a]=max(mixed[s][a],prod);
        }
    }
    for(int a=0;a<100;a++)for(int s=0;s<2;s++)
        if(mx[0][a]*mx[1][a]>1296 || mixed[s][a]*mx[1-s][a]>=1296)return false;
    special++;
    return true;
}
constexpr I radius[11]={100,165,165,131,92,80,92,131,165,165,100};
constexpr int point[11]={0,1,4,8,12,16,20,24,28,31,32};
I credit[D+1];
int retries=0,intervals=0;
bool cover(int a,int b){
    // For the rare boundary, the endpoint certificate was separately checked.
    if(a==0 || b==D){
        assert(b-a==first);
        int j=a==0?b:a;
        I need=rounded(first*first*L,2*(D-first));
        if(credit[j]>=need)return true;
        if(!paid(j,need)){fprintf(stderr,"border %d\n",j);return false;}
        credit[j]=need;
        return true;
    }
    I h=b-a;
    I required=rounded(L*h*h,8*a)+rounded(L*h*h,8*(D-b));
    for(int j:{a,b})if(credit[j]<required){
        if(!paid(j,required)){
            if(h<=1){fprintf(stderr,"unit %d %d, endpoint %d\n",a,b,j);return false;}
            retries++;
            return cover(a,(a+b)/2)&&cover((a+b)/2,b);
        }
        credit[j]=required;
    }
    intervals++;
    return true;
}
bool solve_profile(int flags){
    unsigned right=0,left=0;
    for(int i=0;i<25;i++){
        if(labels[i]==2)left|=bit(i);
        if(labels[i]!=0)right|=bit(i);
    }
    for(int a=0;a<100;a++){
        mark[a]=0;
        for(int x:rect[a].x)mark[a]+=labels[x]==1;
    }
    fill(credit,credit+D+1,-1);
    bool start=neutral(left),finish=neutral(right);
    assert(bool(flags&512)==(start||finish));
    if(start && !endpoint(left))return false;
    if(finish && !endpoint(right))return false;
    for(int j=0;j<=10;j++){
        int k=point[j]*(D/32);
        if((j==0 && start)||(j==10 && finish))continue;
        I need=rounded(radius[j]*L*D,10000);
        if(j==0 || j==10 || !(flags&bit(j-1)) || paid(k,need))credit[k]=need;
    }
    for(int j=0;j<10;j++){
        int a=point[j]*(D/32),b=point[j+1]*(D/32);
        if(credit[a]>=rounded(radius[j]*L*D,10000) &&
           credit[b]>=rounded(radius[j+1]*L*D,10000))continue;
        if(a==0 || b==D){
            bool atLeft=a==0;
            int p=atLeft?0:D;
            bool specialHere=atLeft?start:finish;
            if(specialHere && !cover(atLeft?0:D-first,atLeft?first:D))return false;
            if(!specialHere){
                I need=rounded(3*first*L,8)+rounded(first*first*L,8*(D-first));
                int near=atLeft?first:D-first;
                assert(credit[p]>=need);
                if(credit[near]<need && !paid(near,need))return false;
                credit[near]=max(credit[near],need);
            }
            for(int x=first;x<D/32;x*=2){
                if(!cover(atLeft?x:D-2*x,atLeft?2*x:D-x))return false;
            }
        }else if(!cover(a,b))return false;
    }
    return true;
}
}
int main(int argc,char**argv){
    using namespace continuum;
    setup(); logs();
    if(argc==2 && !strcmp(argv[1],"endpoints")){
        deterministic();
        return 0;
    }
    if(argc!=1)return 2;
    int n=0,unresolved=0;
    char line[128],word[128];
    string last;
    while(fgets(line,sizeof(line),stdin)){
        int flags=0;
        assert(sscanf(line,"%25s %d",word,&flags)==2);
        assert(strlen(word)==25 && flags>0 && flags<1024 && last<word);
        last=word;
        for(int i=0;i<25;i++){
            labels[i]=word[i]-'0';
            assert(labels[i]>=0 && labels[i]<=2);
        }
        if(!solve_profile(flags)){
            fprintf(stderr,"unresolved %s %d\n",word,flags);unresolved++;
        }
        n++;
    }
    assert(feof(stdin) && !ferror(stdin) && n>0);
    printf("fallback %d profiles %d special endpoints %d intervals %d splits %d trials %d acceptances %d max updates %d unresolved\n",
           n,special,intervals,retries,trials,accepted,worst,unresolved);
    return unresolved?1:0;
}
