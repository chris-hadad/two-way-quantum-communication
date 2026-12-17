// Exact permutation-chain continuation for one vertex of a three- or four-center array.
// Compile with clang++ -std=c++17 -O3 -Wall -Wextra -Werror cube.cpp -o cube.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

using I = std::int64_t;
using Scores = std::vector<I>;
using Counts = std::array<int, 8>;
constexpr I unit = 100000000;

void require(bool ok) {
    if (!ok) {
        std::cerr << "Invalid input or chain invariant\n";
        std::exit(2);
    }
}

int number(int lo, int hi) {
    int v;
    require(bool(std::cin >> v) && lo <= v && v <= hi);
    return v;
}

I up(I a, I b) {
    return (a + b - 1) / b;
}

struct Parent {
    int weight, pos;
    const Scores* score;
    std::vector<int> hull;
};

// Each score vector has already been replaced by its running maximum.
// The free offset in bin i ends at j=i+1. The common upward budget
// from j is G-i. Each unit spent follows the best remaining slope.
Scores advance(std::vector<Parent>& parents, int k, int G) {
    if (parents.empty()) return Scores(G);
    I total = 0;
    int count = 0, top = 0;
    for (auto& p : parents) {
        const Scores& y = *p.score;
        require(int(y.size()) == G);
        count += p.weight;
        total += p.weight * y.back();
        int end = std::lower_bound(y.begin(), y.end(), y.back()) - y.begin();
        top = std::max(top, end);
    }
    require(count == k && k > 0);
    Scores out(G, up(total, k));
    if (top < 2) return out;
    for (auto& p : parents) {
        p.hull.reserve(top);
        p.hull.push_back(top);
    }
    for (int j = top - 1; j >= 1; --j) {
        I base = 0;
        for (auto& p : parents) {
            auto& h = p.hull;
            const Scores& y = *p.score;
            while (h.size() > 1) {
                int a = h[h.size() - 2], b = h.back();
                if ((y[a] - y[b]) * (b - j) < (y[b] - y[j]) * (a - b)) break;
                h.pop_back();
            }
            p.pos = int(h.size());
            h.push_back(j);
            base += p.weight * y[j];
        }
        int budget = G - j + 1;
        while (budget) {
            Parent* best = nullptr;
            int width = 1;
            I gain = 0;
            for (auto& p : parents) {
                if (p.pos == 0) continue;
                int a = p.hull[p.pos], b = p.hull[p.pos - 1];
                I dy = (*p.score)[b] - (*p.score)[a];
                if (dy * width > gain * (b - a)) {
                    gain = dy;
                    width = b - a;
                    best = &p;
                }
            }
            if (!best) break;
            int used = std::min(budget, width * best->weight);
            base += up(gain * used, width);
            --best->pos;
            budget -= used;
        }
        out[j - 1] = up(base, k);
    }
    return out;
}

struct Problem {
    int n, G, start, labels, groups;
    std::array<Scores, 25> values;
    I choose[25][25]{};
    I fee[25][25]{};

    Problem() {
        n = number(1, 24);
        G = number(2, 4096);
        labels = number(2, 4);
        groups = 1 << (labels - 1);
        start = n + 1;
        for (int k = 0; k <= n; ++k) {
            choose[k][0] = choose[k][k] = 1;
            for (int j = 1; j < k; ++j)
                choose[k][j] = choose[k - 1][j - 1] + choose[k - 1][j];
            for (int i = 0; i < G; ++i) {
                int v = number(0, unit / 5);
                values[k].push_back(v);
                if (v) start = std::min(start, k);
            }
        }
        require(start <= n);
    }

    void solve() {
        Counts z{}, stride{};
        I cells = 1;
        for (int j = 0; j < groups; ++j) {
            z[j] = number(0, n);
            stride[j] = int(cells);
            cells *= z[j] + 1;
            require(cells <= 65536);
        }
        require(std::accumulate(z.begin(), z.end(), 0) == n);
        require(cells * G <= 32000000);
        for (int i = 0; i <= n; ++i)
            for (int j = i; j <= n; ++j)
                fee[i][j] = fee[j][i] = number(0, unit / 5);

        std::vector<Scores> previous(cells);
        std::array<std::vector<int>, 25> level;
        for (int at = 0; at < cells; ++at) {
            int k = 0;
            for (int j = 0; j < groups; ++j) k += (at / stride[j]) % (z[j] + 1);
            require(0 <= k && k <= n);
            level[k].push_back(at);
        }
        I paid = 0, mass = 0, active = 0;
        for (int k = 0; k <= n; ++k) {
            for (int at : level[k]) {
                I weight = 1;
                std::array<int, 4> rank{};
                rank[0] = k;
                std::vector<Parent> parents;
                parents.reserve(groups);
                for (int j = 0; j < groups; ++j) {
                    const int u = (at / stride[j]) % (z[j] + 1);
                    weight *= choose[z[j]][u];
                    for (int b = 1; b < labels; ++b)
                        rank[b] += (j & (1 << (b - 1))) ? z[j] - u : u;
                    if (u && k > start)
                        parents.push_back({u, 0, &previous[at - stride[j]], {}});
                }
                I amount = 0;
                for (int i = 0; i < labels; ++i)
                    for (int j = i + 1; j < labels; ++j)
                        amount = std::max(amount, fee[rank[i]][rank[j]]);
                paid += amount * weight;
                mass += weight;
                if (k < start) continue;
                ++active;
                Scores score = advance(parents, k, G);
                I best = 0;
                for (int i = 0; i < G; ++i) {
                    I v = score[i] + choose[n][k] * std::max<I>(0, values[k][i] - amount);
                    score[i] = best = std::max(v, best);
                }
                require(best <= (I(1) << n) * (unit / 5));
                previous[at] = std::move(score);
            }
            if (k) for (int at : level[k - 1]) Scores().swap(previous[at]);
        }
        require(mass == (I(1) << n));
        std::cout << previous.back().back() << " " << paid << " " << active << "\n";
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    Problem problem;
    int cases = number(1, 100000);
    while (cases--) problem.solve();
    std::cin >> std::ws;
    require(std::cin.eof());
    return 0;
}
