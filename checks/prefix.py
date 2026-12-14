"""Exact certificates and numerical stress tests for the five-site triple."""

import os
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Enable assertions for the joint measurement checks.")

for name in (
    "VECLIB_MAXIMUM_THREADS",
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[name] = "1"

import numpy as np  # noqa: E402


SITES = range(5)
EDGES = tuple(combinations(SITES, 2))
WORDS = tuple(product(EDGES, repeat=3))
SUMS = np.array([sum(map(sum, w)) % 5 for w in WORDS])
R = F(125, 8)
MU = F(2, 5)
GAMMA = F(3, 8)
PROPER = GAMMA**3 * (1 - MU**3) ** 2
C2 = (
    (F(13, 4)) ** 3 + 4 * (1 + 9 * MU / 4) ** 3 + 4 * (1 + 9 * MU**2 / 4) ** 3
) / 9 - 1
TOL = 5e-10


def log_interval(x):
    """Atanh series with rational tail for 1 <= x <= 125/8."""
    z = (x - 1) / (x + 1)
    assert 0 <= z < 1 and isinstance(z, F)
    m = 160
    low = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(m))
    return low, low + 2 * z ** (2 * m + 1) / ((2 * m + 1) * (1 - z**2))


def enough(rank, target):
    """Compare f(rank/125) with target before squaring the radical."""
    u = F(rank, 125)
    rhs = PROPER * (1 - u) / target - 1
    return rhs >= 0 and rhs**2 >= 1 + C2 * u * (1 - u)


def constants():
    assert C2 == F("6.980661") and PROPER == F(".046200375")
    assert all(GAMMA**k * (1 - MU**k) ** 2 >= PROPER for k in range(1, 4))
    low, high = log_interval(R)
    lo3, hi3 = log_interval(F(3))
    gap_low, gap_high = low - 5 * hi3 / 2, high - 5 * lo3 / 2
    assert F(".00234147395") < gap_low < gap_high < F(".00234147396")
    assert low * F(1999, 2000) > 5 * hi3 / 2
    sharp = F(".0097575192")
    feedback = F(".00257243688")
    for j in range(1, 63):
        q = F(j, 125)
        binary = 2 * PROPER * q * (1 - q)
        if j <= 14:
            price = log_interval(R / j)[0]
            assert q * price >= F(".01229926") > sharp
        else:
            assert binary >= sharp
        if j <= 8:
            assert q * (1 - max(0, 1 - price) * R / j) > F(".0079")
        else:
            assert binary * 5 / 12 >= feedback
        if j <= 12:
            assert F(".87") * q * (1 - max(0, 1 - price) * R / j) > F(".00347")
        else:
            assert binary * 5 / 12 * F(".87") ** 2 / F("1.13") >= F(".00240306")
    for j in range(1, 126):
        assert enough(j, gap_high) == (j <= 110)
        assert enough(j, gap_low) == (j <= 110)
        if j <= 110:
            assert enough(j, F(".00239172"))
        if j <= 85:
            assert enough(j, F(".00238103") * 12 / 5)
        if j <= 62:
            assert enough(j, gap_high / F(".27"))
    assert enough(110, F(".00239172317"))
    assert not enough(110, F(".00239172318"))
    assert enough(111, F(".00224815"))
    assert not enough(111, F(".00224816"))
    for loss, slope in (
        (sharp, ".526895"),
        (F(".00239172"), ".528312"),
        (feedback, ".528277"),
        (F(".00238103"), ".528314"),
        (F(".00240306"), ".528309"),
    ):
        assert loss > gap_high
        assert 2 * (high - loss) / 15 < log_interval(F(2))[0] * F(slope)
    print("Exact gap, ranks 1–125, sharp splits 1–62, five rate ceilings pass")


def incidence():
    """Form F by counting every ordered pair in the same loss block."""
    f = np.zeros((5, 5, 10, 10), dtype=np.int64)
    for lost, i, j in product(SITES, repeat=3):
        if lost not in (i, j):
            x, y = (EDGES.index(tuple(sorted((s, lost)))) for s in (i, j))
            f[i, j, x, y] += 1
    for i, j, k, ell in product(SITES, repeat=4):
        assert (f[i, j] * f[k, ell]).sum() == 3 * (i == k and j == ell) + (
            i == j and k == ell
        )
    b = np.array([[i in e for i in SITES] for e in EDGES], dtype=int)
    proj6 = 2 * b @ b.T - 1
    assert np.array_equal(proj6 @ b, 6 * b)
    assert np.array_equal(proj6 @ proj6, 6 * proj6)
    assert np.array_equal(b.T @ b, 3 * np.eye(5) + 1)
    incidence3 = np.kron(np.kron(b, b), b)
    assert (incidence3.sum(axis=0) == 64).all()
    for residue in SITES:
        idx = [k for k, e in enumerate(EDGES) if sum(e) % 5 == residue]
        assert np.array_equal(proj6[np.ix_(idx, idx)], [[3, -1], [-1, 3]])
        keep = (SUMS != residue).reshape(10, 10, 10)
        assert all((keep.sum(axis=ax) == 8).all() for ax in range(3))
        assert (incidence3.T @ keep.ravel() >= 48).all()
        for i, j in product(SITES, repeat=2):
            if i != j:
                live = [
                    lost
                    for lost in SITES
                    if lost not in (i, j)
                    and residue not in ((i + lost) % 5, (j + lost) % 5)
                ]
                assert live
    v = f.copy()
    for i in SITES:
        v[i, i] = np.eye(10, dtype=int)
    print("Exact 625 matrix-unit pairings and all residue deletions pass")
    return (f / 2).reshape(25, 100), (v / 5).reshape(25, 100)


def lift(g, axis):
    """Contract the three maps one axis at a time, including global transpose."""
    arr = g.T.reshape([5] * 6).transpose(0, 3, 1, 4, 2, 5).reshape(25, 25, 25)
    for _ in range(3):
        arr = np.tensordot(arr, axis, axes=(0, 0))
    return arr.reshape([10] * 6).transpose(0, 2, 4, 1, 3, 5).reshape(1000, 1000)


def literal_entry(left, right, g, comparison):
    """Directly trace Bob on physical and comparison phase fibers."""
    pairs = []
    for s, t in zip(left, right):
        if s == t:
            pairs.append([(i, i) for i in (SITES if comparison else s)])
        else:
            pairs.append([(i, j) for i in s for j in t if set(s) - {i} == set(t) - {j}])
    value = 0j
    for selection in product(*pairs):
        x, y = zip(*selection)
        ix, iy = (25 * a + 5 * b + c for a, b, c in (x, y))
        value += g[iy, ix]
    return value / (125 if comparison else 8)


def norm2(x):
    return np.vdot(x, x).real / len(x)


def flat_columns():
    # GHZ orbits with two Fourier axes. All 125 entries of each column are live.
    i, b, c = np.indices((5, 5, 5)).reshape(3, -1)
    z = np.exp(2j * np.pi / 5)
    return np.stack(
        [
            z ** ((k * i + (i + u) * b + (i + 2 * u) * c) % 5)
            for k, u in product(SITES, repeat=2)
        ],
        axis=1,
    ) / np.sqrt(125)


def pure_off_diagonal():
    # Project onto a full modular sum in Fourier coordinates, then add phases.
    i, j, k = np.indices((5, 5, 5)).reshape(3, -1)
    z = np.exp(2j * np.pi / 5)
    return np.stack(
        [
            z ** ((i * u + j * v + k * (u + v) + i * j) % 5)
            for u, v in product(SITES, repeat=2)
        ],
        axis=1,
    ) / np.sqrt(125)


def stress(t, v, rng):
    q, _ = np.linalg.qr(rng.normal(size=(125, 125)) + 1j * rng.normal(size=(125, 125)))
    flat = flat_columns()
    for label, cols, spectrum in (
        ("rank-one cell", np.eye(125)[:, :1], np.ones(1)),
        ("flat rank one", flat[:, :1], np.ones(1)),
        ("flat rank 15", flat[:, :15], np.ones(15)),
        ("only joint off-diagonal", pure_off_diagonal(), np.ones(25)),
        ("unequal rank 110", q[:, :110], np.linspace(0.05, 1, 110)),
    ):
        rank = len(spectrum)
        assert np.max(np.abs(cols.conj().T @ cols - np.eye(rank))) < TOL
        g = (cols * spectrum) @ cols.conj().T
        if "flat" in label or "only" in label:
            assert np.max(np.abs(g.diagonal() - rank / 125)) < TOL
        if label == "flat rank 15":
            for ax in range(3):
                marg = np.trace(g.reshape([5] * 6), axis1=ax, axis2=ax + 3)
                assert np.max(np.abs(marg.reshape(25, 25) - 0.6 * np.eye(25))) < TOL
        x, y = lift(g, t), lift(g, v)
        for k in range(250):
            i, j = rng.integers(1000, size=2)
            if k % 5 == 0:
                j = i
            assert abs(x[i, j] - literal_entry(WORDS[i], WORDS[j], g, False)) < TOL
            assert abs(y[i, j] - literal_entry(WORDS[i], WORDS[j], g, True)) < TOL
        d = x - y
        var = norm2(g - np.trace(g) * np.eye(125) / 125)
        ratio = norm2(d) / var
        assert ratio + TOL >= float(PROPER)
        if label == "flat rank 15":
            assert abs(ratio - 0.050358375) < TOL
        if "only" in label:
            assert abs(ratio - float(PROPER)) < TOL
        if "unequal" in label:
            test_vec = rng.normal(size=1000) + 1j * rng.normal(size=1000)
            assert np.linalg.norm(x @ (y @ test_vec) - y @ (x @ test_vec)) > 1e-6
        retained = min(
            np.sum(np.abs(d[np.ix_(SUMS != j, SUMS != j)]) ** 2) for j in SITES
        ) / (1000 * norm2(d))
        assert retained + TOL >= 1 / 3
        print(label, "squared ratio", round(ratio, 9), "retained", round(retained, 9))
    g = np.kron(np.outer(np.eye(5)[0], np.eye(5)[1]), np.eye(25))
    g += g.T.copy()
    d = lift(g, t) - lift(g, v)
    assert norm2(d) > 0 and np.max(np.abs(d[SUMS[:, None] == SUMS])) == 0
    print("Actual residue announcement annihilates one nonzero image")


def purity(rng):
    w = np.zeros((5, 5, 10))
    for e, (i, j) in enumerate(EDGES):
        w[i, j, e] = w[j, i, e] = 1 / np.sqrt(2)
    basis = w.reshape(25, 10)
    peak = 0
    for k in (1, 2, 3):
        for trial in range(8):
            vector = np.ones([10] * k)
            if trial:
                vector = rng.normal(size=vector.shape) + 1j * rng.normal(
                    size=vector.shape
                )
            vector /= np.linalg.norm(vector)
            for _ in range(k):
                vector = np.tensordot(vector, basis.T, axes=(0, 0))
            b = (
                vector.reshape([5] * (2 * k))
                .transpose(*range(0, 2 * k, 2), *range(1, 2 * k, 2))
                .reshape(5**k, 5**k)
            )
            rho = b @ b.conj().T
            val = np.vdot(rho, rho).real
            assert val <= 0.65**k + TOL
            if not trial:
                assert abs(val - 0.65**k) < TOL
            if k == 3:
                peak = max(peak, val)
    print("Triple purity maximum on probes", round(peak, 9))


def harmonic(rng):
    for _ in range(20):

        def state():
            a = rng.normal(size=(14, 14)) + 1j * rng.normal(size=(14, 14))
            return a @ a.conj().T / 14

        h = rng.uniform(size=14)
        h[:3] = 0
        x, y = state(), state()
        prod_h = np.outer(h, h)
        s = np.sqrt(prod_h)
        total = h[:, None] + h
        multiplier = np.divide(2 * s, total, out=np.zeros_like(s), where=total > 0)
        test = multiplier * (x - y)
        basis = np.linalg.eigh(test)[1]
        p, q = [(basis.conj().T @ (s * m) @ basis).diagonal().real for m in (x, y)]
        live = p > 1e-12
        measured = (p[live] * np.log(p[live] / q[live])).sum() - p.sum() + q.sum()
        quad = np.sum(multiplier * s * np.abs(x - y) ** 2)
        assert abs(quad - np.sum(h[:, None] * np.abs(test) ** 2)) < TOL
        assert measured + TOL >= quad / (2 * np.linalg.eigvalsh((x + 2 * y) / 3)[-1])
    print("Twenty noncommuting harmonic tests with singular filters pass")


def minors(arr):
    """Largest absolute 2 by 2 minor using one largest entry, for each cut."""
    result = []
    for axis in range(3):
        a = np.moveaxis(arr, axis, 0).reshape(arr.shape[axis], -1)
        i, j = np.unravel_index(np.argmax(np.abs(a)), a.shape)
        result.append(np.max(np.abs(a[i, j] * a - np.outer(a[:, j], a[i]))))
    return result


def raw_traces():
    # One row per word and one group per hidden environment string.
    xy = []
    fiber = [[] for _ in range(125)]
    for k, s in enumerate(WORDS):
        entries = []
        for x in product(*s):
            i = 25 * x[0] + 5 * x[1] + x[2]
            e = tuple(sum(a) - b for a, b in zip(s, x))
            j = 25 * e[0] + 5 * e[1] + e[2]
            fiber[j].append((k, i))
            entries.append((i, j))
        xy.append(entries)
    assert all(len(f) == 64 for f in fiber)
    return np.array(xy).transpose(2, 0, 1), np.array(fiber).transpose(2, 0, 1)


def spectra(h, g, probability, traces, mapped):
    (x, e), (a, y) = traces
    # The transpose here retains the phases from tracing Bob.
    rho_a = np.zeros((1000, 1000), complex)
    for rows, cols in zip(a, y):
        rho_a[np.ix_(rows, rows)] += g[np.ix_(cols, cols)].T
    assert np.max(abs(rho_a / 8 - mapped)) < TOL
    live = np.flatnonzero(h)
    rho_a = rho_a[np.ix_(live, live)] * np.sqrt(np.outer(h[live], h[live]))
    rho_e = np.zeros((125, 125), complex)
    for k in live:
        rho_e[np.ix_(e[k], e[k])] += h[k] * g[np.ix_(x[k], x[k])].T
    num = np.bincount(x.ravel(), weights=np.repeat(h, 8))
    rho_b = g * np.sqrt(np.outer(num, num))

    def entropy(v):
        assert v.min() > -TOL and abs(v.sum() - 8000 * probability) < TOL
        p = v[v > 1e-11] / (8000 * probability)
        return -p @ np.log2(p)

    aa, bb, ee = [entropy(np.linalg.eigvalsh(r)) for r in (rho_a, rho_b, rho_e)]
    classical = entropy(rho_a.diagonal().real) - entropy(rho_e.diagonal().real)
    return aa - ee, bb - ee, classical


def conversation(t, v, rng):
    # Complete two-turn Bob experiment. Change Alice's first-axis coloring
    # after the initial report and choose fresh projectors for all replies.
    def unitary():
        return np.linalg.qr(
            rng.normal(size=(125, 125)) + 1j * rng.normal(size=(125, 125))
        )[0]

    basis = unitary()
    signs = np.array([1, -1] * 62 + [0])
    mass, comparison, minimum = 0.0, 0.0, 1.0
    flags = 0
    margin = 0.0
    traces = raw_traces()
    weighted = np.zeros(4)
    zero = 0.0
    seen_blocks = []
    first_total = np.zeros((125, 125), dtype=complex)
    for sign, ranks in [(1, [1, 12, 13, 25, 62]), (-1, [3, 6, 14, 15, 60])]:
        values = (1 + sign * 0.13 * signs) / 2
        root = (basis * np.sqrt(values)) @ basis.conj().T
        first = root @ root
        first_total += first
        perm = list(SITES) if sign == 1 else [1, 0, 2, 3, 4]
        residue = np.array(
            [(perm[i] + perm[j] + sum(a) + sum(b)) % 5 for (i, j), a, b in WORDS]
        )
        assert np.all(sum((residue != y) / 4 for y in SITES) == 1)
        seen_blocks.append(residue)
        for y, rank in enumerate(ranks):
            h = (residue != y) / 4
            cols = unitary()[:, :rank]
            proj = cols @ cols.conj().T
            plus, minus = (root @ p @ root for p in (proj, np.eye(125) - proj))
            assert np.max(np.abs(plus + minus - first)) < TOL
            diff = plus - minus
            ev = np.linalg.eigvalsh(diff)
            assert np.sum(ev > 0) == rank and np.min(np.abs(ev)) >= 0.435 - TOL
            assert np.var(ev) + TOL >= 4 * 0.435**2 * rank * (125 - rank) / 125**2
            x, c = lift(diff, t), lift(diff, v)
            d = x - c
            surviving = np.sum(np.abs(d[np.ix_(h > 0, h > 0)]) ** 2) / 4000
            assert surviving + TOL >= float(PROPER) * np.var(ev) / 12
            margin += surviving / 1.13
            for g in (plus, minus):
                mx = minors(h.reshape(10, 10, 10))
                mg = minors(g.diagonal().real.reshape(5, 5, 5))
                minimum = min(minimum, *mx, *mg)
                mapped = lift(g, t)
                p = h @ mapped.diagonal().real / 1000
                s = h @ lift(g, v).diagonal().real / 1000
                assert min(p, s) > 0
                assert abs(s - np.trace(g).real / 625) < TOL
                assert p + TOL >= 15 * s / 16
                flags += 1
                if rank == 13 and g is plus:
                    print("Rank 13 true and reference masses", round(p, 9), round(s, 9))
                mass += p
                comparison += s
                rev, fwd, classical = spectra(h, g, p, traces, mapped)
                assert max(rev, fwd) <= np.log2(64) + TOL
                weighted += p * np.array(
                    [rev, max(rev, 0), max(fwd, 0), max(classical, 0)]
                )
                if rank == 1 and g is plus:
                    # A rank-one receiver leaves a pure state on Alice
                    # and the environment, with equal entropies there.
                    assert abs(rev) < TOL
                    zero += p
                else:
                    assert rev > 0
                print(
                    "Flag",
                    sign,
                    y,
                    rank if g is plus else 125 - rank,
                    "p, comparison, reverse, forward, diagonal reverse",
                    *(f"{z:.10f}" for z in (p, s, rev, fwd, classical)),
                )
    assert np.max(np.abs(first_total - np.eye(125))) < TOL
    assert max(abs(mass - 1), abs(comparison - 1)) < TOL
    assert flags == 20 and minimum > 1e-6
    assert margin > 0.002404
    assert not np.array_equal(*seen_blocks)
    assert 0 < zero < 0.001 and weighted[2] < TOL
    print(
        "Signed, clipped, forward, diagonal clipped bits",
        np.round(weighted, 10),
        "zero mass",
        round(zero, 10),
    )
    print("Signed test alone saves", round(margin, 9), "nats on this tree")
    print(
        "All 20 feedback histories, both laws, minimum tested minor", round(minimum, 9)
    )


if __name__ == "__main__":
    constants()
    generator = np.random.default_rng(528321)
    maps = incidence()
    stress(*maps, generator)
    purity(generator)
    harmonic(generator)
    conversation(*maps, generator)
