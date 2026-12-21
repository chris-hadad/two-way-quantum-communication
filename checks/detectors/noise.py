"""Directed bounds for detector-noise.md. All inputs are exact."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")

NAMES = tuple(range(5))
CUTS = tuple(c for k in (1, 2) for c in combinations(NAMES, k))


def exp(x):
    assert abs(x) < 1
    a = sum(x**n / factorial(n) for n in range(23))
    error = 2 * abs(x) ** 23 / factorial(23)
    return a - error, a + error


def test():
    rows = (
        (".006284", ".2471", ".0007805503"),
        (".051", ".2437", ".00626396"),
        (".02", ".246", ".002477"),
    )
    for row in rows:
        m, k, target = map(F, row)
        for j in NAMES:
            f = [m if i != j else 1 - 4 * m for i in NAMES]
            assert sum(f) == 1 and min(f) == m
            for small in CUTS:
                numerator = sum(
                    p * exp(k * m * (1 if i in small else -1) / p)[1]
                    for i, p in enumerate(f)
                )
                assert numerator < exp(-target)[0]
        print("Minimum", m, "all 75 comparisons passed, nats above", target)
    assert F(".03142") / 5 == F(".006284") and 4 * F(".006284") == F(".025136")
    assert F(".255") / 5 == F(".051")
    assert exp(6 * F(".0007805503"))[0] > F(15625, 15552)
    assert exp(6 * F(".00626396") / 8)[0] > F(15625, 15552)


def adverse():
    # Bound logarithms of g_i/sum(f*g) at the adverse one-letter test.
    def series(x):
        z = (x - 1) / (x + 1)
        assert abs(z) < F(1, 4)
        tail = 2 * abs(z) ** 41 / (41 * (1 - z * z))
        v = 2 * sum(z**k / k for k in range(1, 41, 2))
        return v - tail, v + tail

    m = F(".006283")
    assert 5 * m == F(".031415")
    f = [m] * 4 + [1 - 4 * m]
    g = (1279, 1279, 780, 780, 998)
    assert sum(g[:2]) == sum(g[2:]) == 2558
    pairs = {(i, j): F(g[i] * g[j], 2558**2) for i, j in product(range(2), range(2, 5))}
    assert sum(pairs.values()) == 1
    marginal = [sum(v / 2 for edge, v in pairs.items() if i in edge) for i in NAMES]
    assert marginal == [F(x, 5116) for x in g]
    p = [x * y for x, y in zip(marginal, f)]
    normal = sum(p)
    p = [x / normal for x in p]
    assert sum(p) == 1
    low, high = (sum(x * series(x / y)[j] for x, y in zip(p, f)) for j in range(2))
    assert F(".00078043") < low < high < F(".000780434")
    assert exp(F(".000780434") * 6)[1] < F(15625, 15552)
    print("Single contribution alone fails at replacement .031415")


def choices():
    gap = F(".0064") * (1 + F("1.2555"))
    assert gap == F(".0144352")
    assert F(".9") + F(".1") * 2067 / F(5, 2) ** 8 < exp(F(".0492993") - gap)[0]
    assert exp(F("-.105361"))[1] < F(".9")
    assert exp(2 * (gap + F(".005361")))[1] < F(25, 24)
    assert 8 * F(".002477") - F(".005361") > gap
    counts, broad = Counter(), Counter()

    def weight(x):
        t = sum(x)
        return 16 + sum((t - i) % 5 == 0 for i in x)

    for j, x in enumerate(product(NAMES, repeat=8)):
        w = weight(x)
        assert 0 < w < 1024
        counts[j % 197] += 1
        broad[w] += 1
    assert Counter(counts.values()) == {1982: 26, 1983: 171}
    assert min(broad) == 16 and max(broad) == 24
    assert all(5**i * d % 197 for i, d in product(range(8), range(1, 5)))
    assert sum(w * c for w, c in broad.items()) > 6100 * 1024
    assert 8 * F(max(broad), 1024) * F(".020412") < F(".00383")
    assert exp(2 * F(".020412"))[0] > F(25, 24)
    assert weight([0] * 8) == 24
    for i, shift in product(range(8), range(1, 5)):
        x = [0] * 8
        x[i] = shift
        assert weight(x) == 17
    print("Mixed rule on 390625 words, all 198 labels and both bounds passed")


if __name__ == "__main__":
    test()
    adverse()
    choices()
