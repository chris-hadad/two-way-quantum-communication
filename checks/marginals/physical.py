"""Physical partial traces and a joint instrument with holes in all three laws."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

names = range(5)
edges = list(combinations(names, 2))


def bit(edge):
    x, y = edge
    return int((x-y) % 5 in (2,3))


def tests(letter, edge):
    return frozenset(bit((letter, e)) ^ bit(edge) for e in edge if e != letter)


def physical():
    histories = [(a, x, e) for a in edges for x, e in permutations(a)]
    for keep in [1, 2]:
        trace = Counter((bit(u[0]), bit(v[0]), u[keep], v[keep])
                        for u, v in product(histories, repeat=2)
                        if all(u[t] == v[t] for t in range(3) if t != keep))
        assert trace == {(j,j,x,x): 2 for j in (0,1) for x in names}
    # Labels of the orthonormal subspaces for the joint Alice/Bob decoder.
    assert len({(a,x) for a,x,e in histories}) == len(histories)
    assert set(Counter((e,bit(a)) for a,x,e in histories).values()) == {2}
    for a in edges:
        images = Counter(tuple(sorted((g[a[0]],g[a[1]]))) for g in permutations(names))
        assert images == {b: 12 for b in edges}
        assert Counter(tests(x, a) for x in names) == {
            frozenset({0}): 2, frozenset({1}): 1, frozenset({0,1}): 2}
    reference = Counter()
    for a, x, e in histories:
        options = [side for side in edges if len(set(side) & set(a)) == 1]
        assert len(options) == 6
        for side in options:
            reference[e,side,x] += 1
    for side in edges:
        for e in names:
            for x in names:
                assert reference[e,side,x] == ((x in side) != (e in side))
    assert [(q**8-1).bit_length() for q in (120,10,2,5)] == [56,27,8,19]
    print("one-site physical traces, public permutations and balanced replies verified")


def side(r, x):
    return (r >> x) & 1


separators = {
    a: [mask for mask in range(1,16) if side(mask,a[0]) != side(mask,a[1])]
    for a in edges
}


def reports(x):
    p = F((x[0]+2*x[1]+x[0]*x[1]) % 5, 4)
    return {0: 1-p, 1: p}


def replies(a, s):
    # Two correlated cut tuples per edge word. Evaluate also on null inputs.
    p = F((edges.index(a[0])+3*edges.index(a[1])+s) % 4, 3)
    return {tuple(separators[t][s] for t in a): p,
            tuple(separators[t][-1-s] for t in a): 1-p}


def edge_word(x,e):
    return tuple(tuple(sorted(t)) for t in zip(x,e))


def changes(x,b):
    return [tests(i, j) for i,j in zip(x,b)]


def power(x,b,z):
    opts = changes(x,b)
    u = [old ^ bit(cur) for old,cur in zip(z,b)]
    if all(v in o for v,o in zip(u,opts)):
        return 2*sum(o == {1} for o in opts)-sum(u)
    return None


def joint():
    codes = ((0,0),(1,1))
    raw = {a: (1+(i*3+i//10)%11 if tuple(map(bit,a)) in codes and i%7 else 0)
           for i,a in enumerate(product(edges, repeat=2))}
    prior = {a: F(p,sum(raw.values())) for a,p in raw.items()}
    assert 0 < sum(bool(t) for t in prior.values()) < 50
    bank = defaultdict(dict)
    for a in prior:
        for x in product(*a):
            e = tuple(sum(j)-i for i,j in zip(x,a))
            assert sum(reports(x).values()) == 1
            for s, ps in reports(x).items():
                assert sum(replies(a,s).values()) == 1
                for r, pr in replies(a,s).items():
                    assert all(side(c,i)!=side(c,j) for c,(i,j) in zip(r,a))
                    mass = prior[a]*ps*pr/4
                    if mass:
                        assert x not in bank[e,s,r]
                        bank[e,s,r][x] = mass
    # Q includes off-support X,B combinations, and can place mass on f=0.
    total = bad = F(0)
    for b in prior:
        for x in product(names, repeat=2):
            for s, ps in reports(x).items():
                q = ps*prior[b]*sum(replies(b,s).values())/25
                total += q
                if all(power(x,b,z) is None for z in codes):
                    bad += q
    assert total == 1 and 0 < bad < 1
    atoms = set()
    cancellation = Counter()
    weighted = Counter()
    P = F(0)
    changed = faults = tilted = 0
    for (e,s,r), row in bank.items():
        Z = sum(row.values())
        for x, w in product(row, repeat=2):
            a,b = edge_word(x,e),edge_word(w,e)
            key = x,b,s,r
            assert key not in atoms
            atoms.add(key)
            recovered = tuple(next(t for t in pair if side(c,t)==side(c,i))
                              for i,pair,c in zip(x,b,r))
            assert recovered == w and tuple(sum(j)-i for i,j in zip(w,b)) == e
            mass = row[x]*row[w]/Z
            q = reports(x)[s]*prior[b]*replies(b,s)[r]/25
            old, new = prior[a]*replies(a,s)[r], prior[b]*replies(b,s)[r]
            assert q > 0 and mass/q == F(25,4)*old/new*row[w]/Z
            P += mass
            cancellation[old] += mass
            cancellation[new] -= mass
            # Negative test replacing b_s(x) by b_s(w).
            faults += reports(x)[s] != reports(w)[s]
            j = power(x,b,tuple(map(bit,a)))
            k = power(w,a,tuple(map(bit,b)))
            assert j is not None and k == -j
            assert max(p for z in codes if (p:=power(x,b,z)) is not None) >= j
            weighted[j] += mass
            changed += tuple(map(bit,a)) != tuple(map(bit,b))
            tilted += j != 0
    assert P == 1 and not any(cancellation.values())
    assert all(weighted[j] == weighted[-j] for j in weighted)
    assert (len(atoms), changed, tilted, faults, bad) == (694, 96, 54, 210, F(4, 25))
    print("two-site atoms", len(atoms), "changed", changed,
          "nontrivial tilts", tilted, "wrong-likelihood failures", faults,
          "Q mass on f=0", bad)


if __name__ == "__main__":
    physical()
    joint()
