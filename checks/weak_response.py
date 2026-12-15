"""Exact scalar and finite matrix checks for the response at omission."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions")

A = Q("0.40546510810"), Q("0.40546510811")
D = (0, 2, 3)


def scalar():
    a0 = 2 * sum(Q(1, j * 5**j) for j in range(1, 65, 2))
    assert A[0] < a0 < a0 + Q(50, 24 * 65 * 5**65) < A[1]
    for m in range(1, 5):
        for size in range(2 * m, 3 * m + 1):
            values = [(a * size - 1) ** 2 / (2**m - 1) for a in A]
            assert max(values) / (1 - Q(1, 2**m)) < Q("1.21")
            if (m, size) == (3, 9):
                for x in values:
                    assert Q(".00014433586") < (x - 1) / 18 < Q(".00014433588")
            else:
                assert max(values) < 1
    assert (15 * A[1] - 1) ** 2 < 2 * (12 * A[0] - 1) ** 2
    assert Q(16, 15) < Q("1.21")


def qmax(m):
    # For each multiaffine vertex only the number of upper ends matters.
    best = None
    for h in range(m + 1):
        weights = [{0: Q(1, 36), 3: Q(5, 36)}] * h + [{2: Q(1, 4), 3: Q(1, 4)}] * (
            m - h
        )
        v = Q(13, 18) ** m if h == m else Q(0)
        for d in product(*weights):
            k = m - d.count(0)
            if k:
                v += (
                    max((a * sum(d) - 1) ** 2 for a in A)
                    / (1 - Q(1, 2**k))
                    * prod(w[j] for w, j in zip(weights, d))
                )
        v = (v - 1) / 2
        best = max((v, h), best or (v, h))
    return best


def comparison():
    for m in range(1, 8):
        bound, degree = qmax(m)
        assert (m == 1 and degree == 1 and bound < -Q(".1323851477")) or (
            m >= 2 and bound < -Q(".18")
        )
        print(
            "active axes",
            m,
            "upper endpoints",
            degree,
            "coefficient upper in 1e-12",
            -((-bound * 10**12) // 1),
        )
    assert (Q(13, 18) ** 8 - 1) / 2 + (24 * A[1] - 1) ** 2 / 256 < -Q(".165")
    assert (27 * A[1] - 1) ** 2 < 2 * (24 * A[0] - 1) ** 2


def incidence():
    edges = list(combinations(range(5), 2))

    def entry(s, t):
        return 1 if set(s) & set(t) else -2

    def crosses(s, t):
        return len(set(s) & set(t)) == 1

    for e in edges:
        assert sum(abs(entry(e, r)) for r in edges) == 13
        for f in edges:
            assert sum(entry(e, r) * crosses(r, f) for r in edges) == 6 * (e == f)


def cubes():
    # For every line only endpoint triples can maximize variance.
    def var(line):
        return sum(Q(x * x, 3) for x in line) - Q(sum(line), 3) ** 2

    assert max(map(var, product((-1, 1), repeat=3))) == Q(8, 9)
    for j in range(3):
        for x in range(3):
            for y in range(3):
                rows = [[x, y] for _ in range(3)]
                for k in range(3):
                    rows[k].insert(j, k)
                line = [1 - 2 * (sum(u) % 3 == 0) for u in rows]
                assert sum(line) == 1 and var(line) == Q(8, 9)


def radius():
    # All terms in the rescaled bounds decrease or stay constant for n >= 1.
    assert Q(6) * Q("1.1") ** 2 < 9
    assert Q(9, 8) ** 2 >= Q(5, 4)
    assert Q(1, 2) * 13 * Q(5, 4) < 17
    assert Q("0.01") / 20 <= Q(".001")
    assert Q(6, 2000) <= Q(".003")
    assert Q(".997") / (2 * Q("1.003")) > Q(".48")
    assert 6 * Q(3, 17) + Q("2.02") * Q(9, 17) + 1 < 6
    assert Q("3.21") * Q(9, 8 * 17) + Q("4.26") * Q(27, 8 * 17) + 1 < 6
    assert (
        Q("4.41") * Q(243, 64 * 20)
        + Q("2.31") * Q(81, 64 * 20)
        + Q("1.1") * Q(153, 8 * 20)
        < 8
    )
    assert Q("1.003") * 36 / (Q(".96") * (1 - Q(".0006") / Q(".48"))) < 38
    assert Q(".132") - Q(".08") - Q(".0038") > Q(".048")
    t = Q(".004")
    assert Q(".132") - Q("26.5") * t - 891 * t * t > Q(".011")
    assert 4 * 3 * t + Q("15.2") * t * t < A[0] / 2
    assert 4 * Q(".01") / 20 + Q(".0001") < A[0] / 2


if __name__ == "__main__":
    scalar()
    comparison()
    incidence()
    cubes()
    radius()
    print("checked free and balanced bounds, all degrees and certified radii")
