"""Verify rates using rational enclosures, with no logarithm library."""

from fractions import Fraction as Q
from math import comb, isqrt

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")

SCALE = 10**24


def series(x):
    assert 1 <= x <= 2
    w = (x-1)/(x+1)
    assert 0 <= w <= Q(1, 3)
    return sum(2*w**j/j for j in range(1, 54, 2))


def ln(x, upper=False):
    x = Q(x)
    assert x > 0
    exponent = x.numerator.bit_length()-x.denominator.bit_length()
    if x < Q(2)**exponent:
        exponent -= 1
    main = exponent*series(Q(2))+series(x/Q(2)**exponent)
    # The first omitted power is 55. Bound the ratio by 1/9.
    tail = Q(9, 4*55*3**55)
    return main+(1+max(0, exponent) if upper else min(0, exponent))*tail


def root_hi(q):
    x = isqrt(q.numerator*SCALE*SCALE//q.denominator)
    y = Q(x+1, SCALE)
    assert (y-1/Q(SCALE))**2 <= q < y*y
    return y


def h_hi(p):
    assert 0 < p < 1
    return -p*ln(p)-(1-p)*ln(1-p)


def lower(x):
    q, r = divmod(int((10**10*x)//1), 10**10)
    assert q >= 0
    return f"{q}.{r:010d}"


L2 = ln(2, True)
DIFF = ln(Q(25, 24), True)/2
MU = Q(2, 5)+root_hi(Q(2, 25))
MU_LO = MU-Q(1, SCALE)
Z0 = ln(Q(5, 4))
assert DIFF < Q(".020411") and Z0 > Q(".22314")
assert ln(2) > 3*ln(Q(5, 4), True)
assert h_hi(Q(".001")) < Q(".008")
assert h_hi(Q(".126")) < Q(".379")
assert h_hi(Q(".063")) < Q(".236")


def finite():
    # Coefficients from the pattern count in words.py. Use a rational upper root.
    v = (9183232+1878016*root_hi(Q(2)))/(16*6*5**8)
    assert v < Q(".315711")

    def group(j):
        return Q(4**j+3**j-2**j, 5**j)

    def gap(n, rate):
        return (Q(".999")*(-ln(rate, True))-Q(".008")-L2)/n-DIFF

    gaps = {}
    for n in range(8, 36):
        if n in (8, 10):
            cost = v if n == 8 else v*group(2)
        else:
            k = (n+2)//3
            a, b = 3*k-n, n-2*k
            assert min(a, b) >= 0 and 2*a+3*b == n
            cost = group(2)**a*group(3)**b
        assert 0 < cost < 1
        gaps[n] = gap(n, cost)
    assert min(gaps, key=gaps.get) == 8
    assert min(gaps.values()) > Q(".0359")
    print("8 through 35, minimum at 8, gap above", lower(gaps[8]))
    print("At 10 with a repeated pair, gap above", lower(gaps[10]))


def volume(n, q, fraction, price):
    assert n*q == int(n*q)
    j = int((n+1)*q)
    mode = comb(n, j)*q**j*(1-q)**(n-j)
    assert (1-q)*mode/(1-2*q) < price
    assert h_hi(q) < fraction*ln(2)
    print("Volume coefficient below", price, "from", n, "at fraction", q)


def large():
    volume(36, Q(1, 18), Q(1, 3), Q(".296"))
    volume(500, Q(".11"), Q(1, 2), Q(".065"))
    # Worst rounding of the number of field bits on the high input.
    assert Q(".296")*8/Q(2)**6 < 1
    assert Q(".065")*10 < 1
    c = Q("1.001")
    assert (1-Q(1, 2**12))**-3 < c
    g = -ln(MU, True)-L2/3
    w = -ln(MU, True)-L2/2
    assert g > Q(".15044") and w > Q(".03491")
    assert -ln(MU_LO)-ln(2)/3 < Q(".151") < Z0
    # Use exact volumes at the four short exceptions to the tail estimate.
    gaps = {}
    for n in range(36, 40):
        k = (n+2)//3
        v = sum(comb(n, j) for j in range(1, n//18+1))
        p = 1-c*v*(Q(2)**-k + Q(2)**(k-n))
        a = ln(p)-ln(Q(4, 5)**n+c*2**k*MU**n, True)
        gaps[n] = (Q(".874")*a-Q(".379")-3*L2)/n-DIFF
        assert gaps[n] > Q(".0305")
    print("36 through 39, minimum at", min(gaps, key=gaps.get),
          "gap above", lower(min(gaps.values())))
    # At 40 or more, V / 2^(n/3) < .296 and 2k - n <= -12.
    assert 1-c*Q(".296")*(1+Q(1, 4096)) > Q(".70")
    assert Q("1.588")**3 > 4
    # (4/5)^n*exp(n*g) < .055 for n >= 40.
    assert 40*(Z0+ln(MU_LO)+ln(2)/3) > -ln(Q(".055"))
    assert (Q(".055")+c*Q("1.588"))/Q(".70") < Q("2.4")
    gap = Q(".874")*g-DIFF-(Q(".874")*ln(Q("2.4"), True)+Q(".379")+3*L2)/40
    assert gap > Q(".0304")
    print("From 40, order floor(n/18), gap above", lower(gap))
    # At 500 or more, d = n/2 - k is 3 or 5/2.
    for lo, hi in ((Q(8), Q(8)), (Q("5.656"), Q("5.657"))):
        assert lo == hi == 8 or lo*lo < 32 < hi*hi
        p = 1-c*Q(".065")*(hi+1/lo)
        assert p*lo > Q("3.50")
    assert 500*(Z0+ln(MU_LO)+ln(2)/2) > -ln(Q("1e-6"))
    # p >= 3.5/8, hence the zero-word term contributes at most 8e-6/3.5.
    assert (c+8*Q("1e-6"))/Q("3.50") < Q(".287")
    cost = Q(".937")*ln(Q(".287"), True)+Q(".236")+4*L2
    assert cost > 0
    gap = Q(".937")*w-DIFF-cost/500
    assert gap > Q(".0085")
    print("From 500, order floor(.11 n), gap above", lower(gap))
    assert g-DIFF > Q(".1300") and w-DIFF > Q(".0145")
    print("Limiting lower bounds with growing m, above", lower(g-DIFF), lower(w-DIFF))


if __name__ == "__main__":
    finite()
    large()
