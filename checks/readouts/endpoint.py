"""Exact endpoint isolation for the asymmetric binary/ternary witness.

Polynomial coefficients below are ordered by increasing degree.
The threshold proof supplies stationarity on the calibration interval.
"""

from fractions import Fraction as F
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")


def add(*terms):
    values = [0] * max(map(len, terms))
    for term in terms:
        for i, value in enumerate(term):
            values[i] += value
    while values and values[-1] == 0:
        values.pop()
    return values


def mul(*terms):
    values = [1]
    for term in terms:
        if isinstance(term, int):
            term = [term]
        result = [0] * (len(values) + len(term) - 1)
        for i, a in enumerate(values):
            for j, b in enumerate(term):
                result[i + j] += a * b
        values = add(result)
    return values


def derivative(p):
    return [i * p[i] for i in range(1, len(p))]


def bracket(p, q):
    return add(mul(p, derivative(q)), mul(-1, q, derivative(p)))


def enclose(p, left, right):
    """Termwise interval enclosure on a positive interval."""
    assert 0 < left <= right
    lo = sum(a * (left if a >= 0 else right) ** i for i, a in enumerate(p))
    hi = sum(a * (right if a >= 0 else left) ** i for i, a in enumerate(p))
    return lo, hi


def value(p, x):
    result = 0
    for a in reversed(p):
        result = result * x + a
    return result


N = [6, 4, -1]
D = [6, 6, 1]
P = add(mul([6, -2, 1], N, D), mul(-3, N, N), mul(-2, D, D))
Q = add(mul(2, D, D), mul(-3, N, N))
R = mul([0, 0, 1], N, D)

# With z=sqrt(6a), q=z^2/D and B=1-h*t2. Check B-q=N/D via
# 3(h*t2)^2=2q+q^2, keeping the positive root on z>0.
z2 = [0, 0, 1]
numerator = add(D, mul(-1, N), mul(-1, z2))
assert numerator == [0, 2, 1]
assert mul(3, numerator, numerator) == add(mul(2, z2, D), mul(z2, z2))

E = bracket(R, Q)
H = bracket(P, Q)
G = bracket(P, R)
# Substitute cd=H/E and g=G/E in both the score equation
# cd R-P-g Q=0 and its derivative with d held fixed.
for r, p, q in ((R, P, Q), (derivative(R), derivative(P), derivative(Q))):
    assert add(mul(H, r), mul(-1, p, E), mul(-1, G, q)) == []
raw = add(mul(3, H, H), mul(2, G, G), mul(-2, E, E))
assert raw[:2] == [0, 0] and all(k % 4 == 0 for k in raw)
polynomial = [k // 4 for k in raw[2:]]
assert len(polynomial) == 19

lo, hi = F("1.41023"), F("1.41024")
assert lo * lo < 6 * F(".3314590173") < 6 * F(".3314590175") < hi * hi
assert value(polynomial, lo) < -179 < 0 < 749 < value(polynomial, hi)
assert enclose(derivative(polynomial), lo, hi)[0] > 92814607
assert enclose(E, lo, hi)[1] < -9917

for _ in range(110):
    mid = (lo + hi) / 2
    if value(polynomial, mid) < 0:
        lo = mid
    else:
        hi = mid

assert (
    F(".33145901739797714672") < lo * lo / 6 <= hi * hi / 6 < F(".33145901739797714673")
)
hmin, hmax = enclose(H, lo, hi)
emin, emax = enclose(E, lo, hi)
gmin, gmax = enclose(G, lo, hi)
assert hmax < 0 and emax < gmin <= gmax < 0  # both unsquared ratios are positive
d2lo = F(3, 2) * (hmax / emin) ** 2
d2hi = F(3, 2) * (hmin / emax) ** 2
assert F(".71221603269588173045") ** 2 < d2lo <= d2hi < F(".71221603269588173046") ** 2
print("The degree-18 polynomial has exactly one root between 1.41023 and 1.41024.")
print("The threshold lies between 0.71221603269588173045 and 0.71221603269588173046.")
