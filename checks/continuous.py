"""Adverse continuous tests on dense vectors of a complete three-signal measurement."""

import os
from fractions import Fraction as Q
from itertools import combinations, product
from math import log

if not __debug__:
    raise SystemExit("Enable assertions.")
for lib in (
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[lib] = "1"

import numpy as np  # noqa: E402

TOL = 5e-10
SYMS = list(product(range(5), repeat=3))
EDGES = list(product(combinations(range(5), 2), repeat=3))
IDX = {x: j for j, x in enumerate(SYMS)}


def constants():
    d = Q(".0006")
    z = 64 * d**2
    assert 2**15 * z < 1

    def ln(t):
        y = (t - 1) / (t + 1)
        assert 0 <= y <= Q(1, 3)
        v = sum(2 * y**j / j for j in range(1, 32, 2))
        return v + 2 * y**33 / (33 * (1 - y * y))

    hz = z * (15 * ln(Q(2)) + ln(1 / (2**15 * z))) + (1 - z) * ln(1 / (1 - z))
    assert Q("2.024") ** 2 > Q(8, 5) ** 3
    cost = Q(32, 3) * Q("2.024") * d + 18 * (hz + z)
    assert cost < Q(".01822") < Q(".019772")
    print("Rational upper on perturbation cost", float(cost))


def entropy(p):
    p = np.asarray(p).ravel().real
    assert p.min() > -TOL
    p = p[p > 1e-14]
    p /= p.sum()
    return -p @ np.log(p)


def von_neumann(r):
    return entropy(np.linalg.eigvalsh(r))


def gamma(u):
    if u <= 0 or u >= 1:
        return u
    t = np.sqrt(u)
    return t - u * log(t) - (1 - u) * log(1 + t)


def stress():
    # All 8,000 physical histories. Use normalized local traces, and
    # a star of 64 words at Alice, implementable by the permutation orbit.
    hits = np.array([[IDX[x] for x in product(*s)] for s in EDGES])
    env = np.array(
        [
            [IDX[tuple(sum(d) - k for d, k in zip(s, x))] for x in product(*s)]
            for s in EDGES
        ]
    )
    assert hits.size == 8000 and len(set(zip(hits.ravel(), env.ravel()))) == 8000
    star = [i for i, w in enumerate(EDGES) if all(4 in a for a in w)]
    assert len(star) == 64
    # A physical readout, including the singular directions of both outcomes.
    select = np.argsort([x.count(4) + sum(x) / 100 for x in SYMS], kind="stable")
    weight = np.linspace(1.0, 0.0, 125)[np.argsort(select)]
    xs = np.array(SYMS)
    damping = np.exp(
        1j * (xs[:, 0] * xs[:, 1] + xs[:, 1] * xs[:, 2] + xs[:, 2] * xs[:, 0])
    ) / np.sqrt(125)
    for theta in (0.0, 0.006, 0.70):
        u = np.eye(125) + (np.exp(1j * theta) - 1) * np.outer(damping, damping.conj())
        dist = np.linalg.norm(u - np.eye(125), axis=0).max()
        assert np.max(abs(u.conj().T @ u - np.eye(125))) < TOL
        assert (dist < 0.0006) == (theta < 0.01)
        amp = np.zeros((64, 125, 125), complex)
        norms = []
        for j, v in enumerate(u.T):
            if theta:
                assert np.min(abs(v)) > 1e-7
                for k in range(3):
                    x = np.moveaxis(v.reshape(5, 5, 5), k, 0).reshape(5, 25)
                    assert np.linalg.matrix_rank(x, tol=TOL) > 1
            # Sparse construction of every entry of V*V.
            coeff = v[hits].conj()
            g = np.zeros((125, 125), complex)
            np.add.at(
                g,
                (env[:, :, None], env[:, None, :]),
                coeff.conj()[:, :, None] * coeff[:, None, :],
            )
            norms.append(np.linalg.eigvalsh(g)[-1])
            amp[np.arange(64)[:, None], j, env[star]] = coeff[star] / np.sqrt(64 * 8)
        assert np.max(norms) <= (1 + (8 / 5) ** 1.5 * dist) ** 2 + TOL
        assert np.max(norms) <= (8 / 5) ** 3 + TOL
        average = collision = charge = 0.0
        total = np.zeros((125, 125), complex)
        for b in (weight, 1 - weight):
            effect = (u * b) @ u.conj().T
            total += effect
            assert np.linalg.matrix_rank(effect, tol=TOL) == 124
            y = amp * np.sqrt(b)[None, :, None]
            mass = np.vdot(y, y).real
            y /= np.sqrt(mass)
            probs = np.sum(abs(y) ** 2, axis=0)
            p = probs.sum(axis=1)

            def ent(axis):
                z = np.moveaxis(y, axis, 0).reshape(y.shape[axis], -1)
                return von_neumann(z @ z.conj().T)

            sa, sb, se = map(ent, range(3))
            cond = 0.0
            for j in np.nonzero(p > 1e-14)[0]:
                f = y[:, j, :]
                cond += p[j] * von_neumann(f @ f.conj().T)
            ji, di = sa - cond, se - cond
            assert abs(ji - di - (sa - se)) < TOL
            kl = sum(p[j] * log(p[j] * b.sum() / b[j]) for j in range(125) if b[j])
            extra = p @ np.log(norms) - kl
            assert ji <= log(b.sum() / (8 * mass)) + extra + TOL
            error = 0.0
            for k in range(3):
                for r in range(5**k):
                    row = slice(r * 5 ** (3 - k), (r + 1) * 5 ** (3 - k))
                    w = probs[row].sum()
                    bad = probs[row][xs[row, k, None] == xs[None, :, k]].sum()
                    if w > 0:
                        error += w * gamma(bad / w)
                    collision += mass * bad / 3
            assert entropy(p) + se <= 3 * (log(6) + 0.007) + 18 * (di + error) + TOL
            average += mass * max(0.0, sa - se)
            if sa > se:
                charge += mass * (16 * extra + 18 * error)
        assert np.max(abs(total - np.eye(125))) < TOL
        assert collision <= 64 * dist * dist + TOL
        assert (
            18 * average
            <= 3 * (log(6) + 0.007 + 16 * log(5 / 2)) + 0.00000114 + charge + TOL
        )
        if not theta:
            assert abs(collision) < TOL
        else:
            assert collision > 1e-10 and max(norms) > 1 + 1e-10
        print(
            "Angle, row distance, maximum squared norm, collision, charge, clipped nats",
            *(
                f"{v:.10f}"
                for v in (theta, dist, max(norms), collision, charge, average)
            ),
        )


if __name__ == "__main__":
    constants()
    stress()
