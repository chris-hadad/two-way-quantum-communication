"""Directed scalar checks for seven positions. Standard library only."""

from fractions import Fraction as F
from math import factorial
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Run scalar.py with assertions and no arguments")


def exponential(x):
    """Enclose exp(x) by a signed Taylor sum and an absolute tail."""
    x = F(x)
    assert abs(x) <= 6
    terms = 48
    value = sum(x**i / factorial(i) for i in range(terms))
    error = abs(x) ** terms / factorial(terms) / (1 - abs(x) / (terms + 1))
    return value - error, value + error


def log_bounds(x):
    """Use the odd series for log, with no floating point inputs."""
    x = F(x)
    assert x > 0
    if x < 1:
        a, b = log_bounds(1 / x)
        return -b, -a
    power = 0
    while x > 2:
        x /= 2
        power += 1
    y = (x - 1) / (x + 1)
    low = 2 * sum(y**i / i for i in range(1, 62, 2))
    high = low + 2 * y**63 / (63 * (1 - y * y))
    if power:
        a, b = log_bounds(2)
        low += power * a
        high += power * b
    return low, high


def down(x, digits=12):
    return (x * 10**digits).__floor__()


def up(x, digits=12):
    return -down(-x, digits)


n = 7
D = F(5, 2) ** n
k, delta = F(".84"), F(".16")
f, payment = F(".005485"), F(".00313")
zlo, zhi = F(".9711"), F("1.062")
wmax, incidence = F(".064"), F(".3835")
qlo, qhi = F("-.046"), F(".0225")
nominal_low, nominal_high = F(".01023"), F(".01106")
lo, hi = F(".008"), F(".01142")
rho, top = (x * D / n for x in (nominal_low, nominal_high))
assert k + delta == 1 and F(".145") <= delta
assert F(".89198") < rho < F(".8920") and top < F(".9644")

# For the full five-name line, T is the largest occupancy by class Q.
# The extreme values of the common coefficient use 0 and 1 for T.
low_c = min(qhi - F("2.5") * hi + t * (qlo - qhi + F(".100") / 2) for t in (0, 1))
high_c = max(qhi + F("2.5") * F(".011"), qlo + F("2.5") * F(".035"))
assert exponential(low_c / k)[0] >= zlo
assert exponential(high_c / k)[1] <= zhi

# W is the mean charge. At one name one can use at most 4/5 of the
# normalized columns after deleting their least coordinate.
W = wmax * zhi
cap = F(4, 5) * W / (1 - F(".05"))
assert cap < F(".05724") and 2 * cap > W
exponent = F(".32") * cap / (n * delta**2)
tax = delta * (exponential(exponent * W)[1] - 1) / W
assert tax < F(".4") - incidence
print(
    "maximum charge, per-name cap, cost per unit (upper, 1e-12)",
    up(W),
    up(cap),
    up(tax),
)
gamma_lo, gamma_hi = -F(".4") * W, F("1.6") * W
assert nominal_low - n * gamma_hi / D >= lo
assert nominal_high - n * gamma_lo / D <= hi

# Scalar lower bound on a half, including q_x m_x b_x.
L, eps = 18, F(".00188")
assert eps / zlo <= F(".00194")
assert L * hi <= k / 4
remaining = (F(".89198") - gamma_hi) / zhi
A = 1 - qlo / k
marked_cost = (
    k * exponential(A + (hi - gamma_lo + delta * log_bounds(delta / eps)[1]) / k)[1]
)
ordinary_cost = k * exponential(A)[1]
assert marked_cost < 6
assert L * remaining > marked_cost + 3 * ordinary_cost
assert 29 * k / 4 >= marked_cost
print(
    "mark, ordinary (upper), available for one mark (lower, 1e-12)",
    up(marked_cost),
    up(ordinary_cost),
    down(L * remaining),
)

# No marks at small or intermediate totals.
intercept = k + (delta - rho) / zlo - F(".00194")
assert intercept + hi / 2 < k * (F(1, 2) - log_bounds(2)[1] / 2) + qlo / 2
c = (k - intercept - 29 * hi) / k
assert 0 < c < 1
assert 4 * exponential(A - 4 * c / 10)[1] < 10
# On a singleton half the marked term can be taken from the likelihood gap.
assert k / 2 * log_bounds(1 + 2 * L * remaining / k)[0] > (top - gamma_lo) / zlo
# At unit degree the physical singleton t and the minimizing t' differ.
# The negative transfer spends part of the physical likelihood cost.
for ratio in (F(1, 36), 1 / D):
    spent = top * (1 - L * ratio)
    assert 0 < spent < k * (log_bounds(1 / ratio)[0] - 1 + ratio)
    assert ratio != F(1, 36) or spent == top / 2
print("scalar bounds passed, including closed endpoints")

# The directional average is taken after returning to the common scale.
assert f > (nominal_high - lo) / 2
variance = (nominal_high - nominal_low) ** 2 / 4 + (n / D) ** 2 * F(".64") * W**2 / n
deficit = k * (1 - exponential(-f / k)[1]) - variance / (8 * k)
target = n * log_bounds(F(15625, 15552))[1] / 6
assert deficit > F(".00546709") > n * F(".000781") > target
print(
    "bank deficit (lower), tie (upper), gap (lower, 1e-12)",
    down(deficit),
    up(target),
    down(deficit - target),
)
log2, log3 = log_bounds(2), log_bounds(3)
y = (log_bounds(F(5, 2))[1] - deficit / n) / log2[0]
d5, d8 = 2 * y / 5, (log3[1] / log2[0] + 2 * y) / 8
assert max(d5, d8) < log3[0] / (3 * log2[1])
print("ebits per flag, direct and split slopes (upper, 1e-12)", up(y), up(d5), up(d8))
