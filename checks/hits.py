"""Small exact checks for the random-graph comparison in damping/hits.md."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

E = ((6, 7), (6, 7))
K = (Q("6.5"), Q("6.8"), Q(7))
A, B, C, L = map(Q, (".132", ".9397", ".014", ".0187"))


def remove(grid, x):
    return tuple(tuple(i for i in r if i != j) for r, j in zip(grid, x))


def add(loss, x):
    return tuple(tuple(sorted(r + (j,))) for r, j in zip(loss, x))


def free(loss, x):
    return all(i not in r for r, i in zip(loss, x))


def hit(grid, x):
    return all(i in r for r, i in zip(grid, x))


def total(grid, beta):
    return sum((w for y, w in beta.items() if hit(grid, y)), Q())


def atanh_bound(x):
    """Lower and upper logs of x in [1, 2] by a positive series."""
    assert 1 <= x <= 2
    u = (x-1)/(x+1)
    low = sum(2*u**n/n for n in range(1, 32, 2))
    return low, low + 2*u**33/(33*(1-u*u))


@lru_cache(None)
def xlogx(x):
    x = Q(x)
    if not x:
        return Q(), Q()
    y, n = x, 0
    while y < 1:
        y, n = 2*y, n-1
    while y > 2:
        y, n = y/2, n+1
    lo, hi = atanh_bound(y)
    l2, h2 = atanh_bound(Q(2))
    return x*(lo+min(n*l2, n*h2)), x*(hi+max(n*l2, n*h2))


def cross(alpha, beta):
    """Compute every subtracted product directly on the given weights."""
    out = {}
    for axis in range(2):
        for T in {s[axis] for s in alpha}:
            a = sum(w for s, w in alpha.items() if s[axis] == T)
            for j in {x[1-axis] for x in beta}:
                q = sum(w for s, w in alpha.items()
                        if s[axis] == T and j in s[1-axis])
                c = sum(w for x, w in beta.items() if x[1-axis] == j)
                v = sum(w for x, w in beta.items()
                        if x[1-axis] == j and x[axis] in T)
                for k1, k2 in [(k, k) for k in K] + [(8, 6)]:
                    val = max(0, k1*q-a)*max(0, k2*v-c)
                    if val:
                        out[axis, T, j, k1, k2] = val
    return out


def price(alpha, beta, k):
    """Full price on one input, for checking the fixed-loss pitfall."""
    pair = Q()
    for s, wa in alpha.items():
        for y, wb in beta.items():
            i, j = (int(t in r) for t, r in zip(y, s))
            pair += wa*wb*(A+B*i*j+C*(i+j)+L*(1-k*i)*(1-k*j))
    corr = sum(v for (*_, k1, k2), v in cross(alpha, beta).items()
               if k1 == k2 == k)
    return pair - L*corr/2


def graphs(e, alpha, beta):
    choices = []
    for x, t in beta.items():
        if not free(e, x):
            continue
        s = add(e, x)
        u = total(s, beta)
        w = t/u
        options = [(w, (x, s, u))]
        if w < 1:
            options.append((1-w, None))
        choices.append(options)
    for terms in product(*choices):
        prob, ap, bp = Q(1), {}, {}
        for chance, data in terms:
            prob *= chance
            if data:
                x, s, u = data
                bp[x] = u
                if s in alpha:
                    ap[s] = alpha[s]
        yield prob, ap, bp


def run(name, alpha, beta):
    # Enumerate the actual histories independently of the random graphs.
    alpha = {s: Q(t) for s, t in alpha.items()}
    beta = {x: Q(t) for x, t in beta.items()}
    ps, pe = defaultdict(Q), defaultdict(Q)
    for s, a in alpha.items():
        for x, b in beta.items():
            if hit(s, x):
                ps[s] += a*b
                pe[remove(s, x)] += a*b
    # H(X|E)-H(X|S) = H(S)-H(E), since (X,E) and (X,S)
    # determine each other. This gives a separate signed score formula.
    signed_hi = (sum(xlogx(p)[1] for p in pe.values())
                 - sum(xlogx(p)[0] for p in ps.values()))
    pairs, corr = defaultdict(Q), defaultdict(Q)
    count, entropy_lo = 0, Q()
    for e in pe:
        norm, mass = Q(), Q()
        for prob, ap, bp in graphs(e, alpha, beta):
            count += 1
            norm += prob
            ms = []
            for s, a in ap.items():
                for x, b in bp.items():
                    pairs[s, x] += prob*a*b
                    if hit(s, x):
                        assert remove(s, x) == e
                        ms.append(a*b)
            p = sum(ms, Q())
            mass += prob*p
            entropy_lo += prob*(xlogx(p)[0] - sum(xlogx(u)[1] for u in ms))
            for key, v in cross(ap, bp).items():
                corr[key] += prob*v
        assert norm == 1 and mass == pe[e]
    for s, a in alpha.items():
        for x, b in beta.items():
            if hit(s, x):
                assert pairs[s, x] == a*b
            else:
                assert pairs[s, x] <= a*b
    original = cross(alpha, beta)
    for key, v in original.items():
        assert corr[key] >= v
    assert entropy_lo > signed_hi
    print(name, len(pe), "losses", count, "graphs", len(original),
          "positive corrections", "entropy gain in thousandths >",
          (1000*(entropy_lo-signed_hi)) // 1)


def main():
    assert [A+C-L*(k-1) for k in K] == [Q(".04315"), Q(".03754"), Q(".0338")]
    grid = list(product(range(2), range(4)))
    alpha = {add(E, x): Q(1) for x in grid}
    beta = {x: Q(1) for x in grid + [(6, 6)]}
    run("rectangle", alpha, beta)
    # At the reference loss, allocate Alice's weights proportionally.
    z = {s: w/2 for s, w in alpha.items()}
    original = {(s, x): u*v for s, u in z.items() for x, v in beta.items()}
    random = defaultdict(Q)
    for chance, left, right in graphs(E, alpha, beta):
        for s, u in left.items():
            for x, v in right.items():
                random[s, x] += chance*u*v
    for entries in (original, random):
        assert sum(entries.values()) == 36
        assert sum(p for (s, x), p in entries.items() if hit(s, x)) == 8
        assert sum(p * sum(i in row for i, row in zip(x, s))
                   for (s, x), p in entries.items()) == 32
    word = add(E, (0, 0))
    assert original[word, (0, 0)] == original[word, (6, 6)] == Q(1, 2)
    assert random[word, (0, 0)] == 1 and random[word, (6, 6)] == 0
    for k in K:
        averaged = sum(r*price(a, b, k) for r, a, b in graphs(E, alpha, beta))
        assert averaged-price(z, beta, k) == 6*L
    print("fixed-loss excess", 6*L)
    beta[1, 3] = Q(1, 12)
    beta[1, 6] = Q(1, 6)
    beta[6, 3] = Q(1, 5)
    beta[6, 6] = Q(1, 8)
    alpha[add(E, (1, 3))] = Q(3, 2)
    run("light corner", alpha, beta)
    alpha = {add(E, (i, 0)): Q(2 if i < 3 else 1, 9) for i in range(6)}
    beta = {(i, 0): Q(1, 12 if i < 3 else 4) for i in range(6)}
    beta[0, 6], beta[6, 6] = Q(1, 10), Q(1, 8)
    run("unequal thin column", alpha, beta)
    run("unequal thin row", {s[::-1]: w for s, w in alpha.items()},
        {x[::-1]: w for x, w in beta.items()})
    # Include unmatched grids and cells and nonuniform supports on both axes.
    alpha[((0, 1, 2), (1, 2, 3))] = Q(1)
    alpha[((0, 2, 3), (0, 1, 3))] = Q(2)
    beta[5, 4] = Q(3, 2)
    beta[3, 3] = Q(1, 4)
    run("sparse", alpha, beta)
    # If the one-incidence bilinear coefficient turns negative,
    # an unsupported local pair alone defeats the positive-part price.
    assert price({add(E, (0, 0)): Q(1)}, {(0, 1): Q(1)}, 9) < 0


if __name__ == "__main__":
    main()
