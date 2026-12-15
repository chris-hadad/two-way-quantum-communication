"""Original cut and orientation enumeration. Run with one BLAS thread."""

import itertools as it
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


sites = tuple(range(5))
edges = list(it.combinations(sites, 2))
cuts = [set(c) for size in (1, 2) for c in it.combinations(sites, size)]
swap = (1, 0, 2, 3, 4)
flip = (0, 1, 2, 4, 3)
perm23 = (0, 1, 3, 2, 4)


def prep(k):
    return [[0, 8, 4], [1, 13, 7]][k] if k < 2 else None


def weight(k, a):
    i, j = edges[a]
    return (
        prep(k)[(i >= 2) + (j >= 2)]
        if k < 2
        else 2
        if j == 4
        else 3
        if i < 2 <= j
        else 0
    )


def orbits(k, mode):
    # Allowed group generators on sites act on both the edge and cut lists.
    # The coordinate permutation group is applied after these local actions.
    actions = [sites, swap]
    if "f" in mode:
        actions += [tuple(p[i] for i in perm23) for p in actions]
    glob = [sites, flip] if k != 2 and mode in ("early", "late") else [sites]

    def maps(lst):
        ids = np.arange(len(lst))
        local = ids.copy()
        keys = {tuple(sorted(v)): j for j, v in enumerate(lst)}

        def act(p):
            return np.array([keys[tuple(sorted(p[i] for i in v))] for v in lst])

        for p in actions:
            local = np.minimum(local, act(p))
        n = len(lst)

        def pack(mat):
            x, y, z = np.sort(mat, axis=0)
            return x * n * n + y * n + z

        tuples = np.array(list(it.product(range(n), repeat=3))).T
        rep = np.minimum.reduce([pack(local[act(p)[tuples]]) for p in glob])
        return rep, tuples.T

    a, aa = maps(edges)
    c, cc = maps(cuts)
    return a, aa, c, cc


def prior(k, mode, sign):
    w = np.array([weight(k, a) for a in range(10)])
    p = w / w.sum()
    f = np.array([1, 1, -1, -1, 0])
    g = np.array([1, 1, -1, 0, -1])
    a = np.array(edges)
    X = a[
        np.array(list(it.product(range(10), repeat=3)))[:, None, :],
        np.array(list(it.product(range(2), repeat=3)))[None, :, :],
    ]
    E = a[
        np.array(list(it.product(range(10), repeat=3)))[:, None, :],
        1 - np.array(list(it.product(range(2), repeat=3)))[None, :, :],
    ]
    u = f[X].prod(axis=2)
    v = g[X].prod(axis=2)
    phi = (2 + sign * (2 * u if "f" in mode else 2 * v if "g" in mode else u + v)) / 4
    r = np.concatenate((phi, 1 - phi), axis=1) / 8 if "early" in mode else phi / 8
    ev = E @ np.array([25, 5, 1])
    ev = np.concatenate((ev, 125 + ev), axis=1) if "early" in mode else ev
    pa = (p[:, None, None] * p[None, :, None] * p[None, None, :]).reshape(-1)
    return pa, r, ev


def setup(k, mode, sign=1):
    a, aa, c, cc = orbits(k, mode)
    p, r, e = prior(k, mode, sign)
    w = r.sum(axis=1)
    p = p * w
    r = r / np.where(w == 0, 1, w)[:, None]
    bycut = [
        [
            i
            for i, (x, y) in enumerate(edges)
            if (x in C) != (y in C) and weight(k, i) > 0
        ]
        for C in cuts
    ]
    ai = []
    ci = []
    for cut in np.unique(c):
        for A in it.product(*(bycut[z] for z in cc[cut])):
            j = A[0] * 100 + A[1] * 10 + A[2]
            if p[j] > 0:
                ai.append(j)
                ci.append(cut)
    ai = np.array(ai)
    ci = np.array(ci)
    ix, iy = np.nonzero(r[ai])
    v = r[ai[ix], iy]
    key = ci[ix] * 250 + e[ai[ix], iy]
    uniq, jy = np.unique(key, return_inverse=True)
    au, aix = np.unique(a[ai], return_inverse=True)
    cu, cix = np.unique(ci, return_inverse=True)
    rhs = np.bincount(a, p)[au]
    assert np.isclose(rhs.sum(), p.sum())
    return dict(
        ai=ai,
        ci=ci,
        ix=ix,
        jy=jy,
        v=v,
        au=au,
        aix=aix,
        cu=cu,
        cix=cix,
        rhs=rhs,
        uniq=uniq,
    )


def grad(t, d):
    ix, jy, v = d["ix"], d["jy"], d["v"]
    z = t[ix] * v
    y = np.bincount(jy, z)
    return np.bincount(ix, v * np.log(y[jy] / z))


def initial(d):
    a = d["aix"]
    return (d["rhs"] / np.bincount(a))[a]


def stats(t, d, g=None):
    a, h, b = d["aix"], d["rhs"], d["cix"]
    if g is None:
        g = grad(t, d)
    hi = np.full(len(h), -np.inf)
    np.maximum.at(hi, a, g)
    mass = np.bincount(b, t)
    return (
        float(t @ g) / np.log(2),
        float(h @ hi) / np.log(2),
        sum(mass > 1e-6),
        sum(mass > 1e-13),
        min(t),
    )


def solve(d, niter=250, alpha=1.65, verbose=False):
    import time

    t = initial(d)
    a = d["aix"]
    h = d["rhs"]
    if verbose:
        print(
            "variables, entries, constraints, cuts",
            len(t),
            len(d["v"]),
            len(h),
            len(d["cu"]),
        )
    start = time.monotonic()
    for itn in range(niter + 1):
        g = grad(t, d)
        if verbose and itn in [1, 5, 10, 25, 50, 100, 250, 500, 1000, niter]:
            print(itn, *stats(t, d, g), time.monotonic() - start, flush=True)
        if itn == niter:
            break
        t = t * np.exp(alpha * g)
        t = np.maximum(t, 1e-240)
        t *= (h / np.bincount(a, t))[a]
    return t, g
