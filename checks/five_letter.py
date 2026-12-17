"""Five saved flags with positive likelihoods within 5% of their positive mean.

Run with python3 -BS. All acceptance tests use rational bounds.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def ceil(a, unit=10**18):
    assert isinstance(a, F)
    return F(-(-a * unit // 1), unit)


@lru_cache(None)
def eu(a):
    """Upper bound for exp(a) through degree 60 and a tail."""
    assert isinstance(a, F) and abs(a) < 8
    v = F(1)
    for j in range(60, 0, -1):
        v = 1 + a * v / j
    return ceil(v + F(1, 10**24))


@lru_cache(None)
def logu(a):
    """Upper bound for ln(a) using the odd powers through degree 53."""
    assert isinstance(a, F) and F(1, 32) <= a <= 32
    scale = 0
    while a > 2:
        a /= 2
        scale += 1
    while a < 1:
        a *= 2
        scale -= 1

    def raw(y):
        z = (y - 1) / (y + 1)
        return 2 * sum(z**n / n for n in range(1, 55, 2))

    return ceil(raw(a) + scale * raw(F(2)) + (abs(scale) + 1) * F(1, 10**25))


assert F(8**61, factorial(61)) / (1 - F(8, 62)) < F(1, 10**24)
assert 2 * F(1, 3) ** 55 / 55 / (1 - F(1, 9)) < F(1, 10**25)
ERR = F(1, 10**17)

P0 = F(369, 1000)
D = F(5, 2) ** 5
H = F("19.54")
R = F(".87")
V = F("4.8")
LO, HI = F(".92"), F("1.1")
assert logu((4 + eu(F("-.2"))) / 5) < -P0 / 10

EPS = F(".05")
G = F(".75")
Q = F("-.015")
A = G * (1 - EPS)
TH = 1 - G

# Lower and upper isolation frequencies and L are in thousandths.
# Each nested row is (support size, j present, p, w, r).
# The last three coefficients are in millionths.

# fmt: off
BANDS = [
    (0, 95, 0, [
        (1, 0, -27313,     0,      0),
        (2, 0, -27313,     0,      0),
        (3, 0,  19241,     0,      0),
        (4, 0, -27313,     0,  62176),
        (5, 1,    483,     0,      0),
    ]),
    (95, 104, 2, [
        (1, 0, -28167,  2100,      0),
        (1, 1, -32600, 15058,    299),
        (2, 0, -27736,  1050,      0),
        (2, 1, -32600, 14664, -35747),
        (3, 0,  18983,   700,      0),
        (3, 1,  19216,     0,     16),
        (4, 0, -27313,     0,  64476),
        (4, 1,   -263,     0, -57132),
        (5, 1, -16964,   840, -82636),
    ]),
    (104, 126, 9, [
        (1, 0, -31389,  9450,      0),
        (1, 1, -32600, 16757,      0),
        (2, 0, -29275,  4725,      0),
        (2, 1, -32600, 15178, -31903),
        (3, 0,  18079,  3150,      0),
        (3, 1,  19131,     0,     -7),
        (4, 0, -26314,     0,  69983),
        (4, 1,  -1191,     0, -59763),
        (5, 1, -18749,  3780, -83305),
    ]),
    (126, 160, 22, [
        (1, 0, -34252, 15835,      0),
        (1, 1, -32600, 18080,      0),
        (2, 0, -32379, 11550,      0),
        (2, 1, -32600, 15354, -24733),
        (3, 0,  16400,  7700,      0),
        (3, 1,  18359,  1867,     -2),
        (4, 0, -16839,     0,  61009),
        (4, 1,  -2942,   872, -63381),
        (5, 1, -25165,  9240, -89794),
    ]),
    (160, 1000, 42, [
        (1, 0, -34170, 15187,      0),
        (1, 1, -32600, 15187,      0),
        (2, 0, -34430, 21000,      0),
        (2, 1, -34100, 15624, -13616),
        (3, 0,  13833, 14700,      0),
        (3, 1,  10712,  6850,     -4),
        (4, 0,   9125,  5938,      0),
        (4, 1,  -5684,  4440, -61043),
        (5, 1, -32358, 14636, -95894),
    ]),
]
# fmt: on


def check_floors():
    peak = F(".042")
    assert D <= 5 * H
    assert 1 - P0 + (1 + EPS) / (1 - EPS) < 2
    eta = (2 * peak - Q) / G + R / H
    bound = eu(1 + eta)
    assert V * (1 - EPS) / (1 + EPS) / HI >= bound and H / (4 * HI) >= bound
    assert V <= H / 4
    for h in [H, D]:
        assert 2 * (logu(h / (4 * HI)) - ERR - 1 - eta) >= R * (h / H - 1)


def minimum(c, g, zeta, a, lo, hi):
    """Lower bound for c + g*s + s*(a*(log(s)-1) - zeta) on [lo,hi]."""
    assert hi >= lo >= 0 and a >= 0
    assert a or not zeta
    if not a:
        return c + min(lo * g, hi * g)
    b = zeta - g
    if lo and b <= a * (logu(lo) - ERR):
        return c + lo * (a * (logu(lo) - ERR - 1) - b)
    if hi <= 32 and b >= a * logu(hi):
        return c + hi * (a * (logu(hi) - ERR - 1) - b)
    return c - a * eu(b / a)


def check():
    last = 0
    rows = []
    targets = [
        (132, 441468),
        (266, 433858),
        (266, 452465),
        (266, 510760),
        (266, 430696),
    ]
    assert len(BANDS) == len(targets)
    for (low, high, price, group), (count, target) in zip(BANDS, targets):
        band = []
        assert low == last and low < high and 0 <= price <= 42
        last = high
        L = F(price, 1000)
        nu = Q + L * P0
        u = nu - EPS * abs(nu)
        lam = (1 + EPS) * L
        expected = {
            (n, i)
            for n in range(1, 6)
            for i in ([0, 1] if L and n < 5 else [int(n == 5)])
        }
        assert {(x[0], x[1]) for x in group} == expected and len(group) == len(expected)
        for n, act, P, W, S in group:
            p, w, r = (F(x, 10**6) for x in (P, W, S))
            assert w >= 0
            if not price:
                assert not w and (r == 0 or (n == 4 and not act and r > 0))
            line = []
            sig = TH * logu((4 + eu(5 * w / TH)) / 5)
            assert logu(LO) < Q + F(5, 2) * p + sig - ERR, (n, act, P, W, S)
            assert Q + F(5, 2) * p + sig < logu(HI) - ERR
            for d in range(1, 5):
                c = (
                    -Q
                    - F(5, 2) * p
                    - sig
                    + r * (int(d == 1) - F(high if r > 0 else low, 1000))
                )
                for k in range(act, min(n, d - 1 + act) + 1):
                    other = n - k
                    if other > 5 - d:
                        continue

                    # An ordinary half uses its allowed fractions 0 and 1.
                    # A floor on a nonempty support is encoded by -1.
                    def v(size, slots):
                        return (
                            (-1, 1) if size == slots else ((-1, 0, 1) if size else (0,))
                        )

                    for y, z in product(v(k, d), v(other, 5 - d)):
                        t = int(y == 1) + int(z == 1)
                        marks = (k if y == -1 else 0) + (other if z == -1 else 0)
                        x = (
                            F(k)
                            if not act
                            else k - 1 + eu((lam * (1 + int(other > 0)) - n * w) / A)
                        )
                        h1 = h2 = u
                        g = p
                        # For absent j the adjustment is proportional to
                        # min(1-y,z) on ordinary halves. A floor has already
                        # covered the incident mass assigned to it.
                        if not act:
                            if d == 1:
                                g += w
                                h2 -= lam
                            elif y != 1:
                                h2 += min(0, n * w - lam)
                        # The floor is linear in the true total marked likelihood.
                        m = G * (marks - EPS * min(marks, n - marks)) / n
                        const = c + A * (n - marks) / n + m * (1 - R / LO)
                        slope = g + m * R / H
                        cap = H / LO
                        if marks == n:
                            cap = D / LO
                        elif (y == -1 and d == 1) or (z == -1 and d == 4):
                            cap = 2 / LO
                        zeta = (
                            (A * logu(x) - h1 if y == 1 else 0)
                            + (A * logu(F(other)) - h2 if z == 1 else 0)
                        ) / n
                        rate = A * t / n
                        # Revert to the actual probabilities on the central
                        # interval for all-active vertices in the listed cases.
                        improve = (
                            not act
                            and not marks
                            and (
                                (
                                    n == 4
                                    and (k, other, y, z) in [(0, 4, 0, 1), (2, 2, 1, 1)]
                                )
                                or (
                                    n == 2
                                    and price == 42
                                    and (k, other, y, z) in [(0, 2, 0, 1), (2, 0, 1, 0)]
                                )
                            )
                        )
                        if improve:
                            size = max(k, other)
                            left, right = F(4 * size, 5), F(5 * size, 4)
                            if n == 4:
                                left, right = F(3 * size, 4), F(7 * size, 5)
                            tilt = nu - L if d == 1 else nu
                            extra = F(0)
                            if n == 2 and not k and d > 1:
                                assert w == L / 2
                                extra = F(".00045")
                            value = min(
                                minimum(const, slope, zeta, rate, 0, left),
                                minimum(const, slope, zeta, rate, right, cap),
                                minimum(
                                    c + G,
                                    p + (w if d == 1 else 0),
                                    (G * (logu(F(size)) + extra) - tilt) / size,
                                    G / size,
                                    left,
                                    right,
                                ),
                            )
                        else:
                            value = minimum(const, slope, zeta, rate, 0, cap)
                        line.append((value, price, n, act, d, k, y, z))
            band += line
        assert len(band) == count and min(band)[0] >= F(target, 10**8)
        rows += band
        print(
            "band",
            low,
            high,
            "cases",
            len(band),
            "minimum x 10^8 rounded down",
            int(min(band)[0] * 10**8),
        )
    assert last == 1000
    return min(rows), len(rows)


def angular():
    # The scalar slope in the four- and two-name central regions.
    for _, _, price, _ in BANDS:
        L = F(price, 1000)
        for shift in (0, L):
            nu = Q + L * P0 - shift
            lo = 1 - logu(F(7, 5)) - nu / G
            hi = 1 - logu(F(3, 4)) + ERR - nu / G
            assert lo > 0 and hi < 2 * (1 - EPS) / (1 + EPS)
    tilt = Q + F(".042") * P0
    assert 1 - logu(F(5, 4)) - tilt / G > F(".77")
    assert 1 - logu(F(4, 5)) + ERR - tilt / G < F("1.23")

    # Multiply the quadratic bound on the log mean by 1-x^2.
    # Upper bound the result by .028*x - curvature*x^2 - r.
    # The curvature is concave in d.
    r = F(".00045")
    for d in [F(".77"), F("1.23")]:
        curvature = (
            d + F(".028") - (2 * d + F(".056") + 2 * r) ** 2 / (8 * (1 - EPS**2))
        )
        assert curvature > F(".464")
    assert F(".028") ** 2 < 4 * F(".464") * r


def example():
    """Check the translated two-cube example, in units of 1/9700."""

    def weight(x):
        if min(x) == max(x) == 2:
            return 20
        if max(x) <= 2:
            return 21
        if min(x) >= 2:
            return 19
        return 0

    table = {x: weight(x) for x in product(range(5), repeat=5)}
    assert sum(table.values()) == 9700
    assert sum(w > 0 for w in table.values()) == 485
    assert max(table.values()) == 21
    sizes = set()
    for i in range(5):
        for other in product(range(5), repeat=4):
            line = [table[other[:i] + (j,) + other[i:]] for j in range(5)]
            k = sum(w > 0 for w in line)
            sizes.add(k)
            for w in line:
                if w:
                    assert 19 * sum(line) <= 20 * k * w <= 21 * sum(line)
    assert sizes == {0, 3, 5}


if __name__ == "__main__":
    example()
    check_floors()
    angular()
    worst, n = check()
    f = F(".0043069")
    assert n == 1196 and worst[0] > f
    floor = (1 - eu(-f)) / F("1.084")
    ceiling = 5 * (logu(F(5, 2)) - F(5, 6) * (logu(F(3)) - ERR))
    assert floor > F(".0039646") > F(".003903") > ceiling
    print("Verified", n, "cases. The deficit exceeds .0039646 nats.")
