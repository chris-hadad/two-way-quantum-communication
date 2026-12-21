"""Check the Pauli visibility identity for Appendix D of arXiv:2503.00956v2."""

from fractions import Fraction as F
from itertools import permutations
from math import comb, prod
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")

# Eq. (40) in arXiv HTML. Increasing v degree, then increasing gamma degree.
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


def polynomial(g, v):
    return sum(
        v**i * sum(c * g**k for k, c in enumerate(row)) for i, row in enumerate(P)
    )


def sign_check():
    # Coefficient of r^i in (1+r)^8 P(g,r/(1+r)), then g=w/(1+w).
    for i in range(9):
        a = [
            sum(comb(8 - j, i - j) * P[j][k] for j in range(k, i + 1))
            for k in range(i + 1)
        ]
        row = [
            sum(a[k] * comb(i - k, j - k) for k in range(j + 1)) for j in range(i + 1)
        ]
        print(i, row)
        if i <= 5:
            assert min(row) >= 0 and row[0] > 0
        elif i == 6:
            assert row == [0, 2048, 30208, 71168, 33792, -8192, 0]
        elif i == 7:
            assert row == [0, 0, 11264, 24576, -9216, -26624, 0, 0]
            assert sum(row) == 0
        else:
            assert row == [0, 0, 0, -16384, -65536, -65536, 0, 0, 0]
    assert polynomial(0, 1) == polynomial(1, 1) == 0


TERMS = [
    ((-1) ** sum(i > j for k, i in enumerate(p) for j in p[k + 1 :]), p)
    for p in permutations(range(6))
    if all(0 <= col - row % 3 <= 3 for row, col in enumerate(p))
]


def det(a, b, c, d, e):
    # Shift the coefficient rows of G' and 4G-uG' by zero, one and two.
    rows = []
    for coeffs in ([4 * a, 3 * b, 2 * c, d], [b, 2 * c, 3 * d, 4 * e]):
        for i in range(3):
            rows.append([0] * i + coeffs + [0] * (2 - i))
    return sum(sign * prod(rows[i][j] for i, j in enumerate(p)) for sign, p in TERMS)


def identity(r, z):
    # g/d, s/d on the unit circle. Clear d^4 in each quartic coefficient.
    g, s, d = 1 - z * z, 2 * z, 1 + z * z
    assert g * g + s * s == d * d
    norm = [d * d + 16 * r * r * s * s, -16 * r * s * d, 2 * d * d, 0, d * d]
    linear = [
        (1 + 4 * r) * d * d + 2 * r * g * d + 8 * r * r * s * s,
        -4 * r * s * d,
        -2 * r * g * d,
    ]
    poly = [
        (1 + 2 * r) ** 2 * d * d * h
        - sum(
            a * b
            for k, a in enumerate(linear)
            for j, b in enumerate(linear)
            if j + k == i
        )
        for i, h in enumerate(norm)
    ]
    left = det(*reversed(poly))
    # d^8 times the visibility polynomial transformed to r.
    lifted = sum(
        r**i
        * (1 + r) ** (8 - i)
        * sum(p * g**k * d ** (8 - k) for k, p in enumerate(row))
        for i, row in enumerate(P)
    )
    right = (
        -(2**14) * r * (d + g) * (1 + 2 * r) ** 4 * (1 + 4 * r) ** 2 * lifted * d**15
    )
    assert left == right, (r, z, left, right)


def main():
    assert det(1, 0, 0, 0, 1) == 4**6
    assert det(1, -4, 6, -4, 1) == 0
    for r in range(1, 26):
        for z in range(49):
            identity(r, z)
    print("Determinant identity passed on the entire 25 by 49 interpolation grid")
    sign_check()
    for g, lo in [(F(1, 2), 71571947), (F(3, 5), 69859666), (F(4, 5), 70213448)]:
        v = F(lo, 10**8)
        assert polynomial(g, v) > 0 and polynomial(g, v + F(1, 10**8)) < 0
        print(
            "White threshold at",
            g,
            "strictly between",
            lo,
            "and",
            lo + 1,
            "hundred-millionths",
        )
    # Extra roots outside the allowed interval cannot determine a probability.
    assert polynomial(F(4, 5), 1) < 0 and polynomial(F(4, 5), 4) > 0
    print("At 4/5 a further positive root lies above one")


if __name__ == "__main__":
    main()
