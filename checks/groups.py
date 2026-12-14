"""Check the four-class boundary with integer products and loss incidences."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import log2, prod

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

SIZES = (3, 3, 2)
REGION = (0, 0, 0, 1, 1, 1, 2, 2)
SITES = range(8)
AXES = range(3)
CELLS = range(9)
D = tuple(x * y for x, y in product(SIZES, repeat=2))
ALPHABET = sorted(
    {
        tuple(sum(REGION[i] == j for i in word) for j in AXES)
        for word in combinations(SITES, 3)
    }
)
WORDS = list(product(ALPHABET, repeat=2))
HITS = [tuple(x * y for x, y in product(a, b)) for a, b in WORDS]
ALL = range(len(WORDS))
PARITY = ((0,), (1, 2), (3, 6), (4, 8), (5, 7))
CROSS = ((0,), (1, 2, 3, 6), (4, 8), (5, 7))
SPLIT = ((0,), (1, 2), (3, 6), (4, 5, 7, 8))
LIMIT = {4: 7049, 5: 7010}  # Thousandths, before log base two


def partitions(n, k):
    """Place the largest element last, in a new last block or an existing one."""
    if k == n:
        yield tuple((i,) for i in range(n))
    elif k == 1:
        yield (tuple(range(n)),)
    else:
        for p in partitions(n - 1, k - 1):
            yield (*p, (n - 1,))
        for p in partitions(n - 1, k):
            for j, g in enumerate(p):
                yield (*p[:j], (*g, n - 1), *p[j + 1 :])


def orbit(p):
    ans = set()
    for a, b, tr in product((False, True), repeat=3):
        perm = []
        for i, j in product(AXES, repeat=2):
            i = 1 - i if a and i < 2 else i
            j = 1 - j if b and j < 2 else j
            perm.append(3 * j + i if tr else 3 * i + j)
        ans.add(tuple(sorted(tuple(sorted(perm[i] for i in g)) for g in p)))
    return ans


def removal(u, i):
    return tuple(
        tuple(v - (r == j) for r, v in enumerate(t))
        for t, j in zip(WORDS[u], divmod(i, 3))
    )


@cache
def blocks(g):
    """Connected components on counts, joining words with a common loss."""
    adjacent = defaultdict(set)
    active = set()
    for u, h in enumerate(HITS):
        for i in g:
            if h[i]:
                adjacent[removal(u, i)].add(u)
                active.add(u)
    pieces = []
    while active:
        seen = {min(active)}
        while True:
            enlarged = seen.union(*(a for a in adjacent.values() if a & seen))
            if seen == enlarged:
                break
            seen = enlarged
        active -= seen
        pieces.append(tuple(sorted(seen)))
    return pieces


def predictor(p, finer):
    return [(g, us) for g in p for us in (blocks(g) if finer else [ALL])]


def products(p, prior, finer=True, pinch=()):
    """Return the ratio before logs for each individual count pattern."""
    num = [1] * len(WORDS)
    den = num.copy()
    assert len(prior) == 81 and all(type(x) is int and x > 0 for x in prior)
    for g, subset in predictor(p, finer):
        strata = [(u,) for u in subset] if g == pinch else [subset]
        ep = Counter()
        for us in strata:
            q = {i: sum(prior[u] * HITS[u][i] for u in us) for i in g}
            for u in us:
                h = HITS[u]
                m = sum(h[i] for i in g)
                if m == 0:
                    continue
                den[u] *= m**m
                for i in g:
                    if h[i]:
                        assert q[i] > 0
                        num[u] *= (D[i] * sum(q.values())) ** h[i]
                        den[u] *= q[i] ** h[i]
                        if g == pinch:
                            ep[removal(u, i)] += prior[u] * h[i]
        if g == pinch:
            for u in subset:
                for i in g:
                    k = HITS[u][i]
                    if k:
                        num[u] *= ep[removal(u, i)] ** k
                        den[u] *= (prior[u] * k) ** k
    return list(zip(num, den))


def control(p):
    """Use explicit predictor weights for the two exceptional orbits."""
    w = [[1] * 9 for _ in AXES for _ in AXES]
    if p == PARITY:
        w[3][4] = w[4][3] = 1722
        w[4][5] = w[5][4] = 3197
        w[4][4] = 164
    else:
        assert p == CROSS
        for i, entries in enumerate(((2525, 2246), (2172, 7051), (1031, 643))):
            for j, v in enumerate(entries, start=6):
                w[i][j] = w[j][i] = v
        w[3][4] = w[4][3] = 1_270_000_000
        w[4][4] = 1_430_000_000
        w[4][5] = w[5][4] = 3_020_000_000
        w[5][5] = 39_000
    prior = sum(w, [])
    ordinary = products(p, prior)
    limit = LIMIT[len(p)]
    if p == PARITY:
        assert all(a * 1000**9 < b * limit**9 for a, b in ordinary)
        print(
            "Five-class parity, worst bits", max(log2(a / b) / 9 for a, b in ordinary)
        )
        return
    charged = products(p, prior, pinch=(1, 2, 3, 6))
    vals = []
    for u, (a, b) in enumerate(ordinary):
        t = sum(s[0] for s in WORDS[u])
        if t != 2:
            # Fixed total number of occupied A sites. Use the unprojected input.
            assert (
                2 ** (6 * 5) * 3 ** (t * 5) * 5 ** ((6 - t) * 5)
                < (t**t * (6 - t) ** (6 - t)) ** 5 * 2**42
            )
            continue
        c, d = charged[u]
        # 97 and 3 parts of the two entropy comparisons. No rounded logs here.
        assert a**97 * c**3 * 1000**900 < b**97 * d**3 * limit**900
        assert (a**97 * c**3) ** 5 < (b**97 * d**3) ** 5 * 2**12672
        vals.append((97 * log2(a / b) + 3 * log2(c / d)) / 900)
    assert len(vals) == 21
    print("Four-class cross, worst bits", max(vals))


def component_example():
    """Check a physical prior where the component comparison exceeds the target."""
    r = {31: 3, 39: 3, 41: 7, 49: 7}
    for u, weight in r.items():
        balanced, changed = sorted(WORDS[u], key=lambda x: x != (1, 1, 1))
        assert balanced == (1, 1, 1)
        assert changed == ((1, 2, 0) if weight == 7 else (1, 0, 2))
    a = b = 1
    for g, subset in predictor(CROSS, True):
        q = {i: sum(r.get(u, 0) * HITS[u][i] for u in subset) for i in g}
        for i in g:
            if q[i]:
                a *= (D[i] * sum(q.values())) ** q[i]
                b *= q[i] ** q[i]
        for u in subset:
            m = sum(HITS[u][i] for i in g)
            if m and u in r:
                b *= m ** (m * r[u])
    assert a > b * 3 ** (16 * sum(r.values()))
    print("Component comparison alone", log2(a / b) / (9 * sum(r.values())))


def propose(p, finer, limit):
    """Propose integer weights. Only products() can certify a bound."""
    hs = np.array(HITS)
    tables, dims = [], []
    for g, us in predictor(p, finer):
        t = np.zeros_like(hs[:, g])
        t[us, :] = hs[us, :][:, g]
        tables.append(t)
        dims.extend(D[i] for i in g)
    h = np.column_stack(tables)
    s = np.column_stack([a.sum(1) for a in tables])
    repeated = np.repeat(np.arange(s.shape[1]), [a.shape[1] for a in tables])
    base = h @ np.log2(dims) - (s * np.log2(np.maximum(1, s))).sum(1)
    w = np.full(len(WORDS), 1 / len(WORDS))
    for j in range(4000 if finer else 160):
        scores = base + h @ (
            np.log2((w @ s)[repeated]) - np.log2(np.maximum(1e-80, w @ h))
        )
        if (
            j in (0, 5, 10, 20, 40, 80, 159, 500, 1600, 3999)
            or scores.max() < 9 * log2(limit / 1000) - 0.0001
        ):
            yield [int(round(10**20 * x)) + 1 for x in w]
            if scores.max() < 9 * log2(limit / 1000) - 0.0001:
                return
        w *= np.exp2(scores / 9)
        w = w / w.sum() + 1e-20


def prove(p):
    if p in (PARITY, CROSS):
        control(p)
        return "special"
    if p == SPLIT:
        # Product predictor with the class sizes, for the count (1,2) per axis.
        for h in HITS:
            m = [sum(h[i] for i in g) for g in p]
            a = prod(sum(D[i] for i in g) ** v for g, v in zip(p, m))
            b = prod(v**v for v in m)
            assert a * 2**12 <= b * (3 * 5**2) ** 6
        return "split"
    limit = LIMIT[len(p)]
    for finer in (False, True):
        for w in propose(p, finer, limit):
            if all(a * 1000**9 < b * limit**9 for a, b in products(p, w, finer)):
                return "components" if finer else "ordinary"
    raise AssertionError(p)


def physical_check():
    words = list(combinations(SITES, 3))
    axes = {}
    for s in words:
        t = tuple(sum(REGION[i] == a for i in s) for a in AXES)
        axes[s] = t
    counts = Counter()
    histories = Counter()
    for s, t in product(words, repeat=2):
        u = WORDS.index((axes[s], axes[t]))
        counts[u] += 1
        for i, j in product(s, t):
            k = 3 * REGION[i] + REGION[j]
            e = tuple(
                tuple(
                    sum(REGION[site] == a and site != y for site in word) for a in AXES
                )
                for word, y in ((s, i), (t, j))
            )
            assert removal(u, k) == e
            histories[u, k] += 1
    assert len(counts) == 81 and sum(histories.values()) == 28_224
    for u, k in product(ALL, CELLS):
        assert histories[u, k] == counts[u] * HITS[u][k]
    for p in (CROSS, PARITY, SPLIT):
        for g in p:
            assert len({(i // 3 == 0) + (i % 3 == 0) for i in g}) == 1
    assert 7010**9 < 7049**9 < 1000**9 * 3**16
    assert 2**12 * 3**16 < (3 * 5**2) ** 6
    print(
        "28,224 histories, 81 count patterns. Four-class split",
        (2 * log2(3) + 4 * log2(5 / 2)) / 3,
    )


def main():
    physical_check()
    component_example()
    for k, size in ((5, 6951), (4, 7770)):
        totals = Counter()
        checked = set()
        for p in partitions(9, k):
            if p in checked:
                continue
            reps = orbit(p)
            assert not reps & checked
            checked.update(reps)
            totals[prove(min(reps))] += len(reps)
        assert len(checked) == size == sum(totals.values())
        assert totals["split"] == (4 if k == 4 else 0)
        assert totals["special"] == 4
        print(k, "classes", dict(totals))


if __name__ == "__main__":
    main()
