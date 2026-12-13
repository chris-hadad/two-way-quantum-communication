"""Exact local checks in the original labels. Run python3 -BS local.py."""

from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, log2, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def half(u):
    return u // 4


def local(u):
    return u % 4


def tag(u):
    # Representative of all ordered divisions. The orbit is counted below.
    return local(u) // 2


def majority(word):
    return int(sum(map(half, word)) >= 2)


def split(pair):
    return len(set(map(tag, pair))) == 2


def insert(table, key, value):
    original = table.setdefault(key, value)
    assert original == value


def original():
    words = list(combinations(range(8), 3))
    keep = [w for w in words if len(set(map(half, w))) == 2]
    assert len(words) == 56 and len(keep) == 48
    assert len(words) * factorial(3) * factorial(5) == factorial(8)
    count = 0
    flags, out = {}, []
    for s in product(words, repeat=2):
        q, r = map(majority, s)
        for x in product(*s):
            count += 1
            if s[0] not in keep or s[1] not in keep:
                continue
            m = half(x[0]) ^ half(x[1])
            e = tuple(tuple(a for a in w if a != b) for w, b in zip(s, x))
            hits = sum(half(i) ^ half(j) == m for i, j in product(*s))
            assert hits == 4 + int((q ^ r) == m)
            insert(flags, (m, e), (hits, q if hits == 4 else None))
            pair = tuple(tuple(a for a in w if half(a) == h)
                         for w, h in zip(s, (q, r)))
            z = tuple(next(a for a in w if half(a) != h)
                      for w, h in zip(s, (q, r)))
            out.append((s, x, e, m, hits, q, pair, z))
    assert count == 28224 and len(out) == 48**2 * 9
    assert Counter((m, h) for _, _, _, m, h, *_ in out) == {
        (m, h): 1152 * h for m in (0, 1) for h in (4, 5)}
    return out


def local_counts():
    # Verify counts for every occupied pair and opposite singleton locally.
    div = list(combinations(range(4), 2))
    for pair, z in product(div, range(4)):
        assert sum(len(set(pair) & set(a)) == 1 for a in div) == 4
        counts = Counter((len(set(pair) & set(a)), int(z in b))
                         for a, b in product(div, repeat=2))
        assert counts[1, 0] == 12 and counts[0, 1] == 3
        assert sum(len(set(pair) & set(a)) == 1 and z != c
                   for a, c in product(div, range(4))) == 12
        assert sum(z not in a and c in pair
                   for a, c in product(div, range(4))) == 6
    for n in range(6, 9):
        assert comb(n, 6) * 6 == n * comb(n - 1, 5)
    # Both sectors of Bob's instrument, then Alice's two basis bras.
    for j, k in product(range(2), repeat=2):
        assert sum((-1)**(h*(1-j)+h*(1-k)) for h in (0, 1)) == 2*(j == k)
        assert sum((-1)**(h*j+h*k) for h in (0, 1)) == 2*(j == k)


def exact_sqrt(f):
    t = F(isqrt(f.numerator), isqrt(f.denominator))
    assert t*t == f
    return t


@lru_cache(None)
def tilted_projectors(cells):
    # Real rank-six projectors on two rows and four columns.
    rows, cols = (sorted({x[i] for x in cells}) for i in (0, 1))
    assert len(rows) == 2 and len(cols) == 4
    total, cases = Counter(), []
    for pair, flip in product(combinations(cols, 2), (1, -1)):
        p = Counter({(x, x): F(1) for x in cells})
        for c, sign in zip(pair, (flip, -flip)):
            u, v = ((i, c) for i in rows)
            p[u, u] = p[v, v] = F(1, 2)
            p[u, v] = p[v, u] = F(-sign, 2)
        assert sum(p[u, u] for u in cells) == 6
        for u, v in product(cells, repeat=2):
            assert sum(p[u, z]*p[z, v] for z in cells) == p[u, v]
        total.update(p)
        cases.append(tuple((u, v, w) for (u, v), w in p.items() if u != v))
    assert len(cases) == 12
    assert all(total[u, v] == 9*int(u == v) for u, v in product(cells, repeat=2))
    return cases


def signed_conversion(entries):
    # Evaluate the impossible part of W on the accepted vector for each outcome.
    def difference(s, y):
        return tuple(int(i in word)-int(i == j)
                     for word, j in zip(s, y) for i in range(8))

    aggregate = F(0)
    for case in tilted_projectors(tuple(sorted(entries))):
        outside = []
        for u, v, amp in case:
            s = entries[u]
            assert sum(j in w for j, w in zip(v, s)) == 1
            outside.append((difference(s, v), v, amp))
        raw = sum(a*b for (e, v, a), (f, y, b) in product(outside, repeat=2)
                  if e == f and v != y)
        assert raw == -1
        aggregate += F(raw, 9*6)
    assert aggregate == F(-2, 9)
    return aggregate


def decode(raw, xratio):
    p = F(1, 5)
    weighted = bool(xratio)
    simple = defaultdict(dict)
    switch = defaultdict(list)
    alice, prior, bob = {}, {}, {}
    # Store magnitudes squared of the normalized final pure states.
    outputs = Counter()
    checks = Counter()
    charge = F(0)
    signed = F(0)

    def pure(msg, d, w):
        # Alice can infer loss from her word and announcements alone.
        insert(alice, (msg, s), e)
        insert(simple[msg, e, d, w], x, s)

    def coherent(msg, d, row, sector, common, w):
        # The common parameters become public. j is still private or hidden.
        insert(alice, (msg, s), common)
        switch[msg, common, d, row].append((s, x, e, sector, w))

    for s, x, e, m, hits, q, (u, v), z in raw:
        side = half(x[0])
        if hits == 4:
            if split(u) and split(v):
                k = 0 if side == q else 1
                pure(('four', m, q, k, tag(x[k])), 8, F(36, 4**2))
            continue
        a = split(u) and tag(z[0]) == 1
        b = all(map(tag, u)) and tag(z[0]) == 0
        if not a and not (b and weighted):
            continue
        # Restore the multiplicity of all 36 ordered division pairs.
        w = F(36, 1) * (F(1, 12) if a else xratio/3) / (1+xratio)
        if tag(x[0]) == 0:
            insert(prior, ('row zero', m, e), a)
            if b:
                assert x == z
                pure(('row B', m, q), 8, w)
            elif split(v) and tag(z[1]) == 1:
                w *= 36 * (2*(1-p)/(2-p)) / 12
                if tag(x[1]) == 0:
                    pure(('column zero', m), 8, w)
                else:
                    coherent(('column one', m), 2, 2, 0, (e[0], tuple(
                        i for i in e[1] if tag(i) == 0)), w)
            elif all(map(tag, v)) and tag(z[1]) == 0:
                assert tag(x[1]) == 1
                w *= 36 * (p/(2-p)) / 3
                coherent(('column one', m), 2, 2, 1, (e[0], tuple(
                    i for i in e[1] if tag(i) == 0)), w)
            continue
        t = q if a else 1-q
        insert(prior, ('row one', m, e), t)
        if not weighted:
            assert a
            if split(v):
                if side == q:
                    pure(('ordinary M', m, q, tag(x[1])), 4, w*6/4)
                else:
                    pure(('ordinary D', m, q), 8, w*6/4)
            continue
        if a:
            if not (split(v) and local(z[1]) != 0):
                continue
            w *= F(24, 12)
        else:
            if not (tag(z[1]) == 1 and 0 in map(local, v)):
                continue
            w *= F(24, 6)
        yes = tag(x[1]) == 0 if side == t else local(x[1]) == 0
        if yes:
            common = (tuple(i for i in e[0] if tag(i) == 0), e[1])
            coherent(('wide', m, t), 4, 1, int(b), common, w)
        elif b:
            pure(('B no', m, t, x[0]), 3, w)
        elif side == q:
            pure(('A no M', m, t), 4, w)
        else:
            pure(('A no D', m, t), 6, w)

    def add(mass, coeff):
        norm = sum(c*c for c in coeff)
        outputs[tuple(c*c/norm for c in coeff)] += mass/len(raw)

    for (msg, e, d, w), entries in simple.items():
        assert len(entries) == len(set(entries.values())) == d
        # Accepted local pairs have equal code index. Check every crossing.
        for y, sy in entries.items():
            for v, sv in entries.items():
                assert (v in set(product(*sy))) == (y == v)
                checks['pure crossings'] += 1
        add(w*d, [F(1)]*d)
        if msg[0] in ('ordinary D', 'A no D', 'row B'):
            # Partial transpose of a maximally correlated matrix has trace
            # norm equal to the sum of the absolute entries of its block.
            norm = sum(3 if y == z else int(all(i != j for i, j in zip(y, z)))
                       for y, z in product(entries, repeat=2))
            assert norm == d*(6 if d == 8 else 5)
            charge += w*norm
            if d == 8:
                signed += w*signed_conversion(entries)
        elif msg[0] != 'four':
            charge += w*d*d

    for (msg, common, d, row), entries in switch.items():
        # Directly identify every local label. Rebuild the conditional state.
        la, lb, by_e, weights = {}, {}, defaultdict(set), {}
        for s, x, e, sector, w in entries:
            r = x[0] % 2 if row == 2 else 0
            k = x[1] % 2 if d == 2 else x[0] % 2
            i = k if d == 2 else 2*k + x[1] % 2
            j, = (a % 2 for a in e[int(d == 2)] if tag(a) == 1)
            if sector:
                assert k == 1-j
            al = (r, 1, None, None) if sector else (r, 0, i, j)
            bl = (r, sector, k if sector else i)
            insert(la, s, al)
            insert(lb, x, bl)
            insert(bob, (msg, common, x), bl)
            insert(weights, sector, w)
            by_e[e].add((r, sector, i if not sector else None, j))
        assert len(by_e) == 2 and len(entries) == 2*row*(d+1)
        assert len(la) == len(set(la.values())) == row*(2*d+1)
        assert len(lb) == len(set(lb.values())) == row*(d+2)
        assert set(map(frozenset, by_e.values())) == {
            frozenset((r, int(i == d), None if i == d else i, j)
                      for r in range(row) for i in range(d+1)) for j in (0, 1)}
        # The entire target contraction has no support on impossible inputs.
        for s, (r, sector, i, j) in la.items():
            for x, (rr, b, k) in lb.items():
                accepted = r == rr and sector == b and (sector or k == i)
                assert bool(accepted) == (x in set(product(*s)))
                checks['switch crossings'] += 1
        # Both Fourier outcomes with the actual signs, before averaging j.
        t = exact_sqrt(2*weights[1]/weights[0])
        mass = 2*row*(d*weights[0]+weights[1])
        b = weights[1]/(d*weights[0]+weights[1])
        charge += mass*row*(d*(1-b)+b+exact_sqrt(2*d*b*(1-b)))
        for h, j in product(range(2), repeat=2):
            k = 1-j
            coeff = ([F((-1)**(h*j))]*d + [t*(-1)**(h*(1-k))])*row
            assert all(c*coeff[0] > 0 for c in coeff)
            add(weights[0]*sum(c*c for c in coeff)/4, coeff)
            add(weights[0]*d*row/4, [F((-1)**((1-h)*j))]*(d*row))
            checks['Fourier histories'] += 1

    assert sum(outputs.values()) == 1
    charge /= 2*1152
    signed *= F(5, 252*2*1152)
    if weighted:
        assert charge == (F(233, 9)+14*xratio+4*exact_sqrt(xratio))/(1+xratio)
        assert signed == F(-5, 9072)*xratio/(1+xratio)
    else:
        assert charge == F(242, 9) and signed == F(-5, 9072)
    contraction = F(4, 9)+F(5, 252)*charge
    assert contraction < F(247, 252)
    print('signed outside', signed, 'comparator norm', contraction)
    overlap = F(0)
    mean = 0.0
    ranks = Counter()
    for v, mass in outputs.items():
        if len(v) >= 6:
            assert len(set(v)) == 1
            score = F(1)
        else:
            score = v[0]*sum(exact_sqrt(t/v[0]) for t in v)**2/6
        overlap += mass*score
        mean -= float(mass)*sum(float(t)*log2(t) for t in v)
        ranks[len(v)] += mass
    if weighted:
        assert overlap == F(305, 333)
    else:
        assert overlap == F(221, 243)
        assert ranks == {8: F(53, 81), 6: F(6, 81), 4: F(22, 81)}
        assert 8**53 * 6**6 * 4**22 > 2**216
    print('x', xratio, 'mean', mean, 'overlap', overlap, 'ranks', dict(ranks))
    print(dict(checks))


if __name__ == '__main__':
    local_counts()
    source = original()
    decode(source, F(0))
    decode(source, F(1, 36))
    f = (7+sqrt(17))/12
    print('optimized prefix overlap', (4+7/3+f+sqrt(f*f+1/9))/9)
    bound = (19+2*(1+(8+5*log2(13/5))/9))/9
    assert 2**(21*9+16) * F(13, 5)**10 < 3**144
    print('canonical collective bound', bound)
    lo = F(3115794613961, 10**12)
    hi = lo + F(1, 10**12)
    assert lo**4-lo**3 < 64 < hi**4-hi**3
    print('optimized canonical mean', (21+2*log2(lo))/9)
