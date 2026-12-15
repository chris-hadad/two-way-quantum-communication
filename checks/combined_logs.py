"""Integer logarithm intervals with a short, certified lookup table."""

from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


GRID, UNIT = 4096, 1 << 70


def leading(k):
    # ln(k/GRID) = 2 sum t^(2i+1)/(2i+1), t <= 1/3.
    a, b = k - GRID, k + GRID
    x, y = a, b
    lo = 0
    for i in range(24):
        lo += 2 * UNIT * x // ((2 * i + 1) * y)
        x, y = x * a * a, y * b * b
    assert 2 * UNIT * x * b * b < 49 * y * (b * b - a * a)
    return lo


TABLE = tuple(leading(k) for k in range(GRID, 2 * GRID + 1))
LN2 = TABLE[-1]


@lru_cache(maxsize=40000)
def interval(n, d):
    assert n >= d > 0
    if n == d:
        return 0, 0
    shift = n.bit_length() - d.bit_length()
    if n < (d << shift):
        shift -= 1
    d <<= shift
    k, rem = divmod(GRID * n, d)
    # Delta = rem/(k*d). Bound log(1 + Delta) by the odd and even sums.
    a, b = rem, k * d
    lo = TABLE[k - GRID] + UNIT * a * (6 * b * b - 3 * a * b + 2 * a * a) // (
        6 * b * b * b
    )
    # log correction above is truncated after degree 3.
    lower = max(0, lo - (UNIT // (4 * GRID**4) + 1))
    return (
        shift * UNIT + lower * UNIT // (LN2 + 25),
        shift * UNIT + (lo + 26) * UNIT // LN2 + 1,
    )


def fmt(lo, hi, den, places=13):
    fac = 10**places

    def render(k):
        return "%d.%0*d" % (k // fac, places, k % fac)

    return render(lo * fac // den), render(-((-hi * fac) // den))
