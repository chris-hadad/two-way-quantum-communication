"""Single-thread numerical controls for the independently derived direction proof."""

import os
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt

if not __debug__:
    raise SystemExit(
        "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
    )

os.environ.update(
    OMP_NUM_THREADS="1",
    MKL_NUM_THREADS="1",
    OPENBLAS_NUM_THREADS="1",
    VECLIB_MAXIMUM_THREADS="1",
    BLIS_NUM_THREADS="1",
    NUMEXPR_NUM_THREADS="1",
)

import numpy as np

rng = np.random.default_rng(98174)
pairs = list(combinations(range(5), 2))
words = list(product(range(5), repeat=3))
inc = np.array([[x in p for x in range(5)] for p in pairs], dtype=float)
adj = np.kron(inc, np.kron(inc, inc))
triples = list(product(range(10), repeat=3))
norm = 20**3
P, X, Y = [], [], []
for y in words:
    for x in product(*([j for j in range(5) if j != yi] for yi in y)):
        p = tuple(pairs.index(tuple(sorted(u))) for u in zip(x, y))
        P.append(triples.index(p))
        X.append(words.index(x))
        Y.append(words.index(y))
P, X, Y = [np.array(s).reshape(125, 4, 16) for s in (P, X, Y)]
assert np.array_equal(np.bincount((P * 125 + X).ravel(), minlength=125000), adj.ravel())
assert np.all(np.bincount(P.ravel()) == 8)
assert np.all(np.bincount(X.ravel()) == 64)


def h(weights):
    x = weights.ravel()
    x = x[x > 0]
    if not x.size:
        return 0.0
    x = x / x.sum()
    return -np.dot(x, np.log(x))


def s_of_axis(psi, axis):
    v = np.moveaxis(psi, axis, 0).reshape(psi.shape[axis], -1)
    rho = v @ v.conj().T
    ev = np.linalg.eigvalsh(rho)
    assert ev.min() > -1e-11
    return h(ev), rho


def check_wave(second):
    # The star restricts support to 64 occupied labels via a physical Alice filter.
    # The coherent filter mixes across sites. Neither map exceeds unit norm.
    star = [
        p for p, choices in enumerate(triples) if all(0 in pairs[k] for k in choices)
    ]
    avals = rng.uniform(0.5, 0.9, len(star))
    bvals = np.array([0.74 * 0.21 ** x.count(0) for x in words])

    def coherent(d):
        j = rng.normal(size=(len(d), len(d))) + 1j * rng.normal(size=(len(d), len(d)))
        m = (np.eye(len(d)) + 0.23 * j / sqrt(len(d))) * d[None, :]
        return m / max(1, np.linalg.norm(m, 2))

    a = np.diag(avals) if second else coherent(avals)
    b = coherent(bvals) if second else np.diag(bvals)
    ga, gb = a.conj().T @ a, b.conj().T @ b
    assert np.linalg.norm(ga, 2) <= 1 + 1e-12 and np.linalg.norm(gb, 2) <= 1 + 1e-12
    gd, gc = (ga, gb) if second else (gb, ga)
    assert np.allclose(gd, np.diag(gd.diagonal())) and np.linalg.norm(gc.imag) > 0.01
    reverse = {k: i for i, k in enumerate(star)}
    psi = np.zeros((64, 125, 125), complex)
    for p, x, y in zip(P.flat, X.flat, Y.flat):
        if p in reverse:
            psi[:, :, y] += np.outer(a[:, reverse[p]], b[:, x]) / sqrt(norm)
    za, tb = np.zeros(1000), gb.diagonal().real
    za[star] = ga.diagonal().real
    w = za[P] * tb[X]
    eps = 1e-9
    assert abs(np.vdot(psi, psi).real - w.sum() / norm) < eps
    s_e, rho_e = s_of_axis(psi, 2)
    assert np.linalg.norm(rho_e.imag) / rho_e.trace().real > 1e-4
    assert np.allclose(rho_e.diagonal(), w.sum((1, 2)) / norm)
    assert h(rho_e.diagonal().real) - s_e > 1e-7
    d = X if second else P
    s_d, _ = s_of_axis(psi, 1 if second else 0)
    score = s_d - s_e
    bound = h(np.bincount(d.ravel(), w.ravel())) - h(w.sum((1, 2)))
    measured = h(w) - h(w.sum((1, 2)))
    assert 0 < score <= bound + eps and bound <= measured + eps
    print(
        ("Bob" if second else "Alice"),
        "minus E",
        "p",
        round(w.sum() / norm, 8),
        "score / twirled / measured",
        *(round(t, 9) for t in (score, bound, measured)),
        "E dephasing gain",
        round(h(rho_e.diagonal().real) - s_e, 9),
    )
    return za, tb


def correction(f, g, transposed):
    c = inc.T if transposed else inc
    dim_l, dim_r = c.shape
    m, n = f.reshape(dim_l, -1), g.reshape(dim_r, -1)
    left, right = m @ np.kron(c, c), c @ n
    return (14.5 * left - m.sum(1)[:, None]).clip(0) * (
        6 * right - n.sum(0)[None, :]
    ).clip(0)


def cross(u, v, diag):
    bias = diag - (u * v).sum()
    return (
        np.array(
            [
                (u.sum((1, 2)) * v.sum((1, 2))).sum(),
                (u.sum(2) * v.sum(2)).sum(),
                (u.sum(1) * v.sum(1)).sum(),
            ]
        )
        + bias
    )


def assert_le(x, y):
    assert np.all(x <= y + 1e-9 * np.maximum(1, np.abs(y))), np.max(x - y)


def lifted(a, b, second):
    w = a[P] * b[X]
    d = X if second else P
    sums = np.bincount(d.ravel(), w.ravel())
    score = w.sum() * (h(sums) - h(w.sum((1, 2))))
    q = np.divide(w, sums[d], out=np.zeros_like(w), where=sums[d] > 0)
    # Expected thinned table values. Zero-weight entries are identically absent.
    mz = np.where(q > 0, a[P] if second else a[P] * q, 0)
    mt = np.where(q > 0, b[X] * q if second else b[X], 0)
    raw = cross(mz, mt, w.sum())
    z, t = a.reshape(10, 100), b.reshape(5, 25)
    full = np.array(
        [
            a.sum() * b.sum(),
            z.sum(1) @ inc @ t.sum(1),
            z.sum(0) @ np.kron(inc, inc) @ t.sum(0),
        ]
    )

    # Costs stratified by which of the two coordinate groups are compatible.
    def flags(v):
        return np.array(
            [v[0] - v[1] - v[2] + w.sum(), v[1] - w.sum(), v[2] - w.sum(), w.sum()]
        )

    assert_le(flags(raw), flags(full))
    coeff = np.array([0.066, 0.0442, 0.0145, 2.11695])
    lo, hi = coeff @ flags(raw), coeff @ flags(full)
    for swap in (False, True):
        if swap:
            f, g, mu, nu, blocks = b, a, mt, mz, (X // 25) * 100 + P % 100
        else:
            f, g, mu, nu, blocks = a, b, mz, mt, (P // 100) * 25 + X % 25
        physical = correction(f, g, swap)
        z_live = np.divide(mu, q, out=np.zeros_like(w), where=q > 0)
        t_live = np.divide(nu, q, out=np.zeros_like(w), where=q > 0)
        lower = (
            q
            * (13.5 * z_live - (mu.sum(2, keepdims=True) - mu)).clip(0)
            * (5 * t_live - (nu.sum(1, keepdims=True) - nu)).clip(0)
        )
        bins = np.bincount(blocks.ravel(), lower.ravel(), minlength=physical.size)
        assert_le(physical.ravel(), bins)
        lo -= 0.0025 * lower.sum()
        hi -= 0.0025 * physical.sum()
    assert_le(max(score, 0), lo)
    assert_le(lo, hi)
    return hi


def enumerate_small():
    # Four active edges, exact subset sum testing the thinning inequalities.
    z = np.zeros((4, 16))
    t = np.zeros_like(z)
    loc = ([0, 0, 3, 3], [1, 5, 1, 8])
    z[loc] = [0.2, 1.4, 0.5, 0.9]
    t[loc] = [0.9, 0.2, 0.4, 0.1]
    q = np.ones_like(z)
    q[loc] = [0.12, 0.8, 0.41, 0.67]
    w = z * t

    def G(m, n):
        row_factor = m.sum(1)[:, None] - 14.5 * m
        column_factor = n.sum(0)[None, :] - 6 * n
        return (
            row_factor * column_factor
            - (-row_factor).clip(0) * (-column_factor).clip(0)
        ).sum()

    for second in (False, True):
        result = np.zeros(3)
        for bits in product([0, 1], repeat=4):
            live = np.zeros_like(z)
            live[loc] = bits
            prob = np.prod(np.where(bits, q[loc], 1 - q[loc]))
            m, n = (live * z / q, live * t) if second else (live * z, live * t / q)
            mass = (m * n).sum()
            rhs = (
                0.061 * m.sum() * n.sum()
                + 1.68925 * mass
                + 0.0082 * m.sum(1) @ n.sum(1)
                + 0.021 * m.sum(0) @ n.sum(0)
                + 0.0025 * (G(m, n) + G(n, m))
            )
            assert_le(mass * h(m * n), rhs)
            result += prob * np.array([mass, mass * h(m * n), rhs])
        assert abs(result[0] - w.sum()) < 1e-11
        assert_le(w.sum() * h(w) + (w * np.log(q)).sum(), result[1])
        assert_le(result[1], result[2])


def recurse(a, b, depth):
    v = lifted(a, b, depth % 2)
    if depth == 0:
        return v
    party = b if depth % 2 else a
    fractions = rng.dirichlet([0.15, 0.3, 0.5], len(party)).T
    cost = sum(
        recurse(a, b * r, depth - 1) if depth % 2 else recurse(a * r, b, depth - 1)
        for r in fractions
    )
    assert_le(cost, v)
    return cost


if __name__ == "__main__":
    assert F("0.061") * F(125, 8) + F("1.68925") + F(".0082") * F(25, 4) + F(
        ".021"
    ) * F(5, 2) == F("2.746125")
    print("edge coverage", int(adj.sum()), "compatible of", adj.size)
    for second in (False, True):
        a, b = check_wave(second)
        lifted(a, b, second)
    enumerate_small()
    for i in range(100):
        a, b = [
            rng.lognormal(0, 1.8, n) * (rng.random(n) > i / 100) for n in (1000, 125)
        ]
        for second in (False, True):
            lifted(a, b, second)
    one, two = np.ones(1000), np.ones(125)
    root = lifted(one, two, False) / norm
    assert abs(root - 2.746125) < 1e-11
    tested = recurse(one, two, 4) / norm
    print("tree root / 81 leaf majorants", root, tested)
    print("all controls passed")
