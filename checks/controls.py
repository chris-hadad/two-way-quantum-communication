"""Physical controls for probe optimization, routing and amplitude damping."""

from itertools import combinations, permutations, product
from math import comb, log2, sqrt

import numpy as np

TOL = 2e-11
IDENTITY = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=TOL, equal_nan=False)


def pure(v):
    return np.outer(v, v.conj())


def norm(h):
    close(h, h.conj().T)
    return abs(np.linalg.eigvalsh(h)).sum()


def state(rho):
    close(np.trace(rho), 1)
    close(rho, rho.conj().T)
    assert np.linalg.eigvalsh(rho).min() >= -TOL


def apply(kraus, rho, ref):
    """Act on the second subsystem, keeping the entire reference."""
    close(sum(k.conj().T @ k for k in kraus), np.eye(kraus[0].shape[1]))
    ops = [np.kron(np.eye(ref), k) for k in kraus]
    out = sum(k @ rho @ k.conj().T for k in ops)
    state(out)
    return out


def subspace():
    # Das, Bäuml and Horodecki, S15(a). Map input 2 and 3 separately to flag 4.
    out = np.eye(5)
    first = out[:, :4] @ np.diag([1, 1, 0, 0])
    ks = [first, *(np.outer(out[4], np.eye(4)[j]) for j in (2, 3))]
    bell = pure((first.T / sqrt(2)).ravel())
    erased = np.kron(np.diag([0, 0, 0.5, 0.5]), pure(out[4]))
    keep = np.kron(np.eye(4), np.diag([1, 1, 0, 0, 0]))

    def probe(pop, weight):
        received = apply(ks, pure(np.diag(np.sqrt(pop)).ravel()), 4)
        close(received, weight * bell + (1 - weight) * erased)
        success = keep @ received @ keep
        p = np.trace(success).real
        close(p, weight)
        close(success / p, bell)
        print(f"Subspace p={p:.9f} conditional Bell overlap=1 yield={p:.9f}")
        return received

    choi = probe([0.25] * 4, 0.5)
    good = probe([0.5, 0.5, 0, 0], 1.0)
    close(norm(choi - good), 1)  # reject Choi as noiseless probe

    # S15(a)'s comparison erasure channel has the same Choi rate.
    embed = out[:, :4]
    erasure = [embed / 2, *(sqrt(0.75) * np.outer(out[4], row) for row in np.eye(4))]
    other = apply(erasure, pure(np.eye(4).ravel() / 2), 4)
    close(
        other,
        0.25 * pure(embed.T.ravel() / 2) + 0.75 * np.kron(np.eye(4) / 4, pure(out[4])),
    )
    prob = np.trace(np.kron(np.eye(4), embed @ embed.T) @ other).real
    close(prob * log2(4), 0.5)
    print(f"Erasure p={prob:.9f} conditional ebits=2 yield={prob * log2(4):.9f}")


def root(rho):
    state(rho)
    d, u = np.linalg.eigh(rho)
    return (u * np.sqrt(np.maximum(0, d))) @ u.conj().T


def routing():
    # At z=0 Bob gets the four-dimensional complement of the Pauli channel.
    a, b = 0.87, 0.13
    tau = np.diag([a, b])
    q = np.diag(np.sqrt([a, b]))
    v = np.stack(
        [sqrt(p) * u for p, u in zip((0.45, 0.25, 0.25, 0.05), (IDENTITY, X, Y, Z))]
    )
    ks = [v[:, j, :] for j in range(2)]
    target = apply(ks, pure(q.ravel()), 2)

    # Compute the prior from its even moments. Odd moments vanish.
    cov = (
        b
        / 72
        * (sqrt(a * b) / 2 * (np.kron(X, X) + np.kron(Y, Y)) + a * b * np.kron(Z, Z))
    )
    dummy = np.kron(tau, tau) + cov
    pair = np.kron(tau, cov).reshape((2,) * 6)
    omega = np.kron(tau, np.kron(tau, tau)) + 4 / 9 * (
        pair + pair.transpose(1, 0, 2, 4, 3, 5) + pair.transpose(1, 2, 0, 4, 5, 3)
    ).reshape(8, 8)
    # Rows are retained. Columns are R and three physical positions.
    orders = list(permutations(range(3)))
    base = np.kron(q.reshape(1, 4), root(dummy).T).reshape(4, 2, 2, 2, 2)
    ideal = np.vstack(
        [base.transpose(0, 1, *(2 + i for i in p)).reshape(4, 16) for p in orders]
    ) / sqrt(6)
    source = np.kron(q, root(omega).T)
    u, s, vh = np.linalg.svd(ideal @ source.conj().T, full_matrices=False)
    route = u @ vh
    close(route.conj().T @ route, np.eye(16))
    delta = norm(ideal.conj().T @ ideal - source.conj().T @ source)
    bound = 2 * sqrt(max(0, 1 - sum(s) ** 2))
    assert bound <= 2 * sqrt(delta) + TOL

    def recover(matrix, offset=0):
        # Trace unused inputs first. The separate routing check traces unused outputs.
        retained = np.zeros((4, 4), complex)
        for order, block in zip(orders, matrix.reshape(6, 4, 2, 2, 2, 2)):
            keep = (order.index(0) + offset) % 3
            amplitudes = np.moveaxis(block, 2 + keep, 2).reshape(4, 4, 4)
            retained += np.einsum("irj,isj->rs", amplitudes, amplitudes.conj())
        return apply(ks, retained, 2)

    def joint_error(observed):
        if observed.shape != target.shape:
            raise ValueError("expected the joint R and Bob output")
        return norm(observed - target)

    assert joint_error(recover(ideal)) < TOL
    error = joint_error(recover(route @ source))
    assert error <= bound + TOL
    port = joint_error(recover(ideal, 1))
    assert port > 0.1
    np.testing.assert_allclose([port, error], [0.836074, 0.513804], atol=5e-7, rtol=0)
    # Keep the query, reference and router fixed. Invert each program population.
    flip = np.kron(X, np.kron(X, X))
    bad = flip @ omega @ flip
    marginal = norm(np.trace(bad.reshape(2, 4, 2, 4), axis1=1, axis2=3) - tau)
    close(marginal, 2 * (a - b))
    wrong = joint_error(recover(route @ np.kron(q, root(bad).T)))
    assert wrong > bound + TOL
    print(
        f"Routing delta={delta:.9f} bound={bound:.9f} actual={error:.9f} "
        f"wrong port={port:.9f} wrong prior={wrong:.9f} marginal={marginal:.9f}"
    )

    # Dephase the query before transmission, retaining both individual states.
    decohered = apply(ks, np.diag([a, 0, 0, b]), 2)
    diff = (decohered - target).reshape(2, 4, 2, 4)
    for i in (0, 1):
        close(np.trace(diff, axis1=i, axis2=i + 2), 0)
    bob_only = np.trace(decohered.reshape(2, 4, 2, 4), axis1=0, axis2=2)
    try:
        joint_error(bob_only)
    except ValueError as exc:
        assert str(exc) == "expected the joint R and Bob output"
    else:
        raise AssertionError("accepted an omitted reference")
    lost = joint_error(decohered)
    assert lost > 0.1
    # Separate physical heralding example. Project query and Choi half on Phi+.
    phi = IDENTITY.ravel() / sqrt(2)
    choi = apply(ks, pure(phi), 2)
    accept = np.kron(IDENTITY, np.kron(phi.reshape(1, 4), np.eye(4)))
    branch = accept @ np.kron(pure(q.ravel()), choi) @ accept.conj().T
    p = np.trace(branch).real
    close(p, 0.25)
    close(branch / p, target)
    print(
        f"Local errors < {TOL:g}, joint dephasing={lost:.9f} "
        f"Bell event p={p:.9f} conditional fidelity=1"
    )


def damping():
    words = np.eye(8)[[1, 2, 4]]
    kets = pure((words / sqrt(3)).ravel())
    erased = np.kron(np.eye(3) / 3, pure(np.eye(8)[0]))
    projector = np.kron(np.eye(3), words.T @ words)
    # Six sites. Count ordered balanced cuts separating each occupied pair.
    cuts = list(combinations(range(6), 3))
    counts = [
        sum(len(set(pair).intersection(c)) == 1 for c in cuts)
        for pair in combinations(range(6), 2)
    ]
    assert counts == [12] * 15
    for eta in (0.0, 0.125, 0.5, 1.0):
        ops = (np.diag([1, sqrt(eta)]), sqrt(1 - eta) * np.array([[0, 1], [0, 0]]))
        ks = [np.kron(x, np.kron(y, z)) for x, y, z in product(ops, repeat=3)]
        received = apply(ks, kets, 3)
        close(received, eta * kets + (1 - eta) * erased)
        p = np.trace(projector @ received).real
        three = p * log2(3) / 3
        close(three, eta * log2(3) / 3)
        if eta == 0.5:
            assert abs(log2(3) / 3 - three) > 0.26  # omitted survival
        six = (2 * eta * (1 - eta) * log2(3) + eta**2 * log2(comb(6, 2))) / 6
        close(six - three, eta**2 * log2(5 / 3) / 6)
        print(f"Survival={eta:g} three={three:.12f} six={six:.12f} ebits/use")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    subspace()
    routing()
    damping()
