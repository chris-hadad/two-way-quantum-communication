#!/usr/bin/env python3
"""Replay the tight pair of grid constraints from literal five-site cuts."""

from fractions import Fraction
from functools import lru_cache
from itertools import product

D, Q = 128, 4096
sites = set(range(5))
pairs = ((0, 1), (0, 1), (0, 4))


def raw_cuts(pair):
    a, b = pair
    rest = sorted(sites - set(pair))
    for bits in product((0, 1), repeat=3):
        left = {a} | {s for s, bit in zip(rest, bits) if bit}
        yield {a: left, b: sites - left}


@lru_cache(maxsize=None)
def bits(n, d):
    # Number of bits of the largest integer strictly below (n/d)**Q.
    return ((pow(n, Q) - 1) // pow(d, Q)).bit_length()


def maximum(j, U, flip):
    def sign(x):
        return flip if 4 in x else -flip

    best = -1
    tested = 0
    for cut in product(*(raw_cuts(pair) for pair in pairs)):
        score = 0
        for x in product(*pairs):
            box = product(*(sides[site] for sides, site in zip(cut, x)))
            Z = sum(D + U*sign(y) for y in box)
            score += (D + j*sign(x))*bits(Z, D + U*sign(x))
        best = max(best, score)
        tested += 1
    assert tested == 512
    return best


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    values = {}
    for j, midpoints in ((-128, [-127]), (84, [83, 85])):
        rows = [maximum(j, U, 1) for U in midpoints]
        assert rows == [maximum(-j, -U, -1) for U in midpoints]
        print('endpoint', j, 'midpoints', midpoints, 'scaled costs', rows)
        values[j] = max(rows)
    assert values == {-128: 16790784, 84: 16484960}
    intercept = Fraction(84*values[-128] + 128*values[84], 212*8*D*Q)
    assert intercept == Fraction(3437989, 868352)
    print('rounded intercept per triple', intercept)
    print('upper per flag', intercept/3)
