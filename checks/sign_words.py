"""Two deterministic sign tests. See damping/sign-words.md for the proof.

Run python3 -BS checks/sign_words.py with Python 3.10 or later.
"""

from collections import Counter
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt, lcm, prod

if not __debug__:
    raise SystemExit("Enable assertions for the sign-word checks")

LOW = Context(prec=55, rounding=ROUND_FLOOR)
HIGH = Context(prec=55, rounding=ROUND_CEILING)
SIGNS = (-1, 1)
STEPS = (-1, 0, 1)


class Interval:
    """Outward endpoints, including for quantities of either sign."""

    def __init__(self, lo, hi=None):
        if isinstance(lo, Q):
            assert hi is None
            n, d = Decimal(lo.numerator), Decimal(lo.denominator)
            lo, hi = LOW.divide(n, d), HIGH.divide(n, d)
        self.lo = Decimal(lo)
        self.hi = self.lo if hi is None else Decimal(hi)
        assert self.lo.is_finite() and self.hi.is_finite() and self.lo <= self.hi

    def __add__(self, other):
        b = interval(other)
        return Interval(LOW.add(self.lo, b.lo), HIGH.add(self.hi, b.hi))

    __radd__ = __add__

    def __neg__(self):
        return Interval(self.hi.copy_negate(), self.lo.copy_negate())

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) - self

    def __mul__(self, other):
        b = interval(other)
        ends = tuple(product((self.lo, self.hi), (b.lo, b.hi)))
        return Interval(min(LOW.multiply(x, y) for x, y in ends),
                        max(HIGH.multiply(x, y) for x, y in ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = interval(other)
        assert b.lo > 0
        return self * Interval(LOW.divide(1, b.hi), HIGH.divide(1, b.lo))

    def __rtruediv__(self, other):
        return interval(other) / self

    def enclose(self, function):
        # These increasing functions round to nearest. Step out on both sides.
        return Interval(LOW.next_minus(function(self.lo)), HIGH.next_plus(function(self.hi)))

    def log(self):
        assert self.lo > 0
        return self.enclose(LOW.ln)

    def exp(self):
        return self.enclose(LOW.exp)

    def sqrt(self):
        assert self.lo > 0
        return self.enclose(LOW.sqrt)


def interval(x):
    return x if isinstance(x, Interval) else Interval(x)


def two_flags(w):
    """Enumerate all oriented crossings under both signs and the neutral law."""
    f = (1, -1, 0, 0, 0)
    pairs = tuple(combinations(range(5), 2))
    t = w/(16-7*w)
    cuts = {}
    for r in product(pairs, repeat=2):
        chi = prod(sum(f[x] for x in side) for side in r)
        if chi:
            cuts[r] = w/36, chi
        elif all(side[0] >= 2 for side in r):
            cuts[r] = (1-w)/9, 0
    assert len(cuts) == 45
    joint = {s: Counter() for s in SIGNS}
    change = {s: Counter() for s in SIGNS}
    control = Counter()
    for a in product(pairs, repeat=2):
        v = prod(sum(f[x] for x in pair) for pair in a)
        compatible = {r: data for r, data in cuts.items()
                      if all(len(set(b) & set(c)) == 1 for b, c in zip(a, r))}
        base = sum(b for b, chi in compatible.values())
        for s in SIGNS:
            signed = sum(b*(1+s*chi) for b, chi in compatible.values())
            assert signed == base*(1+s*t*v) > 0
            for x in product(*a):
                u = s*prod(f[i] for i in x)
                joint[s][u, s*v] += signed/144
                for r, (b, chi) in compatible.items():
                    large = sum(i not in c for i, c in zip(x, r))
                    change[s][u] += b*(s*t*v-s*chi)*large/144
                    if r == ((2, 3),)*2 and all(2 in pair and i != 2 for pair, i in zip(a, x)):
                        # Both opposite signs, threshold 1, losses (2,2).
                        control[abs(u)] += b*(1+s*chi)/(2*144)
    assert control == {0: (1-w)*5/1296, 1: (1-w)*4/1296}
    assert joint[-1] == joint[1] and sum(joint[1].values()) == 1
    assert change[-1] == change[1] and sum(change[1].values()) == 0
    joint = joint[1]
    p = {u: sum(joint[u, v] for v in STEPS) for u in STEPS}
    assert p[1]+p[-1] == (1-w)/9 + 25*w/144
    g = {u: (change[1][u]/p[u])*interval(Q(3, 2)).log() for u in STEPS}
    h = {u: sum((joint[u, v]/p[u])*interval(1+t*v).log() for v in STEPS) - g[u]
         for u in STEPS}
    return t, joint, p, g, h


def basis(n, threshold, cap, p, second, ctx):
    """One nonnegative boundary sequence, rounded throughout in one direction."""
    den = lcm(*(q.denominator for q in p.values()))
    a, b, c = (int(den*p[u]) for u in (1, 0, -1))
    assert min(a, b, c) > 0 and a+b+c == den
    add, mul, div = ctx.add, ctx.multiply, ctx.divide
    ratio = div(c, a)
    here, nxt = Decimal(1-second), Decimal(second)
    pos = neg = high = Decimal(0)
    tail = {}
    for k in range(cap, 0, -1):
        pos = add(pos, here)
        neg = mul(ratio, add(neg, here))  # sum of (c/a)^k times the positive side
        if k >= threshold-1:
            high = add(high, here)
            if k <= threshold+1:
                tail[threshold-k] = high
        numerator = add(mul(k*b, here), mul((n+k+1)*c, nxt))
        here, nxt = div(numerator, (n-k+1)*a), here
    return add(add(pos, neg), here), tail


def shifted_tails(n, threshold, cap, p):
    """P(sum of n steps >= threshold - u), with both missing tails covered."""
    assert 2 <= threshold and threshold+1 < cap < n
    ends = []
    for second in (0, 1):
        dl, nl = basis(n, threshold, cap, p, second, LOW)
        dh, nh = basis(n, threshold, cap, p, second, HIGH)
        ends.append({u: Interval(nl[u], nh[u])/Interval(dl, dh) for u in STEPS})
    r = interval(cap/(n*(p[-1]+p[1])))
    leak = sum((n*sum(p[u]*(s*r*u).exp() for u in STEPS).log()-r*cap).exp() for s in SIGNS)
    assert 0 < leak.lo <= leak.hi < 1
    tails = {u: Interval(((1-leak)*min(z[u].lo for z in ends)).lo,
                         (max(z[u].hi for z in ends)+leak).hi) for u in STEPS}
    return tails, leak


def union_moment(m, size, threshold, overlap, local, slope, power, which):
    """Sum over competitors, with a uniform bound for any third word."""
    t, joint, p, g, _ = local
    beta = interval(threshold/(m*(p[1]+p[-1])))
    logz, centre, variance = {}, [], []
    for s, r in product(SIGNS, repeat=2):
        w = {}
        for u in STEPS:
            likelihood = sum(q*(power*interval(1+t*r*v).log()).exp()
                             for (k, v), q in joint.items() if k == u)
            w[u] = (slope*g[u]+beta*s*u).exp()*likelihood
        z = sum(w.values())
        logz[s, r] = z.log()
        a, b, c = (w[u]/z for u in STEPS)
        centre.append((b*(a+c)).lo)
        variance.append((b*(a+c)+4*a*c).lo)
    rho = Q(599, 600)
    atom = (1/(rho*(interval("6.28")*m*min(variance)).sqrt())
            + (-interval(2)*m*min(centre)*(rho/20)**2).exp())
    assert 0 <= overlap < m
    ends = {0, overlap}
    if which == "true":
        triples = [(x, m, x) for x in ends]
    elif which == "tested":
        triples = [(x, x, m) for x in ends]
    else:
        assert which == "third"
        triples = product(ends, repeat=3)
    logs = [sum(Q(m+s*x+r*y+s*r*z, 4)*logz[s, r] for s, r in logz)
            for x, y, z in triples]
    exponent = interval(max(v.hi for v in logs))-beta*threshold
    return (size-1)*atom*exponent.exp()/(1-(-beta).exp())


def bounds(m, size, threshold, overlap, local):
    """Uniform wrong-hit count, false-only cost and false-only side gain."""
    def moment(slope, power=0, which="true"):
        return union_moment(m, size, threshold, overlap, local, slope, power, which)

    theta = interval(".15")
    q = interval(moment(0).hi)
    separate = (moment(-theta, theta)+moment(-theta, theta, "tested"))
    separate *= (-theta*interval(size).log()).exp()
    rest = ((1-theta)*moment(-theta).log()+theta*moment(-theta, 1, "third").log()).exp()
    ratio = interval(max(interval(1).exp().hi, ((separate+rest)/q).hi))
    charge = q*ratio.log()/theta
    gamma = interval(".13")
    side = moment(gamma)/(gamma*interval(1).exp())
    return q, charge, side


def fixtures(local):
    """Small direct sums test shifts, reflection, ties and mixed overlaps."""
    t, joint, p, g, _ = local
    for step in (p, {u: p[-u] for u in STEPS}, {-1: Q(1, 6), 0: Q(2, 3), 1: Q(1, 6)}):
        den = lcm(*(q.denominator for q in step.values()))
        counts = Counter({0: 1})
        for _ in range(120):
            out = Counter()
            for k, count in counts.items():
                for u in STEPS:
                    out[k+u] += count*int(den*step[u])
            counts = out
        for threshold in (2, 13, 35):
            tails, _ = shifted_tails(120, threshold, 64, step)
            for u, tail in tails.items():
                value = Q(sum(z for k, z in counts.items() if k >= threshold-u), den**120)
                assert Q(tail.lo) <= value <= Q(tail.hi)

    words = ((1, 1, 1, 1), (1, 1, 1, -1), (1, -1, 1, -1))
    q, charge, side = bounds(4, 3, 1, 2, local)
    tied_true = tied_false = False
    for i, c in enumerate(words):
        hit = wrong = Q(0)
        confusion = cost = extra = interval(0)
        for rows in product(joint, repeat=4):
            mass = prod(joint[row] for row in rows)
            u, v = zip(*rows)
            scores = [sum(a*b*k for a, b, k in zip(c, d, u)) for d in words]
            count = sum(k >= 1 for k in scores)
            if not count:
                continue
            weights = [prod(1+t*a*b*k for a, b, k in zip(c, d, v)) for d in words]
            wrong += mass*(count-(scores[i] >= 1))
            if scores[i] >= 1:
                tied_true |= scores[i] == 1 and scores.count(1) >= 2
                hit += mass
                confusion += mass*interval(sum(weights)/weights[i]).log()
            else:
                tied_false |= count >= 2
                change = sum(g[k] for k in u)
                cost += mass*(interval(sum(weights)/3).log()-change)
                extra += mass*change
        assert 0 < wrong <= Q(q.hi) and hit > 0
        assert confusion.hi <= (hit*(1+q/hit).log()).lo
        assert cost.hi <= charge.lo and extra.hi <= side.lo
    assert tied_true and tied_false


def certify(name, m, size, threshold, overlap, w, cap, yes, gain, repeats, target, slack):
    local = two_flags(w)
    fixtures(local)
    t, _, p, g, h = local
    tails, leak = shifted_tails(m-1, threshold, cap, p)
    assert leak.hi < Decimal("1e-97")
    q, charge, side = bounds(m, size, threshold, overlap, local)
    hit = sum(p[u]*tails[u] for u in STEPS)
    total = hit+q
    assert 0 < Decimal(yes[0]) < hit.lo < total.hi < Decimal(yes[1]) < 1
    raw = hit*interval(size).log()-m*sum(p[u]*tails[u]*h[u] for u in STEPS)
    confusion = hit*(total/hit).log()
    bit = total*(1-total.log())
    credit = raw-confusion-charge-bit
    limit = m*sum(p[u]*tails[u]*g[u] for u in STEPS)+side
    n = 2*m
    ln2 = interval(2).log()
    increment = Interval((credit/(n*ln2)).lo, (limit/(n*ln2)).hi)
    assert 0 < Decimal(gain[0]) < increment.lo <= increment.hi < Decimal(gain[1])
    rate = interval(6).log()/(2*ln2)+increment
    qutrit = interval(3).log()/ln2
    assert (2*rate/5).hi < Decimal(".516992501")
    assert (qutrit/8+rate/4).hi < Decimal(".521240626") < (qutrit/3).lo
    assert bit.hi < Decimal(".00025")
    for u, bound in ((".16", "1.1e-9"), (".38", "8.7e-9")):
        assert Q(".00025")/(2*n*(Q(1, 2)-Q(u))**2) < Q(bound)
    assert 9*(1+t) < 16*(1-t)
    assert Q(gain[0]) > Q(target)+Q(slack)+Q(1, repeats*n)
    assert repeats*Q(slack)**2 > 2000
    down = Context(prec=7, rounding=ROUND_FLOOR).create_decimal
    up = Context(prec=7, rounding=ROUND_CEILING).create_decimal
    print(name, n, "flags,", size, "words")
    print("  Yes bounds", down(hit.lo), up(total.hi), "mean other hits at most", up(q.hi))
    print("  True credit at least", down(raw.lo), "charges at most",
          up(confusion.hi), up(charge.hi), up(bit.hi))
    print("  Gain above", gain[0], "and below", gain[1], "ebits per flag")


def main():
    assert all(1021 % d for d in range(2, isqrt(1021)+1))
    assert sum(r*(r-1)*(r-487) % 1021 == 0 for r in range(488)) == 3
    assert all(sum((d & b).bit_count() % 2 for b in range(1024)) == 512
               for d in range(1, 1024))
    certify("Cubic", 488*1024, 1021**4, 2742, 3*1024, Q(497, 2000), 6700,
            ("4.0256e-14", "4.1076e-14"), ("1.47e-21", "3.57e-18"), 10**47, "1e-21", "4e-22")
    certify("Walsh", 2**23, 2**21, 7050, 0, Q(519, 10000), 24000,
            (".000019725", ".000020382"), ("1.11e-12", "5.51e-11"), 10**30, "1e-12", "1e-13")
    print("Sign words, controls, slopes and concentration passed")


if __name__ == "__main__":
    main()
