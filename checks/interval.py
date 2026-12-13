"""Integer and rational certificate for the uniform one-way count envelope.

Run python3 -BS interval.py. The quantum reduction is in damping/direction.md.
Logarithms in the certificate are natural unless a display says otherwise.
"""

from fractions import Fraction as Q
from functools import cache
from math import comb, log

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

UNIT = 2**80
LIMIT = 400
RAILS = ((3, 1), (6, 2), (10, 3), (13, 4))


def atanh_lower(x):
    """Round down ln(x) * UNIT on [1,2], allowing two units on the upper side."""
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    value = 2 * sum(t**j / j for j in range(1, 61, 2))
    assert 2 * UNIT * t**61 < 61 * (1 - t * t)
    return int(UNIT * value)


LN2 = atanh_lower(Q(2))


@cache
def interval(x):
    """Both inclusive bounds for scaled ln(x), x rational at least one."""
    x = Q(x)
    assert x >= 1
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    low = k * LN2 + atanh_lower(x / 2**k)
    return low, low + 2 * (k + 1)


LOW, HIGH = [0], [0]
for i in range(1, LIMIT + 1):
    a, b = interval(i)
    LOW.append(LOW[-1] + a)
    HIGH.append(HIGH[-1] + b)
assert all(interval(i)[1] < interval(i + 1)[0] for i in range(1, LIMIT))
# The integer numerator search uses concavity of the rounded values,
# including at every translated argument n-i in the descending product.
UPPER = [0] + [interval(i)[1] for i in range(1, LIMIT + 1)]
assert all(2 * UPPER[i] >= UPPER[i - 1] + UPPER[i + 1] for i in range(2, LIMIT))


def size_lo(n, k):
    return LOW[n] - HIGH[k] - HIGH[n - k]


def size_hi(n, k):
    return HIGH[n] - LOW[k] - LOW[n - k]


def dense():
    """k>n/2. Convexity in survival reduces all comparisons to one half."""
    # ln 2 - h(1/4) = 3/4 ln 3 - ln 2.
    tail = 3 * Q(interval(3)[1], 4) - LN2 + Q(UNIT + interval(129)[1], 128)
    target = Q(interval(3)[0], 6)
    assert tail < target
    best = (0, None)
    for n in range(1, 128):
        choose = [size_hi(n, j) for j in range(n + 1)]
        for k in range(n // 2 + 1, n + 1):
            value = Q(
                sum(
                    comb(k, q) * max(0, max(choose[k], choose[q]) - size_lo(n, k - q))
                    for q in range(k + 1)
                ),
                n * 2**k,
            )
            assert value < target
            if value > best[0]:
                best = (value, (n, k))
    print("Dense finite maximum at", best[1], "tail below three rails")


def all_large(v):
    """A supporting line on [0,1/2] at an exact rational argument."""
    c = 1 - v
    scale = 10**6
    lo, hi = 1, scale // 2
    while lo < hi:
        mid = (lo + hi) // 2
        p = Q(mid, scale)
        if ((1 - p) / p) ** c.denominator <= ((1 - c * p) / (c * p)) ** c.numerator:
            hi = mid
        else:
            lo = mid + 1
    p = Q(lo, scale)
    assert ((1 - p) / p) ** c.denominator <= ((1 - c * p) / (c * p)) ** c.numerator
    assert v / (1 - c / 2) <= Q(2, 3)
    return interval((1 - c * p) / (1 - p))[1] + Q(2 * UNIT, 3 * LIMIT)


def finite(v):
    """Upper envelope except the four candidates at one rational endpoint."""
    best, arg = 0, None
    for k in range(1, LIMIT // 2):
        # Descending factorial ratio. Each term is ln(n-k+i)-ln(k-i+1).
        weights = []
        a, b = v.numerator, v.denominator
        mass = 0
        for i in range(k, 0, -1):
            mass += comb(k, i) * a**i * (b - a)**(k - i)
            weights.append(mass)
        cost = sum(w * interval(i + 1)[0] for i, w in enumerate(weights))
        denom = b**k

        def upper(n):
            return sum(w * UPPER[n - i] for i, w in enumerate(weights)) - cost

        if k <= 4:
            candidates = [n for n in range(2 * k, LIMIT) if (n, k) not in RAILS]
        else:
            left, right = 2 * k, LIMIT - 1
            # upper(n) has decreasing first differences, so upper(n)/n is unimodal.
            while left < right:
                mid = (left + right) // 2
                if mid * upper(mid + 1) > (mid + 1) * upper(mid):
                    left = mid + 1
                else:
                    right = mid
            candidates = [left]
        for n in candidates:
            value = Q(upper(n), n * denom)
            if value > best:
                best, arg = value, (n, k)
    return best, arg


def scale_range(term, bounds):
    a, b = (term * v for v in bounds)
    return min(a, b), max(a, b)


def coefficients(n, k):
    """Power coefficients of rate divided by survival, in scaled nats."""
    result = [[0, 0] for _ in RAILS]
    for q in range(1, k + 1):
        value = interval(Q(comb(n, k), comb(n, k - q)))
        for j in range(k - q + 1):
            factor = Q((-1)**j * comb(k, q) * comb(k - q, j), n)
            for i, x in enumerate(scale_range(factor, value)):
                result[q + j - 1][i] += x
    return result


def poly(c, t, side):
    return sum(pair[side] * t**j for j, pair in enumerate(c))


def cases():
    cs = [coefficients(*case) for case in RAILS]
    assert all(lo >= 0 for c in cs for lo, hi in c)
    switches = []
    for c, d in zip(cs, cs[1:]):
        delta = [(e - b, f - a) for (a, b), (e, f) in zip(c, d)]
        assert delta[0][1] < 0 and delta[1][0] > 0
        assert all(x >= 0 for x, _ in delta[1:])
        left, right = Q(0), Q(1, 2)
        for _ in range(55):
            mid = (left + right) / 2
            if poly(delta, mid, 0) > 0:
                right = mid
            else:
                assert poly(delta, mid, 1) < 0
                left = mid
        assert poly(delta, left, 1) < 0 < poly(delta, right, 0)
        switches.append((left, right))
    v0 = Q(5, 12)
    assert switches[0][1] < v0 < switches[1][0] < switches[1][1] < switches[2][0]
    for lo, hi in switches:
        print("Switch bracket", lo, hi, "approximately", f"{float(lo):.12f}")
    half = tuple(poly(cs[-1], Q(1, 2), j) / 2 for j in range(2))
    assert half[0] > Q(27439102, 10**8) * (LN2 + 2)
    assert half[1] < Q(27439104, 10**8) * LN2
    print("At half survival", float(half[0] / UNIT) / log(2), "bits, (13, 4)")
    return cs


def envelope(cs):
    grid = [Q(j, 144) for j in range(60, 73)]
    bounds = []
    for v in grid:
        small, pair = finite(v)
        big = all_large(v)
        bounds.append(max(small, big))
        if v == grid[0]:
            assert bounds[-1] < v * cs[0][0][0]
    gap = UNIT
    for i, (left, right) in enumerate(zip(grid, grid[1:])):
        mid = (left + right) / 2
        c = max(cs, key=lambda row: poly(row, mid, 0))
        for t, bound in ((left, bounds[i]), (right, bounds[i + 1])):
            # The candidate rate is v * poly(c, v). Use its tangent at mid.
            tangent = sum(
                scale_range(mid**j * ((j + 1) * t - j * mid), ab)[0]
                for j, ab in enumerate(c)
            )
            assert tangent > bound, (left, t, float((tangent - bound) / UNIT), pair)
            gap = min(gap, tangent - bound)
    print("Twelve intervals, smallest certified tangent gap in nats", float(gap / UNIT))


if __name__ == "__main__":
    dense()
    envelope(cases())
