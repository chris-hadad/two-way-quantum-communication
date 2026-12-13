"""Exact certificate for the full pairs, including unsplit triples."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import log2

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def quadrant(y):
    return y[0] // 4, y[1] // 4


def bit(y):
    i, j = quadrant(y)
    return i ^ j


ALL = list(product(range(8), repeat=2))
GROUPS = [[x for x in ALL if bit(x) == m] for m in (0, 1)]
TRIPLES = list(map(frozenset, combinations(range(8), 3)))


def crosses(word):
    return min(word) < 4 <= max(word)


def hits(words, m):
    return [x for x in product(*words) if bit(x) == m]


def losses(words, x):
    return tuple(w - {i} for w, i in zip(words, x, strict=True))


def price(positions, m):
    weights = dict.fromkeys(GROUPS[m], 1)
    if len(positions) == 5:
        counts = Counter(map(quadrant, positions))
        assert sorted(counts.values()) == [1, 4]
        (z,) = [x for x in positions if counts[quadrant(x)] == 1]
        for y in GROUPS[m]:
            if quadrant(y) == quadrant(z):
                common = (z[0] == y[0]) + (z[1] == y[1])
                weights[y] = (1, 0, 3)[common]
    return weights


def special(e, m):
    first = tuple(min(w) for w in e)
    return not any(map(crosses, e)) and bit(first) == m


def factor(e, m):
    return Q(3, 4) if special(e, m) else Q(1)


@cache
def positive(matrix):
    """Exact semidefinite elimination, checking the zero diagonal case."""
    a = [list(row) for row in matrix]
    n = len(a)
    for i in range(n):
        for j in range(i):
            if a[i][j] != a[j][i]:
                return False
    for i in range(n):
        pivot = a[i][i]
        if pivot < 0:
            return False
        if not pivot:
            if any(a[i][j] for j in range(i + 1, n)):
                return False
            continue
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                a[j][k] -= Q(a[j][i] * a[i][k], pivot)
    return True


def check():
    # Index every original history by its own two jump sets.
    fibers = defaultdict(dict)
    profiles = Counter()
    prices = {}
    for s in product(TRIPLES, repeat=2):
        bound = Q(1)
        h_all = []
        for m in (0, 1):
            positions = hits(s, m)
            h = len(positions)
            h_all.append(h)
            w = price(positions, m)
            prices[s, m] = w
            assert len(w) == 32 and min(w.values()) >= 0
            if h:
                bound *= Q(sum(w.values()), h) ** h
            for x in positions:
                e = losses(s, x)
                assert x not in fibers[e, m]
                fibers[e, m][x] = s
                bound /= factor(e, m)
        profile = sum(map(crosses, s))
        profiles[profile, tuple(sorted(h_all)), bound] += 1
    worst = 8**4 * Q(28, 5) ** 5 * Q(4, 3)
    assert profiles == {
        (2, (4, 5), worst): 48**2,
        (1, (3, 6), Q(32, 6) ** 6 * Q(32, 3) ** 3): 2 * 48 * 8,
        (0, (0, 9), Q(128, 27) ** 9): 8**2,
    }
    assert max(k[-1] for k in profiles) == worst < 18**6 < 3**16
    cap = 48 * Q(517546, 10**6)
    assert worst**cap.denominator < 2**cap.numerator
    print("Original occupied profiles", profiles)
    entries = total = discounts = 0
    for (e, m), rows in fibers.items():
        expected = [x for x in GROUPS[m] if all(i not in w for i, w in zip(x, e))]
        assert set(expected) == set(rows)
        # The all-ones parts are deliberately multiplied by four for integers.
        k = factor(e, m)
        d = int(4 * k)
        sub = set()
        if special(e, m):
            sub = {x for x in rows if quadrant(x) != quadrant(tuple(map(min, e)))}
            assert len(sub) == 16
            discounts += 1
        residual = []
        for x in expected:
            row = []
            w = prices[rows[x], m]
            for y in expected:
                value = 4 * w[y] if x in sub and y in sub else d
                assert 0 <= value <= 4 * w[y]
                row.append(value - d)
                entries += 1
            residual.append(tuple(row))
        assert positive(tuple(residual))
        total += len(rows)
    assert total == 28224 and len(fibers) == 2 * 28**2 and discounts == 12**2
    assert sum(map(len, prices.values())) == 200704
    print(
        "Local inputs",
        200704,
        "histories",
        total,
        "matrices",
        len(fibers),
        "special",
        discounts,
        "entries",
        entries,
    )
    # Drop one unit of the singleton diagonal. A row contrast then has
    # negative energy. Also detect a zero diagonal with a nonzero row.
    bad = tuple(
        tuple(
            4 * (2 if x == y else int(x[0] != y[0] and x[1] != y[1])) - 3
            for y in product(range(4), repeat=2)
        )
        for x in product(range(4), repeat=2)
    )
    assert not positive(bad)
    assert not positive(((0, 1), (1, 1)))
    print(
        "Pair and per-use coefficient upper bounds", log2(worst) / 9, log2(worst) / 48
    )


if __name__ == "__main__":
    check()
