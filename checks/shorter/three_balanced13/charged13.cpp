// Signed continuation on the first largest class. No floating-point inputs.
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
constexpr int n=13, width=10;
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

struct Band{
    int m;
    vector<Row> reward,add,sub;
    Band(int sites,int g):m(sites){
        for(int u=0;u<(n+1-m)*(m+1);++u){
            reward.emplace_back(g+1);
            add.emplace_back(g+1);
            sub.emplace_back(g+1);
            for(auto &x:reward.back())x=read(0,D/5);
            for(auto &x:add.back())x=read(-100*D,100*D);
            for(auto &x:sub.back())x=read(-100*D,100*D);
        }
    }
};

struct Placement{
    int d,size=1,axis=0;
    Counts z{},code{},stride{};
    Row W;
    Int paid=0;
    Placement(){
        d=int(read(1,width));
        int count=0;
        for(int i=0;i<d;++i){
            code[i]=int(read(0,31));
            z[i]=int(read(1,n));count+=z[i];assert(count<=n);
            stride[i]=size;size*=z[i]+1;
            if(z[i]>z[axis])axis=i;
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
    Int score(int role,int g,int samples,const Band& B)const{
        int m=0;
        for(int h=0;h<d;++h)if(role>=2 && code[h]&(2<<role)){
            m+=z[h];
        }
        assert(m==B.m);
        vector<int> edge(size*d,-1);
        vector<Row> prices;
        int cnt=int(read(0,size*d));
        for(int a=0;a<cnt;++a){
            int i=int(read(0,size-1)),h=int(read(0,d-1));
            assert(h!=axis && (i/stride[h])%(z[h]+1)>0);
            assert(edge[d*i+h]==-1);
            edge[d*i+h]=int(prices.size());
            Row q(samples+1);
            for(int j=0;j<=samples;++j)
                q[j]=read(j?q[j-1]:0,j?2*D:0);
            prices.emplace_back(g+1);
            auto& v=prices.back();
            for(int j=0;j<g;++j){
                int u=j*samples/g,b=j*samples%g;
                v[j]=q[u]+(q[u+1]-q[u])*b/g;
            }
            v[g]=q.back();
        }
        Big total=0;
        int R=z[axis];
        for(int u=0;u<size;++u){
            if(u/stride[axis]%(R+1))continue;
            Counts v{};
            int index=0,single=0,ordinary=0;
            Int mult=1;
            for(int h=0;h<d;++h){
                int k=v[h]=u/stride[h]%(z[h]+1);
                mult*=choose[z[h]][k];
                index+=stride[h]*((2*code[h]>>role)&1?z[h]-k:k);
                if(role>=2 && code[h]&(2<<role))single+=k;
                else ordinary+=k;
            }
            int delta=((2*code[axis]>>role)&1?-1:1)*stride[axis];
            Row prev(g+1);
            for(int t=0;t<=R;++t){
                int here=u+t*stride[axis];
                int a=max(1,t);
                Int C=choose[R][t];
                bool special=role>=2 && (code[axis]&(2<<role));
                int rank=(ordinary+(special?0:t))*(m+1)+single+(special?t:0);
                Int fee=W[index+t*delta];
                vector<Curve> list;
                list.reserve(d);
                Row remove(g+1);
                if(t){
                    list.emplace_back(t,g);
                    for(int k=0;k<=g;++k)
                        list.back().y[k]=checked(Big(prev[k])-Big(a)*C*B.sub[rank][k]);
                }
                for(int h=0;h<d;++h){
                    if(h==axis)continue;
                    if(v[h]){
                        int id=edge[d*here+h];
                        list.emplace_back(v[h],g);
                        for(int k=0;k<=g;++k){
                            Int q=id<0?0:prices[id][k];
                            list.back().y[k]=checked(Big(a)*C*(q-B.sub[rank][k]));
                        }
                    }
                    if(v[h]<z[h]){
                        int id=edge[d*(here+stride[h])+h];
                        if(id>=0)for(int k=0;k<=g;++k)remove[k]+=(z[h]-v[h])*prices[id][k];
                    }
                }
                auto next=continuation(list,g,a);
                for(int k=0;k<=g;++k){
                    Int y=max<Int>(0,B.reward[rank][k]-fee)+B.add[rank][k]-remove[k];
                    Int x=checked(next[k]+Big(C)*y);
                    prev[k]=k?max(x,prev[k-1]):x;
                }
            }
            total+=Big(mult)*prev.back();
        }
        return checked(total);
    }
    Int full(int role,int g,int samples,const Band& B)const{
        int m=0;
        for(int h=0;h<d;++h)if(role>=2 && code[h]&(2<<role))m+=z[h];
        assert(m==B.m);
        vector<int> edge(size*d,-1);
        vector<Row> prices;
        int cnt=int(read(0,size*d));
        for(int a=0;a<cnt;++a){
            int i=int(read(0,size-1)),h=int(read(0,d-1));
            assert((i/stride[h])%(z[h]+1)>0 && edge[d*i+h]==-1);
            edge[d*i+h]=int(prices.size());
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
        for(int i=0;i<size;++i){
            int k=0,j=0,index=0;
            Counts v{};
            for(int h=0;h<d;++h){
                int u=v[h]=i/stride[h]%(z[h]+1);
                k+=u;
                if(role>=2 && code[h]&(2<<role))j+=u;
                index+=stride[h]*((2*code[h]>>role)&1?z[h]-u:u);
            }
            assert(j<=B.m && k-j<=n-B.m);
            Int C=choose[n][k];
            vector<Curve> list;
            list.reserve(d);
            Row remove(g+1);
            for(int h=0;h<d;++h){
                if(v[h]){
                    int id=edge[d*i+h];
                    list.emplace_back(v[h],g);
                    auto& y=list.back().y;
                    const Row& old=V[i-stride[h]];
                    for(int x=0;x<=g;++x){
                        Int q=id<0?0:prices[id][x];
                        Int val=checked(old[x]+Big(k)*C*q);
                        y[x]=x?max(y[x-1],val):val;
                    }
                }
                if(v[h]<z[h]){
                    int id=edge[d*(i+stride[h])+h];
                    if(id>=0)for(int x=0;x<=g;++x)
                        remove[x]+=(z[h]-v[h])*prices[id][x];
                }
            }
            int rank=(k-j)*(B.m+1)+j;
            for(auto& t:list)for(int x=0;x<=g;++x)t.y[x]=checked(Big(t.y[x])-Big(k)*C*B.sub[rank][x]);
            auto next=continuation(list,g,max(1,k));
            auto& v0=V[i];
            auto& rewards=B.reward[(k-j)*(B.m+1)+j];
            for(int x=0;x<=g;++x){
                Int val=checked(next[x]+Big(C)*(max<Int>(0,rewards[x]-W[index])+B.add[rank][x]-remove[x]));
                v0[x]=x?max(v0[x-1],val):val;
            }
        }
        return V.back().back();
    }
};

int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    for(int i=0;i<=n;++i){
        choose[i][0]=choose[i][i]=1;
        for(int j=1;j<i;++j)choose[i][j]=choose[i-1][j-1]+choose[i-1][j];
    }
    map<int,Band> tables;
    int grid=0;
    for(;;){
        int cmd=int(read(0,4));
        if(!cmd)return 0;
        if(cmd==1){
            grid=int(read(2,512));tables.clear();
        }else if(cmd==2){
            int id=int(read(0,100000)),m=int(read(0,13));
            assert(grid>0 && !tables.count(id));
            tables.emplace(id,Band(m,grid));
        }else{
            int count=int(read(1,4)),k=int(read(1,256));
            Placement shape;
            cout<<shape.paid;
            for(int c=0;c<count;++c){
                int id=int(read(0,100000));
                cout<<' '<<(cmd==3 ? shape.score(c,grid,k,tables.at(id))
                                  : shape.full(c,grid,k,tables.at(id)));
            }
            cout<<'\n'<<flush;
        }
    }
}
