"""Exact finite check for the six by six entropy inequality. Python 3.10+.

Run with python3 -BS checks/stationary.py. No input files or external packages.
Coefficients are in millionths, probability thresholds in thousandths.
See damping/stationary.md for the two contact arguments and the meaning of each filter.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import ceil, floor, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions for the certificate")

S = 10**6
Q = 1000
CUT = 62
BETA = 317898
G = (0, 4560, 9450)
M = ((145900, 115280, 91090),
     (115280, 72750, 57480),
     (91090, 57480, 36280))
ALIGN = 91090 - 72750
SWITCH = (0, 42530, 24450)
D0 = 982600  # exact diagonal for label u equals log(8) - D0/S + BETA*u/S


@cache
def log_bounds(x):
    """Enclose S*ln(x) by integers, using the positive atanh series on [1,2]."""
    assert x > 0
    if x < 1:
        lo, hi = log_bounds(Fraction(1, x))
        return -hi, -lo
    if x > 2:
        lo, hi = log_bounds(Fraction(x, 2))
        a, b = log_bounds(2)
        return lo + a, hi + b
    t = Fraction(x - 1, x + 1)
    partial = sum(2*t**k/k for k in range(1, 32, 2))
    tail = 2*t**33 / (33*(1-t*t))
    return floor(S*partial), ceil(S*(partial+tail))


LN8_LO, LN8_HI = log_bounds(8)
DLO = tuple(LN8_LO - D0 + BETA*u for u in range(3))
DHI = tuple(LN8_HI - D0 + BETA*u for u in range(3))


def check_coefficients():
    a, c, L, k = 133000, 12900, 18900, Fraction(68, 10)
    A, D = a + L, k*L - c
    h, alpha = A-D, L*(k-1)/2
    assert A == 151900 and h == 36280 and alpha == 54810
    assert BETA == L*(k-1)**2/2
    assert D0 == 8*a + 6*c - (a+2*c)
    assert 938450 + 8*a + 6*c == 2079850 > LN8_HI
    for x, y in product(product((0, 1), repeat=2), repeat=2):
        # Bits are INACTIVE flags. Adjacent endpoints or opposite corners.
        u, v = sum(x), sum(y)
        f, b = x[0]+y[1], x[1]+y[0]
        adj = M[u][v] + (ALIGN if u == v == 1 and x == y else 0)
        assert adj**2 <= (h+alpha*(2-f))*(h+alpha*(2-b))
        assert (a+G[u]+G[v])**2 <= (a+L*f/2)*(a+L*b/2)
        assert M[u][2] <= adj <= A and a+G[u]+G[v] <= A
    for v in range(3):
        assert M[0][v] - M[1][v] <= SWITCH[1]
        assert 2*(M[1][v]-M[2][v]) + ALIGN*(v == 1) <= 2*SWITCH[2]
    assert DLO[0]+log_bounds(Fraction(CUT, Q))[0]+2*S > 0
    assert DLO[0] > 36280 and Q//CUT == 16
    assert 0 < CUT < 135 < Q//2
    assert 0 == G[0] < G[1] < G[2]
    for u in range(3):
        # Strongest deletion penalty at the cutoff is a full cross.
        deletion_bound(11, 5, 5, u)


def sqrt_lo(q):
    return isqrt(q*S*S//Q)


@cache
def deletion_bound(n, r, c, u):
    """Return q in thousandths strictly below the mass of this cell at contact."""
    other = (n-1-r-c)*CUT
    root_hi = isqrt(r*c*S*S)+1

    def positive(q):
        h_lo = -DHI[u]-log_bounds(Fraction(q, Q))[1]
        ln_rest_lo = log_bounds(Fraction(Q-q, Q))[0]
        assert Q-q-other >= 0
        return S*(q*h_lo+(Q-q)*ln_rest_lo) > (G[2]-G[u])*root_hi*(Q-q-other)

    assert positive(CUT)  # u=2 also establishes the original cutoff
    q = CUT
    while q < min(135, Q-(n-1)*CUT) and positive(q+1):
        q += 1
    return q


@cache
def stationarity_cap(q, u):
    # w*(-d_u - ln q) decreases throughout the admissible range.
    h_hi = -DLO[u]-log_bounds(Fraction(q, Q))[0]
    assert h_hi > 0
    return (sqrt_lo(q)+1)*h_hi


@cache
def local_choices(n, r, c):
    choices = []
    k = r+c
    for u in range(3):
        q = deletion_bound(n, r, c, u)
        if stationarity_cap(q, u) < sqrt_lo(CUT)*(k*M[u][2]+(n-1-k)*133000):
            continue
        if u and BETA**2*q > 4*SWITCH[u]**2*k*(Q-q-(n-1-k)*CUT):
            continue
        choices.append(u)
    return tuple(choices)


def supports(rows=(), last_degree=6, tied=31, n=0):
    """Rows by decreasing degree, lexicographic within ties. Columns lexicographic."""
    if n >= 2:
        yield tuple((i,j) for i,mask in enumerate(rows) for j in range(6) if (mask>>j)&1)
    if len(rows) == 6 or n == 16:
        return
    for mask in range(1, 64):
        degree = mask.bit_count()
        if n+degree > 16 or degree > last_degree:
            continue
        if rows and degree == last_degree and mask > rows[-1]:
            continue
        # Column bit j+1 precedes j. A tied pair cannot split as (0,1).
        if tied & ~(mask>>1) & mask:
            continue
        yield from supports(rows+(mask,), degree, tied & ~(mask^(mask>>1)), n+degree)


@cache
def rho_lo(n):
    t = Fraction(n*CUT, Q)
    num_lo = t*log_bounds(t)[0] + S*(1-t)
    den_hi = (1-Fraction(sqrt_lo(n*CUT), S))**2
    assert num_lo > 0 and t < 1
    return floor(num_lo/den_hi) - n*151900


def positive_rows(R, rho, q, total):
    """Two sufficient tests of strict positivity. R, rho in millionths."""
    assert rho > 0
    if sum(x*y for x,y in zip(R,q)) + (Q-total)*min(R) > 0:
        return True
    if min(R)+rho <= 0:
        return False
    return sum((S*rho + x+rho-1)//(x+rho) for x in R) < S*len(R)


def check_support(cells, stats, exceptional):
    n = len(cells)
    stats[0] += 1
    rows, cols = Counter(i for i,j in cells), Counter(j for i,j in cells)
    params = [(n, rows[i]-1, cols[j]-1) for i,j in cells]
    choices = [local_choices(*p) for p in params]
    if not all(choices):
        return
    stats[1] += 1
    bounds = [[deletion_bound(*p, u) for u in range(3)] for p in params]
    if sum(min(q[u] for u in opts) for q,opts in zip(bounds,choices)) >= Q:
        return
    adjacent = [[j for j,(x,y) in enumerate(cells) if j!=i and (r==x or c==y)]
                for i,(r,c) in enumerate(cells)]
    other = [[(j,(r,y),(x,c)) for j,(x,y) in enumerate(cells) if r!=x and c!=y]
             for r,c in cells]
    diagonal = [(-D0+BETA*u if n==8 else DLO[u]-log_bounds(n)[1]) for u in range(3)]
    for U in product(*choices):
        stats[2] += 1
        q = [b[u] for b,u in zip(bounds,U)]
        total = sum(q)
        if total >= Q:
            continue
        stats[3] += 1
        w = [sqrt_lo(x) for x in q]
        g = dict(zip(cells, (G[u] for u in U)))
        R = []
        for i,u in enumerate(U):
            row = diagonal[u]
            lower = 0
            for j in adjacent[i]:
                m = M[u][U[j]]
                row += m
                lower += m*w[j]
            for j,x,y in other[i]:
                m = 133000+g.get(x,G[2])+g.get(y,G[2])
                row += m
                lower += m*w[j]
            if lower > stationarity_cap(q[i], u):
                break
            R.append(row)
        else:
            stats[4] += 1
            rho = rho_lo(n)
            if positive_rows(R, rho, q, total):
                continue
            stats[5] += 1
            one = [i for i,u in enumerate(U) if u == 1]
            for colors in product((0,1), repeat=len(one)):
                stats[6] += 1
                color = dict(zip(one, colors))
                refined = R.copy()
                for i in one:
                    refined[i] += ALIGN*sum(color.get(j) == color[i] for j in adjacent[i])
                if positive_rows(refined, rho, q, total):
                    continue
                assert not any(U) and n == 8 and sorted((len(rows),len(cols))) == [2,4]
                assert refined == [0]*8
                exceptional.append((len(rows),len(cols)))


def main():
    check_coefficients()
    stats = {n:[0]*7 for n in range(2,17)}
    exceptional = []
    for cells in supports():
        check_support(cells, stats[len(cells)], exceptional)
    print("n supports local_pass label_tests mass_pass stationarity_pass color_cases color_tests")
    for n, row in stats.items():
        print(n,*row)
    assert sorted(exceptional) == [(2,4),(4,2)]
    print("Equality supports at contact", sorted(exceptional))
    print("PASS")


if __name__ == "__main__":
    main()
