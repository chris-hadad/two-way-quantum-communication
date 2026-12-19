// Vertex test for four columns of sorted heights. Compile with signed
// overflow trapping, C++17 and assertions.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <cstdlib>
#include <iostream>
using namespace std;
using I=long long;
constexpr int NR=61;
int m[NR],n[NR],rank_of[NR],u[5],k,col[5];
I weights[5],den;
long long visited=0,positive=0,feasible=0,checks=0;
I minimum[5]={LLONG_MAX,LLONG_MAX,LLONG_MAX,LLONG_MAX,LLONG_MAX};
int pop(int x){return __builtin_popcount(x);}
int value(int mask,int j){return (mask>>j)&1;}
bool nested(int i,int j){return (i&j)==i||(i&j)==j;}
bool compatible(int a,int b){
    if((rank_of[a]==1 && rank_of[b]==3)||(rank_of[b]==1&&rank_of[a]==3))return false;
    return nested(m[a],m[b])&&nested(m[a],n[b])&&nested(n[a],m[b])&&nested(n[a],n[b]);
}
using R=array<I,5>;
using Row=array<I,6>;
#include "fees.h"
struct Data{
    R level{};
    Row masses{};
    I charge(int index)const{
        I sum=0;
        for(int i=0;i<6;i++)sum+=masses[i]*fees[index].a[i];
        return sum;
    }
    I pay[6]{};
};
void check(int index,I cost,I excess){
    // 5*den gives unit mass; excess is twice the excess sum.
    // Require value >= .003400 + .009936 excess.
    ++checks;
    I diff=cost-3400*5*den-4968*excess;
    if(diff<0&&minimum[index]>=0){
        cerr<<"bad "<<index<<" "<<diff<<" / "<<5*den<<" at ";
        for(int i=0;i<k;i++)cerr<<col[i]<<":"<<m[u[i]]<<"."<<n[u[i]]<<"@"<<weights[i]<<"/"<<den<<" ";
        cerr<<endl;
    }
    assert(diff>=0);
    minimum[index]=min(minimum[index],diff*10000/(5*den));
}
void compute(){
    Data d[4]{};
    for(int i=0;i<k;i++){
        int t=u[i]; auto &a=d[col[i]];
        for(int j=0;j<5;j++){
            I cost=weights[i]*(value(m[t],j)+value(n[t],j));
            a.level[j]+=cost;
            a.masses[rank_of[t]]+=cost;
        }
    }
    for(auto &a:d)sort(a.level.rbegin(),a.level.rend());
    I ordinary=0,second=0,third=0;
    for(auto &a:d){
        ordinary+=a.charge(0); second+=a.charge(1);third+=a.charge(3);
        for(int j=0;j<5;j++)a.pay[j+1]=a.pay[j]+2*a.level[j]-den;
    }
    for(int a=0;a<=5;a++)for(int b=0;a+b<=5;b++)for(int c=0;a+b+c<=5;c++)for(int e=0;a+b+c+e<=5;e++){
        int wins[4]={a,b,c,e};
        I amount=0;int first=-1,single=-1,largest=0,hits=0;
        for(int i=0;i<4;i++){
            amount+=d[i].pay[wins[i]];
            if(wins[i]>largest)largest=wins[i],first=i;
            if(wins[i]==1)single=i;
            hits+=wins[i]>0;
        }
        if(largest==4&&hits==2){
            assert(single>=0&&first!=single);
            const auto &s=d[single];
            check(2,second-s.charge(1)+s.charge(2),amount);
            check(4,third-s.charge(3)+s.charge(4),amount);
        }else if(largest==4 || (largest==3&&hits==2&&single>=0))
            check(1,second,amount);
        else check(0,ordinary,amount);
    }
    ++feasible;
}
void colors(int i,int used){
    if(i==k){compute();return;}
    for(int c=0;c<=min(3,used);c++){
        bool pass=true;
        for(int j=0;j<i;j++)if(col[j]==c&&!compatible(u[i],u[j]))pass=false;
        if(pass){col[i]=c;colors(i+1,max(used,c+1));}
    }
}
void solve(){
    ++visited;I a[5][6]{};
    for(int j=0;j<5;j++){
        a[j][k]=1;
        for(int i=0;i<k;i++)a[j][i]=value(n[u[i]],j)+value(m[u[i]],j);
    }
    // Fraction-free forward elimination, then direct common denominator.
    I prev=1;
    for(int j=0;j<k;j++){
        int t=j;
        while(t<5&&!a[t][j])++t;
        if(t==5)return;
        swap(a[t],a[j]);
        for(int r=j+1;r<5;r++){
            for(int h=j+1;h<=k;h++){
                I b=a[r][h]*a[j][j]-a[r][j]*a[j][h];
                assert(b%prev==0);
                a[r][h]=b/prev;
            }
            a[r][j]=0;
        }
        prev=a[j][j];
    }
    for(int j=k;j<5;j++)if(a[j][k])return;
    den=abs(prev);
    for(int j=k-1;j>=0;j--){
        I q=den*a[j][k];
        for(int h=j+1;h<k;h++)q-=weights[h]*a[j][h];
        assert(q%a[j][j]==0);
        weights[j]=q/a[j][j];
        if(weights[j]<=0)return;
    }
    for(int j=0;j<5;j++){
        I q=0;
        for(int i=0;i<k;i++)q+=weights[i]*(value(n[u[i]],j)+value(m[u[i]],j));
        assert(q==den);
    }
    ++positive;
    colors(0,0);
}
void pick(int i,int start){
    if(i==k){solve();return;}
    for(int j=start;j<=NR-(k-i);j++){u[i]=j;pick(i+1,j+1);}
}
int main(){
    int nr=0;
    for(int i=1;i<32;i++){m[nr]=n[nr]=i;rank_of[nr++]=pop(i)-1;}
    for(int i=1;i<32;i++)if(pop(i)==2)
        for(int j=1;j<32;j++)if(pop(j)==4&&(i&j)==i){
            m[nr]=i;n[nr]=j;rank_of[nr++]=5;
        }
    assert(nr==NR);
    for(k=1;k<=5;k++)pick(0,0);
    assert(visited==6508883&&positive==138428&&feasible==77391&&checks==10679958);
    assert(fees[1].tilt==fees[2].tilt&&fees[3].tilt==fees[4].tilt);
    // Margins are rounded down in units 10^(-10). Raising the constant
    // from .0034 to .0045 would fail on at least one retained vertex.
    assert(minimum[1]<1100*10000);
    cout<<visited<<" "<<positive<<" "<<feasible<<" "<<checks<<endl;
    for(int i:{0,1,2,4})cout<<i<<" "<<minimum[i]<<endl;
}
