"""Run with python3 subsets.py. Uses only the Python standard library."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def masks(n, weight):
    for occupied in combinations(range(n), weight):
        yield sum(1 << i for i in occupied)


def physical_kets(n, k, a, b, d):
    """Apply the actual single-site matrices, retaining a coherent Kraus index.

    The common factor 1/sqrt(comb(n,k)) is left out and restored on squaring.
    No subset splitting or count probabilities are assumed here.
    """
    assert a*a + b*b == d*d
    kraus = (((Q(1), Q(0)), (Q(0), Q(a, d))),
             ((Q(0), Q(b, d)), (Q(0), Q(0))))
    blocks = defaultdict(dict)
    for label in masks(n, k):
        partial = {(0, 0): Q(1)}
        for site in range(n):
            bit = (label >> site) & 1
            choices = [(j, row, matrix[row][bit])
                       for j, matrix in enumerate(kraus)
                       for row in (0, 1) if matrix[row][bit]]
            partial = {(out | row << site, env | j << site): amp * coeff
                       for (out, env), amp in partial.items()
                       for j, row, coeff in choices}
        for (out, env), amp in partial.items():
            blocks[out.bit_count()][label, out, env] = amp
    return blocks


def reduce_pair(ket, order):
    """Partial trace over the third register in the specified ordering."""
    i, j, r = order
    vectors = defaultdict(list)
    for basis, amp in ket.items():
        vectors[basis[r]].append((basis[i], basis[j], amp))
    reduced = Counter()
    for vector in vectors.values():
        for x, y, amp in vector:
            for xx, yy, other in vector:
                reduced[x, y, xx, yy] += amp * other
    return reduced


@cache
def discard_choices(shared, count):
    bits = [1 << i for i in range(shared.bit_length()) if shared & (1 << i)]
    return tuple(sum(choice) for choice in combinations(bits, count))


def simulate(smaller, larger, density):
    reduced = Counter()
    for (x, y, xx, yy), coeff in density.items():
        for discarded in discard_choices(y & yy, larger - smaller):
            reduced[x, y ^ discarded, xx, yy ^ discarded] += (
                coeff / comb(larger, smaller))
    return reduced


def physical_test():
    blocks_checked = simulations = adverse = coherences = 0
    directions = Counter()
    for n in range(1, 8):
        for k in range(n + 1):
            for a, b, d in ((3, 4, 5), (4, 3, 5)):
                v = Q(a*a, d*d)
                blocks = physical_kets(n, k, a, b, d)
                assert set(blocks) == set(range(k + 1))
                compare = (n, k) in ((3, 1), (6, 2))
                weighted = Q(1)
                for t, raw in blocks.items():
                    blocks_checked += 1
                    total = sum(amp**2 for amp in raw.values())
                    assert total / comb(n, k) == comb(k, t)*v**t*(1-v)**(k-t)
                    ket = {((1 << n) - 1 - s, y, z): amp
                           for (s, y, z), amp in raw.items()}
                    sizes = (n-k, t, k-t)
                    assert len(set(ket.values())) == 1
                    assert len(ket) == comb(n, k) * comb(k, t)
                    for x, y, z in ket:
                        assert x | y | z == (1 << n) - 1
                        assert not (x & y or x & z or y & z)
                        assert tuple(i.bit_count() for i in (x,y,z)) == sizes
                    pairs = {p: reduce_pair(ket, p) for p in permutations(range(3))}
                    measured_ranks = [0, 0, 0]
                    for i, j, r in permutations(range(3)):
                        xy = pairs[i, j, r]
                        single = Counter()
                        for (x, y, xx, yy), mass in xy.items():
                            if y == yy:
                                single[x, xx] += mass
                        assert single == {(x, x): total / comb(n, sizes[i])
                                          for x in masks(n, sizes[i])}
                        measured_ranks[i] = len(single)
                        if sizes[j] < sizes[r]:
                            continue
                        xz = pairs[i, r, j]
                        assert simulate(sizes[r], sizes[j], xy) == xz
                        simulations += 1
                        coherences += sum(1 for x,z,xx,zz in xz if x != xx or z != zz)
                        if sizes[i] and sizes[j] > sizes[r] > 0:
                            dephased = {key: mass for key, mass in xy.items()
                                        if key[1] == key[3]}
                            assert simulate(sizes[r], sizes[j], dephased) != xz
                            adverse += 1
                    alice, bob, env = measured_ranks
                    best = max(alice, bob, env)
                    if alice > max(bob, env):
                        directions["reverse"] += 1
                    if bob > max(alice, env):
                        directions["forward"] += 1
                    if env >= max(alice, bob):
                        directions["zero"] += 1
                    if compare:
                        exponent = total * 25**k / comb(n, k)
                        assert exponent.denominator == 1
                        weighted *= Q(best, env)**int(exponent)
                if compare:
                    exponent = n*v*25**k/3
                    assert exponent.denominator == 1
                    target = 3**int(exponent)
                    if (n, k) == (3, 1):
                        assert weighted == target
                    elif v == Q(9, 25):
                        assert weighted < target
                    else:
                        assert weighted > target
    assert set(directions) == {"forward", "reverse", "zero"}
    print("Measured ranks exercise both directions and zero, and bracket the crossing")
    assert adverse and coherences
    print(f"Kraus blocks {blocks_checked}, full matrix simulations {simulations}, "
          f"off-diagonal entries {coherences}, rejected dephasings {adverse}")


if __name__ == "__main__":
    physical_test()
