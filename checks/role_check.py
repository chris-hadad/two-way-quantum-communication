"""Standalone finite controls. Single process, standard library, no inputs."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import isclose, log2, prod

sites = range(5)
H, L = frozenset(range(2)), frozenset(range(2, 5))
pairs = tuple(combinations(sites, 2))
cuts = tuple(frozenset(c) for n in (1, 2) for c in combinations(sites, n))
U, M, W = 0, 1, 2
roles = tuple(permutations((U, M, W)))  # position of each role
kind = {p: len(L.intersection(p)) for p in pairs}
domain = tuple(product(pairs, repeat=3))
support = tuple(a for a in domain if len({kind[p] for p in a}) == 3)
early = 0.5 * (1 + log2(6))
late = early + 0.5


def close(x, y):
    assert isclose(x, y, rel_tol=0, abs_tol=2e-12), (x, y)


def splits(c, t):
    return bool(c & t) and bool(t - c)


def bucket(c):
    return (splits(c, H), splits(c, L))


def crosses(c, p):
    return len(c.intersection(p)) == 1


def placement(a):
    kinds = tuple(kind[p] for p in a)
    return tuple(kinds.index(i) for i in range(3))


def all_rows(a):
    for x in product(*a):
        e = tuple(sum(p) - i for p, i in zip(a, x))
        s = sum(i in H for i in x) >= 2
        eq = (x[0] in H) == (x[1] in H)
        yield x, e, s, eq


def ent(counts):
    n = sum(counts)
    return log2(n) - sum(k * log2(k) for k in counts if k) / n


def cond(rows):
    """Rows are integer counts on (condition, target)."""
    totals = Counter()
    for (g, _), weight in rows.items():
        totals[g] += weight
    return ent(rows.values()) - ent(totals.values())


def check_source():
    assert len(support) == 108 and len(domain) == 1000 and len(cuts) == 15
    for p in pairs:
        orbit = Counter(tuple(sorted(g[i] for i in p)) for g in permutations(sites))
        assert set(orbit) == set(pairs) and set(orbit.values()) == {12}
    # The preparation effects sum to one on all 1000 input columns.
    assert 1000 * 12**3 == 120**3
    for a in domain:
        assert all(sum(crosses(c, p) for c in cuts) == 8 for p in a)
        assert all(crosses(frozenset((p[0],)), p) for p in a)
    graph = {False: defaultdict(set), True: defaultdict(set)}
    equality = Counter()
    for a in support:
        u, m, w = placement(a)
        for x, e, s, eq in all_rows(a):
            assert s == (sum(i in H for i in e) == 1)
            assert eq == ((w if s else u) == 2)
            equality[(e, eq)] += 1
            graph[s][('x', x)].add(('e', e))
            graph[s][('e', e)].add(('x', x))
    for g in graph.values():
        seen, stack = set(), [next(iter(g))]
        while stack:
            v = stack.pop()
            if v not in seen:
                seen.add(v)
                stack.extend(g[v] - seen)
        assert seen == set(g) and len(g) == 90
    close(cond(equality), 2 / 3)
    print('108 supported inputs, 864 orientations, two connected components of 90 vertices')
    print('equality leakage', cond(equality))


allowed = {(c, k): tuple(p for p in pairs if kind[p] == k and crosses(c, p))
           for c in cuts for k in range(3)}
E, C, B, D = (False, False), (True, False), (False, True), (True, True)


def options(a, mode, s):
    u, m, w = placement(a)
    families = [None] * 3
    if mode == 'late':
        if s:
            families[m] = families[w] = 'isolateL'
        else:
            families[m] = families[u] = 'isolateH'
    elif mode == 'early':
        families[m] = E
    elif mode == 'both':
        families = [D] * 3
    elif mode == 'forced':
        return [(frozenset((p[0],)),) for p in a]
    else:
        raise ValueError(mode)

    def qualifies(c, f):
        return (f is None or bucket(c) == f
                or (f == 'isolateL' and len(c) == 1 and c <= L)
                or (f == 'isolateH' and len(c) == 1 and c <= H))

    return [tuple(c for c in cuts if crosses(c, p) and qualifies(c, f))
            for p, f in zip(a, families)]


def forward(mode):
    rows, with_side, fine_read = Counter(), Counter(), Counter()
    for a in support:
        u, m, w = placement(a)
        for x, e, s, eq in all_rows(a):
            msg = {'late': s, 'equal': eq}.get(mode)
            if mode == 'equal':
                # Alice uses only her placement and the received equality bit.
                special = m != 2 and not eq
                assert special == ((u if s else w) == 2)
                opts = options(a, 'late' if special else 'early', u == 2)
            else:
                opts = options(a, mode, s)
            size = prod(map(len, opts))
            assert size > 0 and 576 % size == 0
            for r in product(*opts):
                side = tuple(v in c for v, c in zip(x, r))
                assert all((v in c) != b for v, c, b in zip(e, r, side))
                assert tuple(next(v for v in p if (v in c) == b)
                             for p, c, b in zip(a, r, side)) == x
                g = (e, msg, r)
                rows[g, x] += 576 // size
                with_side[(g, side), x] += 576 // size
                fine_read[(g, a), x] += 576 // size
    assert sum(rows.values()) == len(support) * 8 * 576
    h = cond(rows)
    close(cond(with_side), h)
    close(cond(fine_read), 0)
    print(mode, h)
    return h


def posterior(r, zs, s):
    rows = Counter()
    for z in zs:
        factors = [allowed[r[j], z.index(j)] for j in range(3)]
        scale = prod(map(len, factors))
        assert 24 % scale == 0
        for a in product(*factors):
            for x, e, majority, _ in all_rows(a):
                if majority == s:
                    rows[e, x] += 24 // scale
    assert sum(rows.values()) == len(zs) * 24 * 4
    return cond(rows)


def all_cuts():
    counts = Counter()
    for r in product(cuts, repeat=3):
        b = tuple(map(bucket, r))
        zs = [z for z in roles if all(allowed[r[j], z.index(j)] for j in range(3))]
        counts['examined'] += 1
        if not zs:
            continue
        counts['feasible'] += 1
        if E in b or set(b) == {D}:
            counts['early separated' if E in b else 'early split'] += 1
            close((posterior(r, zs, True) + posterior(r, zs, False)) / 2, early)
        for s in (False, True):
            k, t = (U, B) if s else (W, C)
            if b.count(t) == 2 and all(b[z[k]] != t for z in zs):
                assert len(zs) == 2
                counts['late H' if s else 'late L'] += 1
                close(posterior(r, zs, s), 1 + log2(2 if s else 3))
    print('cut counts', dict(counts))
    assert counts['examined'] == 3375
    assert (counts['early separated'], counts['early split']) == (468, 216)
    assert (counts['late H'], counts['late L']) == (864, 144)


def side_control():
    n = 24
    tested = ties = 0
    for a in range(n + 1):
        for b in range(n + 1 - a):
            for c in range(n + 1 - a - b):
                d = n - a - b - c
                incoming = ent((a, b, c, d))
                observed = ent((a+c, a+d, b+c, b+d))
                gap = observed - 1 - incoming / 2
                assert gap >= -1e-12
                assert (abs(gap) < 1e-12) == (a * b == c * d)
                ties += a * b == c * d
                tested += 1
    print('side distributions checked', tested, 'determinant ties', ties)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check_source()
    side_control()
    all_cuts()
    close(forward('late'), late)
    close(forward('early'), early)
    close(forward('both'), early)
    close(forward('equal'), early + 1 / 6)
    assert forward('forced') < early
    print('PASS')
