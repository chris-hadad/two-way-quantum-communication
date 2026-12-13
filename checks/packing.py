"""Exact counts for product lists on two physical mixtures and the adaptive gain."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, log2, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def equal_row_law(words, base, divisor):
    """Use the integer distance exponent, including on a constant weight."""
    w = [sum(base ** ((x ^ y).bit_count() // divisor) for y in words) for x in words]
    assert min(w) == max(w)
    return w[0]


def disjointness_control():
    # Four overlapping triples pass the load test, but their incidence
    # matrix J-I has inverse J/3-I. The span contains product kets.
    for i, j in product(range(4), repeat=2):
        p = sum(Q(1, 36) for h in range(4) if i != h and j != h)
        assert p == (Q(1, 12) if i == j else Q(1, 18)) and 3 * p <= Q(1, 4)
        assert sum((i != k) * (Q(1, 3) - (k == j)) for k in range(4)) == (i == j)
    # In the actual two-sector case every matched pair supplies all its bits.
    for x, u in product(range(32), repeat=2):
        assert ((u & (31 ^ x)) | (u & x)) == u
    print("Overlapping-label fault and unique hidden-word control checked")


def switch(n, k):
    labels = range(1 << n)
    mask = (1 << n) - 1
    words = [x for x in labels if x.bit_count() == k]
    w = equal_row_law(words, Q(1, 2), 2)
    assert w == sum(Q(comb(k, j) * comb(n - k, j), 2**j) for j in range(min(k, n - k) + 1))
    z = len(words) << n
    total = physical = 0
    for x, y in product(words, repeat=2):
        count = Counter((u & (mask ^ x), u & y) for u in labels)
        weight = Q(1, 2) ** ((x ^ y).bit_count() // 2)
        assert all(Q(c) * weight == 1 for c in count.values())
        for (left, right), c in count.items():
            assert (left ^ right) & y & (mask ^ x) == 0
            total += c * weight / (w * z)
            if x == y:
                physical += c * weight / (w * z)
        if (x ^ y).bit_count() == 2:
            # Charging a change of two positions at full weight doubles the bill.
            assert set(count.values()) == {2}
    assert total == 1 and physical == 1 / w


def orientation(code):
    n = max(code).bit_length()
    base = Q(9, 16)
    w = equal_row_law(code, base, 1)
    pieces = Counter()
    for partial in product((-1, 0, 1), repeat=n):
        subset = [x for x in code if all(b < 0 or (x >> i) & 1 == b for i, b in enumerate(partial))]
        free = partial.count(-1)
        c = base**free * (1 - base) ** (n - free)
        for x, y in product(subset, repeat=2):
            pieces[x, y] += c
    assert sum(pieces.values()) == len(code) * w
    for x, y in product(code, repeat=2):
        j = (x ^ y).bit_count()
        assert pieces[x, y] == base**j
        price = pieces[x, y] / (len(code) * w * (576 * 16) ** (n - j) * (576 * 9) ** j)
        assert price * 4**n * w * len(code) * (576 * 4) ** n == 1


def squares():
    # Fix one pair of mixed losses. All other pairs are relabelings.
    prof = Counter()
    boards = [list(product(r, c)) for r, c in product(combinations(range(3), 2), repeat=2)]
    for board in boards:
        for (a, b), (c, d) in product(board, repeat=2):
            prof[int(a != c) + int(b != d)] += 1
    assert prof == {0: 36, 1: 72, 2: 36}
    # On both sides of the board the fourth site is the fixed lost one.
    assert all(i != 3 and j != 3 for board in boards for i, j in board)


def factors(t):
    s = 4**t
    z = Q(9, 16) ** t
    return (s * (1 + z)) ** s / (s + 1) ** (s + 1)


def adaptive():
    assert factors(1) < 1 < factors(2)
    assert factors(3) ** 2 > max(factors(2) ** 15, 2**15)
    assert (1 + Q(9, 16) ** 4) ** 128 < 2**25
    factor = factors(3)
    gain = (log2(factor.numerator) - log2(factor.denominator)) / (3 * 5**3)
    print("Adaptive gain per five hits", gain, "full rate", 8 / 3 + 5 * gain / 9)


def residual(d, p):
    def h(x):
        return -x * log2(x) - (1 - x) * log2(1 - x)

    t = (sqrt(1 + 4 * p * (1 - p)) - 1) / 2
    return (1 - p) * log2(d) + p * h(t / p) + (1 - p) * h(t / (1 - p)) - t


if __name__ == "__main__":
    disjointness_control()
    for size in range(1, 6):
        for weight in range(size + 1):
            switch(size, weight)
    for words in [[0, 3], [1, 2], [1, 4, 10, 15], [0, 7, 56, 63], list(range(32))]:
        orientation(words)
    squares()
    print("Crossing counts, constant weights, affine sets and common-square cases passed")
    adaptive()
    column = 1 + (8 + 5 * residual(2, 1 / 5)) / 9
    print("Canonical SEP and PPT", (19 + 2 * column) / 9)
    weighted = (149 * 3 + 72 * column + 36 * log2(6) + 36 * 2
                + 2 * log2(3) + 38 * residual(4, 1 / 19)) / 333
    print("Weighted SEP and PPT", weighted)
