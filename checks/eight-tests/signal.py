"""Exact checks of the eight-position quadratic test for stochastic reports."""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Run without optimization or extra arguments")

D = Q(5**8, 256)
C, L = Q(".009472"), Q(".04372")

# In order 1, x, y, choose(x,2), xy, choose(y,2), h, h(x-1), hy.
PRICES = (
    (0, 0, -740, 0, 0, 740, 0, 0, 0),
    (0, -3000, 0, 0, 3000, 0, 0, 0, 0),
    (0, -1440, 0, 3600, 1440, 0, 0, 0, 0),
    (0, 0, 0, 7900, 0, 0, 0, 0, 0),
    (-1140, -2280, 1140, 7180, 1140, -1140, 0, 0, 0),
    (0, -2160, 0, 4320, 1440, -720, 0, 0, 0),
    (0, -2030, 0, 4593, 2030, -2030, 1840, -5350, -1840),
    (0, -1810, 0, 3620, 1810, 0, 1810, -1810, -6150),
    (0, -1480, 0, 2960, 0, 0, 0, 0, 0),
)
THRESHOLDS = {6: Q(".42"), 7: Q(".70")}
TANGENTS = {
    (6, 2, 0): (Q(".95"), Q(".37")),
    (6, 2, 1): (Q(".897"), Q(".103")),
    (7, 2, 1): (Q(".94"), Q(".30")),
}


def log_lower(x):
    """All omitted terms have one sign. Use the full absolute tail on negative z."""
    assert Q(1, 3) <= x <= 3
    z = (x - 1) / (x + 1)
    total = sum(2 * z**k / k for k in range(1, 44, 2))
    return total - 2 * abs(z) ** 45 / (45 * (1 - z * z))


def rank(q):
    if q <= 1:
        return Q(0)
    value = log_lower(min(q, Q(3)))
    if value >= 1:
        return Q(1)
    assert q < 3
    return 1 + q * (value - 1)


def high_bound(q, case, hit):
    alpha, t = TANGENTS[case]
    assert Q(1, 2) < alpha < 1 and 0 <= t < 1
    r = 1 / alpha - 1
    v = r * (1 - log_lower(q / (1 - t)))
    assert 0 < v < 1
    upper = sum(v**k / factorial(k) for k in range(13)) + 2 * v**13 / factorial(13)
    # The tangent is affine in hit. Evaluate the two ends without mixing signs.
    xi = THRESHOLDS[case[0]] * (1 - hit)
    weight = 1 - r * (xi - t) / (1 - t)
    assert weight > 0
    return 1 - alpha * upper * weight


def low_checks():
    # Six singleton positions. Check the degree-six Bernstein coefficients.
    k = 4**6 / D
    assert k > Q(13, 8) ** 2 and 6 * Q(13, 8) ** 2 - 10 * Q(13, 8) + 1 > 0
    poly = [k * k, -10 * k * k, 26 * k * k, 0, 1 - 40 * k, -10, 26]
    for i in range(13):
        for j in range(7):
            z = sum(
                Q(comb(d, e) * i ** (d - e), 8**d) * Q(comb(j, e), comb(6, e)) * poly[d]
                for d in range(7)
                for e in range(min(j, d) + 1)
            )
            assert z > 0
    rho = Q(".7615")
    assert rho**2 < 1 - THRESHOLDS[6]
    gap = rho / 2 - Q(".35")
    w = Q(".78")
    assert gap * w > Q(".0237") and 1 + w * (log_lower(w) - 1) > Q(".0237")
    # Seven singleton positions. A positive part followed by Jensen.
    rho, cutoff = Q(".547"), Q(625, 2048)
    assert rho**2 < 1 - THRESHOLDS[7] and cutoff**2 == D / 4**7
    assert rho > cutoff and (rho - cutoff) ** 2 / 2 > Q(".022")

    # Q is uniform on 71^2 of the possible V. The balanced endpoints are fixed.
    rho = Q(71, 128)
    t = 1 / rho
    a = 71**2 / D
    assert 1 - rho**2 < THRESHOLDS[7] and 3 < a < 4
    lower = sum((a - 1) ** i / factorial(i) for i in range(20))
    upper = lower + 2 * (a - 1) ** 20 / factorial(20)
    true_lo, true_hi = 1 - a / lower, 1 - a / upper
    weighted = rho**2 * (t - cutoff * t**2) ** 2
    wrong = rho**2 * (t - cutoff) ** 2
    assert t * cutoff < 1 and weighted == (1 - cutoff / rho) ** 2
    assert rho**2 * (t - cutoff * t**2) == rho - cutoff
    assert (rho - cutoff) ** 2 < weighted
    assert weighted < true_lo < true_hi < Q(".671") < Q(".69") < wrong

    # Revealing one name occasionally and redistributing the silent column.
    for name in range(5):
        before = [5 * int(i == name) - 1 for i in range(5)]
        after = [Q(".8") + int(i == name) - 1 for i in range(5)]
        assert sum(z * z for z in before) / Q(5) == 4
        assert sum(z * z for z in after) / Q(5) == Q(".4") ** 2
    assert C * Q(".8") == Q(".0075776") and C < Q(".4") * L
    print(
        "Rejected the missing weight at 5041 endpoints and the stronger remapping claim"
    )


def prove(j, low):
    # Enumerate all 256 choices. Axis 0 is the distinguished singleton if used.
    mean = second = mass = Q(0)
    cases = set()
    for bits in product((0, 1), repeat=8):
        x, y = sum(bits[:j]), sum(bits[j:])
        m = 4 ** (j - x) * 2**y * 3 ** (8 - j - y)
        q = D / m
        p = Q(m, 5**8)
        mass += p
        h = bits[0] if j in THRESHOLDS else 0
        if low:
            c = Q(".0237") if j == 6 else Q(".022")
            price = c * (1 - x + comb(x, 2))
            bound = c if x == 0 else rank(q)
        else:
            terms = (1, x, y, comb(x, 2), x * y, comb(y, 2), h, h * (x - 1), h * y)
            price = Q(sum(a * b for a, b in zip(PRICES[j], terms, strict=True)), 100000)
            case = (j, x, y)
            if case in TANGENTS:
                bound = high_bound(q, case, h)
                cases.add((case, h))
            else:
                bound = rank(q)
        assert price <= bound, (j, x, y, h, price, bound)
        mean += p * price
        second += p * price**2
    assert mass == 1 and mean >= C and 0 < second - mean**2 < L**2
    if not low:
        assert cases == {(case, h) for case in TANGENTS if case[0] == j for h in (0, 1)}
    print(j, "small" if low else "table", "mean", mean, "variance", second - mean**2)


def shape_test():
    # Six singleton cuts. All five binomial moments and total probability.
    law = {(0, 0): 24, (0, 2): 16, (2, 0): 12, (2, 1): 48}
    for i, h in product(range(3), repeat=2):
        if i + h <= 2:
            value = sum(w * comb(x, i) * comb(y, h) for (x, y), w in law.items())
            assert Q(value, 100) == Q(comb(6, i) * comb(2, h) * 2**h, 5 ** (i + h))
    for x, y in law:
        assert 4 ** (6 - x) * 2**y * 3 ** (2 - y) > D


def example():
    # F_5^3, eight distinct directions. No projective line has more than three.
    cols = [(1, a, b) for a, b in product(range(3), repeat=2) if (a, b) != (1, 1)]
    assert len(cols) == 8

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b, strict=True)) % 5

    counts = [
        sum(dot(v, c) == 0 for c in cols) for v in product(range(5), repeat=3) if any(v)
    ]
    assert len(counts) == 124 and max(counts) == 3
    # Heights conditional on the small sign. Squared energy is 0.0049 for either.
    for sign in (-1, 1):
        same, other = Q(1) + sign * Q(".14"), Q(1) - sign * Q(".035")
        assert same + 4 * other == 5 and min(same, other) > 0
        assert ((same - 1) ** 2 + 4 * (other - 1) ** 2) / 5 == Q(".07") ** 2
    # Even the full interaction seen by the untruncated second moment is large.
    chi = 124 * Q(".99") ** 2
    assert (1 + chi) * (1 + Q(".07") ** 2) > 122
    print("All 124 linear tests and the two nonuniform posterior profiles passed")


if __name__ == "__main__":
    shape_test()
    low_checks()
    for j in range(9):
        prove(j, False)
        if j in THRESHOLDS:
            prove(j, True)
    example()
    assert C - L * Q(".07") == Q(".0064116")
    assert C - L * Q(".07383") > Q(".006244")
    assert C - L * Q(".07384") < Q(".00624393")
    assert -8 * log_lower(Q(15552, 15625)) / 6 < Q(".006244")
    print(
        "Eleven bounds, 2816 orientations. Degree at most two. Required mean above .07383."
    )
