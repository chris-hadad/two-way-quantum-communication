"""Count grid orbits independently and verify the interpolation constants."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product

if not __debug__:
    raise SystemExit("Enable assertions.")


def cycles(p):
    unseen = set(range(25))
    lengths = []
    while unseen:
        i = min(unseen)
        n = 0
        while i in unseen:
            unseen.remove(i)
            n += 1
            i = p[i]
        lengths.append(n)
    return tuple(sorted(lengths))


def count_orbits():
    names = list(permutations(range(5)))
    cells = list(product(range(5), repeat=2))
    types = Counter()
    for a, b in product(names, repeat=2):
        types[cycles([5*a[i]+b[j] for i, j in cells])] += 1
        types[cycles([5*a[j]+b[i] for i, j in cells])] += 1
    assert len(types) == 31 and sum(types.values()) == 28800
    total = [0]*26
    for lengths, multiplicity in types.items():
        for flip in (False, True):
            poly = Counter({0: 1})
            for size in lengths:
                new = Counter()
                for k, n in poly.items():
                    new[k+size] += n
                    if not (flip and size % 2):
                        new[k] += 2*n
                poly = new
            for k, v in poly.items():
                total[k] += multiplicity*v
    assert all(n % 57600 == 0 for n in total)
    counts = [n//57600 for n in total]
    assert counts == [
        1507, 11703, 58994, 204350, 533241, 1084333, 1774815, 2384144,
        2670760, 2523896, 2029295, 1398554, 829817, 426673, 190438, 74618,
        25678, 8004, 2227, 610, 152, 45, 10, 4, 1, 1,
    ]
    assert sum(counts) == 16233870


def positive_log(z):
    assert z >= 1
    j = 0
    while z >= 2:
        z /= 2
        j += 1

    def series(x):
        w = (x-1)/(x+1)
        v = 2*sum(w**i/i for i in range(1, 32, 2))
        return v, v+2*w**33/(33*(1-w*w))

    low, high = series(z)
    a, b = series(F(2))
    return low+a*j, high+b*j


def upper_log(z):
    return positive_log(z)[1] if z >= 1 else -positive_log(1/z)[0]


def kl(x, y):
    return sum(p*upper_log(p/q) for p, q in ((x, y), (1-x, 1-y)) if p)


def charges():
    knots = (0, 1, 4, 8, 12, 16)
    rates = (100, 165, 165, 131, 92, 80)
    centers = (F(98, 10000), F(4810, 65536), F(12107, 65536),
               F(20405, 65536), F(28650, 65536))
    for k, c in enumerate(centers):
        for i in (k, k+1):
            x = F(knots[i], 32)
            assert kl(x, c) == kl(1-x, 1-c) < F(rates[i], 10000)
    # A single tangent at the midpoint of the first interval would fail.
    assert positive_log(F(64, 63))[0] > F(rates[0], 10000)

    def paid(scale, h):
        return F((scale*h+9999)//10000, scale)

    for m, q, h in product(range(1, 5), (2048, 65536), rates[1:]):
        assert paid(2*m*q, h) >= paid(1 << 51, h)
    assert F(3, 8*8192)+F(1, 8*8192*8191)+F(2, 1 << 51) < F(1, 100)
    assert F(4, 8192) < F(1, 1296)
    assert 2*(1 << 40)*F(1, 3)**33/(33*(1-F(1, 9))) < 1


count_orbits()
charges()
print("16233870 orbits, 26 counts, 20 tangent checks and boundary costs passed")
