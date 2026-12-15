"""Directed arithmetic for the slopes, cut tests and a hidden comparison."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

U = 10**24
HALF = F(1, 2)


@cache
def part(q):
    assert 1 <= q <= 2
    t = (q - 1) / (q + 1)
    value = sum(2 * t**k / k for k in range(1, 60, 2))
    assert 2 * t**61 / (61 * (1 - t * t)) < F(1, U)
    return F(value * U // 1, U)


@cache
def ln(q):
    """Lower, with absolute error below 10^-20 on verified inputs."""
    q = F(q)
    assert q > 0
    k = q.numerator.bit_length() - q.denominator.bit_length()
    if q < F(2) ** k:
        k -= 1
    assert abs(k) < 1000
    return part(q / F(2) ** k) + k * part(F(2)) + min(k, 0) * F(2, U)


L2, L3 = ln(2), ln(3)
B, C, T = ln(6) / 2, ln(F(5, 2)), 5 * L3 / 6
EPS = F(1, 10**16)  # Covers the small linear combinations and log2 divisions.


def h(p):
    return -sum(x * ln(x) for x in [p, 1 - p] if x)


def rates():
    assert F(".0007804913") + EPS < C - T < F(".0007804914") - EPS
    assert (B - F(".7276") - F("17.9") * (C - B) / 25) / F("2.9") > F(".05298") + EPS
    assert (F("42.9") * T - F("41.9") * C - F(".7276")) / F("2.9") > F(".05351") + EPS
    assert F(".05351") > F(".07719") * L2 + EPS
    for name, deficit, cap in [
        ("singleton", F(".00689"), F("1.311988")),
        ("doublet", F(".00443"), F("1.315537")),
        ("two distinguished", F(".001626"), F("1.319583")),
        ("products", F(".000788"), F("1.320792")),
        ("triangle", (F(".0135") * C - F(".011528")) / F("1.0135"), F("1.320730")),
    ]:
        y = (C - deficit) / L2
        assert y + EPS < cap and cap + EPS < T / L2
        print(
            name, "bits and slopes below", float(cap), float(2 * cap / 5), float(L3 / (8 * L2) + cap / 4)
        )
    # Preparation, count and symmetric cylinder masses.
    for v in [F(0), F(1, 500), F(9, 100), F(1)]:
        assert sum(comb(2, i) * v**i * (1 - v) ** (2 - i) for i in range(3)) == 1
        assert 3 * v * (1 - v) ** 2 == 3 * v - 6 * v**2 + 3 * v**3
    assert 3 * comb(5, 2) == 30
    for name, ticks in [("dense", 363213281899), ("sparse", 381438516087)]:
        y = F(ticks, 3 * 10**11)
        assert y + EPS < B / L2
        print(name, "lower y and slopes", float(y), float(2 * y / 5), float(L3 / (8 * L2) + y / 4))
        for v in [F(1, 500), F(9, 100), F(1, 2)]:
            direct = (2 * v * (1 - v) * y + v * v * ln(10) / L2) / 5
            split = 3 * v * (1 - v) ** 2 * (L3 / (3 * L2) + 2 * y / 3) / 8
            print(float(v), float(direct), float(split), "reference", float(v * L3 / (3 * L2)))
    # Collected independent triples. Surprise in [0,8] bits on both.
    for ticks, target in [(363213281899, 350000), (381438516087, 370000)]:
        diff = 10**5 * F(ticks, 10**11) - (target + 1)
        power = 2 * diff**2 / (10**5 * 64)
        assert diff > 0 and power > (54 if target == 350000 else 40)
        print("target", target, "exponent", float(power))
    # One-bit conditional lower bound on the affine mismatch.
    k = F(1, 5) * F(16, 25) * (h(F(1, 4)) - L2 / 2)
    assert k / L2 > F(".03984359") + EPS
    assert 2 * F(3, 5) * k * L3**2 > F(".199") ** 2 + EPS
    assert 3 * (T - B) < F(".059") - EPS
    for u in (F(2, 5), F(4, 5)):
        info = u**3 * (L2 - h(F(9, 16)))
        assert (info < 3 * (C - T)) == (u == F(2, 5))
        print("preparation control", float(u), float(info / L2), float((C - info / 3) / L2))

    # Under the uniform component, an edge has mean sign of magnitude
    # 1, 1/2, or 0 with probabilities 1/5, 2/5 and 2/5. The
    # conditional sign distribution is determined by A in either law.
    def revealed(k):
        return L2 - h((1 + F(".999") / 2**k) / 2)

    uniform = sum(comb(3, k) * F(2**k, 125) * revealed(k) for k in range(4))
    mixed = F(".99") * F(2, 5) ** 3 * revealed(3) + F(".01") * uniform
    assert F(".0006483305") + EPS < mixed < F(".0006483307") - EPS < 3 * (C - T)


def combined():
    # In each triple j losses on their small sides: their survivors
    # choose the opposite sign twice at 3/10 each, or zero at 4/10.
    # Other positions choose either isolated name with equal weights.
    one = []
    for j in range(4):
        rows = [(F(3, 10), F(3, 10), F(4, 10))] * j + [(HALF, HALF)] * (3 - j)
        pmf = [
            prod(arr[k] for arr, k in zip(rows, idx))
            for idx in product(*(range(len(row)) for row in rows))
        ]
        assert sum(pmf) == 1 and len(pmf) == 3**j * 2 ** (3 - j)
        active = sum(p for z, p in zip(product(*(range(len(row)) for row in rows)), pmf) if 2 not in z)
        assert active == F(3, 5) ** j
        one.append((F(comb(3, j), 8), active, len(pmf)))
    omit = 3 * (1 + (2 * h(F(2, 5)) / L2 + F(6, 5)) / 2)  # six positions
    full = 2 * sum(w * h(p) / L2 for w, p, _ in one)
    coarse = F(0)
    ranks = set()
    for (w, p, r), (v, q, s), same in product(one, one, (0, 1)):
        yes = (1 - p) * (1 - q) + same * p * q
        count = (r - 8) * (s - 8) + 64 * same
        assert (count > 0) == (yes > 0)
        assert (count < r * s) == (yes < 1)
        ranks.update(i for i in (count, r * s - count) if i)
        coarse += w * v * h(yes) / (2 * L2)
    assert F("6.9060826511") + EPS < omit - coarse < F("6.9060826512") - EPS
    assert F("6.0894274289") + EPS < omit - full < F("6.0894274290") - EPS
    print(
        "two triples, omit / equality / full",
        float(omit),
        float(omit - coarse),
        float(omit - full),
        "ranks",
        sorted(ranks),
    )


if __name__ == "__main__":
    rates()
    combined()
