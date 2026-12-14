"""Outward arithmetic, prices for role ambiguities, and both channel setups."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("Run with assertions enabled")


@lru_cache(maxsize=None)
def bounds(x):
    """Enclose ln x for x >= 1 by an atanh series with positive tail."""
    x = Q(x)
    assert x >= 1
    k = 0
    while x >= 2:
        x /= 2
        k += 1

    def near(z):
        assert 0 <= z <= Q(1, 3)
        total = 2 * sum(z**p / p for p in range(1, 51, 2))
        return total, total + 2 * z**51 / (51 * (1 - z*z))

    lo, hi = near((x - 1) / (x + 1))
    a, b = near(Q(1, 3))
    return lo + k * a, hi + k * b


def top(x):
    return bounds(x)[1]


def bot(x):
    return bounds(x)[0]


def entropy(q):
    assert 0 <= q <= Q(1, 2)
    return q * top(1 / q) + (1 - q) * top(1 / (1 - q)) if q else Q(0)


def claims():
    b, c, t = top(6) / 2, top(Q(5, 2)), 5 * bot(3) / 6
    assert Q("0.15903641") < 4 * (bot(Q(5, 2)) - 5 * top(3) / 6) / (5 * top(3) / 6 - bot(6) / 2)
    assert 4 * (c - t) / (t - b) < Q("0.15903642")
    assert Q("1.32080208393") < t / top(2)
    for m, p, bits in (("0.16", "0", "1.320796"),
                       ("0.16", "0.000002", "1.320801"),
                       ("0.25", "0.0002", "1.3208"),
                       ("0.30", "0.00025", "1.320689"),
                       ("4/21", "0", "1.320590")):
        m, p = Q(m), Q(p)
        error = m * (2 * entropy(p / 2) + p * top(4)) + 2 * entropy(m * p)
        value = (m * b + 4 * c + error) / (4 + m)
        assert value / bot(2) < Q(bits) < t / top(2)
        print("posterior floor", m, p, "margin nats", f"{float(t-value):.12g}")
    eps = Q(1, 10**6)
    assert ((1 - eps) / 2 - 6 * eps - entropy(eps) / bot(2)) / 3 > Q("0.16665")
    # Smooth the checksum example by adding independent message noise.
    n, noise = 128, Q(1, 10**4)
    y = n * bot(6) / 2 - (1 - Q(1, 2**n)) * top(6)
    ratio = ((1 - noise) * y - n * entropy(noise)) / (n * c - (1 - noise) * y)
    assert ratio > Q("25.53") > (5 * top(3) / 6 - bot(6) / 2) / (bot(Q(5, 2)) - 5 * top(3) / 6)
    print("checksum lower ratio", f"{float(ratio):.9f}")
    assert Q(3437989, 2605056) < Q(33, 25)
    assert Q(4491473, 3407872) < Q(33, 25)
    assert Q(33, 25) < t / top(2)


def positions():
    # The integer products test the two possible orientations of the pure
    # repeated type. The pure label itself is charged separately.
    for d, expect in [(2, [5, 8]), (3, [10, 13, 18])]:
        for k in range(1, d + 1):
            table = [Q((k*k + u*u) * (k*k + (d-u)**2), k*k) for u in range(d+1)]
            assert max(table) == expect[k-1] <= 2*d*d
    # Actual small sides. h,l are occupied-side counts of each type.
    high = {0, 1}
    sides = [set(c) for k in (1, 2) for c in combinations(range(5), k)]
    edges = list(combinations(range(5), 2))
    pure_h = [(0, 1)]
    pure_l = list(combinations(range(2, 5), 2))
    mixed = [(x, y) for x in high for y in range(2, 5)]
    cuts = {e: [c for c in sides if len(set(e) & c) == 1] for e in edges}
    assert all(len(lst) == 8 for lst in cuts.values())

    def box(cut, x):
        return cut if x in cut else set(range(5)) - cut

    count = ties = 0
    for hh, hl, ll in product(pure_h, mixed, pure_l):
        for a, b, c in product(cuts[hh], cuts[hl], cuts[ll]):
            sh = len(high & b)
            sl = len(b - high)
            h, low = len(high & box(b, hl[0])), len(box(b, hl[1]) - high)
            paid = Q((h * low)**2)
            if sh == 1:
                for x in hh:
                    other = len(box(a, x) - high)
                    paid *= 1 + Q(other, low)
            if 0 < sl < 3:
                own = low if h == 1 else 4
                for x in ll:
                    alt = len(box(c, x) & high)
                    other = {0: 0, 1: len(box(c, sum(ll)-x) - high), 2: 4}[alt]
                    paid *= 1 + Q(other, own)
            assert paid <= 36
            ties += paid == 36
            count += 1
    assert count == 18 * 512
    print("early labelled prices", count, "ties", ties)


def physics():
    for v in (Q(0), Q(1, 10**6), Q(9, 100), Q(1, 2), Q(1)):
        for sites, k in [(5, 2), (8, 3)]:
            weights = Counter()
            for a in combinations(range(sites), k):
                for j in range(k + 1):
                    for x in combinations(a, j):
                        weights[j] += v**j * (1 - v)**(k-j) / comb(sites, k)
            assert sum(weights.values()) == 1
            assert all(weights[j] == comb(k, j) * v**j * (1-v)**(k-j) for j in weights)
    for occupied in combinations(range(8), 3):
        choices = [r for r in combinations(range(8), 3) if len(set(occupied)&set(r)) == 1]
        assert len(choices) == 30
    for cut in combinations(range(8), 3):
        # At fixed spectator, surviving in the first part gives rank 3.
        rest = set(range(8)) - set(cut)
        small, large = Counter(), Counter()
        for z in cut:
            for a in combinations(rest, 2):
                for x in (z, *a):
                    if x == z:
                        small[a] += 1
                    else:
                        large[z, sum(a) - x] += 1
        assert len(small) == 10 and set(small.values()) == {3}
        assert len(large) == 15 and set(large.values()) == {4}
    b = top(6) / (2 * bot(2))
    c = top(Q(5, 2)) / bot(2)
    for y, direct, split in [
        ((b + 25*c) / 26, "0.528319", "0.528320"),
        ((b + 21*c) / 22, "0.528236", "0.528268"),
        (b, "0.516993", "0.521241"),
        (Q(33, 25), "0.528000", "0.528121"),
    ]:
        assert 2*y/5 <= Q(direct) < bot(3) / (3 * top(2))
        assert top(3) / (8 * bot(2)) + y/4 < Q(split) < bot(3) / (3 * top(2))
    v = Q(9, 100)
    assert (2*v*(1-v)*bot(6)/2 + v*v*bot(10))/5 > v*top(3)/3
    # Finite concentration with an integer threshold, even on the
    # three-outcome rules whose normalized probabilities are not flat.
    for n, target, width, mean, power in [
        (100000, 224000, 4, 1 + bot(6)/(2*top(2)), 34),
        (100000, 354000, 8, Q("3.7405583"), 120),
    ]:
        assert n*mean > target+1
        assert 2*(n*mean - target-1)**2 > n * width**2 * power
    assert min(Q(1, 12)*16, Q(125, 29589)*256) > 1
    print("Kraus counts, all 56 three-site choices, threshold and concentration verified")


if __name__ == "__main__":
    claims()
    positions()
    physics()
