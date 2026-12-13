"""Run with python3 -B noise.py. Uses only NumPy and the standard library."""
import math
from decimal import Decimal as D, localcontext
from itertools import combinations

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


H = -0.8 * math.log(0.8) - 0.2 * math.log(0.2)
R = math.expm1(H)
K = 9 / 16
DELTA = 0.6
U = math.sqrt((1 + math.sqrt(1 - R**2)) / 2)
V = R / (2 * U)
B = np.array([[U, V], [V, U]])
TOL = 3e-12
RNG = np.random.default_rng(20261213)


def decimal_original(n, weights):
    """Evaluate the original bit KL over the full output cube at high precision."""
    with localcontext() as ctx:
        ctx.prec = 100
        p = {x: D(a) / sum(map(D, weights.values())) for x, a in weights.items() if a}
        assert min(p) >= 0 and max(p) < 2**n and all(v > 0 for v in p.values())
        output = range(2**n)
        w = {x: [D(4)**(n - (x ^ y).bit_count()) / D(5)**n for y in output] for x in p}
        q = [sum(p[x] * w[x][y] for x in p) for y in output]
        assert abs(sum(q) - 1) < D("1e-95") and min(q) > 0
        log2 = D(2).ln()
        f = {}
        for x in p:
            bits = sum(w[x][y] * (w[x][y] / q[y]).ln() for y in output) / log2
            f[x] = p[x] * D(2)**(bits / 2)

        def evaluate(k):
            return sum(f[x] * f[z] * k**((x ^ z).bit_count()) for x in p for z in p)

        opt = D(5) / D(4)**(D(4) / 5) - 1
        return tuple(evaluate(k) for k in [D(9) / 16, opt, D("0.65")])


def decimal_checks():
    cases = [
        ("point", 5, {19: 1}),
        ("almost point", 1, {0: 10**60 - 1, 1: 1}),
        ("biased", 1, {0: 19, 1: 1}),
        ("fair", 1, {0: 1, 1: 1}),
        ("opposite", 6, {0: 1, 63: 1}),
        ("even parity", 4, {x: 1 for x in range(16) if x.bit_count() % 2 == 0}),
        ("biased sparse", 6, {0: 100, 1: 9, 12: 7, 23: 3, 42: 1, 63: 18}),
        ("subcube", 5, {x: 1 for x in range(32) if x & 0b10100 == 4}),
    ]
    for name, n, weights in cases:
        value, sharp, higher = decimal_original(n, weights)
        assert value <= sharp + D("1e-90") and sharp - 1 <= D("1e-90")
        if name in {"point", "fair", "subcube"}:
            assert abs(sharp - 1) < D("1e-90")
        if name == "fair":
            assert higher > D("1.0003")
            print(f"positive control at 0.65 and fair bit = {higher:.18f}")
        if name == "almost point":
            assert D("2.94e-61") < 1 - value < D("2.96e-61")
        print(f"{name:14s} n={n}  1-F(9/16)={1-value:.16g}  1-F(R)={1-sharp:.16g}")


def matrices(n):
    d = np.array([[(x ^ y).bit_count() for y in range(2**n)] for x in range(2**n)])
    return 0.8**(n-d) * 0.2**d, K**d, R**d, U**(n-d) * V**d


def grids(n, denom):
    m = 2**n
    for cuts in combinations(range(denom+m-1), m-1):
        yield (np.diff((-1, *cuts, denom+m-1)) - 1) / denom


def random_laws(n, count):
    m = 2**n
    for idx in range(count):
        v = RNG.exponential(size=m) if idx % 2 else np.exp(RNG.uniform(-28, 28, m))
        if idx % 3:
            v[RNG.choice(m, RNG.integers(1, m), replace=False)] = 0.0
        yield v / v.sum()


def batch_checks():
    # All input laws on each indicated probability grid. Each batch uses the
    # bit-KL definition with its two log terms multiplied separately by W.
    cases = [(n, grids(n, d)) for n, d in [(1, 100), (2, 20), (3, 8)]]
    cases.extend((n, random_laws(n, 1024)) for n in range(4, 8))
    for n, seq in cases:
        p = np.array(list(seq))
        w, k, r, _ = matrices(n)
        assert np.allclose(p.sum(1), 1) and p.min() >= 0
        q = p @ w
        bits = (w * np.log2(w)).sum(1) - np.log2(q) @ w.T
        f = p * 2**(bits / 2)
        actual = (f * (f @ k)).sum(1)
        stronger = (f * (f @ r)).sum(1)
        assert np.max(actual - stronger) < TOL and stronger.max() <= 1 + TOL
        print(f"batch n={n} laws={len(p)} max F(9/16)={actual.max():.15f} "
              f"max F(R)={stronger.max():.15f}")


def split(columns):
    # The witness is computed one input column at a time. Zero columns have
    # zero total mass and can use any conditional probabilities.
    mass = (columns**2).sum(0)
    coeff = B @ columns
    t = np.zeros_like(mass)
    mask = mass > 0
    t[mask] = np.log(coeff[0, mask] / coeff[1, mask])
    first = np.clip(1 / (1 + np.exp(-2 * t / DELTA)), 0.2, 0.8)
    return np.stack([mass * first, mass * (1 - first)])


def measure(z):
    if len(z) == 1:
        return z**2
    children = np.sqrt(split(z.reshape(2, -1)))
    return np.concatenate([measure(child) for child in children])


def witness_checks():
    # Direct pointwise checks over the quadrant, including the two joins.
    angles = np.linspace(0, math.pi / 2, 200001)
    cols = np.stack([np.cos(angles), np.sin(angles)])
    boundary = math.exp(DELTA * math.log(2))
    edge = np.linalg.solve(B, np.array([boundary, 1.0]))
    edge /= np.linalg.norm(edge)
    cols = np.column_stack((cols, edge, edge[::-1], B))
    probs = split(cols)
    w = matrices(1)[0]
    slack = H + w @ np.log(probs) - 2 * np.log(B @ cols)
    assert np.max(abs(probs.sum(0) - 1)) < TOL and slack.min() > -TOL
    assert np.min(slack[:, -4:-2]) > 1e-6
    print(f"scalar columns={cols.shape[1]} min log slack={slack.min():.3e} "
          f"min at joins={np.min(slack[:, -4:-2]):.9g}")

    worst = 0.0
    checked = 0
    for n in range(1, 8):
        w, _, r, phi = matrices(n)
        assert np.max(abs(phi @ phi.T - r)) < TOL
        for p in random_laws(n, 12):
            q = p @ w
            bits = (w * np.log2(w/q)).sum(1)
            f = p * 2**(bits / 2)
            g = f @ phi
            optimum = g / np.linalg.norm(g)
            for source in (p, np.sqrt(p), optimum, phi[0], np.ones_like(p)):
                z = source / np.linalg.norm(source)
                mu = measure(z)
                assert abs(mu.sum() - 1) < TOL and mu.min() > 0
                gap = 2 * np.log(phi @ z) - (n * H + w @ np.log(mu))
                worst = max(worst, float(gap.max()))
                assert gap.max() < TOL
                affinity = np.sqrt(mu * q).sum()
                assert f @ phi @ z <= affinity + TOL and affinity <= 1 + TOL
                checked += 1
            assert abs((f @ r @ f) - np.linalg.norm(g)**2) < TOL
    print(f"tensor witnesses={checked} max positive log defect={worst:.3e}")


if __name__ == "__main__":
    decimal_checks()
    batch_checks()
    witness_checks()
