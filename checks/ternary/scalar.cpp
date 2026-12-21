// Appended to the sweep prefix by verify.py. Rebuild every report,
// quadrant sum and opposite loss from the original 25 labels.
#include <random>
#include <cmath>
using namespace std;
int likelihood(int s,int x){
    int k=f[x]==0?0:f[x]==1?A:32;
    return s?32-k:k;
}
constexpr int denominator=32;
long long rows_checked=0;
void scalar(){
    bool accepted=solve();
    for(int h=0;h<100;h++){
        auto &p=blocks[h];
        long double total=0;
        int count=0;
        for(int x:p.x)count+=f[x]==1;
        for(int s=0;s<2;s++){
            long double best=0;
            int unit=0;
            int x0=p.x[0],e0=p.x[3];
            int index=0;
            for(int r=1;r<31;r++)if((r>>(x0/5)&1) && !(r>>(e0/5)&1))
            for(int c=1;c<31;c++)if((c>>(x0%5)&1) && !(c>>(e0%5)&1)){
                int score0=0;
                long double charge=0;
                for(int i=0;i<4;i++){
                    int x=p.x[i],e=p.x[3-i];
                    int b=likelihood(s,x);
                    int plain=0,weighted=0;
                    auto offsets=qrow[h][i][index];
                    int n=0;
                    for(int y=0;y<25;y++){
                        if((r>>(e/5)^r>>(y/5))%2==0 ||
                           (c>>(e%5)^c>>(y%5))%2==0)continue;
                        int j=10*indexe[e/5][y/5]+indexe[e%5][y%5];
                        assert(n<*offsets && offsets[++n]==100*y+j);
                        plain+=likelihood(s,y);
                        weighted+=likelihood(s,y)*w[j];
                    }
                    assert(n==*offsets);
                    if(!b)continue;
                    assert(plain>=b && weighted>=b*w[h]);
                    charge+=b*logl((long double)weighted/(b*w[h]));
                    score0+=up(b,plain,1,S);
                }
                assert(maskcost[h][s][index/8][index%8]==score0);
                unit=max(unit,score0);
                best=max(best,charge);
                index++;
                rows_checked++;
            }
            assert(index==64 && unit==mxw[h][s]);
            total+=best;
        }
        if(!accepted)continue;
        assert(total/(4*denominator)+count*(long double)g/40000<logl(6.L)+1e-12L);
    }
}
int main(int argc,char**argv){
    assert(expected[0]==1507 && expected[25]==1);
    int index=0;
    assert(argc==2 && strlen(argv[1])==1);
    index=argv[1][0]-'0';
    assert(0<=index && index<9);
    g=radii[index]; A=knots[index];
    setup(); initialize();
    mt19937 gen(175+index);
    for(int i=0;i<60;i++){
        for(auto &a:f)a=gen()%3;
        if(i<15){
            fill(f,f+25,1);
            for(int k=0;k<=i;k++)f[gen()%25]=2*(gen()%2);
        }
        if(i>=15 && i<=20){
            for(int j=0;j<25;j++)f[j]=((j/5<2)+2*(j%5<2))%3;
            for(int k=15;k<=i;k++)f[gen()%25]=gen()%3;
        }
        scalar();
    }
    printf("%lld scalar sign and cut comparisons\n",rows_checked);
    assert(rows_checked==60*100*2*64);
}
