// Correlate a symmetric charge with every allowed placement of a marked cut.
// All labels and base counts refer to the same fixed orientation.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I = int64_t;
using Row = vector<I>;
using Shape = vector<int>;
constexpr int N = 19;

constexpr I cap = 20000000;
static_assert((1LL<<(2*N)) * cap < INT64_MAX);
void check(bool ok) {
    if (!ok) {cerr<<"Invalid shape or calculation\n";exit(2);}
}
I read(I lo, I hi) {
    I v;
    check(bool(cin >> v) && lo <= v && v <= hi);
    return v;
}
I choose[N+1][N+1], K[N+1][N+1][N+1];
void init() {
    for(int n=0;n<=N;++n){
        choose[n][n]=choose[n][0]=1;
        for(int k=1;k<n;++k)choose[n][k]=choose[n-1][k]+choose[n-1][k-1];
        for(int s=0;s<=n;++s)
            for(int a=0;a<=s;++a)
                for(int b=0;b<=n-s;++b)
                   K[n][s][a+b]+=(a%2?-1:1)*choose[s][a]*choose[n-s][b];
    }
}
void transform(const Shape& z, Row& r) {
    int jump=1, total=int(r.size());
    I input[N+1];
    for(int n:z){
        if(!n)continue;
        for(int b=0;b<total;b+=jump*(n+1))for(int i=b;i<b+jump;++i){
            for(int j=0;j<=n;++j)input[j]=r[i+j*jump];
            for(int s=0;s<=n;++s){
                I y=0;
                for(int j=0;j<=n;++j)y+=K[n][s][j]*input[j];
                r[i+s*jump]=y;
            }
        }
        jump*=n+1;
    }
    check(jump==total);
}
Row combine(int n,int m,const Shape& z,const Shape& exc,const Row& low,const Row& mix){
    int d=int(z.size());
    Shape dims,indices{0},rank{0},strides;
    int step=1;
    for(int a:z){strides.push_back(step);step*=a+1;}
    for(int b=0;b<2;++b)for(int k=0;k<d;++k){
        int len=b?exc[k]:z[k]-exc[k];
        dims.push_back(len);
        int width=int(indices.size());
        for(int i=1;i<=len;++i)for(int j=0;j<width;++j){
            indices.push_back(indices[j]+strides[k]*i);
            rank.push_back(rank[j]+i*(b?1:m+1));
        }
    }
    int cells=int(indices.size());
    Row levels=low;
    sort(levels.begin(),levels.end());
    levels.erase(unique(levels.begin(),levels.end()),levels.end());
    Row result(cells),q(cells),u(cells);
    I previous=0;
    for(I h:levels){
        if(h==0)continue;
        for(int i=0;i<cells;++i)q[i]=int(low[indices[i]]>=h);
        transform(dims,q);
        Row cost=mix;
        for(I& x:cost)x=max<I>(0,min(h,x)-previous);
        transform({m,n-m},cost);
        for(int i=0;i<cells;++i)u[i]=q[i]*cost[rank[i]];
        // Invert group by group. Values before the inverse are integers.
        // Use 128-bit for intermediate sums of products.
        int jump=1;
        int64_t v[N+1];
        for(int size:dims){
            if(!size)continue;
            for(int b=0;b<cells;b+=jump*(size+1))for(int i=b;i<b+jump;++i){
                for(int j=0;j<=size;++j)v[j]=u[i+j*jump];
                for(int s=0;s<=size;++s){
                    __int128 y=0;
                    for(int j=0;j<=size;++j)y+=__int128(K[size][s][j])*v[j];
                    check(y%(1<<size)==0);
                    y/=(1<<size);
                    check(y>=INT64_MIN && y<=INT64_MAX);
                    u[i+s*jump]=I(y);
                }
            }
            jump*=size+1;
        }
        for(int i=0;i<cells;++i){
            check(0<=u[i] && u[i]<=h*(1<<n));
            result[i]+=u[i];
        }
        previous=h;
    }
    return result;
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    init();
    for(;;){
        int n=read(0,N);if(!n)break;
        int m=read(1,n),d=read(1,6),cells=1,total=0;
        Shape z(d);
        for(int &v:z){
            v=read(0,n);total+=v;check(total<=n);cells*=v+1;
        }
        check(total==n);
        Row low(cells),mix((n-m+1)*(m+1));
        for(I& a:low)a=read(0,20000000);
        for(I& a:mix)a=read(0,20000000);
        int jobs=read(1,10000);
        for(int j=0;j<jobs;++j){
            Shape exc(d);int bits=0;
            for(int k=0;k<d;++k){exc[k]=read(0,z[k]);bits+=exc[k];}
            check(bits==m);
            Row vals=combine(n,m,z,exc,low,mix);
            cout<<vals.size();for(I x:vals)cout<<" "<<x;
            cout<<"\n";
        }
        cout<<flush;
    }
    cin>>ws;check(cin.eof());
}
