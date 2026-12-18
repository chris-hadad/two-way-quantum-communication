"""Rational upper bounds for the one-pattern refund and power comparison."""

import bisect
import functools
import math
import pathlib
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
HERE = pathlib.Path(__file__).resolve().parent
SCALE = 10**8
Q = 10**16


def ceil(a, b):
    return -(-a // b)


def exp_minus(a, b):
    """Upper bound for Q exp(-a/b) by reciprocating a lower Taylor sum."""
    assert a >= 0 and b > 0
    term = total = Q
    for k in range(1, 73):
        term = term * a // (b * k)
        if not term:
            break
        total += term
    return ceil(Q * Q, total)


def log_upper(a, b):
    """Upper bound for Q log(a/b) on [1/2,1]."""
    assert 0 < b <= 2 * a <= 2 * b
    rho = (b - a) * Q // (b + a)
    square = rho * rho // Q
    v = rho
    total = 0
    for k in range(1, 38, 2):
        total += v // k
        v = v * square // Q
        if not v:
            break
    return -2 * total


@functools.cache
def h_up(lam, fee):
    # f + sum_{i>=2} (1-lambda)^i / i
    assert 850 <= lam <= 1000 and 0 < fee <= 180
    z = Fraction(1000 - lam, 1000)
    a = Fraction(fee, 1000) + sum(z**i / i for i in range(2, 21))
    return math.ceil(Q * (a + z**21 / (21 * (1 - z))))


@functools.cache
def planes():
    # u + c sqrt(q) + d A, with all coefficients rounded upward.
    L = 8192
    data = [(Q, 0, 0)]
    for k in range(L - 1, 3 * L // 4 - 1, -1):
        s = k * (L**2 - k**2)  # units L^-3
        u = ceil(exp_minus(L**2 - k**2, k**2) * L**6, k**6)
        for eta in (1, 2, 4, 8, 12, 15, 16):
            a = 1000 * s + eta * L**3
            b = 1000 * L**3
            T = exp_minus(b**2 - a**2, a**2)
            if T * 10**6 <= u * eta**2:
                break
        else:
            raise AssertionError(k)
        assert a * L < b * k
        c = ceil(-2 * u * s, L**3)
        d = ceil(u * s**2, L**6) + T
        data.append((u, c, d))
    return sorted(data, key=lambda r: -r[1])


def envelope(num, den):
    # Intersections rounded up in units 1/Q. Lines are selected for a
    # small bound only. Any selected line is safe on the entire cell.
    hull = []
    breaks = []
    for u, c, d in planes():
        v = u + ceil(d * num, den)
        if hull and c == hull[-1][0]:
            if v >= hull[-1][1]:
                continue
            hull.pop()
            breaks.pop()
        while hull:
            cross = ceil((v - hull[-1][1]) * Q, hull[-1][0] - c)
            if cross > breaks[-1]:
                break
            hull.pop()
            breaks.pop()
        hull.append((c, v))
        breaks.append(cross if breaks else 0)
    return hull, breaks


def row(num, den, h, grid, units=SCALE):
    """Upper PL row on xi=0..1. num/den is A and h uses Q units."""
    assert 0 < h <= 19 * Q // 100 and grid > 0
    out = [0] * (grid + 1)
    if num * 2 <= den:
        return tuple(out)
    if num > den:
        hull, breaks = envelope(num, den)
    base = den * grid
    cap = ceil(h * units, Q)
    for i in range(base // (2 * num), grid):
        a, b = num * i, num * (i + 1)
        if 2 * b <= base:
            continue
        candidates = [(cap, cap)]
        if b <= base:
            for p in (2 * a, a + b, 2 * b):
                p = max(p, base)
                v = h + log_upper(p, 2 * base)
                w = (2 * base - p) * Q
                vals = [
                    max(0, ceil((v + ceil(w * t, p * base)) * units, Q)) for t in (a, b)
                ]
                if max(vals) <= cap:
                    candidates.append(tuple(vals))
        elif a >= base:
            z0, zm, z1 = (
                math.isqrt(Q * Q * t // (2 * base)) for t in (2 * a, a + b, 2 * b)
            )
            ids = {bisect.bisect_right(breaks, z) - 1 for z in (z0, zm, z1)}
            for ix in ids:
                c, v = hull[ix]
                x0, x1 = [v + ceil(c * z, Q) for z in (z0, z1)]
                mid = min(Q, max(Q // 2, (x0 + x1) // 2))
                w = h + log_upper(mid, Q)
                vals = [
                    max(0, ceil((w + ceil((t - mid) * Q, mid)) * units, Q))
                    for t in (x0, x1)
                ]
                if max(vals) <= cap:
                    candidates.append(tuple(vals))
        left, right = min(candidates, key=sum)
        out[i] = max(out[i], left)
        out[i + 1] = max(out[i + 1], right)
    return tuple(out)


@functools.lru_cache(maxsize=3000)
def rewards(n, m, t, j, grid, fee=61, lam=960, units=SCALE):
    assert 0 <= j <= m <= n and 0 <= t <= n - m
    box = 3**t * 2 ** (n - m - t) * 4**j
    return row(lam * 2**n * box, 1000 * 5**n, h_up(lam, fee), grid, units)


def obstacle(terms, r, m, power):
    # Enumerate the numbers of FREE balanced and FREE singleton choices
    # first, then all lower offsets on the balanced count.
    weights = dict(terms)[power]
    best, where = 0, None
    for u in range(r + 1):
        for v in range(m + 1):
            mult = [
                (i * (m + 1) + j, math.comb(u, i) * math.comb(v, j))
                for i in range(u + 1)
                for j in range(v + 1)
            ]
            assert sum(c for _, c in mult) == 2 ** (u + v)
            for lo in range(r - u + 1):
                price = sum(c * weights[ix + lo * (m + 1)] for ix, c in mult)
                if price > best:
                    best, where = price, (u, v, lo)
    return best, where
