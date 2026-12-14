"""Single-threaded independent check. Python 3 standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product

V = range(5)
H = frozenset({0, 1})
edges = [frozenset(e) for e in combinations(V, 2)]
cuts = [frozenset([i]) for i in V] + edges
words = list(product(edges, repeat=2))
bits = list(product((0, 1), repeat=2))
A, M = F(7, 20), F(3, 10)


def branch(y, h=(H, H)):
    key = tuple(len(e & k) for e, k in zip(y, h))
    return {(2, 0): "A", (0, 2): "B", (1, 1): "M"}.get(key, "")


def probability(y, h=(H, H)):
    return {"A": A / 3, "B": A / 3, "M": M / 36, "": F(0)}[branch(y, h)]


def cross(y, c):
    return all(len(e & k) == 1 for e, k in zip(y, c))


def orientations(y):
    for x in product(*y):
        e = tuple(next(iter(edge - {j})) for edge, j in zip(y, x))
        yield x, e, int(sum(j in H for j in x) == 1)


def geometry():
    for y in words:
        assert sum(probability(y, h) for h in words) == 1
    for h in words:
        assert sum(probability(y, h) for y in words) == 1
    support = [y for y in words if probability(y)]
    assert len(support) == 42
    ledger = Counter()
    for y in support:
        for x, e, t in orientations(y):
            ledger[branch(y), t] += probability(y) / 4
    assert ledger == {("A", 1): A, ("B", 1): A, ("M", 0): M/2, ("M", 1): M/2}
    print("Original filter 100 rows x 100 columns. Masses", ledger)
    counts = Counter()
    for c in product(cuts, repeat=2):
        eligible = [y for y in support if cross(y, c)]
        kind = "".join(sorted({branch(y) for y in eligible}))
        counts[kind] += 1
        if kind == "M":
            continue
        # For the mixed case, multiply local option counts for both
        # orientations of each coordinate. Its half-log bounds H(X|E,C,M).
        product_size = 1
        for k in c:
            options = {v: {u for u in V if (u in H) != (v in H)
                           and (u in k) != (v in k)} for v in V}
            for high in [False, True]:
                product_size *= max(len(options[v]) for v in V if (v in H) == high)
        exceptional = sum(not (len(k) == 2 and len(k & H) == 1) for k in c)
        if not exceptional:
            assert kind == "ABM"
        else:
            assert kind in ("AM", "BM")
            assert product_size <= {1: 8, 2: 12}[exceptional]
        mixed_E = {e for y in eligible if branch(y) == "M" for _, e, _ in orientations(y)}
        for y in eligible:
            if branch(y) == "M":
                continue
            overlap = sum(e in mixed_E for _, e, _ in orientations(y))
            assert overlap == 4 // (2**exceptional)
    assert counts == {"M": 69, "AM": 60, "BM": 60, "ABM": 36}
    print("All 225 cut pairs, feasible branches", counts)


# log bounds use rational atanh series on a normalized mantissa in [1,2].
@cache
def natural(x):
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    n = 28
    s = 2 * sum(t**(2*j + 1) / (2*j + 1) for j in range(n))
    return s, s + 2 * t**(2*n + 1) / ((2*n + 1) * (1 - t*t))


Q = 10**22


@cache
def logbox(x):
    x = F(x)
    assert x >= 1
    b = x.numerator.bit_length() - x.denominator.bit_length()
    if 2**b > x:
        b -= 1
    lo, hi = natural(x / 2**b)
    d, D = natural(F(2))
    return b + F((Q*lo) // D, Q), b + F(-((-Q*hi) // d), Q)


def rate(terms):
    return tuple(sum(w * logbox(r)[i] for w, r in terms) for i in (0, 1))


def show(name, z, digits=15):
    k = 10**digits
    a, b = z[0]*k // 1, -((-z[1]*k) // 1)
    print(f"{name}: [{a//k}.{a%k:0{digits}d}, {b//k}.{b%k:0{digits}d}]")


G = [k for k in edges if len(k & H) == 1]


def kernel(y, q):
    allowed = [(c, d) for c, d in product(G, repeat=2) if cross(y, (c, d))]
    if branch(y) != "M":
        assert len(allowed) == 24
        return {c: F(1, 24) for c in allowed}
    marked = defaultdict(list)
    for c in allowed:
        ij = tuple(int(bool(k & edge & H)) for k, edge in zip(c, y))
        marked[ij].append(c)
    assert set(marked) == set(bits)
    assert all(len(marked[z]) == 2**sum(z) for z in bits)
    out = {c: q[z] / len(marked[z]) for z in bits for c in marked[z]}
    out[H, H] = 1 - sum(q.values())
    return out


def direct(q, timing):
    histogram = defaultdict(Counter)
    zero = dict.fromkeys(bits, F(0))
    for y in words:
        if not probability(y):
            continue
        for x, e, t in orientations(y):
            channel = kernel(y, zero if timing == "reply" and not t else q)
            assert sum(channel.values()) == 1 and min(channel.values()) >= 0
            for c, p in channel.items():
                if not p:
                    continue
                assert cross(y, c)
                side = tuple(int(a in cut) for a, cut in zip(x, c))
                assert side == tuple(int(b not in cut) for b, cut in zip(e, c))
                observed = None if timing == "omit" else t
                histogram[c, e, observed][x] += probability(y)*p/4
    assert sum(sum(row.values()) for row in histogram.values()) == 1
    return rate([(p, sum(row.values())/p) for row in histogram.values() for p in row.values()])


def main():
    geometry()
    early = {z: (A/M) / (F(36, 2**sum(z)) - 1) for z in bits}
    assert M * sum(early.values()) == F(1291, 13600)
    trial = {z: F(3, 5)**sum(z) * F(2, 5)**(2-sum(z)) for z in bits}
    tuned = dict(zip(bits, (F(a, 10**12) for a in
                            (158445225839, 237431986961, 237431986961, 366690800239))))
    assert sum(tuned.values()) == 1
    baseline = [(A, 2), (M, 6)]
    dual = rate(baseline + [(A/2, F(36, 36-2**sum(z))) for z in bits])
    primal = direct(early, "omit")
    assert max(dual[0], primal[0]) <= min(dual[1], primal[1])
    assert dual[1] - primal[0] < F(1, 10**19)
    show("No mixed competition", direct(dict.fromkeys(bits, F(0)), "omit"))
    show("Optimal early cuts", (primal[0], dual[1]))
    show("Same early cuts, then test", direct(early, "after"))
    for label, q in (("Proposed cuts without test", trial),
                     ("Proposed cuts fixed before test", trial)):
        z = direct(q, "omit" if "without" in label else "after")
        assert z[1] <= dual[1]
        show(label, z)
    reply = direct(trial, "reply")
    show("Proposed adaptive", reply)
    gap = ((reply[0] - dual[1])/2, (reply[1] - primal[0])/2)
    assert gap[0] > F(1, 10)
    show("Advantage per one-count flag", gap)
    # A rational feasible kernel below and a dual price above.
    z = F(1393869590676334, 10**15)
    root2 = F(1414213562373095048801688725, 10**27)
    assert root2**2 > 2 and z > 1
    ceiling = rate(baseline + [(M/2, z)] +
                   [(A/2, 6*z/(6*z-r)) for r in (1, root2, root2, 2)])
    floor = direct(tuned, "reply")
    assert 0 < ceiling[1] - floor[0] < F(1, 10**19)
    show("Optimal adaptive after test", (floor[0], ceiling[1]))
    show("Additional bits per word over proposed", (floor[0]-reply[1], ceiling[1]-reply[0]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
