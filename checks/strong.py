"""A local spectral test, a joint effect and a failed one-copy substitution."""

import os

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


def adj(x):
    return x.conj().T


def unit(x):
    return np.asarray(x, complex) / np.linalg.norm(x)


def pure(x):
    return np.outer(x, x.conj())


def tr(x):
    value = np.trace(x)
    assert abs(value.imag) < 1e-8
    return value.real


def marginal(x, d=2):
    return np.trace(x.reshape(d, d, d, d), axis1=1, axis2=3)


def supported(x):
    ev, basis = np.linalg.eigh(x)
    assert ev.min() > -1e-12
    keep = ev > 1e-13
    return ev[keep], basis[:, keep]


def func(x, fn):
    ev, basis = supported(x)
    return (basis * fn(ev)) @ adj(basis)


def relative(x, y):
    return tr(x @ (func(x, np.log) - func(y, np.log)))


def law(x, y):
    p, u = supported(x)
    q, v = supported(y)
    mass = p[:, None] * abs(adj(u) @ v) ** 2
    z = np.log(p[:, None] / q)
    assert abs(mass.sum() - 1) < 1e-10
    assert abs((mass * z).sum() - relative(x, y)) < 1e-9
    return z, mass


def moment(x, y, s):
    z, mass = law(x, y)
    return (mass * np.exp(s * z)).sum()


def project(x, y, a):
    p, u = supported(x)
    q, v = np.linalg.eigh(y)
    P = np.zeros_like(x, dtype=complex)
    for i, pi in enumerate(p):
        cols = v[:, q <= pi * np.exp(-a)]
        w = cols @ (adj(cols) @ u[:, i])
        w -= P @ w
        if np.linalg.norm(w) > 1e-11:
            P += pure(unit(w))
    z, mass = law(x, y)
    assert np.linalg.norm(P @ P - P) < 1e-9
    assert tr(P @ y) <= np.exp(-a) + 1e-10
    assert 1 - tr(P @ x) <= mass[z < a].sum() + 1e-10
    return P


def group(x, y):
    # Change A1 B1 A2 B2 into A1 A2 B1 B2 on both sides.
    return (
        np.kron(x, y)
        .reshape((2,) * 8)
        .transpose(0, 2, 1, 3, 4, 6, 5, 7)
        .reshape(16, 16)
    )


u = np.kron(unit([1, 0]), unit([1, 1j]))
v = np.kron(unit([1j, 2]), unit([2, -1 + 1j]))
w = np.kron(unit([2 + 1j, 1]), unit([1, 2 - 3j]))
base = 0.62 * pure(u) + 0.26 * pure(v) + 0.12 * pure(w)
rho = 0.8 * pure(unit(u + (0.5 - 0.8j) * v)) + 0.2 * base
sig = (1 - 1e-8) * base + 1e-8 * np.eye(4) / 4
R, Q = marginal(rho), marginal(sig)
assert np.linalg.eigvalsh(2 * sig - rho).min() > 0
assert np.linalg.norm(rho @ sig - sig @ rho) > 0.2
assert np.linalg.norm(R @ Q - Q @ R) > 0.2
assert len(supported(rho)[0]) == 3 and np.linalg.eigvalsh(sig).min() < 3e-9

# A local congruence exactly replaces the marginal. Does it subtract D_A?
F = np.kron(func(R, np.sqrt) @ func(Q, lambda y: 1 / np.sqrt(y)), np.eye(2))
corrected = F @ sig @ adj(F)
assert np.linalg.norm(marginal(corrected) - R) < 1e-12
gap = relative(rho, sig) - relative(R, Q)
direct = relative(rho, corrected)
assert direct - gap > 0.12
print(f"gap={gap:.8f} corrected={direct:.8f} discrepancy={direct - gap:.8f}")

# A rank-deficient pair has zero-mass and zero-comparison eigenvalues.
rho2 = pure(unit([np.sqrt(0.7), 0, 0, 1j * np.sqrt(0.3)]))
sig2 = np.diag([0.5, 0, 0, 0.5]).astype(complex)
assert np.linalg.eigvalsh(2 * sig2 - rho2).min() >= -1e-13
X, Y = group(rho, rho2), group(sig, sig2)
U, V = marginal(X, 4), marginal(Y, 4)
assert np.linalg.norm(U - np.kron(R, marginal(rho2))) < 1e-12
assert np.linalg.norm(V - np.kron(Q, marginal(sig2))) < 1e-12
for s in (-1.0, -0.4, 0.4, 1.0):
    for x, y, x1, y1, x2, y2 in (
        (X, Y, rho, sig, rho2, sig2),
        (U, V, R, Q, marginal(rho2), marginal(sig2)),
    ):
        a = moment(x, y, s)
        b = moment(x1, y1, s) * moment(x2, y2, s)
        assert abs(a - b) < 1e-6
        assert a < (4 if s > 0 else 1) + 1e-6

# A coherent local controlled phase across the bank and a Bell target.
bell = unit(np.diag([1, 1, 1, np.exp(0.73j)]).reshape(-1))
M = pure(bell)
assert np.linalg.norm(marginal(M, 4) - np.eye(4) / 4) < 1e-12
r, s = np.log(4.0), 0.4
A, B = moment(X, Y, s), moment(U, V, -s)
z = (np.log(A * B) - s * r) / (2 + s)
for a in (-0.7, 0.25, 0.6, (z - np.log(B)) / s):
    P = project(U, V, a)
    H = np.kron(P, np.eye(4))
    G = H @ M @ H
    p, q = tr(P @ U), tr(P @ V)
    f, beta = tr(G @ X), tr(G @ Y)
    assert beta <= q / 4 + 1e-10
    assert 1 - p <= np.exp(s * a) * B + 1e-10
    assert f ** (1 + s) <= A * max(0, beta) ** s + 1e-10
    assert np.sqrt(tr(M @ X)) <= np.sqrt(max(0, f)) + np.sqrt(max(0, 1 - p)) + 1e-9
    if a == 0.25:
        assert np.linalg.norm(P @ U - U @ P) > 0.01
        assert 0 < beta < q / 4 and 0 < f < 1
        print(f"p={p:.8f} q={q:.8f} f={f:.8f} beta={beta:.8f} q/K={q / 4:.8f}")
assert max(f, 1 - p) <= np.exp(z) + 1e-10
print("PASS")
