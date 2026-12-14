"""Direct two-copy check with both adaptive and noncommuting Bob effects."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, log

if not __debug__:
    raise SystemExit(
        "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
    )

import os

os.environ.update(
    OPENBLAS_NUM_THREADS="1",
    VECLIB_MAXIMUM_THREADS="1",
    OMP_NUM_THREADS="1",
    MKL_NUM_THREADS="1",
)

import numpy as np  # noqa: E402


def rational_checks():
    # Positive atanh series with a geometric tail bound, all arithmetic rational.
    def log_interval(x):
        t = (x - 1) / (x + 1)
        assert 0 < t < 1
        lo = 2 * sum(t ** (2 * k + 1) / (2 * k + 1) for k in range(90))
        return lo, lo + 2 * t**181 / (181 * (1 - t * t))

    l2, l5, l6, l25 = [log_interval(x) for x in (Q(2), Q(5), Q(6), Q(5, 2))]
    k = [l6[i] + Q(7, 1000) + 16 * l25[i] for i in (0, 1)]
    gap = 18 * Q("1.319218") * l2[0] - k[1]
    arg = 2 * (k[0] - l5[1]) - 16
    assert arg > 0
    excess = 1 / (2 * sum(arg**j / factorial(j) for j in range(65)))
    assert excess < Q("0.00000057") < Q("0.00000909") < gap
    print(
        "Rational bounds passed. Gap lower, excess upper, bit cap upper (display rounded)",
        float(gap),
        float(excess),
        float((k[1] + excess) / (18 * l2[0])),
    )


def unitary(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return np.linalg.qr(a)[0]


def modes():
    # Two complex pair rotations, one singleton and a fresh partition at every node.
    ix = rng.permutation(5)
    u = np.eye(5, dtype=complex)
    sign = np.ones(5)
    for i in (0, 2):
        pair = ix[i : i + 2]
        u[np.ix_(pair, pair)] = unitary(2)
        sign[pair[0]] = -1
    return u, sign[:, None] * u


def tree():
    first, efirst = modes()
    nxt = [modes() for _ in range(5)]
    basis = np.column_stack(
        [np.kron(first[:, x], nxt[x][0][:, y]) for x, y in product(range(5), repeat=2)]
    )
    assert np.allclose(basis.conj().T @ basis, np.eye(25))
    return basis, efirst, [pair[1] for pair in nxt]


def two_successes(v):
    # Computational-basis qubit loss enumeration, independent of T or entropy identities.
    edges = list(combinations(range(5), 2))
    state = np.zeros((100, 25, 25), complex)
    a = np.diag([1, np.sqrt(v)])
    d = np.array([[0, np.sqrt(1 - v)], [0, 0]])
    for row, inputs in enumerate(product(edges, repeat=2)):
        for losses in product(range(5), repeat=2):
            amp = 0.1
            survivors = []
            for sites, lost in zip(inputs, losses):
                rest = set(sites) - {lost}
                if len(rest) != 1:
                    amp = 0
                    break
                b = rest.pop()
                survivors.append(b)
                for i in range(5):
                    amp *= (d if i == lost else a)[int(i == b), int(i in sites)]
            if amp:
                state[
                    row, 5 * survivors[0] + survivors[1], 5 * losses[0] + losses[1]
                ] += amp
    assert np.isclose(np.linalg.norm(state) ** 2, (2 * v * (1 - v)) ** 2)
    return state / np.linalg.norm(state), edges


def H(p):
    p = np.asarray(p)
    assert p.min() >= -1.0e-10
    p = p[p > 1.0e-13]
    return -p @ np.log(p)


def S(rho):
    return H(np.linalg.eigvalsh(rho))


def norm2(mat):
    return np.vdot(mat, mat).real


def leaf(f, g):
    filtered = np.einsum("ak,bi,kie->abe", f, g, state, optimize=True)
    p = norm2(filtered)
    assert p > 1.0e-13
    vec = filtered / np.sqrt(p)
    entropies = []
    for i in range(3):
        a = np.moveaxis(vec, i, 0).reshape(vec.shape[i], -1)
        entropies.append(S(a @ a.conj().T))
    sa, sb, se = entropies
    return p, sa - se, sb - se, vec, sb, se


def verify_leaf(f, g, spec, basis_tree):
    p, r, delta, vec, sb, se = leaf(f, g)
    s = log(norm2(f) * norm2(g) / (20**2 * p))
    basis, e0, e1 = basis_tree
    assert np.allclose(g.conj().T @ g, (basis * spec) @ basis.conj().T)
    projected = np.einsum("bz,abe->zae", basis.conj(), vec, optimize=True)
    envs = projected.transpose(0, 2, 1) @ projected.conj()
    probs = np.trace(envs, axis1=1, axis2=2).real
    assert np.isclose(probs.sum(), 1)
    assert np.isclose(S(envs.sum(axis=0)), se)
    sha = f @ f.conj().T / norm2(f)
    j = se
    q = spec / spec.sum()
    for z, prob in enumerate(probs):
        if prob < 1.0e-13:
            continue
        j -= prob * S(envs[z] / prob)
        h = prob * np.exp(-s) / q[z]
        assert h <= 1 + tol
        reduced_a = projected[z] @ projected[z].conj().T / prob
        assert np.linalg.eigvalsh(sha - h * reduced_a).min() >= -tol
        x, y = divmod(z, 5)
        em = np.kron(e0, e1[x])
        diagonal = np.diag(em.conj().T @ envs[z] @ em).real.reshape(5, 5)
        assert max(abs(diagonal[x, :]).max(), abs(diagonal[:, y]).max()) < tol
    assert r + j <= min(sb, s) + tol
    assert abs(sb - se - delta) < tol
    a = 18 * r - delta - 16 * s
    b = H(probs) + se - 18 * j
    assert a <= b + tol and b <= 2 * C + tol
    # Check the classical two-stage expansion for the dephased environmental registers.
    measure_first = np.kron(e0, np.eye(5))
    blocks = measure_first.conj().T @ envs @ measure_first
    blocks = blocks.reshape(5, 5, 5, 5, 5, 5)  # X,U,Y,R,Y',R'
    blocks = np.einsum("xuyiyj->xuyij", blocks)
    p_xuy = np.trace(blocks, axis1=3, axis2=4).real
    p_xy = p_xuy.sum(axis=1)
    hx, hy, hxy = H(p_xy.sum(axis=1)), H(p_xy.sum(axis=0)), H(p_xy)
    score1 = hx + hy - 18 * (hx + hy - hxy)
    assert score1 <= C + tol
    score2 = 0
    for x, y in product(range(5), repeat=2):
        w = p_xy[x, y]
        if w < 1.0e-13:
            continue
        weights = p_xuy[x, :, y] / w
        mr = blocks[x, :, y].sum(axis=0) / w
        mutual = S(mr) - sum(
            weights[u] * S(blocks[x, u, y] / (w * weights[u]))
            for u in range(5)
            if w * weights[u] > 1.0e-13
        )
        node = H(weights) + S(mr) - 18 * mutual
        assert node <= C + tol
        score2 += w * node
    assert b <= score1 + score2 + tol
    return p, r, delta, s, 2 * C - a


def protocol():
    qa = unitary(100)
    vals = rng.uniform(0.1, 0.9, size=100)
    initial = [np.sqrt(t)[:, None] * qa for t in (vals, 1 - vals)]
    assert np.allclose(sum(f.conj().T @ f for f in initial), np.eye(100))
    total_w = total_p = total_s = total_tau = mean = pre = credited_delta = 0.0
    minimum_comm = np.inf
    count = 0
    for first in initial:
        effects = []
        for _ in range(2):
            t = tree()
            u = t[0]
            vals = rng.uniform(0.001, 0.999, size=25)
            for d in (vals / 2, (1 - vals) / 2):
                g = (u * np.sqrt(d)) @ u.conj().T
                effects.append((g, d, t))
        ef = [g.conj().T @ g for g, _, _ in effects]
        assert np.allclose(sum(ef), np.eye(25))
        comm = np.linalg.norm(ef[0] @ ef[2] - ef[2] @ ef[0])
        assert comm > 0.001
        minimum_comm = min(minimum_comm, comm)
        for g, d, t in effects:
            w, _, delta, *_ = leaf(first, g)
            pre += w * delta
            total_w += w
            vals = rng.uniform(0.15, 0.8, size=100)
            rest = 1 - vals
            rejected = np.zeros(100)
            rejected[-10:] = rest[-10:]
            retained = [vals, rest - rejected]
            uf = unitary(100) @ first
            response = [np.sqrt(x)[:, None] * uf for x in (*retained, rejected)]
            assert np.allclose(
                sum(f.conj().T @ f for f in response), first.conj().T @ first
            )
            value = credited_probability = 0
            for f in response[:2]:
                p, r, _, _, _ = verify_leaf(f, g, d, t)
                assert r > 0
                count += 1
                value += p * r
                credited_probability += p
            agg = np.sqrt(sum(retained))[:, None] * uf
            p, r, delta_plus, s, _ = verify_leaf(agg, g, d, t)
            count += 1
            assert np.isclose(p, credited_probability)
            assert value <= p * r + tol
            pr, _, delta_minus, *_ = leaf(response[2], g)
            assert np.isclose(w, p + pr)
            assert (
                p * delta_plus + pr * delta_minus
                <= w * (delta + H([p / w, pr / w])) + tol
            )
            total_p += p
            total_s += p * s
            total_tau += norm2(agg) * norm2(g)
            credited_delta += p * delta_plus
            mean += value
    m = total_p
    eps = 1 - m
    assert np.isclose(total_w, 1) and 0 < m < 1
    assert pre <= tol and credited_delta <= eps * 2 * log(5) + H([m, eps]) + tol
    assert total_tau <= 50**2 + tol
    assert total_s <= m * log(2.5**2 / m) + tol
    assert 18 * mean <= m * 2 * C + 16 * total_s + credited_delta + tol
    assert mean / log(2) < 2 * 1.319218
    print(
        "Adaptive protocol tests, minimum commutator, m, pre-delta, total mean bits",
        count,
        minimum_comm,
        m,
        pre,
        mean / log(2),
    )


def near_tight():
    # Cross edges of a 2+3 cut, and Bob accepts opposite sides on the two axes.
    good = np.array([i < 2 <= j for i, j in edges], dtype=float)
    f = np.diag(np.kron(good, good))
    mask = np.array([1.0, 1.0, 0.0, 0.0, 0.0])
    d = np.kron(mask, 1 - mask)
    identity = np.eye(5)
    p, r, delta, s, gap = verify_leaf(
        f, np.diag(d), d, (np.eye(25), identity, [identity] * 5)
    )
    assert abs(r - log(6)) < tol and abs(s - log(6)) < tol and abs(delta) < tol
    assert abs(gap - 0.014) < tol
    print("Cut leaf p, r in bits, inequality slack in nats", p, r / log(2), gap)


rng = np.random.default_rng(5130927)
tol = 1.0e-9
C = log(6) + 0.007
state, edges = two_successes(0.43)
rational_checks()
near_tight()
protocol()
