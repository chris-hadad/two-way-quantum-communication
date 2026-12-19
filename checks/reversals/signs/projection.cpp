// Exact ordered projection calculation. The driver supplies integer rewards.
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
#include <vector>

namespace {
using I = std::int64_t;
using Score = std::vector<I>;
using Counts = std::array<int, 8>;
using Rewards = std::array<Score, 4>;
int n, single, grid, sign;
I choose[12][12];
Rewards prices[12][12];
std::map<Counts, Score> memo;

I up(I a, I b) {
    assert(a >= 0 && b > 0);
    return (a+b-1)/b;
}

// The reward only depends on how many of each shape are high, and
// which parities fire. All predecessor types share the drift budget.
const Score& bound(Counts state) {
    auto [it, fresh] = memo.try_emplace(state);
    Score& result = it->second;
    if (!fresh) return result;
    int k = 0, b = 0, parity = sign;
    std::array<const Score*, 8> parent{};
    std::array<std::vector<int>, 8> hull;
    std::vector<int> types;
    for (int r=0; r<8; ++r) {
        if (!state[r]) continue;
        types.push_back(r);
        k += state[r];
        if (r >= 4) b += state[r];
        if (state[r] % 2) parity ^= r % 4;
        --state[r];
        parent[r] = &bound(state);
        ++state[r];
    }
    const auto& fee = prices[k-b][b][parity];
    result.resize(grid);
    for (int i=grid-1; i>=0; --i) {
        int start = std::min(grid-1, i+1);
        I total = 0;
        Counts pos{};
        for (int r: types) {
            auto& h = hull[r];
            const auto& y = *parent[r];
            if (h.empty() || h.back()!=start) {
                while (h.size()>=2) {
                    int p=h[h.size()-2], q=h.back();
                    if ((y[p]-y[q])*(q-start) < (y[q]-y[start])*(p-q)) break;
                    h.pop_back();
                }
                h.push_back(start);
            }
            pos[r]=int(h.size())-1;
            total += state[r]*y[start];
        }
        int budget=grid-i;
        while (budget) {
            int at=-1, length=1;
            I rise=0;
            for (int r: types) {
                if (!pos[r]) continue;
                const auto& h=hull[r];
                const auto& y=*parent[r];
                int a=h[pos[r]], c=h[pos[r]-1];
                if ((y[c]-y[a])*length > rise*(c-a)) {
                    at=r;
                    length=c-a;
                    rise=y[c]-y[a];
                }
            }
            if (at<0) break;
            int use=std::min(budget, length*state[at]);
            total += up(use*rise, length);
            budget -= use;
            --pos[at];
        }
        result[i] = choose[n][k]*fee[i] + (k ? up(total,k) : 0);
    }
    // Scores may only increase when taking a cumulative maximum.
    for (int i=1;i<grid;i++) result[i]=std::max(result[i],result[i-1]);
    return result;
}

I dispersed;
std::array<I,3> active;
int count;
void visit(Counts& x, int r, int left, int other, bool leading) {
    if (r<8) {
        for (int j=(r%4==3 ? left : 0);j<=left;j++) {
            x[r]=j;
            visit(x, r+1, r==3 ? other : left-j, other, leading);
        }
        return;
    }
    int a=x[1]+x[3]+x[5]+x[7], b=x[2]+x[3]+x[6]+x[7];
    if (leading) {
        if (a!=2 || b) return;
        active[x[5]]=bound(x).back();
    } else {
        if (!a || !b || a%2 || b%2) return;
        if (x[1]+x[2]+x[5]+x[6]==0 && (sign==0 || sign==3)) return;
        dispersed=std::max(dispersed,bound(x).back());
    }
    count++;
}
}

int main(int argc, char**) {
    if (argc != 1) return 2;
    for (int i=0;i<=11;i++) {
        choose[i][0]=1;
        for (int j=1;j<=i;j++) choose[i][j]=choose[i-1][j-1]+choose[i-1][j];
    }
    // The two tables in a job have the same volume types. The first
    // ranges over two distinct signed masks and the second over one pair.
    int first_n = 0, first_single = -1;
    for (int pass=0; pass<2; ++pass) {
        int leading;
        if (!(std::cin >> n >> single >> grid >> leading) || leading != pass) return 2;
        if (pass && (first_n != n || first_single != single)) return 2;
        first_n = n;
        first_single = single;
        if ((n!=9 && n!=11) || single<0 || single>n || grid<1 || grid>512) return 2;
        for (int a=0;a<=n-single;a++) for (int b=0;b<=single;b++) {
            auto& fields=prices[a][b];
            int present;
            if (!(std::cin >> present) || (present!=0 && present!=1)) return 2;
            for (int p=0;p<4;p++) {
                fields[p].assign(grid,0);
                if (!present || (leading && p!=1)) continue;
                for (I& x: fields[p]) {
                    if (!(std::cin >> x) || x<0 || x>40000000) return 2;
                }
            }
        }
        dispersed=0;
        count=0;
        Counts x{};
        for (sign=0;sign<(leading ? 2 : 4);sign++) {
            memo.clear();
            active.fill(0);
            visit(x,0,n-single,single,leading);
            if (leading) for (I v: active) std::cout << v << " ";
        }
        std::cout << dispersed << " " << count << "\n";
    }
    std::string extra;
    return !(std::cin >> extra) && std::cin.eof() ? 0 : 2;
}
