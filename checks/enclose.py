"""Integer enclosure of the four-rotation overlap for all block lengths.

Complex centers are pairs of signed 64-bit integers in units 2^-50. Each array
has a common absolute error radius in those units. Costs and the analytic tail
are proved in ../proof/tangent.md. The calculation uses integer operations.
"""

from math import isqrt

import numpy as np

Q = 1 << 50
MASK = (1 << 25) - 1


def ceilratio(num, den):
    return -(-num // den)


def mul(x, y):
    """floor(x*y/2^50) via 25-bit limbs, including negative arguments."""
    a, b = x >> 25, x & MASK
    c, d = y >> 25, y & MASK
    return a * c + ((a * d + b * c + ((b * d) >> 25)) >> 25)


class Ball:
    """Every entry differs from its center in complex modulus by at most e/Q."""

    def __init__(self, x, y, e=0):
        self.x = np.asarray(x, dtype=np.int64)
        self.y = np.asarray(y, dtype=np.int64)
        self.e = e
        self.m = int(np.max(abs(self.x) + abs(self.y)))
        assert type(e) is int and e >= 0 and 0 <= self.m <= 64 * Q

    def __getitem__(self, key):
        return Ball(self.x[key], self.y[key], self.e)

    def swap(self):
        return Ball(self.x.swapaxes(-1, -2), self.y.swapaxes(-1, -2), self.e)

    def reshape(self, *shape):
        return Ball(self.x.reshape(*shape), self.y.reshape(*shape), self.e)

    def __neg__(self):
        return Ball(-self.x, -self.y, self.e)

    def __add__(self, b):
        return Ball(self.x + b.x, self.y + b.y, self.e + b.e)

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        err = ceilratio(self.m * b.e + self.e * b.m + self.e * b.e, Q) + 4
        return Ball(
            mul(self.x, b.x) - mul(self.y, b.y),
            mul(self.x, b.y) + mul(self.y, b.x),
            err,
        )

    def __matmul__(self, b):
        k = self.x.shape[-1]
        assert k == b.x.shape[-2]
        return total(self[..., :, j, None] * b[..., None, j, :] for j in range(k))

    def div(self, n):
        assert isinstance(n, int) and 0 < n <= 64
        return Ball(self.x // n, self.y // n, ceilratio(self.e, n) + 2)


def const(z):
    # Only small Gaussian integers enter here. Check conversion before scaling.
    v = np.asarray(z)
    x, y = v.real.astype(np.int64), v.imag.astype(np.int64)
    assert np.all(x == v.real) and np.all(y == v.imag) and np.max(abs(x) + abs(y)) <= 64
    return Ball(x * Q, y * Q)


def total(it):
    it = iter(it)
    return sum(it, next(it))


def pack(items):
    return Ball(
        np.stack([x.x for x in items]),
        np.stack([x.y for x in items]),
        max(x.e for x in items),
    )


def radical(n):
    return Ball(isqrt(n * Q * Q), 0, 1)


def setup():
    r2, r5, r6, r10 = (radical(n) for n in (2, 5, 6, 10))
    p = pack([r10, r10, r5]).div(5)
    u = r2 * const([1, -1, 0]).div(2)
    v = pack([r10, r10, r5 * const(-4)]).div(10)
    g1 = (
        r2 * const([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
        + const([[0, 0, 0], [0, 1, -1j], [0, 1j, -1]])
    ).div(32)
    g3 = (
        r2 * const([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]])
        + const([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
    ).div(32)
    s = r6 * const(np.diag([2, 1, 1])).div(6)
    inverse = r6 * const(np.diag([1, 2, 2])).div(2)
    sylvester = r6 * const([[3, 4, 4], [4, 6, 6], [4, 6, 6]]).div(12)
    z = pack([g1, -g1, g3]) * sylvester
    # All entries of the label basis are real. Start with the v plane.
    gates = []
    for w in (v, u):
        c = total(p[i] * w[i] * z[i] for i in range(3)) @ inverse
        ct = Ball(c.x.T, -c.y.T, c.e)
        a = w[:, None] * p[None, :]
        gates += [
            (a + a.swap(), (c - ct) * const(-1j).div(2)),
            ((a - a.swap()) * const(-1j), (c + ct).div(2)),
        ]
    return s, z, sylvester, p, gates


def series(order=48):
    s, z, sylvester, p, gates = setup()

    # Check the norm bounds used to majorize the series outside degree 48.
    def squared_bound(x):
        return sum(
            (abs(int(u)) + abs(int(v)) + x.e) ** 2
            for u, v in zip(x.x.flat, x.y.flat, strict=True)
        )

    assert all(squared_bound(z[i]) * 1000**2 < (93 * Q) ** 2 for i in range(3))
    for (_, gen), cap in zip(gates, (10, 51, 22, 146), strict=True):
        square = gen @ gen
        assert squared_bound(square @ square) * 1000**8 < Q**2 * cap**8
    # Coefficients of the three positive roots.
    roots = [pack([s] * 3), z]
    for j in range(2, order + 3):
        roots.append(-sylvester * total(roots[k] @ roots[j - k] for k in range(1, j)))
    # Keep exactly the paths surviving the two consecutive pairs of planes.
    cols = p[None, :, None]
    unitary = [const(np.eye(3)[None])] + [const(np.zeros((1, 3, 3)))] * (order + 2)
    signs = const([-1j, 0, 1j])[:, None, None]
    last = np.array([1])
    for idx, (label, gen) in enumerate(gates):
        proj = label @ label
        terms = pack(
            [(proj - label).div(2), const(np.eye(3)) - proj, (proj + label).div(2)]
        )
        paths = np.array(
            [
                [(idx == 2 or ((prev == 0) == (k == 0))) for k in (-1, 0, 1)]
                for prev in last
            ]
        )
        last = np.broadcast_to([-1, 0, 1], paths.shape)[paths]
        cols = (terms @ cols[:, None])[paths]
        rot = [const(np.tile(np.eye(3), (3, 1, 1)))]
        for j in range(1, order + 3):
            rot.append(((signs * gen) @ rot[-1]).div(j))
        unitary = [
            total(rot[k] @ unitary[j - k][:, None] for k in range(j + 1))[paths]
            for j in range(order + 3)
        ]
    assert cols.x.shape == (20, 3, 1)
    label = cols[..., 0]
    weight = (
        label[:, None, None, :]
        * label.swap()[None, :, :, None]
        * p[None, :, None, None]
        * p[None, None, None, :]
    ).reshape(60, 60)
    xs = [
        total(unitary[k][:, None] @ roots[j - k] for k in range(j + 1)).reshape(
            60, 3, 3
        )
        for j in range(order + 3)
    ]
    ym = [x.swap().reshape(60, 9).swap() for x in xs]
    xm = [x.reshape(60, 9) for x in xs]
    # F_0=1, F_1=0 exactly by centering. [t^j] log F from F' = F (log F)'.
    f = [const(1), const(0)]
    log = [const(0), const(0)]
    for j in range(2, order + 3):
        f.append(total(xm[k] @ ym[j - k] for k in range(j + 1)))
        tail = sum((const(k) * log[k] * f[j - k] for k in range(2, j - 1)), const(0))
        log.append(f[j] - tail.div(j))
    # exp(log F/t^2) via the differentiated exponential.
    assert 5 * (log[2].m + log[2].e) < Q
    exp0 = const(1)
    for k in reversed(range(1, 21)):
        exp0 = const(1) + (log[2] * exp0).div(k)
    # Scalar Taylor tail < 1/Q whenever the enclosed modulus is below 1/5.
    exponential = [Ball(exp0.x, exp0.y, exp0.e + 1)]
    for j in range(1, order + 1):
        exponential.append(
            total(
                const(k) * log[k + 2] * exponential[j - k] for k in range(1, j + 1)
            ).div(j)
        )
    bounds = []
    for j, x in enumerate(exponential):
        prod = weight * x
        center = 2 * int(j == 0) * Q - 2 * sum(map(int, prod.x.flat))
        radius = 2 * 3600 * prod.e
        bounds.append(abs(center) + radius)
        if j == 0:
            assert (
                20 * Q < (center - radius) * 10**6
                and (center + radius) * 10**6 < 21 * Q
            )
    print("Numerator", sum(bounds), "over", Q)
    assert order == 48 and sum(bounds) * 10**6 < 59 * Q
    assert 120 * 2**49 * 10**7 < 3 * 3**49
    print("Degree 48 on 3,600 cross terms. Tail below 0.0000003.")
    print("Squared distance below 0.00006. Ideal full trace error below 0.0155.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    series()
