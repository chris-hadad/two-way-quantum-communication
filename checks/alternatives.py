"""An ordered triple and a larger, unordered complete list. No optimization."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, log2, prod


def coupled(support):
    """A nonzero two-by-two minor on every singleton cut of a 0/1 table."""
    for i in range(3):
        left = {x[i] for x in support}
        right = {x[:i] + x[i + 1 :] for x in support}
        if len(support) >= len(left) * len(right):
            return False
    return True


def ordered():
    # Opposite large and small parts to the first Bob parity.
    sites = range(5)
    rows = list(product(combinations(sites, 2), repeat=3))
    cells = list(product(sites, repeat=3))
    initial = {1, 2}
    parity = {0, 1}

    def allowed(s):
        return all(len(set(pair) & initial) == 1 for pair in s)

    def output(s, x):
        h = sum(i in parity for i in x) % 2
        j = h * (sum(0 in pair for pair in s) % 2)
        last = {3, 4} if h and not j else initial
        return (
            h,
            j,
            tuple(int(i in pivot) for i, pivot in zip(x, (initial, initial, last))),
        )

    # Each occupied pair crosses exactly six of the ten possible first
    # choices. The remaining conditional maps are functions on all inputs.
    for pair in combinations(sites, 2):
        assert sum(len(set(pair) & set(p)) == 1 for p in combinations(sites, 2)) == 6
    leaves = defaultdict(list)
    selected = 0
    ways = 0
    for s in rows:
        for x in cells:
            label = output(s, x)
            ways += 1
            if not allowed(s):
                continue
            selected += 1
            if all(a in b for a, b in zip(x, s)):
                e = tuple(sum(pair) - a for a, pair in zip(x, s))
                leaves[label].append((s, x, e))
    assert (ways, selected) == (125000, 27000)
    key = (1, 1, (0, 0, 0))
    success = leaves[key]
    A = {s for s in rows if allowed(s) and sum(0 in pair for pair in s) % 2}
    B = {
        x
        for x in cells
        if sum(a in parity for a in x) % 2 and all(a not in initial for a in x)
    }
    assert (len(A), len(B), len(success)) == (104, 13, 104)
    assert coupled(A) and coupled(B)
    assert {s for s, x, e in success} == A
    assert {(x, e) for s, x, e in success} == set(
        product(B, product(initial, repeat=3))
    )
    assert (0, 0, 0) in B and 13 > 2**3
    assert all(len(set(pair) & parity) == 1 for pair in ((0, 2),) * 3)
    assert [x for x in product(*(((0, 2),) * 3)) if x in B] == [(0, 0, 0)]

    # At equal amplitudes the spectra are row counts and loss counts.
    def exp_mass(entries):
        return prod(c**c for c in Counter(entries).values())

    score = F(1)
    rejected = 0
    total = 0
    for label, histories in sorted(leaves.items()):
        s, x, e = zip(*histories)
        gain = F(exp_mass(e), exp_mass(s))
        if gain <= 1:
            rejected += len(histories)
        if label == key:
            assert gain == 13**104
        score *= max(1, gain)
        total += len(histories)
    assert total == 1728 and score < 6 ** (3 * total // 2)
    print(
        "Ordered",
        len(leaves),
        "leaves,",
        rejected,
        "histories at zero,",
        (log2(score.numerator) - log2(score.denominator)) / total,
        "bits",
    )


# (number of singleton losses, mask of coarse hits, mass over 11816)
SHAPES = [
    (0, 3, 228),
    (0, 7, 864),
    (0, 11, 1540),
    (0, 15, 1746),
    (0, 46, 240),
    (0, 135, 119),
    (0, 139, 465),
    (0, 143, 38),
    (0, 174, 13),
    (0, 190, 34),
    (0, 238, 750),
    (1, 3, 876),
    (1, 7, 184),
    (1, 15, 1413),
    (1, 17, 592),
    (1, 26, 224),
    (1, 35, 688),
    (1, 37, 288),
    (1, 170, 270),
    (2, 3, 363),
    (2, 5, 300),
    (2, 7, 235),
    (2, 11, 116),
    (2, 28, 105),
    (2, 170, 32),
    (3, 3, 61),
    (3, 6, 18),
    (3, 22, 14),
]


def unordered():
    cells = list(product(range(3), repeat=3))

    def d(x):
        return 2 ** (3 - x.count(2))

    def prior(s):
        k = s.count(2)
        return F((93, 436, 628, 320)[k], 1477 * comb(3, k) * 2 ** (3 - k))

    assert sum(map(prior, cells)) == 1
    # The comparison based on the first survivor law alone is still high.
    chi = F(0)
    for x in cells:
        compatible = [s for s in cells if all(i != j for i, j in zip(s, x))]
        assert sum(F(3 ** s.count(2), 125) for s in compatible) / 8 == F(d(x), 125)
        actual = sum(map(prior, compatible)) / 8
        chi += actual * (125 * actual / d(x) - 1)
    assert 0 < chi < F(26, 10**6)
    assert sum(m for k, mask, m in SHAPES) == 11816
    total = Counter()
    dimension = Counter()
    for k, mask, mass in SHAPES:
        e = (2,) * k + (0,) * (3 - k)
        allowed = [x for x in cells if all(u != v for u, v in zip(x, e))]
        assert len(allowed) == 8
        code = [x for j, x in enumerate(allowed) if mask >> j & 1]
        rank = sum(d(x) for x in code)
        dimension[rank] += mass
        for perm, flip in product(permutations(range(3)), product(range(2), repeat=3)):

            def relabel(x):
                return tuple(2 if x[i] == 2 else x[i] ^ b for i, b in zip(perm, flip))

            for x in code:
                s = tuple(3 - u - v for u, v in zip(e, x))
                hit = [y for y in code if all(i != j for i, j in zip(s, y))]
                assert hit == [x]
                assert d(x) * d(e) == prod((2 if i == 2 else 1) * 2 for i in s)
                weight = F(8 * mass * d(x), 11816 * 48 * rank) / prior(s)
                for y in code:
                    total[relabel(s), relabel(y)] += weight
    assert len(total) == 729
    assert Counter(total.values()) == {F(1): 693, F(305, 314): 24, F(189, 218): 12}
    for s, x in product(cells, repeat=2):
        if total[s, x] < 1:
            assert any(i == j for i, j in zip(s, x))
            # A projector on this single coarse pair pays the deficit.
            total[s, x] += 1 - total[s, x]
    assert set(total.values()) == {1}
    power = prod(rank**m for rank, m in dimension.items())
    assert 6 ** (11816 * 3 // 2) < power

    def lower(n):
        return 2 * sum(F(n - 1, n + 1) ** j / j for j in range(1, 241, 2))

    def upper(n):
        z = F(n - 1, n + 1)
        return lower(n) + 2 * z**241 / (241 * (1 - z * z))

    assert F(39492, 10000) * 11816 * upper(2) < sum(
        m * lower(r) for r, m in dimension.items()
    )
    assert sum(m * upper(r) for r, m in dimension.items()) < F(
        39493, 10000
    ) * 11816 * lower(2)
    print("Unordered", sorted(dimension.items()), log2(power) / 11816, "bits")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit(
            "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
        )
    ordered()
    unordered()
