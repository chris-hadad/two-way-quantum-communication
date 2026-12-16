"""The first report on a bank of permutation triples. Exact six-state test."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import comb

if not __debug__:
    raise SystemExit("Enable assertions")

VERTICES = tuple(permutations(range(3)))
INDEX = range(6)


def incidence():
    """Start from the two orientations of every occupied pair."""
    records = defaultdict(list)
    for i, a in enumerate(VERTICES):
        for x in product(*[[c for c in range(3) if c != t] for t in a]):
            e = tuple(3-u-v for u, v in zip(x, a))
            neighbors = [j for j, b in enumerate(VERTICES)
                         if j != i and all(c != d for c, d in zip(b, e))]
            assert len(neighbors) == 1
            records[x].append((i, neighbors[0]))
    edges = []
    for x, ((i, b), (j, d)) in records.items():
        assert i < j
        star = x in VERTICES
        if star:
            assert b == d == VERTICES.index(x)
        else:
            c, = set(range(3))-set(x)
            for v, w in ((i, b), (j, d)):
                assert VERTICES[w] == tuple(c if u == c else 3-c-u for u in VERTICES[v])
        edges.append((i, j, b, d, star))
    assert len(edges) == 24 and sum(e[-1] for e in edges) == 6
    return edges


EDGES = incidence()


def multiply(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


# Everywhere below, z=t-2. All polynomials have coefficients in ascending order.
DEN = [6, 4, 1]
RADIUS = Q(79, 1000)
LOW = Q(789761076765, 10**13)
HIGH = Q(789761076766, 10**13)


@cache
def entry(n, star):
    a = [comb(n, i)*2**(n-i) for i in range(n+1)]
    return tuple(multiply(a, DEN if star else [3]))


@cache
def bernstein(poly):
    """Degree-four Bernstein coefficients on this interval, times 12*1000^4."""
    return tuple(sum(poly[i]*comb(j, i)*79**i*1000**(4-i)*(12//comb(4, i))
                     for i in range(min(j+1, len(poly)))) for j in range(5))


def coefficients(policy):
    diag = bernstein(tuple(DEN))
    grid = [[[8*diag[k] if i == j else 0 for i in range(j+1)]
             for j in INDEX] for k in range(5)]
    for i, j, b, d, star in EDGES:
        hits = int(policy[i] == b) + int(policy[j] == d)
        for k, val in enumerate(bernstein(entry(hits, star))):
            grid[k][j][i] -= val
    return grid


def last_sign(m):
    """Symmetric elimination on the lower triangle. Require five positive pivots."""
    prev = 1
    for i in range(5):
        pivot = m[i][i]
        assert pivot > 0
        for j in range(i+1, 6):
            for k in range(i+1, j+1):
                p = m[j][k]*pivot - m[j][i]*m[k][i]
                assert p % prev == 0
                m[j][k] = p//prev
        prev = pivot
    return (m[5][5] > 0) - (m[5][5] < 0)


def determinant(policy):
    """A separate polynomial calculation for the exceptional policies."""
    a = [[[8*v for v in DEN] if i == j else [0]*5 for i in INDEX] for j in INDEX]
    for i, j, b, d, star in EDGES:
        hits = int(policy[i] == b) + int(policy[j] == d)
        for k, val in enumerate(entry(hits, star)):
            a[j][i][k] -= val
            a[i][j][k] -= val

    @cache
    def expand(columns):
        if not columns:
            return [1]
        i = 6-len(columns)
        row = [0]*(4*len(columns)+1)
        for place, j in enumerate(columns):
            other = expand(columns[:place]+columns[place+1:])
            for k, val in enumerate(multiply(a[i][j], other)):
                row[k] += (-1)**place*val
        return row
    return tuple(expand(tuple(INDEX)))


def evaluate(poly, z):
    val = 0
    for a in reversed(poly):
        val = val*z+a
    return val


def check():
    signs = Counter()
    special = set()
    for policy in product(*[tuple(j for j in INDEX if j != i) for i in INDEX]):
        key = tuple(last_sign(g) for g in coefficients(policy))
        signs[key] += 1
        if key[-1] == -1:
            special.add(determinant(policy))
    assert signs == {(1,)*5: 15604, (0,)*5: 3, (1,)*4+(-1,): 18}
    assert len(special) == 1
    p, = special
    assert p == determinant((1, 2, 4, 0, 0, 2))
    assert 0 < LOW < HIGH < RADIUS
    assert evaluate(p, LOW) > 0 > evaluate(p, HIGH)
    assert p[1]+sum(k*max(0, x)*RADIUS**(k-1) for k, x in enumerate(p) if k >= 2) < 0
    print("Degree-four matrix checks", sorted(signs.items()))
    print("Only crossing at 2 + z with", LOW, "< z <", HIGH)


def ln(a):
    """Enclose the natural logarithm on [1/2,4] by a positive series."""
    if a < 1:
        lo, hi = ln(1/a)
        return -hi, -lo
    assert 1 <= a <= 4
    w = (a-1)/(a+1)
    val = sum(2*w**j/j for j in range(1, 101, 2))
    return val, val+2*w**101/(101*(1-w*w))


def endpoints():
    # Rate in nats and class-only gain in bits, both increasing with t.
    for x in (LOW, HIGH):
        t = 2+x
        d = t*t/(t*t+2)
        r = [Q(3, 4)*(d*ln(3*d)[i]+(1-d)*ln(3*(1-d)/2)[i]) for i in (0, 1)]
        assert Q(".1914373984475") < r[0] <= r[1] < Q(".1914373984476")
        assert Q(".5127386285298") < 3*d/4 < Q(".5127386285299")
    for t in (Q(3, 2), Q(2), Q(33, 10), Q(7, 2), Q(5), Q(100)):
        u = max(Q(0), (t*t-3*t-1)/(4*(t*t-1)))
        base = [(1-u)/3]*3+[u]
        channels = []
        reward = 0
        for d in range(4):
            w = [p*t**(int(d == i)*(2 if d < 3 else 1)) for i, p in enumerate(base)]
            channels.append([a/sum(w) for a in w])
            reward += channels[-1][d]/(4 if d < 3 else 8)
        assert [sum(col)/4 for col in zip(*channels)] == base
        assert reward == t*t*(1-u)/(4*(1+(t*t-1)*(1-u)/3))+t*u/(8*(1+(t-1)*u))
    print("Rate and gain endpoints and six four-symbol tests pass")


if __name__ == "__main__":
    check()
    endpoints()
