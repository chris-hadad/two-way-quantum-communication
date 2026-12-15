"""Verify both compulsory timings on one prepared law and on the whole simplex."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import log, prod
from pathlib import Path
import json
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

# Directed binary logarithms.
P, GRID = 1 << 84, 1024


def odd(u, v, n):
    return sum(2 * P * u**j // (j * v**j) for j in range(1, 2 * n, 2))


BASE = [odd(i - GRID, i + GRID, 30) for i in range(GRID, 2 * GRID + 1)]
LN2 = BASE[-1]
for k, den in [(61, 3), (9, 2048)]:
    assert 2 * P * 9 < k * den**k * 8


def lg(y, x=1):
    """Integer lower and upper bounds for P log2(y/x)."""
    assert type(x) is type(y) is int and 0 < x <= y
    k = y.bit_length() - x.bit_length()
    if y < x << k:
        k -= 1
    a, b = y * GRID, x << k
    j = a // b
    z = BASE[j - GRID] + odd(a - j * b, a + j * b, 4)
    return k * P + z * P // (LN2 + 31), k * P + ((z + 36) * P + LN2 - 1) // LN2


def outward(lo, hi, digits=10):
    def fmt(v):
        i, j = divmod(abs(v), 10**digits)
        return ("-" if v < 0 else "") + f"{i}.{j:0{digits}d}"

    assert isinstance(lo, F) and isinstance(hi, F) and lo <= hi
    return fmt((lo * 10**digits).__floor__()), fmt((hi * 10**digits).__ceil__())


SITES = range(5)
EDGES = list(combinations(SITES, 2))
CUTS = list(combinations(SITES, 1)) + EDGES
A = list(product(range(10), repeat=3))
C = list(product(range(15), repeat=3))
X = list(product(SITES, repeat=3))
ORDER = list(permutations(range(3)))
W = (1, -1, 0, 0, 0)
U = (1, 1, -1, -1, 0)
V = (1, 1, -1, 0, -1)
MARKS = [tuple(prod(f[i] for i in x) for f in (W, U, V)) for x in X]
SEED = json.loads(Path(__file__).with_name("mark-inputs.json").read_text())
SINGLE = [1, 13, 13, 13, 13, 13, 13, 7, 7, 7]
PRIOR = [prod(SINGLE[i] for i in a) for a in A]
assert sum(PRIOR) == 10**6
PLUS, MINUS, EARLY = (0,), (1,), (0, 1)
MAIN = C.index((5, 5, 5))


def pack(t, n):
    i, j, k = t
    return (i * n + j) * n + k


def terms(a):
    for choices in product(range(2), repeat=3):
        x = pack((EDGES[i][b] for i, b in zip(a, choices)), 5)
        e = pack((EDGES[i][1 - b] for i, b in zip(a, choices)), 5)
        t = sum(MARKS[x])
        yield x, e, (3 + t, 3 - t)


EVENT = [list(terms(a)) for a in A]
N = [[sum(h[s] for _, _, h in row) for row in EVENT] for s in EARLY]
assert all(x > 0 and y > 0 and x + y == 48 for x, y in zip(*N))


def images(labels, perm, maps):
    ix = [
        {i: labels.index(tuple(sorted(p[j] for j in c))) for i, c in enumerate(labels)}
        for p in maps
    ]
    return [
        pack((f[t[j]] for f, j in zip(ix, perm)), len(labels))
        for t in product(range(len(labels)), repeat=3)
    ]


def symmetry_group():
    for perm, flip, high in product(ORDER, range(2), product(range(2), repeat=3)):
        if sum(high) % 2:
            continue
        maps = [(b, 1 - b, 2, 3 + flip, 4 - flip) for b in high]
        ae = images(EDGES, perm, maps)
        ac = images(CUTS, perm, maps)
        assert sorted(ae) == list(range(1000)) and sorted(ac) == list(range(3375))
        assert ac[MAIN] == MAIN and [PRIOR[b] for b in ae] == PRIOR
        for x, m in zip(X, MARKS):
            y = pack((p[x[j]] for p, j in zip(maps, perm)), 5)
            assert sum(m) == sum(MARKS[y])
        yield ae, ac


G = list(symmetry_group())
AR = [min(g[i] for g, _ in G) for i in range(len(A))]
CR = [min(g[i] for _, g in G) for i in range(len(C))]
MASS = Counter()
for a, j in enumerate(AR):
    MASS[j] += PRIOR[a]
ALLOWED = [[i for i, (x, y) in enumerate(EDGES) if (x in c) != (y in c)] for c in CUTS]
CELLS = {
    c: [pack(t, 10) for t in product(*(ALLOWED[j] for j in C[c]))]
    for c in sorted(set(CR))
}
assert (len(G), len(MASS), len(CELLS), sum(map(len, CELLS.values()))) == (
    48,
    56,
    181,
    26912,
)
assert sum(len(CELLS[c]) for c in CR) == 1000 * 512
assert len(CELLS[MAIN]) == 216
DEN = 1 << 64
TOTAL = 10**6 * len(G) * DEN


def profile(signs):
    return [
        [(125 * s + e, h[s]) for s in signs for _, e, h in row if h[s]] for row in EVENT
    ]


def forecast(table, price):
    """Heuristic only. The certificate treats the returned integers as arbitrary."""
    pairs = [(c, a) for c, aa in CELLS.items() for a in aa]
    n = [sum(h for _, h in row) for row in table]
    cut = np.array([c for c, _ in pairs])
    lam = np.array([price[a] for _, a in pairs])
    i, y, v = map(
        np.array,
        zip(
            *(
                (i, 250 * c + e, h / n[a])
                for i, (c, a) in enumerate(pairs)
                for e, h in table[a]
            )
        ),
    )
    z = np.ones(len(pairs))
    for _ in range(60):
        x = z[i] * v
        score = np.bincount(i, v * np.log(np.bincount(y, x)[y] / x))
        z *= np.exp(1.5 * (score - lam))
        z /= np.bincount(cut, z)[cut]
    return {(c, a): 1 + int(float(w) * DEN) // n[a] for (c, a), w in zip(pairs, z)}


def costs(table, weights):
    """Each weighted cross entropy uses the same positive row denominator."""
    totals = Counter()
    for a, w in weights.items():
        assert w > 0
        for e, h in table[a]:
            totals[e] += w * h
    for a, w in weights.items():
        lo = hi = 0
        for e, h in table[a]:
            low, high = lg(totals[e], w * h)
            lo += h * low
            hi += h * high
        yield a, lo, hi


def policy(z, mass):
    # Round within each edge orbit. Stabilizer averaging makes the lift unambiguous.
    grouped = defaultdict(dict)
    for (c, a), w in z.items():
        if str(c) in mass:
            grouped[AR[a]][c, a] = w * mass[str(c)]
    assert set(grouped) == set(MASS)
    share = {}
    for block in grouped.values():
        total = sum(block.values())
        w = {i: v * DEN // total for i, v in block.items()}
        w[max(block, key=block.get)] += DEN - sum(w.values())
        share.update(w)
    result = {}
    marginal = Counter()
    for key in mass:
        c = int(key)
        stabilizer = [g for g, k in G if k[c] == c]
        assert len(G) % len(stabilizer) == 0
        scale = len(G) // len(stabilizer)
        weights = {
            a: MASS[AR[a]] * scale * sum(share[c, g[a]] for g in stabilizer)
            for a in CELLS[c]
        }
        result[c] = weights
        for g, _ in G:
            for a, w in weights.items():
                marginal[g[a]] += w
    assert sum(sum(w.values()) for w in result.values()) == TOTAL
    assert all(marginal[a] * 10**6 == PRIOR[a] * TOTAL * len(G) for a in range(1000))
    return result


def achieved(weights, table):
    lo = hi = 0
    for block in weights.values():
        for a, low, high in costs(table, block):
            lo += block[a] * low
            hi += block[a] * high
    return F(lo, 48 * P * TOTAL), F(hi, 48 * P * TOTAL)


def ranks(weights, table):
    rows = histories = 0
    for c, block in weights.items():
        totals = Counter()
        terms = [(e, w * h) for a, w in block.items() for e, h in table[a]]
        for e, x in terms:
            totals[e] += x
        assert all(256 * x > totals[e] for e, x in terms)
        rows += len(totals) * CR.count(c)
        histories += len(terms) * CR.count(c)
    return rows, histories


def fixed(key, signs):
    seed = SEED[key]
    table = profile(signs)
    z = forecast(table, [seed["price"][str(j)] / 10**14 for j in AR])
    # Keep the explicit policy insensitive to ordinary last-place float differences.
    grid = {i: (v * 10**11 + DEN // 2) // DEN for i, v in z.items()}
    weights = policy(grid, seed["mass"])
    digest = sha256(json.dumps(weights, sort_keys=True).encode()).hexdigest()
    assert digest == seed["policy_sha256"]
    low, high = achieved(weights, table)
    maximum = Counter()
    for c, aa in CELLS.items():
        for a, _, upper in costs(table, {a: z[c, a] for a in aa}):
            maximum[AR[a]] = max(maximum[AR[a]], upper)
    cap = F(sum(MASS[j] * maximum[j] for j in MASS), 48 * P * 10**6)
    assert low <= high <= cap and cap - low < F(1, 10**11)
    print(key, len(weights), outward(low, cap, 11), ranks(weights, table))
    return (low, cap), weights


def kind(a):
    hi, lo = zip(*(EDGES[j] for j in A[a]))
    return f"{sum(hi) % 2}{lo.count(2)}{min(lo.count(3), lo.count(4))}"


def free():
    q = {a: SEED["free"][kind(a)] for a in CELLS[MAIN]}
    den = sum(q.values())
    assert 250 * min(q.values()) > den and q[111] < q[114]
    costs_by_sign = [
        {a: (low, high) for a, low, high in costs(profile((s,)), q)} for s in EARLY
    ]
    lower = F(sum(q[a] * sum(z[a][0] for z in costs_by_sign) for a in q), 48 * P * den)
    upper = F(max(sum(z[a][1] for z in costs_by_sign) for a in q), 48 * P)
    eps = F(1, 10**6)
    assert lower <= upper and (56 * 250) ** 2 * 2 * (upper - lower) < eps**2
    assert 4 * eps / (1 - eps) < F(1, 10**5)
    print("free", outward(lower, upper, 14), ranks({MAIN: q}, profile(EARLY)))
    for s, rows in enumerate(costs_by_sign):
        ref = [F(rows[a][0], N[s][a] * P) if a in q else lower for a in range(1000)]
        table = profile((s,))
        z = forecast(table, [float(v) * log(2) for v in ref])
        gap = F(100)
        for c, aa in CELLS.items():
            if c == MAIN:
                continue
            for a, _, u in costs(table, {a: z[c, a] for a in aa}):
                gap = min(gap, ref[a] - F(u, N[s][a] * P))
        assert gap > F((1601, 3501)[s], 100000)
        print("unused cut margin", s, outward(gap, gap, 8))
    return (lower, upper), q


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def main():
    early, _ = fixed("early", EARLY)
    p, plus = fixed("plus", PLUS)
    m, minus = fixed("minus", MINUS)
    late = add(p, m)
    reverse = add(achieved(plus, profile(MINUS)), achieved(minus, profile(PLUS)))
    print("late", outward(*late, 11), "reversed", outward(*reverse, 11))
    assert reverse[1] < early[0] and early[1] < late[0]
    optimum, q = free()
    omitted = tuple(F(3 * v, 2 * P) for v in lg(6))
    assert late[1] < optimum[0] and optimum[1] < omitted[0]
    assert early[0] > F(3776, 1000)
    assert 2 * (300000 * F(3776, 1000) - 1100001) ** 2 > 112 * 300000 * 8**2
    for label, rate in (("fixed", late), ("free", optimum)):
        triple = rate[1]
        slopes = triple / 3, 2 * triple / 15, F(lg(3)[1], 8 * P) + triple / 12
        assert max(slopes[1:]) < F(lg(3)[0], 3 * P)
        print(
            label,
            "per flag, direct and split upper",
            [outward(v, v, 6)[1] for v in slopes],
        )
    print("omission", outward(*omitted, 11))
    return (plus, minus), q


if __name__ == "__main__":
    main()
