"""Verify 18 finite cosine bounds, the length coverage and infinite tail."""

from fractions import Fraction
from functools import cache
from math import comb, factorial, isqrt, lcm


STEPS = 1 << 13            # multiplicity N*j/STEPS, independent of report count
H21 = (13616892, 0, 24816237, 1990239, 19260628, 4485051,
       13085004, 5770091, 8058553, 5116082, 4688881, 3549308,
       2553676, 2058286, 1237840, 951178, 361805, 285779)
PRICES21 = (
    (10012901, -705400, -2068067, -2940888, -3965430, -5154305,
     -6102517, -6975062, -7904488, -8913295, -9898993, 11860101),
    (2785523, -2262147, -4077479, -6211294, -7963629, -8737208,
     -9483381, -10291444, -11074631, -11880252, -12646127, 8889943),
)
ROW21 = dict(m=21, end=21, J=3, c=".110714", lam=".947322",
             cap=".031430", alpha=".34183",
             weights=[str(x)+"/1000000000" for x in H21],
             prices=[[str(x)+"/100000000" for x in row] for row in PRICES21])


def configure(row, resolution):
    """One serial replay at a time. Convert the rationals to common units exactly."""
    global R, N, REPORTS, END, Q, S, H, C, LAM, K, ALPHA, COEF, PARAM
    global BRANCHES, BUDGET, FULL, SEGMENTS
    if not __debug__:
        raise SystemExit("Enable assertions")
    for f in (exp_bounds, cosines, prices, u_bounds, interval):
        f.cache_clear()
    assert set(row) == set(ROW21)
    N, END, REPORTS = row["m"], row["end"], row["J"]
    assert all(type(x) is int and x > 0 for x in (N, END, REPORTS))
    assert N <= END
    R = resolution
    assert R > 0 and R & (R-1) == 0
    Q = 1 << max(60, N+32)

    def exact(strings, base):
        assert all(isinstance(x, str) for x in strings)
        vals = list(map(Fraction, strings))
        scale = lcm(base, *(x.denominator for x in vals))
        return scale, tuple(x.numerator*(scale//x.denominator) for x in vals)

    assert isinstance(row["weights"], list) and 2 <= len(row["weights"]) <= 23
    score = [row[key] for key in ("c", "lam", "cap", "alpha")]
    H, const = exact(score + row["weights"], 10**9)
    C, LAM, K, ALPHA = const[:4]
    COEF = const[4:]
    assert C > 0 and LAM > 0 and K > 0 and 0 < ALPHA < H
    assert min(COEF) >= 0
    a, b = row["prices"]
    assert isinstance(a, list) and isinstance(b, list)
    assert len(a) == len(b) == 12
    S, both = exact(a+b, 10**8)
    PARAM = both[:12], both[12:]
    BRANCHES = tuple(tuple(branch(p, i) for p in PARAM) for i in range(21))
    SEGMENTS = []
    for i, pair in enumerate(BRANCHES):
        if i not in (0, 20) and pair == SEGMENTS[-1][2]:
            SEGMENTS[-1] = SEGMENTS[-1][0], i, pair
        else:
            SEGMENTS.append((i, i, pair))
    BUDGET = tuple(budget(m) for m in range(R+1))
    FULL = (1 << (R+1))-1


def up(x, y):
    return -(-x // y)


@cache
def exp_bounds(z):
    """Enclose exp(z/Q) in units 1/Q."""
    assert -3*Q <= z <= 3*Q
    if z < 0:
        a, b = exp_bounds(-z)
        return Q*Q//b, up(Q*Q, a)
    a = b = lo = hi = Q
    for k in range(1, 33):
        a = a*z//(k*Q)
        b = up(b*z, k*Q)
        lo += a
        hi += b
    return lo, hi+b          # the rest sums to less than the last term


@cache
def cosines(z):
    """Enclose cos(k z/Q) by an alternating sum then a recurrence."""
    assert 0 <= z <= 3*Q
    a = b = lo = hi = Q
    for k in range(1, 17):
        d = (2*k-1)*(2*k)*Q*Q
        a, b = a*z*z//d, up(b*z*z, d)
        if k % 2:
            lo, hi = lo-b, hi-a
        else:
            lo, hi = lo+a, hi+b
    lo, hi = max(-Q, lo-b), min(Q, hi)
    ans = [(Q, Q), (lo, hi)]
    for k in range(2, len(COEF)):
        products = [c*x for c in (lo, hi) for x in ans[-1]]
        u = max(-Q, 2*min(products)//Q - ans[-2][1])
        v = min(Q, up(2*max(products), Q) - ans[-2][0])
        assert u <= v
        ans.append((u, v))
    return tuple(ans)


def polynomial():
    """Power coefficients of sum h_k T_k(2x-1)."""
    d = len(COEF)-1
    power = [0]*(d+1)
    prev, cur = [0], [1]
    for k, h in enumerate(COEF):
        for i, a in enumerate(cur):
            power[i] += h*a
        # T_{k+1}(2x-1)=(4x-2)T_k(2x-1)-T_{k-1}(2x-1)
        nxt = [0]*(k+2)
        for i, a in enumerate(cur):
            nxt[i] -= (2 if k else 1)*a
            nxt[i+1] += (4 if k else 2)*a
        for i, a in enumerate(prev):
            nxt[i] -= a
        prev, cur = cur, nxt
    return power


def check_identity():
    """Compare with Re[(u + i sqrt(1-u^2))^k] by rational interpolation."""
    power = polynomial()
    d = len(COEF)-1
    n = 32
    assert n > d
    for x in range(n+1):
        u = 2*x-n
        calculated = sum(a*x**k*n**(d-k) for k, a in enumerate(power))
        expected = sum(h*n**(d-k) * sum(
            comb(k, 2*j)*u**(k-2*j)*(u*u-n*n)**j for j in range(k//2+1))
            for k, h in enumerate(COEF))
        assert calculated == expected


def positive(floor=0):
    """Power to Bernstein basis on the full cosine domain."""
    power = polynomial()
    d = len(COEF)-1
    power[0] -= floor
    b = [sum(power[k]*comb(j, k)*(factorial(d)//comb(d, k))
             for k in range(j+1)) for j in range(d+1)]

    def check(row, depth):
        if min(row) >= 0:
            return 1
        assert depth < 24 and row[0] >= 0 and row[-1] >= 0, ("Bernstein", depth)
        left, right = [], []
        for n in range(d, -1, -1):
            left.append(row[0] << n)
            right.append(row[-1] << n)
            row = [x+y for x, y in zip(row, row[1:])]
        return check(left, depth+1)+check(right[::-1], depth+1)
    return check(b, 0)


def scalar():
    """Score on [-3,3] by a second derivative upper bound, then both tails."""
    assert exp_bounds(3*Q//2)[1] < 5*Q
    M = up(sum(h*k*k for k, h in enumerate(COEF))+5*(LAM+7*H), 4*H)

    def lower(z):
        assert z % 2 == 0
        a = sum(h*x for h, (x, _) in zip(COEF, cosines(abs(z)//2)))
        b = Q*(LAM+C)+z*H
        val = Q*(a+LAM*exp_bounds(z//2)[0])-b*exp_bounds(-z//2)[int(b >= 0)]
        assert val >= 0, ("score lower bound at", Fraction(z, Q), Fraction(val, H*Q*Q))
        return val

    work = [(-3*Q, 3*Q, lower(-3*Q), lower(3*Q))]
    accepted = 0
    while work:
        a, b, lo, hi = work.pop()
        if 8*min(lo, hi) >= M*H*(b-a)**2:
            accepted += 1
            continue
        assert b-a >= Q//(1 << 22), "score subdivision cap"
        m = (a+b)//2
        middle = lower(m)
        work.extend(((a, m, lo, middle), (m, b, middle, hi)))
    for x in (-3, 3):
        e = exp_bounds(x*Q)
        assert LAM*e[0] > (LAM+C+x*H)*Q
        assert (LAM*e[1] < H*Q if x < 0 else LAM*e[0] > H*Q)
    return accepted


def contraction():
    assert exp_bounds(6*781*Q//10**6)[0] * 2**6 * 3**5 > Q * 5**6
    rho = Fraction(99494, 100000)
    a = 10*rho**2-5
    assert a > 0 and a*a > 24
    slacks = [Fraction(C, H)-REPORTS*Fraction(K, H)*rho**(u-N)-u*Fraction(781, 10**6)
              for u in (N, END)]
    assert min(slacks) > 0, ("endpoint slacks", slacks)
    return min(slacks)


def branch(row, i):
    """Return a, b, B so W = (a + b*w + B*v)/S on branch i."""
    B, *half, E = row
    if i == 20:           # 4,1 cut, w=1
        return S-4*E, 0, E
    values = [-x for x in reversed(half)] + [0] + half
    step = values[i+1]-values[i]
    return S-3*B+20*step, values[i]-i*step, B


def tails():
    assert exp_bounds(3*Q)[0] >= 20*Q
    for row in PARAM:
        assert row[-2] <= 0
    for i, pair in enumerate(BRANCHES):
        for a, b, B in pair:
            assert a > 0 and B > 0 and (b > 0 or i == 20 and b == 0)
            assert (20**2+2*20)*B > a+b
            if i == 0:     # reversed, w=t^2 v, t>=20, v>=1
                assert (20**2+2*20)*b > a+B and b*20**2+B > a


def geometric(a, b, m):
    """Downward a^(m/R) b^(1-m/R), in any common units."""
    if m == R:
        return a
    for _ in range(R.bit_length()-1):
        if not m:
            return b
        middle = isqrt(a*b)
        m *= 2
        if m >= R:
            b, m = middle, m-R
        else:
            a = middle
    assert m == 0
    return b


def budget(m):
    a = Q*K*ALPHA*R//(H*m) if m else 0
    b = Q*K*(H-ALPHA)*R//(H*(R-m)) if m < R else 0
    return geometric(a, b, m)


@cache
def prices(z, rev_floor):
    """Pointwise lower endpoints for all weighted geometric means."""
    best = [None]*(R+1)
    for sign in (1, -1):
        p, upper_p = exp_bounds(sign*z)
        for i, last, pair in SEGMENTS:
            if i == 20:
                if sign == -1:
                    continue
                lo = hi = Q
            else:
                lo = max(20*Q//(last+1), rev_floor if sign == -1 else Q)
                hi = up(20*Q, i) if i else None
                if hi is not None and lo > hi:
                    continue
            (a, b), (c, d) = [(u*Q, y*Q+B*p*p//Q) for u, y, B in pair]
            # Numerators are (a+b*w)/(S*Q) and (c+d*w)/(S*Q).
            e, f = b*c-a*d, R*b*d
            disc0 = 4*f*R*a*c
            den0 = S*S*(Q+upper_p)**2
            for m in range(R+1):
                h = (2*m-R)*e
                root = (isqrt((h*h+disc0)*Q*Q)-h*Q)//(2*f)
                w = max(lo, root)
                if hi is not None:
                    w = min(w, hi)
                den = den0*(w+1)
                x = 10*(a*Q+b*w)**2//den
                y = 10*(c*Q+d*w)**2//den
                g = geometric(x, y, m)
                if best[m] is None or g < best[m]:
                    best[m] = g
    return tuple(isqrt(v*Q) for v in best)


@cache
def u_bounds(z):
    a, b = exp_bounds(z)
    return Q*(a-Q)**2//(a+Q)**2, up(Q*(b-Q)**2, (b+Q)**2)


def spectral(L, U):
    """Two endpoints for a log-linear upper bound on every H_k."""
    if L == U:
        assert L == 3*Q
        return ((Q,)*len(COEF),)*2
    gap2 = (U-L)**2
    left, right = [Q], [Q]
    for k in range(1, len(COEF)):
        c, d = cosines(L)[k], cosines(U)[k]
        err = up(k*k*gap2, 8*Q)
        cl, cu = max(-Q, min(c[0], d[0])-err), min(Q, max(c[1], d[1])+err)
        ul, uu = u_bounds(L)[0], u_bounds(U)[1]
        lower = ul+(Q-ul)*(Q+cl)//(2*Q)
        s = up(gap2*(lower+(1+k*k)*Q), 32*Q*lower) if lower else Q
        if 20*s >= Q:
            all_h = isqrt(uu*Q + up((Q-uu)*(Q+cu), 2))+1
            left.append(all_h)
            right.append(all_h)
            continue
        for out, z, cos in ((left, L, c[1]), (right, U, d[1])):
            u = u_bounds(z)[1]
            h = isqrt(u*Q + up((Q-u)*(Q+cos), 2))+1
            out.append(up(h*Q, Q-s))
    return tuple(left), tuple(right)


class Interval:
    """For each multiplicity cache the two endpoints of the interval."""
    def __init__(self, L, U):
        assert 0 <= L <= U <= 3*Q and U-L <= Q
        self.L, self.U = L, U
        self.size = U-L
        rev_floor = exp_bounds(L)[0]**2//Q
        penalty = up((U-L)**2, 8*Q)
        end = []
        for z, factors in zip((L, U), spectral(L, U)):
            p = prices(z, rev_floor)
            a = tuple((price*(Q-penalty)//Q)**N//Q**(N-1) for price in p)
            b = tuple(up(factor**N, Q**(N-1)) for factor in factors)
            assert min(a) > 0
            end.append((a, b))
        self.table = {0: [((Q,)*(R+1), (Q,)*len(COEF))]*2, STEPS: end}

    def powers(self, j):
        if j not in self.table:
            step = j & -j
            row = []
            for (a, b), (c, d) in zip(self.powers(j-step), self.powers(j+step)):
                row.append((tuple(isqrt(x*y) for x, y in zip(a, c)),
                            tuple(isqrt(x*y)+1 for x, y in zip(b, d))))
            self.table[j] = row
        return self.table[j]

    def divide(self):
        assert self.size >= Q//65536, ("interval limit", Fraction(self.L,Q), Fraction(self.U,Q))
        mid = (self.L+self.U)//2
        return interval(self.L, mid), interval(mid, self.U)


interval = cache(Interval)


def weights(X, Y, j):
    """Bit m means the price weight m/R works at all four corners."""
    options = FULL
    for a, b in X.powers(j):
        for c, d in Y.powers(STEPS-j):
            num = Q*sum(h*x*y for h, x, y in zip(COEF, b, d))
            allowed = 0
            while options:
                bit = options & -options
                m = bit.bit_length()-1
                if BUDGET[m]*a[m]*c[m] >= num:
                    allowed |= bit
                options -= bit
            options = allowed
            if not options:
                return 0
    return options


def failure(X, Y):
    """Return a split hint, or None after certifying all real weights."""
    left, right = weights(X, Y, 0), weights(X, Y, STEPS)
    if not left:
        return 0
    if not right:
        return STEPS
    work = [(0, STEPS, left, right)]
    while work:
        a, b, lo, hi = work.pop()
        if lo & hi:
            continue
        m = (a+b)//2
        if m == a:
            return m
        middle = weights(X, Y, m)
        if not middle:
            return m
        work.extend(((a, m, lo, middle), (m, b, middle, hi)))
    return None


def certify(boxes, limit=100000):
    accepted = 0
    for attempt in range(limit):
        if not boxes:
            return accepted, attempt
        X, Y = boxes.pop()
        j = failure(X, Y)
        if j is None:
            accepted += 1
        elif X is Y:
            A, B = X.divide()
            boxes.extend(((A, A), (A, B), (B, B)))
        elif X.size and (not Y.size or j*X.size**2 >= (STEPS-j)*Y.size**2):
            boxes.extend((part, Y) for part in X.divide())
        else:
            boxes.extend((X, part) for part in Y.divide())
    raise ArithmeticError(("box cap", accepted, len(boxes)))


if not __debug__:
    raise SystemExit("Run with assertions enabled")

# m, last length, J, c, lambda, cap, alpha, cosine weights starting at zero.
# The four scalar columns use units of 1e-8. All weights use units of 1e-9.
ROWS = (
    (21, 21, 3, 11071400, 94732200, 3143000, 34183000,
     (13616892, 0, 24816237, 1990239, 19260628, 4485051, 13085004, 5770091, 8058553,
      5116082, 4688881, 3549308, 2553676, 2058286, 1237840, 951178, 361805, 285779)),
    (22, 23, 3, 11071400, 94732200, 3100000, 34183000,
     (13616892, 0, 24816237, 1990239, 19260628, 4485051, 13085004, 5770091, 8058553,
      5116082, 4688881, 3549308, 2553676, 2058286, 1237840, 951178, 361805, 285779)),
    (24, 32, 3, 12211980, 94287444, 3371630, 37000000,
     (15793609, 0, 27016006, 5284514, 16776581, 11609675, 6910862, 14347222, 1416817,
      12044284, 292723, 7210909, 806956, 2999975, 921387, 667327, 410807, 0, 0, 0, 0, 0,
      0)),
    (30, 42, 3, 11439730, 94912878, 2890500, 46500000,
     (10971962, 5653513, 19538871, 7725239, 14588346, 9761903, 9248834, 10720364, 4661539,
      10306020, 1473629, 8512368, 0, 5656036, 0, 2578420, 505839, 522321, 452163, 0, 0, 0,
      0)),
    (42, 42, 4, 9899780, 95599470, 1654840, 61000000,
     (5722492, 10369348, 10936337, 9837782, 9858044, 8763318, 8430417, 7321992, 6824462,
      5714096, 5195204, 4115051, 3685475, 2668087, 2408617, 1479390, 1422118, 622948,
      719799, 142211, 252357, 0, 0)),
    (43, 43, 4, 10265400, 95436758, 1726720, 61700000,
     (6884457, 9366072, 12886543, 9298682, 11109056, 8746063, 8961759, 7748728, 6704578,
      6493525, 4530132, 5152063, 2625496, 3841101, 1167198, 2604507, 289338, 1450717, 0,
      489086, 36986, 0, 0)),
    (44, 45, 4, 10574800, 95301821, 1774000, 62000000,
     (7028622, 10102877, 13227109, 9875982, 11470557, 9158008, 9272424, 8016410, 6925560,
      6629014, 4671700, 5160961, 2722788, 3742281, 1246706, 2449742, 342637, 1323141, 0,
      444690, 0, 0, 0)),
    (46, 49, 4, 11384340, 94939958, 1918280, 62500000,
     (8546789, 9915401, 16127248, 9545274, 14210457, 8438503, 11906467, 6745982, 9512246,
      4783006, 7219579, 2878838, 5141615, 1333237, 3325790, 356087, 1785081, 0, 598485,
      27289, 0, 0, 0)),
    (50, 57, 4, 12767710, 94324064, 2154100, 64000000,
     (9159080, 13789578, 17093788, 13264191, 14525394, 11928059, 11348786, 9981059,
      8034459, 7770916, 4973475, 5593848, 2497613, 3629669, 853016, 1959552, 108108,
      671847, 0, 0, 0, 0, 0)),
    (57, 76, 4, 15465780, 93133777, 2623560, 66400000,
     (10812103, 21095015, 20424604, 19123687, 17619537, 15785133, 13857623, 11812087,
      9824240, 7881800, 6132258, 4525270, 3214783, 2069625, 1286295, 599230, 309746, 0, 0,
      0, 0, 0, 0)),
    (70, 90, 4, 21313700, 90541047, 3952460, 71000000,
     (17809162, 33850010, 32835239, 29725535, 26983840, 23116932, 19128915, 15200904,
      11252999, 8492553, 5337623, 3794946, 1702691, 1062184, 0, 0, 0, 0, 0, 0, 140599,
      145667, 202665)),
    (89, 89, 5, 20612980, 90869166, 2732360, 75000000,
     (16668912, 32636963, 31031949, 28666023, 25750425, 22243791, 18493219, 14796863,
      11434397, 8346543, 5723174, 3666325, 2141289, 1039251, 341063, 0, 0, 0, 0, 0, 89571,
      109823, 83721)),
    (90, 96, 5, 21075370, 90660079, 2799420, 75000000,
     (17277512, 33689234, 32082477, 29501273, 26507953, 22842555, 18880667, 15043447,
      11413583, 8363927, 5581862, 3639048, 1987019, 966301, 216638, 0, 0, 0, 0, 0, 124917,
      125767, 115589)),
    (95, 128, 5, 23269060, 89705108, 3138120, 75300000,
     (20062530, 39172024, 37001026, 33826576, 30045591, 25605733, 20773472, 16015832,
      11730668, 8221745, 5351273, 3160145, 1506086, 496574, 0, 0, 0, 0, 0, 112864, 233582,
      208456, 120720)),
    (128, 149, 6, 29678840, 86867730, 3280290, 78000000,
     (29203769, 56415052, 52570424, 46982181, 40624147, 33222160, 25839150, 18855379,
      12419746, 7389218, 3567755, 1398843, 0, 0, 0, 0, 0, 355496, 652305, 718582, 693811,
      489619, 260425)),
    (145, 165, 6, 38059800, 83219835, 4455830, 78000000,
     (42721030, 82516594, 74945309, 64864893, 53489859, 41264687, 29091675, 18306142,
      9829899, 4029489, 938817, 0, 0, 0, 20801, 429509, 1018088, 1212934, 865309, 364762,
      73702, 0, 0)),
    (165, 338, 7, 38747230, 82940847, 3694330, 79000000,
     (43913959, 84816182, 76998102, 66508402, 54533329, 41645513, 29001588, 18049934,
      9596664, 3872376, 875370, 0, 0, 0, 92391, 556762, 1069626, 1111354, 695522, 252507,
      41867, 0, 0)),
    (215, 440, 7, 74838220, 69020496, 8292330, 80000000,
     (122707012, 227912555, 188929267, 142375294, 92667478, 47306855, 14296564, 0, 0, 0,
      0, 2968486, 4409810, 2640925, 135119, 17861, 2699847, 3697002, 3080216, 3078363,
      2970711, 1879053, 632127)),
)

THRESHOLDS = ((3, 21), (4, 42), (5, 89), (6, 128), (7, 165))


def inputs():
    for m, last, labels, c, lam, cap, alpha, weights in ROWS:
        if m in (21, 22):
            prices = ROW21["prices"]
        else:
            prices = []
            for d in (1, 6):
                slope = Fraction(1, 6+4*d)
                prices.append([str(slope)] + [str(-j*d*slope/10) for j in range(1, 11)]
                              + [str(slope)])
        yield dict(m=m, end=last, J=labels, c=str(Fraction(c, 10**8)),
                   lam=str(Fraction(lam, 10**8)), cap=str(Fraction(cap, 10**8)),
                   alpha=str(Fraction(alpha, 10**8)),
                   weights=[str(Fraction(x, 10**9)) for x in weights], prices=prices)


def complete(rows):
    for j, start in THRESHOLDS:
        for n in range(start, 441):
            assert any(x["m"] <= n <= x["end"] and x["J"] >= j for x in rows), (j, n)
    # From 440 on use Jensen at frequency zero.
    rho, loss = Fraction(".99494"), Fraction(".000781")
    assert 10*rho**2 > 5 and (10*rho**2-5)**2 > 24
    base = rho/(1-loss/2)
    assert 0 < base < 1 and 7*base**440 < 1


def all_rows():
    rows = list(inputs())
    complete(rows)
    minimum = None
    for row in rows:
        configure(row, 32)
        slack = contraction()
        minimum = min(minimum, slack) if minimum is not None else slack
        check_identity()
        nbern = positive()
        pieces = scalar()
        tails()
        q = Q
        start = [interval(i*q, (i+1)*q) for i in range(3)] + [interval(3*q, 3*q)]
        accepted, attempts = certify([(x, y) for i, x in enumerate(start)
                                              for y in start[i:]])
        print("J", row["J"], "at", row["m"], "to", row["end"],
              "Bernstein", nbern, "scalar", pieces, "rectangles", accepted, "of", attempts,
              "slack in billionths", int(10**9*slack), flush=True)
    assert len(rows) == 18 and minimum > Fraction(1, 10**6)
    print("First-message thresholds verified:", THRESHOLDS)


if __name__ == "__main__":
    all_rows()
