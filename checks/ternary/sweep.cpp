// Two saved flags, continuum sweep at nine interior knots.
// Apple Silicon. Compile in C++20 with assertions and signed overflow traps.
#include <algorithm>
#include <array>
#include <arm_neon.h>
#include <cassert>
#include <cstdio>
#include <cstring>
#include <vector>
#include <set>
#include <bit>
static_assert(std::endian::native==std::endian::little);
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using I = long long;
using U = unsigned long long;
using H = uint16x8_t;
constexpr int W=192, S=2048, R=65536;
constexpr int D=32;
int A;
constexpr int radii[9]={165,165,131,92,80,92,131,165,165};
constexpr int knots[9]={1,4,8,12,16,20,24,28,31};
int g;
int bias(int s,int x){return x==1?(s?D-A:A):((x==2)^s)?D:0;}

constexpr I L=I(1)<<40;

I below(I n,I d){
    assert(n>=d && n<=2*d && d>0);
    I y=L*(n-d)/(n+d),p=y,v=0;
    for(int j=1;j<=31;j+=2){
        v+=2*(p/j);
        p=(__int128(p)*y*y)>>(2*40);
    }
    return v;
}
I low(int n){
    assert(n>0 && n<=D*16*W);
    int j=31-__builtin_clz(n);
    return j*below(2,1)+below(n,1<<j);
}
int down(int k,int scale){
    // Lower bound on scale * 8 ln(6k/W).
    I t=(low(6*k)-low(W)-2000)*(8*scale);
    return t>=0 ? int(t/L) : -int((-t+L-1)/L);
}
int up(int b,int v,int base,int scale){
    if(v==base*b)return 0;
    __int128 t=__int128(low(v)-low(base*b)+2000)*(2*b*scale);
    I den=L*D;
    return t>0 ? int((t+den-1)/den) : -int((-t)/den);
}

struct Edge{
    int a,b,g[8];
};
struct Block{int x[4];};
struct Cut{int n,list[36];};
Edge edges[10];
Block blocks[100];
Cut cuts[225];
int indexe[5][5];
// A quadrant holds table offsets 100*y+B(y,e), preceded by its size.
int qrow[100][4][64][17];
int code[2][3][W*16*D+1];
int raw[2][3][16*D+1],mxcharge[5],cxcharge[5],marks[100];
int wr[65536],nextw[W+1];
int cutoff,coarse;

void setup(){
    int t=0;
    for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
        indexe[i][j]=indexe[j][i]=t;
        auto &e=edges[t++];
        e.a=i; e.b=j;
        int q=0;
        for(int r=0;r<32;r++)if((r>>i&1) && !(r>>j&1)){
            e.g[q++]=r;
        }
        assert(q==8);
    }
    assert(t==10);
    for(int a=0;a<10;a++)for(int b=0;b<10;b++){
        auto p=edges[a],q=edges[b];
        auto &u=blocks[10*a+b];
        for(int i=0;i<4;i++)u.x[i]=5*(i&2?p.b:p.a)+(i&1?q.b:q.a);
    }
    int cnt=0,seen[100]={};
    for(int a=1;a<32;a++)if(__builtin_popcount(a)<=2)
    for(int b=1;b<32;b++)if(__builtin_popcount(b)<=2){
        auto &c=cuts[cnt++];
        for(int h=0;h<100;h++){
            auto p=edges[h/10],q=edges[h%10];
            if(((a>>p.a ^ a>>p.b)&1) && ((b>>q.a ^ b>>q.b)&1)){
                assert(c.n<36);
                c.list[c.n++]=h; seen[h]++;
            }
        }
    }
    assert(cnt==225);
    for(int x:seen)assert(x==64);
    for(int a=0;a<10;a++)for(int b=0;b<10;b++){
        int h=a*10+b;
        for(int k=0;k<4;k++){
            int x=blocks[h].x[k],e=blocks[h].x[3-k];
            for(int m=0;m<64;m++){
                int r=edges[a].g[m/8]^(k&2?31:0);
                int c=edges[b].g[m%8]^(k&1?31:0);
                auto p=qrow[h][k][m];
                int n=0;
                bool found=false;
                for(int y=0;y<25;y++)if((r>>(y/5)&1)&&(c>>(y%5)&1)){
                    assert(n<16 && y/5!=e/5 && y%5!=e%5);
                    int u=10*indexe[e/5][y/5]+indexe[e%5][y%5];
                    bool opposite=false;
                    for(int j=0;j<4;j++)if(blocks[u].x[j]==e)
                        opposite=blocks[u].x[3-j]==y;
                    assert(opposite);
                    p[++n]=100*y+u; found|=x==y;
                }
                assert(found);
                *p=n;
            }
        }
    }
    for(int s=0;s<2;s++)for(int j=0;j<3;j++){
        int b=bias(s,j);
        if(!b)continue;
        for(int i=1;i<=16*D;i++)raw[s][j][i]=up(b,i,1,S);
        for(int i=1;i<=16*W*D;i++)code[s][j][i]=up(b,i,W,R);
    }
    for(int i=0;i<=4;i++){
        mxcharge[i]=(2*i*S*g+9999)/10000;
        cxcharge[i]=(2*i*R*g+9999)/10000;
    }
    int limit[W+1]={};
    for(int k=1;k<=W;k++){
        limit[k]=down(k,S); nextw[k]=down(k,R);
        if(k>1)assert(limit[k]>=limit[k-1] && nextw[k]>nextw[k-1]);
    }
    for(int i=0;i<65536;i++)wr[i]=int(lower_bound(limit+1,limit+W+1,i)-limit);
    cutoff=nextw[W]; coarse=limit[W];
}
uint8_t f[25];
int w[100],bad[100],mxw[100][2];
H maskcost[100][2][8];
struct Scores{H side[2][5];};
Scores score[32][10];
uint64_t pack[17*17*17];
// Pack the four nonzero corner costs by counts of the three labels.
void initialize(){
 for(int i=0;i<=16;i++)for(int j=0;j<=16-i;j++)for(int k=0;k<=16-i-j;k++){
   int u=k*D+j*A,v=i*D+j*(D-A);
   int a[4]={raw[0][2][u],raw[0][1][u],raw[1][0][v],raw[1][1][v]};
   uint64_t z=0;
   for(int t=0;t<4;t++){
       assert(a[t]<16384);
       z|=uint64_t(max(0,a[t]))<<(16*t);
   }
   pack[i+17*j+289*k]=z;
 }
}
int cheap(){
   uint64_t vals[32][32]; H all[32][4],base[5][4];
   constexpr uint16_t step[3]={1,17,289};
   for(int i=0;i<5;i++){
     H x={0,1,0,1,0,1,0,1};
     H y={0,0,1,1,0,0,1,1};
     H a={0,0,0,0,1,1,1,1};
     base[i][0]=x*step[f[i*5]]+y*step[f[i*5+1]]+a*step[f[i*5+2]];
     base[i][1]=base[i][0]+step[f[i*5+3]];
     base[i][2]=base[i][0]+step[f[i*5+4]];
     base[i][3]=base[i][1]+step[f[i*5+4]];
   }
   for(int j=0;j<4;j++)all[0][j]=vdupq_n_u16(0);
   for(int r=1;r<31;r++){
     int u=__builtin_ctz(r);
     for(int j=0;j<4;j++){
       H a=all[r][j]=all[r&(r-1)][j]+base[u][j];
       for(int k=0;k<8;k++)if(8*j+k<31)vals[r][8*j+k]=pack[a[k]];
     }
   }
   for(int r=1;r<31;r++)for(int j=0;j<10;j++)for(int t=0;t<2;t++){
     uint64_t ar[8];
     for(int i=0;i<8;i++)ar[i]=vals[r][edges[j].g[i]^(t*31)];
     uint16_t entries[32];
     memcpy(entries,ar,sizeof(ar));
     uint16x8x4_t hh=vld4q_u16(entries);
     for(int i=0;i<4;i++)score[r][j].side[t][i]=hh.val[i];
   }
   int n=0;
   constexpr int ch[2][3]={{4,1,0},{2,3,4}};
   H zero={};
   for(int h=0;h<100;h++){
      int*a=blocks[h].x;
      int t=0;for(int i=0;i<4;i++)t+=f[a[i]]==1;
      marks[h]=t;
      for(int s=0;s<2;s++){
        int k[4];for(int i=0;i<4;i++)k[i]=ch[s][f[a[i]]];
        H mx=zero;
        for(int i=0;i<8;i++){
           int r=edges[h/10].g[i],c=h%10;
           H y=score[r][c].side[0][k[0]];
           y+=score[r][c].side[1][k[1]];
           y+=score[31-r][c].side[0][k[2]];
           y+=score[31-r][c].side[1][k[3]];
           maskcost[h][s][i]=y;mx=vmaxq_u16(mx,y);
        }
        mxw[h][s]=vmaxvq_u16(mx);
      }
      int index=mxw[h][0]+mxw[h][1]+mxcharge[t];
      assert(index>=0 && index<65536);
      int v=wr[index];
      w[h]=min(v,W);if(v>W)bad[n++]=h;
   }
   return n;
}
int table[2][2500];
I visits=0;
constexpr int trim=320;
template<bool lower=false> int large(int h){
    auto &p=blocks[h];
    int mx[2]={-9999999,-9999999};
    for(int s=0;s<2;s++){
        int bound=lower?mxw[h][s]-trim:coarse-mxw[h][1-s]-mxcharge[marks[h]];
        // During a decrease, this cap pays for every skipped cut.
        if(lower) mx[s]=bound*(R/S);
        for(int j=0;j<8;j++){
            H sel=bound<0?vdupq_n_u16(65535):vcgtq_u16(maskcost[h][s][j],vdupq_n_u16(bound));
            U mask=vget_lane_u64(vreinterpret_u64_u8(vmovn_u16(sel)),0);
            while(mask){
                int idx=__builtin_ctzll(mask)/8;mask&=~(255ULL<<(8*idx));
                int i=8*j+idx;
                visits++;
                int total=0;
                for(int v=0;v<4;v++){
                    int mult=f[p.x[v]];
                    if(!bias(s,mult))continue;
                    auto offsets=qrow[h][v][i];
                    int value=0;
                    for(int j=1;j<=*offsets;j++)value+=table[s][offsets[j]];
                    total+=code[s][mult][value];
                }
                mx[s]=max(mx[s],total);
            }
        }
    }
    int total=mx[0]+mx[1]+cxcharge[marks[h]];
    if(lower)return min(W,int(lower_bound(nextw+1,nextw+W+1,total)-nextw));
    return total>cutoff;
}
int second(){
    int mx[2][100];
    for(int s=0;s<2;s++){
        for(int &v:mx[s])v=-1000000000;
        int a[100][4];
        for(int h=0;h<100;h++)for(int j=0;j<4;j++){
            int x=f[blocks[h].x[j]]; a[h][j]=bias(s,x);
        }
        for(auto &c:cuts){
            int q[25]={};
            for(int k=0;k<c.n;k++){
                int h=c.list[k];
                for(int j=0;j<4;j++)q[blocks[h].x[3-j]]+=w[h]*a[h][j];
            }
            for(int k=0;k<c.n;k++){
                int h=c.list[k],v=0;
                for(int j=0;j<4;j++)v+=code[s][f[blocks[h].x[j]]][q[blocks[h].x[3-j]]];
                mx[s][h]=max(mx[s][h],v);
            }
        }
    }
    int n=0;
    for(int h=0;h<100;h++){
        int v=mx[0][h]+mx[1][h]+cxcharge[marks[h]];
        if(v>cutoff)bad[n++]=h;
        else{
            int k=int(lower_bound(nextw+1,nextw+W+1,v)-nextw);
            w[h]=min(w[h],k);
        }
    }
    return n;
}

I rr[6],cc[6];

bool solve(){
    int m=cheap();
    rr[0]+=m; cc[0]+=m>0;
    for(int r=1;r<=5 && m;r++){
        int t=m;
        if(r==2){
            int v[100];
            for(int i=0;i<100;i++)v[i]=min(w[i],large<true>(i));
            copy(v,v+100,w);
        }
        if(r>2)t=second();
        for(int j=0;j<25;j++)for(int h=0;h<100;h++){
            table[0][100*j+h]=w[h]*bias(0,f[j]);
            table[1][100*j+h]=w[h]*bias(1,f[j]);
        }
        m=0;
        for(int j=0;j<t;j++)if(large(bad[j]))bad[m++]=bad[j];
        rr[r]+=m; cc[r]+=m>0;
    }
    return !m;
}


struct Row{int digit[5],sorted,n,col[120],cand[120];};
Row rows[243];
void init(){
    for(int i=0;i<243;i++){
        auto &r=rows[i];
        int t=i;
        for(int j=5;j-->0;){r.digit[j]=t%3;t/=3;}
        array<int,5> p={0,1,2,3,4};
        int k=0;
        r.sorted=243;
        do{
            t=0;
            for(int j:p)t=3*t+r.digit[j];
            r.col[k++]=t; r.sorted=min(t,r.sorted);
        }while(next_permutation(p.begin(),p.end()));
        assert(k==120);
        for(int j=0;j<120;j++)if(r.col[j]==r.sorted)r.cand[r.n++]=j;
    }
}
using Grid=array<int,5>;
template<int n>
bool least(Grid q,Grid r){
    for(int i=0;i<n;i++){
        auto &u=rows[r[i]];
        if(u.sorted<q[0])return false;
        if(u.sorted>q[0])continue;
        for(int v=0;v<u.n;v++){
            int k=u.cand[v],z[n];
            for(int j=0;j<n;j++)z[j]=rows[r[j]].col[k];
            for(int j=0;j<n;j++)for(int h=j;h>0;h--)if(z[h]<z[h-1])swap(z[h],z[h-1]);
            for(int j=0;j<n;j++)if(z[j]!=q[j]){if(z[j]<q[j])return false;break;}
        }
    }
    return true;
}
I counts[6],mid[26],cases;
constexpr int expected[]={1507,11703,58994,204350,533241,1084333,1774815,
    2384144,2670760,2523896,2029295,1398554,829817,426673,190438,74618,
    25678,8004,2227,610,152,45,10,4,1,1};
bool partial=false;
bool endpoints=false;
I held=0,binary=0,neutral=0;
set<unsigned> flat;
void fold(){
    for(int a=0;a<32;a++)if(__builtin_popcount(a)==2)
    for(int b=0;b<32;b++)if(__builtin_popcount(b)==2)
    for(int t=0;t<16;t++){
        unsigned mask=0;
        for(int i=0;i<25;i++)if(t>>(2*(a>>(i/5)&1)+(b>>(i%5)&1))&1)mask|=1u<<i;
        flat.insert(mask);
    }
}
bool quadrant(){
    for(int a=0;a<32;a++)if(__builtin_popcount(a)==2)
    for(int b=0;b<32;b++)if(__builtin_popcount(b)==2){
        int val[4]={-1,-1,-1,-1};
        bool ok=true;
        for(int i=0;i<25;i++){
            auto &v=val[2*(a>>(i/5)&1)+(b>>(i%5)&1)];
            if(v>=0 && v!=f[i]){ok=false; break;}
            v=f[i];
        }
        if(ok)return true;
    }
    return false;
}
void visit(Grid q){
    unsigned mask[3]={};
    for(int j=0;j<25;j++){
        int v=f[j]=rows[q[j/5]].digit[j%5];
        mask[v]|=1u<<j;
    }
    mid[__builtin_popcount(mask[1])]++;
    if(!mask[0] || !mask[1] || !mask[2]){binary++;return;}
    bool edge=flat.count(mask[0]) || flat.count(mask[2]);
    if(edge && quadrant()){neutral++;return;}
    cases++;
    if((endpoints && edge) || (!endpoints && !solve())){
        held++;
        printf("tail ");
        for(int x:f)printf("%d",x);
        puts("");
    }
}
template<int n>
void extend(Grid q){
    for(int i=n?q[n-1]:0;i<243;i++){
        if(rows[i].sorted<(n?q[0]:i))continue;
        q[n]=i;
        if(!least<n+1>(q,q))continue;
        counts[n]++;
        if constexpr(n==2){if(partial && counts[n]%200)continue;}
        if constexpr(n<4)extend<n+1>(q);
        else{
            Grid c={},t={};
            for(int j=0;j<5;j++){
                c[j]=242-q[j];
                for(int h=0;h<5;h++)t[h]=3*t[h]+rows[q[j]].digit[h];
            }
            if(!least<5>(q,c)||!least<5>(q,t))continue;
            for(int &v:t)v=242-v;
            if(!least<5>(q,t))continue;
            counts[5]++;
            visit(q);
        }
    }
}

int main(int argc,char **argv){
    if(argc!=2 && argc!=3)return 2;
    if(argc==3){
        if(strcmp(argv[2],"sample"))return 2;
        partial=true;
    }
    if(strlen(argv[1])!=1 || argv[1][0]<'0'||argv[1][0]>'9')return 2;
    int k=argv[1][0]-'0';
    endpoints=k==9;
    if(!endpoints){
        A=knots[k];g=radii[k];
        setup();initialize();
    }
    init();fold();
    extend<0>({});
    if(!partial)for(int i=0;i<=25;i++)assert(mid[i]==expected[i]);
    assert(cases+binary+neutral==(partial?48745:16233870));
    assert(endpoints || held==cc[5]);
    printf("coverage %lld binary %lld neutral %lld tested\n",binary,neutral,cases);
    for(int j=0;j<=5;j++)printf("open %d %lld %lld\n",j,rr[j],cc[j]);
    printf("%s %d knot %d charge %d visits %lld pending %lld\n",
           partial?"sample":"full",k,A,g,visits,held);
}
