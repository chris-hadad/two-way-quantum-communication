"""Run with python3 direction.py. Uses only the standard library.
All matrix checks use unnormalized integer entries. Logs appear only in the report.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial, log2

Q = range(4)
H = range(2)
THREE = range(3)
PERMS = list(permutations(Q))


def outer(v):
    return Counter({(k, other_key): x * y for k, x in v.items() for other_key, y in v.items()
                    if x and y})


def trace(m):
    return sum(c for (x, y), c in m.items() if x == y)


def scaled(m, f):
    return Counter({key: value*f for key, value in m.items()})


def sub(t, u):
    return tuple(x for x in t if x not in u)


# Site enumeration, independent of the block-factorized extensions below.
def terms():
    mixed = []
    for a in combinations(range(8), 3):
        if a[0] < 4 <= a[-1]:
            for b in a:
                mixed.append((a, b, sub(a, (b,))))
    return mixed


def relabel(a, b, e, flip):
    sites = sorted(i ^ (4*flip) for i in a)
    t = sites[1] // 4
    pair = tuple(i % 4 for i in sites if i // 4 == t)
    one, = [i % 4 for i in sites if i // 4 != t]
    loss = tuple(sorted(i ^ (4*flip) for i in e))
    return t, (pair, one), (b // 4) ^ flip, b % 4, loss


def bank(parity):
    groups = [defaultdict(list), defaultdict(list)]
    for x, y in product(terms(), repeat=2):
        if (x[1]//4) ^ (y[1]//4) != parity:
            continue
        t, a, s, i, e = relabel(*x, 0)
        u, c, r, j, f = relabel(*y, parity)
        assert r == s
        groups[int(t != u)][e, f].append((((t, u), a, c), (s, i, j)))
    return [{k: sorted(v) for k, v in g.items()} for g in groups]


def reduced(g):
    m = Counter()
    for entries in g.values():
        assert len(entries) == len(set(entries))
        m.update(outer(Counter(entries)))
    return m


def spectra(g, sizes):
    triples = [(a, b, e) for e, vs in g.items() for a, b in vs]
    for q in range(3):
        assert len({v[:q]+v[q+1:] for v in triples}) == len(triples)
    for q, d in enumerate((1152, 32)):
        counts = Counter(row[q] for row in triples)
        assert len(counts) == d and len(set(counts.values())) == 1
    assert Counter(map(len, g.values())) == sizes


def half_test(equal, unequal):
    # An off-diagonal between different s can survive tracing Alice only
    # when a complete Alice label occurs at both values of s.
    by_b = defaultdict(set)
    for vs in equal.values():
        if len(vs) == 18:
            for a, b in vs:
                by_b[b].add(a)
    assert len(by_b) == 32
    cross = [(u, v) for u, v in product(by_b, repeat=2) if u[0] != v[0]]
    assert len(cross) == 512 and all(by_b[u].isdisjoint(by_b[v]) for u, v in cross)
    # The full unequal purification fails the necessary marginal condition.
    aout = [Counter(), Counter()]
    eout = [Counter(), Counter()]
    for e, vs in unequal.items():
        for a, b in vs:
            aout[b[0]][a] += 1
            eout[b[0]][e] += 1
    assert aout[0] == aout[1] and set(eout[0]).isdisjoint(eout[1])
    print("All 512 cross-half majority complementary units vanish. "
          "Unequal conditional marginals obstruct direct degradation.")


# Full complementary-map identity in the original and majority channels.
def subset_test(d, k):
    allsites = tuple(range(d))
    vectors = {}
    for u in allsites:
        vectors[u] = [(tuple(sorted(e+(u,))), e)
                      for e in combinations(sub(allsites, (u,)), k-1)]
    extension = Counter((a, u, v, sub(e, (v,))) for u in allsites
                        for a, e in vectors[u] for v in e)
    assert extension == Counter({(a, v, u, r): n
                                 for (a, u, v, r), n in extension.items()})
    scale = comb(d-k, k-1)
    for u, v in product(allsites, repeat=2):
        aout, eout = Counter(), Counter()
        for (a, e), (b, f) in product(vectors[u], vectors[v]):
            if a == b:
                eout[e, f] += 1
            if e == f:
                aout[a, b] += 1
        degraded = Counter()
        for (a, b), n in aout.items():
            j, other_key = sub(allsites, a), sub(allsites, b)
            for rest in combinations(j, d-2*k+1):
                if set(rest) <= set(other_key):
                    degraded[sub(j, rest), sub(other_key, rest)] += n
        assert degraded == scaled(eout, scale)
    print(f"Subset d={d}, k={k}. Checked all {d*d} matrix units and swap symmetry.")


# A local pure extension emits two receiver registers and one discarded site.
# M routes the majority side and m routes the minority side.
def extension(kind, keep):
    assert kind in ('MM', 'Mm', 'mM')
    grouped = defaultdict(Counter)
    for i, j in permutations(Q, 2):
        for z in Q:
            a = (tuple(sorted((i, j))), z)
            b, c, rest = dict(MM=(i, j, z), Mm=(i, z, j), mM=(z, i, j))[kind]
            if keep:
                b, c = c, b
            grouped[c, rest][a, b] += 1
    out = Counter()
    for vector in grouped.values():
        out.update(outer(vector))
    assert trace(out) == 48
    return out


def compare_extension(m, unequal):
    pinched = Counter({(x, y): n for (x, y), n in m.items() if x[1][0] == y[1][0]})
    assert all(x[0][0] == y[0][0] for x, y in pinched)
    if unequal:
        assert pinched == m
    for keep in H:
        side = Counter()
        for t in H:
            flags = (t, t ^ unequal)
            coupling = [(t, 1-t, 1), (1-t, t, 1)]
            if not unequal:
                coupling.append((t, t, 3))
            for s, r, wt in coupling:
                a = (s, r)[keep]
                kinds = [''.join('M' if j == h else 'm' for j in (s, r))
                         for h in flags]
                p, q = [extension(k, keep) for k in kinds]
                for (((x, b), (y, c)), n), (((z, d), (w, f)), other_key) in product(
                        p.items(), q.items()):
                    left, right = ((flags, x, z), (a, b, d)), ((flags, y, w), (a, c, f))
                    side[left, right] += wt*n*other_key
        assert scaled(side, trace(pinched)) == scaled(pinched, trace(side))
    print(f"Unequal={bool(unequal)}. Both extension marginals match all "
          f"{len(pinched)} nonzero pinched AB entries exactly.")


def coherent_extension(g):
    # Keep the entire majority coherence in an auxiliary extendible mixture.
    vectors = list(product(Q, repeat=2))

    def diff(u, v):
        return all(i != j for i, j in zip(u, v))

    def alice(t, u, v, w):
        return ((t, t), *((tuple(sorted((i, j))), z) for i, j, z in zip(u, v, w)))

    out = Counter()
    for h, k in product(H, vectors):
        wave = Counter()
        for i, j in product(vectors, repeat=2):
            if diff(i, j):
                wave[alice(h, i, j, k), (h, *i), (h, *j)] += 1
            if diff(i, k):
                a = alice(1-h, i, k, j)
                wave[a, (1-h, *i), (h, *j)] += 1
                wave[a, (h, *j), (1-h, *i)] += 1
        assert len(wave) == 432 and all(wave[a, c, b] == n
                                         for (a, b, c), n in wave.items())
        grouped = defaultdict(Counter)
        for (a, b, c), n in wave.items():
            grouped[c][a, b] += n
        for v in grouped.values():
            out.update(outer(v))
    raw_m = reduced({e: v for e, v in g.items() if len(v) == 18})
    raw_n = reduced({e: v for e, v in g.items() if len(v) == 16})
    assert trace(raw_m) == 4608 and trace(raw_n) == 1152
    assert out == scaled(raw_m, 2) + scaled(raw_n, 4)
    assert trace(out) == 13824
    # The actual state is 3/5 of this extension's marginal plus 2/5 pure type M.
    assert scaled(reduced(g), 12) == scaled(out, 3) + scaled(raw_m, 6)
    print("Coherent symmetric extension at majority weight 2/3 and convex split verified.")


# Monomial twirl on the two halves. Signs need only be assigned to sites 0,1,2.
def twirl_vectors(t, pi, signs):
    v = {}
    for z in THREE:
        x, y = (q for q in THREE if q != z)
        pair = tuple(sorted((pi[t][x], pi[t][y])))
        one = pi[1-t][z]
        phase = signs[t][x]*signs[t][y]*signs[1-t][z]
        v[pair, one] = phase
    return v


def twirl_test():
    diag = [Counter(), Counter()]
    for pi in product(PERMS, repeat=2):
        for t in H:
            indices = twirl_vectors(t, pi, ((1,)*3, (1,)*3))
            diag[t].update(indices)
            # Off-diagonals vanish since distinct singletons have distinct signs.
            assert len({a[1] for a in indices}) == 3
        for phase in product((1, -1), repeat=6):
            signs = (phase[:3], phase[3:])
            copies = []
            for t in H:
                w = Counter()
                singleton = Counter()
                for (pair, one), amp in twirl_vectors(t, pi, signs).items():
                    for i, j in permutations(pair):
                        b = pi[t].index(i)
                        e = (j, one) if t == 0 else (one, j)
                        w[b, e] += amp * signs[t][b]
                    singleton[pi[1-t].index(one)] += amp**2
                copies.append(w)
                assert singleton == Counter(THREE)
            assert copies[0] == copies[1] and len(copies[0]) == 6
    for counts in diag:
        assert len(counts) == 24 and len(set(counts.values())) == 1
    print("Twirl completeness and coherent correction hold for all 36,864 local choices.")


def contract_twirl(g):
    # A direct contraction with the physical loss groups, using a nontrivial outcome.
    pi = [(PERMS[5], PERMS[22]), (PERMS[3], PERMS[10])]
    signs = [((1,-1,1), (-1,1,-1)), ((-1,1,1), (1,-1,-1))]
    chis = [[twirl_vectors(t, pi[k], signs[k]) for t in H] for k in H]
    matrix = Counter()
    for terms_e in g.values():
        v = Counter()
        for ((t, u), a, c), (s, i, j) in terms_e:
            assert t == u
            coeff = chis[0][t].get(a, 0) * chis[1][t].get(c, 0)
            if coeff:
                b = pi[0][s].index(i)
                d = pi[1][s].index(j)
                v[t, s, b, d] += coeff * signs[0][s][b] * signs[1][s][d]
        matrix.update(outer(v))
    expected = Counter()
    for b, d in product(THREE, repeat=2):
        for i, j in product(H, repeat=2):
            expected[(i, i, b, d), (j, j, b, d)] = 4
        for i in H:
            expected[(i, 1-i, b, d), (i, 1-i, b, d)] = 1
    assert matrix == expected
    print("Direct two-block contraction matches the Bell mixture tensor mixed positions.")


def rates():
    h = -sum(x*log2(x) for x in (1/5,4/5))
    equal = (4*log2(4.5) + 4) / 5
    lower = equal - h
    diff = log2(6)
    fwd = .8-h
    upper = (5*equal+4*diff)/9
    assert max(diff, equal) < 16*log2(3)/9
    assert abs(3*upper/16-(1+3*log2(3))/12) < 1e-14
    assert fwd > 0 and lower > 0
    print("Approximate endpoints, rounded to nearest. See the direction proof for the exact bounds.")
    print(f"Equal A to B, lower and upper {fwd:.10f}, 0.4. B to A {lower:.10f}, {equal:.10f}.")
    print(f"Unequal B to A {diff:.10f}. Paired reverse upper estimate {upper:.10f}.")
    print(f"Leading A to B, lower and upper {5*fwd/48:.10f}, {1/24:.10f}.")
    print(f"Leading B to A, lower and upper {3*upper/16-5*h/48:.10f}, {3*upper/16:.10f}.")
    print(f"Three-rail coefficient approximately {log2(3)/3:.10f}.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so that checks are active.')
    assert len(terms()) == 144 and 48*factorial(3)*factorial(5) == 34560
    even = bank(0)
    assert even == bank(1)
    for g, unequal in zip(even, H):
        spectra(g, {12:384} if unequal else {18:256,16:72})
        m = reduced(g)
        assert trace(m) == (4608 if unequal else 5760)
        compare_extension(m, unequal)
    half_test(*even)
    coherent_extension(even[0])
    subset_test(8, 3)
    subset_test(4, 2)
    twirl_test()
    contract_twirl(even[0])
    rates()
