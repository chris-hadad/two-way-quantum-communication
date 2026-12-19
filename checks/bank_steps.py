"""A finite conditional-entropy lower bound on four million flags.

Run with python3 -BS checks/bank_steps.py. Only the standard library is needed.
See damping/bank-steps.md for the probability experiment and the error bounds.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod

if not __debug__:
    raise SystemExit("Enable assertions")

M = 2_000_000
T, W = F(1, 1170), F(16, 1177)
P = F(485, 10_000)
ROW = ((F(0), F(6432, 100000)), (-F(513, 100000), -F(351, 100000)))
SIZE, RADIUS, R = 8192, 5400, 468
HI, UNIT = 48, 1 << 210
MARK = (1, -1, 0, 0, 0)
KNOTS = (
    3492841, 3510375, 3563060, 3651863, 3778291, 3944155, 4152229, 4405508,
    4707552, 5062586, 5474951, 5949555, 6491551, 7106152, 7798700, 8574539,
    9438631, 10395603, 11449847, 12604548, 13862495, 15225580, 16694015, 18267705,
    19944764, 21721947, 23595525, 25559615, 27607681, 29732351, 31924685, 34175528,
    36474955, 38812410, 41177301, 43558926, 45946541, 48329663, 50698463, 53043237,
    55355085, 57626096, 59848533, 62015992, 64122924, 66164075, 68135741, 70034743,
    71858367, 73605279, 75274403, 76865219, 78378203, 79813952, 81173566, 82458758,
    83671292, 84813296, 85887206, 86895486, 87840778, 88725845, 89553457, 90326401,
    91047475,
)


def likelihood(j):
    """The numerator over 64*10^8 on the centered half-period."""
    assert 0 <= j <= SIZE // 2
    if j == SIZE // 2:
        return 0
    i, k = divmod(j, 64)
    return KNOTS[i]*(64-k) + KNOTS[i+1]*k


def up(a, b):
    assert b > 0
    return -(-a // b)


def fix(q):
    return (q.numerator*UNIT) // q.denominator


def odd(a, b):
    """Lower approximation of UNIT ln(a/b), b <= a <= 2b."""
    assert b <= a <= 2*b
    x = (a-b)*UNIT // (a+b)
    x2 = x*x // UNIT
    acc = 0
    for j in range(1, 145, 2):
        acc += x//j
        x = x*x2 // UNIT
    return 2*acc


LN2 = odd(2, 1)
assert 9*UNIT < 4*145*3**145


def log0(a, b):
    """Within 1000*(1+|e|) units at the binary exponent e."""
    assert min(a, b) > 0
    e = a.bit_length()-b.bit_length()
    if e >= 0:
        b <<= e
    else:
        a <<= -e
    if a < b:
        a *= 2
        e -= 1
    assert abs(e) <= 256
    return odd(a, b)+e*LN2


def logf(x):
    return log0(x.numerator, x.denominator)


def exponential(x):
    """Signed fixed point, absolute error below 10^-40."""
    assert abs(x) <= 32*UNIT
    # At |x/64| <= 1/2 the degree-60 error is less than 1/UNIT.
    assert 2*UNIT < 2**61*factorial(61)
    p = UNIT
    for j in range(60, 0, -1):
        p = UNIT + (x*p)//(j*64*UNIT)
    for _ in range(6):
        p = p*p//UNIT
    assert p > 0
    return p


def histograms():
    """Original local occupation words, cuts, orientations and losses."""
    pairs = list(combinations(range(5), 2))
    words = list(product(pairs, repeat=2))
    laws = [{a: F(0) for a in words} for _ in (0, 1, -1)]
    cuts = []
    for r in words:
        counts = [sum(x < 2 for x in c) for c in r]
        if counts == [0, 0]:
            kind = 0
            weights = [(1-W)/9]*3
        elif counts == [1, 1]:
            kind = prod(MARK[c[0]] for c in r)
            weights = [W/36, W*(1+kind)/36, W*(1-kind)/36]
        else:
            continue
        axes = [[a for a in pairs if len(set(a) & set(c)) == 1] for c in r]
        assert all(len(line) == 6 for line in axes)
        for a in product(*axes):
            for j in range(3):
                laws[j][a] += weights[j]/36
            cuts.append((r, kind, a, weights))
    assert len(cuts) == 45*36 and all(sum(law.values()) == 1 for law in laws)
    for a in words:
        v = prod(sum(MARK[x] for x in e) for e in a)
        assert laws[0][a] > 0
        for j in (1, -1):
            assert laws[j][a] == laws[0][a]*(1+j*T*v)
    # Entries are mass, large-side count minus one, Z, Z^2.
    tables = [{(v, u): [F(0)]*4 for v, u in product(range(-1, 2), repeat=2)}
              for _ in range(3)]
    rz = [[F(0)]*3 for _ in range(3)]
    for r, kind, a, weights in cuts:
        v = prod(sum(MARK[x] for x in e) for e in a)
        for o in product(range(2), repeat=2):
            x = tuple(e[i] for e, i in zip(a, o))
            e = tuple(edge[1-i] for edge, i in zip(a, o))
            u = prod(MARK[b] for b in x)
            z = prod(MARK[b] for b in e) if kind == 0 else 0
            large = sum(b not in part for b, part in zip(x, r))
            for j in (0, 1, -1):
                rz[j][z] += weights[j]/144
                p = weights[j]/144/(1+j*T*v)
                entry = tables[j][v, u]
                for k, value in enumerate((1, large-1, z, z*z)):
                    entry[k] += p*value
    prob = (1-W)/9
    assert rz == [[1-prob, prob/2, prob/2]]*3
    d = F(520, 1177)
    assert W == 36*T*d
    for v, u in tables[0]:
        for j in (0, 1):
            values = tables[j][v, u]
            assert values[0] == tables[0][v, u][0]
            assert values == [p*(-1 if k == 2 else 1)
                              for k, p in enumerate(tables[-j][-v, -u])]
        p = tables[0][v, u][0]
        if v:
            assert p == (d/8 if u == v else (0 if u else 3*d/8))
        elif u:
            assert 0 <= p < F(1, 500)
    assert sum(t[0] for t in tables[0].values()) == 1
    return tables[:2], prob


def normals(prob):
    """Log normalizers of exp(c Z + b Z²) under the reference laws."""
    n = 48
    mom = [F(1)]
    for j in range(1, n+1):
        mom.append(prob*sum(((M+1)*i-j)*comb(2*j, 2*i)*mom[j-i]
                             for i in range(1, j+1))/j)
    out = []
    assert 0 < prob <= F(1, 3)
    for c, b in ROW:
        q = (2*abs(b)+c*c)*M/(3*R*R)
        assert q < F(2, 5)
        tail = q**(n+1)/(1-q)
        norm = sum(mom[j]/R**(2*j) * sum(
            b**(j-i)*c**(2*i)/(factorial(j-i)*factorial(2*i)) for i in range(j+1))
                   for j in range(n+1))
        assert F(9, 10) < norm-tail <= norm+tail < F(6, 5)
        lo, hi = logf(norm-tail)-300000, logf(norm+tail)+300000
        assert (hi-lo)*10**18 < UNIT
        out.append(hi)
    return out


def cmul(z, w):
    x, y = z
    a, b = w
    return ((x*a-y*b)//UNIT, (y*a+x*b)//UNIT)


def roots():
    """Real and imaginary parts in units of 1/UNIT."""
    assert SIZE == 8192
    c = 0
    for _ in range(11):
        c = isqrt((UNIT+c)*UNIT//2)
    s = isqrt(UNIT*UNIT-c*c)
    root = (c, s)
    a = [(UNIT, 0)]
    for _ in range(SIZE):
        a.append(cmul(a[-1], root))
    assert abs(a[-1][0]-UNIT) + abs(a[-1][1]) <= 10**10
    return a[:-1]


def weights(unity):
    den = 64*10**8
    assert len(KNOTS) == 65 and min(KNOTS) > 0 and max(KNOTS) < 10**8
    h = [likelihood(i) for i in range(1+SIZE//2)]
    assert h[-1] == 0 and all(0 < a < den for a in h[:-1])
    g = []
    for a in h:
        b = den-a
        first = a*log0(a*P.denominator, den*P.numerator) if a else 0
        second = b*log0(b*P.denominator, den*(P.denominator-P.numerator))
        g.append((first+second)//den)
    out = []
    for k in range(HI+1):
        c = [unity[(j*k) % SIZE][0]*(1 if j in (0, SIZE//2) else 2)
             for j in range(1+SIZE//2)]
        f = sum(a*b for a, b in zip(h, c))//(SIZE*den)
        d = sum(a*b for a, b in zip(g, c))//(SIZE*UNIT)
        assert abs(f) < UNIT and abs(d) < 4*UNIT
        out.append((f, d))
    return out


def power_ratio(a, n):
    x = UNIT
    while n:
        if n & 1:
            x = x*a//UNIT
        a = a*a//UNIT
        n //= 2
    return x


def coefficients(z, center):
    """[x^y](conj(z)/x + center + z*x)^(M-2), 0 <= y <= 5402."""
    a = isqrt(z[0]*z[0]+z[1]*z[1])
    assert UNIT//5 < a < UNIT//4 and 2*a < center and 2*a+center <= UNIT+1000
    n, last, top = M-2, 14_000, 22_000
    phase = (z[0]*UNIT//a, z[1]*UNIT//a)
    lo, hi = 0, UNIT
    ratios = []
    for j in range(top, 0, -1):
        num = (n-j+1)*a*UNIT*UNIT
        u, v = j*center*UNIT, (n+j+1)*a
        lo, hi = num//(u+v*hi), up(num, u+v*lo)
        if j <= last:
            assert 0 < lo <= hi <= UNIT
            ratios.append((lo, hi))
    length = RADIUS+2
    lower = upper = UNIT
    total = UNIT
    mass = [UNIT]
    for j, (ll, hh) in enumerate(reversed(ratios), 1):
        lower = lower*ll//UNIT
        upper = up(upper*hh, UNIT)
        assert 0 <= lower <= upper and upper-lower <= 10**13
        total += 2*lower
        if j <= length:
            mass.append(lower)
    # The omitted normalized mass is at most 2 exp(-98).
    norm = power_ratio(2*a+center, n)
    ph = (UNIT, 0)
    out = []
    for m in mass:
        v = m*norm//total
        out.append((v*ph[0]//UNIT, v*ph[1]//UNIT))
        ph = cmul(ph, phase)
    return out


def conv(a, b):
    vals = []
    for j in range(-2, 3):
        z = [cmul(a[i], b[j-i]) for i in (-1, 0, 1) if abs(j-i) <= 1]
        vals.append((sum(k[0] for k in z), sum(k[1] for k in z)))
    return vals


def at_mode(mode, tables, norms):
    """Generate marked coefficient lists before the frequency sum."""
    c, s = mode

    def mark(tab, field):
        out = {}
        for v in (0, 1, -1):
            x, y, z = [tab[v, u][field] for u in (0, 1, -1)]
            out[v] = (fix(x)+(y+z).numerator*c//(y+z).denominator,
                      (y-z).numerator*s//(y-z).denominator)
        return out

    f = mark(tables[0], 0)
    assert not f[0][1] and f[-1][0] == f[1][0] and abs(f[-1][1]+f[1][1]) <= 1
    spectrum = coefficients(f[1], f[0][0])
    raw = conv(f, f)
    out = [raw]
    boxes = []
    for j, (tab, nrm) in enumerate(zip(tables, norms)):
        c0, b0 = ROW[j]
        side, az, az2 = (mark(tab, k) for k in (1, 2, 3))
        term = {}
        boxes.append(conv(side, f))
        for v in (0, 1, -1):
            log = logf(1+j*T*v)
            term[v] = tuple(
                (logf(F(3, 2))*side[v][i]+log*f[v][i])//UNIT
                + c0.numerator*az[v][i]//(c0.denominator*R)
                + b0.numerator*az2[v][i]//(b0.denominator*R*R)
                for i in (0, 1))
        line = conv(term, f)
        pair = conv(az, az)
        out.append([tuple(M*line[r][i] + (
            M*(M-1)*b0.numerator*pair[r][i]//(b0.denominator*R*R))
            - nrm*raw[r][i]//UNIT for i in (0, 1)) for r in range(5)])
    return spectrum, out, boxes


def table_at_y(spectrum, coefs, y):
    """Real part of the shifted sum, using conjugacy at negative powers."""
    a = 0
    for i, (c, s) in enumerate(coefs):
        j = y+2-i
        x, t = spectrum[abs(j)]
        a += c*x+(-s if j >= 0 else s)*t
    return a//UNIT


def check_losses():
    # Tilt at .01 bounds every wraparound. Two cosh tails use m d <= 9e5.
    d = F(520, 1177)
    assert d < F(45, 100) and 2*RADIUS < 16384
    assert (16384-RADIUS)*F(1, 100)-M*d*F(50001, 10**9) > 65
    assert 2*F(3, 8)**65 < F(1, 10**26)
    # The trigonometric modes outside the retained band have small l1 norms.
    a = F(314, 100)*2*(HI+1)/SIZE
    assert (M-2)*F(8, 100)*(a**2/2-a**4/24) > 110
    assert 8192*F(3, 8)**110*10**8 < F(1, 10**33)
    assert 2*F(3, 8)**98 < F(1, 10**40)


def integrate():
    tabs, prob = histograms()
    norms = normals(prob)
    print("Upper row log normalizers", *(round(x/UNIT, 14) for x in norms))
    check_losses()
    unity = roots()
    fw = weights(unity)
    rows = [[0]*9 for _ in range(RADIUS+1)]
    width_cost = M*logf(F(3, 2))
    for k, (hf, df) in enumerate(fw):
        spectrum, (a, rare, plus), (rbox, cbox) = at_mode(unity[k], tabs, norms)
        common = UNIT*(k == 0)-hf
        scale = 1 if k == 0 else 2
        for y, row in enumerate(rows):
            den = table_at_y(spectrum, a, y)
            if k == 0:
                row[0] = den
            row[1] += scale*hf*den//UNIT
            row[2] += scale*df*den//UNIT
            row[3] += scale*hf*table_at_y(spectrum, rare, y)//UNIT
            # Negative y corresponds to the other sign.
            row[4] += scale*common*table_at_y(spectrum, plus, y)//UNIT
            row[5] += scale*common*table_at_y(spectrum, plus, -y)//UNIT
            for j, (poly, sign, weight) in enumerate(
                ((rbox, 1, hf), (cbox, 1, common), (cbox, -1, common)), 6
            ):
                row[j] += (scale*weight*width_cost*table_at_y(spectrum, poly, sign*y)
                           // (UNIT*UNIT))
    assert rows[0][4] == rows[0][5] and rows[0][7] == rows[0][8]
    return rows


def score(rows):
    total = rare = entropy = width = info = 0
    biggest = 0
    assert len(rows) == 5401
    # Errors of every *joint mass* and weighted cost are below 1e-18.
    # All conditional calculations are done before checking the final margin.
    for y, (a, h, d, r, c, other, rare_width, wp, wm) in enumerate(rows):
        assert a > UNIT//10**11 and UNIT//100 < h*UNIT//a < UNIT*90//100
        assert max(abs(x) for x in (d, r, c, other)) <= 32*a
        assert max(abs(x) for x in (rare_width, wp, wm)) < 32*a
        k = a-h
        assert max(abs(c), abs(other)) <= 15*k
        zp = exponential(c*UNIT//k)
        zm = exponential(other*UNIT//k)
        g = ((r-d)*UNIT+k*log0(zp+zm, 2*UNIT))//a
        assert 1000*abs(g) <= 2999*UNIT
        b = (1+(y > 0))*a*exponential(g)//UNIT
        total += b
        rare += b*h//a
        entropy += b*g//UNIT
        info += b*d//a
        width += b*(rare_width+(wp*zp+wm*zm)//(zp+zm))//a
        biggest = max(biggest, abs(g))
    print("Normalizing mass", total/UNIT, "largest |g|", biggest/UNIT)
    print("Rare probability", rare/total, "prior KL", entropy/total-log0(total, UNIT)/UNIT)
    print("Certified log gain estimate", log0(total, UNIT)/UNIT)
    print("Box gain", width/total, "mean report divergence", info/total)
    assert 1_000_067_713*UNIT < 10**9*total < 1_000_067_715*UNIT
    assert 48483*total < 10**6*rare < 48485*total
    assert 67*total < entropy*1000 < 70*total
    assert 4006*total < info*10**6 < 4007*total
    assert 10259*total < 10**6*width < 10260*total
    assert 10**9*log0(total, UNIT) > 67711*UNIT
    return total, rare, entropy, info, width


def resources():
    flags = 2*M
    # Conservative headline. Both the logarithm error and the finite
    # series error in the actual normalizing mass are covered in damping/bank-steps.md.
    assert F(6771, 10**8)*UNIT > flags*F(2442, 10**14)*(LN2+1000)
    assert F(2442, 10**14)*3 > 1500*F(4781, 10**17)
    # Information-floor and empty-syndrome costs.
    for d, cap in [(F(34, 100), F(5, 10**9)), (F(12, 100), F(36, 10**9))]:
        assert F(41, 10000) < flags*2*d*d*cap
    assert 2*F(41, 10000)*F(139, 100)**2 < flags*F(64, 10**6)**2
    # Minimum cell weight and a sufficient finite concentration test.
    assert W/36/144 > F(1, 2**19)
    assert F(min(KNOTS), 10**8) > F(1, 32) and F(max(KNOTS), 10**8) < F(31, 32)
    assert (35+M*T)*UNIT < 3000*(LN2-1000)
    assert 19*M+3000+5 < 20*M
    assert 2*10**28*(flags*F(4, 10**12))**2 > 1000*(20*M)**2
    # Every main all-large two-flag box has the following counts
    # for either statistic on the fixed two losses.
    assert [sum(x*y == j for x, y in product((-1, 0, 1), repeat=2))
            for j in (-1, 0, 1)] == [2, 5, 2]
    assert 1-(1-W)/4 < F(76, 100)
    assert F(76, 100)*F(5, 4) < 1
    assert M*logf(F(5, 4)) > (M//1169+1000)*UNIT
    # A nonzero branch with tiny mass cannot win by its nominal rank.
    assert logf(F(9, 7))-300000 > UNIT//4
    b = F(logf(F(6))-300000, 2*UNIT)
    ebit = F(LN2+1000, UNIT)
    lo, hi = (b+F(6771, 10**8)/flags)/ebit, (b+F(11, 1000)/flags+F(1, 10**45))/F(LN2, UNIT)
    assert F("1.29248125038") < lo < hi < F("1.292481255")
    assert 2*hi/5 < F(".516992503")
    assert hi/4+F(logf(F(3))+300000, 8*LN2) < F(".521240627")
    assert 2 * F(1, 10**11) + F(4, 10**12) < F(2442, 10**14)
    print("Rate, report prices and sufficient concentration checks passed")


def main():
    score(integrate())
    resources()


if __name__ == "__main__":
    main()
