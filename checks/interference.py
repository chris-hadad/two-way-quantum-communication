"""Test the two interference terms on the actual path matrices."""
import os
from itertools import combinations, product
from math import exp, log, log1p, sqrt

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np  # noqa: E402 - set numerical thread limits before importing NumPy

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

triples = list(combinations(range(8), 3))
cells = list(product(range(8), repeat=2))
N = (3 * len(triples)) ** 2
LN2 = log(2)
KAPPA = 36 * 35 / exp(1) + 9 * 35 * exp(1) / 2
assert N == 28224
print("Original incidence count", N)


def f(values):
    positives = values[values > 0]
    return float(positives @ np.log(positives))


def matrix_f(matrix, tol):
    vals = np.linalg.eigvalsh(matrix)
    assert vals.min(initial=0) >= -tol
    return f(vals)


def slope(x, y):
    high, low = max(x, y), min(x, y)
    ratio = low / high
    if ratio == 0:
        return log(high)
    if ratio == 1:
        return log(high) + 1
    return log(high) - ratio * log(ratio) / (1 - ratio)


def path(label, words, hits, A, B, verbose=True):
    """Missing columns in the 3136- and 64-column maps are exactly zero."""
    assert len(set(words)) == len(words) == A.shape[1]
    assert len(set(hits)) == len(hits) == B.shape[1]
    assert all(u in triples and v in triples for u, v in words)
    assert all(x in cells for x in hits)
    GA, GB = A.conj().T @ A, B.conj().T @ B
    assert max(np.linalg.eigvalsh(GA)[-1], np.linalg.eigvalsh(GB)[-1]) < 1 + 1e-11
    alpha, beta = np.diag(GA).real, np.diag(GB).real
    index = {x: i for i, x in enumerate(hits)}
    loss_index, by_word, by_loss = {}, [[] for _ in words], []
    for i, (u, v) in enumerate(words):
        for x in product(u, v):
            if x not in index or alpha[i] == 0 or beta[index[x]] == 0:
                continue
            j = index[x]
            e = (tuple(z for z in u if z != x[0]), tuple(z for z in v if z != x[1]))
            if e not in loss_index:
                loss_index[e] = len(by_loss)
                by_loss.append([])
            k = loss_index[e]
            by_word[i].append((j, k))
            by_loss[k].append((i, j))

    # Build amplitudes from the original two triples and chosen survivors.
    # No Gram factorization is used to calculate the true path credit.
    psi = np.zeros((A.shape[0], B.shape[0], len(by_loss)), complex)
    p, q = np.zeros(len(words)), np.zeros(len(by_loss))
    d, d_row = np.zeros_like(q), np.zeros_like(q)
    max_hit_dev = 0
    for i, inc in enumerate(by_word):
        if not inc:
            continue
        js, ks = map(list, zip(*inc))
        assert len(set(ks)) == len(ks)
        H = GB[np.ix_(js, js)]
        G = H / np.sqrt(beta[js])[:, None] / np.sqrt(beta[js])[None, :]
        lam = max(1., float(np.linalg.eigvalsh(G)[-1]))
        max_hit_dev = max(max_hit_dev, float(np.max(abs(G - np.eye(len(js))))))
        d_row[ks] += (alpha[i] / N) * abs(H).sum(axis=1)
        for j, k in inc:
            psi[:, :, k] += np.outer(A[:, i], B[:, j]) / sqrt(N)
            w = alpha[i] * beta[j] / N
            assert w > 0
            p[i] += w
            q[k] += w
            d[k] += w * lam

    flat_A = psi.reshape(A.shape[0], B.shape[0] * len(by_loss))
    flat_E = psi.reshape(A.shape[0] * B.shape[0], len(by_loss)).T
    rho_A, rho_E = flat_A @ flat_A.conj().T, flat_E @ flat_E.conj().T
    t_e = rho_E.diagonal().real
    t, M = float(t_e.sum()), float(p.sum())
    tol = 2e-10 * max(t, M, 1e-290)
    assert abs(rho_A.trace().real - t) < tol and abs(q.sum() - M) < tol
    true = matrix_f(rho_E, tol) - matrix_f(rho_A, tol)
    ref = f(q) - f(p)
    off_E = float(np.linalg.norm(rho_E - np.diag(t_e)))
    # Independently compute charges and diagonals from the two local Grams.
    delta, eps, C, abs_C, imag, max_c = np.zeros_like(q), 0., 0., 0., 0., 0.
    for k, group in enumerate(by_loss):
        assert len(group) <= 36
        for i, j in group:
            for h, g in group:
                if i == h:
                    continue
                z = GA[i, h] * GB[j, g] / N
                c = float(z.real)
                delta[k] += c
                eps += abs(c)
                max_c = max(max_c, abs(c))
                imag = max(imag, abs(z.imag))
                correction = c * (log(q[k]) - slope(p[i], p[h]))
                C += correction
                abs_C += abs(correction)
    assert np.max(abs(t_e - q - delta), initial=0) < tol
    L = float(t_e @ np.log(d / q))
    L_row = float(t_e @ np.log(d_row / q))
    eta = max(0., float((d_row - q).sum()))
    soft_L = t * log1p(36 * eta / t) if t else 0.
    soft_C = eps * log(KAPPA * M / eps) if eps else 0.
    assert L_row <= soft_L + tol
    assert eps <= 35 * M + tol and abs_C <= soft_C + tol
    assert true <= ref + min(L, L_row) + C + tol
    assert max(0., true) <= max(0., ref) + soft_L + soft_C + tol
    if verbose:
        print(f"{label} support={sum(map(len, by_word))} losses={len(q)}"
              f" M={M:.12g} t={t:.12g} true_bits={true/LN2:.12g}"
              f" ref_bits={ref/LN2:.12g} L_bits={L/LN2:.12g} C_bits={C/LN2:.12g}"
              f" eps={eps:.5g} max_imag={imag:.5g} off_E={off_E:.5g}"
              f" hit_dev={max_hit_dev:.5g}")
    return dict(t=t, M=M, true=true, ref=ref, L=L, C=C, eps=eps,
                imag=imag, off_E=off_E, max_c=max_c, hit_dev=max_hit_dev)


def phase_test(perturb=False):
    u = [s for s in combinations(range(7), 3) if sum(i < 3 for i in s) <= 1]
    v = list(combinations(range(5), 3))
    words = list(product(u, v))
    hits = list(product(range(7), range(5)))
    HA, HB = np.eye(len(words), dtype=complex), np.eye(len(hits), dtype=complex)
    angles = (.17, .31, .57)
    cycle = [(0, 1), (1, 2), (2, 0)]
    for (i, j), theta in zip(cycle, angles):
        a, b = hits.index((i, 0)), hits.index((j, 0))
        HB[a, b] = .25 * np.exp(1j * theta)
        HB[b, a] = HB[a, b].conjugate()
        for pair, t2 in product(combinations(range(3, 7), 2), v):
            c = words.index(((i, *pair), t2))
            d = words.index(((j, *pair), t2))
            HA[c, d] = .27j * np.exp(-1j * (theta + (.08 if perturb else 0)))
            HA[d, c] = HA[c, d].conjugate()
    if perturb:
        a, b = hits.index((0, 0)), hits.index((3, 0))
        HB[a, b], HB[b, a] = .035 + .017j, .035 - .017j
    loop = np.prod([HB[hits.index((i, 0)), hits.index((j, 0))] for i, j in cycle])
    assert abs(loop.imag) > .01  # Column rephasing cannot make this Gram real.
    A, B = [np.linalg.cholesky(H / 2).conj().T for H in (HA, HB)]
    if perturb:
        A[:, -1] *= 1e-70
        B[:, -1] *= 1e-60
    out = path("perturbed" if perturb else "phase-cycle", words, hits, A, B)
    assert out["true"] > 0 and out["off_E"] > 1e-6 and out["imag"] > 1e-8
    if perturb:
        assert out["eps"] > 0 and out["L"] > 0 and out["t"] > out["M"]
    else:
        assert out["hit_dev"] < 1e-12 and out["eps"] < 1e-14
        assert out["true"] < out["ref"]


def fourier_test():
    u = (0, 1, 2)
    words = [(u, v) for v in triples]
    omega = np.exp(2j * np.pi / 8)
    total, effect = 0, np.zeros((64, 64), complex)
    for h in range(8):
        B = np.column_stack([omega ** (h * i) * np.eye(8)[:, j] / sqrt(8)
                             for i, j in cells])
        effect += B.conj().T @ B
        result = path("Fourier", words, cells, np.eye(len(words)), B, h == 1)
        assert result["eps"] == 0 and result["ref"] < 0
        assert abs(result["true"] - result["ref"] - result["L"]) < 1e-12
        total += 56 * result["true"] / LN2
    assert np.linalg.norm(effect - np.eye(64)) < 1e-12
    assert abs(total - 1) < 1e-12
    print(f"Fourier total credit in bits={total:.12g} replacement=0")


def aligned_test():
    active = list(product(range(2, 5), repeat=2))
    hits = active + list(product(range(5, 8), repeat=2))
    words = [((0, 1, i), (0, 1, j)) for i, j in active] + [((5, 6, 7),)*2]
    z = np.exp(.37j * np.arange(9)) / 3
    P = {1: np.outer(z, z.conj())}
    P[8] = np.eye(9) - P[1]
    A, B = {}, {}
    for k in (1, 8):
        A[k] = np.zeros((10, 10), complex)
        B[k] = np.zeros((18, 18), complex)
        A[k][:9, :9] = P[k]
        B[k][:9, :9] = P[k].conj()
        A[k][9, 9] = sqrt(k/9)
        B[k][9:, 9:] = sqrt(k/9) * np.eye(9)
    for family, size in [(A, 10), (B, 18)]:
        effect = sum(T.conj().T @ T for T in family.values())
        assert np.linalg.norm(effect - np.eye(size)) < 1e-12
    credit = 0
    for i, j in product((1, 8), repeat=2):
        out = path(f"aligned-{i}-{j}", words, hits, A[i], B[j])
        assert out["eps"] > 0 and out["hit_dev"] < 1e-12
        assert abs(out["ref"]) < 1e-15
        assert (out["true"] > 0) == (i == j == 8)
        credit += max(out["true"], 0) / LN2
    assert 8**9 > 9**8
    exact = (8*log(8) - 64/9*log(9)) / (N*LN2)
    assert abs(credit - exact) < 1e-15
    print(f"Cross-only total credit in bits={credit:.14g} replacement=0")
    row = np.array([[1, 1j]]) / sqrt(2)
    cancel = path("cancel", words[:2], hits[:2], row, row)
    assert cancel["t"] == 0 and abs(cancel["M"] - .5/N) < 1e-15


def stress():
    rng = np.random.default_rng(29173)
    words = list(product(combinations(range(5), 3), repeat=2))
    hits = list(product(range(5), repeat=2))
    for run in range(16):
        def contraction(rows, cols):
            Z = rng.normal(size=(rows, cols)) + 1j*rng.normal(size=(rows, cols))
            if run % 2:
                Z *= 10 ** rng.uniform(-10, 0, size=cols)
            return Z / (1.01 * np.linalg.norm(Z, ord=2))

        path("random", words, hits, contraction(7, len(words)),
             contraction(5, len(hits)), run == 0)
    empty = path("empty", words[:1], [(7, 7)], np.eye(1), np.eye(1))
    assert empty["M"] == empty["t"] == 0
    print("16 random complex rank-deficient cases and empty support passed")


phase_test()
phase_test(True)
fourier_test()
aligned_test()
stress()

print("Interference checks passed.")
