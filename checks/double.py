"""Run python3 -B checks/double.py. The matrix tests use one NumPy thread."""

import os
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import log

if not __debug__:
    raise SystemExit(
        "Verification requires assertions. Use Python without -O or PYTHONOPTIMIZE."
    )

os.environ.update(
    OMP_NUM_THREADS="1",
    OPENBLAS_NUM_THREADS="1",
    MKL_NUM_THREADS="1",
    NUMEXPR_NUM_THREADS="1",
    VECLIB_MAXIMUM_THREADS="1",
    BLIS_NUM_THREADS="1",
)

import numpy as np

from incidence import price

EDGES = list(combinations(range(5), 2))
WORDS = list(product(EDGES, repeat=3))
SITES = list(product(range(5), repeat=3))
PAIR = ((0, 1), (2, 3))
SWAPS = tuple(product(range(3), PAIR))


def exact():
    # Nonnegative quadratics after clearing the two row estimates.
    c = F(131, 100)
    triples = [
        (c / 2 + F(1, 2), c * F(19, 20) - F(3, 2), c * F(6, 25) - F(3, 10)),
        (F(5, 13), c / 2 - F(2, 13) - 1, (c - F(10, 13)) * F(3, 10)),
    ]
    for a, b, d in triples:
        assert a > 0 and b * b < 4 * a * d
    assert c * F(175, 16) == F(917, 64)
    assert F(917, 64) ** 2 < 3**5 and (F(125, 8) * F(399, 400)) ** 2 < 3**5
    assert F(16, 175) * (F(3, 10) * F(125, 8) + F(25, 4)) == 1
    print("row discriminants", [b * b - 4 * a * d for a, b, d in triples])


def adj(a):
    return a.conj().T


def close(x, y, tol=2e-11):
    err = np.max(abs(np.asarray(x) - np.asarray(y)))
    assert err < tol, err
    return float(err)


def lifts(offset):
    # Columns in original physical coordinates. Keep the phases of doubles.
    u = np.eye(5, dtype=complex)
    for i, j in PAIR:
        z = np.exp(1j * (offset + i + np.array([0.71, -0.25, 1.3, 2.62])))
        u[i : j + 1, i : j + 1] = (
            np.array([[1, 1], [1, -1]]) / 2**0.5 * z[:2, None] * z[None, 2:]
        )
    a = np.zeros((10, 10), dtype=complex)
    state = np.zeros((10, 5, 5), dtype=complex)
    for m, (s, t) in enumerate(EDGES):
        state[m, s, t] = state[m, t, s] = 1
        for n, (i, j) in enumerate(EDGES):
            a[m, n] = (
                (s, t) == (i, j) if (s, t) in PAIR else (u[s, i] * u[t, j]).conjugate()
            )
    close(adj(a) @ a, np.eye(10))
    close(adj(u) @ u, np.eye(5))
    transformed = np.einsum("ms,ix,je,mij->sxe", a.conj(), u.conj(), u.conj(), state)
    predicted = np.zeros_like(transformed)
    for n, pair in enumerate(EDGES):
        for x in pair:
            if pair in PAIR:
                predicted[n, x, x] = (2 * u[pair[0], x] * u[pair[1], x]).conjugate()
            else:
                predicted[n, x, sum(pair) - x] = 1
    close(transformed, predicted)
    # Keep just the physical hit on one axis and trace the loss.
    diagonal = np.einsum("sxe,txe->xst", transformed, transformed.conj())
    close(
        diagonal, np.array([np.diag([i in edge for edge in EDGES]) for i in range(5)])
    )
    return a, u


def hist(alpha, beta, swaps):
    words, losses, hits = Counter(), Counter(), Counter()
    possible = {}
    for s, weight in alpha.items():
        for x in product(*s):
            if x not in beta:
                continue
            e = tuple(
                i if (h, t) in swaps else sum(t) - i
                for h, (i, t) in enumerate(zip(x, s))
            )
            assert x not in possible.setdefault(e, {})
            possible[e][x] = s
            v = weight * beta[x]
            words[s] += v
            losses[e] += v
            hits[x] += v
    return words, losses, hits, possible


def entropy(vals):
    z = np.array(list(vals), dtype=float)
    assert z.min() > -1e-10
    z = z[z > 1e-12]
    z /= z.sum()
    return -z @ np.log(z)


def physical(a, b):
    # Apply the two Kraus maps directly to the 8,000 original histories.
    out = np.zeros((len(a), len(b), 125), complex)
    idx = dict(zip(SITES, range(125)))
    for m, s in enumerate(WORDS):
        if not np.any(a[:, m]):
            continue
        for x in product(*s):
            e = tuple(sum(t) - i for i, t in zip(x, s))
            out[:, :, idx[e]] += np.outer(a[:, m], b[:, idx[x]])

    def reduced(axis):
        m = np.moveaxis(out, axis, 0).reshape(out.shape[axis], -1)
        return np.linalg.eigvalsh(m @ adj(m))

    spectra = [reduced(i) for i in range(3)]
    p = spectra[0].sum()
    for spec in spectra:
        close(spec.sum(), p)
    sa, sb, se = map(entropy, spectra)
    return p, sa - se, sb - se


def instrument(weights, basis):
    # Rectangular accepting Kraus operator and complementary rejection.
    assert min(weights) >= 0 and max(weights) <= 1
    ix = np.flatnonzero(weights)
    keep = adj(basis[:, ix]) * np.sqrt(weights[ix])[:, None]
    # Unitarity of the basis was checked one axis at a time.
    reject = np.sqrt(1 - weights)
    close(weights + reject**2, np.ones(len(weights)))
    return keep


def trial(label, a, b, site=False, restricted=False):
    aa = np.array([a.get(s, 0) for s in WORDS], float)
    bb = np.array([b.get(x, 0) for x in SITES], float)
    alice = instrument(aa, np.eye(1000) if site else A)
    bob = instrument(bb, B)
    p, reverse, forward = physical(alice, bob)
    # Rejection either at Alice or at Bob after Alice's report.
    probs = np.array([8000 - 8 * aa.sum(), 8 * aa.sum() - p, p]) / 8000
    close(sum(probs), 1)
    assert min(probs) >= 0
    if site:
        averaged = np.round(np.sum(abs(alice @ A) ** 2, axis=0), 13)
        a = {s: v for s, v in zip(WORDS, averaged) if v}
    else:
        close(np.sum(abs(alice @ A) ** 2, axis=0), aa)
    close(np.sum(abs(bob @ B) ** 2, axis=0), bb)
    words, losses, hits, possible = hist(a, b, SWAPS)
    close(sum(losses.values()), p)
    upper = entropy(words.values()) - entropy(losses.values())
    gap = upper - reverse
    assert gap > -1e-10
    if not site:
        close(reverse, upper)
        close(forward, entropy(hits.values()) - entropy(losses.values()))
    original = hist(a, b, ())[1]
    delta = entropy(original.values()) - entropy(losses.values())
    # All filters in the tests have dyadic weights. Six balanced pairs can
    # contribute six averaging factors to an original-site Alice effect.
    ai = {s: round(128 * v) for s, v in a.items()}
    bi = {x: round(2 * v) for x, v in b.items()}
    close(list(a.values()), np.array(list(ai.values())) / 128)
    close(list(b.values()), np.array(list(bi.values())) / 2)
    mass, cost = price(ai, bi)
    close(mass / 256, p)
    assert p * max(0, upper - delta) <= cost / 256 + 1e-9
    if site:
        for k in range(7):
            mass = hist(a, b, SWAPS[k:])[1]
            close(sorted(mass.values()), sorted(losses.values()))
        assert gap > 0 and reverse > 0
    if restricted:
        for e, rows in possible.items():
            ordinary = {x[0] for x, s in rows.items() if s[0] not in PAIR}
            assert len(ordinary) <= 2
        # The fixed-e set has a second hit of an occupied word.
        assert any(
            (0, 0, 0) in common
            and (2, 0, 0) in common
            and all(0 in t for t in common[(2, 0, 0)])
            for common in possible.values()
        )
        # Exact retained-axis comparison for both directions.
        row = sum(v * w for s, v in a.items() for x, w in b.items() if x[0] in s[0])
        bill = 16 / 175 * (0.3 * sum(a.values()) * sum(b.values()) + row)
        bill += p * (log(917 / 64) - 1)
        assert p * max(0, forward, reverse) <= bill + 1e-9
    print(
        label,
        "mass",
        round(p, 8),
        "reverse",
        round(reverse, 10),
        "forward",
        round(forward, 10),
        "twirl gap",
        round(gap, 10),
        "excess over ordinary loss",
        round(delta, 10),
    )
    return delta


def collision():
    # Spectator coordinates each have just one selected word and one hit.
    d, s = ((0, 1), (0, 4), (0, 4)), ((0, 2), (0, 4), (0, 4))
    other = ((2, 4), (0, 4), (0, 4))
    x, y = (0, 0, 0), (2, 0, 0)
    a, b = {d: 1, s: 1}, {x: 1, y: 1}
    _, actual = price(a, b)
    # Encode the random tables by words with a common ordinary loss.
    m = ((0, 4), (0, 4), (0, 4))
    lifted = (
        price({m: 1}, {x: 1})[1]
        + price({m: 1, other: 1}, {x: 1, y: 2})[1]
        + price({m: 1}, {x: 2})[1]
    ) / 2
    assert lifted - actual == F(41, 1000)
    close(trial("collision", a, b, restricted=True), 2 * log(2) / 3)
    print("naive prices", actual, lifted, "excess", lifted - actual)


if __name__ == "__main__":
    exact()
    A, B = np.eye(1), np.eye(1)
    for axis in range(3):
        a0, b0 = lifts(0.41 * axis)
        A, B = np.kron(A, a0), np.kron(B, b0)
    collision()
    edges = [(0, 1), (0, 2), (0, 4)]
    a = {
        s: (1 if s.count(edges[0]) != 1 else 0.5)
        for s in product(edges, repeat=3)
        if s.count(edges[1]) != 3
    }
    b = {
        x: (1 if x.count(4) != 2 else 0.5)
        for x in product([0, 2, 4], repeat=3)
        if x != (2, 2, 2)
    }
    site_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (0, 4), (1, 4)]
    site = {
        s: (1 if s.count((0, 1)) != 1 else 0.5)
        for s in product(site_edges, repeat=3)
        if s.count((0, 4)) != 3
    }
    close(trial("site Alice", site, b, site=True), 0)
    assert trial("aligned", a, b, restricted=True) > 0
    flipped = {
        tuple(tuple(sorted(1 - i if i < 2 else i for i in t)) for t in s): v
        for s, v in a.items()
    }
    assert trial("opposed", flipped, b) < 0
