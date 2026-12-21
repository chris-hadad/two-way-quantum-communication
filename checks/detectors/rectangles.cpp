// Sharp first reports. See damping/two-saved.md.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef NDEBUG
#error "Compile with assertions enabled"
#endif
using namespace std;
using U = uint64_t;
using Mask = uint32_t;
using Four = array<int,4>;
constexpr int W = 24*24;
constexpr int K = 3;
constexpr U cost(int t) { return U(6*t)*(6*t)*(6*t)*(6*t); }
constexpr U lim = cost(W);
constexpr Mask one(int x) { return Mask(1)<<x; }
int bits(Mask m) { return __builtin_popcount(m); }
struct Block {
    Four x;
    Mask rect[64][4], full[4];
};
Block blocks[100];
int idx[25][25];
int site(int a,int b,int i) {
    // The four corners are sorted lexicographically within a block.
    return (i&2 ? a/5 : b/5)*5+(i&1 ? a%5 : b%5);
}
void setup() {
    int t=0;
    for(int a=0;a<25;a++) for(int b=0;b<25;b++)
    if(a/5<b/5 && a%5<b%5){
        Block& p=blocks[t];
        for(int i=0;i<4;i++) {
            int x=p.x[i]=site(b,a,i), e=site(a,b,i);
            idx[x][e]=t;
            for(int y=0;y<25;y++) if(y/5!=e/5 && y%5!=e%5)
                p.full[i]|=one(y);
        }
        for(int t0=0;t0<64;t0++){
            int v=t0;
            int row[5],col[5];
            for(int i=0;i<5;i++){
                row[i]=i==a/5?0:i==b/5?2:2*(v&1);
                if(i!=a/5 && i!=b/5) v>>=1;
                col[i]=i==a%5?0:i==b%5?1:v&1;
                if(i!=a%5 && i!=b%5) v>>=1;
            }
            for(int y=0;y<25;y++) p.rect[t0][row[y/5]+col[y%5]]|=one(y);
        }
        t++;
    }
    assert(t==100 && blocks[0].x==Four({0,1,5,6}));
    for(int h=0; h<100; ++h){
        const Block& p=blocks[h];
        for(int i=0;i<4;i++){
            int e=p.x[3-i];
            assert(bits(p.full[i])==16);
            bool attained=false;
            for(int c=0;c<64;c++) {
                assert((p.rect[c][i]&p.full[i])==p.rect[c][i]);
                assert(p.rect[c][i]&one(p.x[i]));
                attained|=p.rect[c][i]==p.full[i];
            }
            assert(attained);
            for(int y=0;y<25;y++) if(p.full[i]&one(y)){
                const Four& corners=blocks[idx[e][y]].x;
                auto pos=find(corners.begin(),corners.end(),e);
                assert(pos!=corners.end() && corners[3-(pos-corners.begin())]==y);
            }
        }
        for(int c=0;c<64;c++){
            // All other rows and columns join exactly one of the two sides.
            for(int y=0;y<25;y++) for(int i=0;i<4;i++){
                int x=p.x[i];
                bool row=(p.rect[c][i]&one(5*(y/5)+x%5))!=0;
                bool col=(p.rect[c][i]&one(5*(x/5)+y%5))!=0;
                assert(bool(p.rect[c][i]&one(y))==(row && col));
            }
            for(int d=0;d<c;d++) assert(p.rect[c][0]!=p.rect[d][0]);
        }
    }
}

int f[25], k;
Mask color[4];
void masks(){
    fill(color,color+4,0);
    for(int j=0;j<25;j++) color[f[j]]|=one(j);
}
int sum(Mask m,int e,const int* w){
    if(!w) return bits(m);
    int s=0;
    while(m){
        int y=__builtin_ctz(m);
        s+=w[idx[e][y]];
        m&=m-1;
    }
    return s;
}
U product(const Block& p,const int* w){
    // nullptr denotes unit weights. Maximize separately for each color,
    // using just one cut pair on all the corners carrying that color.
    U answer=1;
    int todo=15;
    while(todo){
        int l=__builtin_ctz(todo);
        int s=f[p.x[l]];
        int js[4],n=0;
        for(int i=l;i<4;i++) if(f[p.x[i]]==s){
            js[n++]=i;
            todo^=1<<i;
        }
        if(n==1){
            // The two singleton cuts around the opposite corner attain full.
            answer*=sum(color[s]&p.full[l],p.x[3-l],w);
        } else {
            U best=0;
            for(int c=0;c<64;c++){
                U m=1;
                for(int h=0;h<n;h++){
                    int i=js[h];
                    m*=sum(color[s]&p.rect[c][i],p.x[3-i],w);
                }
                best=max(best,m);
            }
            answer*=best;
        }
    }
    return answer;
}
int root(U z){
    // The capped least integer t such that (6t)^4 >= z.
    if(z>=lim) return W;
    int a=0,b=W;
    while(b-a>1){
        int c=(a+b)/2;
        if(cost(c)<z) a=c;
        else b=c;
    }
    return b;
}
int coarse(const Block& p) {
    Mask cover=0;
    for(int i=0;i<4;i++) cover|=color[f[p.x[i]]]&p.full[i];
    return (W/24)*min(24,bits(cover));
}
void lower(int* w){
    int v[100];
    for(int i=0;i<100;i++) v[i]=min(w[i],root(product(blocks[i],w)));
    copy(v,v+100,w);
}
int solve() {
    if(product(blocks[0],nullptr)<=1296) return 0;
    int w[100];
    for(int i=0;i<100;i++) w[i]=coarse(blocks[i]);
    for(int r=1;r<=K;r++){
        if(product(blocks[0],w)<=lim) return r;
        if(r<K) lower(w);
    }
    return K+1;
}

const Four patterns[]={{0,1,2,3},{0,0,1,2},{0,1,2,0},{0,0,1,1},{0,1,1,0},{0,0,0,1}};
using Strip = array<int,2>;
using Border = array<Strip,3>;
vector<Border> orders(int a,int b,int c,int d){
    vector<Strip> strips;
    for(int i=0;i<k;i++) for(int j=0;j<k;j++)
        if((i==a || i==b) && (j==c || j==d)) strips.push_back({i,j});
    vector<Border> res;
    for(auto x:strips) for(auto y:strips) for(auto z:strips)
        if(x<=y && y<=z) res.push_back({x,y,z});
    return res;
}
U visits,stats[K+2];
void run(int pat){
    fill(stats,stats+K+2,0); visits=0;
    Four m=patterns[pat];
    k=1+*max_element(m.begin(),m.end());
    for(int i=0;i<4;i++) f[blocks[0].x[i]]=m[i];
    auto rows=orders(m[0],m[2],m[1],m[3]);
    auto cols=orders(m[0],m[1],m[2],m[3]);
    for(auto a:rows) for(auto b:cols) {
        for(int i=0;i<3;i++) for(int j=0;j<2;j++){
            f[5*(i+2)+j]=a[i][j];
            f[i+2+5*j]=b[i][j];
        }
        int num=1;
        for(int j=0;j<9;j++) num*=k;
        for(int middle=0;middle<num;middle++){
            visits++;
            int v=middle;
            for(int i=2;i<5;i++) for(int j=2;j<5;j++){
                f[5*i+j]=v%k;
                v/=k;
            }
            masks();
            int z=solve();
            if(z==K+1 && !stats[z]){
                printf("unresolved ");
                for(int j=0;j<25;j++) printf("%d",f[j]);
                printf("\n"); fflush(stdout);
            }
            stats[z]++;
        }
    }
    constexpr U expected[]={104857600,1574640,7873200,10240,204800,8192};
    assert(visits==expected[pat]);
    printf("pattern %d visits %llu",pat,(unsigned long long)visits);
    for(int r=0;r<K+2;r++) if(stats[r]) printf(" r%d=%llu",r,(unsigned long long)stats[r]);
    printf("\n"); fflush(stdout);
    if(stats[K+1]) exit(1);
}
void controls(){
    fill(f,f+25,0);
    masks();
    for(const Block& p:blocks) assert(product(p,nullptr)==1296);
    // Unit weights fail on an explicit deterministic binary grid.
    const char* grid="00000" "11111" "00000" "00001" "11111";
    for(int i=0;i<25;i++) f[i]=grid[i]-'0';
    masks();
    assert(product(blocks[0],nullptr)==1440 && solve()==3);
    int w[100];
    fill(w,w+100,W);
    printf("control threshold %llu, products",(unsigned long long)lim);
    for(int r=0;r<=3;r++){
        if(r==1) for(int i=0;i<100;i++) w[i]=coarse(blocks[i]);
        if(r>1) lower(w);
        printf(" %llu",(unsigned long long)product(blocks[0],w));
    }
    printf("\n");
    for(int i=0;i<100;i++) assert(product(blocks[i],w)<=cost(w[i]));
    for(int t=1;t<W;t++){
        assert(root(cost(t))==t);
        assert(root(cost(t)+1)==t+1);
    }
}
int main(int argc, char**){
    if(argc!=1)return 2;
    setup();
    controls();
    for(int i=5;i>=0;i--) run(i);
    puts("Every distinguished rectangle passed.");
}
