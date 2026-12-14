"""The rank-seven entropy bound. Exact coefficients and complex examples."""

import os
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import log

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

for key in (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[key] = "1"

import numpy as np  # noqa: E402 - limit numerical threads before loading NumPy.

n = 8
triples = list(map(frozenset, combinations(range(n), 3)))
d = len(triples)
assert d == 56
D = d * d

# Enumerate characters of the product phase states, including the unused cells.
fibers = defaultdict(list)
for S, i in product(triples, range(n)):
    key = tuple(((k in S) - (i == k)) % 3 for k in range(n))
    fibers[key].append((S, i))
assert Counter(map(len, fibers.values())) == {1: 280, 6: 28}
for cells in fibers.values():
    if len(cells) == 1:
        assert cells[0][1] not in cells[0][0]
    else:
        L = cells[0][0] - {cells[0][1]}
        assert set(cells) == {(L | {k}, k) for k in range(n) if k not in L}

# Compute the Gram matrix of all 64 images before normalizing.
support = {}
for i, j in product(range(n), repeat=2):
    support[i, j] = {
        (S, S - {i} | {j}) for S in triples if i in S and (i == j or j not in S)
    }
for (i, j), (k, other) in product(support, repeat=2):
    assert len(support[i, j] & support[k, other]) == (
        15 * ((i, j) == (k, other)) + 6 * (i == j and k == other)
    )
print("phase fibers and 4096 Gram entries verified")


# For x >= 1, apply ln x = 2 atanh((x-1)/(x+1)) with a geometric remainder.
def ln_interval(x, m=60):
    assert x >= 1
    z = (Q(x) - 1) / (Q(x) + 1)
    lo = 2 * sum(z ** (2 * i + 1) / (2 * i + 1) for i in range(m))
    hi = lo + 2 * z ** (2 * m + 1) / ((2 * m + 1) * (1 - z * z))
    return lo, hi


C = Q(64, 9)
lam = Q(15 * n, 9 * d)
mu = Q(3, 8)
assert lam == Q(5, 21)
gap_hi = ln_interval(C)[1] - Q(16, 9) * ln_interval(3)[0]
assert gap_hi < Q(857, 100000)
K = Q(9411019675, 1082331758592)
savings = {}
for r in range(1, 33):
    p = Q(r, 64)
    if r <= 6:
        savings[r] = p * ln_interval(C / r)[0]
        continue
    u, w = (Q(2), Q(0)) if r >= 8 else (2 + Q(4, 3) * (Q(1, 2) - p) ** 2, Q(8, 3))
    coeffs = []
    # Identity, traceless diagonal, and off-diagonal sectors.
    for left, right in product(("I", "D", "O"), repeat=2):
        if left == right == "I":
            continue
        k = (left != "I") + (right != "I")
        t = 0 if "D" in (left, right) else mu**k
        coeffs.append(lam**k * (u * (1 - t) ** 2 - w * t * t))
    savings[r] = min(coeffs) * p * (1 - p)
assert min(savings, key=savings.get) == 7
assert min(savings.values()) == K > gap_hi
print("all ranks verified by rational bounds")
for start, stop in [(1, 6), (7, 7), (8, 32)]:
    r = min(range(start, stop + 1), key=savings.get)
    print(
        f"ranks {start}..{stop} least certified saving at {r}: {float(savings[r]):.15g} nats"
    )
print(f"gap upper endpoint (rounded): {float(gap_hi):.15g} nats")
print(f"pair ceiling: {log(float(C)) - float(K):.15g} nats")
print(f"coefficient: {3 / 16 * (log(float(C)) - float(K)) / log(2):.15g} bits")
print(f"benchmark: {log(3) / 3 / log(2):.15g} bits")

# If P is supported on |i,i>, common letters are the only ones that move.
# Derive every entry by applying the two sparse maps, then diagonalize A-B
# separately for each block indexed by the two exclusive sets of letters.
blocks = defaultdict(list)
for S, T in product(triples, repeat=2):
    blocks[S - T, T - S].append((S, T))
index = {
    (S, T): (key, j) for key, words in blocks.items() for j, (S, T) in enumerate(words)
}
assert max(map(len, blocks.values())) == 56
assert sum(map(len, blocks.values())) == D


def binary(a, b):
    out = 0.0
    for x, y in ((a, b), (1 - a, 1 - b)):
        if x > 1e-12:
            assert y > 0
            out += x * log(x / y)
    return out


for case in ("flat1", "flat7", "unequal7"):
    z = np.exp(2j * np.pi * np.arange(n) / n)
    if case == "unequal7":
        z *= np.arange(1, 9)
    z /= np.linalg.norm(z)
    P = np.outer(z, z.conjugate())
    if case != "flat1":
        P = np.eye(n) - P
    assert np.allclose(P @ P, P, rtol=0, atol=1e-12)
    r = round(np.trace(P).real)
    assert r == (1 if case == "flat1" else 7)
    p = r / 64
    A = {key: np.zeros((len(W), len(W)), complex) for key, W in blocks.items()}
    B = {key: p * np.eye(len(W), dtype=complex) for key, W in blocks.items()}
    for i, j in product(range(n), repeat=2):
        for (S, V), (T, W) in product(support[i, j], repeat=2):
            key, a = index[S, T]
            other, b = index[V, W]
            assert key == other
            A[key][a, b] += P[j, i] / 9
            if i != j:
                B[key][a, b] += P[j, i] / 64
    total_a = total_b = err = var_b = comm = kl = 0.0
    zeros = 0
    for key in blocks:
        X, Y = A[key], B[key]
        assert np.allclose(X, X.conj().T, rtol=0, atol=1e-12) and np.allclose(
            Y, Y.conj().T, rtol=0, atol=1e-12
        )
        comm += np.linalg.norm(X @ Y - Y @ X) ** 2
        err += np.linalg.norm(X - Y) ** 2
        var_b += np.linalg.norm(Y - p * np.eye(len(Y))) ** 2
        eig, U = np.linalg.eigh(X - Y)
        a = (U.conj().T @ X @ U).diagonal().real
        b = (U.conj().T @ Y @ U).diagonal().real
        assert np.allclose(a - b, eig, rtol=0, atol=1e-12)
        assert min(a.min(), b.min()) > -1e-12 and max(a.max(), b.max()) < 1 + 1e-12
        zeros += (abs(a) < 1e-12).sum()
        total_a += sum(a)
        total_b += sum(b)
        kl += sum(binary(x, y) for x, y in zip(a, b))
    assert abs(total_a / D - p) < 1e-12 and abs(total_b / D - p) < 1e-12
    assert zeros > 0 and ((comm > 1e-12) == (case == "unequal7"))
    weak = 2 * err
    strong = (2 + 4 / 3 * (0.5 - p) ** 2) * err - 8 / 3 * var_b
    assert kl + 1e-9 >= max(weak, strong)
    if r == 7:
        assert strong / D >= float(K) - 1e-12
    print(
        f"{case}: zero rows {zeros}, commutator norm {comm**0.5:.8g}, "
        f"KL {kl / D:.10g}, quadratic {weak / D:.10g}, refined {strong / D:.10g}"
    )
