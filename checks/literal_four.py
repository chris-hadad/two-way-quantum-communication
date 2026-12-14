#!/usr/bin/env python3
"""Literal replay of the largest intercept from the uniform 32-cell sweep."""

from fractions import Fraction
from functools import lru_cache
from itertools import product

D, Q = 32, 16384
SITES = set(range(5))
PAIRS = ((0, 1), (0, 1), (0, 1), (0, 4))
TICKS = tuple(j for u in range(1-D, D, 2) for j in (u-1, u+1))


def cuts(pair):
    a, b = pair
    for bits in product((0, 1), repeat=3):
        left = {a} | {s for s, bit in zip(sorted(SITES-set(pair)), bits) if bit}
        yield {a: tuple(sorted(left)), b: tuple(sorted(SITES-left))}


@lru_cache(maxsize=None)
def box_counts(box):
    # Singleton minority site 4. The sole negative word has no minority sites.
    words = [4 in y for y in product(*box)]
    return sum(words), len(words) - sum(words)


@lru_cache(maxsize=4096)
def power(n):
    return n**Q


@lru_cache(maxsize=None)
def row(positive, negative, h):
    vals = []
    for u in range(1-D, D, 2):
        n, d = positive*(D+u)+negative*(D-u), D+u*h
        a, b = power(n), power(d)
        # Exact ceiling via powers, without any iterative approximation.
        bits = a.bit_length() - b.bit_length()
        bits += (b << bits) < a
        assert a <= (b << bits) and (bits == 0 or a > (b << (bits-1)))
        vals.extend((D+j*h)*bits for j in (u-1, u+1))
    return vals


def replay():
    maxima = [-1]*len(TICKS)
    tested = 0
    for cut in product(*(cuts(p) for p in PAIRS)):
        costs = []
        for x in product(*PAIRS):
            box = tuple(sides[s] for sides, s in zip(cut, x))
            costs.append(row(*box_counts(box), 1 if 4 in x else -1))
        assert len(costs) == 16
        maxima = [max(old, sum(values)) for old, values in zip(maxima, zip(*costs))]
        tested += 1
    assert tested == 4096 and len(maxima) == 64
    M = {j: max(c for t, c in zip(TICKS, maxima) if t == j) for j in set(TICKS)}
    intercept, p, q = max((Fraction(b*M[a]-a*M[b], b-a), a, b)
                          for a in M for b in M if a < 0 < b)
    assert M[0] < intercept
    upper = intercept/(4*16*D*Q)
    distinct_boxes = box_counts.cache_info().currsize
    assert distinct_boxes == 65_536
    assert (p, q, upper) == (-32, 20, Fraction(4491473, 3407872))
    assert (M[p], M[q]) == (42_124_224, 45_535_928)
    print('raw cut tuples', tested, 'distinct boxes', distinct_boxes)
    print('active ticks and scaled costs', p, M[p], q, M[q])
    print('per flag', upper, 'gap', Fraction(33, 25)-upper)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    replay()
