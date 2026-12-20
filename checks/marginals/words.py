"""Count code projections, the weighted maximum and a small field example."""

from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from math import prod
from operator import xor

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")


SIX = (0, 252, 227, 155, 86, 45)


def marginals(code, n):
    size = len(code)
    assert min((a ^ b).bit_count() for a, b in combinations(code, 2)) > 1
    for i in range(n):
        bit = 1 << i
        # Reduced |code><code| and |code><cube| before normalization.
        for u, v in product([0, bit], repeat=2):
            selected = [a for a in code if a & bit == u]
            assert len(selected)*2 == size
            assert sum((a ^ u ^ v) in code for a in selected) == size//2*(u == v)
    for mask in range(1, 1 << n):
        counts = Counter(x & mask for x in code)
        # After exponentiating size times the entropy, compare with (5/4)^|I|.
        power = mask.bit_count()*size
        assert size**size * 4**power > 5**power * prod(c**c for c in counts.values())
    print("Length", n, "words", size, "initial subset tests", 2**n-1)


def maximum():
    totals = [0, 0]
    mass = 0
    for pattern in product(range(3), repeat=8):
        # 0 forces no change, 1 forces change, 2 permits either value.
        force = sum(1 << i for i, v in enumerate(pattern) if v == 1)
        fixed = sum(1 << i for i, v in enumerate(pattern) if v != 2)
        j = force.bit_count()
        count = 2**(8-j)
        mass += count
        for old in SIX:
            options = [a ^ old for a in SIX if (a ^ old) & fixed == force]
            if options:
                d = min(u.bit_count() for u in options)
                # Multiply by 16, leaving two integer coefficients in Z[sqrt(2)].
                totals[d % 2] += count * 2**(4+j-(d+1)//2)
    assert mass == 5**8 and totals == [9183232, 1878016]
    for n in (2, 3):
        success = sum(2**(n-pattern.count(1)) for pattern in product(range(3), repeat=n)
                      if 0 not in pattern or 1 not in pattern)
        assert success == 4**n+3**n-2**n
    print("Each of six anchors, patterns", 3**8, "total coefficients", *totals)


def times(x, y):
    # F_8, reducing by x^3+x+1.
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x >= 8:
            x ^= 11
    return result


def small_field():
    # The eight binary forms below are given by the twelve columns of their map.
    cols = [38, 96, 112, 91, 135, 134, 50, 28, 15, 37, 26, 140]
    words = range(2**12)
    assert all({times(x, y) for x in range(8)} == set(range(8)) for y in range(1, 8))
    assert min(sum((z & d).bit_count() % 2 for z in cols) for d in range(1, 256)) == 3
    assert len({c & 63 for c in cols} - {0}) == 12
    images = [reduce(xor, (c for i, c in enumerate(cols) if x >> i & 1), 0) for x in words]
    values = [((times(z & 7, (z >> 3) & 7) & 3) ^ (z >> 6)) for z in images]
    weights = [5 if value == 0 else 1 for value in values]
    norm = sum(w*w for w in weights)
    assert norm == 7 * len(words)
    count = 0
    for i, j in combinations(range(12), 2):
        bits = [0, 1 << i, 1 << j, (1 << i) | (1 << j)]
        for u in bits:
            selected = [x for x in words if x & bits[3] == u]
            assert set(Counter(images[x] for x in selected).values()) == {4}
            for v in bits:
                if u != v:
                    joint = Counter((values[x], values[x ^ u ^ v]) for x in selected)
                    assert joint == {pair: 64 for pair in product(range(4), repeat=2)}
                cell = sum(weights[x]*weights[x ^ u ^ v] for x in selected)
                assert Fraction(cell, norm) == (Fraction(1, 4) if u == v else Fraction(1, 7))
                count += 1
    # Keeping only the last two linear forms gives the correct diagonal, yet
    # changes no value at all on some single-bit differences.
    linear = [z >> 6 for z in images]
    assert Counter(linear) == {v: 1024 for v in range(4)}
    assert all(linear[x] == linear[x ^ 1] for x in words)
    assert any(values[x] != values[x ^ 1] for x in words)
    print("F_8 example, two-position cells", count, "diagonal 1/4, off-diagonal 1/7")


if __name__ == "__main__":
    marginals(tuple(x for x in range(256) if x.bit_count() % 2 == 0), 8)
    marginals(SIX, 8)
    marginals(tuple(z | u for z in SIX for u in (0, 768)), 10)
    maximum()
    small_field()
