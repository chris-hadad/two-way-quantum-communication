"""Check the two orientation bounds, including the smallest closed component."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Enable assertions.")

F = (1, -1, 0, 0, 0)
TRIPLES = ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5))
CUTS = tuple(combinations(range(5), 2))


def constants():
    high, low = Q(13, 31), Q(12, 31)
    assert high**3 <= Q(272, 1000) ** 2
    assert Q(1, 62) ** 2 <= Q(25, 1000) ** 2 * high
    assert (high**6 - low**6) / 12 < Q(175, 10**6)


def local():
    # Compare every pair of possibly coincident forced/fair experiments.
    def law(v):
        return [
            prod(1 + a * b for a, b in zip(v, s)) for s in product((-1, 1), repeat=2)
        ]

    types = list(product((-1, 0, 1), repeat=2))
    for v, w in product(types, repeat=2):
        tv = Q(sum(abs(a - b) for a, b in zip(law(v), law(w))), 8)
        avg = sum((0, 2, 3)[sum(map(abs, u))] for u in (v, w)) * Q(1, 4)
        assert tv <= avg
    assert Q(sum(abs(a - b) for a, b in zip(law((0, 0)), law((1, 1)))), 8) == Q(3, 4)
    # Tilted mark means and products for every relative placement.
    for c in CUTS:
        mass = [12 + int(i in c) for i in range(5)]
        assert sum(mass) == 62
        assert abs(sum(x * y for x, y in zip(F, mass))) <= 1
        for i, j in CUTS:
            overlap = abs(F[i]) + abs(F[j])
            val = F[i] * mass[i] - F[j] * mass[j]
            assert 12 * overlap <= abs(val) <= 13 * overlap
            assert val * (F[i] - F[j]) >= 0
    # Direct five-site neighborhoods of two incident triples.
    for pair in ((0, 1), (1, 2), (3, 4)):
        counts = Counter()
        for i, j, k, u, v in product(range(5), repeat=5):
            first = abs(F[i] * F[j] * F[k])
            second = int(i in pair) * abs(F[u] * F[v])
            counts[2 * first + 2 * second - first * second] += 1
        assert counts[3] == 16 * len(set(pair) & {0, 1})
        assert counts[2] == 2 * (200 - counts[3])
    print("All 81 two-sign pairs, tilted marks and three overlap types passed.")


def direct():
    # Evaluate (1) and the tilted expansion on each of 15,625 true
    # survivor strings for four signs, with an independent binning check.
    for second in ((0, 1), (1, 2), (3, 4)):
        marks = [[F for _ in range(6)] for _ in TRIPLES]
        marks[1][0] = tuple(int(i == second[0]) - int(i == second[1]) for i in range(5))
        tilted = [[12 + int(k in CUTS[i]) for k in range(5)] for i in range(6)]
        # Monomial histograms suffice only after computing the true local
        # values and the tilt on all x, including off-support inputs.
        hist = Counter()
        for x in product(range(5), repeat=6):
            u = tuple(
                prod(marks[j][i][x[i]] for i in edge) for j, edge in enumerate(TRIPLES)
            )
            hist[u] += prod(tilted[i][site] for i, site in enumerate(x))
        assert sum(hist.values()) == 62**6
        expansion = {}
        for chosen in product(range(2), repeat=4):
            expansion[chosen] = prod(
                sum(
                    tilted[i][site]
                    * prod(
                        marks[j][i][site]
                        for j, e in enumerate(TRIPLES)
                        if chosen[j] and i in e
                    )
                    for site in range(5)
                )
                for i in range(6)
            )
        assert (expansion[(1, 1, 1, 1)] != 0) == (second != (3, 4))
        totals = Counter()
        for b in product((-1, 1), repeat=4):
            exact = sum(
                freq * prod(1 + s * v for s, v in zip(b, u)) for u, freq in hist.items()
            )
            sum_terms = sum(
                coef * prod(s**j for s, j in zip(b, pattern))
                for pattern, coef in expansion.items()
            )
            assert exact == sum_terms and exact >= 0
            totals[prod(b)] += exact
        assert sum(totals.values()) == 16 * 62**6
        for sign in (-1, 1):
            assert totals[sign] == 8 * (62**6 + sign * expansion[(1, 1, 1, 1)])
    print("Original six-axis law, sixteen sign strings and parity bins passed.")


def selections():
    # Count every rooted connected set for a closed prism and after
    # removing one vertex (the unused ends become private incidences).
    for length in (3, 4, 5):
        pairs = [(i, (i + 1) % length) for i in range(length)]
        pairs += [(i + length, j + length) for i, j in pairs]
        pairs += [(i, i + length) for i in range(length)]
        axes = [
            {i for i, pair in enumerate(pairs) if j in pair} for j in range(2 * length)
        ]
        for size in (len(axes), len(axes) - 1):
            count = Counter()
            for k in range(1, size + 1):
                for subset in combinations(range(size), k):
                    part = {subset[0]}
                    for _ in subset:
                        part |= {
                            j for j in subset if any(axes[i] & axes[j] for i in part)
                        }
                    if len(part) < k:
                        continue
                    exposed = sum(
                        v == 1
                        for v in Counter(i for j in subset for i in axes[j]).values()
                    )
                    assert max(0, 3 * k - k * (k - 1)) <= exposed <= k + 2
                    assert (exposed - k) % 2 == 0
                    for root in subset:
                        count[root, k, exposed] += 1
            for (root, k, a), num in count.items():
                assert num <= comb(k - 1 + a, a)
                if not a:
                    assert size == k == len(axes) and num == 1
    print("Rooted connected selections on six open and closed graphs passed.")


if __name__ == "__main__":
    constants()
    local()
    direct()
    selections()
