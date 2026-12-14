"""Two-site block bounds and a direct check on the original 56 words."""

from fractions import Fraction as F
from itertools import combinations
from math import factorial, log
import numpy as np


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

A = F(387, 1000)


def el(x):
    assert x >= 0
    return sum(x**j / factorial(j) for j in range(17))


def eu(x):
    assert 0 <= x <= 4
    return el(x) + F(4, 3) * x**17 / factorial(17)


def log_bounds(x):
    q = F(x - 1, x + 1)
    z = 2 * sum(q**j / j for j in range(1, 65, 2))
    return z, z + 2 * q**65 / (65 * (1 - q * q))


def rational():
    low, high = log_bounds(3)
    c = 3 / eu(3 * A)
    assert c > F(".93951")
    assert A + 6 * (low - 3 * A) > 0
    assert high - 3 * A < 0
    assert 2 * (high - A / 3) < F("2.79771") * log_bounds(2)[0]
    assert 2 * (high - A / 3) < F(16, 9) * low
    assert 3 * (high - A / 3) < 8 * F(".524571") * log_bounds(2)[0]
    # g' is most negative at z = a/y = 2 - sqrt(2).
    assert F("1.4142") ** 2 < 2 < F("1.4143") ** 2
    assert F(".5858") ** 2 * (1 - F(".5857")) / (A * A * el(F(".5857"))) < F(".54")
    assert 5 / eu(5 * A) > F(".7")
    assert A / (F(".55") ** 2 * eu(A / F(".55"))) > F(".54")
    assert A / eu(A) > F(".54") * F(".45")
    # Near zero. The remaining contribution vanishes to first order.
    v = F(1, 20)
    assert 2 / el(2 * A) + 1 / el(A / v) < c
    assert 3 - 6 * A > F(".67")
    assert 1 / el(A / v) < c * (1 - 1 / el(F(".67") * v))
    # On the remaining intervals the second term is bounded at the left.
    top = F(0)
    for start, stop, step in [(50, 200, 10), (200, 1000, 2)]:
        for j in range(start, stop, step):
            lo, hi = F(j, 1000), F(j + step, 1000)
            y = max(A, (1 + 4 * lo) / 5) if j >= 200 else A
            value = 1 / el(A / hi) + (1 - lo) / (y * el(A / y))
            assert value < c
            top = max(top, value)
    assert top < F(".93888") < c
    # No empty term, and no active term above 0.2, respectively.
    assert 1 / el(A) < c
    assert F(4, 5) / (A * el(F(1))) < c
    # Adverse branch in the allowed family at ln(3/2), 7/20 weight.
    a = log_bounds(F(3, 2))[1]
    z = F(7, 20)
    y = (1 + 4 * z) / 5
    assert 1 / eu(a / z) + (1 - z) / (y * eu(a / y)) > F(".8958") > F(8, 9)
    # Outside the block family at the new slope.
    assert F(48, 49) / eu(A) + F(30, 49) / eu(2 * A) > F(".9475") > 3 / el(3 * A)
    print(
        "415 intervals. Rounded upper bound", float(top), "target lower bound", float(c)
    )
    print(
        "Discard coefficient",
        float(A + 6 * (low - 3 * A)),
        "bits per pair",
        float(2 * (high - A / 3) / log_bounds(2)[0]),
    )


def adj(x):
    return x.conj().T


def contract(gram, a):
    """Evaluate the spectral norm from all physical hits and loss vectors."""
    triples = list(combinations(range(8), 3))
    losses = list(combinations(range(8), 2))
    w, u = np.linalg.eigh(gram)
    assert min(w) >= -1e-12
    B = np.sqrt(np.maximum(w, 0))[:, None] * adj(u)
    J = np.zeros((8, len(losses), len(triples)), complex)
    for k, t in enumerate(triples):
        for i in t:
            j = losses.index(tuple(s for s in t if s != i))
            J[:, j, k] += B[:, i]
    J = J.reshape(-1, len(triples))
    K = adj(J) @ J
    w, u = np.linalg.eigh(K)
    j = w > 1e-12
    v = J @ (u[:, j] * np.sqrt(np.exp(-a / w[j]) / w[j]))
    v = v.reshape(8, len(losses), -1)
    test = np.einsum("ber,bfr->ef", v, v.conj())
    return np.linalg.eigvalsh(test)[-1]


def lifted(gram, a):
    """Four explicit two-site blocks. Max over the two possible loss sectors."""
    blocks = [gram[i : i + 2, i : i + 2] for i in range(0, 8, 2)]
    spectra = [np.linalg.eigh(b) for b in blocks]

    def g(x):
        return np.exp(-a / x) / x if x > 1e-12 else 0

    answer = 0
    for i, (d, _) in enumerate(spectra):
        # Loss is two sites in the same pair.
        a0 = sum(
            w * g(w + sum(d)) for j, (y, _) in enumerate(spectra) if j != i for w in y
        )
        answer = max(answer, a0)
        for j in range(i + 1, 4):
            q, U = spectra[i]
            t, V = spectra[j]

            # One loss in each of two different pairs.
            # Express the swapped transposed Gram in its original eigenbasis.
            def flip(w, basis):
                L = adj(basis) @ basis[::-1, :].conj()
                return (L * w) @ adj(L)

            m = np.kron(flip(q, U), np.diag([g(x + sum(q)) for x in t]))
            m += np.kron(np.diag([g(x + sum(t)) for x in q]), flip(t, V))
            for r in range(2):
                for s in range(2):
                    val = sum(
                        w * g(w + q[r] + t[s])
                        for k, (ds, _) in enumerate(spectra)
                        if k not in (i, j)
                        for w in ds
                    )
                    m[2 * r + s, 2 * r + s] += val
            answer = max(answer, max(np.linalg.eigvalsh(m)))
    return answer


def physical():
    slope = float(A)
    rng = np.random.default_rng(841)
    error = 0
    for it in range(80):
        M = np.zeros((8, 8), complex)
        for i in range(0, 8, 2):
            B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
            if it % 3 == 0:
                B[0] = 0
            if i == 6 and it % 4 == 0:
                B *= 1e-8
            M[i : i + 2, i : i + 2] = adj(B) @ B
        M /= np.trace(M)
        value = contract(M, slope)
        assert value < 3 * np.exp(-3 * slope) + 1e-10
        error = max(error, abs(value - lifted(M, slope)))
    assert error < 1e-10
    # This endpoint saturates the price with three singleton rails.
    free = np.diag([1 / 3] * 3 + [0] * 5)
    assert abs(contract(free, slope) - 3 * np.exp(-3 * slope)) < 1e-10
    old = np.diag([0.0, 0.0] + [13 / 100] * 5 + [0.0])
    old[:2, :2] = 7 / 40
    assert contract(old, log(1.5)) > 0.8958
    outside = np.zeros((8, 8))
    outside[:7, :7] = (np.eye(7) + 1) / 14
    assert contract(outside, slope) > 0.9475
    print("80 complex cases, direct versus loss blocks. Max error", error)
    print(
        "Allowed at old slope",
        contract(old, log(1.5)),
        "outside at new slope",
        contract(outside, slope),
    )


if __name__ == "__main__":
    rational()
    physical()
