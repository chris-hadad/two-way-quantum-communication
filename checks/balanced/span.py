"""Additional small-edge cells for the stationary companion verifier."""

from functools import lru_cache
import subprocess
import sys

from stationary import ALL, D, H2, SITES, P, R2, SLOTS, T, edge, kernel, mask, relabel, rekey, require
from rows import H1, R1, compose, cycles


def coverage(group, placements):
    # All ordered pairs are needed because the endpoints are considered separately.
    base = kernel(0, 0)
    seen = {(tuple(rekey(base, p).values()),
             tuple(rekey(base, compose(q, p)).values()))
            for p in group for q in placements}
    available = cycles(group)
    require(seen == {(p, q) for p in available for q in available}, "ordered coverage")


def cell(data, knots, one):
    group, placements = (H1, R1) if one else (H2, R2)
    coverage(group, placements)

    @lru_cache(None)
    def node(i):
        k = kernel(*knots[i])
        auto = [p for p in ALL if rekey(k, p) == k]
        used = set()

        def f(m, e, x):
            slot = min((mask(m, p), p[e], p[x]) for p in auto)
            used.add(slot)
            z = data.POTENTIALS[i].get(slot, 0)
            return z - (9000*k[edge(x, e)] if m == 1 << e else 0)

        v = {(m, e, x, u): f(m, e, u) - f(m, e, x) for m, e, x, u in SLOTS}
        require(set(data.POTENTIALS[i]) <= used, "unused price")
        require(max(map(abs, v.values())) <= P//50, "price cap")
        return k, v

    def transitions(k):
        used = set()
        r = {}
        for x in SITES:
            for y in SITES:
                if y == x:
                    continue
                scores = {}
                for j in SITES:
                    if j != x:
                        key = min((p[x], p[y], p[j]) for p in group)
                        used.add(key)
                        scores[j] = data.ADJUST.get(key, 0)
                for j in scores:
                    r[x, y, j] = 4*scores[j] - sum(scores.values())
        require(set(data.ADJUST) <= used, "unused companion adjustment")
        q = {}
        for x, y, j in r:
            shift = D*r[x, y, j] - sum(k[edge(x, z)]*r[x, z, j] for z in SITES if z != x)
            q[x, y, j] = 4*P*k[edge(x, j)] + shift
        require(min(q.values()) >= T//50, "positive transition")
        return list(q.values())

    def line(a, b, n):
        k, f = node(a)
        j, g = relabel(node(b), placements[n])
        price = [k[edge(t[1], t[2])]*g[t] + j[edge(t[1], t[2])]*f[t] for t in SLOTS]
        tilt = data.TILTS.get((a, b, n), (0,)*5)
        numbers = (a, b, n, 781000, *tilt, *k.values(), *transitions(k),
                   *j.values(), *transitions(j), *price)
        return " ".join(map(str, numbers))

    ids = [(a, b, n) for a, b in ((0, 0), (1, 1), (0, 1)) for n in range(4)]
    if not one:
        require(all(relabel(node(2), p) == node(2) for p in group), "endpoint")
        ids.extend(((2, 2, 0), (0, 2, 0), (1, 2, 0)))
    require(set(data.TILTS) <= set(ids), "tilts")
    return [line(*key) for key in ids]


def cert():
    import single
    import double
    return (cell(single, ((75, 0), (70, 0)), True)
            + cell(double, ((75, 0), (70, 0), (70, 30)), False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("usage: python3 -B span.py CHECKER [ROW ...]")
    data = cert()
    chosen = list(map(int, sys.argv[2:]))
    indices = chosen or list(range(len(data)))
    text = str(len(indices)) + "\n" + "".join(data[i] + "\n" for i in indices)
    subprocess.run([sys.argv[1]], input=text, text=True, check=True)
    print("PASS", "selected rows only" if chosen else "all additional rows")
