// Six saved flags with arbitrary finite first alphabet.
constexpr bool seven=false;
#include "line.h"

I floor_cost(I h){return S-divhi(828,913)+down(h*828,40700LL);}
I target(const V&,const V&){return 620000;}

void add_price(int n,I p,I w=0){
    assert(0<=w&&w<=6340000&&p%2==0);
    I lo=Q+5*p/2;
    assert(explo(lo)>=91300000&&expup(lo)<=105000000);
    prices.push_back({n,p,w,-lo+mul(w,37900000)});
}

int main(int argc,char** argv){
    assert(argc==1||(argc==2&&string(argv[1])=="--stop"));
    if(argc==2)cap=1;
    tabulate();
    Q=-4000000;
    add_price(2,-2030000);
    add_price(3,3100000);
    add_price(4,3360000,6340000);
    for(I p:{-300000LL,500000LL,1500000LL,2250000LL,2800000LL,3100000LL,3250000LL})
        add_price(4,p,1850000+mul(p,134000000));
    partition(root());
    cerr<<"pass six";
    finish(1);
}
