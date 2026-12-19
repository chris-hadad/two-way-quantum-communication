// Exact sweep over one shared real size for each end of a merged axis.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>

namespace {
using I = std::int64_t;
using Shape = std::array<int, 2>;
using Histogram = std::map<int, int>;
using Prices = std::array<I, 4>;
using Maxima = std::array<I, 17>;
const Shape capacities[] = {{1,16}, {4,4}, {2,12}, {3,8}, {4,9}, {6,6}};
std::vector<Shape> axes, ordered;
bool odd, restricted;
I units, endAt[17];
std::vector<std::pair<int, I>> jumps[4];
std::array<I, 6> byCapacity{};
std::array<I, 5> byRole{};
int sweeps;

// The first three columns price survivor, loss and mixed. Column four
// prices a single survivor at even lengths, a neutral term at odd ones.
struct Sweep {
    std::vector<std::pair<I, I>> changes;

    void add(const Histogram& hist, int factor, int role) {
        for (auto [m, count] : hist) {
            assert(units % (m*factor) == 0);
            I width = units / (m*factor);
            for (auto [k, change] : jumps[role]) {
                if (k*width > endAt[16]) break;
                changes.emplace_back(k*width, count*change);
            }
        }
    }

    Maxima prefix() {
        ++sweeps;
        std::sort(changes.begin(), changes.end());
        Maxima result{};
        I high = 0, running = 0;
        auto it = changes.begin();
        for (int k=1; k<=16; ++k) {
            while (it!=changes.end() && it->first<=endAt[k]) {
                // At equal knots the new prices apply simultaneously.
                I x = it->first;
                do {
                    running += it->second;
                    ++it;
                } while (it!=changes.end() && it->first==x);
                assert(running>=0);
                high = std::max(high, running);
            }
            // On the restricted ten cube a true one-name end cannot pay.
            result[k] = restricted && k==1 ? 0 : high;
        }
        return result;
    }
};

void consider(int role, const Maxima& a, const Maxima& b) {
    for (int i=0; i<6; ++i) {
        if (restricted && i!=0 && i!=2) continue;
        auto [j,k] = capacities[i];
        I score = std::max(a[j]+b[k], a[k]+b[j]);
        byCapacity[i] = std::max(byCapacity[i], score);
        byRole[role] = std::max(byRole[role], score);
    }
}

void visit(int count, int marked, int first, const Histogram& hist) {
    if (count) {
        for (int i=first; i<int(axes.size()); ++i) {
            Histogram next;
            // Equal sides are still two different choices.
            for (auto [m,f] : hist) for (int v : axes[i]) next[m*v] += f;
            visit(count-1, marked, i, next);
        }
    } else if (marked==0) {
        Sweep base;
        base.add(hist, 1, odd ? 3 : 1);
        auto unmarked = base.prefix();
        consider(0, unmarked, unmarked);
        if (!odd) {
            Sweep single;
            single.add(hist, 1, 3);
            consider(1, single.prefix(), unmarked);
        }
    } else if (marked==1) {
        for (auto [a,b] : ordered) {
            if (!odd) {
                Sweep single;
                single.add(hist, a, 3);
                single.add(hist, b, 1);
                auto same = single.prefix();
                consider(2, same, same);
            }
            Sweep x,y;
            x.add(hist, a, 0);
            x.add(hist, b, 2);
            y.add(hist, a, 2);
            y.add(hist, b, 1);
            consider(3, x.prefix(), y.prefix());
        }
    } else {
        for (int i=0; i<int(ordered.size()); ++i) for (int j=0; j<=i; ++j) {
            auto [a,b] = ordered[i];
            auto [c,d] = ordered[j];
            Sweep x;
            x.add(hist, a*c, 0);
            x.add(hist, b*d, 1);
            x.add(hist, a*d, 2);
            x.add(hist, b*c, 2);
            auto same = x.prefix();
            consider(4, same, same);
        }
    }
}
}

int main(int argc, char**) {
    int n, grid, rows;
    if (argc!=1 || !(std::cin >> n >> grid >> restricted >> rows)) return 2;
    if (n<8 || n>12 || (restricted && n!=10)) return 2;
    odd = n%2;
    if (grid!=(odd ? 320 : n==12 ? 80 : 40) || rows<1 || rows>3*grid+1) return 2;
    int last = -1;
    Prices previous{};
    for (int i=0; i<rows; ++i) {
        int k;
        if (!(std::cin >> k) || (i==0 && k!=0) || k<=last || k>3*grid) return 2;
        last = k;
        for (int r=0; r<4; ++r) {
            I x;
            if (!(std::cin >> x) || x<0 || x>200000000) return 2;
            if (x!=previous[r]) jumps[r].emplace_back(k, x-previous[r]);
            previous[r] = x;
        }
        auto [s,l,m,fourth] = previous;
        if (!(s>=l && l>=m && (odd ? l>=fourth && fourth>=m : s>=fourth && fourth>=l))) return 2;
    }
    std::string extra;
    if ((std::cin >> extra) || !std::cin.eof()) return 2;

    // In units grid * 12^(n-2) / (5/2)^n, every knot is integral.
    I den = 1;
    units = 1;
    for (int i=0; i<n; ++i) {
        den *= 5;
        if (i>=2) units *= 12;
    }
    for (int k=1; k<=16; ++k) endAt[k] = k*units*grid*(I(1)<<n)/den;
    for (int a=1; a<=2; ++a) for (int b=a; a+b<=5; ++b) {
        if (restricted && b==4) continue;
        axes.push_back({a,b});
        ordered.push_back({a,b});
        if (a!=b) ordered.push_back({b,a});
    }
    for (int t=0; t<=2; ++t) visit(n-2-t, t, 0, {{1,1}});
    std::cout << sweeps;
    if (odd) for (I v : byCapacity) std::cout << " " << v;
    else for (I v : byRole) std::cout << " " << v;
    std::cout << "\n";
}
