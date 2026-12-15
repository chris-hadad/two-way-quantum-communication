"""Upper bound with both component values exposed, before any reply."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from sign_bounds import E, F, G, words, P, binary_bounds, interval

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def cap(k):
    weights = words(k)
    masses = defaultdict(int)
    totals = defaultdict(int)
    for X in product(range(5), repeat=3):
        i, j, third = X
        u = F[i] * F[j] * F[third]
        v = G[i] * G[j] * G[third]
        for Z in product(range(5), repeat=3):
            m = 1
            for x, e in zip(X, Z):
                if x == e:
                    m = 0
                    break
                m *= weights[E.index(tuple(sorted((x, e))))]
            if m:
                masses[X, (Z, u, v)] += m
                totals[Z, u, v] += m
    den = 8 * sum(weights) ** 3
    assert sum(totals.values()) == den
    lo = hi = 0
    for (X, key), m in masses.items():
        third, h = binary_bounds(totals[key], m)
        lo += m * third
        hi += m * h
    return interval([Fraction(lo, den * P), Fraction(hi, den * P)])


if __name__ == "__main__":
    for k in range(3):
        print(k + 1, cap(k))
