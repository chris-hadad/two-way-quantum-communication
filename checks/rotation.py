"""Noncommuting joint measurements and the endpoint entropy bound."""

import os
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import log, sqrt
from random import Random

if not __debug__:
    raise SystemExit("Enable assertions for the rotation check.")
for name in (
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[name] = "1"

import numpy as np  # noqa: E402

TOL = 2e-10
A0 = log(6) + 0.007
DIMS = 5**3
WORDS = list(product(combinations(range(5), 2), repeat=3))
CELLS = list(product(range(5), repeat=3))
AT = {x: i for i, x in enumerate(CELLS)}
EDGE = np.zeros((10, 5, 5))
for n, (i, j) in enumerate(combinations(range(5), 2)):
    EDGE[n, i, j] = EDGE[n, j, i] = 1


def exact():
    def ln(x):
        if x > 2:
            p, q = ln(Q(x) / 2)
            a, b = ln(2)
            return p + a, q + b
        y = (Q(x) - 1) / (x + 1)
        v = sum(2 * y**j / j for j in range(1, 52, 2))
        return v, v + 2 * y**53 / (53 * (1 - y * y))

    l2, h2 = ln(2)
    l3, h3 = ln(3)
    l5, h5 = ln(5)
    assert h3 - Q(".1935") < Q("1.306") * l2
    assert Q(".387") + 4 * (l3 - 3 * Q(".387")) > 0
    penalty = 2 * h5 - ln(6)[0] - Q(".007") + 16 * ln(Q(8, 5))[1]
    assert penalty < Q("8.941") and penalty * Q(".00221") < Q(".019772")
    assert (ln(6)[1] + Q(".007") + 16 * (h5 - l2) + Q(".00000114") / 2) / 18 < Q(
        "1.319218"
    ) * l2
    print("Single count, many counts and unresolved density constants pass.")


def entropy(p):
    p = np.asarray(p).real.ravel()
    assert p.min() > -TOL
    p = p[p > 1e-14]
    p /= p.sum()
    return -p @ np.log(p)


def eig(rho):
    assert np.max(abs(rho - rho.conj().T)) < TOL
    return entropy(np.linalg.eigvalsh(rho))


def marginal(psi, axis):
    f = np.moveaxis(psi, axis, 0).reshape(psi.shape[axis], -1)
    return f @ f.conj().T


@lru_cache(None)
def groups(seed, past):
    # Every group is fixed at the current prefix, before the next label.
    rng = Random(9911 + seed + sum((x + 1) * 10 ** (i + 1) for i, x in enumerate(past)))
    perm = list(range(4))
    rng.shuffle(perm)
    u = np.eye(5, dtype=complex)
    w = u.copy()
    for p, q in (perm[:2], perm[2:]):
        angle = np.pi / 4 if seed == 2 else 0.17 + 0.98 * rng.random()
        phase = np.exp(2j * np.pi * rng.random())
        mat = np.array(
            [
                [np.cos(angle), -np.sin(angle)],
                [phase * np.sin(angle), phase * np.cos(angle)],
            ]
        )
        ix = np.ix_([p, q], [p, q])
        u[ix] = mat
        w[ix] = np.array([1, -1])[:, None] * mat
    for a in (u, w):
        assert np.max(abs(a.conj().T @ a - np.eye(5))) < TOL
    for x in range(5):
        block = EDGE @ u[:, x].conj()
        assert np.max(abs(block @ w[:, x].conj())) < TOL
        assert np.allclose(
            np.linalg.svd(block, compute_uv=False), [1, 1, 1, 1, 0], atol=TOL, rtol=0
        )
    return u, w


def strings(seed):
    us, ws = [], []
    for x in CELLS:
        b = e = np.ones(1)
        for i, j in enumerate(x):
            u, w = groups(seed, x[:i])
            b = np.kron(b, u[:, j])
            e = np.kron(e, w[:, j])
        us.append(b)
        ws.append(e)
    mat = np.stack(us, axis=1)
    assert np.max(abs(mat.conj().T @ mat - np.eye(DIMS))) < TOL
    # A basis controlled by previous sites need not be a fixed tensor basis.
    # Show distinct nonorthogonal last-site columns at different prefixes.
    b, c = groups(seed, (0, 1))[0], groups(seed, (1, 2))[0]
    overlaps = abs(b.conj().T @ c)
    assert np.any((overlaps > 1e-5) & (overlaps < 1 - 1e-5))
    return mat, np.stack(ws)


def histories():
    """Raw site coordinates, including one inaccessible record per position."""
    f = np.zeros((64, len(WORDS)), complex)
    support = [j for j, s in enumerate(WORDS) if all(4 in pair for pair in s)]
    for j, k in enumerate(support):
        f[j, k] = 1
        f[(j + 13) % 64, k] = 0.25j
        f[(j + 27) % 64, k] = 0.1 * np.exp(0.23j * j)
    # Force a joint change in column lengths.
    f[0, support[0]] = 2
    f /= np.linalg.norm(f)
    codes = [sum(1 << (5 * k + i) for k, p in enumerate(s) for i in p) for s in WORDS]
    assert len(set(codes)) == 1000
    for k in range(3):
        values = np.moveaxis((abs(f) ** 2).sum(0).reshape(10, 10, 10), k, 0).reshape(
            10, 100
        )
        assert np.linalg.matrix_rank(values, tol=TOL) > 1
    assert np.linalg.norm(f @ f.conj().T - np.eye(64) / 64) > 0.01
    wave = np.zeros((64, DIMS, DIMS), complex)
    for i, word in enumerate(WORDS):
        for x in product(*word):
            e = tuple(sum(a) - u for a, u in zip(word, x))
            wave[:, AT[x], AT[e]] = f[:, i] / sqrt(8)
    assert np.max(abs(wave - wave.swapaxes(1, 2))) < TOL
    assert abs(np.vdot(wave, wave) - 1) < TOL
    return wave


def branch(wave, u, w, beta, seed):
    """Check the real marginal spectra and both information charges."""
    effect_columns = u.conj().T * np.sqrt(beta[:, None])
    z = np.einsum("xb,abe->axe", effect_columns, wave, optimize=True)
    mass = np.vdot(z, z).real
    z /= sqrt(mass)
    ra, rb, re = [marginal(z, j) for j in range(3)]
    sa, sb, se = map(eig, (ra, rb, re))
    hx = entropy(rb.diagonal())
    conditional = 0.0
    forbidden = 0.0
    for j, x in enumerate(CELLS):
        psi = z[:, j, :]
        q = rb[j, j].real
        if q > 1e-14:
            conditional += q * eig(psi @ psi.conj().T)
        if not q:
            continue
        residual = psi.reshape(64, 5, 5, 5)
        for i in range(3):
            loss = groups(seed, x[:i])[1][:, x[i]]
            forbidden += (
                np.linalg.norm(np.tensordot(residual, loss.conj(), axes=([i + 1], [0])))
                ** 2
            )
    # Just one all-forbidden vector tests much less than all three one-site exclusions.
    assert np.max(abs(np.einsum("axe,xe->ax", z, w.conj()))) < TOL and forbidden < TOL
    j, d = sa - conditional, se - conditional
    cap = log(beta.sum() / (8 * mass))
    assert min(j, d, hx - j, sb - j, cap - j) > -TOL
    assert hx + se <= 3 * A0 + 18 * d + TOL
    assert 18 * (sa - se) + se - sb <= 3 * A0 + 16 * cap + TOL
    return np.array([mass, sa - se, sb - se, j, d, cap, hx - sb])


def instrument():
    wave = histories()
    total = np.zeros((DIMS, DIMS), complex)
    matrices = []
    scores = []
    for seed in (1, 2):
        u, w = strings(seed)
        # The sum for each pair depends on a common first-axis subspace.
        h = np.array([(0.37 if x[0] == 4 else 0.61) for x in CELLS])
        if seed == 2:
            h = 1 - h
        y = np.array(
            [
                (0.91 + 0.02 * (sum(x) % 5) if 4 not in x else 0.008 * (1 + sum(x) % 4))
                for x in CELLS
            ]
        )
        for b in (h * y, h * (1 - y)):
            g = (u * b) @ u.conj().T
            for k in range(3):
                diag = np.moveaxis(g.diagonal().real.reshape(5, 5, 5), k, 0).reshape(
                    5, 25
                )
                assert np.linalg.matrix_rank(diag, tol=TOL) > 1
            total += g
            matrices.append(g)
            scores.append(branch(wave, u, w, b, seed))
    assert np.max(abs(total - np.eye(DIMS))) < TOL
    comm = np.linalg.norm(matrices[0] @ matrices[2] - matrices[2] @ matrices[0])
    assert comm > 0.00001
    scores = np.array(scores)
    p, r, b, j, d, cap, c = scores.T
    assert abs(sum(p) - 1) < TOL and p @ b <= TOL
    assert min(c) > 0 and max(r) > 0 and min(r) < 0
    keep = r > 0
    assert p[keep] @ j[keep] <= sum(p[keep]) * log(15.625 / sum(p[keep])) + TOL
    for row in scores:
        print("p, reverse, bias, J, D, trace, coherence", *(f"{x:.9f}" for x in row))
    print("Commutator, clipped nats", round(comm, 8), round(p @ np.maximum(r, 0), 10))


def adverse():
    # One three-site direction: norm failure and no nonzero forbidden output.
    u = np.array([1, 1, 1, 0, 0]) / sqrt(3)
    g = np.linalg.eigvalsh((EDGE @ u).T @ (EDGE @ u))
    assert abs(g[-1] - 4 / 3) < TOL and g[0] > 0.3
    # Stress the unrestricted norm on entangled two-axis directions.
    rng = np.random.default_rng(9171)
    coeff = np.kron(EDGE, EDGE)
    for i in range(25):
        v = np.ones(25) if not i else rng.normal(size=25) + 1j * rng.normal(size=25)
        v /= np.linalg.norm(v)
        sv = np.linalg.norm(coeff @ v.conj(), ord=2) ** 2
        assert sv <= (8 / 5) ** 2 + TOL
        if not i:
            assert abs(sv - (8 / 5) ** 2) < TOL
    print(
        "Three-site norm spectrum",
        np.round(g, 8),
        "tensor test at equality and 24 complex probes",
    )


if __name__ == "__main__":
    exact()
    instrument()
    adverse()
