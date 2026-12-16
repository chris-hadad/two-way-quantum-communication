"""Missing colors on three saved flags. Python 3, standard library only."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod

if not __debug__:
    raise SystemExit("Enable assertions")

colors = (0, 0, 1, 1, 2)
color_set = set(colors)
sites = tuple(range(5))
pairs = tuple(combinations(sites, 2))
orders = tuple(permutations(range(3)))
alphabet = tuple(product(range(3), repeat=3))
cuts = tuple(frozenset(s) for size in (1, 2) for s in combinations(sites, size))
crossing = {a: [r for r in cuts if len(r.intersection(a)) == 1] for a in pairs}


def support(u):
    """All omissions compatible with a word or a list of isolated colors."""
    return tuple(a for a in orders if all(i != j for i, j in zip(a, u)))


def other(a, u):
    assert a in support(u)
    return tuple(3-i-j for i, j in zip(a, u))


def signal(u):
    missing = color_set - set(u)
    if len(missing) == 1:
        return next(iter(missing))
    return 3 if not missing else 0  # Complete the column on the unused constants.


def target(a, c):
    return tuple(c if c != i else (c+1) % 3 for i in a)


def report(u, m):
    s = signal(u)
    return s if s < m else 0


def reply(a, s):
    if s < 3:
        return {target(a, s): F(1)}
    return {r: F(1, 2) for r in orders if a in support(r)}


def verify_classes():
    for v in alphabet:
        n = support(v)
        assert len(n) == (0 if len(set(v)) == 1 else 2)
        for a in n:
            u = other(a, v)
            assert other(a, u) == v
            if v in orders:
                assert u in orders
            else:
                assert v.count(signal(u)) == 2
        if n:
            eligible = [r for r in alphabet if support(r) == n]
            assert len(eligible) == (1 if v in orders else 2)
            if v in orders:
                assert eligible == [v]

    for a in orders:
        legal = [u for u in alphabet if a in support(u)]
        scores = Counter(support(v) for v in legal)
        assert len(legal) == 8 and sorted(scores.values()) == [1, 1, 2, 2, 2]
        assert Counter(signal(u) for u in legal) == {i: 2 for i in range(4)}
        assert all(scores[support(target(a, c))] == 2 for c in color_set)
        # The two possible histories at a repeated loss use the same target.
        for c in color_set:
            for v in legal:
                if v.count(c) == 2:
                    assert {target(j, c) for j in support(v)} == {target(a, c)}
        for s in range(4):
            assert sum(reply(a, s).values()) == 1
            assert all(r in legal for r in reply(a, s))
    print("48 orientations, 24 loss words, three pairs and two singles per omission")


def omissions(a):
    u = tuple(tuple(colors[j] for j in p) for p in a)
    if any(i == j for i, j in u):
        return None
    v = tuple(3-i-j for i, j in u)
    return v if v in orders else None


def site_reply(a, s):
    v = omissions(a)
    if v is None:
        return {tuple(frozenset([i]) for i, _ in a): F(1)}
    return {tuple(frozenset(i for i in sites if colors[i] == c) for c in r): p
            for r, p in reply(v, s).items()}


def actual(m, early=False, merge=None):
    rows = defaultdict(Counter)
    n = 0
    for a in product(pairs, repeat=3):
        if omissions(a) is None:
            continue
        n += 1
        for x in product(*a):
            e = tuple(i+j-u for (i, j), u in zip(a, x))
            u = tuple(colors[i] for i in x)
            s = report(u, m)
            if merge and s == merge[1]:
                s = merge[0]
            for r, prob in site_reply(a, 0 if early else s).items():
                rows[e, r, s][x] += prob
    assert n == 96
    counts = Counter()
    for row in rows.values():
        assert len(set(row.values())) == 1
        k = len(row).bit_length()-1
        assert 2**k == len(row)
        counts[k] += sum(row.values())
    assert sum(counts.values()) == 768
    return sum(k*v for k, v in counts.items()) / 768, counts


def verify_physics():
    assert len(cuts) == 15 and all(len(rs) == 8 for rs in crossing.values())
    assert factorial(5) == len(pairs)*12
    # The same permutation filter is complete on every input.
    for pair in pairs:
        images = Counter(tuple(sorted((g[pair[0]], g[pair[1]])))
                         for g in permutations(sites))
        assert images == {p: 12 for p in pairs}
    # Complete local columns imply completeness on all Cartesian products.
    for a in product(pairs, repeat=3):
        for s in range(4):
            q = site_reply(a, s)
            assert sum(q.values()) == 1
            for r in q:
                assert all(k in crossing[p] for k, p in zip(r, a))
            assert prod(len(crossing[p]) for p in a) == 512
            assert F(99, 100)*sum(q.values())+512*F(1, 51200) == 1
    for x in product(sites, repeat=3):
        u = tuple(colors[i] for i in x)
        for m in range(1, 5):
            assert 0 <= report(u, m) < m
        assert sum(F(99, 100)*(report(u, 3) == s)+F(1, 300)
                   for s in range(3)) == 1
    for m, gain in enumerate((F(1, 4), F(1, 2), F(3, 4), F(7, 8)), 1):
        y, ranks = actual(m)
        assert y == 2+gain and actual(m, early=True)[0] == F(9, 4)
        print(m, y, "log-rank counts over 768", {i: int(v) for i, v in sorted(ranks.items())})
    for merge in combinations(range(3), 2):
        assert actual(3, merge=merge)[0] == F(5, 2)

    # Lower and upper comparisons on the full-support perturbation.
    # 2^(100 h_2(.01))=100^100 / 99^99. Compare with 2^8.1.
    assert 100**1000 < (2**81)*99**990
    assert F(99, 100)**3*F(11, 4) > F(2668, 1000)
    assert F(99, 100)*F(5, 2)+F(6, 100)+F(81, 1000) == F(2616, 1000)
    print("All binary mergers, both timings, unused columns and interior gap > .052 pass")


def counts(k, m):
    """Count four-symbol strings by their largest selected occupation."""
    assert 1 <= m <= 3
    total = 0
    for i in range(k+1):
        for j in range(k+1-i):
            for h in range(k+1-i-j):
                ways = comb(k, i)*comb(k-i, j)*comb(k-i-j, h)
                total += ways*max((i, j, h)[:m])
    return F(total, 4**k)


def two_blocks():
    freq = (2, 2, 2, 1, 1)
    grid = tuple(product(range(5), repeat=2))

    def score(words):
        # The maximum score is 2 on a listed cell and 0 outside both projections.
        perfect = sum(freq[a]*freq[b] for a, b in words)
        zero = prod(8-sum(freq[a] for a in set(col)) for col in zip(*words))
        return 64+perfect-zero

    assert comb(len(grid), 4) == 12650
    for m in range(1, 5):
        upper = max(map(score, combinations(grid, m)))
        lower = 64*counts(2, m) if m < 4 else score(((0, 0), (1, 1), (2, 2), (0, 1)))
        assert upper == lower
    assert upper == 76 < 80  # Four distinct uniform guesses would give 80.
    for k in (1, 2, 3, 8, 32):
        a, b, c = (counts(k, m) for m in (1, 2, 3))
        assert a == F(k, 4) < b < c
        assert b-a == F(k*comb(2*k, k), 2*4**k)
        print(k, "triples, class bits", a, b, c)


if __name__ == "__main__":
    verify_classes()
    verify_physics()
    two_blocks()
