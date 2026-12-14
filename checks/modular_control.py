"""Check all proposed labelled cuts without orbit reduction and an invalid shortcut."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod

from modular_early import EARLY, RESPONSE, UNIT, log, primal, show


H = (0, 1)
L = (2, 3, 4)
PAIRS = [a for a in combinations(range(5), 2) if a != H]
CHOICES = {a: [c for c in (H, *combinations(L, 2))
               if len(set(a).intersection(c)) == 1] for a in PAIRS}


def check(tables):
    columns, rows = Counter(), Counter()
    error = observed = 0
    for a in product(PAIRS, repeat=3):
        t = sum(pair[0] < 2 for pair in a)
        for cuts in product(*(CHOICES[pair] for pair in a)):
            j = cuts.count(H)
            n = comb(t, j) * 2**(3 - j)
            for x in product(*a):
                e = tuple(v if u == b else u for (u, v), b in zip(a, x))
                k = sum(b in H for b in x) % 3
                # log multiplicity in this orientation compared with the reverse.
                def multiplicity(labels):
                    return prod(sum((v in side) == (b in side) for v in (H if b in H else L))
                                for b, side in zip(labels, cuts))
                delta_twice = log(multiplicity(e)) - log(multiplicity(x))
                for s in range(3):
                    numerator = tables[s][t][j] * 2**t * (17 if s == k else 4)
                    w = numerator * (24 // n)
                    if w:
                        columns[w] += 1
                        rows[e, s, cuts] += w
                        error += w * delta_twice
                        observed += 1
    mass = sum(rows.values())
    assert mass == 30**3 * 25 * 24 * tables[0][0][0]
    score = sum(w * log(w) for w in rows.values()) - sum(w * log(w) * count
                                                         for w, count in columns.items())
    assert primal(tables) == (Fraction(score - mass, mass * UNIT),
                              Fraction(score + mass, mass * UNIT))
    print('positive labelled events', observed, 'conditioned rows', len(rows))
    return Fraction(error, 2 * mass * UNIT)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    assert check((EARLY,) * 3) == 0
    shift = check(RESPONSE)
    lo, hi = primal(RESPONSE)
    assert hi + shift + Fraction(1, UNIT) < primal((EARLY,) * 3)[0]
    show('invalid pre-averaging', lo + shift - Fraction(1, UNIT),
         hi + shift + Fraction(1, UNIT))
