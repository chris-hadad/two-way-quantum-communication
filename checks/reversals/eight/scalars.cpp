// Affine loss bound for the ordered comparison at eight sites.
// Inputs in millionths. Every acceptance uses integers after subdivision.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

namespace {
using I = std::int64_t;
using W = __int128_t;
constexpr I S = 1000000, G = 1LL << 17, D = 1LL << 26, top = 24 * G;
constexpr I U = 100000000000000000LL;
std::vector<int> down(top+1), up(top+1);
I ceiling(W a, W d) {
    assert(0<=a && d>0 && a/d < (W(1)<<62));
    return I((a+d-1)/d);
}

void prepare() {
    // e in units U, and exp(-1/G) by its alternating series.
    I lo=271828182845904523LL, hi=lo+1;
    I vlo=U-ceiling(U,G)+U/(2*G*G)-ceiling(U,6*W(G)*G*G);
    I vhi=U-U/G+ceiling(U,2*G*G);
    for (I j=0;j<=top;++j) {
        down[j]=int((W(j)*lo*S)/(W(G)*U));
        up[j]=int(ceiling(W(j)*hi*S,W(G)*U));
        assert(0<=down[j] && down[j]<=up[j] && up[j]<=S+1);
        up[j]=std::min<int>(int(S), up[j]);
        lo=I((W(lo)*vlo)/U);
        hi=ceiling(W(hi)*vhi,U);
    }
    assert(down[G]<=S && up[G]==S && up[top]<=1);
}

I upper(I i,I j) {
    if (i<=D && j>=D) return S;
    return up[j<D ? ceiling(j,D/G) : std::min(top,i/(D/G))];
}

I lower(W n) {
    // Evaluates at n / (S D^3) with one step away from the maximum.
    constexpr W den=W(S)*(D/G)*D*D;
    I k=n<=G*den ? I(n/den) : ceiling(n,den);
    return k>top ? 0 : down[k];
}

struct Price {
    I C,B,a,s,q,d;
    I count=0,nodes=0,depth=0;
    I A() const {return S-B+a;}

    bool valid(I lo,I hi,I peak,I base) const {
        I t=B+C-peak;
        I rest=(C-a-d)*S+q*base;
        auto quad=[&](I l,I h,I k,W w) {
            if (k*l<=C*D && C*D<=k*h) return w*k>=W(C)*C*S*D*D;
            I v=k*l>C*D?l:h;
            return w+W(v)*S*(k*v-2*C*D)>=0;
        };
        return quad(0,lo,t,W(rest)*D*D+W(S)*A()*lo*lo)
            && quad(lo,hi,t+A(),W(rest)*D*D);
    }
    bool visit(I lo,I hi,I i,I j,I dep) {
        if (++nodes>5000000) return false;
        depth=std::max(depth,dep);
        I peak=upper(i,j);
        I base=std::min(lower(W(s)*i*lo*lo),lower(W(s)*j*hi*hi));
        if(valid(lo,hi,peak,base)) {++count; return true;}
        if(dep>=54 || (hi-lo==1 && j-i==1)) return false;
        if((hi-lo)*2>j-i && hi-lo>1) {
            I m=(lo+hi)/2;
            return visit(lo,m,i,j,dep+1) && visit(m,hi,i,j,dep+1);
        }
        I m=(i+j)/2;
        assert(i<m && m<j);
        return visit(lo,hi,i,m,dep+1) && visit(lo,hi,m,j,dep+1);
    }
    bool pass() {
        if (!(0<C && C<=2*S && 0<B && B<=S && -S<=a && a<=S && 0<s && s<=2*S
            && 0<q && q<=S && 0<d && d<2*S && A()>0 && C+B>S && C-a>=d)) return false;
        if (W(4096*A()+C-a-d)*(C+B-S)<=W(C)*C) return false;
        if (!valid(0,64*D,up[top],0)) return false;
        // Ignore strips only if the exact bound applies to the whole strip.
        for (I k=8;k<64;k*=2) {
            if (W(k*k*A()+C-a-d)*(C+B-S)>W(C)*C)
                return visit(0,k*D,0,24*D,0);
        }
        return visit(0,64*D,0,24*D,0);
    }
};
}
int main(int argc,char**) {
    if(argc!=1)return 2;
    int n;
    if(!(std::cin>>n) || n<1 || n>4000)return 2;
    prepare();
    for(int i=0;i<n;i++) {
        Price p{};
        if(!(std::cin>>p.d>>p.C>>p.B>>p.a>>p.s>>p.q))return 2;
        if(!p.pass()) {std::cerr<<"row "<<i<<" incomplete "<<p.nodes<<' '<<p.depth<<'\n';return 3;}
        std::cout<<i<<' '<<p.count<<' '<<p.depth<<'\n';
    }
    std::string extra;
    if(std::cin>>extra || !std::cin.eof())return 2;
}
