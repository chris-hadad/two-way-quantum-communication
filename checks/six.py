"""A connected six-signal instrument. Exact masses and signed entropy bounds."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions.")

F = (1, -1, 0, 0, 0)
SITES = tuple(range(5))
PAIRS = tuple(combinations(SITES, 2))
EDGES = ((0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5))
P = 125_000
K = 10**47
C = 121
UNIT = 320 * P
AUX = 64 * C
NORMAL = UNIT + 4 * AUX
EPS = (-1, 1, 1, 1)
SIGNS = tuple(product((-1, 1), repeat=4))


def monomials(x):
    return tuple(x[i] * x[j] * x[k] for i, j, k in EDGES)


def signed(b, v):
    return sum(i * j for i, j in zip(b, v))


@cache
def bounds(n):
    # Lower and upper bounds on K ln(n) by binary shifts and atanh.
    assert n > 0
    if n == 1:
        return 0, 0
    shift = n.bit_length() - 1 if n > 2 else 0
    scale = 1 << shift
    a, b = n - scale, n + scale
    assert 0 <= 3 * a <= b and 2 * K * 9 < 8 * 111 * 3**111
    lo = sum(2 * K * a**i // (i * b**i) for i in range(1, 111, 2))
    hi = lo + 56
    if shift:
        lo += shift * bounds(2)[0]
        hi += shift * bounds(2)[1]
    return lo, hi


def interval(terms, total):
    lo = hi = 0
    for x, c in terms.items():
        a, b = bounds(x)
        lo += min(c * a, c * b)
        hi += max(c * a, c * b)
    values = [Q(y, total * z) for y in (lo, hi) for z in bounds(2)]
    assert max(values) - min(values) < Q(1, 10**38)
    return min(values), max(values)


def physical():
    # One-axis orbit and the two actual crossing mixtures.
    cuts = [c for c in PAIRS if c != (0, 1)]

    def crossed(c, a):
        return len(set(c) & set(a)) == 1

    q, d, sign = {}, {}, {}
    for a in PAIRS:
        orbit = Counter(tuple(sorted(g[i] for i in a)) for g in permutations(SITES))
        assert orbit == dict.fromkeys(PAIRS, 12)
        active = [c for c in cuts if crossed(c, a)]
        q[a] = Q(sum(i >= 2 for i, _ in active), 18)
        d[a] = Q(sum(i < 2 for i, _ in active), 36)
        sign[a] = Q(sum(F[i] for i, _ in active), 36)
        assert q[a] == Q(int(a != (0, 1)), 9)
        assert sign[a] == q[a] * sum(F[i] for i in a) / 4
    assert sum(q.values()) == sum(d.values()) == 1 and sum(sign.values()) == 0
    # The conditional D laws on all 1,000 triple words. In the four
    # auxiliaries the remaining factors are Q, identical to the main law.
    for word in product(PAIRS, repeat=3):
        u = prod(sum(F[i] for i in a) for a in word)
        for b in (-1, 1):
            tilted = prod(d[a] for a in word) - b * prod(sign[a] for a in word)
            assert tilted >= 0
            assert AUX * tilted + b * C * u * prod(q[a] for a in word) == (
                AUX * prod(d[a] for a in word)
            )
    assert UNIT > 4 * C
    # A double mark can be supported only on one auxiliary triple.
    support = sum(
        9 ** (6 - sum(m))
        for m in product((0, 1), repeat=6)
        if any({i for i, v in enumerate(m) if v} <= set(e) for e in EDGES)
    )
    assert 0 < support < 10**6
    # Complete survivor law before any measurement. Units 1/72 per site.
    qx, dx = [
        tuple(sum(t[a] / 2 for a in PAIRS if x in a) for x in SITES) for t in (q, d)
    ]
    assert qx == tuple(Q(j, 72) for j in (12, 12, 16, 16, 16))
    assert dx == tuple(Q(j, 72) for j in (15, 15, 14, 14, 14))
    norm = NORMAL * 72**6
    hist = Counter()
    moment = 0
    for x in product(SITES, repeat=6):
        a = [12 if i < 2 else 16 for i in x]
        z = [15 if i < 2 else 14 for i in x]
        count = UNIT * prod(a) + AUX * sum(
            prod(z[i] if i in e else a[i] for i in range(6)) for e in EDGES
        )
        hist[count] += 1
        u = monomials(tuple(F[i] for i in x))
        g = signed(EPS, u)
        assert abs(g) <= 2 and P > 4
        assert sum(P + s * g for s in (-1, 1)) == 2 * P
        assert sum(prod(P + i * j for i, j in zip(b, u)) for b in SIGNS) == (2 * P) ** 4
        moment += count * max(0, 4 * abs(g) - 1) ** 2
    assert sum(hist.values()) == 5**6 and sum(x * k for x, k in hist.items()) == norm
    terms = Counter({norm: norm, 2: -6 * norm})
    for x, k in hist.items():
        terms[x] -= x * k
    low, high = interval(terms, norm)
    assert Q(7849705, 10**6) < low < high < Q(7849706, 10**6)
    print("Prior support and initial ceiling in bits", support, f"{float(low):.12f}")
    early_loss = Q(moment * K, 32 * P**2 * norm * bounds(2)[1])
    assert early_loss > Q(4208, 10**15)
    assert Q(49 * K, 128 * 27 * P**2 * bounds(2)[1]) > Q(1309, 10**15)
    print("Compulsory single-sign early loss at least", f"{float(early_loss):.12g}")
    return early_loss


def symmetries():
    # Every permutation of the four triples is induced by an axis permutation.
    assert (
        sum(
            all(tuple(sorted(p[i] for i in e)) in EDGES for e in EDGES)
            for p in permutations(range(6))
        )
        == 24
    )
    for b in SIGNS:
        assert {
            tuple(x * z for x, z in zip(b, monomials(r)))
            for r in product((-1, 1), repeat=6)
        } == {x for x in SIGNS if prod(x) == prod(b)}
        # Normalize the marked signs on the first auxiliary triple.
        assert {
            tuple(x * z for x, z in zip(b, monomials(r)))
            for r in product((-1, 1), repeat=6)
            if prod(r[:3]) == 1
        } == {x for x in SIGNS if x[0] == b[0] and prod(x) == prod(b)}

    # On one-mark words the prior is constant. For each split find two
    # nontrivial local minors, using physical survivor choices throughout.
    def rank_two(table, split):
        def mix(z):
            return tuple(s if i in split else 1 for i, s in enumerate(z))

        u = (1,) * 6
        for x in product((-1, 1), repeat=6):
            left = mix(x)
            right = tuple(i * j for i, j in zip(left, x))
            if table(u) * table(x) != table(left) * table(right):
                return True
        return False

    for mask in range(1, 32):
        split = {i for i in range(6) if (mask >> i) & 1}
        assert any(0 < len(split.intersection(e)) < 3 for e in EDGES)
        for b in (EPS, (1, 1, 1, 1)):
            assert rank_two(lambda x: UNIT + C * signed(b, monomials(x)), split)
            assert rank_two(lambda x: P + signed(b, monomials(x)), split)
            assert rank_two(
                lambda x: prod(P + y * z for y, z in zip(b, monomials(x))), split
            )
    print("All signs, local minors and 31 bipartitions passed.")


def alphabet(aux):
    side = (0, 4) if aux else (3, 4)
    bins = Counter()
    for x, e in permutations(SITES, 2):
        if (x in side) != (e in side):
            bins[F[x], F[e], int(x not in side)] += 1
    assert sum(bins.values()) == 12
    return [(*key, count) for key, count in bins.items()]


def templates(aux):
    # Equal marks and sides give equal weights. Compress physically
    # identical cells and rows, retaining both multiplicities.
    axes = [alphabet(aux and i < 3) for i in range(6)]
    rows = defaultdict(Counter)
    for cell in product(*axes):
        x, e, side, freq = zip(*cell)
        u = monomials(x)
        v = monomials(tuple(a + b for a, b in zip(x, e))) if not aux else ()
        rows[e, side][u, v] += prod(freq)
    types = Counter()
    for (_, side), row in rows.items():
        rank = 3 ** sum(side) * 2 ** (6 - sum(side))
        repeat, rem = divmod(sum(row.values()), rank)
        assert not rem and repeat > 0
        assert all(v % repeat == 0 for v in row.values())
        types[tuple(sorted((u, v, k // repeat) for (u, v), k in row.items()))] += repeat
    assert sum(types.values()) == 5**6
    assert sum(r * sum(k for _, _, k in z) for z, r in types.items()) == 12**6
    print("Auxiliary, original rows, distinct types", aux, 5**6, len(types))
    return types


def score(tables, mode, probe=1):
    # Parities are averaged BEFORE multiplying by the physical masses.
    terms = Counter()
    total = 0
    product_mode = mode == "product"
    early = mode.startswith("early")
    lottery = mode == "lottery"
    if mode == "early-product":
        product_mode = True
    denom = P**4 if product_mode else P
    cases = 0
    for aux, rows in enumerate(tables):
        parities = (-1, 1) if product_mode else (-1,)
        first = (-1, 1) if early else (-1,)
        for parity, j, die in product(parities, first, range(4 if lottery else 1)):
            b = (j, 1, 1, j * parity)
            cases += int(not aux)

            @cache
            def weight(u, v):
                val = AUX * 4 if aux else UNIT + (0 if early else C * signed(b, v))
                if product_mode:
                    z = prod(P + probe * s * t for s, t in zip(b, u))
                elif lottery:
                    z = P + 4 * b[die] * u[die]
                else:
                    z = P + probe * signed(b, u)
                return val * z

            for row, freq in rows.items():
                count = sum(weight(u, v) * k for u, v, k in row)
                total += count * freq
                terms[count] += count * freq
                for u, v, k in row:
                    y = weight(u, v)
                    assert y * 1024 > count > 0
                    terms[y] -= k * freq * y
    assert total == cases * NORMAL * denom * 12**6
    assert sum(terms.values()) == 0
    terms[6] -= total * 3
    lo, hi = interval(terms, total)
    print(mode, probe, "change in bits", f"{float(lo):.15g}", f"{float(hi):.15g}")
    return lo, hi


def main():
    lower = physical()
    symmetries()
    tables = [templates(bool(a)) for a in (0, 1)]
    for mode, digits in (("single", 104147390039), ("product", 104147390330)):
        lo, hi = score(tables, mode)
        assert Q(digits, 10**25) < lo < hi < Q(digits + 1, 10**25)
        assert lo > Q(889, 10**17)
        assert hi < 2 * Q(478098, 10**19)
        for probe in (0, -1):
            assert score(tables, mode, probe)[1] < 0
        early = score(tables, "early-" + mode)
        assert (
            -Q(6842, 10**15)
            < early[0]
            < early[1]
            < (-lower if mode == "single" else -Q(1309, 10**15))
        )
    assert score(tables, "lottery")[1] < 0


if __name__ == "__main__":
    main()
