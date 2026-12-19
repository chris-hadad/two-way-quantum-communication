// Ten saved flags. Exhaust all multisets of actual and rounded axis sizes,
// all marked positions, and every specified large positive displacement.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;

namespace {
constexpr int n=10, W=1<<n;
using I=int64_t;
using Key=array<int,4>;
using Row=array<I,9>;
using Sheet=map<Key,Row>;
using Axes=array<int,n>;
using Roles=array<uint8_t,W>;
constexpr I goal=3628000000LL;
vector<int> types;
set<Key> seen;
Sheet base;
map<Axes,int> pending;
using Bin=array<int,3>;
vector<map<int,vector<Bin>>> assignments;
vector<Sheet> covers;

I layouts=0, simple=0, neutral=0, exceptions=0, branches=0, largest=0, joint=0;
I markers=0, maximum=0;
bool screen=false;

int take() {
    int x;
    if(!(cin>>x))throw 2;
    return x;
}

Sheet table(int len) {
    Sheet sheet;
    int count=take();
    if(count<1 || count>2000)throw 2;
    for(int i=0;i<count;i++){
        Key k{take(),take(),-1,-1};
        if(len==9){k[2]=take();k[3]=take();}
        Row r{};
        for(int j=0;j<len;j++){
            r[j]=take();
            if(r[j]<0 || r[j]>100000000)throw 2;
        }
        if(!sheet.emplace(k,r).second)throw 2;
    }
    return sheet;
}

void read() {
    for(int a=1;a<=2;a++)for(int i=1;i<=a;i++)for(int j=1;j<=5-a;j++)
        types.push_back(1000*a+100*(5-a)+10*i+j);
    assert(types.size()==10 && is_sorted(types.begin(),types.end()));
    base=table(3);
    if(screen)return;
    int count=take();
    if(count<1 || count>3000)throw 2;
    assignments.resize(count);
    for(int i=0;i<count;i++){
        Axes a{};
        for(int& t:a)t=take();
        if(!is_sorted(a.begin(),a.end()) || !pending.emplace(a,i).second)throw 2;
    }
    int groups=take();
    if(groups<1 || groups>3000)throw 2;
    for(int i=0;i<groups;i++){
        int lo=take(),hi=take();
        if(lo<0 || hi>100 || lo>=hi)throw 2;
        if(lo<61 && hi>61 && (lo || hi!=100))throw 2;
        covers.push_back(table(9));
        int how=take();
        if(how<1 || how>10000)throw 2;
        for(int k=0;k<how;k++){
            int j=take(), f=take();
            if(j<0 || j>=count || f< -1 || f>=1<<(2*n))throw 2;
            assignments[j][f].push_back({lo,hi,i});
        }
    }
}

I score(const array<const Row*,W>& pay,const Roles& one) {
    I t=0;
    for(int i=0;i<W;i++)if(pay[i])t+=(*pay[i])[one[i]];
    return t;
}

struct Test {
    array<const Row*,W> pay{};
    array<Key,W> keys{};
    int mask=0;
    array<int,W> tags{};
    vector<Roles> pairs;
    void second(int flags,int setno,bool single){
        branches++;
        auto& cases=covers.at(setno);
        vector<int> cells;
        Roles free{};
        free.fill(1);
        for(int i=0;i<W;i++)if(keys[i][0]){
            auto k=keys[i];
            if(flags>=0 && k[1]!=4096 && k[1]!=23328){
                k[2]=__builtin_popcount(unsigned(tags[i]));
                k[3]=__builtin_popcount(unsigned(flags & tags[i]));
            }
            pay[i]=&cases.at(k);
            cells.push_back(i);
        }
        I best=0;
        auto add=[&](const Roles& a,const Roles& b) {
            I total=0;
            for(int i:cells)total+=(*pay[i])[3*a[i]+b[i]];
            best=max(best,total);
            joint++;
        };
        if(single)add(free,free);
        for(auto& a:pairs){
            if(single)add(a,free);
            for(auto& b:pairs)if(&a!=&b)add(a,b);
        }
        if(best>goal){cerr<<"excess "<<flags<<' '<<setno<<' '<<best<<'\n';throw 3;}
        largest=max(largest,best);
    }
    void execute(const Axes& a){
        layouts++;
        int sizes[n][2], proxies[n][2], balanced=0;
        vector<int> names;
        for(int j=0;j<n;j++){
            sizes[j][0]=a[j]/1000;sizes[j][1]=a[j]/100%10;
            proxies[j][0]=a[j]/10%10;proxies[j][1]=a[j]%10;
            if(sizes[j][0]==2)balanced++;
            for(int b=0;b<2;b++){
                if(sizes[j][b]>1)names.push_back(2*j+b);
                if(sizes[j][b]>proxies[j][b])mask|=1<<(2*j+b);
            }
        }
        I constant=0, cheap=0;
        for(int i=0;i<W;i++){
            int B=1,m=1;
            for(int j=0;j<n;j++){
                int v=(i>>j)&1;
                B*=sizes[j][v];m*=proxies[j][v];
                tags[i]|=1<<(2*j+v);
            }
            tags[i]&=mask;
            if(B<=6912)continue;
            Key z{min(B,10368),clamp(m,4096,23328),-1,-1};
            auto& p=base.at(z);
            seen.insert(z);
            keys[i]=z;pay[i]=&p;
            constant+=p[1];
            cheap+=max({p[0],p[1],p[2]});
        }
        if(cheap<=goal) {
            simple++;maximum=max(maximum,1000*cheap);
            return;
        }
        I test=1000*constant;
        for(int j:names) {
            Roles u{};
            for(int i=0;i<W;i++)u[i]=((i>>(j/2)&1)==j%2)?0:1;
            test=max(test,879*constant+121*score(pay,u));
        }
        for(int j:names)for(int k:names)if(j/2<k/2){
            Roles u{};
            for(int i=0;i<W;i++){
                int x=((i>>(j/2))&1)==j%2;
                int y=((i>>(k/2))&1)==k%2;
                u[i]=x&&y?0:x==y?1:2;
            }
            test=max(test,1000*score(pay,u));
            pairs.push_back(u);
        }
        markers+=1+names.size()+pairs.size();
        if(test<=1000*goal){
            neutral++;maximum=max(maximum,test);
            return;
        }
        exceptions++;
        if(screen) {
            for(int t:a) cout<<t<<' ';
            cout<<test<<'\n';return;
        }
        if(balanced<7 || __builtin_popcount(unsigned(mask))>6)throw 2;
        auto& map=assignments.at(pending.at(a));
        auto cover=[&](int flags) {
            auto& bins=map.at(flags);
            sort(bins.begin(),bins.end());
            int previous=0;
            for(auto [lo,hi,group]:bins){
                if(lo!=previous)throw 2;
                second(flags,group,lo==0 && hi==100);
                previous=hi;
            }
            if(previous!=100)throw 2;
        };
        if(map.count(-1)){
            if(map.size()!=1)throw 2;
            cover(-1);
        } else {
            if(map.size()!=(size_t(1)<<__builtin_popcount(unsigned(mask))))throw 2;
            for(int k=mask;;k=(k-1)&mask) {
                cover(k);
                if(!k)break;
            }
        }
    }
};

void walk(Axes& a,int j,int start){
    if(j==n){
        Test t{};
        t.execute(a);
        return;
    }
    for(int i=start;i<int(types.size());i++){
        a[j]=types[i];
        walk(a,j+1,i);
    }
}
}
int main(int argc,char**argv){
    screen=argc==2 && string(argv[1])=="--screen";
    if(argc!=1 && !screen)return 2;
    try{
        read();
        string extra;
        if(cin>>extra || !cin.eof())return 2;
        Axes a{};
        walk(a,0,0);
        if(layouts!=92378 || seen.size()!=44 || seen.size()!=base.size())return 2;
        if(!screen && pending.size()!=size_t(exceptions))return 2;
        cout<<(screen?"partial ":"verified ")<<layouts<<' '<<simple<<' '<<neutral
            <<' '<<markers<<' '<<exceptions<<' '<<branches<<' '<<joint
            <<' '<<maximum<<' '<<largest<<'\n';
        return 0;
    }catch(int e){return e;}
    catch(...){return 2;}
}
