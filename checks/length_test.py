"""Independent rational checks for the uniform length bound. Standard library, one process."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def log_unit(x):
    """Enclose ln x on [1,2] by 16 terms and a geometric remainder."""
    assert 1 <= x <= 2
    u = F(x - 1, x + 1)
    lo = 2 * sum(u**j / j for j in range(1, 32, 2))
    return lo, lo + 2 * u**33 / (33 * (1 - u * u))


@cache
def log_bounds(x):
    assert x > 0
    j = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2) ** j:
        j -= 1
    lo, hi = log_unit(x / F(2) ** j)
    a, b = log_unit(F(2))
    return lo + min(j * a, j * b), hi + max(j * a, j * b)


def scalars():
    a, b = log_unit(F(3, 2))
    assert F(405465, 10**6) < a <= b < F(405466, 10**6)
    assert 0 < (9 * a - 1) ** 2 / 7 - 1 <= (9 * b - 1) ** 2 / 7 - 1 < F(3, 1000)
    for m in range(1, 5):
        for d in range(2 * m, 3 * m + 1):
            if (m, d) != (3, 9):
                assert max((d * a - 1) ** 2, (d * b - 1) ** 2) < 2**m - 1
    assert (15 * b - 1) ** 2 < 2 * (12 * a - 1) ** 2
    assert 5 * b / 2 < 2
    eta = F(1, 20_000)
    assert 1 / (1 - 4 * eta) < 2 and 8 * eta < F(1, 1536)
    assert F(1, 4 * 2 * 32 * 6) == F(1, 1536)
    assert 4 * 87 > 18**2
    assert 33 * (1 - 15 * F(3, 1000)) > 31
    assert 32 * (1 - 3 * F(3, 1000)) > 31
    print("Log interval, spectral signs, Jensen constants and separation pass.")


def tails():
    def tail(n, k):
        return F(sum(comb(n, i) for i in range(k, n + 1)), 2**n)

    earlier = {}
    for n in range(4, 257):
        k = min(n, (n + 1) // 2 + 3)
        p, q = tail(n, k), tail(n - 3, k - 3)
        assert n * q / p >= F(8 * k * (k - 1) * (k - 2), (n - 1) * (n - 2))
        if n >= 6:
            assert q >= F(1, 16) and n * q / p > 33
            if n >= 8:
                assert q >= earlier[n - 2]
        earlier[n] = q
        assert n * (q - F(3, 1000) * (1 - q)) > 31 * p
    print("Direct binomial stress check passes at lengths 4 through 256.")


def latin():
    # Index a crossing row by its small part, a column by an unordered pair.
    pairs = list(map(frozenset, combinations(range(5), 2)))
    T = [[F(len(j & a) == 1, 6) for a in pairs] for j in pairs]
    inverse = [[1 if j & a else -2 for j in pairs] for a in pairs]
    for i, j in product(range(10), repeat=2):
        assert sum(T[i][k] * inverse[k][j] for k in range(10)) == (i == j)
    # Fix c = {0,1}^3. Remove the scalar h=(9a-1)/7 from k.
    g = {x: 2 * int(sum(x) % 3 == 0) - 1 for x in product(range(2, 5), repeat=3)}
    v = {x: F(y) + F(1, 3) for x, y in g.items()}
    assert sum(y * y for y in v.values()) == 27 * F(8, 9)
    for i in range(3):
        for x in v:
            assert sum(v[x[:i] + (j,) + x[i + 1 :]] for j in range(2, 5)) == 0
    coeff = [
        [sum(inverse[pairs.index({x, y})][j] for y in range(2)) for j in range(10)]
        for x in range(2, 5)
    ]
    z = [
        sum(
            val * coeff[x - 2][i] * coeff[y - 2][j] * coeff[w - 2][last]
            for (x, y, w), val in v.items()
        )
        / 216
        for i, j, last in product(range(10), repeat=3)
    ]
    assert sum(z) == 0 and max(map(abs, z)) == F(4, 3)
    assert sum(val != 0 for val in z) == 9**3
    assert (9 * log_unit(F(3, 2))[1] - 1) / 7 < F(1, 2)
    print("Crossing inverse, Latin contrasts and all 1,000 corrections pass.")


def stress_entropy(shape):
    """Evaluate the actual conditional penalty using exact oriented cells."""
    words = list(product(*(list(product(range(d), range(d, 5))) for d in shape)))
    N = len(words)
    # Extremal clipped weights. The adversarial tilt can correlate with them.
    base = [F(3, 2) if i % 2 else F(1, 2) for i in range(N)]
    assert sum(base) == N
    cells = []
    for i, a in enumerate(words):
        for bits in product(range(2), repeat=len(shape)):
            x = tuple(pair[b] for pair, b in zip(a, bits))
            e = tuple(pair[1 - b] for pair, b in zip(a, bits))
            likelihood = 1 + F((-1) ** sum(x), 4)
            cells.append((i, e, likelihood))
    for weights in (
        [int(i == 0) for i in range(N)],
        [int(i % 5 == 0) for i in range(N)],
        [1 + (7 * i) % 13 for i in range(N)],
    ):
        f = [F(N * w, sum(weights)) for w in weights]
        actual, reference = defaultdict(F), defaultdict(F)
        for i, e, b in cells:
            actual[e] += f[i] * b
            reference[e] += base[i] * b
        penalty = sum(
            f[i] * b * log_bounds(f[i] * reference[e] / (base[i] * actual[e]))[0]
            for i, e, b in cells
            if f[i]
        ) / len(cells)
        divergence = sum(x * log_bounds(x / y)[1] for x, y in zip(f, base) if x) / N
        assert penalty > divergence / 8


if __name__ == "__main__":
    scalars()
    tails()
    latin()
    for shape in product([1, 2], repeat=3):
        stress_entropy(shape)
    print("24 conditional entropy stress cases pass at t=1/4.")
