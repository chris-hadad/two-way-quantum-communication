// Full-order prices with both neighbor directions. No floating-point inputs.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif

using Int=int64_t;
using Big=__int128;
using Row=vector<Int>;
constexpr int n=13, width=16;
constexpr Int limit=500000000000000LL;
constexpr Int D=1000000000;
using Counts=array<int,width>;
Int choose[n+1][n+1];

Int read(Int a,Int b){
    Int x;
    if(!(cin>>x) || x<a || x>b)throw runtime_error("out of range");
    return x;
}
Int checked(Big x){
    assert(x>=-limit && x<=limit);
    return Int(x);
}
Int ceil_div(Big x,int q){
    assert(q>0);
    return checked(x>=0?(x+q-1)/q:x/q);
}

struct Curve{
    Row y;
    vector<int> next;
    int count;
    Curve(int k,int g):y(g+1),next(g+1),count(k){}
    void hull(int g){
        next[g]=g;
        for(int i=g-1;i>=0;--i){
            int a=i+1;
            while(a<g){
                int b=next[a];
                if((y[b]-y[a])*(a-i)<(y[a]-y[i])*(b-a))break;
                a=b;
            }
            next[i]=a;
        }
    }
};

Row continuation(vector<Curve>& curves,int g,int divisor){
    Row result(g+1);
    if(curves.empty())return result;
    for(auto& curve:curves)curve.hull(g);
    int len=int(curves.size());
    assert(len<=width);
    for(int i=g;i>0;--i){
        Counts at{};
        at.fill(i);
        int budget=g-i;
        Int rise=0;
        int run=1;
        if(!budget)for(auto& h:curves)rise=max(rise,h.y[g]-h.y[g-1]);
        while(budget>0){
            int best=-1;
            rise=0;run=1;
            for(int h=0;h<len;++h){
                const auto &c=curves[h];
                int a=at[h],b=c.next[a];
                Int v=c.y[b]-c.y[a];
                if(v*run>rise*(b-a)){
                    best=h;rise=v;run=b-a;
                }
            }
            if(best<0 || curves[best].count*run>=budget)break;
            budget-=curves[best].count*run;
            at[best]+=run;
        }
        Big right=Big(g-i)*rise,left=right+rise;
        for(int h=0;h<len;++h){
            auto& c=curves[h];
            int k=at[h];
            Big high=Big(c.y[k])*run-Big(rise)*(k-i);
            assert(high>=Big(c.y[i])*run);
            right+=high*c.count;
            left+=max(high-rise,Big(c.y[i-1])*run)*c.count;
        }
        Int v=ceil_div(right,run*divisor);
        result[i]=i==g?v:max(v,result[i]);
        result[i-1]=ceil_div(left,run*divisor);
    }
    return result;
}

struct Data{
    int g;
    vector<Row> U;
    explicit Data(int grid):g(grid) {
        for(int k=0;k<=n;++k) {
            U.emplace_back(g+1);
            for(auto& x:U.back())x=read(0,D/5);
        }
    }
};

struct Placement{
    int d,size=1;
    Counts z{},code{},stride{};
    Row W;
    Int paid=0;
    Placement(){
        d=int(read(1,8));
        int count=0;
        for(int i=0;i<d;++i){
            code[i]=int(read(i?code[i-1]+1:0,7));
            z[i]=int(read(1,n));count+=z[i];assert(count<=n);
            stride[i]=size;size*=z[i]+1;
        }
        assert(count==n && size<=(1<<n));
        for(int i=0;i<size;++i){
            Int w=read(0,D/5),mult=1;
            for(int h=0;h<d;++h)
                mult*=choose[z[h]][i/stride[h]%(z[h]+1)];
            paid+=mult*w;
            W.push_back(w);
        }
    }
    Int full(int role,int samples,const Data& B){
        int g=B.g;
        vector<Row> addition(n+1,Row(g+1));
        vector<Row> down=addition,up=addition;
        if(read(0,1)){
            for(int k=0;k<=n;++k){
                for(auto& x:addition[k])x=read(-100*D,100*D);
                for(auto& x:down[k])x=read(-100*D,100*D);
                for(auto& x:up[k])x=read(-100*D,100*D);
            }
        }
        int span=2*d;
        vector<int> edge(size*span,-1);
        vector<Row> prices;
        int cnt=int(read(0,size*span));
        for(int a=0;a<cnt;++a){
            int i=int(read(0,size-1)),h=int(read(0,span-1));
            int axis=h%d;
            int k=i/stride[axis]%(z[axis]+1);
            assert((h<d?k>0:k<z[axis]) && edge[span*i+h]==-1);
            edge[span*i+h]=int(prices.size());
            Row q(samples+1);
            for(auto&v:q)v=read(-D,D);
            prices.emplace_back(g+1);
            auto& v=prices.back();
            for(int j=0;j<g;++j){
                int u=j*samples/g,b=j*samples%g;
                v[j]=q[u]+((q[u+1]-q[u])*b)/g;
            }
            v[g]=q.back();
        }
        vector<Row> V(size,Row(g+1));
        Int paid_here=0;
        for(int i=0;i<size;++i){
            int k=0,index=0,mult=1;
            Counts v{};
            for(int h=0;h<d;++h){
                int u=v[h]=i/stride[h]%(z[h]+1);
                k+=u;
                mult*=int(choose[z[h]][u]);
                index+=stride[h]*((2*code[h]>>role)&1?z[h]-u:u);
            }
            paid_here+=mult*W[index];
            Int C=choose[n][k];
            Int scale=max(1,k)*C;
            vector<Curve> list;
            list.reserve(span);
            Row remove(g+1);
            for(int h=0;h<d;++h) {
                for(int direction=0;direction<2;++direction){
                    int copies=direction ? z[h]-v[h] : v[h];
                    if(!copies)continue;
                    int neighbor=i+stride[h]*(direction?1:-1);
                    int id=edge[span*i+h+direction*d];
                    int incoming=edge[span*neighbor+h+(1-direction)*d];
                    list.emplace_back(copies,g);
                    auto& y=list.back().y;
                    const auto& penalty=direction?up[k]:down[k];
                    Int best=0;
                    for(int x=0;x<=g;++x){
                        Int q=id<0?0:prices[id][x];
                        Int val=checked((direction?0:V[neighbor][x])+Big(scale)*q);
                        best=x?max(best,val):val;
                        y[x]=checked(best-Big(scale)*penalty[x]);
                        if(incoming>=0)remove[x]+=copies*prices[incoming][x];
                    }
                }
            }
            auto cont=continuation(list,g,max(1,k));
            for(int x=0;x<=g;++x){
                Int cur=max<Int>(0,B.U[k][x]-W[index])+addition[k][x]-remove[x];
                Int term=checked(cont[x]+Big(C)*cur);
                V[i][x]=x?max(V[i][x-1],term):term;
            }
        }
        assert(paid==paid_here);
        return V.back().back();
    }
};

int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    for(int i=0;i<=n;++i){
        choose[i][0]=choose[i][i]=1;
        for(int j=1;j<i;++j)choose[i][j]=choose[i-1][j-1]+choose[i-1][j];
    }
    int g=int(read(1,2048));
    Data B(g);
    for(;;){
        int samples=int(read(0,512));
        if(!samples)break;
        Placement z;
        cout<<z.paid;
        for(int c=0;c<4;++c)cout<<' '<<z.full(c,samples,B);
        cout<<'\n'<<flush;
    }
}
