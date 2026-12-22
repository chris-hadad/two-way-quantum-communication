"""Exact Pauli checks for Khandelwal and Tavakoli, Supplement D, Eqs. (29)–(32)."""

from fractions import Fraction as F
from itertools import product
from math import comb
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")

# Eq. (29), also arXiv:2503.00956v2 (D13). Powers of v, then gamma, ascending.
P = (
    (1,),
    (9, 15),
    (53, 79, 56),
    (77, -437, 64, 656),
    (-29, 795, 888, -1552, -1536),
    (-1061, 1645, 3328, -8480, -3520, 5568),
    (1575, -4787, 3176, -992, 832, 10432, -1024),
    (-625, 3065, -9280, -1392, 20160, -1728, -14336, -4096),
    (0, -375, 1768, -4624, 448, 18496, -17408, -12288, 16384),
)
TABLE = (
    (1,),
    (17, 32),
    (144, 472, 384),
    (640, 2272, 3024, 2048),
    (1536, 6464, 12224, 12928, 4096),
    (1024, 7680, 29120, 43392, 15360),
    (0, 2048, 30208, 71168, 33792, -8192),
    (0, 0, 11264, 24576, -9216, -26624),
    (0, 0, 0, -16384, -65536, -65536),
)


def polynomial(g, v):
    return sum(
        v**i * sum(a * g**j for j, a in enumerate(row)) for i, row in enumerate(P)
    )


def coefficients():
    # Invert both changes of variables directly. Entry (i,j) contributes
    # v^i (1-v)^(8-i) gamma^j (1-gamma)^(i-j) times the printed coefficient.
    terms = [[0] * (i + 1) for i in range(9)]
    for i, row in enumerate(TABLE):
        for j, a in enumerate(row):
            for p, q in product(range(9 - i), range(i - j + 1)):
                terms[i + p][j + q] += (
                    a * (-1) ** (p + q) * comb(8 - i, p) * comb(i - j, q)
                )
    assert tuple(map(tuple, terms)) == P
    assert all(min(row) > 0 for row in TABLE[:6])
    # For 0<w<=1 use positive prefix sums, for w>=1 negative suffix sums.
    assert all(sum(TABLE[6][:i]) >= 0 for i in range(1, len(TABLE[6]) + 1))
    assert sum(TABLE[6]) > 0
    assert all(sum(TABLE[7][i:]) <= 0 for i in range(len(TABLE[7])))
    assert max(TABLE[8]) == 0 and min(TABLE[8]) < 0
    g = F(4, 5)
    assert polynomial(g, F(70213448, 10**8)) > 0 > polynomial(g, F(70213449, 10**8))
    assert polynomial(g, 3) < 0 < polynomial(g, 4)
    print(
        "Table 2 recovers Eq. (29). At 4/5 the physical root lies between 0.70213448 and 0.70213449."
    )
    print("A second root lies outside the physical interval, between 3 and 4.")


def lengths(g, s, v, y):
    r = (1 - v) / (4 * v)
    z = r * (1 - y * y)
    return (g - z) ** 2 + (2 * r * y) ** 2, z * z + (s - 2 * r * y) ** 2, 1 + 2 * r


def discriminant(g, s, v):
    def quartic(y):
        # A-B has degree at most two, A+B at most four.
        A, B, limit = lengths(g, s, v, y)
        return (4 * v) ** 4 * (limit**4 - 2 * limit**2 * (A + B) + (A - B) ** 2)

    # Recover a*y^4 + b*y^3 + c*y^2 + d*y + e by even and odd parts.
    m, n, e, p, q = map(quartic, range(-2, 3))
    a = (q + m - 4 * (p + n) + 6 * e) / 24
    b = (q - m - 2 * (p - n)) / 12
    c, d = (p + n) / 2 - e - a, (p - n) / 2 - b
    assert quartic(3) == 81 * a + 27 * b + 9 * c + 3 * d + e
    invariant_i = 12 * a * e - 3 * b * d + c * c
    invariant_j = (
        72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * b * b * e - 2 * c**3
    )
    return (4 * invariant_i**3 - invariant_j**2) / 27


def interpolation():
    # The scaled quartic's coefficients have v degree <=4 and total degree
    # <=4 in g,s. Its discriminant is homogeneous of degree six. Negating s
    # reflects y, so replacing s^2 by 1-g^2 leaves degree <=24 in each of g,v.
    for k in range(25):
        g, s = F(1 - k * k, 1 + k * k), F(2 * k, 1 + k * k)
        assert g * g + s * s == 1
        assert polynomial(g, 0) == 1
        assert polynomial(g, 1) == -16384 * g**3 * (1 - g) * (1 - g * g) ** 2
        for v in map(F, range(1, 26)):
            # Scaling the quartic by (4v)^4 multiplies its disc by (4v)^24.
            factor = (
                -(2**34) * v * (1 + g) * (1 - v) ** 9 * (1 + v) ** 4 * (1 + 3 * v) ** 2
            )
            assert discriminant(g, s, v) == factor * polynomial(g, v)
    print("Pauli discriminant and endpoints passed the 25 by 25 interpolation check.")


def substitution(g, s, v, y, xi):
    """Check the two radicands of (30), the repeated radicand in (32) and (31)."""
    x = (1 - v) * y * y / 8
    # The radical below includes the factor sqrt(2). Check the branch too.
    root = s * y * (1 - v) / 2
    assert root >= 0 and root**2 == 2 * x * (g * g - 1) * (v - 1)
    first = (
        64 * x * x
        - v * (32 * root + 16 * g * g * v - 17 * v + 2)
        - 16 * x * (v - 1)
        + 1
    )
    second = 64 * x * x + 16 * x * (4 * g * v + 1 - v) + (4 * g * v + v - 1) ** 2
    A, B, limit = lengths(g, s, v, y)
    assert (first, second) == ((4 * v) ** 2 * B, (4 * v) ** 2 * A)
    assert 4 * v * limit == 2 * (1 + v)

    # Eq. (31), also (D15). Positive signs as printed, then just two flips.
    y3, z2 = (1 - v) / 8, (1 - 8 * x - v) / 8
    z1 = (xi - 8 * x - v + 1) / 16
    total = (1 + v) / 4
    for sign in (1, -1):
        y1 = (sign * xi + 8 * x + 4 * g * v + 3 * v + 1) / 16
        y4 = (sign * xi - 8 * x - 4 * g * v + v + 3) / 16
        z3 = F(1, 2) - (y1 + x + y3 + y4 + z1 + z2)
        assert y1 + y4 == total + sign * xi / 8
        if sign == 1:
            assert y1 + z1 == (1 + v + 2 * g * v) / 8 + xi / 8
            assert z3 == z1 - z2 - xi / 4
            continue
        assert z1 + z3 == xi / 8 and z1 == z2 + z3
        assert y1 + z1 == (1 + v + 2 * g * v) / 8 and y4 + z3 == (1 + v - 2 * g * v) / 8
        assert x + z2 == y3
        # These determinant identities hold with xi free. Both vanish
        # on the two positive-root equations, with coherences adding to vs/4.
        u = y3 * y
        assert u * u == x * y3
        assert 256 * (y1 * y4 - u * u) == (2 * (1 + v) - xi) ** 2 - second
        assert 256 * (z1 * z3 - (v * s / 4 - u) ** 2) == xi * xi - first
    return first, second, (y1, x, y3, y4, z1, z2, z3)


def auxiliary():
    # Clear (1+k^2)^2 on the circle. The identities have degrees at most
    # four in k and y, two in v and xi. All radical branches are nonnegative.
    grid = [F(j, 4) for j in range(5)]
    for k, y, v, xi in product(grid, grid, grid[1:4], grid[:3]):
        g, s = (1 - k * k) / (1 + k * k), 2 * k / (1 + k * k)
        substitution(g, s, v, y, xi)
    # Physical solutions of (30) at opposite y endpoints, with xi>0.
    # These test the sign repair without assuming either is optimal.
    for g, s, v, y, xi in (
        (F(35, 37), F(12, 37), F(37, 51), 0, F(50, 51)),
        (F(8, 17), F(15, 17), F(51, 71), 1, F(140, 71)),
    ):
        first, second, values = substitution(g, s, v, y, xi)
        assert g * g + s * s == 1 and 0 < xi < 2 * (1 + v)
        assert xi**2 == first and (2 * (1 + v) - xi) ** 2 == second
        assert min(values) >= 0 and sum(values) == F(1, 2)
        assert v * s / 4 >= y * values[2]
    print(
        "Eqs. (30) and (32) reduce to the two lengths. The printed Eq. (31) exceeds the outer sum by xi/8."
    )
    print("Flipping xi only in y1 and y4 restores both blocks.")


if __name__ == "__main__":
    coefficients()
    interpolation()
    auxiliary()
