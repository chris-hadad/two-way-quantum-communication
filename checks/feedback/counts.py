"""Reconstruct Pirandola v3, Appendix J.5 at 180 sites (arXiv 2611.29650).

Run python3 -IB counts.py with NumPy. The two restricted menus are
independently optimized. No author policy or external data are needed.
"""

import os
import sys
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb

if (
    not __debug__
    or len(sys.argv) != 1
    or sys.implementation.name != "cpython"
    or sys.version_info < (3, 12)
):
    raise SystemExit(
        "Run python3 -IB counts.py with assertions enabled and no arguments"
    )
for key in (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
):
    os.environ[key] = "1"
import numpy as np  # noqa: E402

S, M, D = 180, 72, 108
BITS = 48
Q = 1 << BITS
assert S == M + D and S * S * Q < 2**63


def ten(weights, rank):
    """One representative of each public path, with subset identities fixed by symmetry."""
    assert sum(weights.values()) == 1 and min(weights.values()) >= 0
    assert set(weights) <= {0, 2, 4}
    paths = {
        z: (Counter(), Counter(), Counter()) for z in product((False, True), repeat=2)
    }
    left, right = frozenset(range(5)), frozenset(range(5, 10))
    for sites in combinations(range(10), 4):
        a = frozenset(sites)
        j = len(a & left)
        if not weights.get(j):
            continue
        p = weights[j] / (comb(4, j) * comb(6, 5 - j))
        for loss in a:
            b = a - {loss}
            outer = len(b & left) in (1, 3)
            damaged = left if outer else right
            assert loss in damaged
            w = len(a & damaged)
            assert w in (2, 4) and w == len(b & damaged) + 1
            pair = frozenset(sorted(damaged)[:2])
            if len(a & pair) != w // 2:
                continue
            inner = len(b & pair) == (len(b & damaged) + 1) // 2 - 1
            assert inner == (loss in pair)
            prob = p / (comb(w, w // 2) * comb(5 - w, 2 - w // 2) * 840)
            first, env, hidden = paths[outer, inner]
            first[a] += prob
            env[loss] += prob
            hidden[w] += prob
    for (_, inner), (first, env, hidden) in paths.items():
        mass = Fraction(1, comb(10, 5) * comb(5, 2) * 4)
        for marginal, size in ((first, rank), (env, 2 if inner else 3)):
            assert len(marginal) == size and set(marginal.values()) == {mass / size}
        assert hidden[2] == mass * 60 / rank and hidden[4] == mass * (rank - 60) / rank


def check_ten():
    weights = {0: Fraction(1, 42), 2: Fraction(40, 42), 4: Fraction(1, 42)}
    ten({2: Fraction(1)}, 60)
    ten(weights, 63)
    for bad, rank in (
        ({2: Fraction(40, 42)}, 60),  # missing mass
        ({1: Fraction(1, 2), 2: Fraction(1, 2)}, 63),  # adjacent counts
        ({j: Fraction(1, 3) for j in weights}, 63),  # wrong posterior
        (weights, 60),
    ):  # lost rank
        try:
            ten(bad, rank)
        except AssertionError:
            continue
        raise AssertionError("bad ten-site example accepted")


@cache
def log_floor(x):
    """Exact floor of Q log2(x), using outward integer bounds on repeated squaring."""
    unit = 1 << 224
    k = x.bit_length() - 1
    lo = hi = x << (224 - k)
    for _ in range(BITS):
        lo, hi = lo * lo // unit, -(-hi * hi // unit)
        bit = int(lo >= 2 * unit)
        assert bit or hi < 2 * unit
        if bit:
            lo, hi = lo // 2, (hi + 1) // 2
        k = 2 * k + bit
    return k


FIXED = log_floor(600) // 2
COHERENT = (log_floor(1323) - Q) // 2


def terminals(d, e, c):
    n = d + e + c
    p = max(comb(n, d), comb(n, e))
    base = max(0, log_floor(p) - log_floor(comb(n, c)) - int(c > 0))
    option = COHERENT if c == 1 and (d, e) in ((6, 3), (3, 6)) else 0
    return base, max(base, option)


@cache
def literal(d, e, c, arm):
    """Small check via the original joint hypergeometric sum, without intermediate floors."""
    value = Fraction(terminals(d, e, c)[arm])
    if min(d, e, c) == 0:
        return value
    for a, b in ((d, e), (e, d)):
        for j in range(a + 1):
            for v in range(b + c + 1):
                if j + v in (0, a + b + c):
                    continue
                mean = 0
                for y in range(max(0, v - c), min(b, v) + 1):
                    p = Fraction(comb(b, y) * comb(c, v - y), comb(b + c, v))
                    mean += p * (
                        literal(j, y, v - y, arm)
                        + literal(a - j, b - y, c - v + y, arm)
                    )
                value = max(value, mean)
    return value


def splits(table, a, b, c):
    """Select j of the a labels and v of the other b+c sites, in either arm."""
    t = b + c
    row = table[b, :, :t, a]
    row[:] = (b * table[b - 1, :, :t, a] + c * row) // t
    # The full child is still zero, so the two improper endpoints equal discard.
    g = table[b, :, : t + 1, : a + 1]
    half = t // 2 + 1
    return (g[:, :half] + g[:, ::-1, ::-1][:, :half]).max(axis=(1, 2))


def replay():
    alice = np.zeros((M + 1, 2, M + 1, D + 1), dtype=np.int64)
    bob = np.zeros((D + 1, 2, S + 1, M + 1), dtype=np.int64)
    roots = {0: (0, 0)}
    checks = 0
    for c in range(M):
        for d in range(1, D + 1):
            for e in range(1, M - c + 1):
                left, right = splits(alice, d, e, c), splits(bob, e, d, c)
                best = np.maximum(np.maximum(left, right), terminals(d, e, c))
                alice[e, :, e + c, d] = bob[d, :, d + c, e] = best
                n = d + e + c
                if n <= 14:
                    for arm in (0, 1):
                        diff = literal(d, e, c, arm) - int(best[arm])
                        assert 0 <= diff <= n * (n - 1)
                        checks += 1
                    if c == 1 and (d, e) in ((6, 3), (3, 6)):
                        assert 0 <= FIXED - int(best[0]) <= n * (n + 1)
                        assert best[1] == COHERENT
                    if (d, e, c) == (4, 3, 1):
                        assert left[0] > right[0] and best[0] == left[0]
                    if (d, e, c) == (7, 2, 3):
                        assert right[0] > left[0] and best[0] == right[0]
                    if (d, e, c) == (8, 3, 3):
                        assert best[1] > best[0]
                if n == S:
                    roots[e] = tuple(map(int, best))
    assert set(roots) == set(range(M + 1))
    assert all(0 <= x <= y <= S * Q for x, y in roots.values())
    assert checks == 910
    print("literal comparisons", checks, "survivor counts", len(roots))
    return [sum(comb(M, k) * roots[k][i] for k in roots) for i in (0, 1)]


def display(label, lo, hi, denominator):
    scale = 10**12
    a, b = scale * lo // denominator, -(-scale * hi // denominator)
    assert 0 < a <= b < scale
    print(label, f"[0.{a:012d}, 0.{b:012d}]")


if __name__ == "__main__":
    check_ten()
    print("ten-site ticks", FIXED, COHERENT, flush=True)
    exact, coherent = replay()
    denom = S * Q * 2**M
    error = S * (S + 1) * 2**M
    print("lower numerators", exact, coherent, "denominator", denom)
    for label, val, rounded in (("exact", exact, 305), ("coherent", coherent, 306)):
        assert (2 * rounded - 1) * denom < 2000 * val
        assert 2000 * (val + error) < (2 * rounded + 1) * denom
        display(label, val, val + error, denom)
    display("gain", coherent - exact - error, coherent - exact + error, denom)
