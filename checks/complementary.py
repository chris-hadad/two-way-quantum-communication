"""Finite checks of the two complementary sector sampling laws."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def ranked(b, c, losses):
    # b white and losses black. Vary the first b roles or their dual.
    source = comb(b + losses, b)
    weights = {
        z: comb(b + losses - z - 1, b - z) if losses else int(z == b)
        for z in range(b + 1)
    }
    assert sum(weights.values()) == source
    size = {z: comb(c + z, z) for z in weights}
    ratio = Q(comb(b + c + losses, b), source)
    assert sum(weights[z] * size[z] for z in weights) == source * ratio
    for j in range(min(b, c) + 1):
        moment = sum(weights[z] * comb(z, j) * comb(c, j) for z in weights)
        assert moment * comb(losses + j, j) == source * comb(b, j) * comb(c, j)
    best = 1
    for value in set(size.values()):
        eligible = sum(weights[z] * (size[z] - 1) for z in weights if size[z] >= value)
        best = max(best, min(value, 1 + eligible // source))
    assert 1 + ratio // 2 <= best <= ratio
    return best, ratio


def test_complement(n, m, k):
    all_sites = frozenset(range(n))
    for a in map(frozenset, combinations(all_sites, m)):
        for x in map(frozenset, combinations(all_sites, k)):
            first, second = all_sites - x, all_sites - a
            assert first - second == a - x and second - first == x - a
            assert (second <= first) == (x <= a)
            assert len(first) == n - k and len(second) == n - m


def main():
    count = [0, 0, 0]
    for n in range(1, 26):
        for m in range(n + 1):
            for k in range(m + 1):
                a, r = ranked(k, n - m, m - k)
                b, s = ranked(n - m, k, m - k)
                assert r == s
                count[(a < b) - (a > b) + 1] += 1
                if n <= 7:
                    test_complement(n, m, k)
                if (n, m, k) in ((6, 5, 4), (7, 5, 4)):
                    assert (a, b, r) == ((2, 3, 3) if n == 6 else (6, 5, 7))
                    print("sites, occupied, surviving, ranks, ratio", n, m, k, a, b, r)
    assert sum(count) == 3275
    print("first larger, equal, second larger", *count)


if __name__ == "__main__":
    main()
