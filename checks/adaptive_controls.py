"""Checks on keeping one mixture, removing the marginal correction and changing n."""

from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Enable assertions.")

core = runpy.run_path(str(Path(__file__).with_name("adaptive33.py")))
Q, H, A, B, C, F, G, exp, trig = [
    core[key] for key in ("Q", "H", "A", "B", "C", "F", "G", "exp", "trig")
]


def root(v, upper):
    a = isqrt(v.numerator * Q**2 // v.denominator)
    return Fr(a + int(upper), Q)


def one(k, r):
    # No price correction, also correct without changing anything
    # on 1.25 <= w <= 5 for the corrected price.
    w = Fr(r, 65536)
    lo, hi = exp(k * (Q // 65536))
    y = Fr(lo, Q)
    Y = Fr(hi, Q)
    rates = []
    for d in (1, 7):
        num = 1 + w * (Y * Y + d) / (3 + 2 * d)
        rates.append(root(Fr(10) * num * num / (4 * w * (1 + y) ** 2), True))
    e = 2 * y / (1 + y) ** 2
    costs = [
        root(1 - e * (1 - Fr(p[0], Q)), False) for p, _ in trig(2 * k * (Q // 65536))
    ]
    assert min(costs) > 0
    return costs + rates


def weight(xs):
    return sum(x * isqrt(a * a + b * b) for x, a, b in zip(xs, A, B))


def fixed():
    low = one(11796, 133694)
    high = one(16056, 125829)
    assert low[-2] < low[-1] and high[-2] > high[-1]
    for vector, cut, sign in [(low, 58, -1), (high, 63, 1)]:
        vals = [z**33 for z in vector]
        # Check the monotonicity also with an exact sign, from z.
        k = 11796 if sign < 0 else 16056
        t, u = exp(k * (Q // 65536))
        assert (2 * u * u < 3 * Q * Q) if sign < 0 else (2 * t * t > 3 * Q * Q)
        rhs = Fr(F + G, 100) * (cut * vals[-2] + (100 - cut) * vals[-1])
        assert weight(vals) > rhs
    print("Fixed mixture would require a share below .58 and above .63")


def no_correction():
    one_a = one(344, 154930)
    one_b = one(51430, 66471)
    two_a = one(333, 155225)
    two_b = one(51418, 66108)
    before = [(a * b) ** 3 for a, b in zip(one_a, one_b)]

    def fractional(a, b, upper):
        # The second list uses 20+155/512 low entries.
        x, y = a, b
        for bit in range(9):
            y = root(y * (x if 155 >> bit & 1 else b), upper)
        return a**20 * b**6 * y

    after = [
        fractional(a, b, j >= len(A)) for j, (a, b) in enumerate(zip(two_a, two_b))
    ]
    lhs = weight([x * y for x, y in zip(before, after)])
    rhs = (F * before[-2] + G * before[-1]) * max(after[-2:])
    assert lhs * 10000 > 10002 * rhs
    print(
        "Without the correction the real-multiplicity comparison fails by a factor above 1.0002"
    )


def profile():
    # Uniform three by two. Keep the even coefficients, allowing
    # arbitrary nonnegative scaling and an arbitrary odd part.
    v = Fr(1, 5)
    z = 2 * sum(v**j / j for j in range(1, 74, 2))
    x = int(z * Q)
    assert z + 2 * v**75 / (75 * (1 - v * v)) < Fr(x + 1, Q)
    rr = isqrt(6 * Q**2)
    vals = []
    for j, (p, _) in enumerate(trig(x)):
        a = p[0] - j
        s = rr + int(a < 0)
        vals.append(isqrt((5 * Q * Q + 2 * a * s) // 10))
    assert min(vals) > 0
    for n in range(1, 33):
        cost = sum(abs(a) * w**n for a, w in zip(A, vals))
        y = isqrt(Fr(154 * n, 10**5) * 4096**2 // 1) * (Q // 4096)
        assert y * y * 10**5 <= 154 * n * Q * Q
        even = sum(a * p[int(a >= 0)] for a, (p, _) in zip(A, trig(y)))
        assert 2 * even * Q**n < 4 * cost * (exp(y // 2)[0] + exp(-y // 2)[0])
    assert cost * 10**6 > 22077 * H * Q**32
    print("Even profile below .000770 per flag through 32 against a real uniform law")


if __name__ == "__main__":
    fixed()
    no_correction()
    profile()
