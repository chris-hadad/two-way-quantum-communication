"""Independent rational bounds for the corrected prefix, physical comparison and costs."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@lru_cache(None)
def mantissa(x):
    assert 1 <= x <= 2
    u = (x - 1) / (x + 1)
    p = sum(2 * u**j / j for j in range(1, 50, 2))
    return p, p + 2 * u**51 / (51 * (1 - u * u))


L2, U2 = mantissa(Q(2))


@lru_cache(None)
def loglo(n):
    x = Q(n)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if Q(2) ** k > x:
        k -= 1
    return mantissa(x / (Q(2) ** k))[0] + k * (L2 if k >= 0 else U2)


def loghi(x):
    return -loglo(1 / Q(x))


def binary(x, y, log):
    return sum(u * log(u / v) for u, v in ((x, y), (1 - x, 1 - y)) if u)


def h_up(x):
    return sum(-p * loglo(p) for p in (x, 1 - x) if p)


def a_lower(z):
    return (z * loglo(z) - z + 1) / (z - 1) ** 2 if z != 1 else Q(1, 2)


def check_prefix():
    rho = Q(".16")

    def edge(s):
        return binary((2 + s) / 3, Q(".8"), loglo) / rho - binary(s, Q(".4"), loghi)

    def low(s):
        z = 2 * (1 - s) / (2 + s)
        return 2 * z * a_lower(1 + 2 * z) / 3 + a_lower(Q(3, 2)) / 12

    pieces = [
        (Q(a), Q(b))
        for a, b in (
            (".208", "1"),
            (".08", ".3"),
            (".03", ".1"),
            (".01575", ".05"),
            (".00674", ".02"),
            (".00366", ".01"),
            ("0", "0"),
        )
    ]
    points = [Q(0)] + [(u - x) / (v - y) for (u, v), (x, y) in zip(pieces, pieces[1:])]
    assert points == sorted(set(points))
    assert points[-1] < 2 * rho / (1 - rho) < Q(".4")
    for s in points:
        assert edge(s) + max(a - b * s for a, b in pieces) > Q(".000014")
    assert Q(5, 6) >= 2 * loghi(Q(3, 2))
    assert low(Q(1, 2)) >= rho * Q(5, 6)
    for i in range(250, 500):
        u, v = Q(i, 500), Q(i + 1, 500)
        b = low(v) / rho
        debt = max(Q(0), loghi(Q(3, 2)) - b / 2, loghi(3) - 2 * b)
        assert edge(u) > (1 - u) * debt
    # A real column observing membership in L rules out the uncompensated claim.
    assert edge(Q(0)) < 0
    assert binary(Q(2, 3), Q(4, 5), loghi) < Q(".09539") * loglo(Q(5, 3))
    print("Prefix with seven linear terms and the three uniform supports passed")


def physical():
    c = Q(5, 6) * loghi(3)
    c_low = Q(5, 6) * loglo(3)
    delta = loghi(Q(5, 2)) - c_low
    assert Q(".00078049131") < loglo(Q(5, 2)) - c < delta < Q(".00078049132")
    assert c_low / U2 > Q("1.32080208")
    eps = Q(".0036")
    for rho, fraction, y, margin in [
        (".095", ".0109", "1.320790", ".000011179"),
        (".16", ".08437", "1.320699", ".00009267665"),
    ]:
        price = Q(rho) * Q(".0021488") + (1 - Q(rho)) * Q(".000895")
        spare = price - Q("1.285") * delta
        assert spare > Q(margin) + Q("2e-12")
        assert spare > Q(fraction) * (price + eps * delta)
        upper = (c - spare / Q("1.2886")) / L2
        assert upper < Q(y)
        if rho == ".16":
            assert spare > Q(".000092676657")
            assert spare / Q("1.2886") > Q(".000071920423")
            assert price == Q(".001095608")
            assert 2 * upper / 5 < Q(".528280")
            assert loghi(3) / (8 * L2) + upper / 4 < Q(".528295")
            assert loglo(3) / (3 * U2) > Q(".5283208")
        print("Prefix", rho, "mixed fraction", fraction, "upper bits", y)
    assert loghi(10) / 33000 < Q(".00007192")
    assert h_up(Q("5e-6")) < Q(".00006604")
    p = Q(".0000064")
    s = Q(".4") + Q(".6") * p
    assert loglo(s / p) + Q(".4") * loglo((s - p) / s) > c
    assert c_low * p + (1 - p) * Q(".00007192") - s * h_up(p / s) > Q("7e-7")
    assert -loglo(Q("1e-12") / 2) + (1 + eps) * loghi(5) < 32
    assert -loglo(1 - Q("1e-12")) < Q("2e-12")
    # Balanced perturbation with positive probability on all ten pairs
    d = Q("3e-6")
    p0 = Q(".8")
    ordinary = (p0 - 2 * d) / (1 - d)
    t = d / (1 - d)
    assert (ordinary - p0) ** 2 / (p0 * (1 - p0)) == 9 * t * t
    assert Q(".4") - ordinary / 2 == Q(".6") * t
    assert loghi(5) + eps * c + Q(".01") * Q(".4") < Q("1.62")
    assert loghi(4) + eps * c + Q(".0315") + Q(".01") * Q(".4") < Q("1.62")
    assert sum(Q(1, f) for f in [1, 1, 2, 6, 24]) > Q("2.7")
    err = (
        Q("1.085") * 9 * t * t
        + Q(".006") * t
        + d * (5 * Q("1.62") + Q("2.5") * loghi(Q("2.5")) + Q(50, 27))
    )
    loss = (1 - d) * (Q(".00009267665") - err) / Q("1.2886") + c_low * d - h_up(d)
    assert loss > Q(".00000499")
    print("Positive support at 3e-6, lower gap in nats times 10^9", int(loss * 10**9))
    # The exact orientation experiment using all five individual sites
    assert eps * (c - Q(5, 4) * L2) < Q(".000178")
    assert -Q(1, 5) * loghi(Q(1, 5)) - Q(4, 5) * loghi(Q(4, 5)) - Q(2, 5) * U2 > Q(
        ".22"
    )
    assert loglo(Q("2.5")) - (Q(4, 5) * Q(5, 4) * U2) > Q(".22")
    assert 15**3 * 2**20 > 3**20
    assert loglo(3) ** 2 * 2 * Q(".6") * Q(".00375") > (3 * (c - loglo(6) / 2)) ** 2
    # A failure of mean error alone. The rank is 2^(n^2) at probability 1/n.
    for n in (100, 1000, 10000):
        assert Q(1, n) * (n * n) == n
    for val, direct, split in [
        ("3.672591562", ".489679", ".504170"),
        ("3.658540624", ".487806", ".502999"),
        ("3.669212294", ".489229", ".503889"),
        ("3.796580754", ".506211", ".514503"),
    ]:
        assert 2 * Q(val) / 15 < Q(direct)
        assert loghi(3) / (8 * L2) + Q(val) / 12 < Q(split)
    # Back off to a common target on the actual fixed-prior late witnesses.
    n = 300000
    k = 1065000
    gap = Q("3.65854") - Q(k + 1, n)
    assert gap > 0 and 2 * n * gap * gap / 144 > 49
    print("Both slopes and finite concentration exponent above 49 passed")


def five():
    # One-cut zero-cost context even with all five sites distinguished as inputs.
    sites = range(5)
    pairs = tuple(combinations(sites, 2))
    mass = {}
    for a in pairs:
        if 0 in a:
            cuts = [(0,)]
        else:
            cuts = [
                q for q in combinations(range(1, 5), 2) if len(set(q) & set(a)) == 1
            ]
        for x in a:
            e = sum(a) - x
            for r in cuts:
                assert (x in r) != (e in r)
                mass[(x, e, r, x == 0)] = Q(1, 20 * len(cuts))
    assert sum(mass.values()) == 1
    # Active pair outcomes at a fixed e and fixed cut are flat on two,
    # the inactive loss leaves all four, the other report is pure product.
    for x, e, r, flag in mass:
        row = [k for k in sites if (k, e, r, flag) in mass]
        assert len(row) == (1 if flag else 4 if not e else 2)
        assert len({mass[(k, e, r, flag)] for k in row}) == 1
    print("Five individual sites, complementary columns and rank test passed")


def coupled_cuts():
    # With mixed pairs only, a shared selector changes the posterior at fixed reports.
    def part(edge, selector):
        high, low = edge
        if high == 1:
            return (0, low)
        options = [k for k in (2, 3, 4) if k != low]
        return (0, options[selector])

    mixed = [(i, j) for i in (0, 1) for j in (2, 3, 4)]
    possible = [
        (edge, first, last)
        for edge in mixed
        for first in (0, 1)
        for last in (0, 1)
        if part(edge, first) == (0, 4) and part((0, 2), last) == (0, 3)
    ]
    assert {a for a, _, _ in possible} == {(0, 2), (0, 3), (1, 4)}
    assert [(a, first) for a, first, last in possible if first == last] == [((1, 4), 0)]
    print("A shared reply coin can force the earlier mixed pair")


if __name__ == "__main__":
    check_prefix()
    physical()
    five()
    coupled_cuts()
