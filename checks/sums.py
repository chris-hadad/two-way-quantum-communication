"""Exact arithmetic for the bound on a complete sum of signed triples."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Enable assertions.")


def log_bounds(r, count=50):
    """Enclose ln r with positive atanh series and a geometric tail."""
    z = (r - 1) / (r + 1)
    assert 0 < z < 1
    lo = sum(2 * z**i / i for i in range(1, 2 * count, 2))
    hi = lo + 2 * z ** (2 * count + 1) / ((2 * count + 1) * (1 - z * z))
    assert hi - lo < Q(1, 10**25)
    return lo, hi


def projection(n):
    ratios = []
    for m in range(2, n):
        ratios.append(1 / (1 + Q(4, m) + Q(1, comb(m, 2))))
    for m in range(3, n + 1):
        ratios.append(1 / (1 + Q(m, 9) + Q(2, m - 1) + Q(1, 3 * comb(m - 1, 2))))
        if m >= 4:
            ratios.append(1 / (1 + Q(4, m - 2) + Q(1, comb(m - 2, 2))))
    return max(ratios)


def constants():
    l2, u2 = log_bounds(Q(2))
    l3, u3 = log_bounds(Q(3))
    al, au = log_bounds(Q(3, 2))
    ll, lu = log_bounds(Q(5, 2))
    extra = log_bounds(Q(129, 125))[1]
    budget = Q(13, 10000)
    assert 1 + Q(1, 2) * Q(2, 5) ** 3 == Q(129, 125)
    assert lu - budget < Q(132006, 100000) * l2 < 5 * l3 / 6
    h = (u2 + u3) / 2
    room = ll - budget - h
    assert room > 0
    for b in (0, Q(2, 7)):
        assert (l2 + l3 + al * b) / 2 > u2 * (1 + b)
    for n in range(3, 15):
        cap = (budget * n + extra) / al
        c = projection(n)
        if n == 14:
            c = Q(1)
        if n < 5:
            assert 3 * cap * au / (2 * n) < room
        else:
            assert c * cap * au**2 < 4 * n * room**2
            if n == 5:
                assert c == Q(9, 19)
                tighter = l2 * Q(1320041, 10**6) - h
                assert tighter > 0 and c * cap * au**2 < 4 * n * tighter**2
        print("n, projection, second moment bound", n, c, round(float(cap), 8))


def cube_check():
    # For the four-triple trial, compare the projection in the proof
    # with a direct sum on every distinct type of original word.
    triples = ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5))
    marks = (1, -1, 0, 0, 0)
    types = set(combinations(marks, 2))
    assert types == {(1, -1), (1, 0), (-1, 0), (0, 0)}

    def polynomial(x):
        return sum(
            (-1 if j == 0 else 1) * prod(x[i] for i in tri)
            for j, tri in enumerate(triples)
        )

    for n in (3, 4):
        js = tuple(combinations(range(n), 3))
        signs = {
            tuple(prod(x[i] for i in j) for j in js) for x in product((-1, 1), repeat=n)
        }
        assert len(signs) == 2 ** len(js)
    assert {polynomial(x) for x in product(marks, repeat=6)} == {-2, -1, 0, 1, 2}
    assert (
        sum(polynomial(x) ** 2 for x in product(marks, repeat=6))
        == 5**6 * Q(8, 125) * 4
    )
    c = projection(6)
    orientations = list(product(range(2), repeat=6))
    for a in product(types, repeat=6):
        raw = [polynomial(x) for x in product(*a)]
        z = [i + j for i, j in a]
        assert sum(raw) == 8 * polynomial(z)
        assert abs(sum(raw)) <= 16
        row = [
            sum((1 - 2 * t[i]) * r for t, r in zip(orientations, raw)) for i in range(6)
        ]
        for i, (first, second) in enumerate(a):
            test = z.copy()
            test[i] = first - second
            zero = z.copy()
            zero[i] = 0
            assert 8 * (polynomial(test) - polynomial(zero)) == row[i]
            assert abs(row[i]) <= 32
        assert sum(abs(x) for x in row) <= 256
        assert sum(x * x for x in row) <= 64 * c * sum(x * x for x in raw)
    print("All 4096 word types and their 64 orientations passed.")


if __name__ == "__main__":
    constants()
    cube_check()
