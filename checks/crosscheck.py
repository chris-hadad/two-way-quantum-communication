"""Cross-check the independent resolvent, physical cost witness and resource rules."""

from fractions import Fraction
from math import ceil, comb, cos, exp, isqrt, lgamma, log, log2, pi, sin, sqrt

import numpy as np

from physical import D, H, K, P, Family, adj, close, power, spectral


def correction():
    # Integrate the independent formula column by column on the actual qutrit data.
    # Use the original full relative stack, before the general approximation step.
    for n in (1, 2):
        f = Family(n)
        tau = power(D, n)
        diag = np.diag(tau)
        root = np.sqrt(tau)
        stack = f.col @ np.diag(1 / np.sqrt(diag))
        bmat = adj(stack) @ stack
        b = float(np.linalg.eigvalsh(bmat).max()) * 1.01
        c = np.eye(f.r) - bmat / b
        q = np.linalg.norm(c, 2)
        assert q < 0.2
        grid = 128
        t = np.tan((np.arange(grid) + 0.5) * pi / (2 * grid)) ** 2
        out = np.zeros_like(c)
        for j, weight in enumerate(diag):
            v = np.broadcast_to(np.eye(f.r)[:, j], (grid, f.r))
            z = v.copy().astype(complex)
            step = 1 / (1 + t[:, None] * weight / diag)
            for _ in range(24):
                v = (v @ c.T) * step
                z += v
            out[:, j] = z.mean(axis=0) / sqrt(b)
        expected = root @ spectral(f.source, lambda a: 1 / np.sqrt(a))
        close(out, expected)
        close(stack @ out, f.polar())
        lost, err, _ = f.check(stack @ out)
        assert err + lost < 2e-11
        wrong = f.check(stack @ spectral(bmat, lambda x: 1 / np.sqrt(x)))[1]
        assert wrong > 1e-5
        print(
            f"N={n} resolvent mismatch={np.linalg.norm(out - expected):.2e} "
            f"polar of relative stack alone error={wrong:.9f}"
        )


def lower(n):
    # Project on the qubit comparison vector, leaving a coefficient matrix on F' E.
    ld, lf = np.diag([0.75, 0.25]), D
    z = np.diag([4, -4])
    t = 1 / sqrt(n)
    residuals, env = [], []
    for h, sign in zip([H, K], [1, -1], strict=True):
        data = ld + sign * t * z
        state = np.kron(data, lf) + t / 2 * np.kron(ld, h)
        assert np.linalg.eigvalsh(state).min() >= 1 / 64
        y = spectral(state, np.sqrt).T.reshape(2, 3, 2, 3)
        env.append(np.einsum("abcd,abce->de", y.conj(), y))
        close(env[-1], lf + t / 2 * h.T)
        close(np.einsum("abcd,abed->ce", y, y.conj()), data)
        residuals.append(np.einsum("abcd,ac->bd", y, np.sqrt(data)))
    comm = env[0] @ env[1] - env[1] @ env[0]
    assert abs(comm[0, 1]) >= t / 64 - 9 * t * t / 512
    test = sum(np.vdot(u, v) ** n for u in residuals for v in residuals).real / 4
    assert 241 / 256 < test <= 1 + 2e-11
    m, ell = n // 4, isqrt(4 * n)
    assert comb(n, m) >= 3**ell * comb(n, m - ell)
    print(
        f"N={n} coupled target probability={test:.9f} "
        f"threshold={ell * log2(3):.6f} ebits"
    )


def stocks():
    for n in (1, 2, 3, 31, 97, 1024, 2**42):
        for g, c, d in ((1, 1, 1), (6, 32, 3), (9, 5, 2)):
            r = g * (d * d * c) ** 2 * n
            m = 4 * d * d * r * g * n
            theta = c / (4 * r * sqrt(n))
            ell = g * c * d * d * sqrt(n)
            close(m * theta / ell, 1)
            j = ceil(-log2(theta))
            ms = [(2 * m + (1 << k) - 1) >> k for k in range(j + 1)]
            angles = [2**k * theta for k in range(j)]
            entropy = sum(
                4 * count * log2(abs(cos(a)) ** 1.5 + abs(sin(a)) ** 1.5)
                for count, a in zip(ms[:-1], angles, strict=True)
            )
            assert (
                entropy <= 42 * ell + 10
                and ceil(43 * ell + 10) + 2 * ms[-1] <= 47 * ell + 13
            )
    assert 20 * (47 * 1728 * 2**21 + 13) <= 2**42
    assert (20 * 121680 * 68**2) ** 2 < 2**67
    assert 2 * (
        Fraction(31, 32) - (1 - Fraction(31, 64) * Fraction(31, 128))
    ) == Fraction(705, 4096)
    assert 2 * (Fraction(241, 256) - Fraction(225, 256)) == Fraction(1, 8)
    print("21 stock checks, two thresholds and both trace gaps passed")


def steering():
    # Two noncommuting marginals of unequal ranks, with conditional output coherence.
    v = np.array([1, 2j, -1]) / sqrt(6)
    tau = np.outer(v, v.conj())
    mean = (tau + D) / 2
    root = spectral(mean, np.sqrt)
    inv_t = np.linalg.inv(root.T)
    first = tau.T @ inv_t / sqrt(2)
    second = np.sqrt(D).T @ inv_t / sqrt(2)
    close(adj(first) @ first + adj(second) @ second, np.eye(3))
    close(first @ root.T, tau.T / sqrt(2))
    close(second @ root.T, np.sqrt(D).T / sqrt(2))
    assert np.linalg.norm(first @ root - tau.T / sqrt(2)) > 0.1
    family = Family(3)
    p = 0.5
    for prior, goal in zip((H, -H, K), family.ys, strict=True):
        zeta = np.eye(3) / 3 + prior / sqrt(3)
        op = sqrt(3 * p) * spectral(zeta, np.sqrt).T
        assert np.linalg.norm(op, 2) < 1
        original = family.v0 @ np.sqrt(D)
        close(np.kron(op, np.eye(3)) @ original, sqrt(p) * goal)
    close(sum(P), 1)
    print("Unequal supports, complex steering and wrong transpose checked")


def refined_cost():
    """Check the coherent weight translation in the vanishing-error argument."""
    for n in (1024, 1031, 4096, 16384, 65536, 262144):
        # Shift amplitudes of the pure comparison coherently.
        s = sqrt(n)
        q, high = 0.25 - 4 / s, 0.25 + 4 / s
        shift = round((high - q) * n)
        first, last = ceil(n * q - n**0.625), int(n * q + n**0.625)
        assert 0 <= first <= last <= n - shift
        # Largest binomial ratio is at the first weight in the window.
        price = ceil(
            sum(log2((n - j + 1) / j) for j in range(first + 1, first + shift + 1))
        )

        def mass(x, k):
            return exp(
                lgamma(n + 1)
                - lgamma(k + 1)
                - lgamma(n - k + 1)
                + k * log(x)
                + (n - k) * log(1 - x)
            )

        bc = sum(
            sqrt(mass(q, k) * mass(high, k + shift)) for k in range(first, last + 1)
        )
        assert 0 < bc < 1
        print(
            f"N={n} low shift={shift} price/sqrt(N)={price / s:.6f} "
            f"unconditioned window affinity={bc:.8f}"
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    correction()
    for size in (1024, 1031, 1156, 4096, 16384):
        lower(size)
    stocks()
    steering()
    refined_cost()
