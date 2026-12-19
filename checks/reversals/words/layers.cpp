// Exact word coefficients for the three true cut vectors. All prices are in
// 10^-5 and all mixture weights in 10^-3. Each histogram counts <= 5^11
// words. Per-letter weighted fees are bounded in magnitude by 1000 * 50000,
// so use int64_t for totals multiplied by histogram counts.
// Direct sums require three distinct cuts. Directional minima permit
// repeats, in particular a competitor equal to either cut of the pair.
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <set>
#include <string>
#include <utility>
#include <vector>
namespace {
using namespace std;
static_assert(numeric_limits<int>::digits >= 31);
using I = int64_t;
using Axis = array<int, 5>;
constexpr int side = 8;
using Tensor = array<int, side * side * side>;
int pos(int a, int b, int c) { return (a * side + b) * side + c; }
int bit(int s, int i) { return s >> i & 1; }
int changed(const Axis& a, int i, int j) {
    int d = 0;
    for (int s : a)
        d += bit(s, i) && !bit(s, j);
    return d;
}
vector<Axis> axes(bool omit) {
    // Encode the observed three high-side bits plus a flag for omission.
    // Fix the first two names low in row zero by permuting the five letters.
    set<Axis> result;
    for (int x = 0; x < 32; x++)
        if (__builtin_popcount(x) == 3)
            for (int y = 0; y < 32; y++)
                if (__builtin_popcount(y) == 3)
                    for (int h = omit ? 0 : -1; h < (omit ? 5 : 0); h++) {
                        if (omit && !bit(y, h)) continue;
                        Axis a;
                        for (int i = 0; i < 5; i++)
                            a[i] = (i >= 2) + 2 * bit(x, i) + 4 * bit(y, i) + 8 * (i == h);
                        sort(a.begin(), a.end());
                        result.insert(a);
                    }
    vector<Axis> sorted(result.begin(), result.end());
    sort(sorted.begin(), sorted.end(), [](const Axis& a, const Axis& b) {
        return make_pair(changed(a, 0, 1) + changed(a, 1, 2) + changed(a, 2, 0), a) <
               make_pair(changed(b, 0, 1) + changed(b, 1, 2) + changed(b, 2, 0), b);
    });
    return sorted;
}
struct Form {
    string tag;
    int scale[3], rate[3];
    int gross[64]{};
    I best = 0;
};
struct Last {
    int d, distinct;
    vector<pair<int, int>> direction;
    vector<vector<pair<int, int>>> payment;
};
struct Counts {
    int n, k, price, small, deep;
    int weight[3];
    vector<Axis> common = axes(false);
    vector<Form> forms[2];
    vector<Last> finish[2];
    I visited[2] = {};
    int minima[2][12][12];
    int distinctness(const Axis& a) const {
        return (changed(a, 0, 1) != 0) + 2 * (changed(a, 1, 2) != 0) + 4 * (changed(a, 2, 0) != 0);
    }
    explicit Counts(int length)
        : n(length), k((length + 1) / 2), price(n == 9 ? 3562 : 3666), small(n == 9 ? 4548 : 6675),
          deep(n == 9 ? 46000 : 50000),
          weight{n == 9 ? 488 : 455, n == 9 ? 349 : 313, n == 9 ? 163 : 232} {
        assert(n == 9 || n == 11);
        assert(weight[0] >= weight[1] && weight[1] >= weight[2]);
        assert(weight[0] + weight[1] + weight[2] == 1000);
        assert(weight[2] * deep > (1000 - weight[2]) * price);
        for (int b : {0, 1}) {
            for (auto& row : minima[b])
                for (int& val : row)
                    val = 50000000;
            // With a B mask, place its ignored site last and its cut third.
            // z is its original slot. Enumerate all A/M choices for full cuts.
            for (int z = b ? 0 : 2; z <= 2; z++)
                for (int mask = 0; mask < (n == 9 ? 1 : (b ? 4 : 8)); mask++) {
                    Form f;
                    int u = 0;
                    string name = "AAA";
                    for (int j = 0; j < 3; j++) {
                        if (u == z) ++u;
                        int index = j == 2 ? z : u++;
                        f.scale[j] = weight[index];
                        f.rate[j] = (j == 2 && b) || bit(mask, j) ? (n == 9 ? 3562 : 2000) : price;
                        if (j == 2 && b)
                            name[index] = 'B';
                        else if (bit(mask, j))
                            name[index] = 'M';
                    }
                    // Upper bound before the last site, dropping all credits.
                    // In a full cut the high count must finish at k, using
                    // either three high letters or two low letters. B needs
                    // exactly k already and admits four letters.
                    for (int j = 0; j < 64; j++)
                        for (int t = 0; t < 3; t++) {
                            int r = (j >> (4 - 2 * t)) & 3;
                            int c = t == 2 && b ? (r == 2 ? 4 : 0) : (r == 1 ? 3 : r == 2 ? 2 : 0);
                            f.gross[j] += c * f.scale[t] * f.rate[t];
                        }
                    f.tag = name;
                    forms[b].push_back(f);
                }
            for (Axis a : axes(b)) {
                Last l{changed(a, 0, 1), distinctness(a), {}, {}};
                l.payment.resize(forms[b].size());
                // The penultimate exponents are k-2,k-1,k,>k. Lower terms
                // cannot contribute to either requested coefficient.
                for (int j = 0; j < 64; j++) {
                    int r[3] = {j / 16 - 2, j / 4 % 4 - 2, j % 4 - 2};
                    vector<int> total(forms[b].size(), 0);
                    int dir = 0;
                    for (int s : a) {
                        int h[3] = {r[0] + bit(s, 0), r[1] + bit(s, 1), r[2] + bit(s, 2)};
                        // B earns the positive fee by the count BEFORE
                        // this site. Credits always use the full true h.
                        bool last = b ? (r[2] == 0 && !(s & 8)) : (h[2] == 0);
                        dir += (h[0] == 0 && h[1] >= 0 && last);
                        for (size_t m = 0; m < total.size(); m++) {
                            Form& f = forms[b][m];
                            int fee = 0;
                            for (int t = 0; t < 3; t++) {
                                int unit = 0;
                                if (h[t] < -1)
                                    unit = -deep;
                                else if (h[t] < 0)
                                    unit = -small;
                                else if (t == 2 ? last : h[t] == 0)
                                    unit = f.rate[t];
                                fee += f.scale[t] * unit;
                            }
                            total[m] += max(0, fee);
                        }
                    }
                    if (dir) l.direction.emplace_back(j, dir);
                    for (size_t m = 0; m < total.size(); m++)
                        if (total[m]) l.payment[m].emplace_back(j, total[m]);
                }
                finish[b].push_back(l);
            }
        }
        assert(common.size() == 15 && finish[1].size() == 34);
    }
    void compare(const Tensor& freq, int first, int ones, int twos, int diff) {
        int h[64];
        for (int t = 0; t < 64; t++)
            h[t] = freq[pos(k - 2 + t / 16, k - 2 + t / 4 % 4, k - 2 + t % 4)];
        for (int b : {0, 1}) {
            vector<int> viable;
            for (size_t m = 0; m < forms[b].size(); m++) {
                Form& f = forms[b][m];
                // Skip only if even the gross upper bound cannot improve.
                I gross = 0;
                for (int j = 0; j < 64; j++)
                    gross += I(h[j]) * f.gross[j];
                if (gross > f.best) viable.push_back(m);
            }
            for (size_t a = b ? 0 : first; a < finish[b].size(); a++) {
                const Last& l = finish[b][a];
                visited[b]++;
                int x = ones + (l.d == 1), y = twos + (l.d == 2), cnt = 0;
                for (auto [t, v] : l.direction)
                    cnt += h[t] * v;
                minima[b][x][y] = min(cnt, minima[b][x][y]);
                if ((diff | l.distinct) != 7) continue;
                for (int m : viable) {
                    I sum = 0;
                    for (auto [t, v] : l.payment[m])
                        sum += I(h[t]) * v;
                    forms[b][m].best = max(forms[b][m].best, sum);
                }
            }
        }
    }
    void extend(const Tensor& freq, int d, int first, int ones, int twos, int diff) {
        if (d == n - 1) return compare(freq, first, ones, twos, diff);
        // A coordinate unable to reach k-1 incurs the deep credit,
        // which kills even the two other fees. Saturate at k+1.
        const int lo = max(0, d - (n - k + 1)), hi = min(k + 1, d);
        for (int i = first; i < int(common.size()); i++) {
            const Axis& a = common[i];
            Tensor dest{};
            for (int x = lo; x <= hi; x++)
                for (int y = lo; y <= hi; y++)
                    for (int z = lo; z <= hi; z++) {
                        int v = freq[pos(x, y, z)];
                        if (!v) continue;
                        for (int s : a)
                            dest[pos(x + (bit(s, 0) && x <= k), y + (bit(s, 1) && y <= k),
                                     z + (bit(s, 2) && z <= k))] += v;
                    }
            int delta = changed(a, 0, 1);
            extend(dest, d + 1, i, ones + (delta == 1), twos + (delta == 2),
                   diff | distinctness(a));
        }
    }
    void run() {
        Tensor freq{};
        freq[0] = 1;
        extend(freq, 0, 0, 0, 0, 0);
        assert(visited[0] == (n == 9 ? 817190 : 4457400));
        assert(visited[1] == (n == 9 ? 10872180 : 66682704));
        cout << "rates " << n << " " << price << " " << (n == 9 ? 3562 : 2000) << " " << small
             << " " << deep;
        for (int w : weight)
            cout << " " << w;
        cout << "\n";
        cout << "placements " << n << " " << visited[0] << " " << visited[1] << "\n";
        for (int b : {0, 1})
            for (const Form& f : forms[b])
                cout << "direct " << n << " " << f.tag << " " << f.best << "\n";
        for (int i = 0; i <= n; i++)
            for (int j = 0; j <= n - i; j++) {
                assert(minima[0][i][j] < 50000000 && minima[1][i][j] < 50000000);
                cout << "direction " << n << " " << i << " " << j << " " << minima[0][i][j] << " "
                     << minima[1][i][j] << "\n";
            }
    }
};
} // namespace

int main(int argc, char**) {
    if (argc != 1) return 2;
    for (int n : {9, 11})
        Counts(n).run();
}
