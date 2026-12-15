"""Fixed one-percent input. Bounds for early and late compulsory cuts."""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod

if not __debug__:
    raise SystemExit("Run with assertions.")

S = 10**35
ALPHA = sum(2 * S // (i * 5**i) for i in range(1, 61, 2))
F = (1, -1, 0, 0, 0)
N = (0, 0, 1, 2, -3)
TAU = 4547580510346296454907596 * 10**6
XI = 759170852437784893 * 10**6
BASE = 903134131905368 * 10**13
SLOPE = 2675897971 * 10**12
EDGES = tuple(combinations(range(5), 2))
TRIPLES = tuple(product(range(10), repeat=3))
SITES = tuple(product(range(5), repeat=3))
INDEX = {x: i for i, x in enumerate(SITES)}
BITS = tuple(product((0, 1), repeat=3))
CROSS = [[i for i, a in enumerate(EDGES) if len(set(a) & set(c)) == 1] for c in EDGES]
DISJOINT = [[i for i, a in enumerate(EDGES) if not set(a) & set(c)] for c in EDGES]
TYPES = [sum(i < 2 for i in c) for c in EDGES]
PROB = [prod((7, 13, 1)[TYPES[i]] for i in a) for a in TRIPLES]
WEIGHT = [prod((19, 1, 37)[TYPES[i]] for i in c) * (S // 10**6) for c in TRIPLES]


def packed(t):
    return t[0] * 100 + t[1] * 10 + t[2]


def inverse(v):
    # Tensor cube of six times inverse incidence.
    for stride in (1, 10, 100):
        out = [0] * 1000
        for i in range(1000):
            if i // stride % 10:
                continue
            line = v[i : i + stride * 10 : stride]
            total = sum(line)
            for j, (p, q, r) in enumerate(DISJOINT):
                out[i + stride * j] = total - 3 * (line[p] + line[q] + line[r])
        v = out
    return v


def bias(x):
    z = sum(
        N[i] * prod(F[j] for k, j in enumerate(x) if k != r) for r, i in enumerate(x)
    )
    return TAU * prod(F[i] for i in x) + XI * z


def logarithm(n, d):
    # Signed argument. The absolute scaled error is below 100.
    assert n > 0 and 1000 * abs(n - d) <= n + d
    z = (n - d) * S // (n + d)
    sq = z * z // S
    total = z
    for i in range(3, 14, 2):
        z = z * sq // S
        total += z // i
    return 2 * total


class Cut:
    def __init__(self, c, signs, b, log_b):
        sides = [EDGES[i] for i in c]
        sigma = [F[u] + F[v] for u, v in sides]
        self.slack = 0
        if len(signs) == 1 and prod(sigma) == signs[0]:
            h = sum(z * (N[u] + N[v]) for z, (u, v) in zip(sigma, sides))
            self.slack = BASE + SLOPE * h
        self.y = [S] * 216
        words = tuple(product(*(CROSS[i] for i in c)))
        self.images = {}
        for perm in permutations(range(3)):
            key = packed([c[i] for i in perm])
            if key not in self.images:
                self.images[key] = [packed([a[i] for i in perm]) for a in words]
        self.labels = self.images[packed(c)]
        self.width = [0] * 125
        self.rows = []
        self.data = [[] for _ in signs]
        for a in words:
            pairs = [EDGES[i] for i in a]
            row, xids, ds = [], [], []
            for bits in BITS:
                x = tuple(e[k] for e, k in zip(pairs, bits))
                e = tuple(e[1 - k] for e, k in zip(pairs, bits))
                row.append(INDEX[e])
                self.width[INDEX[e]] += 1
                xids.append(INDEX[x])
                ds.append(sum(2 if i in c0 else 3 for i, c0 in zip(x, sides)))
            self.rows.append(row)
            for lines, s in zip(self.data, signs):
                weights = [b[s][x] for x in xids]
                constant = sum(
                    (v - S) * d * ALPHA - v * log_b[s][x]
                    for v, d, x in zip(weights, ds, xids)
                )
                lines.append((list(zip(row, weights)), sum(weights), constant))
        assert len(words) == 216 and min(self.width) == 8 and max(self.width) == 27

    def price(self):
        ly = [logarithm(y, S) for y in self.y]
        out = [0] * 216
        for lines in self.data:
            mass = [0] * 125
            for y, (row, _, _) in zip(self.y, lines):
                for e, v in row:
                    mass[e] += y * v
            lr = [logarithm(m, n * S**2) for m, n in zip(mass, self.width)]
            for i, (row, w, k) in enumerate(lines):
                out[i] += k + sum(v * lr[e] for e, v in row) - w * ly[i]
        self.p = [t // (8 * len(self.data) * S) for t in out]
        return sum(self.p) // 216 + self.slack

    def redraw(self, v):
        mass = [0] * 125
        for x, row in zip(v, self.rows):
            for e in row:
                mass[e] += x
        avg = [d // n for d, n in zip(mass, self.width)]
        return [sum(avg[e] for e in row) // 8 for row in self.rows]

    def step(self, tariff):
        h = [p - tariff[a] for p, a in zip(self.p, self.labels)]
        m = sum(h) // 216
        h = [v - m for v in h]
        q = self.redraw(h)
        r = self.redraw(q)
        t = self.redraw(r)
        self.y = [
            y + v + (22 * x + 8 * z + 64 * w) // 21
            for y, v, x, z, w in zip(self.y, h, q, r, t)
        ]


def assemble(cuts, weights, center):
    out = [0] * 1000
    for c in cuts:
        for i, labels in c.images.items():
            w = weights[i]
            for a, y in zip(labels, c.y):
                out[a] += w * (y - center)
    return out


def certify(signs, repair=True):
    b = {s: [S + s * bias(x) for x in SITES] for s in signs}
    assert all(
        sum(v) == 125 * S and max(abs(x - S) for x in v) < S // 1000 for v in b.values()
    )
    log_b = {s: [logarithm(v, S) for v in b[s]] for s in signs}
    cuts = [
        Cut(c, signs, b, log_b) for c in combinations_with_replacement(range(10), 3)
    ]
    assert sorted(i for c in cuts for i in c.images) == list(range(1000))
    unused = {i for c in cuts if c.slack for i in c.images}
    if not repair:
        for c in cuts:
            c.slack = 0
    for k in range(3 if len(signs) == 2 else 6):
        avg = [0] * 1000
        for c in cuts:
            val = c.price()
            for i in c.images:
                avg[i] = val
        tariff = inverse(avg)
        for c in cuts:
            c.step(tariff)
    # Re-evaluate every price. The generation above needs no convergence claim.
    lo = [S] * 1000
    hi = [-S] * 1000
    inactive = set()
    for c in cuts:
        c.price()
        assert min(c.y) > 999 * S // 1000 and max(c.y) < 1001 * S // 1000
        for i, labels in c.images.items():
            if c.slack:
                inactive.add(i)
            for a, p in zip(labels, c.p):
                if not c.slack:
                    lo[a] = min(lo[a], p)
                hi[a] = max(hi[a], p)
    assert len(unused) == (0 if len(signs) == 2 else 108)
    assert min(lo) > -S // 100 + 10000 and max(lo) < S
    assert all(a <= b for a, b in zip(lo, hi))
    # Fit cut weights using the full inverse, then drop the unused cuts.
    weights = WEIGHT
    for _ in range(6):
        delta = inverse(assemble(cuts, weights, S))
        weights = [v - d // (216 * S) for v, d in zip(WEIGHT, delta)]
    if not repair:
        assert {i for i, w in enumerate(weights) if w < 0} == unused
        assert all(-530 * S < 10**8 * weights[i] < -529 * S for i in unused)
        print(
            signs,
            "unrepaired negative weights",
            len(unused),
            "minimum",
            min(weights) / S,
        )
        return
    assert inactive == unused
    weights = [0 if i in inactive else v for i, v in enumerate(weights)]
    assert all(v * 10**6 >= S for i, v in enumerate(weights) if i not in inactive)
    mass = assemble(cuts, weights, 0)
    expected = [216 * p * (S**2 // 10**6) for p in PROB]
    epsilon = max(Q(abs(y - z), z) for y, z in zip(mass, expected))
    assert epsilon < Q(37, 10**18)
    kl = (2 * epsilon / (1 - epsilon)) ** 2
    assert kl < Q(55, 10**34)
    lower = Q(sum(p * a for p, a in zip(PROB, lo)), S * 10**6) - Q(10000, S) - kl
    upper = Q(sum(p * a for p, a in zip(PROB, hi)), S * 10**6) + Q(10000, S)
    print(
        signs, "max relative imbalance", float(epsilon), "width", float(upper - lower)
    )
    return lower, upper


def report(name, bounds):
    low, high = bounds
    print(name, "units of 10^-28 nats", low * 10**28 // 1, -(-high * 10**28 // 1))


def main():
    assert 2 * S * 25 < 24 * 61 * 5**61
    assert 2 * S * 10**6 < (10**6 - 1) * 15 * 1000**15
    assert sum(PROB) == 10**6 and sum(WEIGHT) == S
    for k in range(5):
        assert sum((7, 13, 1)[TYPES[c]] for c in range(10) if k in EDGES[c]) == 40
    for i in range(10):
        assert sum((19, 1, 37)[TYPES[c]] for c in CROSS[i]) == 6 * (7, 13, 1)[TYPES[i]]
        for j in range(10):
            assert sum(1 - 3 * (k in DISJOINT[i]) for k in CROSS[j]) == 6 * (i == j)
    for s in (-1, 1):
        certify((s,), repair=False)
    early = certify((-1, 1))
    report("Early", early)
    late = tuple((x + y) / 2 for x, y in zip(certify((-1,)), certify((1,))))
    report("Late", late)
    gap = late[0] - early[1], late[1] - early[0]
    report("Waiting gain", gap)
    assert gap[0] > Q(118, 10**13) and late[1] < -Q(543, 10**13)
    for result, left in (
        (early, -661762485456080191),
        (late, -543549393987739789),
        (gap, 118213091468340401),
    ):
        assert left < result[0] * 10**28 < result[1] * 10**28 < left + 1


if __name__ == "__main__":
    main()
