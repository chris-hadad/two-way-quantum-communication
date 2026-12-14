"""Small deterministic amplitude and entropy checks for the product-effects bound."""
from itertools import combinations, product
from math import log
import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np  # noqa: E402


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=2e-12)


def H(p):
    v = p[p > 0]
    return -float(v @ np.log(v))


def D(p, q):
    used = p > 0
    assert np.all(q[used] > 0)
    return float(p[used] @ np.log(p[used] / q[used]))


def conditional(joint):
    mass = joint.sum(axis=1, keepdims=True)
    return np.divide(joint, mass, out=np.zeros_like(joint), where=mass > 0)


def alphabet(n):
    sites = range(5)
    return list(product(combinations(sites, 2), repeat=n)), list(product(sites, repeat=n))


def amplitude(n, p, pairs, words):
    tensor = np.zeros((len(pairs), len(words), len(words)))
    for i, a in enumerate(pairs):
        for sides in product(range(2), repeat=n):
            x = tuple(edge[s] for edge, s in zip(a, sides))
            e = tuple(edge[1 - s] for edge, s in zip(a, sides))
            tensor[i, words.index(x), words.index(e)] = np.sqrt(p[i] / 2**n)
    return tensor


def reduction(psi, axis):
    matrix = np.moveaxis(psi, axis, 0).reshape(psi.shape[axis], -1)
    rho = matrix @ matrix.T
    close(rho, np.diag(np.diag(rho)))
    spectrum = np.linalg.eigvalsh(rho)
    close(spectrum, np.sort((psi**2).sum(axis=tuple(i for i in range(3) if i != axis))))
    return H(spectrum)


def run(name, n, prior, effects):
    pairs, words = alphabet(n)
    p = np.array(prior, dtype=float)
    p /= p.sum()
    psi = amplitude(n, p, pairs, words)
    Q = np.stack([np.outer(alpha, beta) for alpha, beta, _ in effects])
    assert np.all(Q >= 0)
    close(Q.sum(axis=0), 1)
    awt = np.zeros_like(Q, dtype=float)
    xwe = np.zeros((len(words),) * 3)
    paid = extra = 0.0
    leaves = []
    for t, (_, _, cut) in enumerate(effects):
        branch = psi * np.sqrt(Q[t, :, :, None])
        mass = (branch**2).sum()
        if not mass:
            continue
        branch /= np.sqrt(mass)
        a, x, e = [reduction(branch, axis) for axis in range(3)]
        prob = branch**2
        ax, ae, xe = prob.sum(2), prob.sum(1), prob.sum(0)
        if cut is not None:
            for i in np.where(ae.sum(1) > 0)[0]:
                assert all((left in side) != (r in side) for (left, r), side in zip(pairs[i], cut))
            credit = H(xe) - e
        else:
            credit = max(0, a - e, x - e)
        if credit > 1e-13 or cut is not None:
            kernel = conditional(xe.T)
            aw = ae @ kernel
            xwe_t = np.einsum("xe,ew->xwe", xe, kernel)
        else:
            aw = ax
            xwe_t = np.eye(len(words))[:, :, None] * xe[:, None, :]
        close(xwe_t.sum(0), xe)
        close(xwe_t, xwe_t.swapaxes(0, 1))
        delta = H(aw) - H(ax) - credit
        assert delta >= -2e-12
        if cut is not None:
            close(delta, 0)
        paid += mass * credit
        extra += mass * delta
        awt[t] = mass * aw
        xwe += mass * xwe_t
        leaves.append((t, mass, a, x, e, credit))
    aw = awt.sum(0)
    close(aw.sum(1), p)
    close(xwe.sum(0), (psi**2).sum(0))
    close(xwe, xwe.swapaxes(0, 1))
    divergence = D(aw, np.broadcast_to(p[:, None] / len(words), aw.shape))
    posterior = D(awt, aw[None] * Q)
    cap = n * log(5 / 2) - divergence
    close(cap, paid + posterior + extra)
    print(f"{name:24s} Y={paid:.9f} cap={cap:.9f} posterior={posterior:.9f} local={extra:.9f}")
    return leaves, aw


def main():
    pairs, words = alphabet(1)
    all_a, all_x = np.ones(10), np.ones(5)
    identity = [(all_a, all_x, None)]
    leaves, _ = run("point", 1, np.eye(10)[0], identity)
    close(leaves[0][-1], 0)
    leaves, _ = run("uniform", 1, all_a, identity)
    close(leaves[0][-1], log(2))
    run("deterministic Bob", 1, 10. ** -np.arange(10), [(all_a, b, None) for b in np.eye(5)])
    run("deterministic Alice", 1, all_a, [(a, all_x, None) for a in np.eye(10)])
    almost_star = [1 if 0 in a[0] else .01 for a in pairs]
    beta = np.array([.25, 1, 1, 1, 1])
    leaves, _ = run("forward dominates", 1, almost_star,
                    [(all_a, beta, None), (all_a, 1 - beta, None)])
    _, _, a, x, e, _ = leaves[0]
    assert x > max(a, e)

    triangle = [max(a[0]) < 3 for a in pairs]
    leaves, _ = run("triangle raw", 1, triangle, identity)
    close(leaves[0][-1], 0)
    alpha = np.array([0 in a[0] for a in pairs], dtype=float)
    beta = np.array([0, 1, 1, 0, 0])
    leaves, _ = run("triangle refined", 1, triangle,
                    [(alpha, beta, None), (alpha, 1 - beta, None), (1 - alpha, all_x, None)])
    close(leaves[0], (0, 1 / 3, log(2), log(2), 0, log(2)))

    cuts = []
    for k in (2, 3):
        for S in combinations(range(5), k):
            alpha = np.array([len(set(a[0]) & set(S)) == 1 for a in pairs]) / 6
            beta = [x[0] in S for x in words]
            cuts.append((alpha, beta, (S,)))
    leaves, aw = run("20 cuts", 1, all_a, cuts)
    paid = sum(row[1] * row[-1] for row in leaves)
    close(paid, log(6) / 2)
    close(conditional(aw)[0], [5/24, 5/24, 7/36, 7/36, 7/36])
    joint = amplitude(1, all_a / 10, pairs, words)**2
    aw0 = joint.sum(1) @ conditional(joint.sum(0).T)
    close(conditional(aw0)[0], [1/8, 1/8, 1/4, 1/4, 1/4])
    cap0 = H(aw0) - H(all_a / 10) - log(2)
    assert cap0 < paid
    print(f"Terminal-blind independent resampling fails by {paid - cap0:.9f}")

    physical_only = np.stack([np.outer([i in a[0] for a in pairs], np.arange(5) != i)
                              for i in range(5)])
    close(physical_only.sum(0), np.where(joint.sum(2) > 0, 1, 2))
    bad = 0
    for Q in physical_only:
        branch = np.sqrt(joint * Q[:, :, None])
        mass = (branch**2).sum()
        branch /= np.sqrt(mass)
        bad += mass * (reduction(branch, 0) - reduction(branch, 2))
    close(bad, log(4))
    assert bad > log(5 / 2)
    print(f"Physical-only completeness fails by {bad - log(5/2):.9f}")

    pairs, words = alphabet(2)
    side = {0, 1}
    prior = [2 + (a[0] == a[1]) * 7 if all(len(side & set(edge)) == 1 for edge in a)
             else 0 for a in pairs]
    leaves, _ = run("correlated unrefined cut", 2, prior, [(np.ones(100), np.ones(25), (side, side))])
    assert leaves[0][-1] > 0
    rng = np.random.default_rng(814)
    a0, b0 = rng.random(100), rng.random(25)
    effects = [(a, b, None) for a in [a0, 1 - a0] for b in [b0, 1 - b0]]
    effects.append((np.zeros(100), np.ones(25), None))
    run("correlated filters", 2, rng.lognormal(0, 1.5, 100), effects)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
