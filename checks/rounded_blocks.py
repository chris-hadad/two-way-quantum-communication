"""One arbitrary block, separate answer caps. Run python3 -BS rounded_blocks.py."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement
from math import comb, factorial
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
SCALAR = run_path(str(HERE / "rounding.py"))
LOGS = run_path(str(HERE / "cube_masks.py"))
U = LOGS["L"]
L2, L3, L5 = (LOGS[f"LOG{i}"] for i in (2, 3, 5))

# n, block size, lambda in thousandths, fee in millionths.
ROWS = (
    (12, 2, 932, 42577),
    (14, 4, 981, 44817),
    (15, 3, 975, 38682),
    (16, 5, 999, 48999),
    (17, 4, 997, 35995),
    (18, 6, 1001, 50999),
    (19, 2, 1036, 36367),
    (20, 5, 999, 52999),
    (21, 7, 939, 42060),
    (22, 4, 993, 46975),
    (23, 11, 955, 45956),
    (24, 2, 989, 43939),
    (25, 14, 971, 51571),
    (26, 2, 1016, 48873),
    (27, 15, 999, 54999),
    (29, 13, 1001, 54999),
    (31, 9, 999, 54999),
    (32, 2, 932, 52577),
    (33, 2, 974, 54656),
    (34, 12, 951, 53758),
)


def scales():
    phi = SCALAR["phi"]
    c = 946 * SCALAR["UNIT"] // 1000
    assert phi(7, 7, 10) < c and phi(11, 11, 8) < c
    assert 10 * phi(20, 20, 9) < 7 * c
    x = Q(11, 8) - Q(40, 9)
    assert (
        sum(x**j / factorial(j) for j in range(31))
        < 1 - Q(11, 8) + Q(9, 40) * Q(11, 8) ** 2
    )
    bound = max(
        phi(j, j + 1, 1024) + phi(2 * j, 2 * (j + 1), 1024) for j in range(512, 1024)
    )
    assert 1000 * bound < 1887 * SCALAR["UNIT"] and bound < 2 * c


def ln_lower(num, den):
    # Extract powers of two, then use positive odd terms on [1,2).
    e = num.bit_length() - den.bit_length()
    num <<= max(0, -e)
    den <<= max(0, e)
    if num < den:
        num <<= 1
        e -= 1
    assert den <= num < 2 * den
    v = z = U * (num - den) // (num + den)
    z2 = z * z // U
    total = e * (L2 + (e < 0))
    for j in range(1, 31, 2):
        total += 2 * v // j
        v = v * z2 // U
    return total


def small_control():
    # Direct integer enumeration with no stationarity or real-scale bound.
    n, r, price, fee = ROWS[0]
    assert (n, r) == (12, 2)
    full, single = (3, 2), (4, 1)

    @cache
    def reward(rank):
        linear = (fee + 1000 * price) * (U // 10**6)
        cost = price * U * rank * 2**n // (1000 * 5**n)
        result = max(0, linear - cost - ln_lower(5**n, rank * 2**n))
        lo = max(0, linear - cost - 1 + ln_lower(rank * 2**n, 5**n))
        assert lo <= result < lo + 1000
        return result

    count = peak = 0
    example = {}
    shapes = (full, single, (3, 1), (2, 2), (2, 1), (1, 1))
    for axes in combinations_with_replacement(shapes, n - r):
        hist = Counter({1: 1})
        for pair in axes:
            nxt = Counter()
            for x, w in hist.items():
                for y in pair:
                    nxt[x * y] += w
            hist = nxt
        best = [0]
        for z in range(1, 17):
            best.append(max(best[-1], sum(w * reward(z * x) for x, w in hist.items())))
        for first, last in combinations_with_replacement((full, single), 2):
            count += 1
            value = sum(best[x * y] for x in first for y in last)
            if first == last == single and axes[:9] == (single,) * 9:
                example[axes[-1]] = value
            peak = max(peak, value)
    gap = (fee * (U // 10**6) << n) - 4 * peak
    assert count == 9009 and gap * 10**9 // (U * n * 2**n) == 832736
    assert example[(1, 1)] - (1000 << n) > example[(2, 2)] + 4 * U // 5
    print("Direct twelve-site control", count, "shapes")


def null_continuation():
    # A deterministic fill after an impossible block prediction would
    # destroy the common suffix coefficients, even at a real loss row.
    t = Q(932, 1000) * 4**4 * 3**4 / Q(5, 2) ** 12
    unit = SCALAR["UNIT"]
    phi = SCALAR["phi"]

    def upper(u):
        return Q(phi(u.numerator, u.numerator, u.denominator), unit)

    # phi(3t) > .9996 by the quadratic Taylor lower bound.
    v = 3 * t
    assert v < 1 and v * (1 + (1 - v) + (1 - v) ** 2 / 2) > Q(9996, 10000)
    floor = Q(932, 1000) * upper(1 - Q(25423, 10**6)) / (1 - Q(25423, 10**6))
    for k in range(1, 17):
        value = Q(9996, 30000) * (
            1 / max(floor, upper(k * t)) + 2 / max(floor, upper(2 * k * t))
        )
        assert value > Q(103, 100)
    print("Noncommon fill fails for all sixteen block ranks")


def row(n, r, price, fee):
    p = Q(fee, 10**6) + Q(price, 1000) - 1
    assert abs(p) < 1
    assert (
        946 * (sum(p**j / factorial(j) for j in range(21)) + Q(2, factorial(21)))
        < price
    )
    # q=lambda/D=qn/qd. All rewards have unit 1/U.
    qn, qd = price << n, 1000 * 5**n
    fl = fee * (U // 10**6) + price * (U // 1000)
    m = n - r

    @cache
    def point(k, j, a, b):
        # Sum over k copies of (3,2) and j of (4,1), scale 2^a 3^b.
        if k:
            return point(k - 1, j, a + 1, b) + point(k - 1, j, a, b + 1)
        if j:
            return point(0, j - 1, a + 2, b) + point(0, j - 1, a, b)
        log = (a + n) * (L2 + 1) + b * (L3 + 1) - n * L5
        return max(0, fl + log - (qn * U * (1 << a) * 3**b) // qd)

    def integer_peak(k, j, limit):
        # Only used for a two-site block, hence limit at most sixteen.
        best = 0
        for z in range(1, limit + 1):
            logz = -ln_lower(1, z)
            total = 0
            for i in range(k + 1):
                for v in range(j + 1):
                    a, b = k - i + 2 * v, i
                    log = logz + (a + n) * (L2 + 1) + b * (L3 + 1) - n * L5
                    w = fl + log - (qn * U * z * (1 << a) * 3**b) // qd
                    total += comb(k, i) * comb(j, v) * max(w, 0)
            best = max(best, total)
        return best

    def continuous_peaks(k, j):
        hist = sorted(
            (
                (1 << (k - i + 2 * v)) * 3**i,
                comb(k, i) * comb(j, v),
                (k - i + 2 * v) * (L2 + 1) + i * (L3 + 1),
            )
            for i in range(k + 1)
            for v in range(j + 1)
        )
        peaks = [(0, 0)]
        for u, (first, _, _) in enumerate(hist):
            a = b = log = 0
            for name, weight, logname in hist[u:]:
                if name >= 2 * first:
                    break
                a += weight
                b += weight * name
                log += weight * logname
                value = a * (fl - U - ln_lower(price * b, 1000 * a)) + log
                if value > 0:
                    peaks.append(((a * qd + b * qn - 1) // (b * qn), value))
        starts, best = [], []
        for z, value in sorted(peaks):
            if not best or value > best[-1]:
                starts.append(z)
                best.append(value)
        return starts, best

    overall = tests = 0
    for k in range(m + 1):
        for j in range(m - k + 1):
            h = m - k - j
            exact = r == 2 and h == 0
            if not exact:
                starts, best = continuous_peaks(k, j)

            @cache
            def bound(a, b):
                z = 2**a * 3**b
                if exact:
                    return integer_peak(k, j, z)
                return max(point(k, j, a, b), best[bisect_right(starts, z) - 1])

            @cache
            def total(i, ell, d, a, b):
                # i full block axes, ell singleton block axes, d ordinary (3,1).
                if i:
                    return total(i - 1, ell, d, a + 1, b) + total(
                        i - 1, ell, d, a, b + 1
                    )
                if ell:
                    return total(0, ell - 1, d, a + 2, b) + total(0, ell - 1, d, a, b)
                if d:
                    return total(0, 0, d - 1, a, b + 1) + total(0, 0, d - 1, a, b)
                return bound(a, b)

            for ell in range(r + 1):
                for d in range(h + 1):
                    tests += 1
                    v = total(r - ell, ell, d, h - d, 0) << (h - d)
                    overall = max(overall, v)
            total.cache_clear()
            bound.cache_clear()
    point.cache_clear()
    gap = (fee * (U // 10**6) << n) - 4 * overall
    assert gap > (782 * (U // 10**6) * n << n), (n, r, gap / (U * n * 2**n))
    if n == 12:
        assert gap * 10**9 // (U * n * 2**n) == 832736
    print(n, r, tests, gap * 10**9 // (U * n * 2**n), flush=True)
    return tests


if __name__ == "__main__":
    scales()
    small_control()
    null_continuation()
    print("n block shapes per-flag-billionths")
    print("Shapes", sum(row(*args) for args in ROWS))
