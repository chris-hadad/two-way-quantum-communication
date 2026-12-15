"""Rational verification of the erasure comparison and early 80 tangents.

Run with plain Python 3. Floating point suggests positive integer witnesses.
Every test needed for the proof is a rational inequality. No solver is needed.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import exp, log

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check(test):
    if not test:
        raise ArithmeticError("certificate check failed")


def log_unit(x):
    """Enclose ln x for 1 <= x <= 2 using the positive atanh series."""
    check(1 <= x <= 2)
    r = (x - 1) / (x + 1)
    n = 20
    t = 2 * sum(r**k / k for k in range(1, 2 * n, 2))
    return t, t + 2 * r ** (2 * n + 1) / ((2 * n + 1) * (1 - r * r))


L2, U2 = log_unit(Q(2))


@lru_cache(None)
def hi(x):
    """Upper bound for ln x with rational upward rounding."""
    check(isinstance(x, (int, Q)) and x > 0)
    x = Q(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** k:
        k -= 1
    v = log_unit(x / Q(2) ** k)[1] + k * (U2 if k >= 0 else L2)
    scale = 10**18
    return Q(-((-v.numerator * scale) // v.denominator), scale)


def lo(x):
    return -hi(Q(1) / x)


def binary(p, q, bound):
    return sum(x * bound(x / y) for x, y in ((p, q), (1 - p, 1 - q)) if x)


C = Q(95, 1000)
HALF = Q(1, 2)
HP = Q(2, 5)


def g_lo(h):
    return binary((2 + h) / 3, Q(4, 5), lo) - C * binary(h, HP, hi)


def low_coeff(h):
    a = (3 * lo(3) - 2) / 4
    b = (Q(3, 2) * lo(Q(3, 2)) - HALF) * 4
    return a * 4 * (1 - h) / (3 * (2 + h)) + b / 12


def verify_erasure():
    s, t, u = Q(1, 10), Q(63, 100), Q(3, 4)
    check(s < 2 * C / (1 - C) < HP < t < u)
    check(g_lo(Q(0)) > 0)
    check(g_lo(s) > C * s * hi(2))
    check(3 * s / (2 + s) / (2 * hi(2)) > C)
    check(low_coeff(t) > C)
    check(g_lo(t) > (1 - t) * max(0, C - low_coeff(u)) * hi(3))
    check(g_lo(u) > (1 - u) * C * hi(3))
    print("Erasure comparison verified at 0.095")


# Epsilon, slope, high probability for one low, high probability for
# two lows, certified price. Each string denotes the exact rational.
CASES = (
    (".0032", ".0085", ".66844", ".507716", ".00217"),
    (".0036", ".00989468", ".66870361", ".50806140", ".0021488"),
    (".0040", ".00992639", ".66867711", ".50804324", ".0021260"),
    (".0045", ".00996606", ".66864404", ".50802058", ".0020975"),
    (".0050", ".01000816", ".66861152", ".50799860", ".0020689"),
    (".0060", ".01008501", ".66854506", ".50795275", ".0020117"),
)
PI = (HP, Q(1, 5), Q(1, 5), Q(1, 5))
K = tuple(
    tuple(Q(n, 6) for n in row)
    for row in ((0, 2, 2, 2), (4, 0, 1, 1), (4, 1, 0, 1), (4, 1, 1, 0))
)


def coefficients(k, choices, eps, slope, h):
    """Upper bounds for the affine terms, including the subtracted target."""
    v = [Q(0)] * 4
    for i, count in enumerate(k, 1):
        v[0] -= lo(h[count]) / 3
        v[i] += Q(2, 3) * hi(3 - count)
    for (i, j), choice in zip(combinations((1, 2, 3), 2), choices):
        if choice:
            v[i] += hi(2 / (1 - h[2])) / 6
        else:
            v[i] -= lo(1 - h[1]) / 6
            v[j] += hi(2) / 6
    v = [
        (1 + eps) * a + hi(p) - eps * 5 * lo(3) / 6 - HP * slope for a, p in zip(v, PI)
    ]
    v[0] += eps * hi(2) + slope
    return v


def propose(v):
    """Only a search heuristic. The integer result is checked from scratch."""
    f = list(map(float, PI))
    for _ in range(50):
        row = [[x * float(k) for k in ks] for x, ks in zip(f, K)]
        f = [
            f[i]
            * exp(
                float(v[i])
                + sum(
                    float(K[i][j]) * log(1 + row[j][i] / row[i][j])
                    for j in range(4)
                    if i != j
                )
            )
            for i in range(4)
        ]
        scale = sum(f)
        f = [x / scale for x in f]
    return tuple(round(x * 10**10) for x in f)


def check_witness(v, w):
    check(len(w) == 4 and all(type(x) is int and x > 0 for x in w))
    tangent = [
        a
        + sum(
            K[i][j] * hi(1 + w[j] * K[j][i] / (w[i] * K[i][j]))
            for j in range(4)
            if j != i
        )
        for i, a in enumerate(v)
    ]
    return max(tangent)


def verify_early(case):
    eps, slope, h1, h2, price = map(Q, case)
    h = (Q(1), h1, h2)
    check(HALF <= h1 < 1 and 0 < h2 < 1 and eps > 0)
    tests = []
    for k in combinations_with_replacement(range(3), 3):
        for bits in product((0, 1), repeat=3):
            v = coefficients(k, bits, eps, slope, h)
            tests.append(check_witness(v, propose(v)))
    check(len(tests) == 80)
    bound = -max(tests)
    check(bound > price)
    print(
        "Epsilon",
        case[0],
        "80 tangents verified. Price exceeds",
        int(bound * 10**9),
        "times 10^-9",
    )
    # Conditional arithmetic only. This does not verify the late bound.
    late = Q(9, 10000)
    diff = hi(Q(5, 2)) - 5 * lo(3) / 6
    margin = C * price + (1 - C) * late - (1 + Q(1, 5) + Q(85, 1000)) * diff
    check(margin > 0)
    print("If late price is 0.0009, excess exceeds", int(margin * 10**9), "times 10^-9")


if __name__ == "__main__":
    verify_erasure()
    for case in CASES:
        verify_early(case)
