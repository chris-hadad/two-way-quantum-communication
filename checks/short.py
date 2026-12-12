"""Direct finite operation on the original qutrit family."""

from math import sqrt
import numpy as np
from physical import D, H, K, P, Family, adj, close, induced, power


def make_layers():
    s = np.sqrt(D)
    z = np.stack(
        [induced(x) / (np.diag(s)[:, None] + np.diag(s)[None, :]) for x in (H, -H, K)]
    )
    p = np.sqrt(P)
    layers = []
    for w in (
        np.array([1, 1, -2 * sqrt(2)]) / sqrt(10),
        np.array([1, -1, 0]) / sqrt(2),
    ):
        close(w @ p, 0)
        c = np.einsum("i,ijk->jk", w * p, z) @ np.linalg.inv(s)
        cross = np.outer(w, p)
        layers.append((cross + cross.T, (c - adj(c)) / (2j)))
        layers.append((-1j * (cross - cross.T), (c + adj(c)) / 2))
    for label, gen in layers:
        close(np.linalg.eigvalsh(label), [-1, 0, 1])
        close(np.trace(D @ gen), 0)
    return layers


def operation(n, layers):
    # Build each complete gate on the fixed physical embedding.
    out = np.kron(np.sqrt(P)[:, None], np.eye(3**n))
    for label, gen in layers:
        vals, vectors = np.linalg.eigh(label)
        ev, u = np.linalg.eigh(gen)
        block = np.zeros((3 ** (n + 1),) * 2, complex)
        for k, col in zip(vals, vectors.T, strict=True):
            site = (u * np.exp(1j * k * ev / sqrt(n))) @ adj(u)
            block += np.kron(np.outer(col, col.conj()), power(site, n))
        out = block @ out
    close(adj(out) @ out, np.eye(3**n))
    return out


def diagnostics():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    layers = make_layers()
    for n in (1, 2, 3, 4):
        family = Family(n)
        op = operation(n, layers)
        x = op @ adj(family.col)
        close(x @ adj(x), op @ family.source @ adj(op))
        dist = np.linalg.norm(x - adj(x))
        close(dist**2, 2 - 2 * np.trace(x @ x).real)
        loss, err, signal = family.check(op)
        assert loss < 2e-11 and err < 2 * dist < 0.0155
        missing = family.check(operation(n, layers[:-1]))[1]
        assert missing > 0.05
        print(
            f"N={n} distance={dist:.9f} norm={err:.9f} "
            f"X={signal.real:.9f} Y={signal.imag:+.9f} omit last={missing:.9f}"
        )


if __name__ == "__main__":
    diagnostics()
