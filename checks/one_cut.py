"""Free input in the physical edge and lost-word coordinates."""

from itertools import combinations, product
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


V = range(5)
A = list(combinations(V, 2))
C = list(combinations(V, 1)) + A
F = np.array([1, 1, -1, -1, 0])
G = np.array([1, 1, -1, 0, -1])
trip = np.array(list(product(range(10), repeat=3)))
occ = np.array(A)[trip]
ori = np.array(list(product(range(2), repeat=3)))
x = np.take_along_axis(occ[:, None, :, :], ori[None, :, :, None], axis=3)[:, :, :, 0]
lost = np.take_along_axis(occ[:, None, :, :], 1 - ori[None, :, :, None], axis=3)[
    :, :, :, 0
]
e = lost @ np.array([1, 5, 25])
pattern = np.prod(F[x], axis=2) + np.prod(G[x], axis=2)
H = np.stack([2 + pattern, 2 - pattern], axis=0)
N = H.sum(axis=2)
warmcuts = [[a for a, (i, j) in enumerate(A) if (i in c) != (j in c)] for c in C]


def edges(c):
    return np.array(
        [100 * i + 10 * j + third for i, j, third in product(*(warmcuts[j] for j in c))]
    )


best = (5, 5, 5)
base = edges(best)


def onecut():
    w = np.ones(len(base)) / len(base)
    r = H[:, base] / 32
    ky = e[base].ravel()
    for _ in range(160):
        ex = []
        for B in r:
            z = B * w[:, None]
            y = np.bincount(ky, z.ravel(), minlength=125)
            den = np.where(z > 0, z, 1)
            ratio = np.where(z > 0, y[e[base]] / den, 1)
            ex.append(np.sum(B * np.log(ratio), axis=1))
        ex = np.array(ex)
        val = ex.sum(axis=0)
        if max(val) - min(val) < 1e-14:
            break
        w *= np.exp(1.5 * (val - val.mean()))
        w /= w.sum()
    R = val @ w
    return w, R, ex


def reps():
    actions = []
    for f in (False, True):
        local = []
        for s in (False, True):
            p = [int(s), 1 - int(s), 2, 3 + int(f), 4 - int(f)]
            local.append([C.index(tuple(sorted(p[i] for i in c))) for c in C])
        actions.append(np.min(local, axis=0))
    return sorted(
        {
            min(tuple(sorted(act[list(z)])) for act in actions)
            for z in product(range(15), repeat=3)
        }
    )


def data(s):
    row = []
    cut = []
    for k, c in enumerate(reps()):
        for a in edges(c):
            if N[s, a]:
                row.append(a)
                cut.append(k)
    row = np.array(row)
    cut = np.array(cut)
    i, j = np.nonzero(H[s, row])
    ev = cut[i] * 125 + e[row[i], j]
    r = H[s, row[i], j] / N[s, row[i]]
    return row, cut, i, ev, r


def update(d, lam, n):
    row, cut, i, ev, r = d
    z = np.ones(len(row))
    for _ in range(n):
        event = r * z[i]
        y = np.bincount(ev, event)
        ent = np.bincount(i, r * np.log(y[ev] / event))
        res = ent - lam[row]
        z *= np.exp(1.55 * res)
        z /= np.bincount(cut, z)[cut]
    return z, res
