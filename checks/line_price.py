"""An alternative directed check of the five-valued line bound, with no fit."""

from fractions import Fraction as F
from itertools import product


def check_masses(k, c, factors, cap):
    # Scale the five-cycle adjacency by 10^10. Its off-diagonal
    # entries use products of the positive integers in factors.
    d = F(51, 14)
    t = (d-k)*c
    u = 10**5
    assert 2236068**2 > 5*10**12
    root = F(2236068, 10**6)

    def ceiling(value):
        # Smallest upper grid value for value^(51/14).
        left, right = 0, 4000*10**9
        num = value.numerator**51 * 10**126
        den = value.denominator**51
        while right-left > 1:
            middle = (right+left)//2
            if middle**14*den > num:
                right = middle
            else:
                left = middle
        assert right**14*den > num
        return F(right, 10**9)

    lucas = 2*ceiling((root-1)/2) + 2*ceiling((root+1)/2)
    masses = [F(1), (ceiling(F(2))+lucas)/5, (ceiling(F(3))+lucas)/5, (ceiling(F(4))+4)/5]
    for z, target in zip(factors, masses):
        p, q = (2*t).as_integer_ratio()
        assert F(z, u)**p >= target**q

    # Positive leading minors of L*I minus the weighted cycle.
    # The final determinant includes both oriented full cycles.
    limit = cap * u**2 // 1000
    for cuts in product(range(4), repeat=5):
        a = [factors[cuts[j]]*factors[3-cuts[(j+1) % 5]] for j in range(5)]
        minors = [1, limit]
        for r in a[:-1]:
            minors.append(limit*minors[-1]-r*r*minors[-2])
        assert min(minors) > 0
        middle = limit*(limit*limit-a[1]**2-a[2]**2)
        det = minors[-1]-a[-1]**2*middle-2*a[0]*a[1]*a[2]*a[3]*a[4]
        assert det > 0
    # 1/10^5 in the inputs leaves more than enough room.
    def bounds(z):
        assert 1 < z < 7
        v = F(z-1, z+1)
        s = 2*sum(v**j/j for j in range(1, 201, 2))
        return s, s+2*v**201/(201*(1-v*v))

    penalty = bounds(5)[1]-F(k+1, 2)*bounds(2)[0]
    margin = d*bounds(6)[0]/2-c*penalty-t*bounds(F(cap, 2000))[1]
    assert margin > F(18, 100)
    print("k", k, "1024 cut patterns, integer lower bound in millionths",
          margin*10**6 // 1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_masses(1, F(63, 100), [100000, 160930, 217620, 283160], 9005)
    check_masses(2, F(101, 100), [100000, 161195, 218205, 284175], 9063)
