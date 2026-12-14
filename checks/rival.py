"""Original Kraus and comparison checks for the announced signed swap."""

import os
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, log, log2, sqrt

for key in ("OPENBLAS", "OMP", "MKL", "NUMEXPR", "BLIS"):
    os.environ[f"{key}_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import numpy as np  # noqa: E402

if not __debug__:
    raise RuntimeError("Enable assertions.")

sites = tuple(range(8))
triples = list(combinations(sites, 3))
losses = list(combinations(sites, 2))
sign = (-1) ** np.arange(8)
mixed = np.abs(sign[np.array(triples)].sum(axis=1)) == 1
assert sum(mixed) == 48
worst = 0.0


def close(a, b):
    global worst
    err = float(np.max(np.abs(a - b)))
    assert err < 1e-10, err
    worst = max(worst, err)


# First reconstruct the physical amplitudes, with orthogonal loss labels.
v = 0.37
V = np.zeros((448, 28), dtype=np.int64)
counts = np.zeros(4)
for t, word in enumerate(triples):
    for k in range(4):
        for survivors in combinations(word, k):
            amp = sqrt(v) ** k * sqrt(1 - v) ** (3 - k) / sqrt(56)
            counts[k] += amp * amp
            if k == 1:
                e = tuple(i for i in word if i not in survivors)
                V[8 * t + survivors[0], losses.index(e)] = 1
                close(amp * sqrt(56) / (sqrt(v) * (1 - v)), 1)
close(counts, np.array([comb(3, k) * v**k * (1 - v) ** (3 - k) for k in range(4)]))
assert np.array_equal(V.T @ V, 6 * np.eye(28))
miss = V.sum(axis=1) == 0
assert sum(miss) == 280


def lift(U, words):
    # Rotating a single occupied site leaves vacuum and a double unchanged.
    M = np.zeros((len(words), len(words)))
    for col, word in enumerate(words):
        choices = []
        for i in word:
            choices.append((i,) if (i ^ 1) in word else (i, i ^ 1))
        for phys in product(*choices):
            a = 1.0
            for i, j in zip(word, phys):
                if (i ^ 1) not in word:
                    a *= U[j, i]
            M[words.index(phys), col] = a
    close(M.T @ M, np.eye(len(words)))
    return M


def basis(eps):
    U = np.eye(8)
    for j, eta in enumerate(eps):
        U[2 * j : 2 * j + 2, 2 * j : 2 * j + 2] = np.array(
            [[1, 1], [eta, -eta]]
        ) / sqrt(2)
    T, E = lift(U, triples), lift(U, losses)
    # This E is a change of summation basis, never a measurement.
    W = np.kron(T, U).T @ V @ E
    expected = np.zeros_like(V)
    for t, word in enumerate(triples):
        for i in word:
            double = bool(eps) and (i ^ 1) in word
            e = tuple(j for j in word if j != (i ^ 1 if double else i))
            expected[t * 8 + i, losses.index(e)] = (
                eps[i // 2] * sign[i] if double else 1
            )
    close(W, expected)
    R = T[:, mixed] @ T[:, mixed].T
    X = U @ np.diag(sign) @ U.T
    R4, Xint = np.rint(4 * R).astype(np.int64), np.rint(X).astype(np.int64)
    close(R4, 4 * R)
    close(Xint, X)
    assert np.array_equal(R4 @ R4, 4 * R4) and R4.trace() == 192
    assert np.array_equal(Xint @ Xint, np.eye(8)) and Xint.trace() == 0
    return R4, Xint, expected


def matchings(s):
    if not s:
        yield ()
        return
    for j in s[1:]:
        rest = tuple(i for i in s if i not in (s[0], j))
        for pairs in matchings(rest):
            yield ((s[0], j),) + pairs


# Exact completeness on all Alice labels. Transport the signed sum, including
# every off-diagonal, through the 105 matchings. Test all diagonal four-sets.
total = sum(basis(eps)[0] for eps in product((-1, 1), repeat=4))
assert np.array_equal(total, np.diag(total.diagonal()))
average = np.zeros(56, dtype=np.int64)
for pairs in matchings(sites):
    perm = sum(pairs, ())
    ids = [triples.index(tuple(sorted(perm[i] for i in word))) for word in triples]
    average[ids] += total.diagonal()
assert np.all(7 * average == 6 * 4 * 16 * 105)
zsum = sum(
    np.array([int(0 < len(set(t) & set(p)) < 3) for t in triples])
    for p in combinations(sites, 4)
)
assert np.all(7 * zsum == 6 * 70)


def entropy(hist):
    n = sum(hist.values())
    return sum(c * log2(n / c) for c in hist.values()) / n


def histories(W):
    for row, e in zip(*np.nonzero(W)):
        t, i = divmod(row, 8)
        if mixed[t]:
            yield t, i, e


def test(eps):
    R4, X, W = basis(eps)
    Rz4, Z, Wz = basis(())
    print("signed swap" if eps else "diagonal control")
    for amp in (W, Wz):
        a, b, e = (Counter(q) for q in zip(*histories(amp)))
        assert Counter(a.values()) == {3: 48}
        assert Counter(b.values()) == {18: 8}
        assert Counter(e.values()) == {6: 16, 4: 12}
    print("before parity", 2 * (entropy(a) - entropy(e)), 2 * (entropy(b) - entropy(e)))
    # V is still in physical coordinates. Integer products avoid estimating
    # a small overlap by subtracting two numerical entropies.
    axis = [np.kron(R4, B) @ V for B in (np.eye(8, dtype=np.int64), X)]
    norms = [int(np.sum(Y[miss] ** 2)) for Y in axis]
    assert norms == ([6 * 16 * 2, 6 * 16 * 14] if eps else [0, 0])
    assert np.sum(axis[0][miss] * axis[1][miss]) == 0
    for B, expected in ((np.eye(8, dtype=np.int64), (6, 4)), (Z, (0, 4))):
        z = np.kron(Rz4, B) @ V
        assert not np.any(z[miss])
        gram = V.T @ z
        assert np.array_equal(gram, np.diag(gram.diagonal()))
        for (i, j), g in zip(losses, gram.diagonal()):
            assert abs(g) == 4 * expected[int(sign[i] == sign[j])]
    for m in (-1, 1):
        ha, hb, he = Counter(), Counter(), Counter()
        for t, i, e in histories(W):
            for u, j, f in histories(Wz):
                if sign[i] * sign[j] == m:
                    ha[t, u] += 1
                    hb[i, j] += 1
                    he[e, f] += 1
        assert sum(he.values()) == 10368
        assert Counter(ha.values()) == {4: 1152, 5: 1152}
        assert Counter(hb.values()) == {324: 32}
        extras = {8: 144} if eps else {16: 72}
        assert Counter(he.values()) == {12: 384, 18: 256, **extras}
        print(
            m,
            "reverse, forward bits",
            entropy(ha) - entropy(he),
            entropy(hb) - entropy(he),
        )
        # Compression with an actual second-axis loss f. Gram both the
        # projected columns and their restrictions to original misses.
        overlap, tr = Counter(), Counter()
        for f in range(28):
            cols = [
                np.flatnonzero(
                    V[:, f] * np.repeat(mixed, 8) * np.tile(sign == s, 56)
                ).size
                for s in (1, -1)
            ]
            kind = "mixed" if cols == [3, 3] else "same"
            assert kind == "mixed" or sorted(cols) == [0, 4]
            full = np.zeros((28, 28), dtype=np.int64)
            bad = np.zeros_like(V[miss])
            for s, n in zip((1, -1), cols):
                Y = axis[0] + m * s * axis[1]  # 8 times the projected columns
                full += n * (Y.T @ Y)
                # P on axis two sums both survivor signs before squaring.
                bad += n * Y[miss]
            tr[kind] += Fraction(int(full.trace()), 64 * 36)
            overlap[kind] += Fraction(int(np.sum(bad**2)), 64 * 36 * 36)
            if eps:
                # Exact norm cap by a symmetric row-sum bound.
                assert max(np.abs(full).sum(axis=1)) <= 64 * (
                    18 if kind == "mixed" else 12
                )
        assert tr == {"mixed": 192, "same": 96}
        if eps:
            assert overlap == {"mixed": Fraction(4, 3), "same": Fraction(32, 9)}
        else:
            assert sum(overlap.values()) == 0
        print("Tr A, Tr AB", tr, overlap)


test((1, -1, -1, 1))
test(())
gap = (Fraction(4, 3) ** 2 + 2 * Fraction(32, 9)) / 288
assert gap == Fraction(5, 162)
assert sum(Fraction(10, 9) ** i / factorial(i) for i in range(5)) > 3
assert Fraction(2**31, 5**5 * 3**12) < 1 + 9 * gap + (9 * gap) ** 2 / 2
assert 18**6 < 3**16 and 8**4 * Fraction(25, 4) ** 4 * 7 > 3**16
L = 5 - (8 + 5 * log2(5)) / 9
print(
    "forecast, overlap cap, independent, target",
    L,
    L - gap / log(2),
    2 * log2(18) / 3,
    16 * log2(3) / 9,
)
print("largest numerical entry error", worst)
