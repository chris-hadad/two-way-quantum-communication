"""Check every predictor with integer arithmetic. Python standard library only."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")


Q = 10**15
N = 13
DEN = 10**9


EDGES = ((0, 1), (1, 2), (2, 0))
TRANSITION4 = ((0, 2, 2), (1, 0, 3), (1, 3, 0))


def demand(ok, why):
    if not ok:
        raise ValueError(why)


def short_log(n, d):
    """Return lower and upper bounds on Q ln(n/d) for 1 <= n/d <= 2."""
    demand(0 < d <= n <= 2 * d, "unreduced logarithm")
    a, b = n - d, n + d
    lo = sum((2 * Q * a**k) // (k * b**k) for k in range(1, 2 * N, 2))
    # The omitted tail is <= 2 Q (1/3)^(2N+1) / ((2N+1) (1-1/9)).
    t = (2 * N + 1) * 3 ** (2 * N + 1) * 8
    return lo, lo + N + (18 * Q + t - 1) // t


L2, U2 = short_log(2, 1)


@lru_cache(maxsize=4096)
def log_bounds(n, d):
    demand(0 < d <= n, "bad logarithm")
    k = 0
    while 2 * d <= n:
        d *= 2
        k += 1
    lo, hi = short_log(n, d)
    return lo + k * L2, hi + k * U2


C = F(11528, 10**6)
EPS = F(27, 2000)
DELTA = F(50, 10**6)
TILT = F(1435, 100000)
GAMMA = 16
UNIT = 2000 * Q
offset = F(4, 5) * TILT * UNIT
demand(offset.denominator == 1, "noninteger price shift")
SHIFT = offset.numerator


def prices(row):
    """Upper bounds on 8000 Q times each robust coefficient."""
    demand(len(row) == 27 and all(0 < x < DEN for x in row), "bad predictors")
    h = {}
    for loss in range(3):
        h[loss, (loss + 1) % 3] = row[loss]
        h[loss, (loss + 2) % 3] = DEN - row[loss]
    maximum = [0, 0, 0]
    for m, bits in enumerate(product((0, 1), repeat=3)):
        current = [0, 0, 0]
        lower = [[], [], []]
        upper = [[], [], []]
        for k, (i, j) in enumerate(EDGES):
            r = row[3 + 3 * m + k]
            winner = (i, j)[bits[k]]
            for x, loss, num in ((i, j, r), (j, i, DEN - r)):
                lo, hi = log_bounds(DEN, num)
                lo, hi = 2000 * lo, 2000 * hi
                if x == winner:
                    a, b = log_bounds(DEN, h[loss, x])
                    lo += 2027 * a
                    hi += 2027 * b
                # The shift has T-mean zero. Constants depending only on x
                # cancel out of the range, leaving the following subtraction.
                current[x] += TRANSITION4[x][loss] * hi
                lower[x].append(lo - SHIFT * (loss == 0))
                upper[x].append(hi - SHIFT * (loss == 0))
        for x in range(3):
            span = max(upper[x]) - min(lower[x])
            # Round 4 UNIT * (span/UNIT)^2 / (8 GAMMA) upward.
            d = 2 * GAMMA * UNIT
            price = current[x] + (span**2 + d - 1) // d
            maximum[x] = max(maximum[x], price)
    return maximum


def vertex(q, beta):
    demand(all(x >= 0 for x in q) and sum(q) == 1, "bad vertex")
    h_lower = sum(x * log_bounds(x.denominator, x.numerator)[0] for x in q if x)
    linear = sum(x * b for x, b in zip(q, beta)) / 8000
    val = (linear - h_lower + EPS * (1 - q[0]) * U2) / Q + TILT * (q[0] - F(1, 5))
    demand(val <= C, f"failed at {q}, value {val}")
    return val


def check(rows, corners, depth=0):
    row = tuple(map(int, next(rows).split()))
    if len(row) != 1:
        beta = prices(row)
        return 1, depth, max(vertex(q, beta) for q in corners)
    demand(0 <= row[0] < 3 and depth < 40, "bad subdivision")
    i, j = EDGES[row[0]]
    mid = tuple((u + v) / 2 for u, v in zip(corners[i], corners[j]))
    left, right = list(corners), list(corners)
    left[i] = right[j] = mid
    a, b, c = check(rows, left, depth + 1)
    d, e, f = check(rows, right, depth + 1)
    return a + d, max(b, e), max(c, f)


def verify(rows):
    corners = [(F(1), F(0), F(0)), (F(0), F(1, 2), F(1, 2)), (F(0), F(0), F(1))]
    leaves, depth, worst = check(rows, corners)
    demand(next(rows, None) is None, "trailing rows")
    rhs_lower = (1 + EPS) * (F(5, 6) * log_bounds(3, 1)[0] / Q - DELTA)
    lhs_upper = C + F(log_bounds(5, 2)[1], Q)
    demand(lhs_upper < rhs_lower, "insufficient final margin")
    print("PASS", leaves, "leaves,", 3 * leaves, "vertices, max depth", depth)
    print("Largest certified price bound", worst, "approx.", float(worst))
    threshold = F(318, 10**8)
    base_gap = (1 + EPS) * F(5, 6) * log_bounds(3, 1)[0] / Q - lhs_upper
    demand(base_gap > GAMMA * threshold, "insufficient robustness")
    print("Certified zero-penalty yield gap >", DELTA, "nats per coordinate")
    print("Strict exclusion for average divergence up to", threshold)


if __name__ == "__main__":
    with Path(__file__).with_name("triangle-second.txt").open(encoding="ascii") as f:
        verify(f)
