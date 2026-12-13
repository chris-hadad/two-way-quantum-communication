"""Kraus interpolation, an adaptive test and two independent exponent formulas."""

from fractions import Fraction as Q
from itertools import product
from math import comb, log2, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=3e-11)


def channel(v):
    return [np.diag([1, sqrt(v)]), np.array([[0, sqrt(1 - v)], [0, 0]])]


def substitution(w, loss, b, z):
    x = (1 - b) ** (z / 2)
    y = w ** ((1 - z) / 2) * b ** (z / 2)
    j = loss ** ((1 - z) / 2) * x
    return np.array([np.diag([x, y]), [[0, j], [0, 0]]], dtype=complex)


def three_phases(b, k):
    delta = np.angle(k[0, 1, 1] / k[0, 0, 0])
    products = []
    for i in range(3):
        theta = 2 * np.pi * i / 3
        source = [1, np.exp(1j * theta)]
        output = [sqrt(1 - b), np.exp(1j * (delta - theta)) * sqrt(b)]
        products.append(np.kron(source, output))
    completed = [*k, np.array([[0, 0], [sqrt(b), 0]])]
    vectors = np.array([u.T.ravel() for u in completed])
    close(
        vectors.T @ vectors.conj(), np.array(products).T @ np.array(products).conj() / 3
    )
    close(sum(a.conj().T @ a for a in completed), np.eye(2))
    # Omitting the added jump is a genuinely trace-decreasing substitution.
    assert np.linalg.norm(sum(a.conj().T @ a for a in k) - np.eye(2)) > 1e-6
    return completed


def experiment(kraus):
    # Alice has a retained qubit and two transmitted qubits. Bob makes a
    # weak measurement on the first output, then tells Alice which rotation
    # to apply to her second input. Final test uses retained and second qubits.
    ket = np.array([1, 1j, -2, 3j, 2 - 1j, 1, 4, -2j]).reshape((2, 2, 2))
    ket = ket / np.linalg.norm(ket)
    mass = score = 0
    for first, second, j in product(kraus, kraus, range(2)):
        weak = np.diag(np.sqrt([0.8, 0.25] if j else [0.2, 0.75]))
        update = np.array([[1, 1j], [1j, 1]]) / sqrt(2) if j else np.eye(2)
        out = np.einsum("bi,cj,aij->abc", weak @ first, second @ update, ket)
        test = (out[0, :, 0] + out[1, :, 1]) / sqrt(2)
        mass += np.linalg.norm(out) ** 2
        score += np.linalg.norm(test) ** 2
    return mass, score


def entropy(p):
    return -sum(x * log2(x) for x in (p, 1 - p) if x)


def rel(p, q, complement=None):
    loss = 1 - q if complement is None else complement
    return -entropy(p) - p * log2(q) - (1 - p) * log2(loss)


def parameters(v, s):
    # Keep the small complement, e.g. (1-.8)**10, before subtraction.
    loss = (1 - v) ** (1 / (1 - s))
    w = 1 - loss
    a = (v / w ** (1 - s)) ** (1 / s)
    return w, loss, a / (1 + a), log2(1 + a)


def check():
    count = 0
    for v, s in product((0.05, 0.25, 0.5, 0.8), (0.1, 0.25, 0.5, 0.75, 0.9)):
        w, loss, b, limit = parameters(v, s)
        assert 0 < b < w < 1
        k = substitution(w, loss, b, s)
        close(k, (1 - b) ** (s / 2) * np.array(channel(v)))
        mass, score = experiment(channel(v))
        close(mass, 1)
        close(experiment(k), (1 - b) ** (2 * s) * np.array([1, score]))
        assert score <= 2 ** (-s * (1 - 2 * limit)) + 3e-11
        for t in (0, 0.7, -1.9):
            left = substitution(w, loss, b, 1j * t)
            right = substitution(w, loss, b, 1 + 1j * t)
            close(experiment(left)[0], 1)
            completed = three_phases(b, right)
            full, bound = experiment(completed)
            close(full, 1)
            assert experiment(right)[1] <= bound + 3e-11 <= 0.5 + 6e-11
        for x, u in [
            *product((0, 0.1, 0.3, 0.5, 1), (0, 0.1, 0.5, 0.8, 1)),
            (b / w, w),
        ]:
            y = x * u
            info = entropy(y) - x * entropy(u)
            lhs = x * rel(u, v) - s * info + s * limit
            rhs = (1 - s) * x * rel(u, w, loss) + s * rel(y, b)
            close(lhs, rhs)
            if u == w and x == b / w:
                close(lhs, 0)
            count += 1
    print("Dual identities", count, "two-call feedback and three-phase controls passed")


def envelope():
    # Compare the full fixed-weight PPT protocol with the strong converse.
    for v, n in product((Q(1, 5), Q(1, 2), Q(4, 5)), (3, 8, 20)):
        for bits in (1, n // 2, n, n + 2):
            rank = 2**bits
            fidelities = [
                sum(
                    v**q * (1 - v) ** (k - q) * min(Q(comb(n, q), rank), comb(k, q))
                    for q in range(k + 1)
                )
                for k in range(n + 1)
            ]
            f = max(fidelities)
            assert 0 < f <= 1
            assert f * rank <= (1 + v) ** n
            for s in (0.1, 0.25, 0.5, 0.75):
                limit = parameters(float(v), s)[3]
                assert log2(float(f)) <= -s * (bits - n * limit) + 3e-11
        p = v / (1 + v)
        pair = np.diag(np.sqrt([1 - float(p), float(p)]))
        overlap = sum(abs(np.trace(pair @ a.T)) ** 2 for a in channel(float(v)))
        close(overlap, 1 + float(v))
    # At half survival, s=1/2 gives w=3/4, b=1/4 exactly.
    assert Q(3, 4) * Q(1, 3) == Q(1, 2) ** 2
    bound = Q(8, 9) ** 63
    displayed = "0.000598950713"
    assert Q(displayed) - Q(1, 10**12) < bound < Q(displayed) < Q(599, 10**6)
    print("252 calls, target 126 Bell pairs: overlap at most", displayed)


if __name__ == "__main__":
    check()
    envelope()
