"""The six-word maximum and the explicit 54-position construction."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import sys

SIX = (0, 252, 227, 155, 86, 45)
ROOT_UP = Q(14142135623730951, 10**16)


def six_words():
    assert min((x ^ y).bit_count() for x, y in combinations(SIX, 2)) == 4
    for i in range(8):
        assert sum(x >> i & 1 for x in SIX) == 3
        for j in range(i):
            counts = Counter(x & ((1 << i) | (1 << j)) for x in SIX)
            assert sorted(counts.values()) == [1, 1, 2, 2]
    # The two nontrivial subset entropy comparisons after exponentiation.
    assert 6**6 * 4**24 > 2**4 * 5**24
    assert 6 * 4**8 > 5**8

    # For each old word, integrate the union of upper level sets.
    # Store a+b*sqrt(2) as two rationals.
    rows = Counter()
    for v in SIX:
        total = [Q(0), Q(0)]
        for size in range(1, 7):
            for part in combinations(SIX, size):
                varying = 0
                for z in part:
                    varying |= z ^ part[0]
                d = max((v ^ z).bit_count() for z in part)
                denom = 2 ** (varying.bit_count() + (d + 1) // 2)
                total[d % 2] += Q((-1) ** (size - 1), denom)
        rows[tuple(total)] += 1
    assert rows == {(Q(805, 512), Q(115, 512)): 4, (Q(79, 64), Q(457, 1024)): 2}
    bound = Q(4, 5) ** 8 * sum(n * (a + ROOT_UP * b) for (a, b), n in rows.items()) / 6
    assert bound < Q(".315711")
    print("Six words: 28 column pairs, 378 nonempty intersections, mean < .315711")


def orbit(seed, n):
    mask = (1 << n) - 1
    assert 0 < seed <= mask
    return [((seed << j) | (seed >> (n - j))) & mask for j in range(n)]


def rank(rows):
    basis = {}
    for w in rows:
        while w:
            i = w.bit_length()
            if i not in basis:
                basis[i] = w
                break
            w ^= basis[i]
    return len(basis)


def columns(rows, n):
    return [sum(((r >> i) & 1) << j for j, r in enumerate(rows)) for i in range(n)]


def no_short_sum(cols):
    assert len(set(cols)) == len(cols)
    assert all(v.bit_count() % 2 for v in cols)
    for t in (1, 2, 3):
        for selection in combinations(cols, t):
            s = 0
            for v in selection:
                s ^= v
            assert s


def low():
    # Concatenate the three circulants horizontally. Bit zero comes first.
    blocks = [orbit(v, 18) for v in (1, 31, 341)]
    assert all(rank(b) == 18 for b in blocks)
    rows = [u | v << 18 | w << 36 for u, v, w in zip(*blocks, strict=True)]
    no_short_sum(columns(rows, 54))
    hist = Counter()
    word = 0
    # Consecutive reflected Gray words change at the lowest set bit of i.
    for i in range(1 << 18):
        if i:
            word ^= rows[(i & -i).bit_length() - 1]
        hist[word.bit_count()] += 1
    assert hist[0] == 1 and min(d for d in hist if d) == 8
    assert (
        sum(hist.values()) == 2**18
        and sum(d * m for d, m in hist.items()) == 54 * 2**17
    )
    a, b = (
        sum(Q(m, 2 ** ((d + 1) // 2)) for d, m in hist.items() if d % 2 == j)
        for j in (0, 1)
    )
    assert Q(4, 5) ** 54 * (a + ROOT_UP * b) < Q(".00032")
    print("Low: three bases, 262144 words, distance 8, dual distance > 3")
    print("Weighted sum divided by (4/5)^54 has coefficients", a, b)


def high():
    # Rows of [I | C], followed by the specified triangular row change.
    full = [(1 << j) | (b << 27) for j, b in enumerate(orbit(11, 27))]
    assert rank(full) == 27 and all(v.bit_count() == 4 for v in full)
    assert min((a ^ b).bit_count() for a, b in combinations(full, 2)) >= 4
    # Every nonzero sum is even, and its first 27 bits count the rows used.
    mixed = full.copy()
    for j in range(3):
        for i in (j, j + 4, j + 8):
            mixed[i] ^= full[24 + j]
    assert rank(mixed) == 27
    no_short_sum(columns(mixed[:24], 54))
    # Polynomial division over the two-element field.
    modulus = 2**12 + 2**6 + 2**4 + 2 + 1
    for divisor in range(2, 2**7):
        x = modulus
        while x.bit_length() >= divisor.bit_length():
            x ^= divisor << (x.bit_length() - divisor.bit_length())
        assert x
    print("High: rank 27, both distance tests through 3, 126 trial divisors")


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:]:
        raise SystemExit("Run with assertions enabled and no arguments.")
    assert isqrt(2 * 10**32) + 1 == ROOT_UP * 10**16
    assert ROOT_UP**2 > 2
    six_words()
    low()
    high()
