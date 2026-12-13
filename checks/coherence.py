"""Exact checks for coherence.md. Run python3 -BS coherence.py."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def hadamard(i, j):
    return (-1)**((i & j).bit_count())


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def price(s, y):
    if s[0][1] // 4 != s[1][1] // 4 or s[0][1] // 4 == y[0] // 4:
        return 1
    return (1, 0, 3)[sum(i in a for i, a in zip(y, s))]


def tables():
    triples = [s for s in combinations(range(8), 3) if s[0] < 4 <= s[2]]
    cells = [(i, j) for i in range(8) for j in range(8) if i // 4 == j // 4]
    rng = Random(4711)
    b = {x: tuple(rng.randint(-3, 3) for _ in range(4)) for x in cells}
    b[cells[0]] = (0,) * 4
    a, costs = {}, {}
    losses = defaultdict(list)
    for s in product(triples, repeat=2):
        a[s] = tuple(rng.randint(-3, 3) for _ in range(4))
        hits = [x for x in cells if x[0] in s[0] and x[1] in s[1]]
        assert len(hits) in (4, 5)
        assert sum(price(s, y) for y in cells) == {4: 32, 5: 28}[len(hits)]
        costs[s] = sum(price(s, y) * dot(b[y], b[y]) for y in cells)
        for x in hits:
            e = tuple(tuple(i for i in u if i != j) for u, j in zip(s, x))
            losses[e].append((s, x))
    assert Counter(map(len, losses.values())) == {12: 384, 18: 256, 16: 72}
    for group in losses.values():
        is_d = len(group) == 16
        c = Q(3, 4) if is_d else Q(1)
        lower = c * sum(dot(a[s], b[x]) for s, x in group)**2
        upper = 0
        for s, x in group:
            for _, y in group:
                expected = (3, 0, 1)[sum(i != j for i, j in zip(x, y))] if is_d else 1
                assert price(s, y) == expected
            if dot(b[x], b[x]):
                upper += Q(dot(a[s], b[x])**2, dot(b[x], b[x])) * costs[s]
        assert lower <= upper
    # Singleton spectrum from the two eigenvalues of J-I on one axis.
    assert [3 + x * y for x, y in [(3, 3), (3, -1), (-1, -1)]] == [12, 0, 4]
    print(f"Checked {len(a)} words, {len(losses)} losses and exact branch bounds.")


def control():
    cells = list(product(range(4), repeat=2))

    def column(q, i, j):
        return tuple(hadamard(i, j) * hadamard(q, j) * (i == a) for a in range(4))

    for x, y in product(cells, repeat=2):
        assert sum(dot(column(q, *x), column(q, *y)) for q in range(4)) == 4 * (x == y)
    for q in range(4):
        for a, b in cells:
            assert sum(column(q, *x)[a] * column(q, *x)[b] for x in cells) == 4 * (a == b)
    # Each amplitude has denominator 8. The D1 matrix J-I has zero diagonal.
    out = 0
    for q in range(4):
        for axis in range(2):
            for i, j in cells:
                if i == j:
                    continue
                vector = []
                for k in range(4):
                    x, y = ((i, k), (j, k)) if axis == 0 else ((k, i), (k, j))
                    vector.append(dot(column(q, *x), column(q, *y)))
                out += Q(sum(vector)**2 - dot(vector, vector), 64)
    assert out == -3 and 72 * out == -216 == Q(-3 * 1152, 16)
    assert Q(19, 4) - Q(3, 16) == Q(73, 16)
    assert 0 < Q(73, 112) < Q(19, 28) < 1
    assert Q(3, 16) * Q(4 * 3 + 5 * 2, 9) == Q(11, 24)
    # Contrary coherent filter. Bob measures all 32 cells in the Walsh basis
    # then both labs output |0>. Every five-hit word has directional sum 5.
    for i in range(32):
        for j in range(32):
            assert sum(hadamard(q, i) * hadamard(q, j) for q in range(32)) == 32 * (i == j)
    assert Q(6, 28) * (4 + Q(3, 4)) == Q(57, 56) < 5
    print("Verified complete Hadamard control, signed contribution and contrary filter.")


def dimensions():
    assert 2**31 * 2**24 == 32**11
    assert 2304**11 * 5**330 < 2**(31 * 29)
    assert 3**(16 * 11) < 2**(31 * 9) < (8**4 * Q(25, 4)**4 * 7)**11
    print("Union bound proves existence at 31/11 with at most 29 aliases per word.")


if __name__ == "__main__":
    tables()
    control()
    dimensions()
