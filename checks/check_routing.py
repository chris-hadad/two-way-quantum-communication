"""Deterministic original-coordinate checks for the routing proof."""

import itertools
import math
from functools import reduce

import numpy as np

IDENTITY, X, Y, Z = (
    np.array(matrix, dtype=complex)
    for matrix in (
        [[1, 0], [0, 1]],
        [[0, 1], [1, 0]],
        [[0, -1j], [1j, 0]],
        [[1, 0], [0, -1]],
    )
)
paulis = (IDENTITY, X, Y, Z)
a, b = 0.87, 0.13
tau = np.diag([a, b])
rt = np.diag(np.sqrt([a, b]))
quarter = np.diag(np.sqrt(np.sqrt([a, b])))
basis = (rt, X / math.sqrt(2), Y / math.sqrt(2), np.diag([math.sqrt(b), -math.sqrt(a)]))
H = [quarter @ operator @ quarter for operator in basis]
radius = math.sqrt(b) / (2 * math.sqrt(3))
psi = np.outer(rt.ravel(), rt.ravel())


def product(*args):
    return reduce(np.kron, args)


def root(matrix):
    values, vectors = np.linalg.eigh(matrix)
    assert min(values) > -2e-12
    return (vectors * np.sqrt(np.maximum(0, values))) @ vectors.conj().T


def trace_norm(matrix):
    assert np.max(abs(matrix - matrix.conj().T)) < 1e-11
    return abs(np.linalg.eigvalsh(matrix)).sum()


def check(first, second):
    assert np.max(abs(first - second)) < 2e-11, np.max(abs(first - second))


def reorder(matrix, order):
    q = len(order)
    axes = tuple(order) + tuple(index + q for index in order)
    return matrix.reshape((2,) * (2 * q)).transpose(axes).reshape(matrix.shape)


def twirl(matrix, size, fixed=0):
    prefix = tuple(range(fixed))
    return sum(
        reorder(matrix, prefix + perm)
        for perm in itertools.permutations(range(fixed, fixed + size))
    ) / math.factorial(size)


def input_state(n):
    return reorder(
        product(*([psi] * n)), list(range(0, 2 * n, 2)) + list(range(1, 2 * n, 2))
    )


def coordinate_rule(order):
    # Degree-five quadrature for a triangular law and its signed derivatives.
    y = math.sqrt(2 / 5)
    if order == 0:
        return [(-y, 5 / 24), (0.0, 7 / 12), (y, 5 / 24)]
    if order == 1:
        x = math.sqrt(3 / 5)
        return [
            ((u + sign) / 2, -sign * w / radius)
            for sign in (-1, 1)
            for u, w in ((-x, 5 / 18), (0.0, 4 / 9), (x, 5 / 18))
        ]
    assert order == 2
    return [(-1.0, 1 / radius**2), (0.0, -2 / radius**2), (1.0, 1 / radius**2)]


def triangular_rule(orders=(0, 0, 0)):
    for items in itertools.product(*(coordinate_rule(k) for k in orders)):
        weight = math.prod(item[1] for item in items)
        delta = radius * sum(item[0] * h for item, h in zip(items, H[1:]))
        yield weight, tau + delta


def common_dummies():
    return sum(w * product(eta, eta) for w, eta in triangular_rule())


def marginal(N):
    return sum(
        w * product(*([tau + 2 / N * (eta - tau)] * N)) for w, eta in triangular_rule()
    )


def direct_twirl():
    check(psi, sum(product(h.T, h) for h in H))
    check(np.max(abs(psi - sum(product(h, h) for h in H))), math.sqrt(a * b))
    n, N = 2, 5
    dummy = common_dummies()
    raw = product(input_state(n), tau, dummy)
    exact = twirl(raw, N, n)
    expansion = np.zeros_like(exact)
    for i, j in itertools.combinations_with_replacement(range(4), 2):
        refs = product(H[i].T, H[j].T)
        if i != j:
            refs += product(H[j].T, H[i].T)
        part = twirl(product(H[i], H[j], tau, dummy), N)
        expansion += product(refs, part)
        if j:
            order = int(i != 0) + 1
            orders = [(i, j).count(index) for index in range(1, 4)]
            derivative = sum(
                w * product(*([eta] * (2 + order)))
                for w, eta in triangular_rule(orders)
            )
            integrated = (-1) ** order * 2 * derivative / math.factorial(2 + order)
            direct = product(*(H[k] for k in (i, j) if k), dummy)
            check(integrated, twirl(direct, 2 + order))
            bound = math.sqrt(math.comb(n, order) / math.comb(n + 1, order))
            assert trace_norm(refs) * trace_norm(part) <= bound + 1e-10
    check(exact, expansion)
    recovered = np.trace(exact.reshape(4, 32, 4, 32), axis1=0, axis2=2)
    iid = marginal(N)
    bound = 0.0
    for w, eta in triangular_rule():
        zeta = tau + 2 / N * (eta - tau)
        inv_quarter = np.linalg.inv(root(root(zeta)))
        h = np.linalg.norm(inv_quarter @ (eta - tau) @ inv_quarter)
        scale = h * math.sqrt(math.e * 2 / N)
        assert scale < 1
        bound += w * scale**2 / (1 - scale)
    assert trace_norm(recovered - iid) <= bound + 1e-10
    print(f"Direct joint twirl vs types max entry {np.max(abs(exact - expansion)):.3g}")
    print(f"Marginal trace norm {trace_norm(recovered - iid):.6g}, bound {bound:.6g}")
    print(
        f"Small block joint trace norm {trace_norm(exact - product(tau, tau, iid)):.6g}"
    )


def pauli_channel(z):
    probs = [(1.8 + z) / 4, (1 - z) / 4, (1 - z) / 4, (0.2 + z) / 4]
    V = np.stack([math.sqrt(p) * U for p, U in zip(probs, paulis)])
    check(V.reshape(8, 2).conj().T @ V.reshape(8, 2), IDENTITY)
    for operator, multiplier in zip(paulis, (1, 0.4, 0.4, z)):
        check(sum(K @ operator @ K.conj().T for K in V), multiplier * operator)
    return [V[:, j, :] for j in range(2)]


def query():
    # Both matrices use 2 * 2^3 columns, ordered RA.
    N = 3
    perms = list(itertools.permutations(range(N)))
    dummies = root(common_dummies()).T
    target = product(rt, dummies).reshape(2, 4, 2, 2, 2)
    target = target.transpose(1, 0, 2, 3, 4)
    ideal = np.stack([target.transpose(0, 1, *(2 + i for i in p)) for p in perms])
    ideal = ideal.reshape(24, 16) / math.sqrt(6)
    source = product(rt, root(marginal(N)).T)
    u, singular, vh = np.linalg.svd(ideal @ source.conj().T, full_matrices=False)
    isometry = u @ vh
    check(isometry.conj().T @ isometry, np.eye(16))
    actual = isometry @ source
    check(np.vdot(ideal, actual), singular.sum())
    delta = trace_norm(ideal.conj().T @ ideal - source.conj().T @ source)
    purified_error = 2 * math.sqrt(max(0.0, 1.0 - singular.sum() ** 2))
    assert purified_error <= 2 * math.sqrt(delta) + 1e-10

    def recover(matrix, kraus, wrong=False):
        retained = np.zeros((8, 8), complex)
        all_kraus = [
            product(IDENTITY, *ks) for ks in itertools.product(kraus, repeat=N)
        ]
        for p, pure in zip(perms, matrix.reshape(6, 4, 16)):
            rho = pure.T @ pure.conj()
            big = sum(K @ rho @ K.conj().T for K in all_kraus)
            keep = (p.index(0) + int(wrong)) % 3
            axes = [0, 1 + keep] + [i + 1 for i in range(3) if i != keep]
            axes += [i + 4 for i in axes]
            view = big.reshape((2, 4, 4, 4) * 2).transpose(axes).reshape(8, 16, 8, 16)
            retained += np.trace(view, axis1=1, axis2=3)
        return retained

    for z in (0.0, 1 / 137):
        kraus = pauli_channel(z)
        desired = sum(
            product(IDENTITY, K) @ psi @ product(IDENTITY, K).conj().T for K in kraus
        )
        check(recover(ideal, kraus), desired)
        wrong = trace_norm(recover(ideal, kraus, wrong=True) - desired)
        assert wrong > 0.1
        error = trace_norm(recover(actual, kraus) - desired)
        assert error <= purified_error + 1e-10
        print(
            f"z={z:.6g} recovered {error:.6g}, pure bound {purified_error:.6g}, "
            f"wrong route {wrong:.6g}"
        )


def polar():
    densities = [
        0.5 * (IDENTITY + 0.25 * X + 0.1 * Z),
        0.5 * (IDENTITY - 0.2 * X + 0.15 * Y + 0.3 * Z),
    ]
    assert (
        np.linalg.norm(densities[0] @ densities[1] - densities[1] @ densities[0]) > 0.04
    )
    elements = [
        math.sqrt(w) * product(root(d), root(d))
        for w, d in zip((0.25, 0.75), densities)
    ]
    row = np.hstack(elements)
    column = np.vstack(elements)
    check(row.conj().T, column)
    assert np.linalg.norm(row.T - column) > 0.1
    u, _, vh = np.linalg.svd(row, full_matrices=False)
    partial = u @ vh
    check(partial.conj().T @ row, column @ partial)
    check(partial.conj().T @ (row @ row.conj().T) @ partial, column @ column.conj().T)
    print("Noncommuting row/column polar check passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    direct_twirl()
    query()
    polar()
