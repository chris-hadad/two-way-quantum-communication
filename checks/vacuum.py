"""Direct physical states and reverse budgets. Analytic estimates cover all sizes."""

from fractions import Fraction as Q
from itertools import product
from math import exp, factorial, log, sqrt
from random import Random

import numpy as np

from functools import lru_cache


@lru_cache(None)
def ln(x):
    """Enclose ln(x) for rational x in [1,2]."""
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    terms = 22
    lo = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    r = 2 * terms + 1
    return lo, lo + 2 * z**r / (r * (1 - z * z))


def constants():
    """Rational margins for the two entropy estimates, including their join."""

    def logrange(y):
        k = 0
        y = Q(y)
        while y < 1:
            k -= 1
            y *= 2
        while y > 2:
            k += 1
            y /= 2
        x, z = ln(y)
        u, v = ln(Q(2))
        return x + k * (u if k >= 0 else v), z + k * (v if k >= 0 else u)

    def ex(y):
        assert 0 <= y <= 2
        low = sum(y**i / factorial(i) for i in range(30))
        return low, low + 2 * y**30 / factorial(30)

    A, B = (v / 3 for v in logrange(3))
    assert Q(".366") < A < B < Q(".367")
    q = Q(".013")
    assert A * q / (1 + q) > -1 - logrange(A)[0]
    assert q * logrange(1 / q)[1] + logrange(20 / (1 - q))[1] / 10 < A
    assert logrange(q / ((q + Q(".1")) * (q + Q(".05"))))[1] < Q(".603")
    assert Q(".603") + Q(".2") / (1 - q) < Q(".1") / (Q(".1") + q)
    assert logrange(Q(".65"))[1] + 1 / (1 - q) - Q(".2") / (Q(".2") + q) < 0
    e = ex(Q(1))[0]
    assert 1 / (e * A) < Q("1.005")
    assert (3 * B - 1) * 3 < Q(".30")
    for z, u in ((".25", ".925"), (".265", ".96"), (".45", ".99")):
        assert 1 / (Q(z) * ex(A / Q(z))[0]) < Q(u)
    assert 1 / (Q(".3") * ex(B / Q(".3"))[1]) > Q(".98")
    print("Rational margins for both vacuum regimes passed")


ALPHA = log(3) / 3


def test_column(c, h, x):
    assert abs(sum(x) + h - 1) < 2e-12
    r = 0
    for g in [h, *(h + w for w in x)]:
        if c <= 0.013:
            same = c + 0.5 * g
            factor = (1 - c) * (0.5 if g < 0.1 else exp(-ALPHA / g) / g)
        else:
            # Reverse column distribution induced by the trial law α^|s|.
            same = c / (c + ALPHA * (1 - g))
            factor = None
        if c >= 0.013:
            row = c * log((c + ALPHA * (1 - g)) / (c + g)) + g * log(
                (c + ALPHA) / (ALPHA * (c + g))
            )
            assert row <= ALPHA + 2e-12
        if factor is not None:
            row = c * log(c / ((c + g) * same)) if c else 0
            if g:
                row -= g * log((c + g) * factor)
            assert row <= ALPHA + 2e-12, (c, g, row)
    if c <= 0.013:
        r = c + 0.5 * h
        for y in x:
            z = h + y
            r += (1 - c) * y * (0.5 if z < 0.1 else exp(-ALPHA / z) / z)
        assert r <= 1 + 2e-12, (c, h, x, r)
    return r


def budgets():
    rng = Random(20261212)
    trials = 0
    for n in (1, 2, 3, 4, 5, 8, 16):
        for c in (0, 1e-8, 0.0009, 0.001, 0.012, 0.013, 0.014, 0.2, 2, 100):
            for h in (0, 0.001, 0.018, 0.02, 0.1, 0.28, 0.75, 1):
                for _ in range(32):
                    y = [rng.random() ** 4 for i in range(n)] if _ else [1.0] * n
                    test_column(c, h, [q * (1 - h) / sum(y) for q in y])
                    trials += 1
    assert abs(test_column(0, 0, [1 / 3] * 3) - 1) < 1e-15
    naive = exp(-ALPHA / 10) + exp(-ALPHA / 11) / 11
    assert naive > 1.05
    print(f"{trials} column and row tests. Naive incoming sum {naive:.8f} exceeds one")


def ent(p):
    a = np.asarray(p)
    q = a[a > 0]
    return -q @ np.log(q)


def sv(vector, k):
    dim = int(np.prod(vector.shape[:k]))
    return ent(np.linalg.svd(vector.reshape(dim, -1), compute_uv=False) ** 2)


def original(raw, v):
    """Tensor the channel Kraus amplitudes on the nearest site at each step."""
    n = raw.shape[1].bit_length() - 1
    u = np.zeros((2, 2, 2))
    u[0, 0, 0] = 1
    u[1, 0, 1] = sqrt(v)
    u[0, 1, 1] = sqrt(1 - v)
    a = raw[:, :, None, None]
    for _ in range(n):
        d, x, b, e = a.shape
        a = np.einsum(
            "apijk,lmp->aijlkm", a.reshape(d, 2, x // 2, b, e), u, optimize=True
        ).reshape(d, x // 2, 2 * b, 2 * e)
    return a[:, 0]


def measurement(v, seed):
    rng = np.random.default_rng(seed)
    dim = 16
    raw = rng.normal(size=(5, dim)) + 1j * rng.normal(size=(5, dim))
    raw /= np.linalg.norm(raw)
    actual = original(raw, v)
    p = (np.abs(raw) ** 2).sum(axis=0)
    incidence = np.zeros((dim, dim, dim))
    for s, x in product(range(dim), repeat=2):
        if x & s == x:
            incidence[s, x, s - x] = v ** x.bit_count() * (1 - v) ** (
                (s - x).bit_count()
            )
    assert (
        np.max(abs(actual - np.einsum("as,sxe->axe", raw, np.sqrt(incidence)))) < 1e-13
    )
    assert abs(np.linalg.norm(actual) - 1) < 1e-12
    # Alice sends a binary response. Bob's effects are disjoint two-site factors.
    pre = rng.random(len(raw))
    charge = np.zeros((dim, dim))
    total = direct = diagonal = separated = 0.0
    for a in (pre, 1 - pre):
        alice = np.sqrt(a[:, None]) * raw
        d = np.abs(alice) ** 2
        bob = rng.random((2, 4))
        bob[:, 0] = v / (1 + v)
        for i, j in product((0, 1), repeat=2):
            b = np.kron(abs(bob[0] - i), abs(bob[1] - j))
            charge += np.outer(d.sum(axis=0), b)
            z = actual * np.sqrt(a[:, None, None] * b[None, :, None])
            mass = np.linalg.norm(z) ** 2
            z /= sqrt(mass)
            ci = sv(z, 1) - sv(z, 2)
            weights = d.sum(axis=0)[:, None, None] * b[None, :, None] * incidence
            assert abs(weights.sum() - mass) < 2e-12
            s, e = weights.sum(axis=(1, 2)) / mass, weights.sum(axis=(0, 1)) / mass
            classical = ent(s) - ent(e)
            sep = sum(
                ent(s.reshape(4, 4).sum(axis=h)) - ent(e.reshape(4, 4).sum(axis=h))
                for h in (0, 1)
            )
            assert ci <= classical + 1e-11 and classical <= sep + 1e-11
            total += mass
            direct += mass * max(ci, 0)
            diagonal += mass * max(classical, 0)
            separated += mass * max(sep, 0)
    assert np.max(abs(charge - p[:, None])) < 1e-12 and abs(total - 1) < 1e-12
    upper = 4 * ALPHA * v / (1 - v)
    t = (2 * v) ** 2
    upper += 2 * (t + (1 + t) * log(1 + t) - t * log(t))
    assert direct <= diagonal + 2e-12 <= separated + 4e-12 < upper
    return direct, diagonal, separated


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    constants()
    budgets()
    results = [measurement(v, i) for v in (0.0002, 0.01, 0.1, 0.5) for i in range(8)]
    assert any(
        diagonal > direct + 1e-5 and separated > diagonal + 1e-5
        for direct, diagonal, separated in results
    )
    print(
        "32 complete four-site Kraus checks with quantum reference and feedback passed"
    )
