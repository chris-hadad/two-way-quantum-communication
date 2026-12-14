"""Every first projective measurement. Exact form tests and complex probes."""

import os
from fractions import Fraction as F
from itertools import combinations, product
from math import log, log2, sqrt


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

for key in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[key] = "1"

import numpy as np  # noqa: E402 - load after setting the numerical thread limits.

RAILS = range(8)
T = list(combinations(RAILS, 3))
E = list(combinations(RAILS, 2))
LAMBDA = F(5, 21)
BETA = F(3, 8)
D = len(T) ** 2
TOL = 2e-10


def log_range(x):
    """Positive odd series and geometric remainder, arguments in [1, 8]."""
    assert 1 <= x <= 8
    t = F(x - 1, x + 1)
    z = 2 * sum(t**k / k for k in range(1, 151, 2))
    return z, z + 2 * t**151 / (151 * (1 - t * t))


def constants():
    a, b = LAMBDA, BETA
    assert a * (1 - b) ** 2 > a * a
    assert a * a * (1 - b * b) ** 2 + F(2, 3) * F(5, 16) * F(64, 784) > a * a
    assert (30 - 6 * log_range(6)[1]) / 25 > F(2, 3)
    gap = log_range(F(64, 9))[1] - F(16, 9) * log_range(3)[0]
    saves = []
    for rank in range(1, 33):
        q = F(rank, 64)
        loss = (
            q * log_range(F(64, 9 * rank))[0] if rank <= 5 else 2 * a * a * q * (1 - q)
        )
        assert loss > gap
        saves.append(loss)
    assert min(saves) == 2 * a * a * F(6 * 58, 64**2) == F(725, 75264)
    upper = (log_range(F(64, 9))[1] - min(saves)) / log_range(2)[0]
    assert upper < F("2.816178")
    assert 3 * upper / 16 < F("0.528034")
    assert a * a * F(55, 100) ** 2 / 2 > gap
    assert a * a * F(303, 1000) / 2 > gap
    assert (
        2 * a * a * (1 - b * b) ** 2 * F(7 * 57, 64**2)
        < log_range(F(64, 9))[0] - F(16, 9) * log_range(3)[1]
    )
    print("All 32 ranks. Worst deduction", min(saves), "upper bits", float(upper))


def incidence():
    """Integer matrix-unit tests. Q projects onto incompatible inputs."""
    v = np.zeros((56, 8, 28), int)
    miss = np.ones((56, 8), int)
    for s, t in enumerate(T):
        for i in t:
            v[s, i, E.index(tuple(j for j in t if j != i))] = 1
            miss[s, i] = 0
    V = v.reshape(448, 28)
    assert np.array_equal(V.T @ V, 6 * np.eye(28))
    assert np.all(miss.ravel()[:, None] * V == 0)
    # For every matrix unit |i><j| compute the contracted Alice operator,
    # the map between the two loss supports, and the image on the misses.
    aa, pp, pq = [], [], []
    bb = []
    for i, j in product(RAILS, repeat=2):
        z = v[:, j] @ v[:, i].T
        aa.append(z.ravel())
        bb.append((z + (i == j) * np.diag(miss[:, i])).ravel())
        pp.append((v[:, i].T @ v[:, j]).ravel())
        # Q(I x |i><j|)V vanishes off the ith receiver space.
        pq.append((miss[:, i, None] * v[:, j]).ravel())
    aa, pp, pq, bb = map(np.array, (aa, pp, pq, bb))
    col = np.eye(8, dtype=int).ravel()
    tr = np.outer(col, col)
    off = np.diag(1 - col)
    assert np.array_equal(aa @ aa.T, 15 * np.eye(64) + 6 * tr)
    assert np.array_equal(pp @ pp.T, 6 * np.eye(64) + 15 * tr)
    assert np.array_equal(np.kron(np.eye(8), np.ones((8, 8))) * (pq @ pq.T), 15 * off)
    assert np.array_equal(bb, off @ aa + col[:, None] * np.eye(56).ravel())
    assert np.array_equal(col @ aa, 3 * np.eye(56).ravel())
    assert np.array_equal(col @ bb, 8 * np.eye(56).ravel())
    assert F(15 * 8, 56 * 9) == LAMBDA
    assert np.array_equal(np.diag(aa @ aa.T).reshape(8, 8), 15 + 6 * np.eye(8))
    print("All 4,096 matrix-unit pairs, hit/miss forms and comparator pass.")
    return aa / 3, bb / 8


def adj(a):
    return a.conj().T


def parts(x):
    one = np.eye(8)[None, :, :] * np.trace(x, axis1=-2, axis2=-1)[:, None, None] / 8
    site = np.eye(8)[None, :, :] * x
    return one, site - one, x - site


def decompose(M):
    """Norm-squared in each of constant, centered diagonal, off-diagonal."""
    v = M.reshape(8, 8, 8, 8).transpose(1, 3, 0, 2)
    for i, a in enumerate(parts(v.reshape(64, 8, 8))):
        u = a.reshape(8, 8, 8, 8).transpose(2, 3, 0, 1)
        for j, b in enumerate(parts(u.reshape(64, 8, 8))):
            yield i, j, float(np.linalg.norm(b) ** 2 / 64)


def check_projector(M, maps):
    q = np.trace(M).real / 64
    assert np.max(abs(M - M @ M)) < TOL
    assert np.max(abs(M - adj(M))) < TOL
    assert np.max(abs(M @ (np.eye(64) - M))) < TOL
    sig = tuple(decompose(M))
    var = sum(val for i, j, val in sig if i or j)
    assert abs(var - q * (1 - q)) < TOL
    target = 0.0
    for i, j, val in sig:
        k = int(i != 0) + int(j != 0)
        beta = 0 if 1 in (i, j) else float(BETA) ** k
        target += val * float(LAMBDA) ** k * (1 - beta) ** 2
    # Compute the full squared norm for each pair of Alice labels, in strips.
    gram = M.reshape(8, 8, 8, 8).transpose(0, 2, 1, 3).reshape(64, 64)
    mat = [m.T @ gram for m in maps]
    found = 0.0
    eye = np.eye(56).ravel()
    x, y = [np.zeros(D, complex) for _ in range(2)]
    for j in range(0, D, 56):
        part = [w[j : j + 56] @ m for m, w in zip(maps, mat)]
        found += np.linalg.norm(part[0] - part[1]) ** 2 / D
        x[j : j + 56], y[j : j + 56] = [z @ eye for z in part]
    assert abs(eye @ x - q * D) < TOL
    assert abs(eye @ y - q * D) < TOL
    assert abs(found - target) < TOL

    # A single matrix-vector product suffices to exhibit noncommutation.
    # Use sum M_ij,kl A_ik X A_jl^T, arranging the two Alice output indices.
    def mv(keys, vec):
        z = keys.T.reshape(56, 56, 64)
        return np.einsum(
            "aik,ij,bjl,kl->ab", z, vec.reshape(56, 56), z, gram, optimize=True
        ).ravel()

    seed = np.zeros(D)
    seed[9] = 1
    X, Y = maps
    norm = np.linalg.norm(mv(X, mv(Y, seed)) - mv(Y, mv(X, seed)))
    print(
        "Rank", round(64 * q), "quadratic alone", 2 * found, "noncommuting probe", norm
    )
    return 2 * found, norm


def noncommuting_control():
    # Complex 2D example of the log improvement, including a rank drop.
    for w in (0.0, 1e-7, 0.1, 1.0):
        U = np.array([[1, 1j], [1j, 1]]) / sqrt(2)
        X = np.diag([1.0, w])
        Y = U @ np.diag([1 / 6, 1 / 60]) @ adj(U)
        e, v = np.linalg.eigh(X + Y)
        L = (v * np.log(e)) @ adj(v)
        diff = np.trace(X @ L).real - (w * log(w) if w else 0.0)
        assert diff > 2 / 3 * np.trace(X @ Y).real
    print("Complex resolvent checks pass.")


def main():
    constants()
    noncommuting_control()
    maps = incidence()
    rng = np.random.default_rng(6407)
    G = rng.normal(size=(64, 7)) + 1j * rng.normal(size=(64, 7))
    Q = np.linalg.qr(G)[0]
    _, comm = check_projector(Q @ adj(Q), maps)
    assert comm > 1e-6
    # Flat diagonal, both marginal effects scalar, seven orthogonal entangled vectors.
    i, j, t = np.indices((8, 8, 7))
    V = np.exp(2j * np.pi * (i * j + t * (i + j)) / 8).reshape(64, 7) / 8
    P = V @ adj(V)
    assert np.max(abs(P.diagonal() - 7 / 64)) < TOL
    z = P.reshape(8, 8, 8, 8)
    for u, v in [(0, 2), (1, 3)]:
        assert np.max(abs(z.trace(axis1=u, axis2=v) - 7 * np.eye(8) / 8)) < TOL
    raw, comm = check_projector(P, maps)
    assert comm > 1e-6
    assert raw < log(64 / 9) - 16 / 9 * log(3)
    # A trivial coin has no variance cost.
    assert max(v for i, j, v in decompose(0.5 * np.eye(64)) if i or j) == 0
    print("Lower comparison in bits", 16 / 9 * log2(3))


if __name__ == "__main__":
    main()
