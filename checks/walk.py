"""Normalized finite walk in the laboratory frame."""

from math import ceil, factorial, log2, pi, sqrt

import numpy as np
from physical import D, P, Family, adj, close, power, spectral


def clock(width, mesh, circumference, centered=True):
    m = width * mesh
    w = (np.arange(1 - m, 1) - (0.5 if centered else 0.0)) / mesh
    f = np.sin(0.5 * pi * np.minimum(1, np.minimum(-w, w + width)))
    return f, np.exp(w) * f, 2 * pi * np.fft.fftfreq(circumference * mesh, 1 / mesh)


def products(family, freq, reverse=False, rounded=None, single_site=False):
    """Exact phases of positive square roots. Rounded shifts are comparison only."""

    def phases(d, sign):
        vals, vecs = np.linalg.eigh(d)
        logs = np.log(vals) / 2
        if rounded:
            vecs = power(vecs, family.n)
            logs = np.log(power(np.sqrt(vals[None, :]), family.n).ravel())
            logs = np.rint(logs * rounded) / rounded
        gates = (vecs * np.exp(sign * 1j * freq[:, None, None] * logs)) @ adj(vecs)
        if rounded:
            return gates
        if single_site:
            return gates
        return np.stack([power(x, family.n) for x in gates])

    common = phases(D, 1)
    others = np.stack([phases(d, -1) for d in family.ds], axis=1)
    common = common[:, None]
    return common @ others if reverse else others @ common


def compression(family, width, mesh, circumference, centered=True, **kw):
    # Same bin at input and output. Each diagonal bin block is identical.
    f, g, freq = clock(width, mesh, circumference, centered)
    m, r = len(f), family.r
    kernel = np.fft.ifft(products(family, freq, **kw), axis=0)
    idx = np.arange(m)
    pairs = kernel[idx[:, None] - idx[None, :]]
    pairs *= (g[:, None] * f[None, :])[:, :, None, None, None]
    pairs *= np.sqrt(P)[None, None, :, None, None]
    return pairs.transpose(2, 0, 3, 1, 4).reshape(3 * m * r, m * r)


def phase_sign(t):
    assert t >= 4 and t & (t - 1) == 0
    j = np.arange(t)
    return np.where((4 * j <= t) | (4 * j > 3 * t), 1, -1)


def filtered(s, t):
    # Projecting back onto the initial phase register gives the Fejer mean.
    coeff = 2 * (1 - np.arange(t) / t) * np.fft.fft(phase_sign(t)).real / t
    coeff[0::2] = 0  # Only the input-output corner is retained.
    return np.polynomial.chebyshev.chebval(s, coeff)


def prepare(family, width=4, mesh=4, circumference=16, **kw):
    z = compression(family, width, mesh, circumference, **kw)
    m, r = width * mesh, family.r
    u, sv, vh = np.linalg.svd(z, full_matrices=False)
    assert sv.max() <= 1 + 2e-11
    # Uniform clock on both ends. Summing all identical bins cancels their count.
    left = u.reshape(3, m, r, m * r).sum(axis=1).reshape(3 * r, m * r)
    right = vh.reshape(m * r, m, r).mean(axis=1)

    def output(t):
        return (left * filtered(sv, t)) @ right

    return output


def amplify(op):
    # Pad the return amplitude by one half. Use one forward, one inverse, one forward.
    return op @ (1.5 * np.eye(op.shape[1]) - 0.5 * (adj(op) @ op))


def explicit(family, t=8, width=4, mesh=2, circumference=16, rounded=None):
    """Run the entire walk and phase register with all work retained on small data."""
    f, g, freq = clock(width, mesh, circumference)
    size, bins, r = len(freq), circumference // width, family.r
    rotations = np.tile(np.eye(bins + 1), (size, 4, 1, 1))
    for j in range(size):
        for a in range(4):
            k = 1 + j // len(f)
            s = (g if a else f)[j % len(f)]
            c = sqrt(max(0, 1 - s * s))
            q = rotations[j, a]
            q[0, 0], q[k, 0], q[0, k], q[k, k] = c, s, -s, c

    # The two-level extension on bin, label and dilation bit at Alice.
    p = np.zeros((4, 4))
    p[0, 1:] = p[1:, 0] = np.sqrt(P)
    j0 = np.kron(p, np.diag([0] + [1] * bins))
    # j0 squared is a projection, so its complement is its own positive root.
    b = np.eye(len(j0)) - j0 @ j0
    gate = np.block([[j0, b], [b, -j0]])
    close(gate @ gate, np.eye(len(gate)))
    rel = np.empty((size, 4, r, r), complex)
    rel[:, 0] = np.eye(r)
    rel[:, 1:] = products(family, freq, rounded=rounded)

    def reflection(x):
        y = -x
        y[:, 0, :, 0] *= -1
        return y

    def step(x, inverse=False):
        if inverse:
            x = reflection(x)
        x = np.einsum("klab,kdlbij->kdlaij", rotations, x)
        x = np.fft.fft(x, axis=0, norm="ortho")
        x = np.einsum("klij,kdlbjz->kdlbiz", adj(rel), x)
        x = (gate @ x.reshape(size, len(gate), r * r)).reshape(x.shape)
        x = np.einsum("klij,kdlbjz->kdlbiz", rel, x)
        x = np.fft.ifft(x, axis=0, norm="ortho")
        x = np.einsum("klab,kdlbij->kdlaij", adj(rotations), x)
        return x if inverse else reflection(x)

    y = np.zeros((t, size, 2, 4, bins + 1, r, r), complex)
    y[0, :, 0, 0, 0] = spectral(family.source, np.sqrt) / sqrt(size * t)
    for k in range(1, t):
        y[k] = step(y[k - 1])
    y = np.fft.fft(y, axis=0, norm="ortho")
    y *= phase_sign(t).reshape((t,) + (1,) * (y.ndim - 1))
    y = np.fft.ifft(y, axis=0, norm="ortho")
    for k in range(t):
        for _ in range(k):
            y[k] = step(y[k], inverse=True)
    close(np.linalg.norm(y), 1)
    return y[:, :, 0, 1:, 0].sum(axis=(0, 1)).reshape(3 * r, r) / sqrt(size * t)


def ledger(family, width, mesh, circumference, t):
    # Measure the maximum principal log. Use the rigorous pi cap for the schedule.
    n = family.n
    _, _, freq = clock(width, mesh, circumference)
    relative = products(family, freq, single_site=True)

    def size(unitaries):
        return n * abs(np.angle(np.linalg.eigvals(unitaries))).max()

    steps = ceil(44 * n / 7)
    k = ceil(12 * log2(n + 2))
    count = 2 + 12 * (t - 1)
    bill = 3 * count * steps * k * (2 * ceil(log2(n + 1)) + 4)
    tail = 2 / (2 ** (k + 1) * factorial(k + 1))
    trace_error = 2 * count * steps * sqrt(15 * tail)
    return size(np.stack(family.us)), size(relative), steps, bill, trace_error


def diagnostics():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for rounded in (None, 2):
        family = Family(1)
        measured = explicit(family, rounded=rounded)
        op = prepare(family, mesh=2, rounded=rounded)(8)
        close(measured, op @ spectral(family.source, np.sqrt))
    print("Explicit phase estimate, walk, inverse, returned work and projection agree.")
    for n in (1, 2, 3):
        family = Family(n)
        t = 8192
        end = prepare(family, centered=False)(t)
        mid = prepare(family)(t)
        repaired = amplify(mid)
        for name, op in (("edge", end), ("mid", mid), ("amplified", repaired)):
            loss, err, signal = family.check(op)
            print(
                f"N={n} {name} loss={loss:.9f} norm={err:.9f} "
                f"X={signal.real:.9f} Y={signal.imag:+.9f}"
            )
            assert (err < 0.05) == (name == "amplified")
        if n == 1:
            # On the actual output the failure is on label 3 and contributes zero.
            physical = np.vstack(
                [
                    v @ block
                    for v, block in zip(family.vs, np.split(repaired, 3), strict=True)
                ]
            )
            y = np.kron([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], np.eye(9))
            expectation = np.trace(y @ physical @ family.source @ adj(physical))
            close(signal.imag, expectation)
            assert expectation.real < -0.00028
        # The selector cost counts all three executions and both basis changes.
        a, b, steps, bill, extra = ledger(family, 4, 4, 16, t)
        assert err + extra < 0.05
        reverse = amplify(prepare(family, reverse=True)(t))
        _, wrong, wrong_x = family.check(reverse)
        assert wrong > 0.05 and abs(wrong_x - family.signal) < 0.05
        print(f"Reversed factors norm={wrong:.9f} X={wrong_x.real:.9f}")
        print(
            f"measured maxima times N {a:.8f}, {b:.8f} "
            f"s={steps} Taylor allowance {bill} ebits at T={t}, extra <= {extra:.3g}"
        )


if __name__ == "__main__":
    diagnostics()
