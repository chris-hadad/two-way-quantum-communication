// Seven saved flags with at most four first answers.
constexpr bool seven=true;
#include "line.h"
#include "fees.h"

I F1,F2,F3,F4,F5,FM,ZLO;
bool combine=false;
const I SLOPE=1266000;
I floor_cost(I h){return S-divhi(84400000,ZLO)+mul(h,SLOPE);}
void add_price(int n, I p, I w=0){
    assert(0<=w&&w<=5500000&&p%2==0&&p>=-SLOPE);
    I lo=Q+5*p/2;
    if(explo(lo)<ZLO || expup(lo)>111000000) return;
    I off=-lo+mul(w,37900000);
    for(I h:{0LL,S/2,10*S,660*S}){
        I basic=floor_cost(h)+mul(h,p)+off-w;
        if(basic<0)return;
    }
    prices.push_back({n,p,w,off});
}
void setup(){
    ZLO=explo(Q-5*SLOPE/2);
    assert(ZLO>=93500000);
    add_price(2,-SLOPE);
    for(I p:{3900000LL,3200000LL,2300000LL,1200000LL,0LL})
        add_price(3,p);
    for(I p:{2896000LL,2870000LL,2830000LL,2800000LL,2750000LL,2700000LL,2650000LL,2600000LL,2500000LL,2400000LL,2300000LL})add_price(4,p,5500000);
    for(I p:{600000LL,1100000LL,1750000LL,2000000LL,2450000LL})add_price(4,p,1500000+mul(p,132000000));
    for(I p:{2900000LL,2960000LL,3000000LL,3020000LL,3040000LL,3080000LL,2920000LL})add_price(4,p,5500000);
    for(I p:{-300000LL,500000LL,1500000LL,2250000LL,2700000LL,2850000LL})add_price(4,p,1500000+mul(p,132000000));
}
I target(const V& low,const V& high){
    I a=high[0]-low[1], b=2*(high[1]-low[2]), c=3*(high[2]-low[3]), d=4*(high[3]-low[4]),e=5*high[4];
    // Replace the common part of the size-two and size-four
    // height differences by the middle ray, on its affine region.
    auto bound=[&](I first_fee,I second_fee){
        I bonus=3*FM-second_fee-2*F4;
        I y=bonus>=0?min(b,d/2):min(2*(low[1]-high[2]),2*(low[3]-high[4]));
        return mulup(first_fee,a)+mulup(second_fee,b)+mulup(F3,c)+mulup(F4,d)+mulup(F5,e)+mulup(bonus,y);
    };
    I goal=bound(F1,F2);
    // On the overlapping domains one price can prove both rows.
    // The maximum of two affine targets is convex.
    if(combine)goal=max(goal,bound(fees[2].a[0]*100,fees[2].a[1]*100));
    return goal;
}

int main(int argc,char** argv){
    assert(argc==2||(argc==3&&string(argv[2])=="--stop"));
    string id=argv[1];
    assert(id=="0"||id=="1"||id=="3"||id=="4");
    int row=id[0]-'0';
    cap=argc==3?1:500000;
    assert(fees[1].tilt==fees[2].tilt);
    for(int i=2;i<6;i++)assert(fees[1].a[i]==fees[2].a[i]);
    auto [tilt,arr]=fees[row];
    // The small-mass test in verify.py pairs the exponent with this tilt.
    assert(tilt==(row==0?0:row==1?-12000:-35000));
    for(const auto& r:fees)for(I fee:r.a)assert(fee>=0);
    Q=tilt*100;
    F1=arr[0]*100;F2=arr[1]*100;F3=arr[2]*100;
    F4=arr[3]*100;F5=arr[4]*100;FM=arr[5]*100;
    tabulate();setup();
    auto t=root();
    auto m=t,n=t;
    for(int k=0;k<5;k++)m[1][k]=n[3][k]=DEN*(k<2?2:k<4?1:0)/6;
    int roots=0;
    for(auto simplex:{m,n}){
        if(row==1||row==4){
            // Intersect this simplex with b_1<=2b_2 or its reverse.
            // Vertex 0 is the only one outside the smaller ratio region.
            Vertices sub=simplex;
            for(int j=1;j<5;j++){
                V edge{};
                for(int k=0;k<5;k++){
                    Wide num=Wide(DEN)*simplex[j][k]+Wide(simplex[j][0])*simplex[0][k];
                    I den=DEN+simplex[j][0];
                    assert(num%den==0);
                    edge[k]=I(num/den);
                }
                if(row==1){
                    Vertices part=sub;
                    part[0]=edge;
                    combine=true;
                    partition(part);
                    combine=false;
                    ++roots;
                }
                sub[j]=edge;
            }
            partition(sub);++roots;
        }else{partition(simplex);++roots;}
    }
    assert(roots==(row==1?10:2));
    cerr<<"pass row "<<row<<(row==1?"+2":"");
    finish(roots);
}
