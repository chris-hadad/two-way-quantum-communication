"""Additional checks. Independent orbit totals and direct tests in the original formula.

Run with python3 -BS checks/orbits.py from the repository root. No third-party modules required.
"""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import permutations, product, chain
from math import factorial, gcd, lcm
from random import Random

from stationary import supports

if not __debug__:
    raise RuntimeError("Enable assertions")


def cycles(perm):
    seen = set()
    lengths = []
    for i in range(6):
        k = 0
        while i not in seen:
            seen.add(i)
            i = perm[i]
            k += 1
        if k:
            lengths.append(k)
    return tuple(sorted(lengths))


def burnside():
    counts = Counter(cycles(p) for p in permutations(range(6)))
    values = Counter()
    for (r, nr), (c, nc) in product(counts.items(), repeat=2):
        coeff = [1] + [0]*16
        for a, b in product(r, c):
            for _ in range(gcd(a, b)):
                for j in range(16, lcm(a, b)-1, -1):
                    coeff[j] += coeff[j-lcm(a, b)]
        for i in range(2,17):
            values[i] += nr*nc*coeff[i]
    assert all(i % factorial(6)**2 == 0 for i in values.values())
    return {j:k//factorial(6)**2 for j,k in values.items()}


def signature(s):
    degree = Counter(i for i,j in s)
    parts = [[i for i in degree if degree[i]==d] for d in set(degree.values())]
    cols = {i:tuple(j for k,j in s if k==i) for i in degree}
    key = ()
    for blocks in product(*(permutations(p) for p in parts)):
        column_masks = [0]*6
        for bit,i in enumerate(chain(*blocks)):
            for j in cols[i]:
                column_masks[j] |= 1 << bit
        key = max(key,tuple(sorted(column_masks)))
    return key


def check_orbits():
    known = burnside()
    observed = {n:set() for n in known}
    for s in supports():
        observed[len(s)].add(signature(s))
    assert known == {n:len(z) for n,z in observed.items()}
    print("Support orbits equal Burnside totals for sizes 2 through 16")
    print([known[n] for n in range(2,17)])


CELLS = list(product(range(6), repeat=2))


def rows(z):
    return [sum(z.get((i,j),0) for j in range(6)) for i in range(6)]


def cols(z):
    return [sum(z.get((i,j),0) for i in range(6)) for j in range(6)]


def direct(z,t):
    def G(x,y):
        r, c = rows(x), cols(y)
        val = 0
        for i,j in CELLS:
            u = 5*r[i] - 34*x.get((i,j),0)
            v = 5*c[j] - 34*y.get((i,j),0)
            val += u*v - min(0,u)*min(0,v)
        return F(val,25)
    mass = [z.get(i,0)*t.get(i,0) for i in CELLS]
    p = sum(mass)
    f = sum(a*b for axis in (rows,cols) for a,b in zip(axis(z),axis(t)))
    lhs = F(133,1000)*sum(z.values())*sum(t.values()) + F(93845,100000)*p
    lhs += F(129,10000)*f + F(189,20000)*(G(z,t)+G(t,z))
    # Reconstruct all ordered coefficients in millionths from the gate masks.
    rz, rt, cz, ct = rows(z), rows(t), cols(z), cols(t)
    P = {(i,j) for i,j in CELLS if 34*z.get((i,j),0)>5*rz[i] and 34*t.get((i,j),0)>5*ct[j]}
    Q = {(i,j) for i,j in CELLS if 34*t.get((i,j),0)>5*rt[i] and 34*z.get((i,j),0)>5*cz[j]}
    total = 0
    for (i,j),x in z.items():
        for (r,s),y in t.items():
            if i == r and j == s:
                a = 1733046 - 317898*(((i,j) in P)+((i,j) in Q))
            elif i == r or j == s:
                a = 36280 + 54810*(((i,s) in P)+((r,j) in Q))
            else:
                a = 151900 - 9450*(((i,s) in P)+((r,j) in Q))
            total += a*x*y
    assert lhs*1000000 == total
    if not p:
        assert lhs >= 0
        return "p=0, LHS "+str(lhs)
    # Decimal values are illustrative evaluations only.
    with localcontext() as ctx:
        ctx.prec = 42
        q = [Decimal(a)/Decimal(p) for a in mass if a]
        gap = Decimal(lhs.numerator)/Decimal(lhs.denominator*p) + sum(a*a.ln() for a in q)
        assert gap > Decimal("0.000408458320164")
        return str(gap)


def check_inputs():
    block = {(i,j):1000 for i in range(2) for j in range(4)}
    seven = {(i,j):(999806 if j==0 else 1003144) for i in range(2) for j in range(3)}
    seven[2,0] = 987674
    arm = {(0,j):9215 for j in range(1,6)}
    tilted = {(0,j):14761 for j in range(1,6)}
    arm[0,0] = tilted[0,0] = 10000
    cross = {(i,j):1+50*(i==0)+50*(j==0) for i,j in CELLS}
    gates = {(i,j):(5,10,10,9)[j] for i,j in block}
    for name,z,t in (("2x4",block,block),
                     ("perturbed 2x4",dict(block) | {(1,1):1024},block),
                     ("seven",seven,seven),
                     ("tilted arm",arm,tilted),
                     ("positive cross",cross,cross),
                     ("hinge tie",gates,block),
                     ("one-sided extra",dict(block) | {(5,5):1},block),
                     ("disjoint",{(0,1):1},{(0,2):1}),
                     ("empty",{},block)):
        print(name,direct(z,t))
    rng = Random(719090)
    for _ in range(256):
        z,t = ({cell:rng.randrange(100) for cell in CELLS if rng.randrange(3)} for _ in range(2))
        direct(z,t)
    print("256 additional exact coefficient comparisons passed")


if __name__ == "__main__":
    check_inputs()
    check_orbits()
