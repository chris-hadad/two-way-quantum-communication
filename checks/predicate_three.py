#!/usr/bin/env python3
"""Exhaustive certificate for three five-site flags and a single predicate."""

import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

SITES = frozenset(range(5))
WORDS = tuple(product((0, 1), repeat=3))
DEFAULT_GRID = (128, 4096)


def all_axis_types():
    """Label 1 names the smaller block. Visit every cut and every pair."""
    by_type = {}
    count = 0
    for size in (1, 2):
        for ones in map(frozenset, combinations(SITES, size)):
            for pair in combinations(SITES, 2):
                x, y = sorted(pair, key=lambda s: s in ones)
                key = size, len(ones.intersection(pair))
                cuts = set()
                for flags in product((0, 1), repeat=3):
                    rest = sorted(SITES.difference(pair))
                    left = {x}.union(z for z, flag in zip(rest, flags) if flag)
                    right = SITES - left
                    assert x in left and y in right and left | right == SITES
                    hist = tuple((len(B - ones), len(B & ones)) for B in (left, right))
                    if key[1] != 1:
                        hist = tuple(sorted(hist))
                    cuts.add(hist)
                    count += 1
                seen = by_type.setdefault(key, sorted(cuts))
                assert seen == sorted(cuts)
    assert count == 15 * 10 * 8
    assert {k: len(v) for k, v in by_type.items()} == {
        (1, 0): 3, (1, 1): 4, (2, 0): 3, (2, 1): 6, (2, 2): 2}
    return by_type


@lru_cache(maxsize=None)
def box_counts(box):
    """Map each predicate with f(000)=-1 to the number of positive sites."""
    a, b, c = box
    counts = [a[i] * b[j] * c[k] for i, j, k in WORDS]
    n = sum(counts)
    assert 1 <= n <= 64
    pos = [0]
    for c in counts[1:]:
        pos += [v + c for v in pos]
    assert len(pos) == 128 and pos[-1] == n - counts[0]
    return n, pos


def check_boxes(axes):
    """Count literal words, independently of the subset sum table."""
    sides = sorted({h for cuts in axes.values() for cut in cuts for h in cut})
    checked = 0
    for box in product(sides, repeat=3):
        labels = [(0,)*a + (1,)*b for a, b in box]
        words = [4*i + 2*j + k for i, j, k in product(*labels)]
        n, pos = box_counts(box)
        assert len(words) == n
        for mask in range(0, 256, 2):
            assert sum((mask >> w) & 1 for w in words) == pos[mask//2]
            checked += 1
    assert checked == 170_368
    print('literal box-predicates cross-checked', checked)


def endpoint_tables(D, Q):
    """For each box, tabulate upper logarithms by midpoint and both ends."""
    powers = {}

    def power(n):
        if n not in powers:
            powers[n] = n ** Q
        return powers[n]

    @lru_cache(maxsize=None)
    def ceil_log(n, d):
        # Smallest integer b with n**Q <= 2**b * d**Q, n >= d > 0.
        assert n >= d > 0
        p, q = power(n), power(d)
        b = p.bit_length() - q.bit_length()
        b += (q << b) < p
        assert p <= (q << b) and (b == 0 or (q << (b - 1)) < p)
        return b

    @lru_cache(maxsize=None)
    def scores(n, pos, sign):
        assert (0 < pos <= n if sign == 1 else 0 <= pos < n)
        row = []
        for U in range(1-D, D, 2):
            Z = (D+U)*pos + (D-U)*(n-pos)
            log_bound = ceil_log(Z, D + U*sign)
            row.extend(((D+(U-1)*sign)*log_bound, (D+(U+1)*sign)*log_bound))
        return tuple(row)

    return scores


def verify(D=DEFAULT_GRID[0], Q=DEFAULT_GRID[1]):
    assert D > 0 and D % 2 == 0 and Q > 0
    axes = all_axis_types()
    check_boxes(axes)
    scores = endpoint_tables(D, Q)
    grid = tuple(j for U in range(1-D, D, 2) for j in (U-1, U+1))
    assert Counter(grid) == {j: 1 if abs(j) == D else 2 for j in range(-D, D+1, 2)}
    scale = 8*D*Q
    best = Fraction(-1)
    tested = 0
    n_groups = 0
    for keys in combinations_with_replacement(sorted(axes), 3):
        # Fix the oriented representative and permute the predicate inputs
        # along with the axes. Include all 128 masks up to complement.
        labels = [(0, 0) if k == 0 else (1, 1) if k == 2 else (0, 1)
                  for _, k in keys]
        site_bits = [sum(labels[i][v[i]] << (2-i) for i in range(3)) for v in WORDS]
        signs = [tuple(1 if ((2*m) >> j) & 1 else -1 for j in site_bits)
                 for m in range(128)]
        maxima = [[-1]*len(grid) for _ in signs]
        for cut in product(*(axes[key] for key in keys)):
            boxes = [box_counts(tuple(cut[i][v[i]] for i in range(3))) for v in WORDS]
            for m, sign in enumerate(signs):
                rows = [scores(n, pos[m], h) for (n, pos), h in zip(boxes, sign)]
                maxima_m = maxima[m]
                for r, terms in enumerate(zip(*rows)):
                    val = sum(terms)
                    if val > maxima_m[r]:
                        maxima_m[r] = val
                tested += 1
        for m, vals in enumerate(maxima):
            n_groups += 1
            # For all t<0,t'>0 cell endpoints and t=0, compute the least
            # feasible intercept, in units of 1/(8*D*Q). Integer arithmetic.
            costs = {j: -1 for j in grid}
            for j, v in zip(grid, vals):
                costs[j] = max(costs[j], v)
            assert min(costs.values()) >= 0
            num, den = costs[0], 1
            witness = (0, 0)
            for a in range(-D, 0, 2):
                for b in range(2, D+1, 2):
                    value = b*costs[a] - a*costs[b]
                    if value*den > num*(b-a):
                        num, den = value, b-a
                        witness = a, b
            # Explicitly construct a feasible price at this intercept.
            slope = max(Fraction(v*den - num, den*j) for j, v in costs.items() if j > 0)
            assert all(v*den*slope.denominator <=
                       num*slope.denominator + j*slope.numerator*den
                       for j, v in zip(grid, vals))
            if num > best*den:
                best = Fraction(num, den)
                worst = keys, 2*m, witness, slope
    orientation_endpoints = 2*D*8*tested
    assert (n_groups, tested) == (4_480, 224_256)
    bound = best/scale
    lower = Fraction(5*((3**Q).bit_length()-1), 2*Q)
    per_flag = bound/3
    default_grid = (D, Q) == DEFAULT_GRID
    if default_grid:
        assert orientation_endpoints == 459_276_288
        assert per_flag == Fraction(3437989, 2605056)
    print('groups', n_groups, 'cut-predicates', tested,
          'orientation-endpoints', orientation_endpoints)
    print('D', D, 'Q', Q, 'upper/triple', bound, 'lower/target', lower)
    keys, mask, ticks, slope = worst
    print(f'maximizer axis_classes={keys} mask={mask} ticks={ticks} scaled_slope={slope}')
    if bound >= lower:
        raise SystemExit('INCONCLUSIVE. The grid did not certify a strict inequality. '
                         'Run python3 -BS checks/predicate_three.py for the default grid.')
    print('Certified. Gap/triple at least', lower-bound)
    status = 'FULL_MAX' if default_grid else 'CUSTOM_GRID_MAX'
    print(f'{status} upper_per_flag={per_flag}')
    return bound


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    args = sys.argv[1:]
    usage = 'Use python3 -BS checks/predicate_three.py [D [Q]] with positive even D and positive Q.'
    if len(args) > 2 or any(not a.isascii() or not a.isdecimal() for a in args):
        raise SystemExit(usage)
    try:
        settings = [int(a) for a in args]
    except ValueError:
        raise SystemExit(usage) from None
    D, Q = (*settings, *DEFAULT_GRID[len(settings):])
    if D == 0 or D % 2 or Q == 0:
        raise SystemExit(usage)
    verify(D, Q)
