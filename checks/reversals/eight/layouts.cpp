// Enumerate actual cuts and proxy sizes, all eight coins, and all
// singletons and pairs of distinct endpoints allowed by these cuts.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <string>
using namespace std;
namespace {
using I=int64_t;
using Key=pair<int,int>;
using Row=array<I,13>;
using Sheet=map<Key,Row>;
using Axes=array<int,8>;
using Words=array<uint8_t,256>;
constexpr I goal=624000000;
vector<int> axis;
set<Key> seen;
Sheet base;
map<Axes,int> which;
vector<Sheet> fallback;
I total=0, secondary=0, top3=0, top13=0, first=0, last=0, easy=0;
bool screen=false;
int take(){
    int v;
    if(!(cin>>v))throw 2;
    return v;
}
Sheet table(int len) {
    Sheet s;
    int count=take();
    if(count<1 || count>24)throw 2;
    for(int i=0;i<count;i++){
        int b=take(),v=take();
        Row r{};
        for(int j=0;j<len;j++) {
            r[j]=take();
            if(r[j]<0 || r[j]>100000000)throw 2;
        }
        if(!s.emplace(Key{b,v},r).second)throw 2;
    }
    return s;
}
void read() {
    for(int i=1;i<=2;i++)for(int x=1;x<=i;x++)for(int y=1;y<=5-i;y++)
        axis.push_back(i*1000+(5-i)*100+10*x+y);
    assert(axis.size()==10 && is_sorted(axis.begin(),axis.end()));
    base=table(3);
    int count=take();
    if(count<0 || count>300)throw 2;
    for(int j=0;j<count;j++) {
        fallback.push_back(table(13));
        int z=take();
        if(z<1 || z>24310)throw 2;
        for(int i=0;i<z;i++) {
            Axes s{};
            for(int& x:s)x=take();
            if(!is_sorted(s.begin(),s.end()) || !which.emplace(s,j).second)throw 2;
        }
    }
    string rest;
    if(cin>>rest || !cin.eof())throw 2;
}
I sum(const array<const Row*,256>& price,const Words& marks) {
    I t=0;
    for(int i=0;i<256;i++)
        if(price[i])t+=(*price[i])[marks[i]];
    return t;
}
void print(const Axes& s) {
    for (int x:s) cout<<x<<' ';
}
void check(const Axes& s) {
    total++;
    int shape[8][2],kind[8][2];
    vector<int> names;
    for(int j=0;j<8;j++) {
        shape[j][0]=s[j]/1000;
        shape[j][1]=s[j]/100%10;
        kind[j][0]=s[j]/10%10;
        kind[j][1]=s[j]%10;
        for(int k=0;k<2;k++) if(shape[j][k]>1) names.push_back(2*j+k);
    }
    array<const Row*,256> bill{};
    array<Key,256> keys{};
    I constant=0, generous=0;
    for(int i=0;i<256;i++) {
        int b=1,m=1;
        for(int j=0;j<8;j++){
            int h=i>>j&1;
            b*=shape[j][h];m*=kind[j][h];
        }
        if (b<=1152)continue;
        Key k{min(1536,b),clamp(m,768,3456)};
        keys[i]=k;
        seen.insert(k);
        auto& r=base.at(k);
        bill[i]=&r;
        constant+=r[1];
        generous+=max({r[0],r[1],r[2]});
    }
    if (generous<=goal) {
        easy++;top3=max(top3,100*generous);
        return;
    }
    I high=100*constant;
    vector<Words> single;
    Words unmarked{};unmarked.fill(1);single.push_back(unmarked);
    for(int a:names) {
        Words w{};
        for(int i=0;i<256;i++)w[i]=((i>>(a/2)&1)==a%2)?0:1;
        high=max(high,91*constant+9*sum(bill,w));
        for(auto& v:w)v=v?1:3;
        single.push_back(w);
    }
    vector<Words> pairs;
    for(int a:names)for(int b:names)if(a/2<b/2) {
        Words w{};
        for(int i=0;i<256;i++){
            int x=((i>>(a/2))&1)==a%2;
            int y=((i>>(b/2))&1)==b%2;
            w[i]=x&&y?0:x==y?1:2;
        }
        pairs.push_back(w);
        high=max(high,100*sum(bill,w));
    }
    first+=pairs.size()+single.size();
    if(high<=100*goal){
        top3=max(top3,high);return;
    }
    secondary++;
    if(screen) {
        print(s);cout<<high<<'\n';return;
    }
    int jj=which.at(s);
    auto& pay=fallback.at(jj);
    for(int i=0;i<256;i++)if(bill[i])bill[i]=&pay.at(keys[i]);
    I largest=0;
    for(auto& a:single) {
        I cost=0;
        for(int i=0;i<256;i++)if(bill[i])cost+=(*bill[i])[a[i]==1?5:12];
        largest=max(largest,cost);last++;
    }
    for(auto& a:pairs){
        auto test=[&](const Words& b) {
            I cost=0;
            for(int i=0;i<256;i++)if(bill[i])
                cost+=(*bill[i])[4*a[i]+b[i]];
            largest=max(largest,cost);last++;
        };
        for(auto& b:single)test(b);
        for(auto& b:pairs)if(&a!=&b)test(b);
    }
    if(largest>goal){print(s);cout<<largest<<'\n';throw 3;}
    top13=max(top13,largest);
}
void walk(Axes& s,int k,int j){
    if(k==8){check(s);return;}
    for(int i=j;i<int(axis.size());i++){
        s[k]=axis[i];walk(s,k+1,i);
    }
}
}
int main(int argc,char**argv) {
    screen=argc==2 && string(argv[1])=="--screen";
    if(argc!=1&&!screen)return 2;
    try{
        read();
        Axes s{};walk(s,0,0);
        if(seen.size()!=24 || base.size()!=seen.size() || total!=24310)return 2;
        if(!screen && which.size()!=size_t(secondary))return 2;
        if(!screen)cout<<"verified ";
        else cout<<"partial ";
        cout<<total<<' '<<easy<<' '<<first<<' '<<secondary<<' '<<last<<' '<<top3<<' '<<top13<<'\n';
        return 0;
    }catch(int e){return e;}
    catch(...){return 2;}
}
