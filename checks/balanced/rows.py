"""Build the exact mixed rows. Standard library only. Run with the compiled checker."""

from functools import lru_cache
from itertools import combinations, permutations, product
import subprocess
import sys

from prices import POTENTIALS, TILTS


SITES = tuple(range(5))
ALL = tuple(permutations(SITES))
EDGES = tuple(combinations(SITES, 2))
CUTS = tuple(c for c in range(1, 32) if c.bit_count() <= 2)
D = 600
P = 10**9
KNOTS = ((0, 0), (35, 0), (60, 0), (60, 40), (50, 50), (25, 25), (70, 0))
TRIANGLES = ((0, 1, 5), (1, 4, 5), (1, 3, 4), (1, 2, 3), (2, 6, 3))
H1 = tuple(p for p in ALL if set(p[:2]) == {0, 1})
H2 = tuple(p for p in H1 if p[2] == 2)
R1 = (SITES, (0, 1, 2, 4, 3), (0, 1, 3, 4, 2), (0, 1, 4, 3, 2))
R2 = (SITES, (0, 1, 2, 4, 3), (1, 0, 2, 3, 4), (1, 0, 2, 4, 3))
R0 = (SITES, (0, 3, 1, 4, 2), R1[1], (0, 1, 4, 2, 3))


def require(cond, what):
    if not cond:
        raise ValueError(what)


def separated(m, x, y):
    return ((m >> x) ^ (m >> y)) & 1


# These are exactly the nontrivial orientations of the price. The x=u price is zero.
SLOTS = tuple((m, e, x, u) for m, e, x, u in product(CUTS, SITES, SITES, SITES)
              if x != u and separated(m, x, e) and separated(m, u, e))


def edge(x, y):
    return (x, y) if x < y else (y, x)


def mask(m, p):
    return sum(1 << p[x] for x in SITES if (m >> x) & 1)


def move(slot, p):
    m, e, x, u = slot
    return mask(m, p), p[e], p[x], p[u]


def pair(x, y, pos):
    return (0, 2, 1)[int(x not in pos) + int(y not in pos)]


def kernel(a, b):
    # Units 1/600. The base cycle has small edges on consecutive names.
    k = {}
    for x, y in EDGES:
        c = min(y - x, 5 - (y - x))
        k[x, y] = ((100 - a - b) * c + a * pair(x, y, (0, 1))
                   + b * pair(x, y, (3, 4)))
    for x in SITES:
        require(sum(k[edge(x, y)] for y in SITES if y != x) == D, "kernel")
    require(min(k.values()) >= D // 24 and max(k.values()) <= D // 3, "range")
    return k


def rekey(k, p):
    return {(x, y): k[edge(p[x], p[y])] for x, y in EDGES}


@lru_cache(None)
def node(i):
    k = kernel(*KNOTS[i])
    group = [p for p in ALL if rekey(k, p) == k]
    table = POTENTIALS.get(i, {})
    used = set()

    def f(m, e, u):
        slot = min((mask(m, p), p[e], p[u]) for p in group)
        used.add(slot)
        # Singleton loss, survivor on the four-site side.
        extra = -9000 * k[edge(e, u)] if m == 1 << e else 0
        return extra + table.get(slot, 0)

    v = {(m, e, x, u): f(m, e, u) - f(m, e, x) for m, e, x, u in SLOTS}
    require(set(table) <= used, "unused potential")
    require(all(abs(b) <= P // 50 for b in v.values()), "charge cap")
    require(all(v[m, e, x, u] == -v[m, e, u, x] for m, e, x, u in SLOTS),
            "price sign")
    return k, v


def relabel(kv, p):
    k, v = kv
    return rekey(k, p), {t: v[move(t, p)] for t in SLOTS}


def compose(p, q):
    return tuple(p[q[x]] for x in SITES)


def cycles(group):
    k = node(0)[0]
    return {tuple(rekey(k, p).values()) for p in group}


def coverage(group, representatives):
    # The inverse labels in p index an input cycle. Relabel both by q.
    base = node(0)[0]
    seen = set()
    for p in representatives:
        require(p in group, "relative placement")
        for q in group:
            a = tuple(rekey(base, q).values())
            b = tuple(rekey(base, compose(p, q)).values())
            seen.update(((a, b), (b, a)))
    require(seen == set(product(cycles(group), repeat=2)), "cycle pair orbits")


def geometry():
    require((len(EDGES), len(CUTS), len(SLOTS)) == (10, 15, 240), "counts")
    require([len(cycles(g)) for g in (ALL, H1, H2)] == [12, 6, 4], "cycle counts")
    for g, reps in ((ALL, R0), (H1, R1), (H2, R2)):
        coverage(g, reps)
    # The two boundary knots have no cycle component even in their potentials.
    for i in (3, 4):
        require(all(relabel(node(i), p) == node(i) for p in H2), "boundary")
    # Check the proposed triangulation as four positively oriented triangles
    # with exactly cancelling internal sides and the claimed outer boundary.
    boundary = set()
    for a, b, c in TRIANGLES:
        (u, v), (x, y), (r, s) = (KNOTS[i] for i in (a, b, c))
        require((x-u)*(s-v) > (r-u)*(y-v), "triangle orientation")
        for x, y in ((a, b), (b, c), (c, a)):
            if (y, x) in boundary:
                boundary.remove((y, x))
            else:
                require((x, y) not in boundary, "duplicate edge")
                boundary.add((x, y))
    require(boundary == {(0, 1), (1, 2), (2, 6), (6, 3), (3, 4), (4, 5), (5, 0)},
            "polygon")


def families():
    yield 0, 0, R0
    for a, b in ((1, 1), (2, 2), (0, 1), (1, 2), (6, 6), (2, 6)):
        yield a, b, R1
    required = {(min(a, b), max(a, b)) for t in TRIANGLES for a in t for b in t}
    for a, b in sorted(required):
        if {a, b} <= {0, 1, 2, 6}:
            continue
        # If one factor is independent of the cycle, diagonal rows suffice.
        yield a, b, (SITES,) if {a, b}.intersection({3, 4}) else R2


def coefficients(a, b, p):
    # Four ordered products for each unordered pair of knots and cycles.
    ka, va = node(a)
    kb, vb = node(b)
    ap = relabel(node(a), p)
    bp = relabel(node(b), p)
    products = ((ka, bp), (kb, ap), (ap[0], node(b)), (bp[0], node(a)))
    k = {(e, g): sum(t[e] * r[g] for t, (r, _) in products)
         for e in EDGES for g in EDGES}
    v = {q: sum(t[edge(q[1], q[2])] * f[q] for t, (_, f) in products)
         for q in SLOTS}
    return k, v


def rows():
    geometry()
    used = set()
    for a, b, reps in families():
        for n, p in enumerate(reps):
            key = a, b, n
            k, v = coefficients(a, b, p)
            used.add(key)
            tilt = TILTS.get(key, (0,)*5)
            if a == b == 0 and n == 3:
                tilt = (0, 0, -100000, 0, 0)
            target = 800000 if a == b == 0 else 782000
            yield key, target, tilt, k, v
    require(set(TILTS) <= used, "unused tilt")
    require(len(used) == 48, "row count")


def encode(row):
    (a, b, n), target, tilt, k, v = row
    return " ".join(map(str, (a, b, n, target, *tilt, *k.values(), *v.values())))


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: python3 -B rows.py CHECKER [ROW ...]")
    chosen = list(map(int, sys.argv[2:]))
    cert = list(rows())
    indices = chosen or list(range(len(cert)))
    data = str(len(indices)) + "\n" + "".join(encode(cert[i]) + "\n" for i in indices)
    subprocess.run([sys.argv[1]], input=data, text=True, check=True)
    print("PASS", "selected rows only" if chosen else "all 48 rows")


if __name__ == "__main__":
    main()
