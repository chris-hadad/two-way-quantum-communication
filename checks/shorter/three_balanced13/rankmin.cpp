// Sum four pointwise minima across a compressed orientation cube.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int choose[14][14]={};
    for (int i=0;i<=13;++i) {
        choose[i][0]=choose[i][i]=1;
        for (int k=1;k<i;++k) choose[i][k]=choose[i-1][k]+choose[i-1][k-1];
    }
    for (;;) {
        int m, jobs;
        if (!(cin >> m)) return 2;
        if (!m) break;
        if (!(cin >> jobs)) return 2;
        assert(m>0 && m<=13 && jobs>=0);
        vector<int>B(14),M((14-m)*(1+m));
        for (auto& x:B) {if (!(cin >> x)) return 2;assert(x>=-1000000 && x<=180000000);}
        for (auto& x:M) {if (!(cin >> x)) return 2;assert(x>=-1000000 && x<=180000000);}
        while (jobs--) {
            int d;
            if (!(cin >> d)) return 2;
            assert(d>=1 && d<=13);
            int size=1,code[13],z[13],stride[13],length=0,marked=0;
            for (int i=0;i<d;i++){
                if (!(cin >> code[i] >> z[i])) return 2;
                assert(z[i]>0 && z[i]<=13 && code[i]>=0 && code[i]<=23 && !(code[i]&8));
                length+=z[i];assert(length<=13);
                if(code[i]&16)marked+=z[i];
                stride[i]=size;size*=z[i]+1;
            }
            assert(length==13 && marked==m && cin);
            int64_t cost=0;
            for (int i=0;i<size;i++){
                int a=0,b=0,c=0,x=0,j=0,mass=1;
                for (int k=0;k<d;k++){
                    int v=i/stride[k]%(z[k]+1);
                    a+=v;
                    b+=(code[k]&1)?z[k]-v:v;
                    c+=(code[k]&2)?z[k]-v:v;
                    ((code[k]&16)?j:x)+=(code[k]&4)?z[k]-v:v;
                    mass*=choose[z[k]][v];
                }
                cost+=int64_t(mass)*min(min(B[a],B[b]),min(B[c],M[x*(m+1)+j]));
            }
            cout<<cost<<"\n";
        }
        cout<<flush;
    }
    cin >> ws;
    return cin.eof() ? 0 : 2;
}
