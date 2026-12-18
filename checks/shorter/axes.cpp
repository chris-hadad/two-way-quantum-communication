// Four balanced centers. The one-price transition is inherited from linear_prices.cpp.
// Histogram mode counts low maxima. Chain mode accepts symmetric and explicit fees.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <tuple>
#include <utility>
#include <vector>

using I = std::int64_t;
using Row = std::vector<I>;
using Counts = std::array<int, 8>;
constexpr I unit = 100000000;
constexpr int N = 21;
int n, low;

constexpr I limit = (I(1) << N) * (unit / 5);
static_assert(1024 * (N + 1) * limit < INT64_MAX);

void check(bool ok) {
    if (!ok) {
        std::cerr << "Invalid input or transition\n";
        std::exit(2);
    }
}

int number(int low, int high) {
    int value;
    check(bool(std::cin >> value) && low <= value && value <= high);
    return value;
}

I up(I a, I b) {
    return (a + b - 1) / b;
}

struct Curve {
    Row y;  // Nondecreasing. Store only the first knot of the final plateau.
    std::vector<int> next;

    explicit Curve(Row v) : y(std::move(v)), next(y.size()) {
        int last = int(y.size()) - 1;
        next[last] = last;
        for (int i = last - 1; i >= 0; --i) {
            int j = i + 1;
            while (j < last) {
                int h = next[j];
                if ((y[j] - y[i]) * (h - j) > (y[h] - y[j]) * (j - i)) break;
                j = h;
            }
            next[i] = j;  // First edge of the upper concave hull on this suffix.
        }
    }
};

struct Parent {
    int prev, count;
    bool operator<(const Parent& b) const {
        return std::tie(prev, count) < std::tie(b.prev, b.count);
    }
};

struct Group {
    const Curve* previous;
    int count;
    int point;
};

// Start every class at the right knot j. Find a common price p/q and
// retain one maximizing knot per class. A price also valid on the left
// suffices, even if it gives a more generous bound there.
Row step(const std::vector<Parent>& key, const std::vector<Curve>& old, int k, int G) {
    Row reply(G + 1);
    if (key.empty()) return reply;
    Group part[8];
    int r = 0, total = 0, top = 0;
    I full = 0;
    for (const auto& x : key) {
        const Curve& curve = old[x.prev];
        total += x.count;
        part[r++] = {&curve, x.count, 0};
        top = std::max(top, int(curve.y.size()) - 1);
        full += x.count * curve.y.back();
    }
    check(total == k);
    if (!top) return Row(G + 1, up(full, k));
    std::fill(reply.begin() + top, reply.end(), up(full, k));
    if (top < G) {
        reply[top - 1] = up(full, k);  // Price zero on the entire last plateau.
    } else {
        // At G there is no budget. Use the largest last slope on [G-1,G].
        I p = 0, base = 0;
        for (int h = 0; h < r; ++h) {
            const Row& y = part[h].previous->y;
            if (int(y.size()) > G) p = std::max(p, y[G] - y[G - 1]);
            base += part[h].count * (int(y.size()) <= G ? y.back() : y[G - 1]);
        }
        reply[G - 1] = up(p + base, k);
    }
    for (int j = top - 1; j >= 1; --j) {
        for (int h = 0; h < r; ++h)
            part[h].point = std::min(j, int(part[h].previous->y.size()) - 1);
        int budget = G - j, q = 1;
        I p = 0;
        while (budget) {
            p = 0;
            q = 1;
            int chosen = -1, to = 0;
            for (int h = 0; h < r; ++h) {
                const auto& g = part[h];
                const auto& v = *g.previous;
                int a = g.point, b = v.next[a];
                if ((v.y[b] - v.y[a]) * q > p * (b - a)) {
                    chosen = h;
                    to = b;
                    p = v.y[b] - v.y[a];
                    q = b - a;
                }
            }
            if (chosen < 0) break;
            int cost = q * part[chosen].count;
            if (cost >= budget) break;
            budget -= cost;
            part[chosen].point = to;
        }
        I right = p * (G - j), left = p * (G - j + 1);
        for (int h = 0; h < r; ++h) {
            const auto& g = part[h];
            const Row& y = g.previous->y;
            I best = y[g.point] * q - p * std::max(0, g.point - j);
            check(best >= 0);
            right += g.count * best;
            left += g.count * std::max(y[std::min(j - 1, int(y.size()) - 1)] * q, best - p);
        }
        I den = I(k) * q;
        reply[j] = std::max(reply[j], up(right, den));
        reply[j - 1] = up(left, den);
    }
    return reply;
}

I choose[N + 1][N + 1]{}, prefix[N + 1][N + 1]{};

struct Histogram {
    Counts z{}, order{};
    int groups = 0;
    I mass[N + 1]{};
    int count = 0;

    // Sum the largest block directly with prefix binomial counts.
    void step(int pos, std::array<int, 4> rank, I probability) {
        if (pos < groups) {
            int h = order[pos], size = z[h];
            for (int j = 0; j <= size; ++j) {
                auto next = rank;
                for (int k = 0; k < 4; ++k)
                    next[k] += (2 * h >> k) & 1 ? size - j : j;
                step(pos + 1, next, probability * choose[size][j]);
            }
            return;
        }
        ++count;
        int h = order[0], size = z[h];
        int a = 0, b = -N;
        for (int i = 0; i < 4; ++i) {
            if ((2 * h >> i) & 1) b = std::max(b, rank[i]);
            else a = std::max(a, rank[i]);
        }
        for (int k = std::max(a, b); k <= n / 2 + 2; ++k) {
            int first = std::max(0, size + b - k), last = std::min(size, k - a);
            if (first <= last)
                mass[k] += probability * (prefix[size][last] - (first ? prefix[size][first - 1] : 0));
        }
    }

    void solve() {
        int length = 0;
        for (int h = 0; h < 8; ++h) {
            z[h] = number(0, n);
            if (z[h]) order[groups++] = h;
            length += z[h];
        }
        check(length == n);
        std::sort(order.begin(), order.begin() + groups, [&](int i, int j) { return z[i] > z[j]; });
        step(1, {}, 1);
        std::cout << count;
        for (int k = 0; k <= n / 2 + 2; ++k)
            std::cout << " " << (mass[k] - (k ? mass[k - 1] : 0));
        std::cout << "\n";
    }
};

struct Input {
    int G, first = n + 1;
    std::array<Row, N + 1> heights;

    std::vector<std::array<I, 2401>> profiles;

    Input() {
        G = number(2, 1024);
        for (int k = 0; k <= n; ++k) {
            for (int x = 0; x <= G; ++x) {
                int a = number(0, unit / 5);
                heights[k].push_back(a);
                if (a) first = std::min(first, k);
            }
        }
        check(first <= n);
        profiles.resize(number(0, 128));
        for (auto& table : profiles)
            for (int i = 0; i < 7; ++i)
                for (int j = i; j < 7; ++j)
                    for (int k = j; k < 7; ++k)
                        for (int l = k; l < 7; ++l)
                            table[((i * 7 + j) * 7 + k) * 7 + l] = number(0, unit / 5);
    }
    void solve() {
        constexpr int labels = 4, count = 8;
        Counts z{}, stride{};
        int len = 1, ns = 0;
        for (int h = 0; h < count; ++h) {
            z[h] = number(0, n);
            stride[h] = len;
            len *= z[h] + 1;
            check(len <= 65536);
            ns += z[h];
        }
        check(ns == n);
        int price = number(-1, int(profiles.size()) - 1);
        std::array<std::vector<int>, N + 1> levels;
        std::vector<I> charges(len);
        std::vector<Counts> digits(len);
        I total = 0, mass = 0;
        for (int j = 0; j < len; ++j) {
            I weight = 1;
            int rank[4]{};
            for (int h = 0; h < count; ++h) {
                int u = j / stride[h] % (z[h] + 1);
                digits[j][h] = u;
                rank[0] += u;
                weight *= choose[z[h]][u];
                for (int a = 1; a < labels; ++a)
                    rank[a] += (h & (1 << (a - 1))) ? z[h] - u : u;
            }
            int root = rank[0];
            I w = 0;
            if (price < 0) {
                w = number(0, unit / 5);  // Explicit fee for this count vector.
            } else {
                // Only the fee is symmetric. The chain uses the original first center.
                std::sort(rank, rank + 4);
                int code = 0;
                for (int r : rank) code = code * 7 + std::clamp(r - low + 1, 0, 6);
                w = profiles[price][code];
            }
            charges[j] = w;
            total += w * weight;
            mass += weight;
            levels[root].push_back(j);
        }
        check(mass == (1 << n));
        std::vector<Curve> prev;
        std::vector<int> which(len, -1);
        int cells = 0, rows = 0;
        for (int k = first; k <= n; ++k) {
            std::map<std::pair<std::vector<Parent>, I>, int> memo;
            std::vector<Curve> fresh;
            fresh.reserve(levels[k].size());
            for (int j : levels[k]) {
                std::vector<Parent> group;
                for (int h = 0; k > first && h < count; ++h) {
                    if (!digits[j][h]) continue;
                    int idx = which[j - stride[h]];
                    check(0 <= idx && idx < int(prev.size()));
                    auto i = std::find_if(group.begin(), group.end(),
                                          [idx](Parent x) { return x.prev == idx; });
                    if (i != group.end()) i->count += digits[j][h];
                    else group.push_back({idx, digits[j][h]});
                }
                std::sort(group.begin(), group.end());
                ++cells;
                auto found = memo.emplace(std::make_pair(group, charges[j]), int(fresh.size()));
                which[j] = found.first->second;
                if (!found.second) continue;
                Row out = step(group, prev, k, G);
                I best = 0;
                for (int x = 0; x <= G; ++x) {
                    best = std::max(best, out[x] + choose[n][k] * std::max<I>(0, heights[k][x] - charges[j]));
                    out[x] = best;
                }
                check(best <= limit);
                while (out.size() > 1 && out.back() == out[out.size() - 2]) out.pop_back();
                fresh.emplace_back(std::move(out));
                ++rows;
            }
            prev = std::move(fresh);
        }
        check(prev.size() == 1);
        std::cout << prev.front().y.back() << " " << total << " " << cells << " " << rows << "\n";
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    n = number(3, N);
    low = number(0, n);
    for (int k = 0; k <= n; ++k) {
        choose[k][0] = choose[k][k] = 1;
        for (int j = 1; j < k; ++j)
            choose[k][j] = choose[k - 1][j - 1] + choose[k - 1][j];
        for (int j = 0; j <= k; ++j)
            prefix[k][j] = choose[k][j] + (j ? prefix[k][j - 1] : 0);
    }
    if (low == 0) {
        int jobs = number(1, 100000);
        while (jobs--) Histogram().solve();
    } else {
        Input input;
        int jobs = number(1, 100000);
        while (jobs--) input.solve();
    }
    std::cin >> std::ws;
    check(std::cin.eof());
}
