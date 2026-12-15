"""Integer checks for the weak five-name protocols. Run Python with assertions."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import lcm, prod

if not __debug__:
    raise SystemExit("Run with assertions.")

SITES = tuple(range(5))
EDGES = tuple(combinations(SITES, 2))
ORIENT = tuple(product(SITES, repeat=3))
CLASSES = tuple(combinations_with_replacement(SITES, 3))
INDEX = {x: CLASSES.index(tuple(sorted(x))) for x in ORIENT}
F = (1, -1, 0, 0, 0)
N = (0, 0, 1, 2, -3)
T = Q(454758, 10**10)
K = Q(378128, 10**6)
ETA = Q(1, 10**11)
L = 10**29
FIT = (
    (4547581670012854131191578, 759170852041891107),
    (4547580510346296454907596, 759170852437784893),
)
SCALE = 10**62


def log_unit(n, d):
    """Lower approximation to SCALE ln(n/d), absolute error below 400."""
    assert d <= n <= 2 * d
    a, b = n - d, n + d
    a2, b2 = a * a, b * b
    p = SCALE * a // b
    lo = 0
    for i in range(1, 145, 2):
        lo += p // i
        p = p * a2 // b2
    assert 2 * SCALE * 9 < 8 * 145 * 3**145
    assert 2 * 72 * (Q(9, 8) + 1) + 1 < 400
    return lo * 2


LN2 = log_unit(2, 1)


@cache
def log_int(x):
    """Lower integer approximation. Error less than 10^6 scaled units."""
    e = x.bit_length() - 1
    assert 0 <= e < 2000
    return LN2 * e + log_unit(x, 2**e)


def u(x):
    return prod(F[j] for j in x)


def zeta(x):
    return sum(
        N[i] * prod(F[j] for r, j in enumerate(x) if k != r) for k, i in enumerate(x)
    )


def v(w):
    return prod(F[i] + F[j] for i, j in w)


def shift(w):
    return sum(
        (N[j] - N[i]) * prod(F[b] for r, (_, b) in enumerate(w) if k != r)
        for k, (i, j) in enumerate(w)
        if j >= 2
    )


def words(c):
    return product(*(tuple(product(p, sorted(set(SITES) - set(p)))) for p in c))


@cache
def aux(w, adjust):
    # Here w contains signed marks in local coordinates.
    h = Q()
    for ds in product((0, 2, 3), repeat=3):
        m = sum(d != 0 for d in ds)
        if m:
            h += (
                (Q(4054651, 10**7) * sum(ds) - 1)
                / (2**m - 1)
                * prod(
                    {0: Q(1, 12), 2: f - Q(1, 2), 3: g + Q(1, 3)}[d]
                    for (f, g), d in zip(w, ds)
                )
            )
    r = prod(a + b for a, b in w) - Q(1, 216)
    return 1 - T * h + adjust * T * Q(3, 10000) * r


def raw_aux(w, sigma, adjust):
    return aux(tuple((s * F[i], s * F[j]) for (i, j), s in zip(w, sigma)), adjust)


def raw_main(w, s, tilt):
    return 1 + s * (T * K * v(w) + tilt * 5 * ETA * shift(w))


def template(adjust, tilt):
    w = [(v(x), raw_main(x, 1, tilt)) for x in words(((3, 4),) * 3)]
    t = [(v(x), raw_aux(x, (1, 1, 1), adjust)) for x in words(((0, 4),) * 3)]
    assert all(sum(j for i, j in h) == 216 for h in (w, t))
    b = lcm(*(j.denominator for i, j in w + t), ETA.denominator)
    m, z = [int(b * sum(i * j for i, j in h)) for h in (w, t)]
    assert Q(m, b * 216) == T * K * Q(8, 27) and z > 0
    return b, m, z


def build(adjust, tilt):
    b, m, z = template(adjust, tilt)
    pden = 216 * 108 * (z + m) * b
    rows = Counter()
    cells = {s: [Counter() for _ in CLASSES] for s in (1, -1)}
    priors = {}
    pair_counts = Counter()
    for s in (1, -1):
        prior = priors[s] = Counter()
        types = Counter()
        for c in product(EDGES, repeat=3):
            sigma = tuple(F[i] + F[j] for i, j in c)
            main = all(i >= 2 for i, j in c)
            if not main and prod(sigma) != -s:
                continue
            types[main] += 1
            row = defaultdict(Counter)
            colsum = 0
            for w in words(c):
                raw = raw_main(w, s, tilt) if main else raw_aux(w, sigma, adjust)
                assert Q(999, 1000) < raw < Q(1001, 1000)
                val = b * raw
                assert val.denominator == 1
                a = (4 * z if main else m) * val.numerator
                if main:
                    assert Q(a, 16 * pden) > Q(1, 100000)
                colsum += a
                prior[tuple(tuple(sorted(e)) for e in w)] += a
                for x in product(*w):
                    i = INDEX[x]
                    e = tuple(u + v - r for (u, v), r in zip(w, x))
                    row[e][i] += a
                    cells[s][i][a] += 1
            assert colsum == (4 * z if main else m) * 216 * b
            assert len(row) == 125
            for e, r in row.items():
                rows[s, tuple(sorted(r.items()))] += 1
            if main and s == 1:
                for i, j in EDGES:
                    if (i in c[0]) == (j in c[0]):
                        pair_counts[i, j] += 4 * (3 if i in c[0] else 2)
        assert types == {True: 27, False: 108}
    assert min(pair_counts[p] for p in EDGES) >= 72
    assert priors[1] == priors[-1] and sum(priors[1].values()) == pden
    assert len(priors[1]) == 1000 and min(priors[1].values()) > 0
    assert sum(rows.values()) == 270 * 125
    assert sum(sum(c.values()) for arr in cells.values() for c in arr) == 270 * 216 * 8
    assert 27 * 1001 * 1001 < 32 * 999 * 999
    return rows, cells, priors[1], pden


def score(table, tau, xi):
    """Exact integer masses with row and cell sums kept separately."""
    rows, cells, _, pden = table
    den = 16 * pden * L
    beta = [tau * u(x) + xi * zeta(x) for x in CLASSES]
    assert max(map(abs, beta)) * 1000 < L
    y = total = 0
    g = [0] * len(CLASSES)
    for (s, items), count in rows.items():
        mass = sum(a * (L + s * beta[i]) for i, a in items)
        t = log_int(mass) * count
        total += mass * count
        y += mass * t
        for i, a in items:
            g[i] += s * a * t
    assert total == den
    for s, arr in cells.items():
        for i, c in enumerate(arr):
            for a, mul in c.items():
                mass = a * (L + s * beta[i])
                t = log_int(mass) * mul
                total -= mass * mul
                y -= mass * t
                g[i] -= s * a * t
    assert total == 0
    delta = 2 * y - 3 * log_int(6) * den
    err = 5 * den * 10**6
    bounds = [
        Q(v, 2 * d * den) for v in (delta - err, delta + err) for d in (LN2, LN2 + 400)
    ]
    assert max(bounds) - min(bounds) < Q(1, 10**53)
    grad = (Q(sum(map(abs, g)), 16 * pden) + 2 * 10**6) / SCALE
    return min(bounds), max(bounds), grad


def preparation(table):
    _, _, prior, den = table
    for e in EDGES:
        visits = Counter(tuple(sorted(g[j] for j in e)) for g in permutations(SITES))
        assert visits == dict.fromkeys(EDGES, 12)
    assert Q(1000 * 12**3 * sum(prior.values()), den * 120**3) == 1
    survivors = Counter()
    for w, a in prior.items():
        for x in product(*w):
            survivors[x] += a
    assert len(survivors) == 125 and sum(survivors.values()) == 8 * den
    r = sum(a * (log_int(8 * den) - log_int(a)) for a in survivors.values())
    bound = Q(r + 8 * den * 10**6, 8 * den * LN2) - 3
    assert bound < Q(392493, 100000)
    return bound


def tied(tau, xi, grad):
    profile = [tau * u((i, 0, 0)) + xi * zeta((i, 0, 0)) for i in SITES]
    assert min(abs(profile[i] - profile[j]) for i, j in EDGES) * 10**12 > 7 * L
    assert grad < Q(6, 10**28)
    assert Q(999**2, 4 * 1001**2) * Q(1000, 1001) > Q(1, 5)
    cost = 72 * Q(2, 100000) * 2 * Q(7, 5 * 10**12) ** 2
    assert cost - 2 * grad > Q(4, 10**27)


def disclosure(tau, xi):
    assert 0 < 10000 * (tau + 9 * xi) < L
    for x in ORIENT:
        # Refining a branch by a coin or a named marked pair.
        hidden = tau * u(x)
        for i in range(3):
            for j, power in ((2, 1), (3, 2)):
                hidden += (
                    xi
                    * power
                    * ((x[i] == j) - (x[i] == 4))
                    * prod(F[k] for r, k in enumerate(x) if r != i)
                )
        assert hidden == tau * u(x) + xi * zeta(x)
        assert sum(L + s * hidden for s in (-1, 1)) == 2 * L
    assert (L + tau) ** 2 != (L - tau) ** 2


def display(label, result):
    lo, hi, _ = result
    print(label, "in 10^-35 bits", lo * 10**35 // 1, -(-hi * 10**35 // 1))


def main():
    for adjust in (0, 1):
        print("Auxiliary adjustment", adjust)
        tau, xi = FIT[adjust]
        table = build(adjust, 1)
        print("Prepared H(X) minus 3, bits, below", float(preparation(table)))
        disclosure(tau, xi)
        result = score(table, tau, xi)
        display("Five names", result)
        lo, hi, grad = result
        print("Gradient l1 upper, nats", float(grad))
        tied(tau, xi, grad)
        assert lo > Q(478098509, 10**22)
        if adjust:
            assert lo > Q(4780987040172, 10**26)
        without = score(table, tau, 0)
        display("Suppress neutral term", without)
        assert lo - without[1] > Q(4, 10**23)
        reversed_term = score(table, tau, -xi)
        assert reversed_term[1] < without[0]
        display("Reverse neutral term", reversed_term)
        for a, b in ((0, 0), (-tau, -xi)):
            loss = score(table, a, b)
            assert loss[1] < 0
            display("Fair coin" if not a else "Reverse all", loss)
        binary = build(adjust, 0)
        assert table[2:] == binary[2:]
        simple = score(binary, int(T * L), 0)
        display("Retuned binary", simple)
        assert hi < simple[0] < simple[1] < Q(478099, 10**19)
        assert simple[0] > Q(4780986057, 10**23)
        if not adjust:
            uncorrected = simple[1]
        else:
            assert lo > uncorrected
    assert 2 * 10**44 * Q(1, 10**20) ** 2 / 25 == 800


if __name__ == "__main__":
    main()
