"""Original-basis check of the balanced change, integer tests and bank charges."""

from collections import Counter
from itertools import combinations, product
from math import comb, exp, log, log2, prod, sqrt

import numpy as np


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

TOL = 3e-10


def adj(a):
    return a.conj().T


def close(x, y, tol=TOL):
    err = np.max(np.abs(x - y))
    assert err < tol, err


def sets(n, k):
    return list(map(frozenset, combinations(range(n), k)))


def removal(t, x, opposite):
    y = opposite[x]
    return t - {y if y in t else x}


def tag(t, groups):
    return tuple(
        (len(set(g) & t), int(len(g) == 2 and g[1] in t and g[0] not in t))
        for g in groups
    )


def subtract(u, v):
    return tuple(((j - k) % 4, (a - b) % 2) for (j, a), (k, b) in zip(u, v))


def unitary(n, k, groups, phase, alice):
    """Rows are output labels. Include arbitrary site phases before Hadamard."""
    words = sets(n, k)
    out = np.zeros((len(words), len(words)), dtype=complex)
    for i, t in enumerate(words):
        for j, s in enumerate(words):
            z = prod(phase[h] for h in s)
            if alice:
                z = z.conjugate()
            for g in groups:
                x, y = t.intersection(g), s.intersection(g)
                if len(x) != len(y):
                    z = 0
                    break
                if len(g) == 2 and len(x) == 1:
                    z /= sqrt(2)
                    if g[1] in x:
                        z *= (1j if alice else -1j) * (-1 if g[1] in y else 1)
            out[i, j] = z
    close(out @ adj(out), np.eye(len(words)))
    return out


def original(n, k):
    e = {x: j for j, x in enumerate(sets(n, k - 1))}
    vec = np.zeros((comb(n, k), n, len(e)))
    for a, s in enumerate(sets(n, k)):
        for x in s:
            vec[a, x, e[s - {x}]] = 1
    assert vec.sum() == k * comb(n, k)
    return vec


def transform(n, k, order, pairs, rng):
    groups = [order[2 * j : 2 * j + 2] for j in range(pairs)]
    groups += [(i,) for i in order[2 * pairs :]]
    op = {x: g[-1 - j] for g in groups for j, x in enumerate(g)}
    phase = np.exp(1j * rng.uniform(-np.pi, np.pi, n))
    a = unitary(n, k, groups, phase, True)
    b = unitary(n, 1, groups, phase, False)
    e = unitary(n, k - 1, groups, phase, False)
    transformed = np.einsum("iI,jJ,kK,IJK->ijk", a, b, e, original(n, k), optimize=True)
    ref = np.zeros_like(transformed)
    losses = sets(n, k - 1)
    tags = {tag(t, groups): i for i, t in enumerate(losses)}
    assert len(tags) == len(losses)
    misses = np.zeros((comb(n, k), n))
    for i, t in enumerate(sets(n, k)):
        for x in range(n):
            r = subtract(tag(t, groups), tag({x}, groups))
            if x in t:
                j = losses.index(removal(t, x, op))
                assert tags[r] == j
                ref[i, x, j] = 1
            else:
                assert r not in tags
            misses[i, x] = 1 - ((x in t) + (op[x] in t)) / 2
    close(transformed, ref)
    close(ref.sum((0, 1)), n - k + 1)
    raw = 1 - original(n, k).sum(2)
    for x in range(n):
        # Only the receiver mode is fixed. Keep Alice's full matrix.
        m = a @ np.diag(raw @ abs(b[x]) ** 2) @ adj(a)
        close(m, np.diag(misses[:, x]))
    return a, b, ref.real, misses, op


def prices(n, k, basis, w, m):
    # v lists the allowed (word, mode, loss) histories in mode coordinates.
    a, b, v, miss, op = basis
    slope = log(1 + 1 / m)
    q = v.sum(2) @ w
    d = q + miss @ w
    out = np.zeros(v.shape[-1])
    repaired = out.copy()
    high = int(np.argmax(w))
    shift = m == 1 and w[high] >= 0.85 and high != op[high]
    for j, t in enumerate(sets(n, k)):
        if q[j] == 0:
            continue
        total = 0
        for x in t:
            (ii,) = np.flatnonzero(v[j, x])
            toll = d[j] / q[j]
            out[ii] += w[x] / q[j] * exp(-slope * toll)
            if shift and high in t and op[high] not in t:
                toll += 0.3 if x != high else -0.3 * (q[j] - w[high]) / w[high]
            repaired[ii] += w[x] / q[j] * exp(-slope * toll)
            total += toll * w[x]
        close(total, d[j])
    assert max(repaired) <= m * exp(-m * slope) + TOL
    # Assemble the spectral comparator directly in the physical basis.
    J = np.einsum("ij,ajk->ika", np.sqrt(w)[:, None] * b, original(n, k))
    J = J.reshape(-1, len(q))
    K = adj(J) @ J
    D = K + np.eye(len(q)) - np.diag(K.diagonal())
    close(a.conj() @ D @ a.T, np.diag(d))
    R = np.linalg.inv(np.linalg.cholesky(D))
    H = J @ adj(R)
    lam, u = np.linalg.eigh(adj(H) @ H)
    active = lam > 1e-12
    lam = lam[active]
    X = H @ (u[:, active] * np.sqrt(np.exp(-slope / lam) / lam))
    Z = X.reshape(n, -1, len(lam))
    loss = np.einsum("ijk,ilk->jl", Z, Z.conj())
    close(np.linalg.eigvalsh(loss), np.sort(out))
    return max(out), max(repaired)


def combine(arrays):
    result = np.array(1)
    for a in arrays:
        result = np.kron(result, a)
    return result


def entropy(weights):
    w = weights.ravel()
    return -sum(x * log(x) for x in w if x > 1e-14)


def info(A, B, psi):
    t = np.einsum("ia,jb,abe->ije", A, B, psi, optimize=True)
    p = np.vdot(t, t).real

    def h(r):
        m = r.reshape(r.shape[0], -1)
        return entropy(np.linalg.eigvalsh(m @ adj(m) / p))

    return p, h(t) - h(t.transpose(2, 0, 1))


def mismatch(axes, i, A, B):
    n, k = axes[i]
    empty = 1 - original(n, k).sum(2)
    # Keep the other inputs coherent while replacing just signal i.
    total = 0
    for u, x in zip(*np.nonzero(empty)):
        dummy = np.zeros((len(empty), n, 1))
        dummy[u, x] = 1
        v = combine([dummy if j == i else original(*t) for j, t in enumerate(axes)])
        out = np.einsum("ia,jb,abe->ije", A, B, v, optimize=True)
        total += np.vdot(out, out).real
    return total


def bank(rng):
    axes = [(4, 2), (3, 2), (3, 2)]
    factors = [original(*t) for t in axes]
    M = [int(x.sum()) for x in factors]
    norm = prod(M)
    psi = combine(factors)
    assert psi.shape == (54, 36, 36)
    # Alice acts jointly on 0 and 1. Bob's only joint table acts on 1 and 2.
    z = rng.normal(size=(18, 18)) + 1j * rng.normal(size=(18, 18))
    U = np.linalg.qr(z)[0]
    t = np.linspace(0.001, 0.999, 18)
    r = np.array([1e-10, 0.1, 0.6, 1])
    h = np.array([0, 0.3, 1, 0.8, 0.2, 0.6, 0.99, 0.1, 0.01])
    total = 0
    P = np.zeros(3)
    wrong = np.zeros(3)
    pay = score = dev = 0
    alice_total = np.zeros((54, 54), dtype=complex)
    for f in range(2):
        A = np.kron((U * np.sqrt(t if f else 1 - t)) @ adj(U), np.eye(3))
        alice_total += adj(A) @ A
        # Choose different pairs and complex phases after Alice's report.
        rules = [
            transform(n, k, list(np.roll(np.arange(n), f)), 1, rng) for n, k in axes
        ]
        ua, ub, law, miss, _ = zip(*rules)
        B0 = combine(ub)
        alpha = A @ adj(combine(ua))
        alpha = np.sum(abs(alpha) ** 2, axis=0)
        bb = np.zeros((36, 36), dtype=complex)
        for g, j in product(range(2), repeat=2):
            beta = np.kron(r if g else 1 - r, h if j else 1 - h)
            B = np.sqrt(beta)[:, None] * B0
            bb += adj(B) @ B
            p, y = info(A, B, psi)
            q = combine(law) * alpha[:, None, None] * beta[None, :, None]
            close(p, q.sum())
            upper = entropy(q.sum((1, 2)) / p) - entropy(q.sum((0, 1)) / p)
            assert y <= upper + TOL
            credit = 0
            for i, (n, k) in enumerate(axes):
                table = [axis_law.sum(2) for axis_law in law]
                table[i] = miss[i]
                mass = alpha @ combine(table) @ beta
                actual = mismatch(axes, i, A, B)
                close(actual, mass)
                table[i] = 1 - law[i].sum(2)
                alt = alpha @ combine(table) @ beta
                dev = max(dev, abs(alt - actual) / norm)
                P[i] += mass / norm
                wrong[i] += alt / norm
                m = n // k
                slope = log(1 + 1 / m)
                credit += p * (log(m) - (m - 1) * slope) + mass * slope
            assert p * max(0, upper) <= credit + TOL
            total += p / norm
            score += p * max(0, y) / norm
            pay += credit / norm
        close(bb, np.eye(36))
    close(alice_total, np.eye(54))
    close(total, 1)
    close(P, np.array([1.0, 0.5, 0.5]))
    close(wrong, P)  # Aggregate agreement conceals a path error.
    close(pay, 2 * log(2))
    assert dev > 1e-4
    print("Eight physical paths, three cuts. Paid and scored nats", pay, score)
    print("Largest wrong-mismatch error on a leaf", dev, "wrong totals", wrong)


def cycle():
    # Two parallel edges. Earlier loss is fixed. Open the second incidence.
    # Both labs favor equal labels, with tiny positive off-diagonal weight.
    n = 4
    eps = 1e-7
    choices = sets(n, 2)
    table = np.zeros((len(choices), n))
    for x, s, y in product(range(1, n), range(len(choices)), range(n)):
        t = frozenset([0, x])
        table[s, y] += (1 if t == choices[s] else eps) * (1 if x == y else eps)
    P = table / table.sum(1, keepdims=True)
    tv = max(0.5 * sum(abs(x - y)) for x, y in product(P, repeat=2))
    assert tv > 0.99999
    print("Parallel edges, conditional diameter", tv)


def main():
    rng = np.random.default_rng(377)
    count = 0
    for n, k in [(2, 1), (3, 2), (4, 2), (5, 4), (6, 2), (7, 2), (8, 3), (8, 8)]:
        for p in sorted({0, 1, n // 2}):
            basis = transform(n, k, list(range(n)), p, rng)
            for w in (
                np.ones(n),
                np.arange(n),
                rng.uniform(0, 1, n) ** 5,
                np.array([0.975] + [0, 0.025] + [0] * (n - 3))
                if n >= 3
                else np.array([1.0, 0.0]),
            ):
                for m in sorted({1, 2, 3, 7, n // k}):
                    prices(n, k, basis, w / sum(w), m)
                    count += 1
    raw, corrected = prices(
        3, 2, transform(3, 2, [0, 1, 2], 1, rng), np.array([0.975, 0, 0.025]), 1
    )
    assert raw > 0.5 and corrected <= 0.5
    assert count == 352
    print(
        "Physical spectral comparisons",
        count,
        "first failure and repair",
        raw,
        corrected,
    )
    cnt = Counter(
        sum((x < 4) == (y < 4) for x, y in product(s, t))
        for s, t in product(sets(8, 3), repeat=2)
    )
    assert cnt == {0: 32, 3: 384, 4: 1152, 5: 1152, 6: 384, 9: 32}
    # Count each sign using just the numbers of plus modes in the two triples.
    for sign in (1, -1):
        grouped = Counter()
        for i, j in product(range(4), repeat=2):
            hits = i * j + (3 - i) * (3 - j)
            copies = prod(comb(4, h) * comb(4, 3 - h) for h in (i, j))
            grouped[hits if sign == 1 else 9 - hits] += copies
        assert grouped == cnt
    assert sum(h * v for h, v in cnt.items()) == 14112
    assert 32**14112 < 3 ** (16 * 14112 // 9) * prod(
        h ** (h * v) for h, v in cnt.items()
    )
    print(
        "Controlled swap, bits",
        5 - sum(h * v * log2(h) for h, v in cnt.items() if h) / 14112,
    )
    bank(rng)
    cycle()


if __name__ == "__main__":
    main()
