"""Exact nine-row reduction for the disjoint light-edge region."""

from functools import lru_cache
import subprocess
import sys

from qprices import ADJUST, POTENTIALS, TILTS

from rows import ALL, D, EDGES as EDGES, H2, SITES, P, R2, SLOTS, coverage, edge, kernel, mask, relabel, rekey, require


KNOTS = ((60, 40), (70, 30), (70, 0))
T = 4 * D * P


@lru_cache(None)
def node(i):
    k = kernel(*KNOTS[i])
    group = [p for p in ALL if rekey(k, p) == k]
    used = set()

    def f(m, e, u):
        slot = min((mask(m, p), p[e], p[u]) for p in group)
        used.add(slot)
        extra = -9000*k[edge(e, u)] if m == 1 << e else 0
        return extra + POTENTIALS[i].get(slot, 0)

    v = {(m, e, x, u): f(m, e, u) - f(m, e, x) for m, e, x, u in SLOTS}
    require(set(POTENTIALS[i]) <= used, "unused fee")
    require(all(abs(b) <= P//50 for b in v.values()), "price cap")
    return k, v


@lru_cache(None)
def adjustments():
    # R(x,y,j) has denominator 4*P. The centering over j makes rows sum to zero.
    r = {}
    used = set()
    for x in SITES:
        for y in SITES:
            if y == x:
                continue
            a = {}
            for j in SITES:
                if j != x:
                    key = min((p[x], p[y], p[j]) for p in H2)
                    used.add(key)
                    a[j] = ADJUST.get(key, 0)
            for j in a:
                r[x, y, j] = 4*a[j] - sum(a.values())
    require(set(ADJUST) <= used, "unused adjustment")
    return r


def companion(k):
    # Subtract the K-weighted mean over old companion y to preserve stationarity.
    r = adjustments()
    q = {}
    for x, y, j in r:
        offset = sum(k[edge(x, z)]*r[x, z, j] for z in SITES if z != x)
        q[x, y, j] = 4*P*k[edge(x, j)] + D*r[x, y, j] - offset
    for x in SITES:
        for j in SITES:
            if j == x:
                continue
            require(sum(q[x, j, y] for y in SITES if y != x) == T, "companion total")
            require(sum(k[edge(x, y)]*q[x, y, j] for y in SITES if y != x)
                    == T*k[edge(x, j)], "stationarity")
    require(min(q.values()) >= T//50, "companion positivity")
    return list(q.values())


def encode(a, b, n):
    p = R2[n]
    k, f = node(a)
    j, g = relabel(node(b), p)
    prices = [k[edge(s[1], s[2])] * g[s] + j[edge(s[1], s[2])] * f[s]
              for s in SLOTS]
    tilt = TILTS.get((a, b, n), (0,)*5)
    data = (a, b, n, 781000, *tilt, *k.values(), *companion(k),
            *j.values(), *companion(j), *prices)
    return " ".join(map(str, data))


def cert():
    coverage(H2, R2)
    for i in (0, 1):
        require(all(relabel(node(i), p) == node(i) for p in H2), "endpoint")
    ids = [(0, 0, 0), (1, 1, 0)] + [(2, 2, n) for n in range(4)]
    ids += [(0, 1, 0), (0, 2, 0), (1, 2, 0)]
    require(set(TILTS) <= set(ids), "unused tilt")
    return [encode(*key) for key in ids]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("usage: python3 -B stationary.py CHECKER [ROW ...]")
    data = cert()
    chosen = list(map(int, sys.argv[2:]))
    indices = chosen or list(range(len(data)))
    text = str(len(indices)) + "\n" + "".join(data[i] + "\n" for i in indices)
    subprocess.run([sys.argv[1]], input=text, text=True, check=True)
    print("PASS", "selected rows only" if chosen else "all nine rows")
