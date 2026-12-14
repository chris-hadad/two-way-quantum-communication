"""Crossing after one noisy joint report. Direct primal and dual certificates."""

from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import log2, prod

if not __debug__:
    raise SystemExit("Enable assertions.")
getcontext().prec = 55
SITES = range(5)
EDGES = list(combinations(SITES, 2))
WORDS = list(product(EDGES, repeat=2))
# Orient each unordered cut by naming the side containing site 0.
PARTS = [(0,) + t for k in range(4) for t in combinations(range(1, 5), k)]
CUTS = list(product(PARTS, repeat=2))
SIGNS = (0, 1)  # plus, minus
BALANCED = list(product((2, 3), repeat=2))


def kind(a):
    return 2 * (0 in a[0]) + (0 in a[1])


def sizes(r):
    return tuple(map(len, r))


def separates(a, r):
    return all((i in d) != (j in d) for (i, j), d in zip(a, r))


def b(x, s):
    return 3 if (x == (0, 0)) == (s == 0) else 1  # units of 1/4


def other(a, x):
    return tuple(i + j - u for (i, j), u in zip(a, x))


def word(x, e):
    return tuple(tuple(sorted(t)) for t in zip(x, e))


COMPAT = {a: [r for r in CUTS if separates(a, r)] for a in WORDS}
MULT = {a: Counter(map(sizes, COMPAT[a])) for a in WORDS}
COUNT = Counter(map(kind, WORDS))


@cache
def bits(f):
    return (D(f.numerator).ln() - D(f.denominator).ln()) / D(2).ln()


def row(a, table):
    i = kind(a)
    v = table[i.bit_count()]
    return (v[0], v[2], v[1], v[3]) if i == 2 else v


EARLY = (
    (193521314742, 105021593763, 105021593763, 596435497731),
    (299148170857, 80525582895, 161977413760, 458348832488),
    (446094600439, 115988441599, 115988441599, 321928516363),
)
PLUS = (
    (0, 403896398350, 403896398350, 192207203301),
    (0, 287910436845, 572505060143, 139584503012),
    (0, 437735532354, 437735532354, 124528935292),
)
MINUS = (
    (256096222530, 0, 0, 743903772999),
    (417215901069, 0, 0, 582784093604),
    (660959054170, 0, 0, 339040941083),
)
PRIORS = (
    (457672744970, 223764593309, 223764593309, 94798068412),
    (455135276755, 224055188366, 224055188366, 96754346513),
)
FREE_MINUS = (9194964189, 19253929731, 19253929731, 51957638277)


def prior(free, late):
    if not free:
        return dict.fromkeys(WORDS, F(1, 100))
    p = PRIORS[late]
    return {a: F(p[kind(a)], sum(p) * COUNT[kind(a)]) for a in WORDS}


def replies(a, s, free, late):
    if free:
        z = FREE_MINUS[kind(a)] if late and s else 0
        v = (z, 0, 0, 10**12 - z)
    else:
        v = row(a, (PLUS, MINUS)[s] if late else EARLY)
    return {d: F(t, sum(v) * MULT[a][d]) for d, t in zip(BALANCED, v)}


def primal(p, rules):
    # Compute both the entropy before reading sides and the actual terminal
    # marginal spectra. Nothing here measures a loss in the protocol.
    assert min(p.values()) >= 0 and sum(p.values()) == 1
    ae, ee, xe = Counter(), Counter(), Counter()
    pre = Counter()
    mass = Counter()
    for a in WORDS:
        for s in SIGNS:
            q = rules[a, s]
            assert min(q.values()) >= 0
            assert sum(q.get(sizes(r), 0) for r in COMPAT[a]) == 1
            for r in COMPAT[a]:
                t = q.get(sizes(r), 0)
                if not t:
                    continue
                for x in product(*a):
                    e = other(a, x)
                    sides = tuple(i in d for i, d in zip(x, r))
                    assert all((j in d) != h for j, d, h in zip(e, r, sides))
                    m = p[a] * t * b(x, s) / 16
                    leaf = s, r, sides
                    mass[leaf] += m
                    ae[leaf, a] += m
                    ee[leaf, e] += m
                    xe[s, r, e, x] += m
                    pre[s, r, e] += m
    assert sum(mass.values()) == 1
    signed = defaultdict(D)
    for table, sign in ((ae, -1), (ee, 1)):
        for (leaf, _), m in table.items():
            signed[leaf] += sign * D(m.numerator) / D(m.denominator) * bits(m)
    assert min(signed.values()) >= -D("1e-45")
    value = sum(
        D(m.numerator) / D(m.denominator) * bits(pre[s, r, e] / m)
        for (s, r, e, x), m in xe.items()
    )
    assert abs(sum(signed.values()) - value) < D("1e-45")
    return value, len(mass)


# Starting guesses only. Log loss on every physical hit certifies the result.
TARGETS = {
    (False, False): ((2.59069992512, 2.56247324957, 2.48132739086),),
    (False, True): (
        (0.66507252921, 0.67736494771, 0.74906467090),
        (1.92958448776, 1.88099317634, 1.75019001068),
    ),
    (True, False): ((2.56703003586,) * 3,),
    (True, True): (
        (0.65911770914, 0.65819424948, 0.84862288481),
        (1.90792648878, 1.90884994844, 1.71842131311),
    ),
}


def propose(free, late):
    # Fit a positive prediction per (sign, cut, loss), choosing the same
    # parameters at relabeled cuts. These need not be physical prior weights.
    result = {}
    for d in product(range(1, 5), repeat=2):
        r = tuple(tuple(range(i)) for i in d)
        reps = {kind(a): a for a in WORDS if separates(a, r)}
        for k, target in enumerate(TARGETS[free, late]):
            signs = (k,) if late else SIGNS
            terms = defaultdict(list)
            for c, a in reps.items():
                for x in product(*a):
                    e = other(a, x)
                    axes = [
                        [i for i in SITES if (i in u) != (j in u)] for j, u in zip(e, r)
                    ]
                    for s in signs:
                        v = Counter()
                        for y in product(*axes):
                            v[kind(word(y, e))] += b(y, s)
                        terms[c].append((b(x, s), list(v.items())))
            weights = {c: 1.0 for c in reps}
            for _ in range(200):
                new = {}
                for c in reps:
                    cost = (
                        sum(
                            z
                            * log2(sum(w * weights[j] for j, w in v) / (z * weights[c]))
                            for z, v in terms[c]
                        )
                        / 16
                    )
                    new[c] = weights[c] * 2 ** (cost - target[c.bit_count()])
                weights = {c: t / max(new.values()) for c, t in new.items()}
            for s in signs:
                for c, w in weights.items():
                    result[s, d, c] = max(1, round(w * 10**14))
    return result


def dual(free, late):
    # NO symmetry reduction in verification. Include all singleton cuts.
    v = propose(free, late)
    den = Counter()
    for a in WORDS:
        for r in COMPAT[a]:
            for x in product(*a):
                for s in SIGNS:
                    den[s, r, other(a, x)] += b(x, s) * v[s, sizes(r), kind(a)]
    assert len(den) == 2 * 225 * 25
    caps = []
    for a in WORDS:
        price = defaultdict(D)
        for r in COMPAT[a]:
            for x in product(*a):
                for s in SIGNS:
                    z = b(x, s)
                    w = z * v[s, sizes(r), kind(a)]
                    total = den[s, r, other(a, x)]
                    assert 0 < w <= total <= 48 * 10**14
                    price[s, r] += z * bits(F(total, w)) / 16
        if late:
            caps.append(sum(max(price[s, r] for r in COMPAT[a]) for s in SIGNS))
        else:
            caps.append(max(sum(price[s, r] for s in SIGNS) for r in COMPAT[a]))
    return max(caps) if free else sum(caps) / 100


def coupling(q):
    # Fix both named sides to 012, then vary only each local edge.
    rows = [(1, 3), (0, 3)]
    r = ((0, 1, 2),) * 2
    assert all(separates(a, r) for a in product(rows, repeat=2))
    u, v, w, z = [q[a, 1][sizes(r)] for a in product(rows, repeat=2)]
    assert u * z != v * w
    assert any(q[a, 0] != q[a, 1] for a in WORDS)
    assert b((0, 0), 0) * b((1, 1), 0) != b((0, 1), 0) * b((1, 0), 0)


def checks():
    assert len(WORDS) == 100 and len(CUTS) == 225
    assert all(len(v) == 64 for v in COMPAT.values())
    assert all(sum(b(x, s) for s in SIGNS) == 4 for x in product(SITES, repeat=2))
    for free in (False, True):
        bounds = []
        for late in (False, True):
            p = prior(free, late)
            q = {(a, s): replies(a, s, free, late) for a in WORDS for s in SIGNS}
            if late:
                coupling(q)
            else:
                assert all(q[a, 0] == q[a, 1] for a in WORDS)
            lo, leaves = primal(p, q)
            hi = dual(free, late)
            print(
                "free prior",
                free,
                "late",
                late,
                "leaves",
                leaves,
                "bounds",
                f"{lo:.13f}",
                f"{hi:.13f}",
            )
            assert -D("1e-42") <= hi - lo < D("1e-9")
            bounds.append((lo, hi))
        assert bounds[0][1] + D("0.000014") < bounds[1][0] < bits(F(6))
    fair = {(a, s): dict.fromkeys(BALANCED, F(1, 36)) for a in WORDS for s in SIGNS}
    tilt = fair.copy()
    for a in WORDS:
        if kind(a) == 3:
            for s in SIGNS:
                tilt[a, s] = {
                    d: F(prod(11 if i == 3 - s else 9 for i in d), 3600)
                    for d in BALANCED
                }
    coupling(tilt)
    normal = prior(False, False)
    signs = {(0, 1): 1, (1, 2): -1, (2, 3): 1, (0, 3): -1}
    cycle = {a: F(2 + prod(signs.get(u, 0) for u in a), 200) for a in WORDS}
    assert cycle != normal
    for x in product(SITES, repeat=2):
        assert sum(cycle[a] for a in WORDS if x[0] in a[0] and x[1] in a[1]) / 4 == F(
            1, 25
        )
    for name, p in (("fresh", normal), ("cycle", cycle)):
        values = [primal(p, k)[0] for k in (fair, tilt)]
        print(name, "fair and tilt", *(f"{t:.13f}" for t in values))
        assert values[1] > values[0]


if __name__ == "__main__":
    checks()
