"""Four stochastic answers on five flags. Run python3 -IBS five.py."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import isqrt
from collections import Counter

if not __debug__:
    raise SystemExit("Enable assertions.")

# Prefix and column price units, followed by a finer matrix unit.
UNIT = 4000
S = 10**8
N = 16384
MID = 5 * N // 2
CAP = 21 * N
B = 10**15
stats = Counter()


# Each row gives five cumulative price bounds on a descending probability vector.
FORMS = (
    (-1, -3, -5, -7, 228),
    (29, 58, 86, -13, 176),
    (77, 97, 138, -25, 280),
    (88, 136, 118, -32, 20),
    (139, 132, 144, -35, 72),
    (139, 151, 122, -43, 124),
    (185, 146, 117, -49, 20),
    (189, 114, 39, -37, -240),
    (207, 137, 58, -39, -136),
    (221, 136, 44, -48, -32),
    (235, 130, 24, -82, -188),
    (258, 111, 27, -57, -84),
    (293, 90, 15, -60, -136),
)
PRICES = {
    (): ((-163, 45, 46, 46, 46),),
    (1,): ((-152, 4, 4, 4, 108),),
    (1, 1): ((-143, -40, -40, 69, 70),),
    (2,): ((-172, -29, -29, -28, 174),),
    (1, 1, 1): ((-122, -84, 23, 23, 24),),
    (2, 1): ((-93, -92, -92, 24, 117),),
    (3,): ((-118, -75, -75, -74, 206),),
    (1, 1, 1, 1): ((-163, -7, -6, -6, -6),),
    (2, 1, 1): ((-150, -52, -51, -16, 81), (-152, -56, -20, -16, 56)),
    (2, 2): ((-143, -143, -42, 70, 70),),
    (3, 1): ((-147, -84, -84, -27, 154),),
    (4,): ((-106, -106, -106, -105, 235),),
    (2, 1, 1, 1): ((-154, -68, -49, -33, 64),),
    (2, 2, 1): ((-123, -88, -67, 3, 35),),
    (3, 1, 1): ((-97, -97, -79, -70, 103),),
    (3, 2): ((-184, -92, -92, 16, 112),),
    (4, 1): ((-203, -76, -75, -75, 189),),
    (5,): ((-116, -116, -116, -116, 224),),
}


def marked_orders():
    assert len(FORMS) == 13 and all(len(a) == 5 for a in FORMS)
    assert all(v <= 293 * i for q in FORMS for i, v in enumerate(q, 1))
    parts = {
        a[::-1]
        for n in range(5)
        for a in combinations_with_replacement(range(1, 6), n)
        if sum(a) <= 5
    }
    assert set(PRICES) == parts
    for groups, bases in PRICES.items():
        m = sum(groups)
        assert all(
            len(base) == 5 and max(base) <= 235 and sum(base) == 20 - 52 * m
            for base in bases
        )
        patterns = sorted({p for base in bases for p in permutations(base)})
        owners = tuple(i for i, k in enumerate(groups) for _ in range(k)) + (-1,) * (
            5 - m
        )

        def legal(p, i, j, t):
            # Largest marked components, possible runner-up, least at j.
            if owners[j] == i and groups[i] != 5:
                return False
            left = [p[z] + 104 for z in range(5) if owners[z] == i and z != j]
            mid = [p[z] for z in range(5) if owners[z] != i and z not in (j, t)]
            arr = (
                sorted(left, reverse=True)
                + ([] if t < 0 else [p[t]])
                + sorted(mid, reverse=True)
                + [p[j] + 104 * (owners[j] == i)]
            )
            assert len(arr) == 5
            a, b, c, d, e = arr
            return any(
                a <= A
                and a + b <= B
                and a + b + c <= C
                and a + b + c + d <= D
                and a + b + c + d + e <= E
                for A, B, C, D, E in FORMS
            )

        masks = []
        for i in range(4):
            states = []
            for j in range(5):
                if owners[j] == i and groups[i] != 5:
                    continue
                choices = range(5) if groups in ((3, 1), (4, 1)) and i == 1 else (-1,)
                for t in choices:
                    if t >= 0 and (owners[t] == i or t == j):
                        continue
                    states.append(
                        sum(1 << a for a, p in enumerate(patterns) if legal(p, i, j, t))
                    )
            assert states
            masks.append(states)
        for a, b, c, d in product(*masks):
            assert a & b & c & d, (groups, a, b, c, d)
            stats["orders"] += 1
    print(
        "Marked partitions",
        len(parts),
        "orders",
        stats["orders"],
        "linear bounds",
        len(FORMS),
        flush=True,
    )


def eup(x):
    x = F(x)
    if x < 0:
        return 1 / elo(-x)
    assert x <= 4
    s = t = F(1)
    for j in range(1, 43):
        t *= x / j
        s += t
    return s + t * x / 43 / (1 - x / 44)


def elo(x):
    x = F(x)
    if x < 0:
        return 1 / eup(-x)
    assert x <= 4
    s = t = F(1)
    for j in range(1, 43):
        t *= x / j
        s += t
    return s


def ceil(v):
    return -(-v.numerator // v.denominator)


T = F(13, 4)
EM = int(S * (1 - T * eup(1 - T)))


def tangent(i):
    a = F(i, 100)
    hi = eup(a - T)
    z = T / a
    den = (F(isqrt(ceil(z * B * B)) + 1, B) - 1) ** 2
    w = min(a, (a + (1 - a) * z - z * hi) / den)
    out = a - T * hi / a
    assert 0 <= out <= a and 0 <= w <= a and w < 2 * a * (2 - a)
    d = ceil(B * eup(1 - a))
    return i, d, ceil(B * (a - w)), ceil(B * (a - out))


TABLE = tuple(tangent(i) for i in range(45, 156))


@lru_cache(None)
def single(x, y, k):
    """Return mask, internal and omitted lower coefficients, in units of S."""
    # Maximize the certified coefficient on the mask direction.
    best = (-1, 0, 0)
    for i, d, u, w in TABLE:
        h = x if i <= 100 else y
        den = 100 * h * B + (i - 100) * d * k * N
        if den <= 0:
            continue
        p = S * h * i * d
        a = S - (p * i + 100 * den - 1) // (100 * den)
        if a < best[0]:
            continue
        o = S - (p * u + B * den - 1) // (B * den)
        v = S - (p * w + B * den - 1) // (B * den)
        best = max(best, (a, o if k > 1 else S, v))
    assert 0 <= best[0] <= min(best[1:])
    return best


ORDERS = tuple((k, ell) for k in range(1, 5) for ell in range(1, 6 - k))
INDICES = tuple((i, j) for i in range(1, 6) for j in range(i, 6))
BASE = tuple(i * 12 * S for i, j in INDICES)
FEE = tuple(tuple(12 * (S // UNIT) * p[i - 1] for i, j in INDICES) for p in FORMS)
MX = tuple(map(max, zip(*FEE)))


@lru_cache(None)
def form(x, y, k, ell):
    """Ordered quadratic on the five prefix indicators. Matrix scale is 12 S."""
    if x >= 11 * N:
        return S, BASE
    a, r, u = single(x, y, k)
    b, s, v = single(x, y, ell)
    r = min(r, s)
    if k == 1:
        a = min(a, EM)
    if ell == 1:
        b = min(b, EM)
    if k + ell < 5:
        w = min(u, v, EM)
        a, b = min(a, w), min(b, w)
        if k > 1:
            r = min(r, (k * w - a) // (k - 1))
        if ell > 1:
            r = min(r, (ell * w - b) // (ell - 1))
        w = min(r, w)
    else:
        w = r
    a, b = min(a, r), min(b, r)
    assert min(a, b, r, w) >= 0
    c = 12 * (r - a) // k
    d = 12 * (r - b) // ell

    def val(i, j):
        return (
            12 * (i * r + max(0, i - k - ell) * (w - r))
            - c * min(i, k) * min(j, k)
            - d * max(0, min(ell, i - k)) * max(0, min(ell, j - k))
        )

    return min(a, b, w), tuple(val(i, j) for i, j in INDICES)


def copositive(a):
    # Discard variables with only nonnegative interactions.
    n = len(a)
    sel = [i for i in range(n) if min(a[i]) < 0]
    if not sel:
        return True
    if len(sel) < n:
        a = [[a[i][j] for j in sel] for i in sel]
        n = len(a)
    if any(a[i][i] <= 0 for i in range(n)):
        return False
    if n == 2:
        return a[0][0] * a[1][1] >= a[0][1] ** 2
    k = min(range(n), key=lambda i: sum(x > 0 for x in a[i]))
    v = [i for i in range(n) if i != k]
    # Minimize over the discarded variable on the entire real line.
    b = [[a[k][k] * a[i][j] - a[k][i] * a[k][j] for j in v] for i in v]
    if copositive(b):
        return True
    if all(a[k][i] <= 0 for i in v):
        return False
    # Alternative sufficient test. Dropping the positive cross terms
    # at a row can help when the real-line minimizer is negative.
    for k in range(n):
        v = [i for i in range(n) if i != k]
        if all(a[k][i] <= 0 for i in v):
            continue
        b = [
            [a[k][k] * a[i][j] - min(a[k][i], 0) * min(a[k][j], 0) for j in v]
            for i in v
        ]
        if copositive(b):
            return True
    return False


def check(t, u, p, P):
    if t + u == 0:
        return True
    if (t * p[0] + u * P[0]) * UNIT >= 293 * (t + u) * S:
        return True
    v = [t * a + u * b for a, b in zip(p[1], P[1])]
    if all(a >= (t + u) * b for a, b in zip(v, MX)):
        return True
    for q in FEE:
        if all(a >= (t + u) * b for a, b in zip(v, q)):
            continue
        mat = [[0] * 5 for _ in range(5)]
        for a, b, (i, k) in zip(v, q, INDICES):
            mat[i - 1][k - 1] = mat[k - 1][i - 1] = a - (t + u) * b
        stats["matrices"] += 1
        if not copositive(mat):
            return False
    return True


def rect(x, y, X, Y, k, ell, K, L):
    # Extreme two-point weights suffice throughout a rectangle.
    stats["boxes"] += 1
    p = form(x, y, k, ell)
    P = form(X, Y, K, L)
    if check(X - MID, MID - x, p, P) and check(Y - MID, MID - y, p, P):
        return
    if max(y - x, Y - X) <= 1:
        print(
            "failed", x / N, y / N, X / N, Y / N, k, ell, K, L, p, P, stats, flush=True
        )
        raise AssertionError
    if y - x >= Y - X:
        m = (x + y) // 2
        rect(x, m, X, Y, k, ell, K, L)
        rect(m, y, X, Y, k, ell, K, L)
    else:
        m = (X + Y) // 2
        rect(x, y, X, m, k, ell, K, L)
        rect(x, y, m, Y, k, ell, K, L)


def constants():
    assert UNIT == 4000 and S % UNIT == 0 and MID * 2 == 5 * N and CAP == 21 * N
    assert T == F(13, 4) and 4 * eup(1) < 11 and EM > 0
    assert 11 * N < CAP and N % 4 == 0
    # Physical box payment at five flags.
    scale = F(5, 2) ** 5
    tau = F(807, 50)
    assert (scale - 17) / 5 <= tau and 3 * 3 < tau
    assert eup(1 + ((scale - 17) / tau - 1) / 17) < 4
    u = F(17, 21)
    # log(u) >= 1 - 1/u would be too loose. Use three positive terms
    # and an upper geometric tail for log(1/u).
    z = (1 - u) / (1 + u)
    assert 1 - u - u * 2 * (z + z**3 / 3 + z**5 / 5 + z**7 / (7 * (1 - z * z))) > F(
        14, 1000
    )
    price = F(1, 1000)
    slope = F(26, 1000)
    assert 4 / F(UNIT) == price and F(104, UNIT) == slope and F(52, UNIT) == slope / 2
    assert price + slope / 2 == F(14, 1000)
    # The imported five-flag price has f=.0162, lambda=1-f, M/32=12.8/3125.
    f, refund = F(162, 10000), F(4096, 10**6)
    assert refund == F(128, 31250)
    w = 1 - (price + slope / 2) / 2
    total = 1 + 2 * tau / 37 + w * slope / f
    gap = w * (price + slope * (1 - 2 * refund / f)) / total
    extra = w * (slope + F(235, UNIT)) / total
    assert gap > F(39685, 10**7) and extra < F(2428, 100000)
    floor = gap - extra / 400
    assert floor > F(39078, 10**7)
    assert elo(6 * F(3905, 10**6)) > F(5, 2) ** 30 / 3**25
    print("Deficit lower line", gap, "minus", extra, "times omitted mass")


def run():
    constants()
    marked_orders()
    step = N // 4
    for x in range(0, MID, step):
        for X in range(MID, 11 * N + 1, step):
            for (k, ell), (K, L) in product(ORDERS, ORDERS if X < 11 * N else [(1, 1)]):
                rect(x, x + step, X, X + step if X < 11 * N else CAP, k, ell, K, L)
    print("Intervals", stats["boxes"], "matrix checks", stats["matrices"])


if __name__ == "__main__":
    run()
