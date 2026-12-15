"""Integer enclosure of two scalar maxima in the endpoint reconstruction."""

from functools import cache
from math import factorial

UNIT = 3 * 2**56
N = 24
assert 3 * UNIT < 3 ** (2 * N + 1) and 2 * UNIT < factorial(N)


def ceildiv(a, b):
    return -(-a // b)


def core_log(a, b):
    """Enclose UNIT log(a/b), for 1 <= a/b <= 2."""
    assert b <= a <= 2 * b
    x = (a - b) * UNIT
    y = a + b
    lo, hi = x // y, ceildiv(x, y)
    l2, h2 = lo**2 // UNIT, ceildiv(hi**2, UNIT)
    low, high = 0, 0
    for j in range(1, 2 * N, 2):
        low += 2 * lo // j
        high += ceildiv(2 * hi, j)
        lo, hi = lo * l2 // UNIT, ceildiv(hi * h2, UNIT)
    # The omitted series tail is at most 3 (1/3)^(2N+1).
    return low, high + 1


LOG2 = core_log(2, 1)


def log_bounds(a, b):
    assert a >= b > 0
    shift = (a // b).bit_length() - 1
    lo, hi = core_log(a, b << shift)
    return lo + shift * LOG2[0], hi + shift * LOG2[1]


def exp_hi(x):
    """Upper bound for UNIT exp(x / UNIT) by positive Taylor terms."""
    assert 0 <= x <= UNIT
    term = total = UNIT
    for i in range(1, N):
        term = ceildiv(term * x, UNIT * i)
        total += term
    # Tail at most 2/N!.
    return total + 1


def power_hi(x):
    """Upper bound for UNIT (x / UNIT)^(11/10)."""
    lo, hi = 0, UNIT
    target = x * UNIT**9
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**10 >= target:
            hi = m
        else:
            lo = m
    assert hi**10 >= target
    return ceildiv(x * hi, UNIT)


@cache
def renyi_lo(x):
    assert 0 <= x <= UNIT // 3
    z = min(UNIT, power_hi(x) + power_hi(UNIT - x))
    return 10 * log_bounds(UNIT, z)[0]


@cache
def head_hi(x, main):
    assert 0 < x <= UNIT // 3
    if main:
        return ceildiv(x * log_bounds(UNIT, x)[1] + (UNIT - x) * log_bounds(2 * UNIT, UNIT - x)[1], UNIT)
    return ceildiv(x * (UNIT + log_bounds(UNIT, 2 * x)[1]), UNIT)


@cache
def penalty_hi(x, main):
    f = renyi_lo(x)
    if main:
        u = exp_hi(ceildiv(78 * f, 419))
        log_mean = log_bounds(3 * UNIT + 2 * u, 5 * UNIT)[1]
        return ceildiv(-39 * f + 419 * log_mean, 10)
    return ceildiv(-39 * f, 25)


def verify(main, bound):
    """Cover [0, 1/3] using increasing head and decreasing penalty."""
    stack = [(0, UNIT // 3, 0)]
    leaves = depth = 0
    while stack:
        a, b, d = stack.pop()
        upper = head_hi(b, main) + penalty_hi(a, main)
        if upper * 10**7 < bound * UNIT:
            leaves += 1
            depth = max(depth, d)
            continue
        m = (a + b) // 2
        assert a < m < b, (main, a, b, upper)
        stack.extend([(a, m, d + 1), (m, b, d + 1)])
    print("main" if main else "small", "<", bound, "/ 10^7", "leaves", leaves, "maximum depth", depth)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    verify(True, 7275965)
    verify(False, 15)
    assert 7275965 + 2 * 15 < 7276000
    # 42.9 (5/6) ln 3 - 41.9 ln(5/2) > 0.7276 + 2.9 * 0.05351.
    lhs = 429 * 5 * log_bounds(3, 1)[0] - 419 * 6 * log_bounds(5, 2)[1]
    assert lhs * 10**6 > 60 * (727600 + 29 * 5351) * UNIT
    print("threshold > 5351 / 10^5")
