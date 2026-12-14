"""Constants and a correlated finite test of the uniform-law calculation."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")


def constants():
    for a in (Q(40546510, 10**8), Q(40546511, 10**8)):
        for k in range(1, 6):
            for d in range(2 * k, 3 * k + 1):
                cost = 1 - (a * d - 1) ** 2 / (2**k - 1)
                if d < 3 * k:
                    assert cost > Q(1, 5)
                elif k in (3, 4):
                    assert cost + Q(22, 100) * Q(25, 26) ** k * (1 - Q(2, 2**k)) > Q(
                        14, 100
                    )
                else:
                    assert cost > Q(16, 100)
        assert ((18 * a - 1) / (15 * a - 1)) ** 2 < 2
    assert Q(1, 5) - Q(22, 400) > Q(14, 100)
    assert Q(7, 100) * Q(125, 468) > Q(1869, 100000)
    assert 145 - 64**2 / 16 < -1
    assert 2**3 * 75 < 1000 and 2 * 125 < 1000
    assert 6**3 * 25 < 75**2
    assert (6 * 192**3 * 75 + 50 * 125) * Q(1, 10**13) < Q(32, 10**5)
    assert 4 * Q(1, 10**13) < Q(4054651, 2 * 10**7) - Q(1, 5)
    assert (100 - 2 * 730 * Q(1, 10**13)) ** 2 > 4 * 16 * 146
    print("Price, radius and mixture constants passed.")


def check_matrix(red, blue):
    a, b = (1 + 25 * red) / 26, (1 + 25 * blue) / 26
    c = (4 * red + 9 * blue) / 13
    assert c == (8 * a + 18 * b - 1) / 25
    large = (1 + c - 2 * a) / 36
    small = (1 + c - 2 * b) / 16
    opposite = (1 - c) / 24
    assert large + small == 2 * opposite
    v = (a + b) / 2
    for i, j in product(range(5), repeat=2):
        mean = Q()
        for cut in combinations(range(5), 2):
            pi = Q(1, 4) if i in cut else Q(1, 6)
            pj = Q(1, 4) if j in cut else Q(1, 6)
            both = (i in cut) == (j in cut)
            size, weight = (2, b) if i in cut else (3, a)
            val = pi * pj * (1 + c * (1 if both else -1))
            if both:
                val += weight * pi * (int(i == j) - Q(1, size))
            if i != j:
                assert val == large + (int(i in cut) + int(j in cut)) * (
                    opposite - large
                )
            mean += val / 10
        assert mean == (1 - v) / 25 + int(i == j) * v / 5


def correlations():
    # Coupled four-axis cut law. A common latent bit selects a five-cycle
    # or its complement. All two-site matrix entries still tensorize.
    alphabet = tuple(range(5))
    menus = [
        tuple(
            c
            for c in combinations(alphabet, 2)
            if int((c[1] - c[0]) in (1, 4)) == latent
        )
        for latent in (0, 1)
    ]
    for i in alphabet:
        for j in alphabet:
            tag = Q()
            for cut in combinations(alphabet, 2):
                coefficient = Q(10, 4) if i in cut else -Q(9, 6)
                tag += coefficient * (Q(1, 4) if j in cut else Q(1, 6))
            assert tag == int(i == j)
    for red, blue in product((Q(0), Q(1), Q(2, 3)), repeat=2):
        check_matrix(red, blue)
        a, b = (1 + 25 * red) / 26, (1 + 25 * blue) / 26
        c = (4 * red + 9 * blue) / 13
        tables = {}
        for cut in combinations(alphabet, 2):
            big = [i for i in alphabet if i not in cut]
            row = []
            for i, j in ((0, 1), (3, 2), (4, 4), (1, 2)):
                # Weighted inner product of two tests supported on one point.
                pi = Q(1, 4) if i in cut else Q(1, 6)
                pj = Q(1, 4) if j in cut else Q(1, 6)
                same = (i in cut) == (j in cut)
                v = pi * pj * (1 + c * (1 if same else -1))
                if same:
                    side = big if i in big else cut
                    v += (a if i in big else b) * pi * (int(i == j) - Q(1, len(side)))
                row.append(v)
            tables[cut] = row
        score = sum(
            prod(tables[cut][i] for i, cut in enumerate(cuts))
            for menu in menus
            for cuts in product(menu, repeat=4)
        ) / (2 * 5**4)
        v = (a + b) / 2
        assert score == ((1 - v) / 25) ** 3 * ((1 - v) / 25 + v / 5)
    print("Right inverse and two-color identities passed on a correlated mixture.")


if __name__ == "__main__":
    constants()
    correlations()
