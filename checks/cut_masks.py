"""Reproducible one-thread bounds. Only candidate generation uses floating point."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")


C = F(29172, 100000)
D = F(29547213, 10**10)
P_MAX = F(3, 50)
PAIRS = list(combinations(range(5), 2))
SCALE = 10**22
TERMS = 24


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def atanh_log_interval(y):
    """Enclose SCALE * log((1+y)/(1-y)) by two integers, 0 <= y <= 1/3."""
    check(0 <= y <= F(1, 3), y)
    a, b = y.numerator, y.denominator
    aa, bb = a * a, b * b
    u, v = a, b
    lo = 0
    for j in range(TERMS):
        lo += (2 * SCALE * u) // ((2 * j + 1) * v)
        u *= aa
        v *= bb
    tail = 2 * SCALE * u * bb // ((2 * TERMS + 1) * v * (bb - aa)) + 1
    return lo, lo + TERMS + tail


LOG_TWO = atanh_log_interval(F(1, 3))


def logs(x):
    """Rational lower and upper bounds on natural log x."""
    x = F(x)
    check(x > 0, x)
    shift = 0
    while x >= 2:
        x /= 2
        shift += 1
    while x < 1:
        x *= 2
        shift -= 1
    lo, hi = atanh_log_interval((x - 1) / (x + 1))
    correction = [shift * z for z in LOG_TWO]
    return F(lo + min(correction), SCALE), F(hi + max(correction), SCALE)


def kl(v, baseline, end):
    return sum(x * logs(x / y)[end] for x, y in zip(v, baseline) if x)


@lru_cache(None)
def f_upper(p, k=1):
    v = [p] * k + [(1 - k * p) / (5 - k)] * (5 - k)
    a = [(v[i] + v[j]) / 4 for i, j in PAIRS]
    return kl(v, [F(1, 5)] * 5, 1) - kl(a, [F(1, 10)] * 10, 0) / C


def patterns():
    for cutoffs in combinations_with_replacement(range(1, 6), 4):
        if all(cutoffs[i] > i for i in range(4)):
            q = [[0] * 5 for _ in range(5)]
            for i, j in PAIRS:
                q[i][j] = 1 if j >= cutoffs[i] else 2
                q[j][i] = 5 - q[i][j]
            yield q


def ray(q, p=None):
    # Equalize partial derivatives approximately. The checker accepts any
    # positive rational ray that makes its lower bounds large enough.
    if p is None:
        w = [0.2] * 5
    else:
        w = [float(p)] + [0.25 * (1 - float(p))] * 4
    factors = [prod(x for x in row if x) for row in q]
    for _ in range(100):
        a = [factors[i] for i in range(5)]
        for i, j in PAIRS:
            a[i] *= w[i] + w[j]
            a[j] *= w[i] + w[j]
        a = [x**0.25 for x in a]
        if p is None:
            total = sum(a)
            w = [x / total for x in a]
        else:
            total = sum(a[1:])
            w = [w[0]] + [(1 - w[0]) * x / total for x in a[1:]]
    return tuple(round(10**15 * x) for x in w)


def checked_slope_ratios(q, w):
    check(len(w) == 5 and all(type(x) is int and x > 0 for x in w), w)
    return tuple(
        F((5 * w[i]) ** 4, prod(q[i][j] * (w[i] + w[j]) for j in range(5) if i != j))
        for i in range(5)
    )


def positive_part_check(q, left=F(0), right=P_MAX, depth=0):
    midpoint = (left + right) / 2
    ratios = checked_slope_ratios(q, ray(q, midpoint))
    a, b = logs(ratios[0])[0] / 4, logs(min(ratios[1:]))[0] / 4
    slack = min(p * a + (1 - p) * b - D - f_upper(p) for p in (left, right))
    if slack >= 0:
        return 1, depth, slack
    check(depth < 30, (left, right, q, slack))
    n1, d1, s1 = positive_part_check(q, left, midpoint, depth + 1)
    n2, d2, s2 = positive_part_check(q, midpoint, right, depth + 1)
    return n1 + n2, max(d1, d2), min(s1, s2)


def main():
    check(0 < C < F(3, 8), C)
    check(0 < P_MAX < C / (3 * (1 - C)), P_MAX)
    check(f_upper(P_MAX) < 0, f_upper(P_MAX))
    for k in (2, 3, 4):
        check(f_upper(F(0), k) < 0, k)
    print("Clipping interval and endpoint tests passed.")
    rows = list(patterns())
    check(len(rows) == 42, len(rows))
    floor = F(1)
    n_cells, max_depth = 0, 0
    slack = F(1)
    for q in rows:
        w = ray(q)
        ratios = checked_slope_ratios(q, w)
        lower = logs(min(ratios))[0] / 4
        check(lower >= D, (q, w, lower))
        if lower < floor:
            floor, winning_ray, winning_q = lower, w, q
        cells, depth, margin = positive_part_check(q)
        n_cells += cells
        max_depth = max(max_depth, depth)
        slack = min(slack, margin)
    v = [F(x, sum(winning_ray)) for x in winning_ray]
    upper = sum(
        p * logs(r)[1] / 4
        for p, r in zip(v, checked_slope_ratios(winning_q, winning_ray))
    )
    check(D <= floor <= upper < F(29547213078, 10**13), (floor, upper))
    check(floor > F(29547213077, 10**13), floor)
    print("42 free-ray tests passed. Single-coordinate minimum enclosed in")
    print(" (0.0029547213077, 0.0029547213078).")
    print("Admissible trial ray", winning_ray)
    print("Its five-based numerators", [winning_q[i][j] for i, j in PAIRS])
    print("Secant checks passed on", n_cells, "cells. Maximum split depth", max_depth)
    print("Smallest secant margin, displayed approximately", float(slack))
    check(C * D > F(8024, 10**7), C * D)
    ln25, ln3 = logs(F(5, 2)), logs(3)
    target = ln25[1] - 5 * ln3[0] / 6
    check(target < F(8024, 10**7), target)
    print("Certified gap", C * D, "or", float(C * D))
    print("Entropy ceiling, displayed approximately", float(ln25[1] - C * D))
    print("Margin below 5 ln(3) / 6, displayed approximately", float(C * D - target))


if __name__ == "__main__":
    main()
