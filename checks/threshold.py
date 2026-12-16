"""An explicit deterministic yes-or-no report. Python 3, assertions enabled.

See damping/threshold.md for the probability model and rounding proof. All decisions
use integers and rational arithmetic. The normal approximation is not used.
"""

import sys
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, factorial, lcm, prod

M = 2_400_000_000
GROUPS = 13
THRESHOLD = 676
LAST = 180
T = F(1, 12000)
W = F(64, 12037)
Z = (1-W)/27
GAMMA = F(19, 100)
STEP = 500
END = (LAST+1)*STEP - STEP//2 - 1
Q = 10**52
SITES = range(5)
MARK = (1, -1, 0, 0, 0)
PAIRS = tuple(combinations(SITES, 2))


def up(value):
    return -((-value)//1)


def log_unit(q):
    assert 1 <= q <= 2
    x = (q-1)/(q+1)
    a = 2*sum(x**k/k for k in range(1, 122, 2))
    b = a+2*x**123/(123*(1-x*x))
    return (a*Q)//1, up(b*Q)


LN2 = log_unit(F(2))


@cache
def log_interval(x):
    """Bounds on Q ln(x) via binary reduction, also for x below one."""
    assert isinstance(x, F) and x > 0
    if x < 1:
        low, high = log_interval(1/x)
        return -high, -low
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if 1 << k > x:
        k -= 1
    low, high = log_unit(x/(1 << k))
    return low+k*LN2[0], high+k*LN2[1]


def crossing():
    """Check the signed densities on every three-pair word."""
    counts = Counter()
    for cut in product(PAIRS, repeat=3):
        sizes = tuple(sum(i < 2 for i in pair) for pair in cut)
        if sizes not in ((0,)*3, (1,)*3):
            continue
        sign = prod(sum(MARK[i] for i in pair) for pair in cut)
        options = [[e for e in PAIRS if len(set(e) & set(g)) == 1] for g in cut]
        assert all(len(g) == 6 for g in options)
        for a in product(*options):
            counts[a, sign] += 1
    for a in product(PAIRS, repeat=3):
        v = prod(MARK[i]+MARK[j] for i, j in a)
        main = counts[a, 0]*(1-W)/27
        old = main + sum(counts[a, b] for b in (-1, 1))*W/216
        assert old > 0
        for b in (-1, 1):
            assert main + counts[a, b]*W/108 == old*(1+b*T*v)


def group_steps():
    """A representative of each cut orbit, with the full orientation law."""
    step, other, score, overlap, rare_mark = (Counter() for _ in range(5))
    shapes = [((3, 4),)*3, ((0, 4),)*3, ((0, 4), (0, 4), (1, 4))]
    log_side = log_interval(F(3, 2))
    for kind, cut in enumerate(shapes):
        mass = (1-W, W/2, W/2)[kind]/1728
        plus = (1-W, W, F(0))[kind]/1728
        pairs = [list(product(g, sorted(set(SITES)-set(g)))) for g in cut]
        for a in product(*pairs):
            v = prod(MARK[i]+MARK[j] for i, j in a)
            changed = mass*(1+T*v)
            price = log_interval(1+T*v)[1]
            for order in product(range(2), repeat=3):
                u = prod(MARK[e[o]] for e, o in zip(a, order))
                z = v if not kind and not any(order) else 0
                step[u] += changed
                other[u] += plus
                overlap[u] += mass*(1-T*T*v*v/2)
                score[u] += ((changed-plus)*sum(order)*log_side[changed < plus]
                             - changed*price)
                rare_mark[u, z] += changed
    assert sum(step.values()) == 1 and step == other
    assert all(rare_mark[u, z] == 0 for u in (-1, 1) for z in (-1, 1))
    assert all(rare_mark[0, z] == Z*(1+z*T)/2 for z in (-1, 1))
    assert set(score) == {-1, 0, 1}
    return step, overlap, {u: cost//1 for u, cost in score.items()}


def moments(even, odd, degree):
    """Upper raw moments from a coefficientwise exponential majorant."""
    out = [1]
    for i in range(1, degree+1):
        out.append(sum(comb(i-1, j-1)*out[i-j]*(odd if j % 2 else even)
                       for j in range(1, i+1)))
    return out


def row_terms(a0):
    # On a reference row let y=.19 (sum of marks)^2 / (M Z).
    # Use y-y^81/81! in the exponent.
    scale = GAMMA/(M*Z)
    clean = moments(up(M*Z), 0, 160)
    upper = sum(scale**i*clean[2*i]/factorial(i) for i in range(81))
    # At most M nonzero opportunities given the actual triple marks.
    d = M*Z/a0
    shifted = moments(up(d), up(d*T), 162)
    tail = scale**81*shifted[162]/factorial(81)
    assert 0 < tail < F(1, 10**15)
    assert 1 < upper < F(13, 10)
    return log_interval(upper)[1]+up(Q*tail)


def upper_power(value, n):
    x, y = up(Q*value), Q
    while n:
        if n & 1:
            y = (x*y+Q-1)//Q
        x = (x*x+Q-1)//Q
        n //= 2
    return y


def ratios(left, middle, right, n, cap, top):
    # The (j+1)-to-j ratio is nonnegative. Before recursion use the
    # upper bound at top obtained by dropping it in the denominator.
    assert 0 < left and 0 < middle and 0 < right and cap < top < n
    lo, hi = 0, 0
    strip = [None]*(cap+1)
    for j in range(top, 0, -1):
        u = (n-j+1)*right*Q*Q
        b, c = j*middle*Q, (n+j+1)*left
        if j == top:
            hi = u//b+1
        else:
            lo, hi = u//(b+c*hi), u//(b+c*lo)+1
        if j <= cap:
            strip[j] = lo, hi
    low, high = Q, Q
    for j in range(1, cap+1):
        a, b = strip[j]
        low, high = low*a//Q, high*b//Q+1
        strip[j] = low, high
    return strip


def walk(steps, n, overlap=False):
    mass = sum(steps.values())
    assert 0 < mass <= 1 and (overlap or mass == 1)
    cap, top = 168000, 190000
    assert END+2 < cap
    # Tail beyond cap is < 10^-46 under the normalized law.
    for sign in (-1, 1):
        factor = sum(v*F(1001, 1000)**(sign*j) for j, v in steps.items())/mass
        assert n*(factor-1)-cap*F(1999, 2*10**6) < -112
    assert 2*F(3, 8)**112 < F(1, 10**46)
    den = lcm(*(x.denominator for x in steps.values()))
    a, b, c = [int(steps[i]*den) for i in (-1, 0, 1)]
    tails = [ratios(a, b, c, n, cap, top), ratios(c, b, a, n, cap, top)]
    lower = Q + sum(low for col in tails for low, _ in col[1:])
    upper = Q + sum(h for col in tails for _, h in col[1:])
    assert (upper-lower)*10**32 < lower
    weight = upper_power(mass, n)
    assert overlap or weight == Q
    out = []
    for j in range(-END-1, END+2):
        low, h = tails[j < 0][abs(j)] if j else (Q, Q)
        out.append((0 if overlap else low*(Q-Q//10**46)//upper, h*weight//lower+1))
    return out


def bins():
    a, b, cost = group_steps()
    normalize = row_terms(a[0])
    full = walk(a, M)
    one = walk(a, M-1)
    two = walk(a, M-2)
    match = walk(b, M, overlap=True)
    gain = [0]*(LAST+1)
    low, high = [0]*(LAST+1), [0]*(LAST+1)
    positive = LN2[0]-normalize
    assert positive > 0
    # Each cost is in units 1/Q. Weighted scores are in units 1/Q^2.
    factor = GAMMA*(M-1)*Z*T*T
    for i in range(1, len(full)-1):
        j = (abs(i-END-1)+STEP//2)//STEP
        lo, hi = full[i]
        low[j] += lo
        high[j] += hi
        s = M*sum(v*one[i-u][v < 0] for u, v in cost.items())
        s += positive*lo-LN2[1]*match[i][1]
        s += (Q*GAMMA*one[i][0]+Q*factor*two[i][0])//1
        gain[j] += s
    assert sum(low) <= Q and sum(low)*10**15 > (10**15-1)*Q
    assert sum(high)-sum(low) < Q//10**32
    return low, high, gain


def saturate(a, b, ceil):
    assert min(a) >= 0 and min(b) >= 0
    out = [0]*(THRESHOLD+1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[min(i+j, THRESHOLD)] += x*y
    return [(v+(Q-1 if ceil else 0))//Q for v in out]


def total(low, high, gain):
    left, right = [Q], [Q]
    for _ in range(GROUPS-1):
        left = saturate(left, low, False)
        right = saturate(right, high, True)
    p = saturate(left, low, False)[-1]
    q = saturate(right, high, True)[-1]
    assert 0 < p <= q < Q
    # A positive shift keeps every convolution coefficient monotone.
    shift = 6
    tilted = [z+shift*x*Q for z, x in zip(gain, low)]
    assert min(tilted) >= 0
    part = sum(sum(left[THRESHOLD-j:])*z for j, z in enumerate(tilted))
    payment = F(GROUPS*(part-shift*q*Q**2), Q**3)
    # The derivative of p ln p - p is negative on (0,1).
    floor = payment+F(q*(log_interval(F(q, Q))[0]-Q), Q**2)
    return F(p, Q), F(q, Q), floor


def groups(low, high, score, lo, hi):
    """Rounded diagnostics for the paper, using lower grid data and retained bins."""
    tail = [Q]
    for _ in range(GROUPS-1):
        tail = saturate(tail, low, False)
    print("Score interval, original and yes percentages, score contribution (rounded)")
    for start in range(0, 101, 20):
        end = LAST+1 if start == 100 else start+20
        events = range(start, end)
        other = {j: sum(tail[THRESHOLD-j:]) for j in events}
        original = F(sum(low[start:end]), Q)
        chosen = F(sum(low[j]*other[j] for j in events), Q**2)/lo
        weight = F(GROUPS*sum(score[j]*other[j] for j in events), Q**3)/lo
        print(f"{start:3}-{end-1:<3} {float(100*original):7.3f}"
              f" {float(100*chosen):7.3f} {float(weight):8.3f}")
    assert F(sum(high)-sum(low), Q) < F(1, 10**32)
    assert 0 < hi-lo < F(1, 10**32)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    crossing()
    print("Checked the two signed priors on 1000 pair words", flush=True)
    rows = bins()
    print("Checked the four large powers and 181 score bins", flush=True)
    lo, hi, gain = total(*rows)
    if sys.argv[1:] == ["--groups"]:
        groups(*rows, lo, hi)
    elif sys.argv[1:]:
        raise SystemExit("Only --groups is supported")
    print("Yes probability within", int(lo*10**20), up(hi*10**20), "in units of 1e-20")
    print("Gain at least", gain*10**20//1, "in units of 1e-20 nats")
    assert GROUPS*3*M == 93_600_000_000 and THRESHOLD == 676 and LAST == 180
    assert F(101310939, 10**20) < lo <= hi < F(101310940, 10**20)
    assert gain > F(108, 10**15)

    # A separate finite concentration comparison for this deterministic bit.
    n = GROUPS*3*M
    assert n % 3 == 0 and 3**3*(1+T) < 4**3*(1-T)
    repeats, extra = 10**52, F(5, 10**14)
    slack = F(8, 10**14)
    assert (gain-extra)*Q > LN2[1]*(slack+F(1, repeats))
    assert 2*repeats*slack**2 > 1000*(2*n)**2
    assert hi*log_interval(F(3, 2))[1] < F(593, 10**15)*LN2[0]
    print("Deterministic bit concentration and separate rate ceiling checked")


if __name__ == "__main__":
    main()
