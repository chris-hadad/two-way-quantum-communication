"""Orbit census, product test and coefficients. Price sweeps are separate."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import prod

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def orbits(n, ones):
    words = set(product(range(2), repeat=n))
    totals = []
    for p in permutations(range(n)):
        if set(p[:ones]) != set(range(ones)):
            continue
        unseen = words.copy()
        cycles = 0
        while unseen:
            x = min(unseen)
            cycles += 1
            while x in unseen:
                unseen.remove(x)
                x = tuple(x[i] for i in p)
        # Complemented tables are never fixed at the all-zero word.
        totals.append(2 ** (cycles - 1))
    count, remainder = divmod(sum(totals), len(totals))
    assert not remainder
    return count


three = [orbits(3, k) for k in range(4)]
four = [orbits(4, k) for k in range(5)]
assert three == [40, 80, 80, 40]
assert four == [1992, 6528, 9344, 6528, 1992]
assert (sum(three), sum(four)) == (240, 26384)
groups = sum(x * 2**i * 3**(4-i) for i, x in enumerate(four))
cuts = sum(x * 7**i * 11**(4-i) for i, x in enumerate(four))
assert (groups, cuts) == (1038792, 174799760)
print("Rule counts", three, four, "four-flag groups and cuts", groups, cuts)
assert Q(3437989, 2605056) < Q(33, 25)
assert Q(4491473, 3407872) < Q(33, 25)
# 33/25 < (5/6)*log2(3), both physical slopes are increasing in yield.
assert 2**198 < 3**125
assert 3**1000000 < 2**1584963
assert Q(1584963, 8_000_000) + Q(33, 100) < Q(528121, 1_000_000)
assert Q(2 * 33, 5 * 25) == Q(528, 1000)

# A stochastic report with two signs. Reference weights and biases
# are built from probabilities on the two inputs, not measured frequencies.
weights = [(Q(5, 8), Q(1, 8)), (Q(1, 4), Q(3, 8)), (Q(1, 8), Q(1, 2))]
assert all(sum(w) == 1 for w in zip(*weights))
rows = [((a+b)/2, (a-b)/(a+b)) for a, b in weights]
assert sum(m for m, t in rows) == 1 and sum(m*t for m, t in rows) == 0
for a, b in product((-1, 1), repeat=2):
    # Affine cost averaged jointly over two reports. Dependence of the
    # deciding kernel on all reports does not change the pointwise prices.
    for pos in (0, 1):
        total = Q(0)
        for records in product(rows, repeat=2):
            u = records[pos][1]
            v = records[1-pos][1]
            total += (3 + 2*u) * (1 + (a, b)[1-pos]*v) * prod(m for m, _ in records)
        assert total == 3
# Treating the reference weights as observed can break slope cancellation.
assert sum(m*(1+t)*t for m, t in rows) > 0
equal = [[int(i == j) for j in range(2)] for i in range(2)]
assert equal[0][0]*equal[1][1] != equal[0][1]*equal[1][0]
print("Thresholds, slope cancellation, wrong weights and rank-two control passed.")
print("The full four-flag inequalities require the separate C++ sweep.")
