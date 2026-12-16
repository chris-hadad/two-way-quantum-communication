"""Directed scalar join for the two light-edge regions."""
from fractions import Fraction as F
from functools import lru_cache
from run import blend, records


@lru_cache(None)
def ln(x):
    if x < 1:
        low, high = ln(1/x)
        return -high, -low
    if x > 3:
        a, b = ln(x/2)
        c, d = ln(F(2))
        return a+c, b+d
    q = (x-1)/(x+1)
    assert 0 <= q <= F(1, 2)
    lo = 2*sum(q**j/j for j in range(1, 96, 2))
    return lo, lo+2*q**97/(97*(1-q*q))


def rounded(x, up=False):
    unit = 10**18
    v = -(-x*unit//1) if up else x*unit//1
    return ("-" if v < 0 else "")+f"{abs(v)//unit}.{abs(v)%unit:018d}"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    alpha, eps, gamma = F(105, 1000), F(34, 10000), F(1, 4)
    assert eps == (1+alpha)/325 and (1+alpha)/F(117, 100) == F(17, 18)
    C = ln(F(5, 2))
    c = [5*z/6 for z in ln(F(3))]
    ln2 = ln(F(2))[0]
    M = 1+alpha+gamma
    limit = M*(C[1]-c[0])
    worst = {"A": [], "B": []}
    for n, (_, _, left, right, pts) in enumerate(records(), 1):
        for lo, hi in zip(pts, pts[1:]):
            if lo >= 300000:
                continue
            region = "A" if hi <= 250000 else "B"
            assert (0 <= lo < hi <= 250000 or 250000 <= lo < hi <= 300000)
            old = None
            for x in (lo, hi):
                r, e = [F(v, 27_000_000) for v in blend(left, right, x, 0)[:2]]
                ell = F(830, 10**6)-F(27*x, 250000*10**6) if region == "A" else F(8, 10000)
                delta = (1+alpha)*e-ell
                if old:
                    assert r >= old[0] and delta <= old[1]
                old = r, delta
                floor = (limit-r*(1+alpha)*e)/(1-r)
                gap = (ell+r*delta-limit)/(M+eps)
                assert gap > 0
                worst[region].append((floor, gap, ell-floor))
                print(region, n, x, "need <=", rounded(floor, True), "gap >=", rounded(gap))
    for region, cases in worst.items():
        price = max(v[0] for v in cases)
        gap = min(v[1] for v in cases)
        room = min(v[2] for v in cases)
        assert gap > F(69, 10**8)
        ebits = (c[1]-gap)/ln2
        print(region, "constant need <=", rounded(price, True), "price room >=", rounded(room),
              "gap >=", rounded(gap), "ebits <=", rounded(ebits, True),
              "five slope <=", rounded(2*ebits/5, True),
              "eight slope <=", rounded(ln(F(3))[1]/(8*ln2)+ebits/4, True))
    # A price of .000812 throughout would already fail just below the .01 join.
    u = F(9990-6200, 10000-6200)
    e = (2235-88*u)/10**6
    rho = (149000+8000*u)/10**6
    need = (M*(C[0]-c[1])-rho*(1+alpha)*e)/(1-rho)
    assert need > F(812, 10**6)
    print("at .00999 band 4 needs at least", rounded(need))
