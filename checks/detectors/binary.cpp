// Two saved flags. Any finite channel from a binary predicate.
// All certification decisions are integer comparisons. Run with assertions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using I = int64_t;
constexpr I L=I(1)<<38, W=I(1)<<40;
constexpr int B=4096;
constexpr unsigned bit(int i){return 1u<<i;}
int pop(unsigned m){return __builtin_popcount(m);}
bool has(unsigned m,int i){return (m&bit(i))!=0;}

// Lower log table at j/2^14. See damping/two-noisy.md for all errors.
I table[32769];
void logs(){
    for(I j=16384;j<=32768;j++){
        I a=j-16384,b=j+16384,p=L*a/b;
        for(int k=1;k<=31;k+=2){
            table[j]+=2*(p/k);
            p=I((__int128)p*(a*a)/(b*b));
        }
    }
}
I low(I x){
    assert(x>0 && x<=(I(1)<<57));
    int e=63-__builtin_clzll(x);
    I u=e<=30 ? (x<<(30-e)) : (x>>(e-30));
    I j=u>>16, a=j<<16;
    return e*table[32768]+table[j]+L*(u-a)/a-512;
}
I high(I x){return low(x)+10000;}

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
struct Rectangle{
    int x[4];
} rect[100];
struct Cut{
    int a[36],n=0;
    unsigned box[4]={};
    bool neutral=false;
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
bool classify(unsigned mask){
    bool special=false;
    for(auto &c:cuts){
        c.neutral=c.n==36;
        for(auto box:c.box)if((box&mask) && (box&~mask))c.neutral=false;
        if(c.neutral)special=true;
    }
    return special;
}

bool special,anchor[100],frozen;
unsigned mask;
struct Knot {
    int tick;
    I plus,minus;
};
vector<Knot> grid;
// Signed division toward +infinity for d>0.
I divup(I n,I d){assert(d>0);return n/d+(n%d>0);}
void create(unsigned m){
    mask=m;
    special=classify(mask);
    frozen=mask==99 || mask==231 || mask==7399;
    fill(anchor,anchor+100,false);
    for(auto& c:cuts)if(c.neutral)for(int j=0;j<c.n;j++)anchor[c.a[j]]=true;
    vector<int> t={0,88,108,132,162,200,248,256,312,380,460,552,656,776,920,1100,
                   1320,1584,1900,2280,2688,3072,3380,3620,3800,3920,4000,4048,4072};
    if(special)t.insert(t.end(),{4084,4090,4093,4094,4095});
    t.push_back(B);
    grid.clear();
    for(int a:t)grid.push_back({a,0,0});
    for(size_t k=2;k<t.size();k++){
        I a=t[k-1],b=t[k],d=b-a;
        auto &p=grid[k-1], &q=grid[k];
        if(b==B && special){
            assert(d==1);
            p.plus=max(p.plus,divup(L*d*d,2*B*(B+a)));
            q.minus=max(q.minus,L/B);
        }else{
            I hi=divup(L*d*d,8*B*(B+a));
            I lo=b==B?divup(3*L*d,8*B):divup(L*d*d,8*B*(B-b));
            p.plus=max(p.plus,hi);q.plus=max(q.plus,hi);
            p.minus=max(p.minus,lo);q.minus=max(q.minus,lo);
        }
    }
}

// A rectangle crossed by a neutral cut has an exact zero excess there.
// For three rectangular masks a second endpoint comparison is useful.
void fixed_endpoint(){
    for(int a=0;a<100;a++)if(anchor[a]){
        int ref=0,top=0,bad=0;
        for(auto &c:cuts){
            if(find(c.a,c.a+c.n,a)==c.a+c.n)continue;
            int p=1;
            bool rare=false;
            for(int x:rect[a].x)for(unsigned box:c.box)if(has(box,x)){
                int n=pop(box&mask);
                if(has(mask,x))p*=n;
                else if(n)rare=true;
            }
            if(c.neutral){
                assert(ref==0 || p==ref);
                ref=p;
            }
            top=max(top,p);
            if(rare)bad=max(bad,p);
        }
        assert(top==ref && bad<ref && ref>0 && ref<=1296 && B>2*1296);
    }
}
long long checks=0,evals=0,blocks=0,retries=0;
int maxstep=0;
// Each block entry is one sign and one knot or the small-strength reserve.
struct Block {
    double b[25],line[100],m[100],base[100],f[225][36],w[225][36],t;
    int s;
    bool fixed;
    Knot k;
    void init(int side,int index){
        s=side;k=grid[index];t=double(k.tick)/B;
        fixed=frozen && s==1 && k.tick==B;
        for(int x=0;x<25;x++)b[x]=1+(has(mask,x)==bool(s)?t:-t);
        for(int a=0;a<100;a++){
            line[a]=m[a]=base[a]=0;
            for(int x:rect[a].x){
                m[a]+=b[x];
                if(b[x])base[a]+=b[x]*log(b[x]);
                line[a]+=2*log(8./9)*b[x];
                for(int j=0;j<5;j++)line[a]+=.5*log(1.5)*(b[(x/5)*5+j]+b[5*j+x%5]);
                line[a]-=double(has(mask,x)==bool(s)?k.plus:k.minus)/L;
            }
        }
        for(int r=0;r<225;r++)fill(w[r],w[r]+36,1.);
    }

    // Integer upper bounds on (forecast cost - line price + chord allowance)/t.
    // At zero use the relative entropy reserve, in the same units.
    void certificate(I *h)const{
        I beta=low(8)-high(9),alpha=low(3)-high(2);
        I g[25],phi[25];
        for(int x=0;x<25;x++){
            g[x]=B+(has(mask,x)==bool(s)?k.tick:-k.tick);
            phi[x]=g[x]?g[x]*low(g[x]):0;
        }
        I offset[100]={};
        for(int a=0;a<100;a++){
            I total=0,lines=0;
            for(int x:rect[a].x){
                total+=g[x];
                for(int j=0;j<5;j++)lines+=g[(x/5)*5+j]+g[5*j+x%5];
                offset[a]+=B*(has(mask,x)==bool(s)?k.plus:k.minus)-phi[x];
            }
            // Every complete row and column appeared at its two corners.
            // Rebuild their union with multiplicity one per line (two at a corner).
            I direct=0;
            for(int j=0;j<5;j++){
                direct+=g[5*(rect[a].x[0]/5)+j]+g[5*(rect[a].x[3]/5)+j];
                direct+=g[5*j+rect[a].x[0]%5]+g[5*j+rect[a].x[3]%5];
            }
            assert(lines%2==0 && lines/2==direct);
            if(mask==1 && s==1 && k.tick==256 && a==0)
                assert(direct==19*B && (lines-direct)==76*4*k.tick);
            offset[a]-=2*total*beta+direct*alpha;
        }
        for(int r=0;r<225;r++){
            auto &c=cuts[r];
            if(c.neutral)continue; // handled exactly on anchor words
            I weight[36],d[25]={},sum=0;
            for(int j=0;j<c.n;j++){
                assert(w[r][j]>=0 && w[r][j]<=1);
                I z=weight[j]=max(I(1),I(w[r][j]*W));
                assert(z<=W && (!fixed || z==W));
                sum+=z;
                auto &p=rect[c.a[j]].x;
                for(int i=0;i<4;i++)d[p[3-i]]+=z*g[p[i]];
            }
            if(!k.tick){
                for(int j=0;j<c.n;j++){
                    int a=c.a[j];
                    I value=c.n==36?2*(high(sum)-low(36*weight[j])):-(12*L/5);
                    h[a]=max(h[a],value);
                }
                continue;
            }
            for(auto &v:d)if(v)v=high(v);
            for(int j=0;j<c.n;j++){
                int a=c.a[j];
                if(fixed && anchor[a])continue; // checked by fixed_endpoint()
                I cost=offset[a],lw=low(weight[j]);
                auto &p=rect[a].x;
                for(int i=0;i<4;i++){
                    if(!g[p[i]])continue;
                    assert(d[p[3-i]]>0);
                    cost+=g[p[i]]*(d[p[3-i]]-lw);
                }
                h[a]=max(h[a],divup(cost,4*k.tick));
            }
        }
    }
    // Trial generation only. No correctness assumption on the iteration.
    void cost(double *h){
        for(int r=0;r<225;r++){
            auto &c=cuts[r];
            if(c.neutral)continue;
            if(!t){
                double d=0;
                for(int j=0;j<c.n;j++)d+=w[r][j];
                for(int j=0;j<c.n;j++){
                    int a=c.a[j];
                    f[r][j]=c.n==36?2*log(d/(c.n*w[r][j])):-2.4;
                    h[a]=max(h[a],f[r][j]);
                }
                continue;
            }
            double d[25]={};
            for(int j=0;j<c.n;j++){
                auto &p=rect[c.a[j]].x;
                for(int i=0;i<4;i++)d[p[3-i]]+=b[p[i]]*w[r][j];
            }
            for(auto &v:d)if(v)v=log(v);
            for(int j=0;j<c.n;j++){
                int a=c.a[j];auto &p=rect[a].x;
                if(fixed&&anchor[a])continue;
                double z= -base[a]-m[a]*log(w[r][j])-line[a];
                for(int i=0;i<4;i++)z+=b[p[i]]*d[p[3-i]];
                f[r][j]=z/(4*t);
                h[a]=max(h[a],f[r][j]);
            }
        }
    }
    void update(double *target){
        if(fixed)return;
        for(int r=0;r<225;r++){
            auto &c=cuts[r];
            if(c.neutral || (!t&&c.n!=36))continue;
            double sum=0;
            for(int j=0;j<c.n;j++){
                int a=c.a[j];
                double dx=(f[r][j]-target[a])*(t?(m[a]?4*t/m[a]:0):.5);
                w[r][j]*=exp(clamp(dx,-10.,10.));sum+=w[r][j];
            }
            for(int j=0;j<c.n;j++)w[r][j]/=sum;
        }
    }
} v[100];

bool certify(int n,bool alone){
    I h[2][100];
    const I missing=-(I(1)<<60);
    for(auto &row:h)fill(row,row+100,missing);
    for(int i=0;i<n;i++)v[i].certificate(h[v[i].s]);
    checks+=n;
    for(int a=0;a<100;a++){
        if(anchor[a]||alone){
            if(max(h[0][a],h[1][a])>0)return false;
        }else{
            assert(min(h[0][a],h[1][a])>missing);
            if(h[0][a]+h[1][a]>0)return false;
        }
    }
    return true;
}
// Check every opposite pair between two half-open index lists at once.
// In alone mode also require each sign separately to fit the line price.
bool block(int l,int r,int u,int b,int steps,bool alone=false,int warm=0){
    int n=0;
    for(int i=l;i<r;i++)v[n++].init(0,i);
    for(int i=u;i<b;i++)v[n++].init(1,i);
    for(int step=0;step<=steps;step++){
        double h[2][100],p[2][100];
        for(auto &row:h)fill(row,row+100,-1e10);
        for(int i=0;i<n;i++)v[i].cost(h[v[i].s]);
        evals+=n;
        // A direct entropy tilt often settles a whole small-strength strip.
        if(step==0 && (l==0 || u==0)){
            int z=l==0?0:1;
            auto &zero=v[l==0?0:r-l];
            assert(zero.s==z && !zero.k.tick);
            double highest=0;
            for(int a=0;a<100;a++)if(!anchor[a])highest=max(highest,h[1-z][a]);
            for(int j=0;j<225;j++)for(int i=0;i<cuts[j].n;i++){
                int a=cuts[j].a[i];
                zero.w[j][i]=exp(((anchor[a]?0:h[1-z][a])-highest)/2);
            }
            if(certify(n,alone)){
                blocks++;
                return true;
            }
            for(auto &row:zero.w)fill(row,row+36,1.);
        }
        double armax=-1e10;
        for(int a=0;a<100;a++){
            double x=(anchor[a]||alone)?max(h[0][a],h[1][a]):h[0][a]+h[1][a];
            armax=max(armax,x);
            p[0][a]=step>=warm&&!anchor[a]&&!alone?(h[0][a]-h[1][a])/2:0;
            p[1][a]=-p[0][a];
        }
        if(armax< -1e-6 && certify(n,alone)){
            blocks++;
            maxstep=max(maxstep,step);
            return true;
        }
        if(step<steps)for(int i=0;i<n;i++)v[i].update(p[v[i].s]);
    }
    return false;
}
int failed=0;
long long pairs=0;
void cover(int l,int r,int u,int b,int depth=0){
    assert(l<r && u<b);
    int it=depth==0?10:(r-l<=2&&b-u<=2?50:16);
    if(block(l,r,u,b,it)){
        pairs+=(r-l)*(b-u);
        return;
    }
    if(r-l==1&&b-u==1){
        retries++;
        if(block(l,r,u,b,160,false,2) || block(l,r,u,b,220,false,0)){
            pairs++;
            return;
        }
        printf("Uncovered mask %u sign-zero tick %d sign-one tick %d\n",
               mask,grid[l].tick,grid[u].tick);
        fflush(stdout);
        failed++;
        return;
    }
    if(r-l>=b-u){
        int m=(l+r)/2;
        cover(l,m,u,b,depth+1);
        cover(m,r,u,b,depth+1);
    }else{
        int m=(u+b)/2;
        cover(l,r,u,m,depth+1);
        cover(l,r,m,b,depth+1);
    }
}
void test(unsigned m){
    create(m);
    if(frozen)fixed_endpoint();
    int n=grid.size();
    assert(n==(special?35:30) && grid[0].tick==0 && 46*grid[1].tick<=B &&
           16*grid[7].tick==B && grid[12].tick==656 && grid.back().tick==B);
    for(int j=1;j<n;j++)assert(grid[j].tick>grid[j-1].tick);
    // Up to grid[7] use the near-silent estimate. Through grid[12]
    // each sign also has an independent line price.
    if(!block(7,13,7,13,40,true)){
        printf("Uncovered single-column mask %u\n",m);
        failed++;
    }
    // Weak index set [0,13), strong index set [12,n).
    // Zero denotes the entire origin strip, without taking a limit.
    cover(0,1,12,n);
    cover(12,n,0,1);
    cover(1,13,12,n);
    cover(12,n,1,13);
    cover(12,n,12,n);
}
int main(int argc,char**){
    logs();
    setup();
    auto masks=representatives();
    assert(masks.size()==1507);
    if(argc!=1)return 2;
    vector<unsigned> specialMasks;
    int tested=0;
    for(unsigned m:masks){
        if(classify(m))specialMasks.push_back(m);
        if(m==0 || m==1023)continue; // one-site proof
        test(m);
        tested++;
    }
    assert((specialMasks==vector<unsigned>{0,99,231,1023,7399,3248028}));
    if(failed)return 1;
    assert(tested==1505 && pairs==1501LL*18*(26+18)+4LL*23*(26+23));
    printf("Predicates %zu, computed %d, signed pairs %lld, uncovered %d\n",
           masks.size(),tested,pairs,failed);
}
