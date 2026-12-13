"""Two one-survivor blocks. Exact Bell conversion vs the local crossing bound."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

CELLS = list(product(range(3), range(4)))


def histories(n):
    # Alice keeps the missing position. Enumerate loss choices, retaining
    # one survivor and the full environment record.
    data = []
    for missing in range(n):
        for jumps in product((0, 1), repeat=n):
            if jumps[missing]:
                continue
            lost = frozenset(i for i, jump in enumerate(jumps) if jump)
            received = set(range(n)) - {missing} - lost
            if len(received) == 1:
                data.append((missing, received.pop(), lost))
    assert len(data) == n * (n - 1)
    return data


def leaves():
    # The order in Bob's list supplies the local correction.
    for x, y in combinations(CELLS, 2):
        i, a = x
        j, b = y
        if i != j and a != b:
            yield (x, y), (y, x), Q(1, 6)
        elif i == j:
            for r in range(3):
                if r != i:
                    yield (x, y), ((r, b), (r, a)), Q(1, 3)
        else:
            for c in range(4):
                if c != a:
                    yield (x, y), ((j, c), (i, c)), Q(1, 2)


def conversion():
    states = defaultdict(set)
    for h1, h2 in product(histories(3), histories(4)):
        a, b, loss = zip(h1, h2)
        states[loss].add((a, b))
    assert len(states) == 18 and all(len(entries) == 4 for entries in states.values())
    effects = Counter()
    probabilities = Counter()
    for left, right, weight in leaves():
        for a, b in product(left, right):
            effects[a, b] += weight
        for loss, entries in states.items():
            output = [
                (left.index(a), right.index(b))
                for a, b in entries
                if a in left and b in right
            ]
            if output:
                # Same record and equal positive input amplitudes.
                assert sorted(output) == [(0, 0), (1, 1)]
                probabilities[loss] += weight * Q(len(output), len(entries))
    assert all(effects[x, y] == 1 for x, y in product(CELLS, repeat=2))
    assert all(probabilities[e] == 1 for e in states)
    print(
        "Bell pair",
        len(list(leaves())),
        "leaves",
        len(effects),
        "columns",
        len(states),
        "losses",
    )
    # A dephased input makes the same outcomes with Bell overlap only 1/2.
    assert sum(probabilities.values()) / (2 * len(states)) == Q(1, 2)


def crossing():
    # Construct the disjointness matrix and its entire product eigenbasis.
    def basis(n):
        yield (1,) * n, n - 1
        for i in range(n - 1):
            yield tuple(int(a == i) - int(a == n - 1) for a in range(n)), -1

    d = len(CELLS)
    j = [[int(i != r and a != b) for r, b in CELLS] for i, a in CELLS]
    gamma = Q(sum(j[0]), d)
    eigen = Counter()
    for (x, e), (y, f) in product(basis(3), basis(4)):
        vec = [x[i] * y[a] for i, a in CELLS]
        value = 0 if sum(vec) else e * f
        for row, u in zip(j, vec):
            assert sum((a - gamma) * v for a, v in zip(row, vec)) == value * u
        eigen[value] += 1
    assert eigen == {0: 1, -2: 3, -3: 2, 1: 6}

    # Character multiplicity in a trace-zero quadratic form.
    def phase(i, a):
        return tuple(int(i == r) for r in range(3)) + tuple(
            int(a == b) for b in range(4)
        )

    differences = Counter(
        tuple(x - y for x, y in zip(phase(*a), phase(*b)))
        for a, b in product(CELLS, repeat=2)
        if a != b
    )
    assert max(differences.values()) == d // 3
    a = Q(2, 5)
    coef = prod((a, 1 - a)) ** 2 / (1 + a) ** 2
    gap = coef / (3 * (2 * gamma + gamma**2) * d**3)
    assert gap == Q(1, 220500)
    print(
        "Centered singular gap", min(abs(e) for e in eigen if e), "overlap deficit", gap
    )


if __name__ == "__main__":
    conversion()
    crossing()
