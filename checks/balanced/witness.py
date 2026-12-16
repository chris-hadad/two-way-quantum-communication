"""Check local iid redraws on two disjoint light edges, with rational arithmetic."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache

import nine
from stationary import D, EDGES, H2, SITES, T, companion, edge, kernel, mask, require
from rows import separated
from controls import log_range


@lru_cache(None)
def log_bounds(value):
    # Reduce the denominators after enclosing each logarithm.
    lo, hi = log_range(value)
    unit = 10**15
    return Q((lo*unit)//1, unit), -Q((-hi*unit)//1, unit)


def law(data, a):
    k = {e: Q(w, D) for e, w in kernel(a, 100 - a).items()}
    mass = [Q(0)]*5
    joint = defaultdict(lambda: [Q(0)]*5)
    histories = []
    den = data.DENOM
    for row, cuts, colors in zip(data.MASS, data.CUT, data.COLOR, strict=True):
        require(len(row) == 5 and min(row) > 0 and len(cuts) == 10, "profile")
        require(len(colors) == 20 and all(0 <= z <= den for z in colors), "colors")
        for p in H2:
            for x in SITES:
                mass[p[x]] += Q(row[x], den*len(H2))
            for i, (x, y) in enumerate(EDGES):
                m = mask(cuts[i], p)
                h = edge(p[x], p[y])
                require(1 <= m.bit_count() <= 2 and separated(m, *h), "cut")
                branches = []
                for o, (r, e) in enumerate(((x, y), (y, x))):
                    w = Q(row[r], den*len(H2)) * k[h]
                    b = Q(colors[2*i+o], den)
                    for c, z in enumerate((b, 1-b)):
                        joint[m, p[e], c][p[r]] += w*z
                        if w*z:
                            branches.append((w*z, p[r], p[e], c))
                histories.append((m, h, branches))
    require(mass == [Q(1, 5)]*5, "uniform original survivor")
    require(sum(sum(v) for v in joint.values()) == 1, "normalization")

    for m, h, branches in histories:
        s = sum(w for w, *_ in branches)
        q = [Q(0)]*5
        for w, r, e, c in branches:
            v = joint[m, e, c]
            for u in SITES:
                if v[u]:
                    require(not separated(m, u, r), "same side")
                    q[u] += w*v[u]/(s*sum(v))
        require(sum(q) == 1, "redraw")
        loss = tuple(h[0] if separated(m, u, h[0]) else h[1] for u in SITES)
        for x in h:
            old = sum(w for w, r, e, c in branches if r == x)
            require(old == s*sum(q[u] for u in SITES if loss[u] != x), "orientation")
        yield s, q, loss


def cost(law, table):
    lower = upper = Q(0)
    for s, q, loss in law:
        for x in SITES:
            if not q[x]:
                continue
            for j in SITES:
                if j == x:
                    continue
                a = table[x, loss[x], j]
                b = table[j, loss[j], x]
                lo, hi = log_bounds(5*(q[x]*a + q[j]*b)/(2*a))
                lower += s*q[x]*a*lo
                upper += s*q[x]*a*hi
    return lower, upper


def compare():
    samples = list(law(nine, 70))
    k = kernel(70, 30)
    slots = [(x, y, j) for x in SITES for y in SITES if x != y for j in SITES if j != x]
    plain = {(x, y, j): Q(k[edge(x, j)], D) for x, y, j in slots}
    altered = dict(zip(slots, (Q(z, T) for z in companion(k)), strict=True))
    for label, table in (("plain", plain), ("stationary", altered)):
        lo, hi = cost(samples, table)
        print(label, float(lo), float(hi))
        if label == "plain":
            require(hi < Q(758, 10**6), "obstruction")
        else:
            require(lo > Q(781, 10**6), "repair")



def rates():
    ln2 = log_range(Q(2))[0]
    y = (log_range(Q(5, 2))[1] - Q(781, 10**6))/ln2
    values = (y, 2*y/5, log_range(Q(3))[1]/(8*ln2) + y/4)
    caps = (132080136, 52832055, 52832066)
    require(all(v < Q(m, 10**8) for v, m in zip(values, caps)), "rates")
    print("outward bounds", *caps, "in units of 1e-8")


def rejection(binary):
    import subprocess
    from stationary import cert
    line = list(map(int, cert()[1].split()))
    # Nine header entries, ten original kernel entries, then four output
    # probabilities at x=0, old loss=1. Keep the row sum fixed.
    line[19] += 1
    line[20] -= 1
    result = subprocess.run([binary], input="1\n" + " ".join(map(str, line)) + "\n",
                            text=True, capture_output=True, check=False)
    require(result.returncode == 1 and "Failure: stationarity" in result.stderr,
            "companion mutation")
    print("rejected unit perturbation preserving row sum")


if __name__ == "__main__":
    import sys
    compare()
    rates()
    if len(sys.argv) == 2:
        rejection(sys.argv[1])
