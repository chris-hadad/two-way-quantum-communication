"""Exact posterior, heavy-pair, cycle-entropy and parity prices, in nats."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb

SITES = range(5)
EDGES = tuple(combinations(SITES, 2))
UNIT = 10**36


def log_series(a, b):
    """Integer bounds on UNIT ln(a/b) for b <= a <= 2 b."""
    assert b <= a <= 2*b
    p, q = a-b, a+b
    num, den, low = p, q, 0
    for i in range(38):
        low += (2*UNIT*num) // ((2*i+1)*den)
        num *= p*p
        den *= q*q
    tail = 2*UNIT*num*q*q // (77*den*(q*q-p*p)) + 1
    return low, low+38+tail


TWO = log_series(2, 1)


@cache
def ln(x):
    a, b = x.numerator, x.denominator
    assert a > 0
    power = a.bit_length()-b.bit_length()
    a <<= max(0, -power)
    b <<= max(0, power)
    if a < b:
        power -= 1
        a *= 2
    lo, hi = log_series(a, b)
    offset = [power*i for i in TWO]
    return F(lo+min(offset), UNIT), F(hi+max(offset), UNIT)


def lower(terms):
    return sum(c*ln(t)[int(c < 0)] for c, t in terms if c)


def entropy(ps, upper=False):
    return sum(-p*ln(p)[int(not upper)] for p in ps if p)


def bits(h):
    return h/ln(2)[1], h/ln(2)[0]


def binary(p):
    return (p, 1-p)


def check_upper(label, gap, bound):
    # Bound in microbits per flag, rounded up for readability.
    assert gap > LIMIT
    y = bits(ln(F(5, 2))[1]-gap)[1]
    assert y < F(bound, 10**6), (label, y)
    print(label, "gap floor in billionths of a nat", gap*10**9//1, "bits <", bound/1e6)


LIMIT = ln(F(5, 2))[1]-5*ln(3)[0]/6


def heavy(m, x, u, s):
    """Uniform-reference moment for W, with penalty for leaving the edge."""
    pair = (0, 1)
    assert u > 0 and 0 < s < 1
    z = ((2*u+3)/5, (u/s+u+3)/5, (2*u+3*s)/5)
    for a in EDGES:
        k = len(set(pair) & set(a))
        weights = []
        for w in SITES:
            loss = int(k == 2 and w not in pair)
            gain = int(k == 1 and w in pair and w not in a)
            weights.append(u**int(w in pair) * s**(loss-gain))
            for e in a:
                if w != e:
                    new = tuple(sorted((e, w)))
                    assert loss-gain <= int(k == 2)-int(new == pair)
        assert sum(weights) == 5*z[k]
    assert z[1]**2 > z[0]*z[2]
    if x is None:
        assert u*z[0]**2 == z[1]**2
        x = F(2, 5)  # The coefficient vanishes identically.
    return lower([(x, u), (-m, z[2]), (-2*(x-m), z[1]), (2*x-1-m, z[0])])


def edge_prices():
    v = F(59, 58)
    u = v*v
    s = u/(v*(2*u+3)-u-3)
    g = heavy(F(9, 50), None, u, s)
    assert g > F(8317, 10**7)
    check_upper("Mean largest mass >= .18", g, 1320729)
    g = heavy(F(171, 1000), F(2, 5), F(943, 1000), F(866, 1000))
    check_upper("Mean mass >= .171, endpoint share .4", g, 1320785)
    g = heavy(F(13, 40), F(2, 5), F(232, 1000), F(55, 1000))
    assert g > F(2222, 10000)
    check_upper("13/40 edge, endpoint share .4", g, 1001362)


def cycle_price():
    # (hit,0), (midpoint,1), (other,1), (other,0).
    m, f = F(39748760515, 10**11), F(18643100482, 10**11)
    t = F(1, 13)
    trial = (m, f, f, 1-m-2*f)
    base = (F(2, 5), F(1, 5), F(2, 5), F(2, 5))
    q = (m, f, 1-m-f, 1-m-f)
    z = (1-2*f, 2*f, 2*f, 1-2*f)
    prices = [lower([(1-t, a/b), (t, u/(b*v))])
              for u, a, b, v in zip(trial, q, base, z)]
    tangent = min(prices[0], (prices[1]+prices[2])/2, prices[3])
    cap = (tangent-LIMIT)/(t*ln(2)[1])
    assert cap > F(54033, 100000)
    print("Necessary cycle entropy in 10^-7 bits per flag >", cap*10**7//1)
    check_upper("Cycle entropy <= .54 bits", tangent-t*F(54, 100)*ln(2)[1], 1320779)

    # All the swaps. Compare the actual two colors, never a numerical label parity.
    def color(i, j):
        assert i != j
        return (i-j) % 5 in (1, 4)
    ctr = Counter()
    for x, e, w in product(SITES, repeat=3):
        if x == e or w == e:
            continue
        change = color(x, e) != color(w, e)
        mid = (x+e-2*w) % 5 == 0
        reverse = (w+e-2*x) % 5 == 0
        assert not (mid and reverse)
        assert change == (mid or reverse)
        ctr[x == w, mid, change] += 1
    assert set(ctr.values()) == {20} and len(ctr) == 4
    for a in EDGES:
        sign = int(color(*a))
        shifts = Counter()
        for y in SITES:
            changes = {sign ^ int(color(y, e)) for e in a if e != y}
            shifts[frozenset(changes)] += 1
        assert shifts == {frozenset([0]): 2, frozenset([1]): 1, frozenset([0, 1]): 2}

    # Many coordinates can all look exactly independent and uniform.
    assert entropy(binary(F(1, 12)), True) < F(1, 2)*ln(2)[0]
    noise = entropy(binary(F(1, 1000)), True)
    assert noise < F(12, 1000)*ln(2)[0]
    check_upper("Noisy half-rate code", tangent-t*(F(1, 2)*ln(2)[1]+noise), 1318600)


def parity():
    for k in range(1, 19):
        bad = (3**k-1)//2
        assert bad == sum(comb(k, j)*2**(k-j) for j in range(1, k+1, 2))
        p = F(bad, 5**k)
        gap = -ln(1-p)[1]/k
        if k <= 8:
            assert gap > LIMIT
        else:
            assert -ln(1-p)[0]/k < F(78, 10**5)
        if k in (3, 5, 8):
            check_upper(f"Hard parity k={k}", gap, {3:1269119, 5:1310534, 8:1320408}[k])
        if k == 3:
            e = F(1, 20)
            assert e/(1-e) < p
            g = lower([(e, e/((1-e)*p)), (1-2*e, (1-2*e)/((1-e)*(1-p)))])/k
            check_upper("95 percent parity k=3", g, 1314200)
    print("Support signs through k=18 and analytic turnover at nine passed.")


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    assert F(78049131, 10**11) < LIMIT < F(78049132, 10**11)
    edge_prices()
    cycle_price()
    parity()


if __name__ == "__main__":
    main()
