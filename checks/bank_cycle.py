"""Independent five-site bank certificate. Standard-library Python, one thread.

The only numerical primitives are integer operations, isqrt and Fraction.
See damping/bank-cycle.md for the physical identification and tail arguments.
"""
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, isqrt

if not __debug__:
    raise SystemExit("Enable assertions")

M, J, GROUPS, K, LIMIT = 16384, 8192, 2_000_000, 80, 5400
P, R, Q, T = F(520, 1177), F(1186, 10593), F(129, 1177), F(1, 1170)
BETA = F(485, 10000)
PRICE_A = (F(6432, 100000), -F(351, 100000))
PRICE_B = (F(0), -F(513, 100000))
KNOTS = list(map(int, """
3492841 3510375 3563060 3651863 3778291 3944155 4152229 4405508
4707552 5062586 5474951 5949555 6491551 7106152 7798700 8574539
9438631 10395603 11449847 12604548 13862495 15225580 16694015 18267705
19944764 21721947 23595525 25559615 27607681 29732351 31924685 34175528
36474955 38812410 41177301 43558926 45946541 48329663 50698463 53043237
55355085 57626096 59848533 62015992 64122924 66164075 68135741 70034743
71858367 73605279 75274403 76865219 78378203 79813952 81173566 82458758
83671292 84813296 85887206 86895486 87840778 88725845 89553457 90326401
91047475
""".split()))


# Endpoints represent [a / S, b / S]. Integer // is floor even for negatives.
S = 1 << 176
ZERO, ONE, ERR = (0, 0), (S, S), (-1, 1)


def rat(n, d=1):
    assert d > 0
    return n*S//d, -((-n*S)//d)


def box(x):
    return rat(x.numerator, x.denominator)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def scale(a, n):
    return (a[0]*n, a[1]*n) if n >= 0 else (a[1]*n, a[0]*n)


def down(a, n):
    assert n > 0
    return a[0]//n, -((-a[1])//n)


def mul(a, b):
    low, h = a
    p, q = b
    u, v, w, z = low*p, low*q, h*p, h*q
    return min(u, v, w, z)//S, -((-max(u, v, w, z))//S)


def div(a, b):
    assert b[0] > 0
    return mul(a, (S*S//b[1], -((-S*S)//b[0])))


def power(a, n):
    assert n >= 0
    p = ONE
    while n:
        if n & 1:
            p = mul(p, a)
        a = mul(a, a)
        n >>= 1
    return p


def atanh2(n, d):
    # 2 atanh(n/d), 0 <= n/d <= 1/3, using 60 terms.
    assert 0 <= 3*n <= d
    u = rat(n, d)
    u2 = mul(u, u)
    v = ZERO
    for j in range(119, 0, -2):
        v = add(mul(v, u2), rat(2, j))
    assert 18*S <= 8*121*3**121
    return add(mul(v, u), (0, 1))


LN2 = atanh2(1, 3)


@lru_cache(maxsize=256)
def log_rat(x):
    assert x > 0
    n, d = x.numerator, x.denominator
    e = n.bit_length() - d.bit_length()
    n <<= max(0, -e)
    d <<= max(0, e)
    if n < d:
        n *= 2
        e -= 1
    assert d <= n < 2*d
    return add(scale(LN2, e), atanh2(n-d, n+d))


def log_box(x):
    return log_rat(F(x[0], S))[0], log_rat(F(x[1], S))[1]


def exp_box(x):
    assert -16*S <= x[0] <= x[1] <= 16*S
    v, y = ONE, down(x, 128)
    for j in range(29, 0, -1):
        v = add(ONE, down(mul(y, v), j))
    assert 2*S <= 8**30 * factorial(30)
    return power(add(v, ERR), 128)


def enclose_sqrt(x):
    assert x[0] >= 0
    return isqrt(x[0]*S), isqrt(x[1]*S)+1


def display(x, digits=32):
    def fmt(z):
        a, b = divmod(abs(z), 10**digits)
        return ("-" if z < 0 else "") + f"{a}.{b:0{digits}d}"
    low, h = down(scale(x, 10**digits), S)
    return f"[{fmt(low)}, {fmt(h)}]"


def cadd(x, y):
    return add(x[0], y[0]), add(x[1], y[1])


def cmul(x, y):
    return sub(mul(x[0], y[0]), mul(x[1], y[1])), add(mul(x[0], y[1]), mul(x[1], y[0]))


def cscale(x, y):
    return mul(x[0], y), mul(x[1], y)


def roots():
    # exp(2 pi i k / M), positive sine. M is a power of two.
    n, c = 4, ZERO
    while n < M:
        c = enclose_sqrt(down(add(ONE, c), 2))
        n *= 2
    assert n == M
    s = enclose_sqrt(sub(ONE, mul(c, c)))
    quadrant = [(ONE, ZERO)]
    for _ in range(M//4):
        quadrant.append(cmul(quadrant[-1], (c, s)))
    end_c, end_s = quadrant.pop()
    assert end_c[0] <= 0 <= end_c[1] and end_s[0] <= S <= end_s[1]
    result = []
    for _ in range(4):
        result.extend(quadrant)
        quadrant = [(scale(y, -1), x) for x, y in quadrant]
    assert len(result) == M
    return result


def physical():
    # units 1/(1177 * 36 * 36 * 4), including a cut and an orientation
    marks = (1, -1, 0, 0, 0)
    sides = list(combinations(range(5), 2))
    neutral = [s for s in sides if sum(abs(marks[i]) for i in s) == 0]
    split = [s for s in sides if sum(abs(marks[i]) for i in s) == 1]
    cuts = list(product(neutral, repeat=2)) + list(product(split, repeat=2))
    assert len(cuts) == 45

    def entries(s):
        for small, large in product(s, sorted(set(range(5))-set(s))):
            for x, e in ((small, large), (large, small)):
                yield tuple(sorted((x, e))), marks[x], marks[e], int(x == large)

    den = 1177*36*36*4
    laws = {}
    for sign in [0, 1, -1]:
        raw, pair_mass, ref_z = Counter(), Counter(), Counter()
        for a, b in cuts:
            is_neutral = a in neutral
            product_mark = sum(marks[i] for i in a)*sum(marks[i] for i in b)
            wt = 1161*4 if is_neutral else 16*(1 + sign*product_mark)
            if wt == 0:
                continue
            for (p, x, e, i), (q, x2, e2, j) in product(entries(a), entries(b)):
                v, u, z = (x+e)*(x2+e2), x*x2, e*e2 if is_neutral else 0
                raw[v, u, z, i+j-1] += wt
                ref_z[z] += wt
                pair_mass[p, q] += wt
        if sign == 0:
            base = pair_mass
        assert len(pair_mass) == len(base) == 100 and sum(pair_mass.values()) == den
        for (a, b), weight in base.items():
            v = sum(marks[i] for i in a)*sum(marks[i] for i in b)
            assert pair_mass[a, b] == weight*(1 + sign*T*v)
        assert {z: F(n, den) for z, n in ref_z.items()} == {-1: Q/2, 0: 1-Q, 1: Q/2}
        # Under B on pairs and B_sign on conditional cuts, undo the pair tilt.
        law = {(v, u, z, large_excess): F(n, den)/(1 + sign*T*v)
               for (v, u, z, large_excess), n in raw.items()}
        assert sum(law.values()) == 1
        marginal = Counter()
        for (v, u, z, large_excess), prob in law.items():
            marginal[v, u] += prob
            if z:
                assert v == z and u == 0 and large_excess == -1
        expected = {(0, 0): 1-3*P/4-R}
        for x in [-1, 1]:
            expected[x, x], expected[x, 0], expected[0, x] = P/8, 3*P/8, (R-P/4)/2
            assert sum(prob for (_, _, z, _), prob in law.items() if z == x) == Q/2/(1 + sign*T*x)
        assert marginal == expected
        assert sum(large_excess*prob for (_, _, _, large_excess), prob in law.items()) == 0
        laws[sign] = law
    assert {(-v, -u, -z, large_excess): p for (v, u, z, large_excess), p in laws[1].items()} == laws[-1]
    assert {(-v, -u, -z, large_excess): p for (v, u, z, large_excess), p in laws[0].items()} == laws[0]
    return laws


def moments(n, order):
    # R_j = E[(sum of n *raw* reference marks)^(2 j)].
    out = [F(1)]
    for j in range(1, order+1):
        val = Q*sum((n*comb(2*j-1, 2*i-1)-comb(2*j-1, 2*i))*out[j-i]
                    for i in range(1, j+1))
        assert val >= 0
        out.append(val)
    return out


def constants(n, order=64):
    vals = moments(n, order)
    result = []
    for a, b in zip(PRICE_A, PRICE_B):
        exact = F(0)
        for j, moment in enumerate(vals):
            coeff = sum(a**(j-i)*b**(2*i)/(factorial(j-i)*factorial(2*i))
                        for i in range(j+1))
            exact += coeff*moment/468**(2*j)
        rho = 2*(abs(a)+b*b/2)*n/(5*468**2)
        assert 0 <= rho < 1
        tail = rho**(order+1)/(1-rho)
        result.append((log_rat(exact-tail)[0], log_rat(exact+tail)[1]))
    return result


def price_tests():
    vals = moments(3, 8)
    ref = {-1: Q/2, 0: 1-Q, 1: Q/2}
    totals = Counter()
    for i, j, k in product(ref, repeat=3):
        totals[i+j+k] += ref[i]*ref[j]*ref[k]
    assert all(sum(w*x**(2*j) for x, w in totals.items()) == r for j, r in enumerate(vals))
    lam = constants(3, 10)
    for zeta in [0, 1]:
        ans = ZERO
        for x, w in totals.items():
            z = F(x, 468)
            ans = add(ans, mul(box(w), exp_box(box(PRICE_A[zeta]*z*z + PRICE_B[zeta]*z))))
        overlap(log_box(ans), lam[zeta])


def likelihood():
    assert len(KNOTS) == 65
    out = []
    for h in range(J//2):
        a, b = divmod(h, 64)
        out.append(F((64-b)*KNOTS[a]+b*KNOTS[a+1], 64*10**8))
    out.append(F(0))
    assert all(0 < h < 1 for h in out[:-1]) and out[-1] == 0
    return out


def bern(h):
    out = ZERO
    for p, q in [(h, BETA), (1-h, 1-BETA)]:
        if p:
            out = add(out, mul(box(p), log_rat(p/q)))
    return out


def report_kl(rare):
    common = sub(ONE, rare)
    first = mul(rare, log_box(div(rare, box(BETA))))
    second = mul(common, log_box(div(common, box(1-BETA))))
    return add(first, second)


def filter_spectrum(half, count, unit):
    size = 2*(len(half)-1)
    assert M % size == 0
    data = [(box(h), bern(h)) for h in half]
    result = []
    for mode in range(count+1):
        h, d = data[0]
        h = add(h, scale(data[-1][0], (-1)**mode))
        d = add(d, scale(data[-1][1], (-1)**mode))
        for t in range(1, size//2):
            c = scale(unit[(mode*t*(M//size)) % M][0], 2)
            h = add(h, mul(c, data[t][0]))
            d = add(d, mul(c, data[t][1]))
        h = down(h, size)
        result.append((h, down(d, size), sub(ONE if mode == 0 else ZERO, h)))
    return result


def score_table(laws):
    # Each (v,u) cell carries the first-degree score including the diagonal
    # quadratic terms, and independently the first raw Z moment.
    rows = {}
    for sign in [0, 1]:
        table = defaultdict(lambda: [ZERO, ZERO])
        a, b = PRICE_A[sign], PRICE_B[sign]
        for (v, u, z, large_excess), p in laws[sign].items():
            first = add(scale(log_rat(F(3, 2)), large_excess), log_rat(1 + sign*T*v))
            first = add(first, box(a*F(z*z, 468**2) + b*F(z, 468)))
            cell = table[v, u]
            cell[0] = add(cell[0], mul(box(p), first))
            cell[1] = add(cell[1], box(p*z))
        rows[sign] = list(table.items())
    return rows


def spectrum(n, mod_y, mod_t, kmax, lmax, half, laws, unit, lam, fault=False):
    assert n >= 2 and M % mod_y == M % mod_t == 0
    assert mod_t == 2*(len(half)-1)
    assert 2*kmax <= mod_y and 2*lmax <= mod_t
    filters = filter_spectrum(half, lmax, unit)
    score = score_table(laws)
    phi_cells = [(0, 0, box(1-3*P/4-R)), (1, 0, box(3*P/4)),
                 (1, 1, box(P/4)), (0, 1, box(R-P/4))]
    out = []
    for k in range(kmax+1):
        x = k*(M//mod_y)
        ak, hk, dk = ZERO, ZERO, ZERO
        ck = [(ZERO, ZERO), (ZERO, ZERO)]
        for mode in range(-lmax+int(2*lmax == mod_t), lmax+1):
            h, d, common = filters[abs(mode)]
            r = mode*(M//mod_t)
            phi = ZERO
            for v, u, p in phi_cells:
                phi = add(phi, mul(p, unit[(v*x+u*r) % M][0]))
            assert phi[0] > 0
            m2 = power(phi, n-2)
            m1, mn = mul(m2, phi), mul(m2, mul(phi, phi))
            if mode == 0:
                ak = mn
            hk, dk = add(hk, mul(mn, h)), add(dk, mul(mn, d))
            for sign in [0, 1]:
                f = w = (ZERO, ZERO)
                for (v, u), (f_part, w_part) in score[sign]:
                    root = unit[(v*x + u*r) % M]
                    f = cadd(f, cscale(root, f_part))
                    if w_part != ZERO:
                        w = cadd(w, cscale(root, w_part))
                pref = PRICE_A[sign]*F(n*(n-1), 468**2)
                if fault:
                    pref = -pref
                pair = cscale(cmul(w, w), mul(box(pref), m2))
                total = cadd(cscale(f, scale(m1, n)), pair)
                total = sub(total[0], mul(lam[sign], mn)), total[1]
                ck[sign] = cadd(ck[sign], cscale(total, common if sign else h))
        assert ck[0][1][0] <= 0 <= ck[0][1][1]
        mult = 1 if k == 0 or 2*k == mod_y else 2
        out.append(tuple(scale(c, mult) for c in (ak, hk, dk, ck[0][0], *ck[1])))
    return out


def inverse(y, mod_y, spec, unit, tail):
    cols = [ZERO]*6
    for k, row in enumerate(spec):
        c, s = unit[(y*k*(M//mod_y)) % M]
        for j in range(6):
            cols[j] = add(cols[j], mul(s if j == 5 else c, row[j]))
    a, h, d, c0, re, im = cols
    return tuple(add(down(v, mod_y), tail) for v in (a, h, d, c0, add(re, im), sub(re, im)))


def truncate():
    # Positive phi, all coefficients nonnegative. The three cosines use
    # indices k, k+2l, 2l mod M. Discarded modes lose >= 129 exponent units.
    assert 2*(3*P/4+R) < 1 and R > P/4
    n = GROUPS
    assert (n-2)*8*3*P*(K+1)**2/(4*M**2) > 129
    assert J*4*n*10**42 * 10**129 < 27**129
    assert n + n*T/(1-T) + abs(PRICE_B[1])*F(n, 468) + PRICE_A[0]*F(n, 468)**2 + 1 < 4*n
    e = rat(1, 10**42)[1]
    return -e, e


class Mismatch(ArithmeticError):
    pass


def overlap(a, b):
    if max(a[0], b[0]) > min(a[1], b[1]):
        raise Mismatch(f"incompatible enclosures {display(a)} vs {display(b)}")


def fixture(laws, unit, fault=False):
    # A complete, tiny cyclic sum, evaluated a second time by enumerating all
    # products of the grouped physical outcomes. No spectral derivatives here.
    n, mod_y, mod_t = 3, 4, 4
    half = [F(3, 10), F(1, 2), F(0)]
    lam = constants(n, 10)
    spec = spectrum(n, mod_y, mod_t, 2, 2, half, laws, unit, lam, fault)
    ref = [[ZERO]*6 for _ in range(mod_y)]
    for sign in [0, 1, -1]:
        law = laws[sign]
        for states in product(law, repeat=n):
            p = F(1)
            v_sum = u_sum = z_sum = l_sum = 0
            ratio = F(1)
            for state in states:
                v, u, z, large_excess = state
                v_sum += v
                u_sum += u
                z_sum += z
                l_sum += large_excess
                ratio *= 1 + sign*T*v
                p *= law[state]
            row = ref[v_sum % mod_y]
            h = half[min(u_sum % mod_t, (-u_sum) % mod_t)]
            if sign == 0:
                row[0] = add(row[0], box(p))
                row[1] = add(row[1], box(p*h))
                row[2] = add(row[2], mul(box(p), bern(h)))
            idx = abs(sign)
            z = F(z_sum, 468)
            price = PRICE_A[idx]*z*z + PRICE_B[idx]*sign*z
            term = add(scale(log_rat(F(3, 2)), l_sum), log_rat(ratio))
            term = add(term, sub(box(price), lam[idx]))
            j = {0: 3, 1: 4, -1: 5}[sign]
            row[j] = add(row[j], mul(box(p*(h if sign == 0 else 1-h)), term))
    for y in range(mod_y):
        value = inverse(y, mod_y, spec, unit, ZERO)
        for a, b in zip(ref[y], value):
            overlap(a, b)
            assert a[1]-a[0] < S//10**35 and b[1]-b[0] < S//10**35


def row_value(row):
    a, h, d, c0, cp, cm = row
    common = sub(a, h)
    assert a[0] > 0 and h[0] > 0 and common[0] > 0
    plus, minus = exp_box(div(cp, common)), exp_box(div(cm, common))
    mix = log_box(down(add(plus, minus), 2))
    g = div(add(sub(c0, d), mul(common, mix)), a)
    return mul(a, exp_box(g)), g, div(h, a), div(plus, add(plus, minus))


def run():
    options = sys.argv[1:] or ["--full"]
    if options not in [["--pilot"], ["--full"], ["--fault"]]:
        raise SystemExit("Choose --pilot, --fault, or --full")
    laws = physical()
    price_tests()
    unit = roots()
    if options[0] == "--fault":
        fixture(laws, unit)
        try:
            fixture(laws, unit, fault=True)
        except Mismatch as err:
            print("PASS quadratic cross-term sign fault detected", err)
            return
        raise RuntimeError("Fault unexpectedly survived the fixture")
    fixture(laws, unit)
    print("PASS physical enumeration, moments and cyclic fixture", flush=True)
    lam = constants(GROUPS)
    for sign, v in enumerate(lam):
        assert -S < v[0] <= v[1] < S
        print("reference log normalization", sign, display(v, 38), flush=True)
    half = likelihood()
    assert bern(half[-1])[0] > 0
    tail = truncate()
    full = options[0] == "--full"
    kmax, limit = (K, LIMIT) if full else (5, 12)
    spec = spectrum(GROUPS, M, J, kmax, kmax, half, laws, unit, lam)
    if not full:
        print("Pilot only. Partial spectrum has no numerical claim.")
        return
    norm, retained, rare_mass = ZERO, ZERO, ZERO
    stats = []
    for y in range(limit+1):
        row = inverse(y, M, spec, unit, tail)
        val, g, h, r = row_value(row)
        stats.append((row[0], g, h, r))
        mult = 1 if y == 0 else 2
        norm = add(norm, scale(val, mult))
        retained = add(retained, scale(row[0], mult))
        rare_mass = add(rare_mass, scale(mul(val, h), mult))
    for j, name in enumerate(["a", "g", "k", "r_plus"]):
        print(name, "range over 0..5400", display((min(x[j][0] for x in stats), max(x[j][1] for x in stats)), 18))
    print("retained B mass", display(retained))
    print("N", display(norm))
    gain = log_box(norm)
    print("ln N", display(gain))
    assert gain[0]*10**6 > 60*S
    assert gain[1]-gain[0] < S//10**24
    print("ln N in bits per flag", display(div(gain, scale(LN2, 2*GROUPS)), 31))
    rare = div(rare_mass, norm)
    residual = report_kl(rare)
    assert rare[1] < box(BETA)[0] and residual[0] > 0
    print("actual rare probability", display(rare))
    print("binary report divergence", display(residual))
    gain = add(gain, residual)
    assert gain[0]*10**12 > 67_714_575*S
    print("strengthened gain formula", display(gain))
    extra = div(gain, scale(LN2, 2*GROUPS))
    y = add(div(log_rat(F(6)), scale(LN2, 2)), extra)
    log3 = div(log_rat(F(3)), LN2)
    print("extra bits per flag", display(extra, 31))
    print("certified yield formula, bits per flag", display(y, 31))
    print("direct slope formula", display(down(scale(y, 2), 5), 31))
    print("split slope formula", display(down(add(log3, scale(y, 2)), 8), 31))
    print("three-rail slope", display(down(log3, 3), 31))
    print("PASS full cyclic bank")


if __name__ == "__main__":
    run()
