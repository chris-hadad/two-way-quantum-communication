// Mixed pentagon and edge-triangle rows from rows.py.
// This extends the earlier companion argument. The directed logarithms,
// proposal normalization and simplicial induction follow that checker.
// Every acceptance comparison uses integers. Floating point only proposes z.
#include <iostream>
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
constexpr L C=L(1)<<32; // units per linear coefficient
constexpr L M=60*(L(1)<<22); // units per likelihood
constexpr L D=600, P=1000000000L;
constexpr int N=1024;
static_assert(5*Z(C)*M<=INT64_MAX && 5*Z(M)*M<=INT64_MAX, "integer scale");

constexpr L benchmark=780492;
using Perm=array<int,5>;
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
}
L log_below(L mass){
    // mass between 2 and Q. Return floor-directed log((5/2)*mass/Q) * U.
    static L lo=log_series(1,3,false), hi=log_series(1,3,true);
    L n=5*mass, d=2*Q, v=0;
    while(n<d){n*=2; v-=hi;}
    while(n>=2*d){d*=2; v+=lo;}
    return v+log_series(n-d,n+d,false);
}

bool separated(int c,int x,int e){return ((c>>x)^(c>>e))&1;}
int move_mask(int c, Perm p){
    int m=0;
    for(int i=0;i<5;i++)if(c>>i&1)m|=1<<p[i];
    return m;
}
L read_integer(L lo,L hi){
    L v;
    if(!(cin>>v) || v<lo || v>hi)fail("input");
    return v;
}
struct Row{
    L K[5][5][5][5]={}; // denominator 4*D^2
    L F[32][5][5][5]={}; // denominator 4*D*P
    L tilt[5],target;
    int a,b,n;
    Row(){
        a=int(read_integer(0,6));b=int(read_integer(a,6));n=int(read_integer(0,3));
        target=read_integer(benchmark+1,P/100);
        for(auto &v:tilt)v=read_integer(-P/50,P/50);
        for(int x=0;x<5;x++)for(int y=x+1;y<5;y++){
            for(int u=0;u<5;u++)for(int v=u+1;v<5;v++){
                L entry=read_integer(1,4*D*D/9);
                K[x][y][u][v]=K[x][y][v][u]=K[y][x][u][v]=K[y][x][v][u]=entry;
            }
        }
        int count=0;
        for(int m=1;m<32;m++)if(__builtin_popcount(m)<=2)
            for(int e=0;e<5;e++)for(int x=0;x<5;x++)for(int u=0;u<5;u++)
                if(x!=u && separated(m,x,e) && separated(m,u,e)){
                    F[m][e][x][u]=read_integer(-4*D*P/50,4*D*P/50);
                    count++;
                }
        if(count!=240)fail("slots");
    }
    bool invariant(Perm p) const{
        for(int i=0;i<5;i++)if(tilt[i]!=tilt[p[i]])return false;
        for(int x=0;x<5;x++)for(int y=x+1;y<5;y++)
            for(int u=0;u<5;u++)for(int v=u+1;v<5;v++)
                if(K[x][y][u][v]!=K[p[x]][p[y]][p[u]][p[v]])return false;
        for(int m=1;m<32;m++)if(__builtin_popcount(m)<=2){
            int r=move_mask(m,p);
            for(int e=0;e<5;e++)for(int x=0;x<5;x++)for(int u=0;u<5;u++)
                if(F[m][e][x][u]!=F[r][p[e]][p[x]][p[u]])return false;
        }
        return true;
    }
};
struct Line{L a,b;};
struct Family{
    L K[5][5],F[5];
    int side[5], ref[5],cnt[2]={};
    Family(int x,int y,const Row &r,int mask){
        if(!separated(mask,x,y))fail("edge");
        for(int u=0;u<5;u++){
            side[u]=separated(mask,u,x);
            cnt[side[u]]++;
            ref[u]=side[u]?y:x;
            int loss=side[u]?x:y;
            if(!separated(mask,u,loss) || separated(mask,u,ref[u]))fail("orientation");
            F[u]=r.F[mask][loss][ref[u]][u];
            for(int v=0;v<5;v++)K[u][v]=r.K[x][y][u][v];
        }
    }

    // Three free coordinates within the two sides. Clamping, approximate
    // Newton iteration and a final rounding choose a convenient proposal.
    // Its only certified properties are positivity and normalization.
    Vertex trial(double t) const {
        double q[5],dq[5][3]={};
        double t0=cnt[0]/5.;
        t=clamp(t,t0-0.1,t0+0.1);
        int n=0;
        for(int u=0;u<5;u++){
            q[u]=(side[u]?1-t:t)/cnt[side[u]];
            if(u!=ref[u]){
                dq[u][n]=1;
                dq[ref[u]][n]=-1;
                n++;
            }
        }
        if(n!=3)fail("count");
        for(int it=0;it<8;it++){
            double a[3][4]={};
            for(int u=0;u<5;u++){
                for(int r=0;r<3;r++) a[r][3]-=dq[u][r]*F[u]*D/P;
                for(int v=0;v<u;v++){
                    double w=q[u]+q[v],b[3];
                    for(int r=0;r<3;r++)b[r]=dq[u][r]+dq[v][r];
                    double l=K[u][v]*log(2.5*w);
                    for(int r=0;r<3;r++){
                        a[r][3]-=b[r]*l;
                        for(int h=0;h<3;h++)a[r][h]+=K[u][v]*b[r]*b[h]/w;
                    }
                }
            }
            if(max({abs(a[0][3]),abs(a[1][3]),abs(a[2][3])})<1e-4)break;
            for(int r=0;r<3;r++){
                for(int j=3;j>=r;j--)a[r][j]/=a[r][r];
                for(int h=0;h<3;h++)if(h!=r)for(int j=3;j>=r;j--)a[h][j]-=a[h][r]*a[r][j];
            }
            double alpha=1,d[5]={};
            for(int u=0;u<5;u++){
                for(int r=0;r<3;r++)d[u]+=dq[u][r]*a[r][3];
                if(d[u]<0)alpha=min(alpha,-.98*q[u]/d[u]);
            }
            for(int u=0;u<5;u++)q[u]+=alpha*d[u];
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
            L b=down(weights[u],4*D*D)+down(Z(U)*F[u],4*D*P);
            b=down(b,U/C);
            if(b< -C || b>C)fail("coefficient");
            best[s]=min(best[s],b);
        }
        return {best[0],best[1]};
    }
};
struct Edge{
    vector<Family> fam;
    vector<array<Line,8>> table;
    vector<bool> have;
    Edge(int x,int y,const Row &m):table(N+1),have(N+1){
        for(int c=1;c<32;c++)if(__builtin_popcount(c)<=2 && separated(c,x,y)){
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
    Proof(const Row &m){
        for(int a=0;a<5;a++)for(int b=a+1;b<5;b++)types.emplace_back(a,b,m);
        int j=0;
        L sum=0;
        for(L v:m.tilt)sum+=v;
        for(int a=0;a<5;a++){
            linear[a]=down(Z(C)*(5*m.tilt[a]-sum-5*m.target),5*P);
            if(abs(linear[a])>C)fail("linear coefficient");
            for(int b=a+1;b<5;b++)pairtype[a][b]=&types[j++];
        }
    }
    // Hold the same eight lines fixed over a whole simplex. Their
    // minimum is concave, so the five vertex checks are sufficient.
    void cover(Region &R,int depth){
        // Each vertex sums to M. Each name occurs in four edges plus its
        // linear term, so all partial vertex sums have magnitude <= 5*C*M.
        nodes++;maxdepth=max(maxdepth,depth);
        L excess[5]={};
        L sums[5]={};
        for(int w=0;w<5;w++)for(int u=0;u<5;u++){
            excess[w]+=linear[u]*R[w][u];
            sums[u]+=R[w][u];
        }
        for(int a=0;a<5;a++)for(int b=a+1;b<5;b++){
            L den=sums[a]+sums[b];
            if(den==0)continue;
            int h=clamp<int>((sums[a]*N+den/2)/den,N/16,15*N/16);
            const auto &lines=pairtype[a][b]->fetch(h);
            for(int w=0;w<5;w++){
                L v=2*C*M;
                for(const auto &p:lines) v=min(v,p.a*R[w][a]+p.b*R[w][b]);
                excess[w]+=v;
            }
        }
        if(*min_element(excess,excess+5)>0){leaves++;return;}
        L diameter=-1;
        int p=0,q=0;
        for(int a=0;a<5;a++)for(int b=a+1;b<5;b++){
            L dist=0;
            for(int u=0;u<5;u++){
                L d=R[a][u]-R[b][u];
                dist+=d*d;
            }
            if(dist>diameter){diameter=dist;p=a;q=b;}
        }
        if(depth>90 || nodes>50000000){
            for(int w=0;w<5;w++){
                for(L v:R[w])printf("%.9g ",double(v)/M);
                printf("excess %.12g\n",double(excess[w])/C/M);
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

    void run(const Row &m){
        // Sorted likelihoods have total M. The vertices are uniform on a prefix.
        int roots=0;
        vector<Perm> autos;
        Perm seq={0,1,2,3,4};
        do {
            if(m.invariant(seq))autos.push_back(seq);
        }while(next_permutation(seq.begin(),seq.end()));
        do {
            bool keep=true;
            for(auto p:autos){
                auto chk=seq;
                for(int j=0;j<5;j++)chk[j]=p[seq[j]];
                if(chk<seq)keep=false;
            }
            if(!keep)continue;
            Region R{};
            for(int a=0;a<5;a++)for(int b=a;b<5;b++)R[b][seq[a]]=M/(b+1);
            roots++;
            cover(R,0);
        }while(next_permutation(seq.begin(),seq.end()));
        if(roots*autos.size()!=120 || nodes!=2*leaves-roots)fail("incomplete");

        printf("row %d %d %d target %lld roots %d nodes %lld leaves %lld depth %d\n",
               m.a,m.b,m.n,(long long)m.target,roots,(long long)nodes,(long long)leaves,maxdepth);
        fflush(stdout);
    }
};

int main(){
    check_target();
    int count=int(read_integer(1,1000));
    while(count--){
        Row r;
        Proof(r).run(r);
    }
    cin>>ws;
    if(!cin.eof())fail("extra data");
}
