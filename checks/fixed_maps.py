"""Check the seed identity, legal coarse replies, and finite repetition costs."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import fsum, log


def bound(x):
    x = F(x)
    assert x >= 1
    n = x.numerator.bit_length()-x.denominator.bit_length()
    n -= 2**n > x

    def reduced(y):
        assert 1 < y <= 2 or y == 1
        z = (y-1)/(y+1)
        a = 2*sum(z**j/j for j in range(1, 52, 2))
        return a, a + 2*z**53/(53*(1-z*z))

    low, h = reduced(x/2**n)
    a, b = reduced(F(2))
    return low+n*a, h+n*b


def rates():
    lo, hi = bound(2)
    for k in (10**6, 10**8):
        gross = F(6771, 10**8)*k
        values = [F(41, 10000)*k, k*4_000_000*F(231, 100)]
        assert bound(10)[1] < F(231, 100)
        elementary = sum(1+hi+bound(1+hi+t)[1] for t in values)
        classical = sum(bound(1+t/lo)[1]+4*hi for t in values)
        refined = sum(bound(4+t/lo)[1]+F(24, 100)*hi for t in values)
        assert refined < elementary < classical
        if k == 10**6:
            assert gross-elementary > 26 and gross-classical > 23
        else:
            assert classical*100 < gross
        print("Blocks", k, "net millinats at least",
              [int(1000*(gross-z)) for z in [elementary, classical, refined]])


def physical():
    # At a fixed seed these are deterministic tables. The actual
    # likelihoods are the fractions of seeds producing each entry.
    source = [(((0, 2), (0, 3)), 2), (((0, 3), (0, 2)), 3),
              (((2, 4), (1, 4)), 5)]
    masses, direct = Counter(), Counter()
    for a, weight in source:
        for i, j in product((0, 1), repeat=2):
            x = a[0][i], a[1][j]
            e = a[0][1-i], a[1][1-j]
            b = (3*x[0]+x[1]) % 5
            for s in (0, 1):
                d = (a[0][1]+a[1][1]+s) % 4
                for h in (0, 1):
                    r = tuple(tuple(sorted((edge[0], sorted(set(range(5))-set(edge))[-h])))
                              for edge in a)
                    assert all(len(set(y) & set(cut)) == 1 for y, cut in zip(a, r))
                    direct[a, x, e, s, r] += weight*(b if s else 4-b)*(d if h else 3-d)
                    for u, v in product(range(4), range(3)):
                        if int(u < b) == s and int(v < d) == h:
                            masses[a, x, e, s, r, u, v] += weight
    assert sum(masses.values()) == 480
    marginal = Counter()
    for w, m in masses.items():
        marginal[w[:5]] += m
        x, e, r = w[1], w[2], w[4]
        assert all((i in c) != (j in c) for i, j, c in zip(x, e, r))
    assert marginal == direct and any(i == 0 for i in direct.values())

    def entropy(*columns):
        c = Counter()
        for row, mass in masses.items():
            c[tuple(row[j] for j in columns)] += mass
        return -fsum((p/480)*log(p/480) for p in c.values())

    def conditional(left, right):
        return entropy(*left, *right)-entropy(*right)

    def mutual(left, right, given=()):
        return conditional(left, given)-conditional(left, right+given)

    x, e, a = (1,), (2,), (0,)
    s, r, uv = (3,), (4,), (5, 6)
    transcript = s+r
    before = conditional(x, e+transcript)
    after = conditional(x, e+transcript+uv)
    excess = conditional(transcript, uv)-mutual(x, s)-mutual(a, r, s)
    assert abs(mutual(x+e, uv, transcript)-excess) < 1e-12
    assert abs(excess-(before-after)-mutual(e, uv, transcript)) < 1e-12
    assert excess > before-after > 0
    # With any distinct exposures X on a fixed row specifies A too.
    assert abs(conditional(a, e+transcript)-before) < 1e-12
    print("Checked", len(masses), "histories including both seed tables")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    rates()
    physical()
