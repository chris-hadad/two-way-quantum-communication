"""Physical matrices and small, normalized tests for the finite construction."""

from math import ceil, log2, sqrt
import numpy as np

P = np.array([2, 2, 1]) / 5
H = np.array([[0, 1, 0], [1, 1, 1j], [0, -1j, -1]]) / 16
K = np.array([[0, 0, 1j], [0, 0, 1], [-1j, 1, 0]]) / 16
TAU = np.eye(3) / 3
D = np.diag([4, 1, 1]) / 6
V = np.zeros((3, 3, 3))
V[0, 0, 0] = 1
for index in (1, 2):
    V[index, 0, index] = V[0, index, index] = 1 / sqrt(2)


def adj(z):
    return z.conj().swapaxes(-1, -2)


def close(x, y, atol=2e-11):
    np.testing.assert_allclose(x, y, rtol=0, atol=atol, equal_nan=False)


def spectral(z, function):
    vals, vecs = np.linalg.eigh(z)
    assert vals.min() > 0
    return (vecs * function(vals)) @ adj(vecs)


def power(z, n):
    out = z
    for _ in range(1, n):
        out = np.kron(out, z)
    return out


def induced(h):
    return np.einsum("bea,ac,bfc->fe", V, h, V.conj())


def vector(h):
    return np.einsum("bex,xa->abe", V, spectral(h, np.sqrt)).reshape(9, 3)


def isometry(y):
    return y @ spectral(adj(y) @ y, lambda t: 1 / np.sqrt(t))


def extension(v, v0):
    one = np.eye(v.shape[0])
    k = v @ adj(v0) + (one - v @ adj(v)) @ (one - v0 @ adj(v0))
    u = isometry(k)
    close(u @ v0, v)
    close(adj(u) @ u, one)
    return u


def admission(n):
    close(adj(V.reshape(9, 3)) @ V.reshape(9, 3), np.eye(3))
    close(induced(TAU), D)
    g, k = induced(H), induced(K)
    close(g * 16, [[0, 1 / sqrt(2), 0], [1 / sqrt(2), 0.5, -0.5j], [0, 0.5j, -0.5]])
    close(k * 16, [[0, 0, -1j / sqrt(2)], [0, 0, 0.5], [1j / sqrt(2), 0.5, 0]])
    assert np.linalg.norm(g @ D - D @ g) > 0.03
    a, b = g[1:, 1:], k[1:, 1:]
    assert np.linalg.norm(a @ b - b @ a) > 0.001
    close(
        [np.trace(x @ x @ np.linalg.inv(D)) for x in (g, k)], np.array([39, 27]) / 1024
    )
    ys = []
    for h in (H, -H, K):
        z = TAU + h / sqrt(n)
        assert np.linalg.eigvalsh(z).min() >= 7 / 48
        y = vector(z)
        close(adj(y) @ y, D + induced(h) / sqrt(n))
        # Independently feed the pair through the original three Kraus matrices.
        pure = spectral(z, np.sqrt).T.ravel()
        branches = [np.kron(np.eye(3), V[:, j]) @ pure for j in range(3)]
        close(sum(np.outer(x, x.conj()) for x in branches), y @ adj(y))
        ys.append(y)
    # Check the realized labels independently of the list used to build them.
    d1, d2, d3 = (adj(y) @ y for y in ys)
    close(d1 + d2, 2 * D)
    close((d1 - d2) * sqrt(n), 2 * g)
    close((d3 - D) * sqrt(n), k)
    close((d1 @ d2 - d2 @ d1) * sqrt(n), 2 * (g @ D - D @ g))
    signal = 0.8 * np.trace(ys[1] @ adj(ys[0])) ** n
    close(
        signal, 0.8 * (np.sqrt(1 - 9 * np.linalg.eigvalsh(H) ** 2 / n).sum() / 3) ** n
    )
    assert signal.real > 119 / 160 and abs(signal.imag) < 2e-11
    return ys, signal


class Family:
    """Store the physical embedding, canonical column and full source density."""

    def __init__(self, n):
        self.n, self.r = n, 3**n
        ys, self.signal = admission(n)
        self.ys = ys
        v0 = isometry(vector(TAU))
        self.ds = [adj(y) @ y for y in ys]
        self.vs = [isometry(y) for y in ys]
        self.us = [extension(v, v0) for v in self.vs]
        self.v0 = v0
        self.frames = [power(v, n) for v in self.vs]
        self.blocks = [power(spectral(d, np.sqrt), n) for d in self.ds]
        self.col = np.vstack([sqrt(p) * s for p, s in zip(P, self.blocks)])
        self.source = adj(self.col) @ self.col
        self.target = self.col @ adj(self.col)
        close(np.trace(self.source), 1)
        close(self.witness(self.target), self.signal)
        if n <= 2:
            # Restore the original A'B sites without a projection in the comparison.
            physical = np.vstack([sqrt(p) * power(y, n) for p, y in zip(P, ys)])
            restore = np.zeros((3 * 9**n, 3 * self.r), complex)
            for i, u in enumerate(self.us):
                placed = power(u, n) @ power(v0, n)
                restore[i * 9**n : (i + 1) * 9**n, i * self.r : (i + 1) * self.r] = (
                    placed
                )
            close(restore @ self.col, physical)
            close(restore @ self.target @ adj(restore), physical @ adj(physical))

    def witness(self, rho):
        block = rho[: self.r, self.r : 2 * self.r]
        # X + iY = 2|1><2| on the first two labels, hence use the 2,1 trace.
        return 2 * np.trace(block @ (adj(self.frames[1]) @ self.frames[0])).conjugate()

    def observe(self, success):
        # Keep the success weight. The local failure state is orthogonal and has label 3.
        close(success, adj(success))
        assert np.linalg.eigvalsh(success).min() > -2e-11
        lost = 1 - np.trace(success).real
        assert -2e-11 < lost < 1 + 2e-11
        joint = abs(np.linalg.eigvalsh(success - self.target)).sum() + max(lost, 0.0)
        signal = self.witness(success)
        assert abs(self.signal - signal) <= joint + 2e-11
        return max(lost, 0.0), joint, signal

    def check(self, operator):
        assert np.linalg.eigvalsh(adj(operator) @ operator).max() <= 1 + 2e-11
        return self.observe(operator @ self.source @ adj(operator))

    def polar(self, cutoff=0.0):
        u, s, vh = np.linalg.svd(self.col, full_matrices=False)
        return (u * (s >= cutoff)) @ vh


def diagnostics():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for n in (1, 2, 3):
        family = Family(n)
        u = family.polar()
        close(adj(u) @ u, np.eye(family.r))
        close(u @ spectral(family.source, np.sqrt), family.col)
        lost, error, observed = family.check(u)
        close([lost, error, observed], [0, 0, family.signal])
        dephased = family.target * np.kron(np.eye(3), np.ones((family.r, family.r)))
        _, bad, bad_signal = family.observe(dephased)
        assert bad > 119 / 160
        close(bad_signal, 0)
        miss, cut, signal = family.check(family.polar(1 / 8))
        # Deleted and replacement weight occupy orthogonal subspaces.
        close(cut, 2 * miss)
        if n == 3:
            # A single witness accepts this cutoff but the full norm rejects it.
            assert abs(observed.real - signal.real) < 0.05 < cut
            close(
                [observed.real, signal.real, cut],
                [0.771957306, 0.743591318, 0.074012157],
                atol=5e-10,
            )
        print(
            f"N={n} X={observed.real:.9f} Y={observed.imag:+.9f} dense={error:.2e} "
            f"dephased={bad:.9f} cutoff loss={miss:.9f} error={cut:.9f} "
            f"X={signal.real:.9f} dense ebits={2 * ceil(n * log2(3))}"
        )


if __name__ == "__main__":
    diagnostics()
