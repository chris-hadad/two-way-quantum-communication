// Test-only queries for test_costs.py. This program does not issue certificates.
#include "costs.hpp"
#include <iostream>

namespace {
using namespace costs;
using namespace costs::detail;
constexpr Params params{3400,270000,250000,105000,14000};
constexpr Kernel kernel{0,400000,400000,400000,400000,400000,400000,200000,200000,200000};
template<class Action>
bool rejects(Action action) {
    try {
        action();
        return false;
    } catch (const std::runtime_error&) {
        return true;
    }
}
bool guards(const Arithmetic& ar) {
    Parameters p(params,kernel,0,{},ar);
    Fields w{};
    std::fill_n(w.begin(),5,100*V);
    std::fill_n(w.begin()+5,160,2*V);
    Row row(w,p,ar);
    Checker check(p,ar,row);
    Box box;
    Proposals offers;
    for (int e=0; e<E; ++e) {
        box[e]=check.group(e,0,row.edges[e].count);
        offers[e]={.25,.25,0,0};
    }
    if (!check.certify(box,offers)) return false;
    for (int e=0; e<E; ++e) {
        // Even the zero-mass edge must pass. Bogus floating prices are ignored.
        offers[e]={1.,1.,-1e10,-1e10,1};
        if (check.certify(box,offers)) return false;
        offers[e]={0.,1.,0,0};
        if (check.certify(box,offers)) return false;
        offers[e]={.25,.25,0,0};
    }
    for (int i=0; i<N; ++i) {
        row.beta[i]=0;
        if (check.certify(box,offers)) return false;
        row.beta[i]=100*Q;
    }
    if (!rejects([&]{ check.group(0,0,0); }) || !rejects([&]{ check.group(0,0,9); }))
        return false;
    const Verifier verifier(params,kernel,0,{});
    for (I bad : {INT64_MIN,INT64_MAX}) {
        for (int i=0; i<219; ++i) {
            Fields v=w;
            v[i]=bad;
            if (!rejects([&]{ verifier.check(v); })) return false;
        }
        for (int i=0; i<5; ++i) {
            Params b=params;
            b[i]=bad;
            if (!rejects([&]{ Verifier(b,kernel,0,{}); })) return false;
            H h{};
            h[i]=bad;
            if (!rejects([&]{ Verifier(params,kernel,0,h); })) return false;
        }
        Kernel k=kernel;
        k[0]=bad;
        if (!rejects([&]{ Verifier(params,k,0,{}); })) return false;
        if (!rejects([&]{ Verifier(params,kernel,bad,{}); })) return false;
    }
    W sum=0;
    return !ar.addTerm(sum,Kden,U,60*ar.ln2.lo) && !ar.addTerm(sum,1,1,123*Q)
           && ar.addTerm(sum,0,1,123*Q) && sum==0;
}

template<class Values>
bool read(Values& values) {
    for (auto& x : values) if (!(std::cin>>x)) return false;
    return true;
}
template<class Values>
void print(const Values& values) {
    for (auto x : values) std::cout<<x<<' ';
}
} // namespace

int main() {
    Arithmetic ar;
    if (!guards(ar)) return 1;
    char kind;
    while (std::cin>>kind) {
        if (kind=='l') {
            I x;
            if (!(std::cin>>x) || x<1 || x>5*Q) return 2;
            auto b=ar.logQ(x);
            std::cout<<b.lo<<' '<<b.hi<<'\n';
        } else if (kind=='e') {
            I x,g;
            if (!(std::cin>>x>>g) || x<0 || g<1 || g>2*U) return 3;
            std::cout<<ar.decay(x,g)<<'\n';
        } else if (kind=='n') {
            I x,g,k;
            if (!(std::cin>>x>>g>>k) || x < -124*Q || x>124*Q ||
                g<1 || g>U || k<0 || k>Kden) return 4;
            W s=0;
            std::cout<<(ar.addTerm(s,k,g,x) ? up(s,Pden*U) : -1)<<'\n';
        } else if (kind=='p') {
            I a,t,eta;
            if (!(std::cin>>a>>t>>eta) || a<=0 || t<0 || t>=a ||
                eta<1 || eta>U || W(a)*Q>=W(eta)*(V/U)*ar.ln2.lo) return 5;
            std::cout<<ar.penalty(a,t,eta)<<'\n';
        } else if (kind=='r') {
            Params par;
            Kernel k;
            H h;
            I ell;
            Fields w;
            if (!read(par) || !read(k) || !(std::cin>>ell) || !read(h) || !read(w)) return 6;
            Parameters p(par,k,ell,h,ar);
            Row row(w,p,ar);
            if (row.oversized>=0) return 7;
            print(row.shifts);
            print(row.beta);
            std::cout<<'\n';
            for (const auto& edge : row.edges) for (int j=0; j<edge.count; ++j) {
                const auto c=edge.pairs[j];
                std::cout<<edge.i<<' '<<edge.j<<' '<<edge.k<<' '
                         <<c.code<<' '<<c.x<<' '<<c.y<<'\n';
            }
        } else return 8;
    }
    return std::cin.eof() ? 0 : 9;
}
