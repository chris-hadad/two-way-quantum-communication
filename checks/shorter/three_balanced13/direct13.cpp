// Four candidates on a single orientation cube. The scalar rows and one
// common fee are fixed before traversing from any of the four origins.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using I=int64_t;
using Row=vector<I>;
using Four=array<int,4>;
constexpr int N=19, D=100000000, GMAX=512, DIM=10;
constexpr I L=(1LL<<N)*(D/5);
static_assert((N+2)*GMAX*L<INT64_MAX);
void check(bool b){
    if(!b){cerr<<"Invalid calculation or input\n";exit(2);}
}
int read(int a,int b){
    int v;
    check(bool(cin>>v) && a<=v && v<=b);
    return v;
}
int G,n;
int choose[N+1][N+1]{};
struct Curve{
    Row y;
    vector<int> next;
    Curve(Row v):y(std::move(v)){
        while(y.size()>1&&y[y.size()-2]==y.back())y.pop_back();
        int end=int(y.size())-1;
        next.resize(end+1);next[end]=end;
        for(int i=end-1;i>=0;--i){
            int a=i+1;
            while(a<end){
                int b=next[a];
                if((y[a]-y[i])*(b-a)>(y[b]-y[a])*(a-i))break;
                a=b;
            }
            next[i]=a;
        }
    }
};
// A key records a scalar row, fee, and the multiset of predecessor curves
// after coalescing equal curves, in a single rank and at a single origin.
struct Key{
    int j=0,fee=0,d=0;
    array<int,DIM> group{};
    bool operator==(const Key& k)const{
        return j==k.j && fee==k.fee && d==k.d && group==k.group;
    }
    void add(int idx,int m){
        int a=0;
        while(a<d && group[a]/32<idx)++a;
        if(a<d && group[a]/32==idx)group[a]+=m;
        else{
            for(int i=d;i>a;--i)group[i]=group[i-1];
            group[a]=32*idx+m;++d;
        }
    }
};
struct Hash{
    size_t operator()(const Key& k) const{
        size_t h=k.fee*17+k.j;
        for(int i=0;i<k.d;++i)h=h*104729+k.group[i];
        return h;
    }
};
I up(I a,I b){return (a+b-1)/b;}
struct Group{const Curve *c;int m,x,last;};
// One price over a whole interval, as in the interval proof in Appendix K. Whenever a
// suffix is constant the stored final knot represents the current point.
void previous(const Key& e,int k,const vector<Curve>& old,Row& row){
    Group g[DIM];
    int d=0,top=0;
    I total=0;
    for(int i=0;i<e.d;++i){
        int idx=e.group[i]/32;
        if(!idx)continue;
        const Curve& c=old[idx];
        int m=e.group[i]%32, last=int(c.y.size())-1;
        total+=m*c.y.back();top=max(top,last);
        g[d++]={&c,m,0,last};
    }
    if(!d)return;
    fill(row.begin()+top,row.end(),up(total,k));
    if(!top)return;
    if(top<G)row[top-1]=up(total,k);
    else{
        I p=0,s=0;
        for(int a=0;a<d;++a){
            auto& h=g[a];
            const Row& y=h.c->y;
            I left=y[min(G-1,h.last)];
            p=max(p,y.back()-left);
            s+=h.m*left;
        }
        row[G-1]=up(p+s,k);
    }
    for(int r=top-1;r>=1;--r){
        for(int a=0;a<d;++a)g[a].x=min(g[a].last,r);
        int budget=G-r;
        I p=0,q=1;
        for(;;){
            p=0;q=1;
            int pick=-1;
            for(int a=0;a<d;++a){
                auto& h=g[a];
                int x=h.x,b=h.c->next[x];
                I v=h.c->y[b]-h.c->y[x];
                if(v*q>p*(b-x)){p=v;q=b-x;pick=a;}
            }
            if(pick<0 || q*g[pick].m>=budget)break;
            budget-=q*g[pick].m;
            g[pick].x+=q;
        }
        I right=p*(G-r),left=right+p;
        for(int a=0;a<d;++a){
            auto& h=g[a];
            const Row& y=h.c->y;
            I best=y[h.x]*q-p*max(0,h.x-r);
            check(best>=0);
            right+=h.m*best;
            left+=h.m*max(best-p,y[min(r-1,h.last)]*q);
        }
        row[r]=max(row[r],up(right,k*q));
        row[r-1]=up(left,k*q);
    }
}
struct Node{
    array<uint8_t,DIM> pos{};
    Four flip{},special{};
    int weight=1,k=0;
};
struct Shape{
    int d,len=1;
    array<int,DIM> types{},counts{},stride{};
    Four singles{};
    vector<Node> x;
    array<vector<int>,N+1> layer;
    Shape(){
        d=read(1,DIM);
        int total=0;
        for(int i=0;i<d;++i){
            int u=types[i]=read(0,31),c=counts[i]=read(1,n);
            stride[i]=len;
            total+=c;
            check(total<=n);
            len*=c+1;
            singles[2]+=c*((u>>3)&1);
            singles[3]+=c*((u>>4)&1);
        }
        check(total==n && len<=65536 && singles[2]<=1 && singles[3]<=13);
        int mass=0;
        x.resize(len);
        for(int j=0;j<len;++j){
            auto &v=x[j];
            for(int i=0;i<d;++i){
                int h=j/stride[i]%(counts[i]+1);
                v.weight*=choose[counts[i]][h];
                v.pos[i]=h;
                v.k+=h;
                for(int l=0;l<4;++l){
                    int u=(2*types[i]>>l)&1;
                    v.flip[l]+=stride[i]*(u?counts[i]-h:h);
                }
                v.special[2]+=h*((types[i]>>3)&1);
                v.special[3]+=h*((types[i]>>4)&1);
            }
            mass+=v.weight;
            layer[v.k].push_back(j);
        }
        check(mass==(1<<n));
    }
    Four ranks(int j){
        Four r;
        for(int i=0;i<4;++i){
            auto &v=x[x[j].flip[i]];
            r[i]=16*v.special[i]+v.k-v.special[i];
        }
        sort(r.begin(),r.begin()+(singles[2]?2:3));
        if(singles[2] && r[2]>r[3])swap(r[2],r[3]);
        return r;
    }
};
int code(Four r){
    int q=((r[0]*16+r[1])*16+r[2])*256+r[3];
    return q;
}
struct Data{
    array<vector<Row>,14> rates;
    vector<unordered_map<int,int>> profiles;
    vector<int> defaults;
    Data(){
        for(int m=0;m<=13;++m){
            rates[m].resize((n-m+1)*(m+1));
            for(Row& v:rates[m]){
                for(int i=0;i<=G;++i)v.push_back(read(0,D/5));
            }
        }
        int count=read(0,64);
        profiles.resize(count);
        for(auto& table:profiles){
            defaults.push_back(read(0,D/5));
            int entries=read(0,1000000);
            for(int j=0;j<entries;++j){
                int key=read(0,(1<<28)-1),fee=read(0,D/5);
                check(table.emplace(key,fee).second);
            }
        }
    }
    int cells=0;
    I origin(const Shape& a,int c,const vector<int>& fees,I paid){
        int m=a.singles[c];
        vector<int> id(a.len);
        vector<Curve> before;
        I check_paid=0;
        for(int k=0;k<=n;++k){
            vector<Curve> now;
            now.reserve(a.layer[k].size()+1);
            now.emplace_back(Row(1));
            unordered_map<Key,int,Hash> share;
            share.reserve(a.layer[k].size());
            for(int i:a.layer[k]){
                auto &v=a.x[i];
                Key e;
                e.j=v.special[c];
                e.fee=fees[v.flip[c]];
                check_paid+=I(v.weight)*e.fee;
                for(int b=0;b<a.d;++b)
                    if(v.pos[b])e.add(id[i-a.stride[b]],v.pos[b]);
                auto found=share.emplace(e,int(now.size()));
                if(!found.second){id[i]=found.first->second;continue;}
                ++cells;
                Row row(G+1);
                previous(e,k,before,row);
                auto& scalar=rates[m][(k-e.j)*(m+1)+e.j];
                I best=0;
                for(int t=0;t<=G;++t){
                    best=max(best,row[t]+choose[n][k]*max<I>(0,scalar[t]-e.fee));
                    row[t]=best;
                }
                check(best<=L);
                if(!best)found.first->second=0;
                else now.emplace_back(std::move(row));
                id[i]=found.first->second;
            }
            before=std::move(now);
        }
        check(paid==check_paid);
        return before[id.back()].y.back();
    }
    void solve(){
        Shape a;
        int p=read(-1,int(profiles.size())-1);
        vector<int> fees(a.len);
        I paid=0;
        for(int i=0;i<a.len;++i){
            if(p<0)fees[i]=read(0,D/5);
            else{
                auto it=profiles[p].find(code(a.ranks(i)));
                fees[i]=it==profiles[p].end()?defaults[p]:it->second;
            }
            paid+=I(a.x[i].weight)*fees[i];
        }
        cells=0;
        I cost=paid;
        for(int c=0;c<4;++c)cost+=origin(a,c,fees,paid);
        cout<<cost<<' '<<paid<<' '<<a.len<<' '<<cells<<"\n";
    }
};
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    for(int k=0;k<=N;++k){
        choose[k][0]=choose[k][k]=1;
        for(int j=1;j<k;++j)choose[k][j]=choose[k-1][j]+choose[k-1][j-1];
    }
    for(;;){
        n=read(0,N);if(!n)break;
        G=read(2,GMAX);
        Data state;
        for(;;){
            int count=read(0,10000);
            if(!count)break;
            while(count--)state.solve();
            cout<<flush;
        }
    }
    cin>>ws;check(cin.eof());
}
