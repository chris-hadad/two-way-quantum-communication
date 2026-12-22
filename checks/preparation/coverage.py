"""Check the site lifting, the charge on each word, and a moving law."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import prod, gcd
from pathlib import Path
import sys

if not __debug__ or sys.argv[1:]:
    raise SystemExit("Use assertions with no arguments")

BASE = Path(__file__).parent
D = 10**42
V = range(5)
PAIRS = tuple(combinations(V, 2))
CUTS = tuple((i,) for i in V) + PAIRS
A = tuple(product(PAIRS, repeat=2))
X = tuple(product(V, repeat=2))
R = tuple(product(CUTS, repeat=2))
COLOR = tuple(product(range(4), repeat=2))
T = tuple(product((3, 4), repeat=2))
K = (((0, 1), (0, 1)), ((0, 2), (0, 2)))


def crosses(a, r):
    return all((i in side) != (j in side) for (i, j), side in zip(a, r))


def partition(r, x):
    return tuple(i in side for side, i in zip(r, x))


def vertices(a):
    return tuple(product(*a))


def color(x):
    return tuple(min(i, 3) for i in x)


def representative(t, x):
    return tuple(j if i == 3 else i for j, i in zip(t, x))


def members(a):
    return tuple(tuple(min(i, 3) for i in e) for e in a)


def opposite(a, x):
    return tuple(sum(e) - i for e, i in zip(a, x))


def multiplicity(x):
    return 2 ** x.count(3)


def support(t, a):
    return all(i < 3 or i == j for j, edge in zip(t, a) for i in edge)


def plus(triples):
    return tuple(map(sum, zip(*triples)))


def sizes(n):
    """Exponents of two and three and constant zero."""
    p = (n & -n).bit_length() - 1
    q = (1, 3, 9).index(n >> p)
    return p, q, 0


@cache
def logratio(u, v=1):
    """Scale D. Reduce to [1,2) then use the odd series through degree 99."""
    assert u > 0 and v > 0
    k = u.bit_length() - v.bit_length()
    a, b = u << max(0, -k), v << max(0, k)
    if a < b:
        a *= 2
        k -= 1
    assert 0 < b <= a < 2 * b and abs(k) < 256
    z = gcd(a, b)
    return odd((a - b) // z, (a + b) // z) + k * odd(1, 3)


@cache
def odd(x, y):
    assert 0 <= 3 * x <= y and 18 * D < 8 * 101 * 3**101
    u, v = x * x, y * y
    t, total = (2 * D * x) // y, 0
    for k in range(1, 100, 2):
        total += t // k
        t = (t * u) // v
    return total


C = logratio(6)
legal = {a: tuple(r for r in R if crosses(a, r)) for a in A}
allowed = {a for a in A if any(k in legal[a] for k in K)}
words = sorted(set(map(members, allowed)))
raw = (BASE / "prices.txt").read_text().splitlines()
scale = int(raw[0])
triples, values = {}, {}
for a, line in zip(words, raw[1:], strict=True):
    row = [int(t) for t in line.split()]
    assert len(row) == 48
    for x, triple in zip(COLOR, zip(*[iter(row)] * 3), strict=True):
        triples[a, x] = triple
        i, j, k = triple
        assert abs(i) + abs(j) <= 100 * scale
        values[a, x] = (i * logratio(2) + j * logratio(3) + k * D) // scale


def geometry():
    assert (len(A), len(R), len(allowed), len(words)) == (100, 225, 63, 28)
    assert {len(lst) for lst in legal.values()} == {64}
    crossing = {
        k: frozenset(a for a in A if k in legal[a]) for k in product(PAIRS, repeat=2)
    }
    covers = [
        crossing[p] | crossing[q]
        for p, q in combinations(crossing, 2)
        if all(len(set(i).intersection(j)) == 1 for i, j in zip(p, q))
    ]
    assert len(covers) == len(set(covers)) == 1800 and {len(u) for u in covers} == {63}
    assert {len(a) for a in crossing.values()} == {36}
    assert len(crossing[K[0]] & crossing[K[1]]) == 9
    others = [sum(r in legal[a] for a in allowed) for r in R if r not in K]
    assert max(others) == 30
    for k, e in zip(K, [(0, 2), (0, 1)]):
        assert [r for r in K if crosses((e, e), r)] == [k]
        assert all(support(t, (e, e)) for t in T)
    boxes = [
        {
            frozenset(y for y in COLOR if partition(k, x) == partition(k, y))
            for x in COLOR
        }
        for k in K
    ]
    assert all(len(b) == 4 for b in boxes)
    assert {len(i & j) for i in boxes[0] for j in boxes[1]} == {1}
    for a in words:
        full = plus(triples[a, x] for x in COLOR)
        cost = plus(sizes(multiplicity(i)) for i in vertices(a))
        assert tuple(v + scale * w for v, w in zip(full, cost)) == (
            4 * scale,
            4 * scale,
            0,
        )
        for r in K:
            if not crosses(a, r):
                continue
            for i in vertices(a):
                box = [x for x in COLOR if partition(r, i) == partition(r, x)]
                m = sum(map(multiplicity, box))
                got = plus(triples[a, x] for x in box)
                assert got == tuple(
                    scale * (j - k) for j, k in zip(sizes(m), sizes(multiplicity(i)))
                )
    hits = Counter()
    for a in allowed:
        for t in T:
            if not support(t, a):
                continue
            z = members(a)
            hit = prod(2 if 3 in e else 1 for e in z)
            hits[a] += hit
            for r in legal[a]:
                cut = tuple(
                    frozenset(i for i in range(3) if (i in d) != (j in d))
                    for d, j in zip(r, t)
                )
                assert (
                    crosses(z, cut)
                    and len(set(partition(cut, x) for x in vertices(z))) == 4
                )
    assert set(hits) == allowed and set(hits.values()) == {4}
    print(
        "site words 63 of 100, covers 1800, colors 28, other cut maximum", max(others)
    )


def entropy(rows):
    return sum(
        z * logratio(sum(d.values()), z) for d in rows.values() for z in d.values() if z
    )


def moving(n):
    # t=1/n. Units for the prior and the tilted likelihood dual are 36 n^2, n.
    prior, h, kernels = {}, {}, {}
    for a in A:
        z = (n - 1) * (K[0] in legal[a]) + (K[1] in legal[a])
        f = int(3 in a[0]) - int(4 in a[0])
        h[a] = n + f if z else 0
        prior[a] = z * h[a]
        kernels[a] = {k: w * h[a] for k, w in zip(K, (n - 1, 1)) if k in legal[a]}
        assert sum(kernels[a].values()) == prior[a]
    assert sum(prior.values()) == 36 * n * n
    cover = {r: sum(h[a] for a in A if r in legal[a]) for r in R}
    assert max(cover.values()) == 36 * n
    assert [r for r in R if cover[r] == 36 * n] == list(K)
    gamma = sum(u * logratio(h[a], n) for a, u in prior.items() if u)
    assert (
        abs(
            gamma
            - 12 * n * ((n - 1) * logratio(n - 1, n) + (n + 1) * logratio(n + 1, n))
        )
        < 10**6 * n**2
    )
    # An added mass 3t/4 on 27 previously absent words has an entropy singularity.
    moved = sum(u for a, u in prior.items() if K[0] not in legal[a])
    assert moved == 27 * n
    # Exact silent row probabilities including the changed weights inside doublets.
    quiet = defaultdict(Counter)
    for a, q in kernels.items():
        for x in vertices(a):
            for k, mass in q.items():
                quiet[k, opposite(a, x)][x] += mass
    den = 144 * n * n
    j = entropy(quiet)
    assert abs(den * C - j - 2 * gamma) < 10**7 * den
    assert gamma > 0 and len(quiet) == 50
    return prior, kernels, j, den, gamma


def table(n, diffuse):
    prior, kernels, j, norm, gamma = moving(n)
    if diffuse:
        # Break all uniformity, including the assignment of names within a color.
        prior = {
            a: (1 + ((19 * k + 5) % 101)) * (a in allowed) for k, a in enumerate(A)
        }
        assert len(set(prior.values())) == 64
    b = {(i, j): (i + 1, j + 1, 12 * n - 2 - i - j) for i, j in X}
    assert len(set(b.values())) == 25
    assert all(sum(v) == 12 * n and min(v) > 0 for v in b.values())
    assert b[4, 0][0] - b[0, 0][0] == b[0, 4][1] - b[0, 0][1] == 4
    assert b[4, 0][1] == b[0, 0][1] and b[0, 4][0] == b[0, 0][0]
    den = sum(prior.values()) * 4 * 12 * n * 128
    if not diffuse:
        assert den == norm * 12 * n * 128
    price, names, y, lines = [0] * 3, [0] * 3, [], [0] * 3
    shapes = set()
    for s in range(3):
        physical, raw, merged = (defaultdict(Counter) for _ in range(3))
        for idx, a in enumerate(A):
            p = prior[a]
            if diffuse or s != 2:
                target = legal[a][(17 * idx + 3 * s + 2) % 64]
                joint = {r: p * (1 + 64 * (r == target)) for r in legal[a]}
            else:
                joint = {r: 128 * w for r, w in kernels[a].items()}
            assert sum(joint.values()) == 128 * p and all(r in legal[a] for r in joint)
            # At zero mass complete with the first legal reply.
            if not p:
                assert crosses(a, legal[a][0])
                continue
            occ = members(a)
            mult = prod(2 if 3 in e else 1 for e in occ)
            k = sum(b[x][s] for x in vertices(a))
            m = sum(b[i, j][s] for i in a[0] for j in V)
            m += sum(b[i, j][s] for i in V for j in a[1])
            lines[s] += p * 128 * (2 * logratio(8, 9) * k + logratio(3, 2) * m)
            for x in vertices(a):
                e = opposite(a, x)
                names[s] += p * 128 * b[x][s] * logratio(multiplicity(color(x)))
                for r, w in joint.items():
                    physical[e, r][x] = w * b[x][s]
                    shapes.add(tuple(map(len, r)))
            for t in T:
                if not support(t, a):
                    continue
                price[s] += (
                    p
                    * 128
                    * mult
                    * sum(values[occ, x] * b[representative(t, x)][s] for x in COLOR)
                )
                for r, w in joint.items():
                    cr = tuple(
                        tuple((i in d) != (j in d) for i in range(3))
                        for d, j in zip(r, t)
                    )
                    for x in vertices(a):
                        e = opposite(a, x)
                        z = w * b[x][s] * mult
                        raw[t, color(e), r][color(x)] += z
                        merged[t, color(e), cr][color(x)] += z
        amount = sum(sum(d.values()) for d in physical.values())
        assert all(
            sum(sum(d.values()) for d in z.values()) == 4 * amount
            for z in (raw, merged)
        )
        v = entropy(physical)
        y.append(v)
        costs = [
            4 * v,
            entropy(raw) + 4 * names[s],
            entropy(merged) + 4 * names[s],
            price[s] + 4 * names[s],
        ]
        assert all(t <= u + den * 10**9 for t, u in zip(costs, costs[1:]))
        assert 4 * v + den * 10**9 < costs[-1]
    assert shapes == {(1, 1), (1, 2), (2, 1), (2, 2)}
    assert abs(sum(price) + 4 * sum(names) - 4 * den * C) < den * 10**9
    assert abs(sum(lines) - den * C) < den * 10**9
    if diffuse:
        assert (
            max(abs(4 * lines[s] - price[s] - 4 * names[s]) for s in range(3))
            > den * D // 10000
        )
    else:
        assert sum(y) * norm < j * den
    print(
        "tilted" if not diffuse else "diffuse",
        n,
        "Y times 10^15",
        sum(y) * 10**15 // (den * D),
    )
    if not diffuse:
        print("silent deficit times 10^25", (norm * C - j) * 10**25 // (norm * D))


if __name__ == "__main__":
    geometry()
    for n in (4, 16, 2**16, 2**32):
        table(n, False)
    table(4, True)
