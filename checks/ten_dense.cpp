// Loss-conditioned verifier for [0.01573, 0.1]. See the projection proof.
// The inputs are the knots, per-row deficit targets,
// survivor-side prices indexed by the loss, and exact price checks.
// Only trial() selects proposals with floating point. All acceptance
// inequalities are checked with signed integers and directed rounding.
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using L = int64_t;
using Z = __int128;
using Vertex = array<L,5>;
using Region = array<Vertex,5>;

constexpr L U=L(1)<<46; // units per nat
constexpr L Q=L(1)<<32; // units per probability
constexpr L M=L(1)<<36; // units per likelihood
constexpr L D=120000, P=100000000000L;
constexpr int N=32768;
// Prior units are 1e-5. Fees, beta inputs and tilts use 1e-7.
constexpr int ds[4]={1573,3000,6000,10000};
constexpr int fees[4][7]={
    {61774,-48052,-93892,35774,35285,-48952,-84},
    {79246,-54303,-1654,-1654,-1765,-1765,6992},
    {34416,19098,15696,15696,15553,15553,23042},
    {}
};
constexpr int beta[7]={0,145825,31078,25766,0,0,0};
struct Row { int i,j,tilt; };
constexpr Row rows[]={
    {0,0,-2286}, {0,1,-2232}, {1,1,-2178}, {1,2,13049},
    {2,2,28275}, {2,3,14138}, {3,3,0}
};
constexpr L benchmark=780492; // upper bound in units of 1e-9
constexpr L targets[]={780510,820000,875000,800000,900000,970000,1080000};

[[noreturn]] void fail(const char *what){fprintf(stderr,"Failure: %s\n",what); exit(1);}
L down(Z n,Z d){
    Z value=n/d-(n%d<0);
    if(value<INT64_MIN || value>INT64_MAX)fail("integer range");
    return L(value);
}
L up(Z n,Z d){return -down(-n,d);}
L log_series(L a,L b,bool high){
    // 2 atanh(a/b), 0 <= a/b <= 1/3. Upper tail < 1/U.
    auto div = high ? up : down;
    L u=div(Z(U)*a,b), u2=div(Z(u)*u,U), power=u, sum=0;
    for(int j=1;j<31;j+=2){
        sum+=div(2*power,j);
        power=div(Z(power)*u2,U);
    }
    return sum+high;
}
// log(5/2) − (5/6) log 3 = (log 2 + 6 log(5/4) − 5 log(3/2))/6.
void check_target(){
    Z power=1;
    for(int i=0;i<31;i++)power*=3;
    if(18*U>=31*8*power)fail("series tail");
    L upper=log_series(1,3,true)+6*log_series(1,9,true)-5*log_series(1,5,false);
    if(Z(upper)*1000000000>=Z(benchmark)*6*U)fail("benchmark");
    if(100*(log_series(1,3,true)+log_series(1,9,true))>=92*U)fail("log bound");
    for(L target:targets) if(target<=benchmark)fail("target");
}
L log_below(L mass){
    // mass between 2 and Q. Return floor-directed log((5/2)*mass/Q) * U.
    static L lo=log_series(1,3,false), hi=log_series(1,3,true);
    L n=5*mass, d=2*Q, v=0;
    while(n<d){n*=2; v-=hi;}
    while(n>=2*d){d*=2; v+=lo;}
    return v+log_series(n-d,n+d,false);
}
// D times the true transition probability K(edge | endpoint).
int k(int j,int a,int b){
    if(a==b) return 0;
    return max(a,b)<2 ? 3*ds[j] : min(a,b)>=2 ? 20000+ds[j] : 40000-ds[j];
}
// u is the candidate W site, x the original survivor, e the loss.
// The slot is determined by the side containing x and by e.
L relative(int j,int mask,int u,int x,int e){
    int side=(mask>>x&1)?mask:(31^mask);
    if(!(side>>u&1)||(side>>e&1))fail("orientation");
    int n=__builtin_popcount(side), h=__builtin_popcount(side&3);
    if(h==0 || h==n)return 0;
    int slot=-1;
    if(n==4)slot=h-1;
    if(n==2)slot=2+(e>=2);
    if(n==3)slot=h==2 ? 6 : 4+(e>=2);
    if(slot<0 || slot>=7)fail("slot");
    L a=L(fees[j][slot])*10000;
    L b=j==0 ? (L(beta[slot])*10000/144)*144 : 0;
    if(b<0 || b%(n*n))fail("beta");
    int hu=u<2,hx=x<2;
    return a*(hu-hx)-(b/(n*n))*(n*hu-h)*(n*hx-h);
}
// Check both orientations of all separating cuts in original site labels.
// The dependence argument needs a uniform absolute price cap per knot.
void check_prices(){
    constexpr L caps[]={2000000000,800000000,350000000,0};
    for(int x=0;x<5;x++)for(int e=0;e<5;e++)if(x!=e){
        int cuts=0;
        for(int c=1;c<32;c++)if(__builtin_popcount(c)<=2 && (((c>>x)^(c>>e))&1)){
            cuts++;
            int side=(c>>x&1)?c:(31^c);
            for(int u=0;u<5;u++)if(side>>u&1)for(int j=0;j<4;j++){
                if(abs(relative(j,c,u,x,e))>caps[j])fail("price cap");
            }
        }
        if(cuts!=8)fail("all cuts");
    }
}
struct Line{L a,b;};
struct Family{
    L K[5][5]; // denominator 2*D*D
    L F[5]; // denominator 2*D*P
    int side[5], count[2][2]={};
    Family(int x,int y,int m,int mask){
        int i=rows[m].i, j=rows[m].j;
        // Exact cross products for the endpoint or mixed Bernstein row.
        for(int u=0;u<5;u++){
            side[u]=((mask>>u)^(mask>>x))&1;
            count[side[u]][u>=2]++;
            int old=side[u]?y:x, loss=side[u]?x:y;
            F[u]=L(k(i,x,y))*relative(j,mask,u,old,loss)
                +L(k(j,x,y))*relative(i,mask,u,old,loss);
            for(int v=0;v<5;v++)
                K[u][v]=L(k(i,x,y))*k(j,u,v)+L(k(j,x,y))*k(i,u,v);
        }
    }

    // Floating-point proposal only. Within either side, exchangeable
    // sites get equal masses. Newton adjusts its total H mass.
    Vertex trial(double t) const {
        double q[5], delta[5];
        for(int u=0;u<5;u++){
            auto &c=count[side[u]];
            q[u]=(side[u]?1-t:t)/(c[0]+c[1]);
            delta[u]=!c[0]||!c[1]?0:u<2?1./c[0]:-1./c[1];
        }
        for(int it=0; it<20;it++){
            double g[2]={}, H[2][2]={};
            for(int u=0;u<5;u++){
                g[side[u]]+=delta[u]*F[u]*D/P;
                for(int v=0;v<u;v++){
                    double w=q[u]+q[v];
                    double b[2]={}; b[side[u]]+=delta[u]; b[side[v]]+=delta[v];
                    double c=K[u][v]*log(2.5*w);
                    for(int r=0;r<2;r++){
                        g[r]+=c*b[r];
                        for(int s=0;s<2;s++) H[r][s]+=K[u][v]*b[r]*b[s]/w;
                    }
                }
            }
            for(int s=0;s<2;s++){
                bool fixed=!count[s][0]||!count[s][1];
                for(int u=0;u<5;u++) if(side[u]==s&&q[u]<1e-10&&g[s]*delta[u]>0) fixed=true;
                if(fixed){g[s]=0; H[s][s]=1; H[0][1]=H[1][0]=0;}
            }
            if(max(abs(g[0]),abs(g[1]))<1e-5)break;
            double det=H[0][0]*H[1][1]-H[0][1]*H[1][0];
            double step[2]={(H[0][1]*g[1]-H[1][1]*g[0])/det,
                            (H[1][0]*g[0]-H[0][0]*g[1])/det};
            double alpha=1;
            for(int u=0;u<5;u++){
                double dq=step[side[u]]*delta[u];
                if(dq<0) alpha=min(alpha,-.98*q[u]/dq);
            }
            for(int u=0;u<5;u++) q[u]+=alpha*step[side[u]]*delta[u];
        }
        L rest=Q;
        Vertex z{};
        for(int u=0;u<4;u++){
            if(!(q[u]>=0 && q[u]<=1))fail("proposal");
            z[u]=clamp<L>(L(q[u]*Q+.5),1,rest-(4-u));
            rest-=z[u];
        }
        z[4]=rest;
        return z;
    }
    // For any positive normalized z, KL nonnegativity lower bounds
    // the divergence by the expectation of log[(5/2)(z_u + z_v)].
    // Minimizing its site coefficient on each side uses only side mass.
    Line tangent(int index) const {
        Vertex z=trial(double(index)/N);
        L total=0;
        for(L coord:z){if(coord<=0||coord>Q)fail("site mass");total+=coord;}
        if(total!=Q) fail("normalization");
        Z weights[5]={};
        for(int u=0;u<5;u++)for(int v=0;v<u;v++){
            Z a=Z(K[u][v])*log_below(z[u]+z[v]);
            weights[u]+=a;weights[v]+=a;
        }
        L best[2]={100*U,100*U};
        for(int u=0;u<5;u++){
            int s=side[u];
            L b=down(weights[u],2*D*D)+down(Z(U)*F[u],2*D*P);
            best[s]=min(best[s],b);
        }
        return {best[0],best[1]};
    }
};
struct Edge{
    vector<Family> fam;
    vector<array<Line,8>> table;
    vector<bool> have;
    Edge(int x,int y,int m):table(N+1),have(N+1){
        for(int c=1;c<32;c++)if(__builtin_popcount(c)<=2&&(((c>>x)^(c>>y))&1)){
            fam.emplace_back(x,y,m,c);
        }
        if(fam.size()!=8)fail("cut enumeration");
    }
    auto &fetch(int h){
        if(!have[h]){
            for(int c=0;c<8;c++)table[h][c]=fam[c].tangent(h);
            have[h]=true;
        }
        return table[h];
    }
};
struct Proof{
    L nodes=0,leaves=0;
    int maxdepth=0;
    vector<Edge> types;
    Edge* pairtype[5][5]={};
    L linear[5]={};
    Proof(int m){
        types.emplace_back(0,1,m);types.emplace_back(0,2,m);types.emplace_back(2,3,m);
        for(int a=0;a<5;a++){
            // Homogenize the tilt and subtract the target per unit of mass.
            linear[a]=down(Z(U)*(L(a<2?3:-2)*rows[m].tilt*10000-targets[m]*500),5*P);
            for(int b=a+1;b<5;b++)pairtype[a][b]=&types[a>=2?2:b>=2?1:0];
        }
    }
    // Hold the same eight lines fixed over a whole simplex. Their
    // minimum is concave, so the five vertex checks are sufficient.
    void cover(Region &R,int depth){
        nodes++;maxdepth=max(maxdepth,depth);
        Z excess[5]={};
        L sums[5]={};
        for(int w=0;w<5;w++)for(int u=0;u<5;u++){
            excess[w]+=Z(linear[u])*R[w][u];
            sums[u]+=R[w][u];
        }
        for(int a=0;a<5;a++)for(int b=a+1;b<5;b++){
            L den=sums[a]+sums[b];
            if(den==0)continue;
            int h=clamp<int>((sums[a]*N+den/2)/den,N/16,15*N/16);
            const auto &lines=pairtype[a][b]->fetch(h);
            for(int w=0;w<5;w++){
                Z v=Z(U)*M*1000;
                for(const auto &p:lines) v=min(v,Z(p.a)*R[w][a]+Z(p.b)*R[w][b]);
                excess[w]+=v;
            }
        }
        if(*min_element(excess,excess+5)>0){leaves++;return;}
        Z diameter=-1;
        int p=0,q=0;
        for(int a=0;a<5;a++)for(int b=a+1;b<5;b++){
            Z dist=0;
            for(int u=0;u<5;u++){
                L d=R[a][u]-R[b][u];
                dist+=Z(d)*d;
            }
            if(dist>diameter){diameter=dist;p=a;q=b;}
        }
        if(depth>90 || nodes>50000000){
            for(int w=0;w<5;w++){
                for(L v:R[w])printf("%.9g ",double(v)/M);
                printf("excess %.12g\n",double(excess[w])/U/M);
            }
            fail("unresolved region");
        }
        Vertex mid;
        for(int u=0;u<5;u++){
            L s=R[p][u]+R[q][u];
            if(s%2!=0)fail("dyadic resolution");
            mid[u]=s/2;
        }
        for(int w:{p,q}){
            swap(R[w],mid);cover(R,depth+1);swap(R[w],mid);
        }
    }
    void run(int m){
        // For a sorted likelihood normalized to maximum M, each
        // vertex has a positive prefix at M and zeros elsewhere.
        int roots=0;
        for(int h=0;h<32;h++)if(__builtin_popcount(h)==2){
            int u=0,v=2;
            Region R{};
            for(int a=0;a<5;a++){
                int xy=(h>>a)&1 ? u++ : v++;
                for(int b=a;b<5;b++)R[b][xy]=M;
            }
            roots++;
            cover(R,0);
        }
        if(roots!=10||nodes!=2*leaves-roots)fail("incomplete tree");
        printf("row %d target %lld roots %d nodes %lld leaves %lld maxdepth %d\n",
               m,(long long)targets[m],roots,(long long)nodes,(long long)leaves,maxdepth);
        fflush(stdout);
    }
};


int main(){
    check_target();
    check_prices();
    for(int i=0;i<4;i++)for(int a=0;a<5;a++){
        L total=0;
        for(int b=0;b<5;b++)total+=k(i,a,b);
        if(total!=D)fail("kernel normalization");
    }
    for(int m=0;m<7;m++)Proof(m).run(m);
    puts("PASS for [0.01573, 0.1]");
}
