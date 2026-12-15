"""Rational checks for the three-flag sup-norm neighborhood."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

sites = tuple(range(5))
cuts = tuple(combinations(sites, 2))
indices = tuple(product(sites, repeat=2))
words = tuple(product(sites, repeat=3))
levels = tuple(d for d in product((0, 2, 3), repeat=3) if any(d))
lo, hi = F(40546510810, 10**11), F(40546510811, 10**11)


def operators(c):
    s = [F(i in c, 2) for i in sites]
    large = [F(i not in c, 3) for i in sites]
    z = [(s[i] + large[i]) / 2 for i in sites]
    return {
        "L": [z[i] * (i == j) for i, j in indices],
        "H": [(s[i] * s[j] + large[i] * large[j]) / 2 for i, j in indices],
        0: [z[i] * z[j] for i, j in indices],
        2: [(s[i] * (i == j) - s[i] * s[j]) / 4 for i, j in indices],
        3: [(large[i] * (i == j) - large[i] * large[j]) / 4 for i, j in indices],
    }


def main():
    # By relabeling, choose cut 01 with endpoints 0 and 2 for the k row.
    w = {
        0: [F(1, 4) if i < 2 else F(1, 6) for i in sites],
        2: [F(i == 0, 2) - F(i < 2, 4) for i in sites],
        3: [F(i == 2, 2) - F(i >= 2, 6) for i in sites],
    }
    norm2 = {0: F(25, 24), 2: F(5, 8), 3: F(5, 12)}
    assert F(5, 4) ** 3 < F(14, 10) ** 2
    gap = {d: 1 - F(1, 2 ** (3 - d.count(0))) for d in levels}
    val = {d: [(x * sum(d) - 1) / gap[d] for x in (lo, hi)] for d in levels}
    # The row norm is convex in the log.
    for j in range(2):
        row = [
            sum(val[d][j] * prod(w[i][y] for i, y in zip(d, x)) for d in levels)
            for x in words
        ]
        print(f"k row at log endpoint {j} = {float(sum(map(abs, row))):.12f}")
        assert sum(map(abs, row)) <= F(355, 100)
    rms2 = max(max(z * z for z in val[d]) * prod(norm2[i] for i in d) for d in levels)
    print(f"k rms squared upper = {float(rms2):.12f}")
    assert rms2 < F(85, 100) ** 2

    # Invert the cut averages at word 01,01,01. Tensor Gram products
    # give the Frobenius norm without generating a 125 by 125 matrix.
    op = {c: operators(c) for c in cuts}
    keys = tuple(op[cuts[0]])
    inv = {
        k: [
            sum((1 if min(c) < 2 else -2) * op[c][k][i] for c in cuts)
            for i in range(25)
        ]
        for k in keys
    }
    gram = {
        (i, j): sum(a * b for a, b in zip(inv[i], inv[j]))
        for i, j in product(keys, repeat=2)
    }
    coeff = {("H",) * 3: (F(1), F(1)), ("L",) * 3: (F(-1), F(-1))}
    for d in levels:
        assert val[d][0] * val[d][1] > 0
        coeff[d] = tuple(z * z * gap[d] for z in val[d])
    frob2 = F(125, 2) ** 2 * sum(
        max(x * y * prod(gram[i, j] for i, j in zip(d, e)) for x in xs for y in ys)
        for d, xs in coeff.items()
        for e, ys in coeff.items()
    )
    print(f"L2 Frobenius squared upper = {float(frob2):.12f}")
    assert 0 < frob2 < 35**2

    t = F(1, 1000)
    zsup, zrms = F(501, 100), F(3002, 1000)
    assert 5 + 4 * t <= zsup and 3 + F(16, 10) * t <= zrms
    ell = zsup / (2 * (1 - zsup * t))
    assert 2 * zsup + 8 + (1 + t) * ell * zsup + 35 < 80
    assert zrms + F(16, 10) + (1 + t) * ell * 2 * zrms + 35 < 60
    assert zsup * 9 / 2 + 3 * F(16, 10) + 35 * F(16, 10) < 84
    lam = F(49, 100)
    assert (1 - zsup * t) / (2 * (1 + 4 * t)) > lam
    assert (1 + 4 * t) * 60**2 / (2 * lam * (1 - 80 * t * t / lam)) < 3800
    assert F(132, 1000) - 84 * t - 3800 * t * t > F(44, 1000)
    print("three-flag remainder constants verified")

    # Improve the bound by splitting off the contrasts on each part.
    # In the large part it suffices to use one contrast, since every
    # matrix acts on the whole two-dimensional contrast space by a scalar.
    basis = [(1, 1, 0, 0, 0), (0, 0, 1, 1, 1), (1, -1, 0, 0, 0), (0, 0, 1, -1, 0)]
    norms = [sum(x * x for x in row) for row in basis]
    mats = {
        k: [
            [sum(u[i] * z * v[j] for (i, j), z in zip(indices, inv[k])) for v in basis]
            for u in basis
        ]
        for k in keys
    }
    largest = F(0)
    for group in combinations_with_replacement([(0, 1), (2,), (3,)], 3):
        block = list(product(*group))
        norm = F(0)
        for u, v in product(block, repeat=2):
            low = high = F(0)
            for d, xs in coeff.items():
                a = F(125, 2) * prod(mats[k][i][j] for k, i, j in zip(d, u, v))
                low += min(x * a for x in xs)
                high += max(x * a for x in xs)
            norm += max(low * low, high * high) / prod(norms[i] for i in (*u, *v))
        largest = max(largest, norm)
    print(f"L2 largest block Frobenius squared upper = {float(largest):.12f}")
    ksup, krms, l2 = F(355, 100), F(85, 100), F(152, 10)
    assert largest < l2**2
    t, lam = F(4, 1000), F(48, 100)
    zsup, zrms, hrms = F(457, 100), F(2254, 1000), F(225, 100)
    assert 1 + ksup + ksup * t <= zsup and hrms + krms * t <= zrms
    ell = zsup / (2 * (1 - zsup * t))
    assert 2 * zsup + 2 * ksup + (1 + t) * ell * zsup + l2 < 43
    assert zrms + krms + (1 + t) * ell * 2 * zrms + l2 < 29
    assert zsup * hrms**2 / 2 + hrms * krms + l2 * krms < F(265, 10)
    assert (1 - zsup * t) / (2 * (1 + ksup * t)) > lam
    assert (1 + ksup * t) * 29**2 / (2 * lam * (1 - 43 * t * t / lam)) < 891
    assert F(132, 1000) - F(265, 10) * t - 891 * t * t > F(11, 1000)
    print("stronger three-flag remainder constants verified")


if __name__ == "__main__":
    main()
