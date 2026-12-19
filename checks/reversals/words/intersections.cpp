// Pair and triple intersections of positive sets, without signed credits.
// Output columns are n, pattern index, placements, min(P-T), min(P-2T),
// and the minimum first-pair intersection. P sums all three pair counts.
#ifdef NDEBUG
#error "Enable assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

namespace {
using namespace std;
using Site = array<array<int, 3>, 5>;
using Five = array<int, 5>;
vector<Site> choices[8];

// Set bit i when set i ignores the site and excludes one name there.
// Fix the first cut by relabelling names. Sort columns to remove duplicates.
Five side(int ignored) { return ignored ? Five{-1, 0, 0, 0, 0} : Five{0, 0, 1, 1, 1}; }
void setup() {
    for (int m = 0; m < 8; ++m) {
        Five f = side(m & 1), g = side(m & 2), h = side(m & 4);
        set<Site> all;
        do {
            do {
                Site t{};
                for (int j = 0; j < 5; ++j)
                    t[j] = {f[j], g[j], h[j]};
                sort(t.begin(), t.end());
                all.insert(t);
            } while (next_permutation(h.begin(), h.end()));
        } while (next_permutation(g.begin(), g.end()));
        choices[m].assign(all.begin(), all.end());
    }
    assert(choices[0].size() == 15);
}

// A coefficient counts at most 5^11 words, including intermediate partial
// convolutions (all summands are nonnegative). P is at most three times that.
// Retain exponents through six, the larger of the two ranks.
struct Counts {
    uint32_t triples[7][7][7];
    uint32_t pairs[3][7][7];
};
Counts append(const Counts& p, const Site& s) {
    Counts out{};
    for (auto row : s) {
        auto [a, b, c] = row;
        if (min({a, b, c}) >= 0)
            for (int i = a; i <= 6; ++i)
                for (int j = b; j <= 6; ++j)
                    for (int k = c; k <= 6; ++k)
                        out.triples[i][j][k] += p.triples[i - a][j - b][k - c];
        // For a pair, restrictions on the third set do not apply.
        for (int k = 0; k < 3; ++k) {
            int x = row[k], y = row[(k + 1) % 3];
            if (x < 0 || y < 0) continue;
            for (int i = x; i <= 6; ++i)
                for (int j = y; j <= 6; ++j)
                    out.pairs[k][i][j] += p.pairs[k][i - x][j - y];
        }
    }
    return out;
}

// At most three sites are special. Pair their coefficients at exponents
// j = 0,...,3 with the ordinary sites' coefficients at rank-j in each index.
struct Slice {
    uint32_t triples[64];
    uint32_t pairs[3][16];
};
Slice compact(const Counts& p, int rank) {
    Slice s{};
    auto j = [rank](int k) { return rank ? rank - k : k; };
    for (int x = 0; x < 4; ++x)
        for (int y = 0; y < 4; ++y) {
            for (int z = 0; z < 4; ++z)
                s.triples[16 * x + 4 * y + z] = p.triples[j(x)][j(y)][j(z)];
            for (int z = 0; z < 3; ++z)
                s.pairs[z][4 * x + y] = p.pairs[z][j(x)][j(y)];
        }
    return s;
}
void specials(const Counts& r, const vector<int>& pattern, size_t i, vector<Slice>& out) {
    if (i == pattern.size()) {
        out.push_back(compact(r, 0));
        return;
    }
    for (const auto& s : choices[pattern[i]])
        specials(append(r, s), pattern, i + 1, out);
}
struct Test {
    vector<Slice> part;
    int omitted;
    int64_t visited = 0;
    array<uint32_t, 3> low;
    Test(const Counts& root, const vector<int>& pattern) : omitted(int(pattern.size())) {
        specials(root, pattern, 0, part);
        low.fill(1000000000);
    }
    void add(const Slice& rest) {
        visited += static_cast<int64_t>(part.size());
        for (const auto& t : part) {
            uint32_t T = 0;
            for (int j = 0; j < 64; ++j)
                T += rest.triples[j] * t.triples[j];
            uint32_t x[3]{};
            for (int i = 0; i < 3; ++i)
                for (int j = 0; j < 16; ++j)
                    x[i] += rest.pairs[i][j] * t.pairs[i][j];
            uint32_t P = x[0] + x[1] + x[2];
            assert(P >= 3 * T && P <= 3 * 48828125);
            low[0] = min(low[0], P - T);
            low[1] = min(low[1], P - 2 * T);
            low[2] = min(low[2], x[0]);
        }
    }
};
void visit(vector<Test>& tests, int rank, int left, size_t start, const Counts& p) {
    if (left <= 3) {
        Slice rest = compact(p, rank);
        for (auto& t : tests)
            if (t.omitted == left) t.add(rest);
    }
    if (left)
        for (size_t i = start; i < choices[0].size(); ++i)
            visit(tests, rank, left - 1, i, append(p, choices[0][i]));
}
void run(int n) {
    // AAA, BAA, BBA (coincident or separate), BBB (three partitions).
    const vector<vector<int>> patterns = {{}, {1}, {3}, {1, 2}, {7}, {3, 4}, {1, 2, 4}};
    Counts root{};
    root.triples[0][0][0] = 1;
    for (auto& r : root.pairs)
        r[0][0] = 1;
    vector<Test> tests;
    for (const auto& p : patterns)
        tests.emplace_back(root, p);
    visit(tests, (n + 1) / 2, n, 0, root);
    for (size_t i = 0; i < tests.size(); ++i) {
        const auto& t = tests[i];
        cout << n << ' ' << i << ' ' << t.visited;
        for (auto x : t.low)
            cout << ' ' << x;
        cout << '\n';
    }
}
} // namespace

int main(int argc, char**) {
    if (argc != 1) return 2;
    setup();
    for (int n : {9, 11})
        run(n);
}
