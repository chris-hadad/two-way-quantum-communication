"""Measure whole charged histories, hidden products and posterior tails."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, fsum, log, log2, prod, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

V = range(5)
PAIRS = tuple(combinations(V, 2))
C0 = log(2.5)
B = log(6) / 2
L = log(1.5)
GOAL = 5 * log(3) / 6
GRID = 10**14
DEN = 192 * GRID
PLUS = (0, 13844510902277, 16455040941798, 16142021042655)
SHORT = (0, 16387569524768, 19483301054797, 19083475747046)
OUT = {-1: 2530822671811, 1: 17583706433607}
SPARSE = {
    (0, 0): (),
    (1, 0): (49157558966302,),
    (2, 0): (25163886922078, 52162537072585),
    (3, -1): (11123533717539, 36994240490830, 34546187294722),
    (3, 1): (13464537633457, 39670655185118, 32627991878060),
}


def fee(p):
    return -fsum(t * log2(t) for t in (p, 1 - p) if t)


def close(x, y):
    assert abs(x - y) < 4e-11, (x, y)


def hc(entries):
    """Conditional entropy including zero-count rows, in nats."""
    bins = defaultdict(Counter)
    for a, b, mass in entries:
        if mass:
            bins[b][a] += mass
    total = sum(sum(row.values()) for row in bins.values())
    return (
        fsum(v * log(w / v) for row in bins.values() for w in (sum(row.values()),) for v in row.values())
        / total
    )


def measure(name, rows):
    # Each positive oriented event (pair, survivor, loss, report,
    # cuts, loss sides, integer mass) is distinct.
    n = len(rows[0][0])
    net = sum(line[-1] for line in rows)
    y = hc((x, (e, s, r), m) for a, x, e, s, r, d, m in rows)
    t = hc((x, (a, s), m) for a, x, e, s, r, d, m in rows)
    hx = hc((x, (), m) for a, x, e, s, r, d, m in rows)
    hxs = hc((x, s, m) for a, x, e, s, r, d, m in rows)
    hxf = hc((x, (s, r), m) for a, x, e, s, r, d, m in rows)
    hd = hc((d, (s, r), m) for a, x, e, s, r, d, m in rows)
    ias = hc((s, (), m) for a, x, e, s, r, d, m in rows) - hc((s, a, m) for a, x, e, s, r, d, m in rows)
    loss = n * C0 - y
    g = hxf - hd - y
    delta5 = (n * log(5) - hx, ias, hxs - hxf, hd - t, g)
    assert min(delta5) > -1e-10
    close(sum(delta5), loss)
    # Compute c in each direction. Save both parts of the local slack.
    c = back = slack_cauchy = slack_log = correction = 0
    for i in range(n):

        def obs(x, a, s, r):
            return s, r, x[:i], a[i + 1 :]

        cond = defaultdict(Counter)
        for a, x, e, s, r, d, m in rows:
            cond[obs(x, a, s, r), d[i]][x[i]] += m
        h = (
            fsum(
                z * log(w / z)
                for hist in cond.values()
                for w in [sum(hist.values())]
                for z in hist.values()
            )
            / net
        )
        size = fsum(fsum(sqrt(z) for z in hist.values()) ** 2 for hist in cond.values()) / net
        assert size <= 2.5 + 1e-11 and log(2) + L * (size - 2) >= h - 1e-11
        slack_cauchy += L * (2.5 - size)
        slack_log += log(2) + L * (size - 2) - h
        c += hc((x[i], (s, r, x[:i]), m) for a, x, e, s, r, d, m in rows)
        c -= hc((x[i], obs(x, a, s, r), m) for a, x, e, s, r, d, m in rows)
        back += hc((a[i], (s, r, a[i + 1 :]), m) for a, x, e, s, r, d, m in rows)
        back -= hc((a[i], obs(x, a, s, r), m) for a, x, e, s, r, d, m in rows)
        correction += hc((d[i], obs(x, a, s, r), m) for a, x, e, s, r, d, m in rows)
    close(c, back)
    correction = hd - correction
    assert -1e-11 <= correction <= hd - t + 1e-11
    excess = c - g - slack_cauchy - slack_log
    close(excess, y + correction - n * B)
    assert y <= 0.7276 * n + 2.9 * t + 41.9 * loss
    if t <= 0.05298 * n:
        assert excess <= 25 * loss + 1e-10
    print(name, "events", len(rows), "nats per group")
    print(
        "Y T gap c Cauchy log G side correction net",
        *(f"{z:.10f}" for z in (y, t, loss, c, slack_cauchy, slack_log, g, correction, excess)),
    )
    print("five costs", *(f"{z:.10f}" for z in delta5))
    return y, t, c, g, slack_cauchy, slack_log


def log_bound(a, b):
    """Lower bound for log2(a/b) in ticks of 2^-82."""
    assert a >= b > 0
    k = a.bit_length() - b.bit_length()
    if a < (b << k):
        k -= 1
    value = (a << 165) // (b << k)
    ans = k
    # Downward grid error is handled separately by an upper pass below.
    for _ in range(82):
        value = (value * value) >> 165
        high = value >= 1 << 166
        if high:
            value >>= 1
        ans = ans * 2 + high
    return ans


def log_up(a, b):
    k = a.bit_length() - b.bit_length()
    if a < (b << k):
        k -= 1
    value = -(-(a << 165) // (b << k))
    ans = k
    # The upper grid is allowed to reach 2. A small overshoot is included
    # by the last check. The unsplit remaining logarithm is then <= 2.
    for _ in range(82):
        value = -(-(value * value) // (1 << 165))
        high = value >= 1 << 166
        if high:
            value = (value + 1) // 2
        ans = ans * 2 + high
    assert value <= 4 << 165
    return ans + 2


def score(rows):
    conditional = defaultdict(dict)
    for a, x, e, s, r, d, m in rows:
        assert all(i != j and ((i in b) != (j in b)) for i, j, b in zip(x, e, r))
        assert d == tuple(int(i not in b) for i, b in zip(e, r))
        assert x not in conditional[e, s, r]
        conditional[e, s, r][x] = m
    counts, ranks = Counter(), Counter()
    for vals in conditional.values():
        mass = sum(vals.values())
        ranks[len(vals)] += 1
        for z in vals.values():
            counts[Q(mass, z)] += z
    lo = hi = 0
    for p, m in counts.items():
        a, b = p.numerator, p.denominator
        lo += m * log_bound(a, b)
        hi += m * log_up(a, b)
    norm = sum(counts.values()) << 82
    assert 0 < (hi - lo) * 10**22 < norm
    print(
        "score in bits",
        f"{lo / norm:.13f}",
        "rows",
        sum(ranks.values()),
        "ranks",
        sorted(ranks),
        "min",
        1 / max(counts),
    )
    return Q(lo, norm), Q(hi, norm), ranks, 1 / max(counts)


def posterior(word_mass):
    # All six presentation orders. Count each reachable prefix with
    # its own actual probability, including the prior and sign.
    ans = []
    for perm in permutations(range(3)):
        bins = defaultdict(Counter)
        for (a, s, x), z in word_mass.items():
            w = tuple(x[i] for i in perm)
            for k in range(3):
                bins[a, s, w[:k]][w[k]] += z
        odds = Counter()
        for hist in bins.values():
            mass = sum(hist.values())
            odds[Q(0) if len(hist) == 1 else Q(min(hist.values()), mass)] += mass
        total = sum(odds.values())
        assert total == 3 * sum(word_mass.values())
        ans.append({p: Q(z, total) for p, z in odds.items()})
    assert all(row == ans[0] for row in ans)
    return ans[0]


def checksums(n, twins=False, noisy=False):
    # These cut tuples are functions only of A, even under contamination.
    weights = {
        a: (int(a != (0, 1)) + int(a[0] < 2 <= a[1]) if twins else int(a[0] < 2 <= a[1])) for a in PAIRS
    }
    labels = (0, 1, 0, 1, 2)
    rows = []
    support = [a for a in PAIRS if weights[a]]
    for a in product(support, repeat=n):
        r = tuple((0, 1) if i < 2 else (i,) for i, j in a)
        for x in product(*a):
            e = tuple(i + j - h for (i, j), h in zip(a, x))
            d = tuple(int(h not in c) for h, c in zip(e, r))
            mask = tuple(h < 2 for h in x)
            if twins:
                true = (tuple(-1 if h < 2 else h for h in x), sum(h for h in x if h < 2) % 2)
            else:
                true = (mask, sum(h for h in x if h < 2) % 2, sum(labels[h] for h in x if h >= 2) % 3)
            base = prod(weights[t] for t in a)
            if noisy:
                assert not twins
                for s in product(product((False, True), repeat=n), range(2), range(3)):
                    rows.append((a, x, e, s, r, d, base * (1 + int(s == true) * 9999 * 6 * 2**n)))
            else:
                rows.append((a, x, e, true, r, d, base))
    y, t, c, g, first, second = measure(
        ("twin" if twins else "sums") + str(n) + (" noisy" if noisy else ""), rows
    )
    if not noisy:
        expected = (2 * n / 5 - 1 + 0.6**n) * log(2) if twins else n * B - (1 - 2**-n) * log(6)
        close(t, 0)
        close(c, expected)
        close(y, expected)
        close(first, n * 1.5 * L)
        close(second, n * (log(2) - L))
    close(g, 0)


def source(dense):
    f = (1, 1, -1, -1, 0) if dense else (1, -1, 0, 0, 0)
    p, choices = {}, {}
    for edge in PAIRS:
        x, y = edge
        inside = int(bool(f[x])) + int(bool(f[y]))
        if dense:
            p[edge] = 2 if inside == 1 else 3 if f[x] != f[y] else 0
            choices[edge] = [c for c in ((0, 1), (2, 3)) if len(set(c) & set(edge)) == 1]
        else:
            p[edge] = (1, 2, 0)[inside]
            choices[edge] = [c for c in ((0, 1), (2, 3), (2, 4), (3, 4)) if len(set(c) & set(edge)) == 1]
    assert sum(p.values()) == (20 if dense else 15)
    assert all(sum(p[e] for e in PAIRS if i in e) * 5 == 2 * sum(p.values()) for i in V)
    assert all(
        sum(p[tuple(sorted((perm[a], perm[b])))] for perm in permutations(V)) == 12 * sum(p.values())
        for a, b in PAIRS
    )
    return f, p, choices


def kernels(a, s, mode, f, p, choices, dense):
    if not all(p[c] for c in a):
        return [(tuple((i,) for i, j in a), DEN)]
    signs = [f[i] + f[j] for i, j in a]
    d = s * prod(signs)
    k = signs.count(0) if dense else 3 - signs.count(0)
    allowed = list(product(*(choices[z] for z in a)))
    if mode in ("earlier", "omit"):
        if dense:
            return [(r, DEN >> k) for r in allowed]
        return [(r, DEN >> (k + 3 - r.count((0, 1)))) for r in allowed]
    if dense:
        if k == 0:
            assert len(allowed) == 1
            if mode == "short":
                return [(allowed[0], DEN)]
            v = 192 * OUT[d]
            return [(allowed[0], DEN - v), (((4,),) * 3, v)]
        table = SHORT if mode == "short" else PLUS
        return [
            (r, 192 * (table[k] if prod(f[c[0]] for c in r) == s else GRID - table[k]) // (2 ** (k - 1)))
            for r in allowed
        ]
    mass = SPARSE[k, d]
    row = mass + (GRID - sum(mass),)
    return [
        (r, 192 * row[j] // (comb(k, j) * 2 ** (3 - j))) for r in allowed for j in (r.count((0, 1)),)
    ]


def signs(dense, mode, full=False):
    f, p, choices = source(dense)
    base = sum(p.values()) ** 3
    rows = []
    word_mass = Counter()
    for a in product(PAIRS, repeat=3):
        wt = prod(p[z] for z in a)
        if full:
            assert dense
            wt = 99 * wt + base // 1000
        for s in (1, -1):
            replies = kernels(a, -s if mode == "flip" else s, mode, f, p, choices, dense)
            assert sum(z for _, z in replies) == DEN and all(z > 0 for _, z in replies)
            if not wt:
                continue
            for x in product(*a):
                e = tuple(i + j - h for (i, j), h in zip(a, x))
                strength = 999 if full else int(mode not in ("omit", "coin"))
                b = (1000 if full else 1) + s * strength * prod(f[i] for i in x)
                assert b >= 0
                if not b:
                    continue
                word_mass[a, s, x] += wt * b
                for r, z in replies:
                    d = tuple(int(h not in c) for h, c in zip(e, r))
                    rows.append((a, x, e, s, r, d, wt * b * z))
    assert sum(word_mass.values()) == 16 * base * (100000 if full else 1)
    print("dense" if dense else "sparse", mode + (" full" if full else ""))
    lower, upper, ranks, minimum = score(rows)
    if mode == "later":
        y, t, *_ = measure("actual", rows)
        close(y / log(2), float(lower))
        tail = posterior(word_mass)
        print("all orders", sorted((str(k), str(x)) for k, x in tail.items() if k < Q(4, 25)))
        y0 = hc((x, (s, e), m) for a, x, e, s, r, d, m in rows) / log(2)
        print("before cuts", y0, "conditional information", 3 - t / log(2))
        if dense and not full:
            assert tail[0] == Q(56, 375) and min(tail.keys() - {0}) == Q(1, 4)
            assert sorted(ranks) == [1, 4, 8, 10, 12, 16, 18, 19, 27, 32]
            close(y0, 3 * (0.4 + 0.8 * (fee(0.25) + 0.75)) - 0.512 * fee(91 / 128))
            assert y0 * log(2) > 3 * GOAL
        if not full:
            assert minimum > Q(1, 256)
        if full:
            assert min(tail) > 0 and sum(v for k, v in tail.items() if k < Q(4, 25)) > Q(7, 50)
    return lower, upper


def main():
    for n in (1, 2, 3):
        checksums(n)
        checksums(n, True)
    checksums(2, noisy=True)
    for dense, floors in (
        (True, [385642589168, 361380004725, 363213281899]),
        (False, [387744375108, 381344375108, 381438516087]),
    ):
        for choice, ticks in zip(("omit", "earlier", "later"), floors):
            lo, hi = signs(dense, choice)
            assert ticks < lo * 10**11 <= hi * 10**11 < ticks + 1
        assert signs(dense, "flip")[1] * 10**11 < floors[1]
        assert signs(dense, "coin")[1] * 10**11 < floors[0]
    signs(True, "later", full=True)
    lo, hi = signs(True, "short")
    assert 363207051198 < lo * 10**11 <= hi * 10**11 < 363207051199


if __name__ == "__main__":
    main()
