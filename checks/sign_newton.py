"""Small active-cut Newton pilot, followed by all-cut score updates."""

import numpy as np
from sign_cells import grad

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def blocks(d):
    out = []
    n = len(d["au"])
    for c in range(len(d["cu"])):
        i = np.flatnonzero(d["cix"] == c)
        u, v = np.searchsorted(d["ix"], [i[0], i[-1] + 1])
        _, j = np.unique(d["jy"][u:v], return_inverse=True)
        B = np.zeros((len(i), j.max() + 1))
        B[d["ix"][u:v] - i[0], j] = d["v"][u:v]
        assert np.allclose(B.sum(axis=1), 1)
        M = np.eye(n)[d["aix"][i]]
        out.append((i, B, M))
    return out


def newton(t, d, active, bl, ridge=1e-6):
    n = len(d["au"])
    k = len(active)
    sch = np.zeros((n + k, n + k))
    rt = np.zeros(n + k)
    rec = []
    # Separate each cut block into its mass and its normalized distribution.
    # Eliminate distribution increments first, leaving the smaller system
    # in orbit multipliers and cut mass increments.
    for a, c in enumerate(active):
        i, B, M = bl[c]
        z = t[i]
        w = z / z.sum()
        y = w @ B
        gradpart = (
            B @ np.log(y) - np.log(w) - (B * np.log(np.where(B > 0, B, 1))).sum(axis=1)
        )
        T = np.sqrt(z)
        R = T[:, None] * M
        W = np.sqrt(w)
        P = (
            np.eye(len(z)) * (1 + ridge)
            - (W[:, None] * B / y) @ (B.T * W)
            + np.outer(W, W)
        )
        RR = np.column_stack((R, T * gradpart))
        RR -= np.outer(W, W @ RR)
        UU = np.linalg.solve(P, RR)
        UU -= np.outer(W, W @ UU)
        sch[:n, :n] += R.T @ UU[:, :n]
        rt[:n] += R.T @ UU[:, n]
        sch[n + a, :n] = w @ M
        sch[:n, n + a] = w @ M
        sch[n + a, n + a] = -ridge / z.sum()
        rt[n + a] = w @ gradpart
        rec.append((i, T, UU, w))
    sol = np.linalg.solve(sch, rt)
    lam = sol[:n]
    delta = np.zeros_like(t)
    for a, (i, T, UU, w) in enumerate(rec):
        delta[i] = T * (UU[:, n] - UU[:, :n] @ lam) - w * sol[n + a]
    return lam, delta


def balance(t, d):
    a = d["aix"]
    t *= (d["rhs"] / np.bincount(a, t))[a]
    return t


def polish(t, d, limit=100, verbose=False, rounds=12, warm=None):
    a = d["aix"]
    b = d["cix"]
    h = d["rhs"]
    bl = blocks(d)
    mass = np.bincount(b, t)
    active = np.flatnonzero(mass > 1.0e-6).tolist()
    z = t.copy() if warm is None else warm.copy()
    t = t.copy()
    t[mass[b] <= 1.0e-6] = 0
    balance(t, d)
    for j in range(limit):
        lam, delta = newton(t, d, active, bl, 1e-8)
        i = np.where(t > 0, delta / np.where(t > 0, t, 1), np.inf).argmin()
        step = min(1.0, -0.999999 * t[i] / delta[i]) if delta[i] < 0 else 1.0
        t += step * delta
        mass = np.bincount(b, t)
        if verbose:
            print(
                "newton",
                j,
                len(active),
                lam @ h / np.log(2),
                mass[active].min(),
                step,
                np.max(abs(delta)),
            )
        if step < 1 and mass[b[i]] < 1e-6:
            active.remove(b[i])
            t[b == b[i]] = 0
        balance(t, d)
        if max(abs(delta)) < 1e-11:
            break
    # Update every potential cut, including those of zero primal mass.
    z[t > 0] = t[t > 0]
    z /= np.bincount(b, z)[b]
    for j in range(60):
        r = grad(z, d) - lam[a]
        z *= np.exp(1.65 * r)
        z /= np.bincount(b, z)[b]
        if j in (1, 10, 20, 50, 59):
            hi = np.full(len(h), -np.inf)
            np.maximum.at(hi, a, r)
            if verbose:
                print(
                    "check",
                    j,
                    (hi + lam) @ h / np.log(2),
                    np.max(r),
                    np.argmax(r),
                    b[np.argmax(r)],
                )
    r = grad(z, d) - lam[a]
    violation = np.bincount(b, z * r)
    if verbose:
        print("resid", np.max(violation))
    if np.max(violation) > 1e-10 and rounds > 0:
        c = np.argmax(violation)
        if c not in active:
            t[b == c] = z[b == c] * 1e-4
            return polish(balance(t, d), d, limit, verbose, rounds - 1, z)
    return t, z
