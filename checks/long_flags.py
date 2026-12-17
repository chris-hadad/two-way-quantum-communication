"""Five direct contrast bounds for 25 or more flags. See Appendix H."""
from fractions import Fraction as F
from functools import cache
from math import isqrt

import three_answers as engine

if not __debug__:
    raise SystemExit("Enable assertions")

inputs = engine.inputs

J = F(30007, 10000)
RATE = F(781, 10**6)
RHO = F(99494, 100000)
# m, first, last, K times 10^4. Use only the listed score and mixture from each row.
CASES = ((24, 25, 29, 339), (30, 30, 41, 290), (42, 42, 69, 170),
         (70, 70, 164, 440), (165, 165, 234, 500))
Q = 1 << 80
T = 1 << 20


def lower(t, d):
    """Minimum normalized price at exp(z)=t/Q. Round down in units of Q."""
    a, b = t*t+d*Q*Q, (3+2*d)*Q*Q
    if a <= b:
        return isqrt(10*a*Q**4 // (b*(Q+t)**2))
    return isqrt(10*(a+b)**2*Q**4 // (4*b*b*(Q+t)**2))


def bridge(left, right):
    """Harmonic interpolation of the two ratios. All comparisons are exact."""
    a, b, u = left
    c, d, v = right
    assert min(a, b, u, c, d, v) > 0 and a+b >= u and c+d >= v
    lo, hi = (a+b-u)*c*d*u, (c+d-v)*a*b*v
    mid = a*c*(b*v+d*u) + b*d*(a*v+c*u) - (c*b+a*d)*u*v
    return mid >= 0 or mid*mid <= 4*lo*hi


def direct(m, first, last, fee):
    row = next(r for r in inputs() if r["m"] == m)
    assert m <= first <= last and 0 < F(row["cap"]) < F(fee, 10000)
    engine.configure(row, 32)
    engine.check_identity()
    nbern, nscalar = engine.positive(), engine.scalar()
    base = engine.Q
    assert base % (8*T*T) == 0 and engine.H == 10**9
    mix = engine.ALPHA // 10
    assert 10*mix == engine.ALPHA and 0 < mix < 10**8
    coeff = engine.COEF
    assert len(coeff) == 23 and coeff[0] > 0
    if m == 24:
        # Four contrasts tending to infinity and twenty zero contrasts.
        # The scale-unconstrained alternative to the second piece fails.
        relaxed = F(fee, 10000) * (4*F(mix, 10**8) + (1-F(mix, 10**8))*F(2, 3)**2*F(7, 6)**10)
        assert F(sum(coeff), 10**9) > relaxed
    gaps = [F(row["c"]) - J*F(fee, 10000)*RHO**(n-m) - n*RATE for n in (first, last)]
    assert min(gaps) > F(78, 10**6)
    root = isqrt(22*Q**2)-Q  # minimum at sqrt(22)-1 for the second price
    unit = Q**(m-1)

    @cache
    def interval(lo, hi):
        """Upper powers of all angular factors and lower powers of the two prices."""
        assert 0 <= lo <= hi <= 2*T
        x, y = (lo*base)//T, (hi*base)//T
        s = engine.exp_bounds(x)[0]*Q//base
        t = 1 + engine.exp_bounds(y)[1]*Q//base
        assert Q <= s <= t
        p = lower(s, 1)
        if s > root:
            q = lower(s, 6)
        elif t <= root:
            q = lower(t, 6)
        else:
            q = isqrt(10*root**2//225)
        if lo == hi:   # the additional interval [2, infinity)
            assert lo == 2*T and s > root
            powers = (Q,)*len(coeff)
        else:
            values = []
            for j, (a, b) in enumerate(zip(engine.cosines(x), engine.cosines(y))):
                chord = j*j*(hi-lo)**2*base // (8*T*T)
                c = min(base, max(a[1], b[1])+chord)
                sub = 2*t*Q**3*(base-c) // (base*(Q+t)**2)
                h = min(Q, 1+isqrt(Q**2-sub))
                values.append((h**m+unit-1)//unit)
            powers = tuple(values)
        return powers, p**m//unit, q**m//unit

    def sums(point):
        h, a, b = point
        assert len(h) == len(coeff) and h[0] == Q and a > 0 and b > 0
        # The two summands of the right side, then the left, in common units.
        return fee*mix*a, fee*(10**8-mix)*b, sum(g*x for g, x in zip(h, coeff))*1000

    def cover(x, y, left, right, depth):
        if left[0]+left[1] < left[2] or right[0]+right[1] < right[2]:
            return False
        if bridge(left, right):
            return True
        if depth >= 12:
            return False
        h = tuple(min(Q, isqrt(a*b)+1) for a, b in zip(x[0], y[0]))
        z = h, isqrt(x[1]*y[1]), isqrt(x[2]*y[2])
        center = sums(z)
        return (cover(x, z, left, center, depth+1)
                and cover(z, y, center, right, depth+1))

    work = [(0, 2*T, 0, 2*T), (0, 2*T, 2*T, 2*T), (2*T, 2*T, 2*T, 2*T)]
    accepted = visited = 0
    while work:
        begin, r, x, y = work.pop()
        visited += 1
        assert visited <= 150000
        a, b = interval(begin, r), interval(x, y)
        if cover(a, b, sums(a), sums(b), 0):
            accepted += 1
        elif begin == x and r == y:
            # Split the diagonal square into four. Two rectangles agree by symmetry.
            assert r-begin >= 2
            mid = (begin+r)//2
            work.extend(((begin, mid, begin, mid), (begin, mid, mid, r), (mid, r, mid, r)))
        else:
            if r-begin < y-x:
                begin, r, x, y = x, y, begin, r
            assert r-begin >= 2
            mid = (begin+r)//2
            work.extend(((begin, mid, x, y), (mid, r, x, y)))
    print("Length range", first, last, "prefix", m, "score", nbern, nscalar,
          "rectangles", accepted, "of", visited, "slack in billionths", int(min(gaps)*10**9))


def main():
    # Strong endpoint tests can miss a failed midpoint.
    assert not bridge((400, 1, 100), (1, 400, 100))
    assert bridge((2, 3, 5), (4, 6, 10))
    assert 10*RHO**2 > 5 and (10*RHO**2-5)**2 > 24
    assert F(5, 2)**6 < 3**5*(1+6*RATE+18*RATE**2)
    assert [n for _, begin, r, _ in CASES for n in range(begin, r+1)] == list(range(25, 235))
    for case in CASES:
        direct(*case)
    beta = RHO/(1-RATE/2)
    assert 0 < beta < 1 and J*beta**235 < 1
    print("Direct two-price comparison from 25 and geometric tail from 235 passed")


if __name__ == "__main__":
    main()
