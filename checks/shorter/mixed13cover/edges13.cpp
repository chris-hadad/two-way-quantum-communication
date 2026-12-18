// Signed prices and powered increments for the 13-flag mixed calculation.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
using J=__int128;
using Row=vector<I>;
constexpr int N=13, DIM=13;
constexpr I unit=1000000000, limit=100000000000000000;
void check(bool ok) {
    if(!ok){cerr<<"Invalid marked calculation\n";exit(2);}
}
I read(I lo,I hi){
    I v;check(bool(cin>>v)&&v>=lo&&v<=hi);return v;
}
I small(J v){
    check(v>=-limit&&v<=limit);return I(v);
}
I up(J v,I q){
    check(q>0);
    return small(v<0?v/q:(v+q-1)/q);
}
int G,choose[N+1][N+1];
struct Curve{
    int count,x;
    Row y;
    vector<int> next;
    Curve(int k,const Row& base,I scale,const Row& deduction,I factor):count(k),y(G+1),next(G+1){
        for(int i=0;i<=G;++i)y[i]=small(J(scale)*base[i]-J(factor)*deduction[i]);
        next[G]=G;
        for(int i=G-1;i>=0;--i){
            int j=i+1;
            while(j<G){
                int k=next[j];
                if(J(y[j]-y[i])*(k-j)>J(y[k]-y[j])*(j-i))break;
                j=k;
            }
            next[i]=j;
        }
    }
};
// Curves after subtracting powered offsets can be signed and nonmonotone.
// At either endpoint the predecessor's argument ranges over the suffix.
Row advance(vector<Curve>& a,int m){
    Row out(G+1,-limit);
    if(a.empty())return Row(G+1);
    for(int r=G;r>=1;--r){
        for(auto &h:a)h.x=r;
        int budget=G-r;
        I p=0,q=1;
        if(!budget)for(auto &h:a)p=max(p,h.y[G]-h.y[G-1]);
        while(budget){
            p=0;q=1;
            Curve *pick=nullptr;
            for(auto &h:a){
                int x=h.x,y=h.next[x];
                I d=h.y[y]-h.y[x];
                if(J(d)*q>J(p)*(y-x)){p=d;q=y-x;pick=&h;}
            }
            if(!pick || pick->count*q>=budget)break;
            budget-=pick->count*q;
            pick->x+=q;
        }
        J right=J(p)*(G-r),left=right+p;
        for(auto &h:a){
            J best=J(q)*h.y[h.x]-J(p)*(h.x-r);
            right+=h.count*best;
            left+=h.count*max(best-p,J(q)*h.y[r-1]);
        }
        out[r]=max(out[r],up(right,m*q));
        out[r-1]=up(left,m*q);
    }
    return out;
}
struct Data{
    int d,K,r=0,len=1;
    array<int,DIM> z{},code{},stride{};
    vector<array<int,DIM>> digit;
    vector<I> weight,fee;
    vector<vector<Row>> phi;
    J total=0;
    Data(){
        d=read(1,DIM);K=read(1,256);
        int sum=0;
        for(int h=0;h<d;++h){
            code[h]=read(0,127);z[h]=read(1,N);
            sum+=z[h];check(sum<=N);
            stride[h]=len;len*=z[h]+1;
            if(z[h]>z[r])r=h;
        }
        check(sum==N);
        fee.resize(len);digit.resize(len);weight.assign(len,1);
        for(int i=0;i<len;++i){
            fee[i]=read(0,unit);
            for(int h=0;h<d;++h){
                int v=digit[i][h]=i/stride[h]%(z[h]+1);
                weight[i]*=choose[z[h]][v];
            }
            total+=weight[i]*fee[i];
        }
        phi.assign(4,vector<Row>(len*d));
        int num=read(0,4*d*len);
        while(num--){
            int c=read(0,3),i=read(0,len-1),h=read(0,d-1);
            Row& x=phi[c][i*d+h];
            check(h!=r && digit[i][h]>0 && x.empty());
            Row samples(K+1);
            for(int j=0;j<=K;++j)samples[j]=read(j?samples[j-1]:0,j?unit:0);
            for(int j=0;j<G;++j){
                int a=j*K/G,b=j*K%G;
                x.push_back((samples[a]*(G-b)+samples[a+1]*b)/G);
            }
            x.push_back(samples.back());
        }
    }
    void solve(int c){
        int s=0;
        for(int h=0;h<d;++h)if(code[h]&(c==1?64:c==0?32:2<<c))s+=z[h];
        int size=(s+1)*(N-s+1);
        check(read(1,256)==size);
        total+=read(0,limit);
        vector<Row> rates(size,Row(G+1)),add=rates,sub=rates;
        for(int j=0;j<size;++j){
            for(I& v:rates[j])v=read(0,unit);
            for(I& v:add[j])v=read(-1000*unit,1000*unit);
            for(I& v:sub[j])v=read(-1000*unit,1000*unit);
        }
        Row zero(G+1);
        for(int j=0;j<len;++j)if(!digit[j][r]){
            Row prior=zero;
            for(int t=0;t<=z[r];++t){
                int i=j+t*stride[r];
                int a=0,b=0,original=0;
                for(int h=0;h<d;++h){
                    int bit=digit[i][h];
                    if(code[h]&(c==1?64:c==0?32:2<<c))b+=bit;
                    else a+=bit;
                    original+=stride[h]*(((code[h]*2>>c)&1)?z[h]-bit:bit);
                }
                int k=a*(s+1)+b,m=max(1,t),C=choose[z[r]][t],factor=m*C;
                Row inc=zero;
                vector<Curve> groups;
                groups.reserve(d);
                if(t)groups.emplace_back(t,prior,1,sub[k],factor);
                for(int h=0;h<d;++h)if(h!=r){
                    int x=digit[i][h];
                    if(x){
                        auto& f=phi[c][i*d+h];
                        groups.emplace_back(x,f.empty()?zero:f,factor,sub[k],factor);
                    }
                    if(x<z[h]){
                        auto& q=phi[c][(i+stride[h])*d+h];
                        if(!q.empty())for(int u=0;u<=G;++u)inc[u]+=(z[h]-x)*q[u];
                    }
                }
                prior=advance(groups,m);
                I best=-limit;
                for(int u=0;u<=G;++u){
                    I term=max<I>(0,rates[k][u]-fee[original])+add[k][u]-inc[u];
                    best=max(best,small(J(prior[u])+J(C)*term));
                    prior[u]=best;
                }
            }
            total+=J(weight[j])*prior[G];
        }
    }
};
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    for(int k=0;k<=N;++k){
        choose[k][0]=choose[k][k]=1;
        for(int j=1;j<k;++j)choose[k][j]=choose[k-1][j]+choose[k-1][j-1];
    }
    while((G=read(0,1024))){
        Data d;
        for(int c=0;c<4;++c)d.solve(c);
        cout<<160000000-781000*N-up(d.total,1<<N)<<"\n"<<flush;
    }
    cin>>ws;check(cin.eof());
}
