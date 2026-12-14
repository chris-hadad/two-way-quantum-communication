"""Rational checks for uniform survivors with a correlated word prior."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Enable assertions.")

SITES = tuple(range(5))
CUTS = tuple(combinations(SITES, 2))


def constants():
    # Enclose ln(3/2) using atanh(1/5).
    u = Q(1, 5)
    lo = sum(2 * u**j / j for j in range(1, 15, 2))
    hi = lo + 2 * u**15 / (15 * (1 - u**2))
    for k in range(1, 11):
        for size in range(2 * k, 3 * k + 1):
            for alpha in (lo, hi):
                cost = 1 - (size * alpha - 1) ** 2 / (2**k - 1)
                if k == 3 and size == 9:
                    assert -Q(26, 10**4) < cost < 0
                    continue
                assert cost > Q(38, 10**4)
                if k >= 3 and size < 3 * k:
                    assert cost > Q(2, 10)
                    if k == 3:
                        assert cost > Q(28, 100)
    # Beyond k=5 even the all-large numerator grows by a factor below 2.
    assert (1 + 3 * hi / (15 * lo - 1)) ** 2 < 2
    assert (Q(26, 10**4) + Q(25, 10**4)) * 35 < Q(2, 10) - Q(25, 10**4)
    assert Q(25, 10**4) * Q(5, 36) > Q(3, 10**4)
    assert Q(28, 100) / 100 > Q(26, 10**4)
    assert Q(1, 5) - Q(2, 100) == Q(1, 6) + Q(16, 100) / 12
    assert Q(1, 5) - Q(13, 72) * Q(4, 5) == Q(5, 18) / 5
    assert Q(3, 2) * (Q(2, 3) * Q(2449, 1000) - 1) ** 2 / 7 > Q(1, 14)
    assert Q(2449, 1000) ** 2 < 6
    assert Q(1, 2) * (1 - (Q(9, 4) - 1) / 4) > Q(1, 14)
    assert Q(9, 4) ** 2 > 5
    assert comb(3, 3) == 1 and Q(4, 18) < 1
    print("All sign, cost, gap and projection inequalities passed.")


def solve(edges, tight):
    rows = [[Q(i in e) for e in edges] + [Q(1)] for i in tight]
    for j in range(len(edges)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [v / rows[j][j] for v in rows[j]]
        for i in range(len(rows)):
            if i != j:
                rows[i] = [a - rows[i][j] * b for a, b in zip(rows[i], rows[j])]
    w = tuple(v[-1] for v in rows)
    if (
        min(w) <= 0
        or min(sum(y for y, e in zip(w, edges) if i in e) for i in SITES) < 1
    ):
        return None
    return w


def covers():
    extreme = set()
    for size in (3, 4, 5):
        for support in combinations(CUTS, size):
            for tight in combinations(SITES, size):
                w = solve(support, tight)
                if w:
                    extreme.add((support, w))
    counts = Counter()
    for edges, w in extreme:
        deg = tuple(sorted(sum(i in e for e in edges) for i in SITES))
        counts[deg] += 1
        if deg[-1] >= 3 or len(edges) == 3:
            assert set(w) == {1}
        elif deg[0] == 2:
            assert set(w) == {Q(1, 2)}
        else:
            assert sorted(w) == [Q(1, 2)] * 3 + [1]
    assert counts == {
        (1, 1, 1, 1, 4): 5,
        (2, 2, 2, 2, 2): 12,
        (1, 1, 1, 1, 2): 30,
        (1, 1, 2, 2, 2): 10,
    }
    print("All extreme covers", len(extreme), sorted(counts.items()))


def local_basis():
    for cut in CUTS:
        large = [j for j in SITES if j not in cut]
        basis = [
            [1] * 5,
            [1 if j in large else -1 for j in SITES],
            [int(j == cut[0]) - int(j == cut[1]) for j in SITES],
            [int(j == large[0]) - int(j == large[1]) for j in SITES],
            [(1 if j != large[2] else -2) if j in large else 0 for j in SITES],
        ]
        rho = [Q(1, 4) if j in cut else Q(1, 6) for j in SITES]

        def norm2(row):
            return sum(r * v * v for r, v in zip(rho, row))

        centered = [[v - Q(sum(a), 5) for v in a] for a in basis]
        image = [[Q(sum(a) + a[z], 6) for z in cut] for a in basis]
        for i, j in combinations(range(5), 2):
            assert not sum(r * u * v for r, u, v in zip(rho, basis[i], basis[j]))
            assert not sum(u * v for u, v in zip(centered[i], centered[j]))
            assert not sum(u * v for u, v in zip(image[i], image[j]))
        assert [sum(y * y for y in b) / norm2(a) for a, b in zip(basis, centered)] == [
            0,
            Q(24, 5),
            4,
            6,
            6,
        ]
        assert [sum(y * y for y in b) / 2 / norm2(a) for a, b in zip(basis, image)] == [
            1,
            0,
            Q(1, 18),
            0,
            0,
        ]
        # One representative disconnected contrast. Components 01 and 234.
        if set(cut) <= {2, 3, 4}:
            v = (3, 3, -2, -2, -2)
            assert Q(5, 6) * sum(v[j] for j in cut) ** 2 == Q(4, 9) * sum(
                x * x for x in v
            )
    print("All ten tilted bases, including outside-axis averaging, passed.")


def latent():
    # A hidden choice between two complementary five-cycles, common
    # to four axes. Each crossing is chosen independently given the choice.
    cycles = [[e for e in CUTS if ((e[1] - e[0]) in (1, 4)) == case] for case in (0, 1)]
    laws = []
    for menu in cycles:
        edges = {e: sum(len(set(c) & set(e)) == 1 for c in menu) for e in CUTS}
        assert sum(edges.values()) == 30
        marginal = [sum(v for e, v in edges.items() if j in e) for j in SITES]
        assert marginal == [12] * 5
        laws.append(edges)
    assert laws[0] != laws[1]
    pair = (0, 1)
    assert sum(w[pair] ** 2 for w in laws) * 2 > sum(w[pair] for w in laws) ** 2
    # Explicitly check all survivor words and a joint fourth-order statistic.
    contrast = (1, -1, 0, 0, 0)
    table = Counter()
    for x in product(SITES, repeat=4):
        count = sum(prod(sum(w[e] for e in CUTS if j in e) for j in x) for w in laws)
        assert count == 2 * 12**4
        table[prod(contrast[i] for i in x)] += count
    assert table[1] == table[-1] and sum(table.values()) == 2 * 60**4
    print(
        "Latent selector, correlated pair words and all 625 survivor probabilities passed."
    )


if __name__ == "__main__":
    constants()
    covers()
    local_basis()
    latent()
