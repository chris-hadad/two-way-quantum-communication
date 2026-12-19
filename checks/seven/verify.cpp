// Independent calculation using the supplied price tree.
// Use verify.py for compilation, input integrity and exterior comparisons.
// Verification of all 15 cuts from a P/Q price proposal.
#include "bounds.hpp"
using Vector = array<double, 10>;
constexpr double kappa = .84, cap = .01142, sigma_min = .008, fee = .00313;
constexpr double ks[] = {0, .420, .400, .210, .100, .050};
constexpr int cs[] = {0, 136, 135, 110, 72, 42};
constexpr double zbase = .9711;
constexpr int minfactor = 10000000;

double major(double x, Range y) {
    return above(x * (x >= 0 ? y.hi : y.lo));
}
double scaled(double x) {
    return above(x * (x >= 0 ? above(kappa) : below(kappa)));
}
Range taylor(double x) {
    if (!(x >= 0 && x <= 2))
        fail("Taylor argument");
    Range e{1, 2};
    for (int j = 20; j > 0; --j) {
        e.lo = below(1 + below(below(e.lo * x) / j));
        e.hi = above(1 + above(above(e.hi * x) / j));
    }
    return e;
}
struct Rate {
    double alpha, cheap;
    Range factor;
    void init(int c) { // alpha = 1 + c / 8400
        alpha = above(1 + above(c / 8400.));
        auto e = taylor(alpha);
        factor = {below(e.lo / grid[0].hi), above(e.hi / grid[0].lo)};
        cheap = at(1).hi;
    }
    Range at(double r) const {
        auto e = value(r);
        return {floor0(e.lo * factor.lo), above(e.hi * factor.hi)};
    }
};
Rate negative[6], positive; // negative q with each tilt, and positive q
struct Proposal {
    bool P, floating;
    double p, w, s, marked;
    Proposal(bool cls, int price, int wage)
        : P(cls), floating(price == -1142000), p(price / 1.e8), w(wage / 1.e8),
          s(floating ? .01106 : .01023) {
        if (P) {
            if (wage != 0 || (!floating && (price < -800000 || price > 1100000)))
                fail("P price or wage");
        } else if (floating || price > 3500000 || wage < 0 || wage > 6400000)
            fail("Q price or wage");
        double rho = above(floating ? .9644 : .8920);
        marked = above(above(above(rho - below(.16)) / below(zbase)) + above(.00194));
    }
};
struct Window {
    double h[2], sigma[2], mark[2], log_lower;
    Vector budget[2];
    Window(const Simplex &v, const Proposal &offer, double l, double r) : h{l, r} {
        double m = (l + r) * .5;
        log_lower = log(m) - 1.e-9;
        if (log_lower >= 0) {
            double u = taylor(log_lower * .5).hi;
            if (!(above(u * u) <= m))
                fail("log bound");
        } else if (!(below(taylor(-log_lower).lo * m) >= 1))
            fail("log bound");
        for (int i = 0; i < 2; ++i) {
            double x = offer.floating ? h[i] - 2 : .5;
            sigma[i] = above(x * (x >= 0 ? above(cap) : below(sigma_min)));
            // x-h is never positive on an interior slab.
            mark[i] = above(offer.marked + above((x - h[i]) * below(sigma_min)));
            double p =
                offer.floating
                    ? 0
                    : below((h[i] - 2.5) * (h[i] < 2.5 ? above(offer.p) : below(offer.p)));
            double base =
                below(below(below(kappa) - above(.005485)) + below(.5 * below(offer.s)));
            for (int a = 0; a < 2; ++a) {
                double wage =
                    below(below(below(.3835) - a) * (a ? above(offer.w) : below(offer.w)));
                double amount = below(below(base + wage) + p);
                for (int j = 0; j < 5; ++j) {
                    double bonus = offer.P ? 0 : scaled_bonus(v[j][0].hi);
                    budget[a][2 * j + i] = below(amount - bonus);
                }
            }
        }
    }
    static double scaled_bonus(double u) {
        return above(max(0., above(above(5 * u) - 1)) * above(fee));
    }
};
struct Part {
    const Simplex &v;
    int n = 0, name[4], opposite;
    bool least;
    Range width[4], mass[5];
    Part(const Simplex &vertices, int mask)
        : v(vertices), opposite(countr_zero(unsigned(31 - mask))), least(mask & 16) {
        for (int i = 0; i < 5; ++i)
            if (mask & (1 << i)) {
                if (n >= 4)
                    fail("oversized half");
                name[n] = i;
                Range b{1, 0};
                for (int j = 0; j < 5; ++j) {
                    auto x = v[j][i];
                    b.lo = min(b.lo, x.lo);
                    b.hi = max(b.hi, x.hi);
                    mass[j].lo = floor0(mass[j].lo + x.lo);
                    mass[j].hi = above(mass[j].hi + x.hi);
                }
                width[n++] = b;
            }
    }
};
struct Direction {
    double intercept, slope;
};
Direction line(const Rate &rate, double low, double high, double center) {
    if (low >= 1.65) {
        double x = min(32., low);
        return {above(x * rate.at(x).hi), 0};
    }
    double t = clamp(center, .50, 1.49);
    if (t > 1 && high > 16)
        t = 1;
    Range e = rate.at(t);
    double a = above(above(t * t) * e.hi);
    double s = t == 1 ? 0 : above(above(1 - t) * (t > 1 ? e.lo : e.hi));
    if (t > 1 && high > 2 && !(below(a + below(high * s)) >= above(high * rate.at(high).hi)))
        return {rate.cheap, 0};
    return {a, s};
}
struct Bound {
    Vector loss[3];
    int n = 0;
    // t=0 is the ordinary unshifted test. mask indexes q=-.046 on
    // the local names. P coarse tests may overpay for both q and alpha.
    void ordinary(const Part &side, const Window &win, bool P, int mask, int t = 0,
                  bool tilted_opposite = false, bool coarse = false);
    void marked(const Part &side, const Window &win, bool P) {
        n = 1;
        double charge = P ? above(.0225) : above(-.046);
        for (int i = 0; i < 10; ++i)
            loss[0][i] = major(above(win.mark[i % 2] + charge), side.mass[i / 2]);
    }
};
struct Root {
    const Part &side;
    const Rate *rate[4];
    double shift[5] = {};
    Range u{};
    double bracket(double h, bool upper) const {
        double off = upper ? u.hi : u.lo, left = off, right = 4;
        double x[4], alpha[4], add[4];
        int used = 0;
        const Rate *rates[4];
        for (int i = 0; i < side.n; ++i) {
            double b = upper ? side.width[i].hi : side.width[i].lo;
            if (!b)
                continue;
            x[used] = b;
            alpha[used] = rate[i]->alpha;
            add[used] = side.name[i] == 4 ? off : 0;
            rates[used++] = rate[i];
        }
        if (3 * used <= h)
            return off;
        for (int iter = 0; iter < 17; ++iter) {
            double trial = (left + right) * .5, sum = 0;
            for (int j = 0; j < used; ++j)
                sum += exp(alpha[j] - (trial - add[j]) / x[j]);
            if (sum > h)
                left = trial;
            else
                right = trial;
        }
        double probe = upper ? right + 3e-8 : max(off, left - 3e-8);
        if (!(probe >= off))
            fail("invalid bracket");
        double total = 0;
        for (int j = 0; j < used; ++j) {
            if (upper)
                total = above(total + rates[j]->at(floor0(floor0(probe - add[j]) / x[j])).hi);
            else
                total = below(total + rates[j]->at(above(above(probe - add[j]) / x[j])).lo);
        }
        return upper ? (total <= h ? probe : 4) : (total > h ? probe : off);
    }
};
void Bound::ordinary(const Part &side, const Window &win, bool P, int mask, int t,
                     bool tilted_opposite, bool coarse) {
    Root root{side, {}};
    if (t && side.least) {
        auto &z = root.u;
        z.lo = 1;
        for (int j = 0; j < 5; ++j) {
            auto x = side.v[j][side.opposite];
            root.shift[j] = above(above(above(ks[t]) * x.hi) / below(kappa));
            z.hi = max(z.hi, root.shift[j]);
            z.lo = min(z.lo, floor0(floor0(below(ks[t]) * x.lo) / above(kappa)));
        }
    }
    double qsum[5] = {}, easy[5] = {};
    for (int i = 0; i < side.n; ++i) {
        bool low = !P || (mask & (1 << i));
        const Rate *r = root.rate[i] =
            low || coarse ? &negative[tilted_opposite ? t : 0] : &positive;
        double price = low ? above(above(-.046) - (P ? below(fee) : 0)) : above(.0225);
        for (int j = 0; j < 5; ++j) {
            auto v = side.v[j][side.name[i]];
            qsum[j] = above(qsum[j] + major(price, v));
            easy[j] = above(easy[j] + above(r->cheap * v.hi));
        }
    }
    Vector correction;
    for (int i = 0; i < 10; ++i)
        correction[i] = above(qsum[i / 2] + major(win.sigma[i % 2], side.mass[i / 2]));
    if (side.n == 1) {
        n = 1;
        double m = (win.h[0] + win.h[1]) * .5;
        double slope = above(above(root.rate[0]->alpha - 1) - win.log_lower);
        for (int i = 0; i < 10; ++i) {
            double h = win.h[i % 2], cost = above(m + above(h * slope));
            double raw = above(major(cost, side.mass[i / 2]) + above(h * root.shift[i / 2]));
            loss[0][i] = above(scaled(raw) + correction[i]);
        }
        return;
    }
    n = 2;
    double hi = root.bracket(win.h[0], true);
    for (int i = 0; i < 10; ++i) {
        double h = win.h[i % 2];
        double x = above(easy[i / 2] + above(h * root.shift[i / 2]));
        loss[0][i] = above(scaled(x) + correction[i]);
        loss[1][i] = above(scaled(above(hi * h)) + correction[i]);
    }
    if (hi == 0)
        return;
    double lo = root.bracket(win.h[1], false);
    if (!(hi >= lo))
        fail("bracket order");
    double S = 0, num[5] = {};
    for (int i = 0; i < side.n; ++i) {
        auto b = side.width[i];
        if (!b.hi)
            continue;
        Range off = side.name[i] == 4 ? root.u : Range{};
        auto &r = *root.rate[i];
        double low = floor0(floor0(lo - off.hi) / b.hi);
        double high = b.lo ? above(above(hi - off.lo) / b.lo) : 1e90;
        auto tangent = line(r, low, high, (lo + hi - off.lo - off.hi) / (b.lo + b.hi));
        S = above(S + tangent.slope);
        double adjust = off.hi ? max(0., above(r.at(low).hi - tangent.slope)) : 0;
        for (int j = 0; j < 5; ++j) {
            num[j] = above(num[j] + above(tangent.intercept * side.v[j][side.name[i]].hi));
            if (adjust)
                num[j] = above(num[j] + above(adjust * root.shift[j]));
        }
    }
    if (!(S < win.h[0]))
        return;
    n = 3;
    double m = (win.h[0] + win.h[1]) * .5, gap = below(m - S);
    for (int k = 0; k < 2; ++k) {
        double h = win.h[k];
        double factor = S >= 0 ? above(h / below(h - S))
                               : above(above(above(m * m) - below(h * S)) / below(gap * gap));
        for (int j = 0; j < 5; ++j) {
            double raw = above(max(num[j] * factor, h * root.shift[j]));
            loss[2][2 * j + k] = above(scaled(raw) + correction[2 * j + k]);
        }
    }
}
long long nodes = 0, leaves = 0, classes[2] = {}, initial = 0, accepted = 0, split_h = 0,
          split_v = 0;
long long proof[9] = {}, corners = 0;
int height = 0, extra = 0;
double margin = 2;
bool enough(const Bound &a, const Bound &b, const Vector &amount) {
    for (int i = 0; i < a.n; ++i)
        for (int j = 0; j < b.n; ++j) {
            double small = 2;
            for (int k = 0; k < 10; ++k) {
                double t = below(amount[k] - above(a.loss[i][k] + b.loss[j][k]));
                if (!(t >= 0)) {
                    small = -1;
                    break;
                }
                small = min(small, t);
            }
            if (small >= 0) {
                margin = min(margin, small);
                return true;
            }
        }
    return false;
}
int decide(const Part &a, const Part &b, const Window &win, bool P) {
    Bound mx, my, x, y;
    const auto &limit = win.budget[1];
    if (a.n > 1)
        mx.marked(a, win, P);
    if (b.n > 1)
        my.marked(b, win, P);
    if (a.n > 1 && b.n > 1 && !enough(mx, my, limit))
        return -1;
    if (P) {
        Bound aa[16], bb[16];
        int na = 1 << a.n, nb = 1 << b.n;
        x.ordinary(a, win, true, 0, 0, false, true);
        y.ordinary(b, win, true, 0, 0, false, true);
        bool left = b.n == 1 || enough(x, my, limit), right = a.n == 1 || enough(mx, y, limit);
        if (left && right && enough(x, y, limit))
            return 0;
        for (int i = 0; i < na; ++i) {
            aa[i].ordinary(a, win, true, i);
            if (!left && !enough(aa[i], my, limit))
                return -1;
        }
        for (int j = 0; j < nb; ++j) {
            bb[j].ordinary(b, win, true, j);
            if (!right && !enough(mx, bb[j], limit))
                return -1;
            for (int i = 0; i < na; ++i) {
                ++corners;
                if (!enough(aa[i], bb[j], limit))
                    return -1;
            }
        }
        return 1;
    }
    x.ordinary(a, win, false, 0);
    y.ordinary(b, win, false, 0);
    if (b.n > 1 && !enough(x, my, limit))
        return -1;
    if (a.n > 1 && !enough(mx, y, limit))
        return -1;
    if (enough(x, y, limit))
        return 2;
    for (int t = 1; t <= 5; ++t) {
        Bound l, r;
        l.ordinary(a, win, false, 0, t);
        if (!enough(l, y, win.budget[0]))
            continue;
        r.ordinary(b, win, false, 0, t, true);
        if (enough(l, r, limit))
            return 2 + t;
    }
    return -1;
}
void prove(const Part &a, const Part &b, int mask, double lo, double hi, const Proposal &offer,
           int depth) {
    extra = max(extra, depth);
    Window win(a.v, offer, lo, hi);
    int kind = decide(a, b, win, offer.P);
    if (kind >= 0) {
        ++proof[kind];
        ++accepted;
        return;
    }
    if (depth >= 55) {
        cerr << setprecision(15) << "unresolved leaf " << leaves << " mask " << mask << " h "
             << lo << " " << hi << " class " << (offer.P ? "P" : "Q") << " p " << offer.p
             << " w " << offer.w << '\n';
        for (auto &v : a.v) {
            for (auto x : v)
                cerr << x.hi << ' ';
            cerr << '\n';
        }
        fail("subdivision limit");
    }
    double dist = 0;
    int s = 0, t = 1;
    for (int i = 0; i < 5; ++i)
        for (int j = 0; j < i; ++j) {
            double q = 0;
            for (int k = 0; k < 5; ++k) {
                double z = a.v[i][k].hi - a.v[j][k].hi;
                q += z * z;
            }
            if (q > dist) {
                dist = q;
                s = i;
                t = j;
            }
        }
    if (hi - lo > .2 * (hi + lo) * sqrt(dist) && hi - lo > 1e-9) {
        ++split_h;
        double m = (lo + hi) * .5;
        prove(a, b, mask, lo, m, offer, depth + 1);
        prove(a, b, mask, m, hi, offer, depth + 1);
    } else {
        ++split_v;
        auto m = middle(a.v[s], a.v[t]);
        for (int w : {s, t}) {
            auto child = a.v;
            child[w] = m;
            prove(Part(child, 31 - mask), Part(child, mask), mask, lo, hi, offer, depth + 1);
        }
    }
}
// Tree-only dyadic coordinates, exact even on a price boundary.
using Integer = __int128;
constexpr Integer denom = Integer(60) << 80;
using Extreme = array<array<Integer, 2>, 5>;
void walk(const Simplex &v, const Extreme &ext, int depth) {
    if (depth > 80)
        fail("tree depth");
    height = max(height, depth);
    ++nodes;
    string row;
    if (!getline(cin, row))
        fail("missing node");
    istringstream input(row);
    string rest, label;
    int i, j;
    if (row.starts_with("s ")) {
        if (!(input >> label >> i >> j) || input >> rest || i < 0 || i >= 5 || j < 0 ||
            j >= 5 || i == j)
            fail("bad split");
        auto point = middle(v[i], v[j]);
        for (int w : {i, j}) {
            auto child = v;
            auto endpoints = ext;
            child[w] = point;
            for (int k = 0; k < 2; ++k) {
                Integer sum = ext[i][k] + ext[j][k];
                if (sum % 2)
                    fail("dyadic precision exhausted");
                endpoints[w][k] = sum / 2;
            }
            walk(child, endpoints, depth + 1);
        }
        return;
    }
    if (!(input >> i >> j))
        fail("bad offer");
    bool P = bool(input >> label);
    if (P && (label != "P" || input >> rest))
        fail("bad class");
    ++leaves;
    ++classes[P];
    Proposal offer(P, i, j);
    if (!P)
        for (auto endpoint : ext) {
            if ((Integer(i) + 1142000) * denom < minfactor * endpoint[0])
                fail("Q price versus maximum");
            if (j && 20 * endpoint[1] > denom)
                fail("Q wage versus minimum");
        }
    for (int mask = 1; mask < 16; ++mask) {
        Part a(v, 31 - mask), b(v, mask);
        for (int k = 1; k <= 19; ++k) {
            ++initial;
            prove(a, b, mask, k * .5, (k + 1) * .5, offer, 0);
        }
    }
}
int main(int argc, char **) {
    if (argc != 1)
        fail("no arguments permitted");
    prepare();
    positive.init(-225);
    for (int i = 0; i < 6; ++i)
        negative[i].init(460 - 10 * cs[i]);
    if (!(negative[0].at(3.5).hi * 4 < .5 && negative[0].at(0).hi < 3))
        fail("global fallback");
    Simplex v{};
    Extreme ext{};
    for (int i = 0; i < 5; ++i) {
        for (int j = 0; j <= i; ++j)
            v[i][j] = {below(1. / (i + 1)), above(1. / (i + 1))};
        ext[i] = {denom / (i + 1), i == 4 ? denom / 5 : 0};
    }
    walk(v, ext, 0);
    if (cin.peek() != EOF || !cin.eof() || cin.bad())
        fail("trailing or bad input");
    if (initial != 285 * leaves || nodes != 2 * leaves - 1 ||
        accepted != initial + split_h + split_v)
        fail("coverage");
    if (fetestexcept(FE_INVALID | FE_OVERFLOW | FE_DIVBYZERO))
        fail("arithmetic exception");
    cout << "nodes " << nodes << " depth " << height << " leaves " << leaves << " P "
         << classes[1] << " Q " << classes[0] << " initial " << initial << " h_splits "
         << split_h << " simplex_splits " << split_v << " extra_depth " << extra << " accepted "
         << accepted << '\n';
    cout << "P coarse and full " << proof[0] << ' ' << proof[1] << " q pairs tested " << corners
         << "\nQ by tilt";
    for (int i = 2; i <= 7; ++i)
        cout << ' ' << proof[i];
    cout << "\nleast directed pair margin " << setprecision(15) << margin << '\n';
}
