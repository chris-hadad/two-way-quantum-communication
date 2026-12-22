"""Check the entropy prices for two saved blocks and a variable preparation."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Enable assertions and omit arguments")


# All logarithms are bounded by rational intervals. Use base two for yields.
SCALE = 10**42


def ln_interval(n, d):
    """Enclose ln(n/d) in units of 1/SCALE for 1 <= n/d <= 2."""
    assert 0 < d <= n <= 2 * d
    u, v = n - d, n + d
    lo, hi = u * SCALE // v, -(-u * SCALE // v)
    lower = upper = 0
    for j in range(1, 102, 2):
        lower += 2 * lo // j
        upper -= -2 * hi // j
        lo, hi = lo * u**2 // v**2, -(-hi * u**2 // v**2)
    # Twice the omitted odd series is at most (9/4) * (1/3)^103.
    assert 9 * SCALE < 4 * 3**103
    return lower, upper + 1


LN2_LO, LN2_HI = ln_interval(2, 1)


@cache
def surprise(p):
    """Enclose -log2(p) after exact removal of a power of two."""
    assert 0 < p <= 1
    n, d = p.denominator, p.numerator
    k = n.bit_length() - d.bit_length()
    if d << k > n:
        k -= 1
    lo, hi = ln_interval(n, d << k)
    return k + Q(lo, LN2_HI), k + Q(hi, LN2_LO)


def show(label, lo, hi):
    """Print endpoints rounded outwards to 14 places."""
    assert 0 <= lo <= hi and hi - lo < Q(1, 10**30)
    d = 10**14

    def render(k):
        return f"{k // d}.{k % d:014d}"

    print(label, render(lo * d // 1), render(-(-hi * d // 1)))


COLORS = range(3)
WORDS = tuple(product(COLORS, repeat=2))
PLUS = ((1, 2), (2, 0), (0, 1))
MINUS = tuple(x[::-1] for x in PLUS)
OMISSIONS = PLUS + MINUS
P = Q(2, 3)
NAMES = Q(4, 3)


def compatible(a, x):
    return all(i != j for i, j in zip(a, x))


def rows_and_silence():
    """Check every cut and orientation, then the silent product forecast."""
    rows = defaultdict(dict)
    choices = {}
    for a in OMISSIONS:
        choices[a] = [r for r in WORDS if compatible(a, r)]
        assert len(choices[a]) == 4
        for r, u in product(choices[a], repeat=2):
            v = tuple(3 - c - x for c, x in zip(a, u))
            assert u not in rows[r, v]
            rows[r, v][u] = a
    assert Counter(map(len, rows.values())) == {1: 48, 2: 15, 3: 6}
    products = Counter()
    for (r, v), row in rows.items():
        weights = {a: 1 + int(r in MINUS and a == r[::-1]) for a in row.values()}
        for u, a in row.items():
            products[a, r] = (products[a, r] or 1) * Q(
                sum(weights.values()), weights[a]
            )
            if v[0] == v[1]:
                assert len(row) == 1 + int(r == v)
                continue
            k = 3 - sum(v)
            diag = (k, k)
            off = set(row) - {diag}
            if u == diag:
                assert a == v[::-1] and bool(off) == (r != diag)
            else:
                assert (v in PLUS) == (a in PLUS) == (u in PLUS)
                assert (diag in row) == (r in (a[::-1], v))
                assert (len(off) == 2) == (r == v)
    assert len(products) == 24
    assert all(t <= (6 if a in PLUS else 12) for (a, r), t in products.items())
    print("Color rows", len(rows), "silent products", len(products))
    return tuple(
        NAMES + surprise(Q(1, 6))[i] / 6 + surprise(Q(1, 12))[i] / 12 for i in (0, 1)
    )


def entropy(p, i):
    return p * surprise(p)[i] + (1 - p) * surprise(1 - p)[i]


def unrestricted_alphabet():
    plus, minus = Q(1, 5), Q(1, 2)
    pair = []
    for i in (0, 1):
        w = surprise(minus)[i] + 2 * surprise(1 - plus)[i]
        v = surprise(plus)[i] + 2 * surprise(1 - minus)[i]
        assert w < 2 < v
        pair.append(NAMES + (1 + P * w + (1 - P) * v) / 4)
    direct = [NAMES + (1 + Q(5, 3) * entropy(plus, i) + Q(4, 3)) / 4 for i in (0, 1)]
    assert max(pair[0], direct[0]) <= min(pair[1], direct[1])
    return pair


def tangents():
    # Intercept and slope at 9/20 of -x log2(1 - 2^(-x)).
    assert 1366**20 < 2**9 * 1000**20 < 1367**20
    assert surprise(Q(366, 1366))[1] < Q("1.901")
    assert Q(9, 20) ** 2 / Q(".366") < Q(".58")
    assert Q("1.901") - Q(9, 20) / Q(".367") < Q(".68")
    # Upper tangent to log2(1+y) - y at y = .44 on [0, 1].
    k = Q("1.44")
    for y in (0, 1):
        den = LN2_LO if 1 + y >= k else LN2_HI
        assert surprise(1 / k)[1] - y + (1 + y - k) * SCALE / (k * den) < Q(".09")
    assert 29 * (42 - 10) > 68 * 10
    assert 2 * 29 - 9 > 42 and 29 - 9 > 10
    assert 2 * 42 - 68 == 16 > 10


def binary_bound():
    tangents()
    r, t = Q(".163169"), Q(".143004")
    ref = [(r, t), ((P - r) / 2, (1 - P - t) / 2)]
    a = [1 - surprise(r / (r + t))[1 - i] for i in (0, 1)]
    b = [surprise(t / (r + t))[i] - 1 for i in (0, 1)]
    assert 0 < a[0] <= a[1] < min(Q(".1"), b[0])
    plus = [v / (P - u + v) for u, v in ref]
    minus = [u / (1 - P - v + u) for u, v in ref]
    assert min(surprise(1 - p)[0] for p in plus) > Q(".29")
    pair = []
    for i in (0, 1):
        # Index 0 is the chosen index. The other two indices have equal prices.
        dp = [surprise(p)[i] for p in plus]
        dm = [surprise(p)[i] for p in minus]
        bp = [surprise(1 - p)[i] for p in plus]
        bm = [surprise(1 - p)[i] for p in minus]
        w = [dm[0] + 2 * bp[1] - a[1 - i], dm[1] + sum(bp)]
        v = [dp[0] + 2 * bm[1] + b[i], dp[1] + sum(bm)]
        assert max(w) < Q("1.619128") < min(v) <= max(v) < Q("4.356001")
        pair.append(NAMES + (1 + P * max(w) + (1 - P) * max(v)) / 4)
    assert pair[1] < Q("2.216188")
    return pair


def main():
    delta = Q(1, 10**8)
    for tag, bounds, ceiling in (
        ("Silence", rows_and_silence(), "2.06290760"),
        ("Binary", binary_bound(), "2.216189"),
        ("Finite", unrestricted_alphabet(), "2.21747035"),
    ):
        show(tag + " main bound", *bounds)
        padded = [
            (1 - delta) * bounds[i] + 4 * delta + entropy(delta, i) for i in (0, 1)
        ]
        show(tag + " enlarged bound", *padded)
        assert bounds[1] < 4 and padded[1] < Q(ceiling)


if __name__ == "__main__":
    main()
