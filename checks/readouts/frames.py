"""Reconstruct both split Choi blocks using rational real and imaginary parts."""

from fractions import Fraction as F
from itertools import product
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Enable assertions and use no arguments")

SIGNS = (-1, 1)
CELLS = tuple(product(range(4), repeat=2))


def pauli(x, y, z):
    """Row-major entries of I + x X + y Y + z Z."""
    return ((1 + z, 0), (x, -y), (x, y), (1 - z, 0))


def block(out, ray, transpose=True):
    # 8 eta = (I + sigma_out) tensor (I + sigma_ray)^T for a split.
    left, right = pauli(*out), pauli(*ray)
    matrix = {}
    for i, j in CELLS:
        a, b = left[2 * (i // 2) + j // 2]
        k, m = i % 2, j % 2
        c, d = right[2 * m + k if transpose else 2 * k + m]
        matrix[i, j] = (a * c - b * d, a * d + b * c)
    return matrix


def average(blocks):
    return {
        cell: tuple(F(sum(v), len(blocks)) for v in zip(*(b[cell] for b in blocks)))
        for cell in CELLS
    }


def diagonal(u, z):
    return tuple((1 - a * u) * (1 - b * z) for a, b in product(SIGNS, repeat=2))


def necessity():
    # A split with unequal output heights and unequal transverse coordinates.
    t, r, z = F(3, 5), F(4, 5), F(0)
    out1 = x, y, h = F(2, 3), F(2, 3), F(1, 3)
    out2 = X, Y, H = F(-3, 5), F(4, 5), F(0)
    assert all(sum(i * i for i in row) == 1 for row in ((t, r, z), out1, out2))
    avg = average([block(out1, (t, r, z)), block(out2, (-r, -t, z))])
    u, N, corr_y = (h + H) / 2, (t * x - r * X) / 2, (r * y - t * Y) / 2
    assert tuple(avg[i, i][0] for i in range(4)) == diagonal(u, z)
    assert (avg[0, 3][0], avg[1, 2][0]) == (N + corr_y, N - corr_y)
    assert 2 * (N * N + corr_y**2) < (1 - z * z) * (1 - u * u)


def signs(z, ell, u, x, y):
    # Requested correlations are N=ell*x and O=ell*y. Use the actual
    # opposite ray, expressed in the frame (u_-,u_+,-e) for the minus label.
    assert 2 * ell**2 + z * z == 1 and x * x + y * y + u * u <= 1
    if ell == 0:
        assert x == y == 0
    diag = diagonal(u, z)
    corners = ell * (x + y), ell * (x - y)
    assert sum(k * k for k in corners) <= diag[0] * diag[3] == diag[1] * diag[2]
    target = {cell: (0, 0) for cell in CELLS}
    for i in range(4):
        target[i, i] = (diag[i], 0)
    for i in range(2):
        target[i, 3 - i] = target[3 - i, i] = (corners[i], 0)
    for label in SIGNS:
        trials = []
        for i, j in product(SIGNS, repeat=2):
            ray = (i * ell, j * ell, z) if label == 1 else (-j * ell, -i * ell, z)
            out = (i * x, j * y, u) if label == 1 else (-j * x, -i * y, u)
            trials.append((out, ray))
        assert average([block(*pair) for pair in trials]) == target
        if ell * y:
            wrong = average([block(*pair, transpose=False) for pair in trials])
            assert wrong != target and wrong[0, 3] == target[1, 2]
    return diag, corners


def reconstruction():
    # A tight product table with two distinct nonzero corners. Enlarge
    # its opposite pairs by different factors, then shrink them back.
    diag, corners = signs(F(1, 3), F(2, 3), F(1, 3), F(14, 15), F(-2, 15))
    signs(F(-1, 3), F(2, 3), F(3, 5), F(1, 5), F(2, 5))
    s = [d * m / 4 for d, m in zip(diag, (2, 3, 3, 2), strict=True)]
    size = sum((k / 4) ** 2 for k in corners)
    reduced = [v / m for v, m in zip(s, (2, 3, 3, 2), strict=True)]
    assert reduced[0] * reduced[3] == reduced[1] * reduced[2] == size
    assert reduced == [d / 4 for d in diag]
    weights = [F(1, 4)]
    for index, (u, z) in enumerate(product((1, -1), repeat=2)):
        cell, empty = signs(z, 0, u, 0, 0)
        weight = (s[index] - reduced[index]) / 4
        assert weight > 0 and empty == (0, 0)
        weights.append(weight)
        reduced = [a + weight * b for a, b in zip(reduced, cell, strict=True)]
    assert reduced == s
    f = [F(7, 18)] * 4
    j = f[0], -f[0] / 2
    assert f[0] + f[2] == f[1] + f[3] and sum(f) + sum(s) == 4
    assert j[0] ** 2 == f[0] * f[3] and j[1] ** 2 < f[1] * f[2]
    assert sum(weights) + 2 * sum(f) / 8 == 1


if __name__ == "__main__":
    necessity()
    reconstruction()
    print(
        "Both Choi frames, two corner signs, split weights and singular tables passed."
    )
