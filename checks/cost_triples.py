"""Whole-law affine tests, support counts, timing and rate controls."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Assertions required")

import marks as sharp
from marked_profiles import diagnose, difference, entropy


def color(x):
    return sum(1 << i for i, v in enumerate(sharp.X[x]) if v < 2)


def word_cost(prior):
    fibers = Counter()
    mean = 0
    for a, weight in prior.items():
        k = sum(i < 2 <= j for i, j in (sharp.EDGES[j] for j in sharp.A[a]))
        mean += k * weight
        for x, _, signs in sharp.EVENT[a]:
            for s in sharp.EARLY:
                if signs[s]:
                    fibers[(a, s, color(x)), x] += weight * signs[s]
    total = sum(prior.values())
    rank = F(mean, total)
    k0 = 3 - rank
    gap = difference((k0, k0), entropy(fibers, 48 * total))
    print("rank", rank, "fiber cost in bits", *sharp.outward(*gap))
    return rank, gap


def residual(label, reply, unit):
    joint = Counter()
    counts = Counter()
    mass = Counter()
    for s, kernel in enumerate(reply):
        assert sum(map(lambda b: sum(b.values()), kernel.values())) == unit
        for c, weights in kernel.items():
            rows = Counter()
            for a, w in weights.items():
                assert w > 0
                for x, e, signs in sharp.EVENT[a]:
                    if signs[s]:
                        joint[(s, c, e), color(x)] += w * signs[s]
                        rows[e] += 1
            copies = sharp.CR.count(c) if unit == sharp.TOTAL else 1
            for e, k in rows.items():
                counts[k] += copies
                mass[k] += sum(joint[(s, c, e), u] for u in range(8))
    assert sum(mass.values()) == 48 * unit and min(mass.values()) > 0
    h = entropy(joint, 48 * unit)
    print(label, "syndrome entropy in bits", *sharp.outward(*h))
    print(
        label,
        "rank histogram",
        sorted(counts.items()),
        "labels",
        sum(counts.values()),
        "cells",
        sum(i * n for i, n in counts.items()),
    )
    return h


def all_binary():
    # Conditional variance of the three products after all colors are seen.
    marks = (sharp.W, sharp.U, sharp.V)
    color_grams = []
    same = []
    for mask in range(1, 16):

        def split(i, j):
            return ((mask >> i) ^ (mask >> j)) & 1

        same.append(
            sum(w for (i, j), w in zip(sharp.EDGES, sharp.SINGLE) if not split(i, j))
        )
        row = []
        for m, n in product(marks, repeat=2):
            row.append(
                sum(
                    w
                    * (
                        2 * (m[i] * n[i] + m[j] * n[j])
                        if split(i, j)
                        else (m[i] + m[j]) * (n[i] + n[j])
                    )
                    for (i, j), w in zip(sharp.EDGES, sharp.SINGLE)
                )
            )
        color_grams.append(row)
    norm = sum(
        (80 * sum(x * y for x, y in zip(m, n))) ** 3
        for m, n in product(marks, repeat=2)
    )
    costs = [
        norm - sum(map(prod, zip(*matrices)))
        for matrices in product(color_grams, repeat=3)
    ]
    assert len(costs) == 3375 and min(costs) == 6039906
    floor = F(min(costs), 18 * 400**3)
    nonpivot = F(3 * min(same), 100)
    assert nonpivot == F(66, 100) and floor > F(".00524297")
    # Even ln 3 times the square root exceeds 3(c-B).
    assert (
        2 * nonpivot * floor * F("1.0986") ** 2
        > (F(5, 2) * F("1.09862") - F(3, 2) * F("1.79175")) ** 2
    )
    print("arbitrary colors", len(costs), "K floor nats", floor, "nonpivots", nonpivot)


def rational_log(n):
    return tuple(F(v, sharp.P) for v in sharp.lg(n))


def clocks():
    ln2 = F(sharp.LN2, sharp.P)
    log3, log6, log10 = map(rational_log, (3, 6, 10))
    assert F("1.0986") < log3[0] * ln2
    assert log3[1] * (ln2 + F(31, sharp.P)) < F("1.09862")
    assert F("1.79175") < log6[0] * ln2
    m = F("0.000046")
    k = m * m / (2 * (1 - m * m))
    assert k < F("1.059e-9")
    assert 6 * k * F("1.09862") ** 2 < F(".000088") ** 2
    assert F(".000088") < (5 * log3[0] - 3 * log6[1]) * ln2 / 2
    print("weak no syndrome K <", float(k), "nats")
    for label, high in (
        ("sharp early", "3.77691081772"),
        ("sharp late", "3.78112844221"),
        ("sharp free", "3.830640246502"),
        ("omission or weak witnesses", "3.877443751083"),
    ):
        y = F(high)
        slopes = y / 3, 2 * y / 15, log3[1] / 8 + y / 12
        assert max(slopes[1:]) < log3[0] / 3
        print(label, "upper in 1e-10", *(-(-x * 10**10 // 1) for x in slopes))
    assert F(3, 2) * log6[1] + F("4.781e-14") < F("3.877443751083")
    fixed_low = F("3.78112844220")
    assert fixed_low / 30 + log10[0] / 20 > log3[1] / 6 > fixed_low / 30
    assert 120**3 <= 2**21 and 15**3 <= 2**12 and 5**3 <= 2**7
    parts = tuple(map(set, combinations(range(8), 3)))
    assert len(parts) == 56 < 2**6
    assert all(sum(len(o & p) == 1 for p in parts) == 30 for o in parts)
    assert 2 * (300000 * F("3.776") - 1100001) ** 2 > 112 * 300000 * 8**2
    assert 2 * 10**44 * F("1e-20") ** 2 == 800 * 25
    assert 27 * 1001**3 < 32 * 999**3


def main():
    late, free = sharp.main()
    _, early = sharp.fixed("early", sharp.EARLY)
    p = dict(enumerate(sharp.PRIOR))
    print("d = .01")
    cost, allowance = diagnose(p, late, sharp.TOTAL)
    index, error = word_cost(p)
    assert index == F("2.34") and error[0] > F(".001")
    assert residual("early", [early, early], sharp.TOTAL)[0] > 0
    assert residual("late", late, sharp.TOTAL)[0] > 0
    print("free sharp trial")
    kernels = [{sharp.MAIN: free}] * 2
    first, _ = diagnose(free, kernels, sum(free.values()))
    index, error = word_cost(free)
    assert index == 3 and error[0] <= 0 <= error[1]
    off = residual("free", kernels, sum(free.values()))
    assert off[0] <= 0 <= off[1]
    assert cost[1] < allowance[0] and first[0] > allowance[1]
    all_binary()
    clocks()


if __name__ == "__main__":
    main()
