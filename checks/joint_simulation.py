"""Checks on joint simulation. Run with python3 -B checks/joint_simulation.py."""

import os

from fractions import Fraction
from itertools import permutations, product
from math import comb, exp, sqrt

for name in (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMEXPR_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[name] = "1"

import numpy as np  # noqa: E402


if not __debug__:
    raise SystemExit("Enable assertions")


def hermitian_function(a, func):
    values, vectors = np.linalg.eigh(a)
    return (vectors * func(values)) @ vectors.conj().T


def power(a, exponent):
    if exponent > 0:
        return hermitian_function(a, lambda t: np.maximum(t, 0.0) ** exponent)
    assert np.linalg.eigvalsh(a).min() > 0
    return hermitian_function(a, lambda t: t**exponent)


def near(a, b, tol=2e-10):
    err = np.linalg.norm(a - b)
    assert err < tol, err
    return err


def trace_norm(a):
    near(a, a.conj().T)
    return np.abs(np.linalg.eigvalsh(a)).sum()


def tensor(*args):
    out = np.array([[1.0 + 0j]])
    for a in args:
        out = np.kron(out, a)
    return out


def copies(a, n):
    return tensor(*([a] * n))


def permute(a, order):
    n = len(order)
    axes = list(order) + [n + i for i in order]
    return a.reshape((2,) * (2 * n)).transpose(axes).reshape(a.shape)


def shuffle(a, start, length):
    """Uniform permutation via successive insertion, with all sites qubits."""
    size = a.shape[0].bit_length() - 1
    for right in range(start + 1, start + length):
        total = a.copy()
        for left in range(start, right):
            order = list(range(size))
            order[left], order[right] = order[right], order[left]
            total += permute(a, order)
        a = total / (right - start + 1)
    return a


def pure(vector):
    vector = vector.ravel()
    return np.outer(vector, vector.conj())


def coordinates(tau):
    basis = [power(tau, 0.5)]
    for candidate in (
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.diag([1.0, -1.0]).astype(complex),
    ):
        a = candidate.copy()
        for x in basis:
            a -= np.vdot(x, a).real * x
        basis.append(a / np.linalg.norm(a))
    near(np.array([[np.vdot(x, y) for x in basis] for y in basis]), np.eye(4))
    q = power(tau, 0.25)
    return [q @ a @ q for a in basis[1:]]


def family(tau):
    letters = coordinates(tau)
    r = sqrt(np.linalg.eigvalsh(tau).min()) / (2 * sqrt(3))

    def eta(u):
        return tau + r * sum(t * x for t, x in zip(u, letters, strict=True))

    return r, letters, eta


def average_copies(eta, n, fixed=None):
    """Integrate entrywise polynomials by product Legendre quadrature."""
    nodes, weights = np.polynomial.legendre.leggauss(n // 2 + 1)
    axis = list(zip(nodes, weights / 2, strict=True))
    grids = [axis] * 3
    if fixed is not None:
        grids[fixed[0]] = [(fixed[1], 1)]
    return sum(
        wa * wb * wc * copies(eta((a, b, c)), n)
        for (a, wa), (b, wb), (c, wc) in product(*grids)
    )


def routing(tau, n, k):
    r, letters, eta = family(tau)
    psi = pure(power(tau, 0.5).T)
    independent = tensor(tau.T, tau)
    near(psi - independent, sum(tensor(h.T, h) for h in letters))
    wrong = trace_norm(psi - independent - sum(tensor(h, h) for h in letters))
    assert wrong > 0.01
    dummy = average_copies(eta, k)
    near(np.trace(dummy), 1)
    assert np.linalg.eigvalsh(dummy).min() > -1e-12
    order = list(range(0, 2 * n, 2)) + list(range(1, 2 * n, 2))
    order += list(range(2 * n, 2 * n + k))

    def hybrid(j, ref=True):
        state = tensor(copies(independent, j), copies(psi, n - j), dummy)
        state = shuffle(permute(state, order), n, n + k)
        return shuffle(state, 0, n) if ref else state

    previous = hybrid(0)
    near(previous, hybrid(0, ref=False))
    first = previous.copy()
    endpoints = []
    derivative_residual = 0.0
    for i, h in enumerate(letters):
        u = shuffle(tensor(h, dummy), 0, k + 1)
        boundary = (
            average_copies(eta, k + 1, (i, 1))
            - average_copies(eta, k + 1, (i, -1))
        ) / (2 * (k + 1) * r)
        derivative_residual = max(derivative_residual, near(u, boundary))
        endpoints.append(trace_norm(u))
        assert endpoints[-1] <= 1 / ((k + 1) * r)
    telescope = 0.0
    for j in range(1, n + 1):
        actual = hybrid(j)
        step = trace_norm(previous - actual)
        telescope += step
        bound = 0.0
        for i, h in enumerate(letters):
            u = shuffle(tensor(h.T, copies(tau.T, j - 1)), 0, j)
            whitening = copies(power(tau.T, -0.25), j)
            near(np.linalg.norm(whitening @ u @ whitening), 1 / sqrt(j), 1e-8)
            assert trace_norm(u) <= 1 / sqrt(j) + 1e-11
            bound += trace_norm(u) * endpoints[i]
        assert step <= bound + 1e-11
        previous = actual
    omega = shuffle(tensor(copies(tau, n), dummy), 0, n + k)
    near(previous, tensor(copies(tau.T, n), omega))
    full = trace_norm(first - previous)
    assert full <= telescope + 1e-11
    assert telescope <= 6 * sqrt(n) / ((k + 1) * r)
    print(
        f"routing n={n} k={k} min={np.linalg.eigvalsh(tau).min():.6g}"
        f" joint={full:.9g} telescope={telescope:.9g}"
        f" derivative_residual={derivative_residual:.2g}"
        f" wrong_transpose={wrong:.6g}"
    )


def marginal(tau, n, k):
    _, _, eta = family(tau)
    u = np.array([1.0, -0.97, 0.85])
    v = np.array([0.83, -0.88, 0.92])
    delta = eta(u) - tau
    p = k / (n + k)
    zeta = tau + p * delta
    other = tau + p * (eta(v) - tau)
    mix = shuffle(tensor(copies(tau, n), copies(eta(u), k)), 0, n + k)
    actual = trace_norm(mix - copies(zeta, n + k))
    letter = power(zeta, -0.25) @ delta @ power(zeta, -0.25)
    norm = np.linalg.norm(letter)
    assert norm <= 1
    coeff = np.array([1.0])
    for c in [1 - p] * k + [-p] * n:
        coeff = np.convolve(coeff, [1, c])
    chisquare = sum(
        coeff[degree] ** 2 * norm ** (2 * degree) / comb(n + k, degree)
        for degree in range(2, n + k + 1)
    )
    # Whiten before tensoring. Subtracting order-one matrices and then
    # amplifying roundoff by lambda_min(zeta)^(-(n+k)/2) is unstable.
    w = power(zeta, -0.25)
    wm = shuffle(tensor(copies(w @ tau @ w, n), copies(w @ eta(u) @ w, k)), 0, n + k)
    wnorm = np.linalg.norm(wm - copies(w @ zeta @ w, n + k))
    near(wnorm, sqrt(chisquare))
    assert actual <= wnorm + 1e-12
    r, _, _ = family(tau)
    grid = trace_norm(copies(zeta, n + k) - copies(other, n + k))
    grid_bound = sqrt(exp(2 * (n + k) * p**2 * r**2 * np.linalg.norm(u - v) ** 2) - 1)
    assert grid <= grid_bound
    print(
        f"marginal n={n} k={k} error={actual:.9g} whitened={wnorm:.9g}"
        f" grid_error={grid:.9g} grid_bound={grid_bound:.9g}"
    )


def high_orders(N, k):
    """No roundoff. Integer coefficient of (1+(N-k)z)^k(1-kz)^(N-k)."""
    n = N - k
    coeff_prev, coeff = 1, 0
    choose = 1
    for degree in range(1, N):
        numerator = -(N - 2 * k) * degree * coeff - (N - degree + 1) * n * k * coeff_prev
        coeff_next, rem = divmod(numerator, degree + 1)
        assert rem == 0
        coeff_prev, coeff = coeff, coeff_next
        order = degree + 1
        choose = comb(N, order)
        assert coeff**2 <= (3 * k * N) ** order * choose
    assert coeff == n**k * (-k) ** n
    print(f"all {N-1} high orders N={N} k={k} passed exact integer bounds")


def classical_control(n, k, t):
    """One measured axis. A uniform dummy count versus independent fair bits."""
    assert k % 2 == 0
    # X-X' is Bin(2n,1/2)-n. Compare two translated uniform intervals.
    mass = comb(2 * n, n)
    numerator = 0
    for degree in range(1, n + 1):
        mass = mass * (n - degree + 1) // (n + degree)
        numerator += mass * min(degree, k + 1)
    correlated = Fraction(4 * numerator, (k + 1) * 2 ** (2 * n))

    def central_window(m):
        center = m // 2
        return Fraction(
            sum(comb(m, a) for a in range(center - t, center + t + 1)),
            2**m,
        )

    independent_lower = 2 * (central_window(k) - central_window(2 * n + k))
    assert correlated**2 <= Fraction(2 * n, (k + 1) ** 2)
    lower_units = independent_lower * 10**7 // 1
    assert lower_units == 11658854 and independent_lower > Fraction(lower_units, 10**7)
    print(
        f"one axis n={n} k={k} t={t}"
        f" uniform_count={float(correlated):.8g}"
        f" independent_lower={lower_units // 10**7}.{lower_units % 10**7:07d}"
    )


def routing_after_transmission(tau):
    """Two real pairs, two dummies, eight grid points and a noisy channel."""
    _, _, eta = family(tau)
    chi = average_copies(eta, 2)
    pair = copies(power(tau, 0.5).T, 2)
    perms = list(permutations(range(4)))
    # Rows are references and ports. The columns are all retained at Alice.
    grid = [(tau + eta(u)) / 2 for u in product([-0.5, 0.5], repeat=3)]
    source = np.hstack(
        [tensor(pair, copies(power(z, 0.5), 4)) for z in grid]
    ) / sqrt(len(grid))
    basic = np.einsum("rp,dt->rpdt", pair, power(chi, 0.5)).reshape(4, 2, 2, 2, 2, 4)
    goal = np.hstack(
        [
            basic.transpose([0, *[a + 1 for a in perm], 5]).reshape(64, 4)
            for perm in perms
        ]
    ) / sqrt(len(perms))
    left, singular, right = np.linalg.svd(goal.conj().T @ source, full_matrices=True)
    width = goal.shape[1]
    unitary = right.conj().T.copy()
    unitary[:, :width] = unitary[:, :width] @ left.conj().T
    near(unitary.conj().T @ unitary, np.eye(source.shape[1]))
    padded = np.pad(goal, ((0, 0), (0, source.shape[1] - width)))
    near(np.vdot(padded, source @ unitary).real, singular.sum())
    # A channel with complex amplitudes. Apply to every port before alignment.
    iso = np.array([[1, 0], [0, 1j * sqrt(0.15)], [0, sqrt(0.85)], [0, 0]])
    send = tensor(np.eye(4), copies(iso, 4))
    transmitted = send @ source
    near(transmitted @ unitary, send @ (source @ unitary))

    def select(state):
        output = np.zeros((16, 16), complex)
        # For padded outcomes, keep the first two outputs.
        for i, perm in enumerate(perms + [perms[0]]):
            block = state[:, 4 * i : 4 * (i + 1) if i < len(perms) else None]
            data = block.reshape(4, *([2] * 8), -1)
            keep = [1 + 2 * perm.index(a) for a in (0, 1)]
            reduced = np.moveaxis(data, keep, [1, 2]).reshape(16, -1)
            output += reduced @ reduced.conj().T
        return output

    target = (tensor(np.eye(4), copies(iso, 2)) @ pair.reshape(-1)).reshape(
        4, 2, 2, 2, 2
    ).transpose(0, 1, 3, 2, 4).reshape(16, -1)
    ideal = target @ target.conj().T
    near(select(send @ padded), ideal)
    actual = select(transmitted @ unitary)
    near(np.trace(actual), 1)
    error = trace_norm(actual - ideal)
    pure_bound = 2 * sqrt(1 - singular.sum() ** 2)
    assert error <= pure_bound + 1e-10
    dephased = sum(
        select(transmitted[:, j : j + 64] @ unitary[j : j + 64])
        for j in range(0, source.shape[1], 64)
    )
    near(np.trace(dephased), 1)
    print(
        f"routing after transmission error={error:.6g} pure_bound={pure_bound:.6g}"
        f" dephased_same_decoder={trace_norm(dephased - ideal):.6g}"
    )


def matrix_of_purification(tau, stinespring):
    # Rows are Alice's canonical copy and Bob. Columns are the environment.
    dim = tau.shape[0]
    state = stinespring @ power(tau, 0.5)
    return state.reshape(2, 2, dim).transpose(2, 0, 1).reshape(2 * dim, 2)


def allocation_and_alignment(tau):
    e0, e1, e2 = np.eye(3, dtype=complex)
    supports = [
        np.column_stack([e0, e1]),
        np.column_stack([e0, (e1 + 1j * e2) / sqrt(2)]),
    ]
    pa, pb = [s @ s.conj().T for s in supports]
    noncommuting = np.linalg.norm(pa @ pb - pb @ pa)
    assert noncommuting > 0.5
    # Isometry |0> -> |00>, |1> -> |10>, |2> -> |01>.
    iso = np.eye(4, dtype=complex)[:, [0, 2, 1]]
    _, _, eta = family(tau)
    centers = [np.array([0.75, 0.25, -0.75]), np.array([-0.75, 0.75, 0.25])]
    N = 5
    p = 2 / N
    alpha = 1 / (1 + p / 2)
    locals_ = [(1 - p) * tau + p * eta(u) for u in centers]
    slots = [s @ tau @ s.conj().T for s in supports]
    zetas = [
        s @ z @ s.conj().T for s, z in zip(supports, locals_, strict=True)
    ]
    average = sum(slots) / 2
    residual = average - alpha * sum(zetas) / 2
    minimum = np.linalg.eigvalsh(residual).min()
    assert minimum > 0
    # Moving the second slot into the orthogonal complement cannot work
    # in the slotwise order inequality.
    wrong = (1 + p / 2) * slots[0] - zetas[1]
    assert np.linalg.eigvalsh(wrong).min() < -1e-3
    reference = matrix_of_purification(average, iso)
    common = reference @ reference.conj().T
    completeness = np.zeros_like(average)
    worst = 0.0
    outcomes = [alpha * z / 2 for z in zetas] + [residual]
    for target in outcomes:
        # Restrict a fractional power to the positive support.
        target_root = hermitian_function(
            target, lambda x: np.sqrt(np.where(x > 1e-13, x, 0))
        )
        kraus = target_root.T @ power(average, -0.5).T
        completeness += kraus.conj().T @ kraus
        local = tensor(kraus, np.eye(2))
        observed = local @ common @ local.conj().T
        pure_target = (iso @ target_root).reshape(2, 2, 3).transpose(2, 0, 1)
        y = pure_target.reshape(6, 2)
        worst = max(worst, near(observed, y @ y.conj().T))
    near(completeness, np.eye(3))
    induced = [matrix_of_purification(tau, iso @ s) for s in supports]
    ranks = [int(np.linalg.matrix_rank(y)) for y in induced]
    assert ranks == [1, 2]
    print(
        f"allocation support_commutator={noncommuting:.6g}"
        f" residual_min={minimum:.6g} post_channel_error={worst:.2g}"
        f" environment_ranks={ranks}"
    )

    # Noncommuting environment, physical alignment and ordered shift.
    y0 = induced[1]
    ys = [y0] + [matrix_of_purification(z, iso @ supports[1]) for z in locals_]
    ds = [y.conj().T @ y for y in ys]
    vs = [y @ power(d, -0.5) for y, d in zip(ys, ds, strict=True)]
    comm = np.linalg.norm(ds[1] @ ds[2] - ds[2] @ ds[1])
    assert comm > 1e-5
    v0 = vs[0]
    shifts = []
    wrong_shifts = []
    omega = 7.25

    def exp_i(a, value):
        return hermitian_function(a, lambda x: np.exp(1j * value * x))

    logs = [hermitian_function(d, lambda x: np.log(x) / 2) for d in ds]
    for y, d, v, log in zip(ys, ds, vs, logs, strict=True):
        h = v @ v0.conj().T + (np.eye(4) - v @ v.conj().T) @ (
            np.eye(4) - v0 @ v0.conj().T
        )
        u = h @ power(h.conj().T @ h, -0.5)
        near(u @ v0, v)
        near(u.conj().T @ y, v0 @ power(d, 0.5))
        ordered = exp_i(log, -omega) @ exp_i(logs[0], omega)
        near(
            copies(ordered, N),
            copies(exp_i(log, -omega), N) @ copies(exp_i(logs[0], omega), N),
        )
        shifts.append(ordered)
        wrong_shifts.append(np.linalg.norm(ordered - exp_i(log - logs[0], -omega)))
    assert max(wrong_shifts) > 1e-3
    for i in range(3):
        for j in range(3):
            # Each matrix block of the conjugated, data-independent label gate.
            near(
                shifts[i] @ shifts[j].conj().T,
                exp_i(logs[i], -omega) @ exp_i(logs[j], omega),
            )
    print(
        f"alignment environment_commutator={comm:.6g}"
        f" exponent_of_difference_error={max(wrong_shifts):.6g}"
    )


def qutrit():
    for t in range(5):
        d = 2**t
        target = pure(np.ones(d) / sqrt(d))
        near(trace_norm(target - np.eye(d) / d), 2 * (1 - 1 / d))

    def error(M, b):
        weights = [comb(M, k) * 2**k for k in range(M + 1)]
        return Fraction(2, 9**M) * sum(
            weights[k] * weights[degree] * (1 - Fraction(1, 2 ** (degree - k - b)))
            for k in range(M + 1)
            for degree in range(k + b + 1, M + 1)
        )

    assert error(1, 0) == Fraction(2, 9)
    for M in (2, 4, 8, 32):
        all_errors = [error(M, b) for b in range(M + 1)]
        assert all_errors[-1] == 0
        assert all(a > b for a, b in zip(all_errors, all_errors[1:]))
        print(f"qutrit M={M} full_error b=0,1,2: {all_errors[:3]}")


if __name__ == "__main__":
    phase = np.exp(0.73j)
    basis = np.array([[0.6, -0.8 * phase.conjugate()], [0.8 * phase, 0.6]])
    ordinary = basis @ np.diag([0.77, 0.23]) @ basis.conj().T
    ill = basis @ np.diag([1 - 2**-12, 2**-12]) @ basis.conj().T
    routing(ordinary, 3, 3)
    routing(ill, 2, 4)
    routing(np.eye(2) / 2, 2, 2)
    marginal(ordinary, 6, 2)
    marginal(ill, 6, 2)
    high_orders(1024, 32)
    classical_control(4096, 512, 22)
    routing_after_transmission(ordinary)
    allocation_and_alignment(ordinary)
    qutrit()
