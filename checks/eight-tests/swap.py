"""Fixed-point and exact checks for the first-position and marginal bounds."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise SystemExit("Checks require assertions.")

# Every fixed-point value stands for the corresponding integer divided by Q.
Q = 3 * 2**30 * 10**10
A = Q * 12 // 100
C = Q * 26 // 100


def up(a, b=Q):
    return -(-a // b)


def root(a, n):
    lo, hi = 0, 1 << up(a.bit_length(), n)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**n <= a:
            lo = mid
        else:
            hi = mid
    return lo


@cache
def weight(x):
    # (x^(7/6)+(1-x)^(7/6))^(6/7)
    t = sum(root(v**7 // Q, 6) for v in (x, Q - x))
    return root(Q * t**6, 7), 1 + root(Q * (t + 2)**6, 7)


def small_log(a, b):
    assert b <= a <= 2*b
    lo, hi = (a-b)*Q//(a+b), up((a-b)*Q, a+b)
    s, t = lo, hi
    lower, upper = 0, 1
    for k in range(1, 43, 2):
        lower += 2*s//k
        upper += up(2*t, k)
        s, t = (s*lo*lo//Q**2, up(t*hi*hi, Q**2))
    return lower, upper


assert 2*Q*9 < 43 * 8 * 3**43
L2, U2 = small_log(2, 1)


def log_hi(a, b):
    assert a > 0 and b > 0
    t = 0
    while a < b:
        a *= 2
        t -= L2
    while a > 2*b:
        b *= 2
        t += U2
    return t + small_log(a, b)[1]


@cache
def k_hi(x):
    if x == 0:
        return 0
    return up(x*log_hi(Q, 2*x) + (Q-x)*log_hi(Q, Q-x))


@cache
def positive_exp(x):
    assert 0 <= x <= Q
    # exp(3x/175), exponent below 1/50
    lower = u = lo = Q
    hi = Q + 1
    for i in range(1, 12):
        lower = lower*3*x//(175*Q*i)
        u = up(u*3*x, 175*Q*i)
        lo += lower
        hi += u
    return lo, hi


assert 2*Q < 50**12 * factorial(12)


def main_cell(lo, hi):
    # The unperturbed triple, with p1 = p2 = (1-x)/2.
    a0, a1 = weight(hi)[0], weight(lo)[1]
    t0, t1 = positive_exp(lo)[0], positive_exp(hi)[1]
    f0 = Q**2 // positive_exp(Q-lo)[1]
    f1 = up(Q**2, positive_exp(Q-hi)[0])
    d0, d1 = t0-f1, t1-f0
    low = [a0+d0]*2 + [a0-d1] + [2*f0-a1+d0]*2
    high = [a1+d1]*2 + [a1-d0] + [2*f1-a0+d1]*2
    m0, m1 = sum(low)//5, up(sum(high), 5)
    dl = [13*(Q-hi)//100]*2 + [26*lo//100, 0, 0]
    du = [up(13*(Q-lo), 100)]*2 + [up(26*hi, 100), 0, 0]
    # Center the vector by the uniform mean of u + .26p.
    lower = [a+b-m1-C//5 for a, b in zip(low, dl)]
    upper = [a+b-m0-C//5 for a, b in zip(high, du)]
    if lower[2] < -8*Q//100:
        return False
    var = up(sum(max(a*a, b*b) for a, b in zip(lower, upper)), 5*Q)
    return (7*(Q-m1) - up(5*var, 2) - 18*Q//10000
            - up(276*k_hi(hi), 1000) > -8*Q//1000)


def tail_cell(lo, hi):
    return (645*2*98*(Q-weight(lo)[1]) - 6000*hi
            - 13800*k_hi(hi) > -17*Q)


def cover(fn, end):
    def cut(lo, hi):
        if fn(lo, hi):
            return 1
        assert hi > lo+1 and (lo+hi) % 2 == 0
        mid = (lo+hi)//2
        return cut(lo, mid) + cut(mid, hi)
    return cut(0, end)


def arithmetic():
    # Check the range, Taylor bound and derivative constants.
    assert 90**7 * 2 < 100**7 < 91**7 * 2
    assert positive_exp(Q)[1] < 1018*Q//1000
    assert F(1, 1)/F(1018, 1000) > F(98, 100)
    assert (F(934, 1000)**6 < F(2, 3)
            and F(833, 1000)**6 > F(1, 3))
    assert 2*F(98, 100)*F(18, 100) > F(26, 100)
    assert (F(8, 100) + (F(26, 100)-2*F(98, 100)*F(1, 10))/3
            < F(11, 100))
    assert F(49, 22)/(1-F(7, 11)*F(44, 100)/3) < F(5, 2)
    assert F(5, 2)*F(2, 5)*F(26, 100)**2 < F(552, 1000)
    print("Triple and tail intervals", cover(main_cell, Q//3),
          cover(tail_cell, Q//4))

    # Marginal entropy. Concavity over each interval puts the minimum
    # entropy at an endpoint, while the proposed minorant decreases.
    def entropy(i):
        w = [40000+2*i, 35000+i//2, 25000-5*i//2]
        if i >= 10000:
            w = [40000+2*i, 60000-2*i]
        assert min(w) >= 0 and sum(w) == 100000
        return -up(sum(t*log_hi(t, 100000) for t in w if t), 100000)

    prev = entropy(0)
    for i in range(0, 30000, 10):
        cur = entropy(i+10)
        assert min(prev, cur) > 108*Q//100 - 12*i*Q//10**6 - 29*i*i*Q//10**10
        prev = cur

    gap = F(6244, 10**6)
    assert 8*(6*log_hi(5, 2)+5*log_hi(1, 3))*10**6 < 6*6244*Q
    eps = F(19755, 10**6)
    assert eps**2 > gap/16
    assert F(75, 100) + F(5, 2)*eps < F(79939, 10**5)
    assert F(108, 100) - F(12, 10)*eps - 29*gap/16 > F(10449, 10000)
    assert 2*F(56, 1000)**2 > gap
    print("Mean top two below .79939, mean marginal entropy above 1.0449")

    rhs = (-8*(100000*log_hi(2, 5) + 27600*U2)
           - (7*14644+8680)*Q//10 - up(12*6244*Q, 10))
    assert 72400*log_hi(2330, 1) < rhs
    # Enclose the threshold itself from above, using the other log directions.
    rhs_hi = (8*(100000*log_hi(5, 2) - 27600*L2)
              - (7*14644+8680)*Q//10 - 12*6244*Q//10)
    assert 72400*log_hi(1, 2331) < -rhs_hi
    print("Bank effective size above 2330 at .006244 nats")


def controls():
    # Three-name control. Other seven uniform pair positions factor out.
    edges = tuple(combinations(range(5), 2))
    p = [F(t, 200) for t in (89, 89, 22, 0, 0)]
    joint = [sum(p[x]/20 for a in edges if x in a) for x in range(5)]
    assert sum(joint) == F(1, 5) and [5*v for v in joint] == p
    assert (1+2*sum(p[:2]))/5 == F(556, 1000)
    print("Three-name posterior at probability .2, uniform comparison .556")

    # A complete eight-position protocol. Choose one of two reply
    # shapes at once, including on all null inputs and reports.
    def side(a, flag):
        x = max(a)
        spare = min(set(range(5)) - set(a))
        return (x, spare) if flag else (x,)

    for a, flag in product(edges, range(2)):
        assert len(set(a).intersection(side(a, flag))) == 1

    # For active edges the balanced side must be common at both
    # orientations and across the two pair words on the positive row.
    def cut(a, flag):
        if flag and a in ((0, 4), (2, 4)):
            return (4, 3)
        return side(a, flag)

    for a, flag in product(edges, range(2)):
        assert len(set(a).intersection(cut(a, flag))) == 1

    rows = {}
    histories = 0
    for j, wt in ((0, F(1, 4)), (2, F(3, 4))):
        a = ((j, 4),)*2 + ((3, 4),)*6
        for bits in product(range(2), repeat=8):
            x = tuple(pair[b] for pair, b in zip(a, bits))
            e = tuple(pair[1-b] for pair, b in zip(a, bits))
            s = int(x[:2] in ((0, 0), (2, 2)))
            for flag, q in enumerate((F(1, 3), F(2, 3))):
                r = tuple(cut(g, flag) for g in a)
                rows.setdefault((e, s, r), {})[x] = wt*q/256
                histories += 1
    assert histories == 1024
    assert sum(sum(row.values()) for row in rows.values()) == 1
    acc = [[0, 0, 0] for _ in range(2)]
    L = {2, 3, 4}
    for (e, s, r), row in rows.items():
        if not s:
            continue
        den = sum(row.values())
        for x, w in product(row, repeat=2):
            mass = row[x]*row[w]/den
            b = {e[1], w[1]}
            assert len(b) == 2
            event = sum(z in L and (x[1] not in L or x[1] == z)
                        for z in b) * F(1, 2)
            drift = (int(b <= L and x[1] not in L)
                     - int(len(b & L) == 1 and x[1] in L-b))
            for i in range(1 + (x[0] == 0)):
                for k, t in enumerate((1, event, drift)):
                    acc[i][k] += mass*t
    assert acc == [[F(1, 4), F(1, 8), 0],
                   [F(1, 16), F(7, 128), F(3, 64)]]
    print(histories, "positive histories, event 1/2 vs 7/8, drift 0 vs 3/4")


if __name__ == "__main__":
    arithmetic()
    controls()
