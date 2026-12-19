// Seven saved blocks and any finite first report. Construct the covering tree.
// P varies the mass coefficient by name. Q can test an opposite loss.
// The ordinary half calculation extends the six-block test in Appendix R.
// Use the driver to compile with assertions and signed overflow trapping.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I = long long;
using Wide = __int128;
constexpr I S = 100000000;
constexpr int DEPTH = 45;
constexpr I DEN = 60LL << DEPTH;
using V = array<I, 5>;
using Vertices = array<V, 5>;
using Form = array<V, 2>;

constexpr int J = 4;
long long cells, leaves, slabs, trials, sides;
int deepest, cap = 150000;
template <class T> I down(T value, T divisor) {
    assert(divisor > 0);
    auto x = value / divisor - (value % divisor < 0);
    assert(x >= -200000000000000000LL && x <= 200000000000000000LL);
    return I(x);
}
template <class T> I up(T value, T divisor) {
    return -down(-value, divisor);
}
I mul(I a, I b) {
    return down(a * b, S);
}
I mulup(I a, I b) {
    return up(a * b, S);
}
I divlo(I a, I b) {
    return down(a * S, b);
}
I divhi(I a, I b) {
    return up(a * S, b);
}

// Fixed-point bounds for exp(x). One table interval has width 1/10000.
constexpr I U = 100000000000000LL;
constexpr int O = 240000, END = 32000;
I lo_exp[O + END + 1], hi_exp[O + END + 1];
void tabulate() {
    lo_exp[O] = hi_exp[O] = U;
    for (int k : {-1, 1}) {
        I low = U + k * 10000000000LL + 500000 + k * 16 + (k < 0 ? -1 : 0);
        I high = low + 1;
        for (int j = O + k; j >= 0 && j <= O + END; j += k) {
            lo_exp[j] = down(Wide(lo_exp[j - k]) * low, Wide(U));
            hi_exp[j] = up(Wide(hi_exp[j - k]) * high, Wide(U));
        }
    }
}
I expup(I x) {
    x = max(x, -24 * S);
    assert(x <= 3 * S);
    I i = down(x, 10000LL), j = x - 10000 * i;
    return mulup(up(hi_exp[i + O], U / S), S + j + 1);
}
I explo(I x) {
    if (x < -24 * S)
        return 0;
    assert(x <= 3 * S);
    I i = down(x, 10000LL), j = x - 10000 * i;
    return mul(down(lo_exp[i + O], U / S), S + j);
}
I logdown(I x) {
    I l = -2 * S, r = 3 * S;
    assert(expup(l) <= x);
    while (l + 1 < r) {
        I m = (l + r) / 2;
        if (expup(m) <= x)
            l = m;
        else
            r = m;
    }
    return l;
}
I integer_sqrt(I n) {
    I l = 0, r = S + 1;
    while (l + 1 < r) {
        I m = (l + r) / 2;
        if (m * m <= n)
            l = m;
        else
            r = m;
    }
    return l;
}

constexpr I FEE = 548500, QLO = -4600000, QHI = 2250000, C = 313000;
constexpr I SIG = 1142000, MAXW = 6400000, ZLO = 97110000, RHO = 96440000, SCALE = 84000000;
bool fixed_p = false;
I floor_cost(I h) {
    I cap = fixed_p ? 89200000 : RHO;
    I bound = SCALE - divhi(cap - (S - SCALE), ZLO) + mul(h, 800000) - 194000;
    // With p=-U, coefficient (2-h) on ordinary letters and 2 on marked.
    if (!fixed_p && h > 2 * S)
        bound += mul(h - 2 * S, SIG - 800000);
    return bound;
}
struct Price {
    int n;
    I slope, w, offset;
    bool pair;
};
vector<Price> prices;
string tree;
int shift = 0;
I q(int i) {
    return shift >> i & 1 ? QHI : QLO;
}
void add_price(int n, I p, I w = 0, bool pair = false) {
    assert(0 <= w && w <= MAXW && p % 2 == 0);
    if (pair)
        assert(!w && (p == -SIG || (-800000 <= p && p <= 1100000)));
    else
        assert(p >= 0 && p <= 3500000);
    I off = -FEE - 5 * p / 2 + mul(w, 38350000);
    if (p == -SIG)
        off = -FEE + 1106000 / 2;
    else
        off -= (SIG - 1023000) / 2;
    prices.push_back({n, p, w, off, pair});
}
void setup() {
    add_price(2, -SIG, 0, true);
    add_price(3, 3100000);
    add_price(3, 3500000);
    add_price(3, 1100000, 0, true);
    for (I p = 3360000; p >= 2900000; p -= 20000)
        for (I base : {1300000LL, 1350000LL, 1400000LL})
            add_price(4, p, min(MAXW, base + mul(p, 148000000)));
    add_price(3, 0, 0, true);
    add_price(3, 600000, 0, true);
    add_price(3, -600000, 0, true);
    for (auto [p, w] : vector<pair<int, int>>{
             {3380, 6370}, {3300, 6260}, {3150, 6070}, {2860, 5720}, {2650, 5530}, {2430, 5310},
             {2220, 5100}, {2200, 4940}, {3270, 6210}, {3360, 6360}, {3340, 6320}, {3400, 6400},
             {3040, 5930}, {2900, 5820}, {2250, 5070}, {2310, 5240}, {2400, 5070}, {2500, 5430},
             {2600, 5750}, {2700, 5860}, {1830, 4510}, {2000, 4850}, {2200, 5290}, {2410, 5530},
             {2500, 5660}, {2700, 5780}, {2920, 5920}, {2353, 5050}, {2360, 5050}, {2320, 5040},
             {2300, 5000}, {2260, 5050}, {2380, 5120}, {2450, 5020}, {2500, 5000}, {2550, 5000},
             {2600, 5000}, {2700, 5000}, {2700, 5250}, {2850, 5210}, {3050, 5100}, {3200, 5000},
             {3350, 5210}, {3500, 5600}, {3500, 4900}, {3400, 4500}}) {
        add_price(4, p * 1000LL, w * 1000LL);
    }
}
struct Simplex {
    Vertices low, high;
    V l{}, u{}, mean{};
    V center{};
    Simplex(const Vertices &t) {
        l.fill(S);
        for (int v = 0; v < 5; v++) {
            I sum = 0;
            for (int i = 0; i < 5; i++) {
                I x = t[v][i];
                assert(x >= 0 && (i == 0 || x <= t[v][i - 1]));
                sum += x;
                low[v][i] = down(Wide(x) * S, Wide(DEN));
                high[v][i] = up(Wide(x) * S, Wide(DEN));
                l[i] = min(l[i], low[v][i]);
                u[i] = max(u[i], high[v][i]);
                center[i] += x;
            }
            assert(sum == DEN);
        }
        for (int i = 0; i < 5; i++)
            mean[i] = down(Wide(center[i]) * S, Wide(5) * DEN);
    }
};
struct Slab {
    I l, h;
};
int count1(int a) {
    return __builtin_popcount(a);
}
int first(int a) {
    assert(a);
    return __builtin_ctz(a);
}
I beta_lower(const Simplex &d, int v, int i, I t) {
    return mul(t >= 0 ? d.low[v][i] : d.high[v][i], t);
}

// Bound the log-sum root from below and above and pick a trial tangent point.
// Alpha is already rounded up. Shift is charged only at J, zero elsewhere.
struct Roots {
    I low, high, guess;
};
Roots bracket(const Simplex &d, Slab s, int mask, const V &alpha, I cmin, I cmax) {
    I end[3];
    for (int k = 0; k < 3; k++) {
        const V &u = k == 0 ? d.l : k == 1 ? d.u : d.mean;
        I c = k == 1 ? cmin : cmax, h = k == 0 ? s.h : k == 1 ? s.l : (s.l + s.h) / 2;
        I a = max(0LL, -c), b = 4 * S;
        // Direct check at 4 gives an initial upper bound.
        assert(c >= -S / 2 && h >= S / 2);
        assert(4 * expup(106000000 - 350000000) < S / 2);
        int steps = 16;
        for (int it = 0; it < steps; it++) {
            I x = (a + b) / 2, y = 0;
            for (int m = mask; m; m &= m - 1) {
                int i = first(m);
                if (u[i] == 0)
                    continue;
                I z = x + (i == J ? c : 0);
                assert(z >= 0);
                if (k == 1)
                    y += expup(alpha[i] - divlo(z, u[i]));
                else
                    y += explo(alpha[i] - divhi(z, u[i]));
            }
            if (y > h)
                a = x;
            else
                b = x;
        }
        end[k] = k == 0 ? a : k == 1 ? b : (a + b) / 2;
    }
    return {end[0], end[1], end[2]};
}

Form half(const Simplex &d, Slab s, int mask, const V &chi, I alt, bool second) {
    sides++;
    V alpha{}, B{}, base{}, simple{};
    I cmin = 0, cmax = 0, cm = 0;
    for (I c : chi) {
        cmin = min(cmin, c);
        cmax = max(cmax, c);
        cm += c;
    }
    cm /= 5;
    for (int m = mask; m; m &= m - 1) {
        int i = first(m);
        alpha[i] = S - divlo(q(i) + (second ? alt : 0), SCALE);
        assert(alpha[i] <= 106000000);
    }
    Form out;
    I mid = (s.l + s.h) / 2;
    if (count1(mask) == 1) {
        int i = first(mask);
        static I known[5200], key[5200];
        I ind = mid * 512 / S;
        assert(ind > 0 && ind < 5200);
        if (key[ind] != mid) {
            key[ind] = mid;
            known[ind] = logdown(mid);
        }
        I g = known[ind] + S - alpha[i];
        for (int k = 0; k < 2; k++) {
            I h = k ? s.h : s.l;
            for (int v = 0; v < 5; v++)
                out[k][v] = beta_lower(d, v, i, S - mid + mul(h, g)) + mul(h, chi[v]);
        }
        return out;
    }
    auto [kl, kh, center] = bracket(d, s, mask, alpha, cmin, cmax);
    I coeff = 0, jlow = 0, jhigh = 0;
    for (int m = mask; m; m &= m - 1) {
        int i = first(m);
        if (!d.u[i])
            continue;
        I a = alpha[i];
        I low = min(26 * S, max(0LL, divlo(kl + (i == J ? cmin : 0), d.u[i])));
        I high = d.l[i] ? divhi(kh + (i == J ? cmax : 0), d.l[i]) : 100 * S;
        if (low > 170000000) {
            base[i] = mulup(low, expup(a - low));
        } else {
            I x = clamp(divlo(center + (i == J ? cm : 0), max(1LL, d.mean[i])), S / 2,
                        148000000LL);
            if (x > S &&
                (high > 5 * S || mul(x, x) + mul(S - x, high) < mulup(high, expup(x - high))))
                x = S;
            base[i] = mulup(mulup(x, x), expup(a - x));
            B[i] = mulup(S - x, x > S ? explo(a - x) : expup(a - x));
            coeff += B[i];
        }
        if (i == J) {
            jlow = explo(a - high);
            jhigh = expup(a - low);
        }
        simple[i] = S - expup(a - S);
    }
    V av{}, mass{}, direct{};
    for (int v = 0; v < 5; v++) {
        for (int m = mask; m; m &= m - 1) {
            int i = first(m);
            mass[v] += d.low[v][i];
            direct[v] += beta_lower(d, v, i, simple[i]);
            av[v] += mulup(base[i], d.high[v][i]);
        }
        av[v] += mulup(chi[v], B[J] - (chi[v] < 0 ? jhigh : jlow));
    }
    // Three valid forms. Choose a single method for this entire half.
    I avg = 0;
    Form coarse, free_mass;
    for (int k = 0; k < 2; k++) {
        I h = k ? s.h : s.l;
        for (int v = 0; v < 5; v++) {
            coarse[k][v] = mass[v] - mulup(kh, h);
            free_mass[k][v] = direct[v] + mul(min(0LL, chi[v]), h);
            if (coeff >= s.l - 1000000) {
                out[k][v] = coarse[k][v];
                continue;
            }
            I val = av[v] * coeff < 0 ? up(Wide(av[v]) * (mid * mid - coeff * h),
                                           Wide(mid - coeff) * (mid - coeff))
                                      : up(av[v] * h, h - coeff);
            out[k][v] = mass[v] - max({val, 0LL, mulup(-chi[v], h)});
            avg += coarse[k][v] - out[k][v];
        }
    }
    if (avg > 0)
        out = coarse;
    I gain = 0, peak = 0;
    for (int k = 0; k < 2; k++)
        for (int v = 0; v < 5; v++) {
            I q = free_mass[k][v] - out[k][v];
            peak = max(peak, q);
            gain += q;
        }
    if (2 * peak + gain > 0 || (peak > 10 && gain > -200000))
        out = free_mass;
    return out;
}
// Both q endpoints have a common tangent slope per letter on a P half.
// The search for x uses the number of ratios still requiring tangents.
// All safety checks on x and all rounded slope comparisons are explicit.
Form simultaneous(const Simplex &d, Slab s, int mask) {
    sides++;
    Form out, free_mass, coarse;
    I mid = (s.l + s.h) / 2;
    if (count1(mask) == 1) {
        int i = first(mask);
        for (int n = 0; n < 2; n++)
            for (int v = 0; v < 5; v++) {
                I h = n ? s.h : s.l;
                static I known[5200]{}, key[5200]{};
                I ind = mid * 512 / S;
                assert(ind > 0 && ind < 5200);
                if (key[ind] != mid) {
                    key[ind] = mid;
                    known[ind] = logdown(mid);
                }
                I y = mul(SCALE, S - mid + mul(h, known[ind]));
                I val = y + min(mul(h - S, QHI), C + mul(h - S, QLO));
                out[n][v] = beta_lower(d, v, i, val);
            }
        return out;
    }
    I a = S - divlo(QHI, SCALE), b = S - divlo(QLO, SCALE);
    V alpha{};
    alpha.fill(b);
    auto high_bracket = bracket(d, s, mask, alpha, 0, 0);
    I center = high_bracket.guess, kh = high_bracket.high;
    alpha.fill(a);
    I kl = bracket(d, s, mask, alpha, 0, 0).low;
    V low{}, high{};
    I B = 0;
    int positive = 0;
    for (int m = mask; m; m &= m - 1)
        if (d.u[first(m)] && divlo(kl, d.u[first(m)]) <= 170000000)
            positive++;
    static I key[5200]{}, record[5200]{};
    I idx = mid * 512 / S;
    assert(idx > 0 && idx < 5200);
    if (key[idx] != mid) {
        key[idx] = mid;
        record[idx] = logdown(mid / 2);
    }

    for (int m = mask; m; m &= m - 1) {
        int i = first(m);
        if (!d.u[i])
            continue;
        I r = min(26 * S, max(0LL, divlo(kl, d.u[i])));
        if (r > 170000000) {
            low[i] = mulup(r, expup(a - r));
            high[i] = mulup(r, expup(b - r));
        } else {
            I x = divlo(center, max(1LL, d.mean[i]));
            if (positive <= 2) {
                I near = 96960000LL - mul(mid - 2 * S, 1600000);
                x = mid < 2 * S ? a - record[idx] : min(b - record[idx], near);
            }
            x = clamp(x, S / 2, S);
            if (mid >= 5 * S)
                x = clamp(b - record[idx] + 69315000, S / 8, S);
            assert(0 <= x && x <= S);
            I t = mulup(S - x, expup(a - x));
            low[i] = mulup(mulup(x, x), expup(a - x));
            I l = x, h = S;
            for (int j = 0; j < 15; j++) {
                I y = (l + h) / 2;
                if (mulup(S - y, expup(b - y)) <= t)
                    h = y;
                else
                    l = y;
            }
            assert(x <= h && h <= S && mulup(S - h, expup(b - h)) <= t);
            high[i] = mulup(mulup(h, h), expup(b - h));
            B += t;
        }
    }
    I simple = min(mul(SCALE, S - expup(a - S)) - QHI, mul(SCALE, S - expup(b - S)) - QLO + C);
    I gain = 0, coarse_gain = 0;
    for (int n = 0; n < 2; n++)
        for (int v = 0; v < 5; v++) {
            I h = n ? s.h : s.l;
            I f = 0, g = 0, r = 0;
            for (int m = mask; m; m &= m - 1) {
                int i = first(m);
                f += beta_lower(d, v, i, simple);
                g += beta_lower(d, v, i, SCALE - QHI);
                if (B < s.l - 1000000) {
                    I ca = mul(SCALE, S - up(h * low[i], h - B)) - QHI;
                    I cb = mul(SCALE, S - up(h * high[i], h - B)) - QLO + C;
                    r += beta_lower(d, v, i, min(ca, cb));
                }
            }
            g -= mulup(SCALE, mulup(h, kh));
            if (B >= s.l - 1000000)
                r = g;
            out[n][v] = r;
            free_mass[n][v] = f;
            coarse[n][v] = g;
            gain += f - r;
            coarse_gain += g - r;
        }
    if (gain > 0 && gain >= coarse_gain)
        return free_mass;
    I peak = 0;
    for (int m = mask; m; m &= m - 1)
        peak += d.u[first(m)];
    if (peak <= 14500000 && count1(mask) > 2 && s.h <= 5 * S)
        return free_mass;
    if (coarse_gain > 0)
        return coarse;
    return out;
}
// Alternate exhaustive endpoint test. Each endpoint assignment gives
// a bound for the entire region before taking the minimum at its vertices.
Form all_shifts(const Simplex &d, Slab s, int mask) {
    Form out{};
    for (int m = mask;; m = (m - 1) & mask) {
        shift = m;
        Form x = half(d, s, mask, V{}, 0, false);
        for (int n = 0; n < 2; n++)
            for (int v = 0; v < 5; v++) {
                I val = mul(SCALE, x[n][v]);
                for (int u = mask; u; u &= u - 1) {
                    int i = first(u);
                    val += beta_lower(d, v, i, -q(i) + (q(i) == QLO ? C : 0));
                }
                if (m == mask || val < out[n][v])
                    out[n][v] = val;
            }
        if (!m)
            break;
    }
    shift = 0;
    return out;
}
I pair_test(const Simplex &d, Slab s, int cut, Price p, bool exact = false) {
    int opp = cut ^ 31;
    Form x = exact ? all_shifts(d, s, cut) : simultaneous(d, s, cut);
    Form y = exact ? all_shifts(d, s, opp) : simultaneous(d, s, opp);
    I worst = 100 * S;
    for (int n = 0; n < 2; n++)
        for (int v = 0; v < 5; v++) {
            I h = n ? s.h : s.l;
            I off = p.offset +
                    (fixed_p ? mul(h, p.slope) : mul(2 * S - h, h > 2 * S ? SIG : 800000));
            I left = 0, right = 0;
            for (int j = 0; j < 5; j++)
                (cut >> j & 1 ? left : right) += d.low[v][j];
            I F = floor_cost(h) - QHI;
            if (count1(cut) > 1)
                x[n][v] = min(x[n][v], mul(F, F >= 0 ? left : left + 5));
            if (count1(opp) > 1)
                y[n][v] = min(y[n][v], mul(F, F >= 0 ? right : right + 5));
            worst = min(worst, x[n][v] + y[n][v] + off);
        }
    return worst;
}

// For Q, check every marked alternative at a=1 without a tilt.
// A nonzero tilt must pass on both affine endpoints for ordinary halves.
I test(const Simplex &d, Slab s, int cut, Price p, I k, I reward, bool &marked) {
    assert(!p.pair && shift == 0);
    trials++;
    int opp = cut ^ 31;
    V chi{};
    for (int v = 0; v < 5; v++)
        chi[v] = -mulup(divhi(k, SCALE), d.high[v][first(opp)]);
    Form x = half(d, s, cut, chi, 0, false);
    for (auto &vec : x)
        for (auto &q : vec)
            q = mul(q, SCALE);
    I worst = 100 * S;
    for (I a : {S, 0LL}) {
        Form y = half(d, s, opp, V{}, mul(a, reward), true);
        for (auto &vec : y)
            for (auto &q : vec)
                q = mul(q, SCALE);
        for (int n = 0; n < 2; n++) {
            I h = n ? s.h : s.l;
            for (int v = 0; v < 5; v++) {
                I off = p.offset - mulup(p.w, a) + mul(h, p.slope);
                for (int i = 0; i < 5; i++)
                    off += beta_lower(d, v, i, -QLO);
                off -= mulup(5 * d.high[v][0] - S, C);
                if (!k) {
                    I left = 0, right = 0;
                    for (int j = 0; j < 5; j++)
                        (cut >> j & 1 ? left : right) += d.low[v][j];
                    I F = floor_cost(h);
                    if (count1(cut) > 1 && mul(F, left) + y[n][v] + off < 0)
                        marked = false;
                    if (count1(opp) > 1 && mul(F, right) + x[n][v] + off < 0)
                        marked = false;
                    if (mul(F, left + right) + off < 0)
                        marked = false;
                }
                worst = min(worst, x[n][v] + y[n][v] + off);
            }
        }
        if (!k || worst < 0)
            break;
    }
    return worst;
}
bool slab(const Simplex &d, Slab s, int cut, Price p) {
    slabs++;
    bool marked = true;
    I z = p.pair ? pair_test(d, s, cut, p) : test(d, s, cut, p, 0, 0, marked);
    if (marked) {
        if (z >= 0)
            return true;
        if (p.w > 0 && count1(cut) > 1) {
            if (test(d, s, cut, p, 42000000, 13600000, marked) >= 0)
                return true;
            if (test(d, s, cut, p, 40000000, 13500000, marked) >= 0)
                return true;
            if (test(d, s, cut, p, 21000000, 11000000, marked) >= 0)
                return true;
            if (test(d, s, cut, p, 10000000, 7200000, marked) >= 0)
                return true;
            if (test(d, s, cut, p, 5000000, 4200000, marked) >= 0)
                return true;
        }
    }
    if (p.pair && s.h - s.l <= S / 8 && pair_test(d, s, cut, p, true) >= 0)
        return true;
    if (s.h - s.l < 50000 ||
        (!p.pair && (z < -14000000 || (s.h - s.l < 6400000 && z < -8000000))))
        return false;
    I m = (s.l + s.h) / 2;
    return slab(d, {s.l, m}, cut, p) && slab(d, {m, s.h}, cut, p);
}
bool prove(const Simplex &d, int i) {
    Price p = prices[i];
    fixed_p = p.slope != -SIG;
    assert(shift == 0);
    static int recent_cut[200], recent_level[200];
    assert(i < 200);
    if (!p.pair && (p.slope + SIG < mulup(d.u[0], 10000000) || (p.w && d.u[4] > 5000000)))
        return false;
    for (I h : {0LL, S / 2, 10 * S, 630 * S}) {
        I x = floor_cost(h) + p.offset;
        if (p.pair)
            x += (fixed_p ? mul(h, p.slope) : mul(2 * S - h, h > 2 * S ? SIG : 800000)) - QHI;
        else
            x += mul(h, p.slope) - p.w - QLO - mulup(5 * d.u[0] - S, C);
        if (x < 0)
            return false;
    }

    // Try a previously failed slab first. Every successful price must
    // still cover all 15 cuts and 19 initial slabs at this simplex.
    int covered = 0;
    auto check = [&](int m, int h) {
        covered++;
        if (slab(d, {h * S / 2, (h + 1) * S / 2}, m, p))
            return true;
        recent_cut[i] = m;
        recent_level[i] = h;
        return false;
    };
    if (recent_cut[i] && !check(recent_cut[i], recent_level[i]))
        return false;
    for (int m = 1; m < 31; m++)
        if (m >> J & 1) {
            for (int h : {4, 5, 3, 6, 7, 2, 1, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}) {
                if (m == recent_cut[i] && h == recent_level[i])
                    continue;
                if (!check(m, h))
                    return false;
            }
        }
    assert(covered == 15 * 19);
    return true;
}

void partition(Vertices t, int depth = 0) {
    deepest = max(depth, deepest);
    if (++cells > cap) {
        cerr << "unfinished " << cells << " " << trials << " " << clock() << endl;
        exit(3);
    }
    Simplex d(t);
    vector<pair<I, int>> order;
    I scores[6]{};
    for (int n = 1; n <= 5; n++)
        for (int k = 0; k < n; k++)
            scores[n] -= 2 * integer_sqrt(d.mean[k] * S / n);
    for (int i = 0; i < int(prices.size()); i++) {
        Price a = prices[i];
        order.push_back({scores[a.n], i});
    }
    sort(order.begin(), order.end());
    // Scores affect search order only. No row assumes a support size.
    for (auto [_, i] : order)
        if (prove(d, i)) {
            auto p = prices[i];
            tree += to_string(p.slope) + " " + to_string(p.w);
            if (p.pair)
                tree += " P";
            tree += "\n";
            leaves++;
            return;
        }
    if (depth >= DEPTH) {
        cerr << "failed at " << cells << " " << trials << endl;
        for (I x : d.mean)
            cerr << x << " ";
        cerr << endl;
        exit(2);
    }
    int left = -1, right = -1;
    Wide best = 0;
    for (int i = 0; i < 5; i++)
        for (int j = 0; j < i; j++) {
            Wide ds = 0;
            for (int k = 0; k < 5; k++) {
                I v = t[i][k] - t[j][k];
                ds += Wide(v) * v;
            }
            if (ds > best) {
                best = ds;
                left = i;
                right = j;
            }
        }
    assert(best > 0);
    Vertices a = t;
    for (int i = 0; i < 5; i++) {
        I sum = t[left][i] + t[right][i];
        assert(!(sum & 1));
        a[left][i] = t[right][i] = sum / 2;
    }
    tree += "s " + to_string(left) + " " + to_string(right) + "\n";
    partition(a, depth + 1);
    partition(t, depth + 1);
}
int main(int argc, char **argv) {
    assert(argc == 1 || argc == 2);
    if (argc == 2)
        cap = stoi(argv[1]);
    tabulate();
    setup();
    Vertices t{};
    for (int j = 0; j < 5; j++)
        for (int i = 0; i <= j; i++)
            t[j][i] = DEN / (j + 1);
    partition(t);
    assert(cells == 2 * leaves - 1);
    cerr << "pass " << cells << " " << leaves << " " << deepest << " " << slabs << " " << trials
         << " " << sides << " " << prices.size() << endl;
    cout << tree;
}
