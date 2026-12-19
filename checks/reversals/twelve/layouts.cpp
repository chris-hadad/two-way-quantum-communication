// Twelve positions. Roles S,L,X have indices 0,1,2 respectively.
// Each witness is checked at all required placements of the named marks.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <memory>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
namespace {
constexpr int N=12, W=1<<N;
using I=int64_t;
using Layout=array<int,N>;
using Row=array<int,9>;
using Key=array<int,4>;
using Sheet=map<Key,Row>;
using Bin=array<int,3>;
using Config=map<int,vector<Bin>>;
using Role=array<uint8_t,W>;
using Pair=array<int,2>;
constexpr I LIMIT=17020000000LL;
vector<int> axes;
Sheet basic;
vector<Sheet> extra;
map<Layout,int> ids;
vector<Config> choices;
int binom[N+1][N+1];
bool screen=false;
I tested=0,cheap=0,paid=0,difficult=0,visits=0,maxBasic=0,maxJoint=0;
I signedCases=0,jobs=0,ordinary=0,charged=0,active=0;
set<Key> seen;

int take(){
    int x;
    if(!(cin>>x))throw 2;
    return x;
}

Sheet read(int width){
    int count=take();
    if(count<1 || count>5000)throw 2;
    Sheet result;
    for(int j=0;j<count;j++){
        Key k{take(),take(),-1,-1};
        if(width==9){k[2]=take();k[3]=take();}
        Row p{};
        for(int i=0;i<width;i++){
            p[i]=take();
            if(p[i]<0 || p[i]>100000000)throw 2;
        }
        if(!result.emplace(k,p).second)throw 2;
    }
    return result;
}

void inputs(){
    binom[0][0]=1;
    for(int j=1;j<=N;j++){
        binom[j][0]=1;
        for(int i=1;i<=j;i++)binom[j][i]=binom[j-1][i]+binom[j-1][i-1];
    }
    for(int a=1;a<=2;a++)for(int i=1;i<=a;i++)for(int j=1;j<=5-a;j++)
        axes.push_back(1000*a+100*(5-a)+10*i+j);
    assert(axes.size()==10 && is_sorted(axes.begin(),axes.end()));
    basic=read(3);
    if(screen)return;
    int count=take();
    if(count<1 || count>4000)throw 2;
    choices.resize(count);
    for(int j=0;j<count;j++) {
        Layout a{};
        for(int& v:a)v=take();
        if(!is_sorted(a.begin(),a.end()) || !ids.emplace(a,j).second)throw 2;
    }
    int tables=take();
    if(tables<1 || tables>10000)throw 2;
    for(int j=0;j<tables;j++) {
        int l=take(),r=take();
        if(l<0 || l>=r || r>100 || (l<60 && r>60 && (l || r!=100)))throw 2;
        extra.push_back(read(9));
        int count=take();
        if(count<1 || count>50000)throw 2;
        for(int i=0;i<count;i++){
            int slot=take(),bits=take();
            if(slot<0 || slot>=int(choices.size()) || bits< -1 || bits>=1<<(2*N))
                throw 2;
            choices[slot][bits].push_back({l,r,j});
        }
    }
}
Key key(int b,int m){
    return {min(b,62208),clamp(m,24576,147456),-1,-1};
}
struct Axis {
    int d[2],k[2];
    explicit Axis(int code):d{code/1000,code/100%10},k{code/10%10,code%10}{}
};
struct Term {
    I w;
    const Row* price;
    array<int8_t,N> high;
};
struct Group {
    Axis type;
    int n;
    vector<int> size,proxy;
    Group(int code,int r):type(code),n(r),size(r+1,1),proxy(r+1,1) {
        for(int i=0;i<=r;i++)for(int j=0;j<r;j++){
            size[i]*=type.d[j<i];proxy[i]*=type.k[j<i];
        }
    }
};
struct Screen {
    vector<Group> types;
    vector<int> names;
    vector<Term> terms;
    array<int8_t,N> heights{};
    I upper=0,costL=0;
    int count=0;
    explicit Screen(const Layout& axis){
        for(int i=0;i<N;){
            int j=i+1;
            while(j<N && axis[i]==axis[j])j++;
            int t=int(types.size());
            types.emplace_back(axis[i],j-i);
            for(int b=0;b<2;b++)if(types.back().type.d[b]>1)names.push_back(2*t+b);
            i=j;
        }
        visit(0,1,1,1);
        assert(count==W);
    }
    void visit(int j,int b,int m,int copies){
        if(j<int(types.size())){
            const auto& a=types[j];
            for(int k=0;k<=a.n;k++){
                heights[j]=int8_t(k);
                visit(j+1,b*a.size[k],m*a.proxy[k],copies*binom[a.n][k]);
            }
            return;
        }
        count+=copies;
        if(b<=46656)return;
        Key z=key(b,m);
        auto& row=basic.at(z);
        seen.insert(z);
        terms.push_back({copies,&row,heights});
        active+=copies;
        upper+=I(copies)*max({row[0],row[1],row[2]});
        costL+=I(copies)*row[1];
    }
    int selected(const Term& t,int u)const {
        int h=t.high[u/2];
        return (u&1)?h:types[u/2].n-h;
    }
    // Return an upper bound in units 1e-12. Integer copies include
    // all orientations even on a pair of equal rounded sizes.
    I maximum()const {
        if(upper<=LIMIT){cheap++;return 1000*upper;}
        I high=1000*costL;
        for(int u:names){
            I cost=0;
            int m=types[u/2].n;
            for(auto& t:terms){
                I s=t.w*selected(t,u);
                assert(s%m==0);
                s/=m;
                cost+=s*(*t.price)[0]+(t.w-s)*(*t.price)[1];
            }
            high=max(high,144*cost+856*costL);
        }
        for(int u:names)for(int v:names)if(u<=v){
            int m=types[u/2].n,n=types[v/2].n;
            bool same=(u/2==v/2);
            if(same && m<2)continue;
            int den=m*(n-int(same)),equal=int(u==v);
            I cost=0;
            for(auto& t:terms){
                int a=selected(t,u),b=selected(t,v);
                I s=t.w*a*(b-equal);
                I l=t.w*(m-a)*(n-b-equal);
                assert(s%den==0 && l%den==0 && s+l<=t.w*den);
                s/=den;l/=den;
                cost+=s*(*t.price)[0]+l*(*t.price)[1]+(t.w-s-l)*(*t.price)[2];
            }
            high=max(high,1000*cost);
        }
        return high;
    }
};
struct Full {
    Layout a;
    int elig=0;
    vector<Axis> types;
    array<Key,W> keyset{};
    array<int,W> selected{};
    vector<int> nonzero;
    array<Role,N*(2*N)> marks{};
    explicit Full(const Layout& layout):a(layout) {
        int singles=0;
        for(int j=0;j<N;j++) {
            types.emplace_back(a[j]);
            if(types.back().d[0]==1)singles++;
            for(int k=0;k<2;k++)if(types.back().d[k]>types.back().k[k])
                elig|=1<<(2*j+k);
        }
        if(N-singles<7 || __builtin_popcount(unsigned(elig))>12)throw 2;
        for(int i=0;i<W;i++) {
            int b=1,m=1;
            for(int j=0;j<N;j++){
                int y=(i>>j)&1;
                b*=types[j].d[y];m*=types[j].k[y];
                selected[i]|=(1<<(2*j+y))&elig;
            }
            if(b<=46656)continue;
            keyset[i]=key(b,m);
            nonzero.push_back(i);
        }
    }
    // Among equal types only two previously unused positions are
    // needed for the next pair. Keep both earlier positions distinct.
    vector<Pair> positions(int bits,Pair prior={-1,-1})const {
        vector<int> names;
        map<int,int> count;
        for(int j=0;j<N;j++) {
            int tag=4*a[j]+((bits>>(2*j))&3);
            bool fixed=false;
            for(int k:prior)if(k>=0 && k/2==j)fixed=true;
            if(!fixed && ++count[tag]>2)continue;
            for(int h=0;h<2;h++)if(types[j].d[h]>1)names.push_back(2*j+h);
        }
        vector<Pair> res;
        for(int u:names)for(int v:names)if(u/2<v/2)res.push_back({u,v});
        return res;
    }
    static int index(Pair p){
        int a=p[0]/2,b=p[1]/2;
        // rank among two-position subsets, then the two named sides
        return 4*(a*(2*N-1-a)/2+b-a-1)+2*(p[0]&1)+(p[1]&1);
    }
    void test(int flags,vector<Bin>& bins){
        int f=max(flags,0);
        signedCases++;
        auto available=positions(f);
        vector<pair<int,int>> pts;
        set<int> used;
        for(auto p:available){
            int first=index(p);
            used.insert(first);
            for(auto q:positions(f,p))if(q!=p){
                int second=index(q);
                used.insert(second);
                pts.emplace_back(first,second);
            }
        }
        for(int k:used) {
            bool found=false;
            for(int j=0;j<N;j++)for(int l=j+1;l<N;l++)
            for(int t=0;t<4;t++){
                Pair p={2*j+t/2,2*l+t%2};
                if(index(p)!=k)continue;
                assert(!found);
                found=true;
                for(int i:nonzero){
                    int first=((i>>j)&1)==t/2,second=((i>>l)&1)==t%2;
                    marks[k][i]=uint8_t(first&&second?0:first==second?1:2);
                }
            }
            assert(found);
        }
        sort(bins.begin(),bins.end());
        int prev=0;
        array<const Row*,W> p{};
        for(auto [low,high,number]:bins){
            if(prev!=low)throw 2;
            prev=high;
            jobs++;
            auto& prices=extra.at(number);
            for(int i:nonzero) {
                auto key=keyset[i];
                if(flags>=0 && key[1]!=24576 && key[1]!=147456) {
                    key[2]=__builtin_popcount(unsigned(selected[i]));
                    key[3]=__builtin_popcount(unsigned(selected[i]&f));
                }
                p[i]=&prices.at(key);
            }
            I hi=0;
            if(low==0 && high==100){
                I total=0;
                for(int i:nonzero)total+=(*p[i])[4];
                hi=total;visits++;
                for(auto v:available) {
                    I current=0;
                    auto& r=marks[index(v)];
                    for(int i:nonzero)current+=(*p[i])[3*r[i]+1];
                    hi=max(hi,current);visits++;
                }
            }
            for(auto [q,g]:pts){
                I current=0;
                const auto& m=marks[q];
                const auto& n=marks[g];
                for(int i:nonzero)current+=(*p[i])[3*m[i]+n[i]];
                hi=max(hi,current);
            }
            visits+=I(pts.size());
            if(hi>LIMIT){cerr<<number<<' '<<flags<<' '<<low<<' '<<high<<' '<<hi<<'\n';throw 3;}
            maxJoint=max(maxJoint,hi);
        }
        if(prev!=100)throw 2;
    }
    void check(Config& c){
        if(c.count(-1)){
            if(c.size()!=1)throw 2;
            ordinary++;test(-1,c.at(-1));
        }else{
            int matched=0;
            for(int t=elig;;t=(t-1)&elig) {
                bool keep=true;
                for(int i=1;i<N;i++)if(a[i-1]==a[i] && ((t>>(2*i-2))&3)>((t>>(2*i))&3))keep=false;
                if(keep){matched++;test(t,c.at(t));}
                if(t==0)break;
            }
            if(matched!=int(c.size()))throw 2;
            charged++;
        }
    }
};
void walk(Layout& a,int i,int next) {
    if(i<N) {
        for(int j=next;j<int(axes.size());j++){
            a[i]=axes[j];walk(a,i+1,j);
        }
        return;
    }
    tested++;
    auto upper=Screen(a).maximum();
    if(upper<=1000*LIMIT){
        paid++;maxBasic=max(maxBasic,upper);return;
    }
    difficult++;
    if(screen){
        for(int x:a)cout<<x<<' ';
        cout<<upper<<'\n';return;
    }
    auto nextTable=make_unique<Full>(a);
    nextTable->check(choices.at(ids.at(a)));
}
}
int main(int argc,char**argv){
    screen=argc==2 && string(argv[1])=="--screen";
    if(argc!=1 && !screen)return 2;
    try{
        inputs();
        string rest;
        if(cin>>rest || !cin.eof())return 2;
        Layout a{};walk(a,0,0);
        if(tested!=293930 || seen.size()!=49 || seen.size()!=basic.size())return 2;
        if(!screen && difficult!=I(ids.size()))return 2;
        cout<<(screen?"partial ":"verified ")<<tested<<' '<<cheap<<' '<<paid<<' '<<difficult
            <<' '<<active<<' '<<signedCases<<' '<<ordinary<<' '<<charged
            <<' '<<jobs<<' '<<visits<<' '<<maxBasic<<' '<<maxJoint<<'\n';
        return 0;
    }catch(int x){return x;}
    catch(...){return 2;}
}
