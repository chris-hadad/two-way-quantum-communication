"""Finite checks and two adverse comparisons."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from projections import D, F, PLANES, comb, cost, exp_hi, isqrt, parents, rewards, up

if not __debug__:
    raise SystemExit("Enable assertions.")


def direct_scores(A, G, h):
    scores = []
    for i in range(G):
        zl = isqrt((i*A*D**2/G)//1)
        zu = 1+isqrt(((i+1)*A*D**2/G)//1)
        k = min(u+F(c*(zu if c>=0 else zl),D)+d*A for u,c,d in PLANES)
        z = D-min(D,up(k))
        score = h-sum((z**j)//(j*D**(j-1)) for j in range(1,5))
        scores.append(max(0,score))
    return scores


def check_scores():
    h = cost(F(924,10000),F(965,1000))
    cases = [F(a,b) for a,b in ((51,100),(61,100),(81,100),(1,1),(14,10),
                                (17,10),(22,10),(39,10),(15,1),(300,1))]
    for A in cases:
        expected = direct_scores(A,43,h)
        assert rewards(A,43,h) == expected
    # Check the square-shift correction. At its own zero an uncorrected
    # square gives zero while F is positive.
    s = F(3,4)*(1-F(3,4)**2)
    assert 1/s**2-1 < 9 and exp_hi(F(9,16))**16 < 10000
    print("Direct plane bins, planes:",len(cases)*43,len(PLANES))


def slow_parents(scores,k):
    G = len(scores)
    result = []
    for i in range(G):
        # Linear interpolation between all straddling points, with the
        # lower bins collapsed to zero cost but their original pay retained.
        xs = [max(0,j-i-1)*k for j in range(G)]
        t = G-i
        v = max(y for x,y in zip(xs,scores) if x<=t)
        for x,y in zip(xs,scores):
            for a,b in zip(xs,scores):
                if x<t<a:
                    v = max(v,up(F((a-t)*y+(t-x)*b,a-x)))
        result.append(v)
    return result


def check_drift():
    count = 0
    for shape in product(range(3),repeat=6):
        for k in (1,2,3,5,10,31):
            assert parents(shape,k) == slow_parents(shape,k)
            count += 1
    # A large uncharged drop would wrongly use a high score.
    values = [0]*10+[999]
    assert parents(values,8)[0] == 153
    print("Direct parent vectors:",count)


def project(amps, shape, keep):
    # Squared norm of uniform projection on the axes in keep. The
    # amplitude tuple need not be normalized.
    mass = {}
    size = 1
    for i in keep:
        size *= shape[i]
    for x,c in amps.items():
        y = tuple(t for j,t in enumerate(x) if j not in keep)
        mass[y] = mass.get(y,0)+c
    return F(sum(y*y for y in mass.values()),size*sum(y*y for y in amps.values()))


def physical():
    # High then low for each coordinate, both 3 by 2 and 4 by 1.
    shape = (3,2,3,2,4,1)
    words = list(product(*(range(j) for j in shape)))
    cases = [
        {x: 1 for x in words},
        {x: int(x[0]==0) for x in words},
        {x: int(x[0]==x[2]) for x in words},
        {x: (2*x[0]+x[1]+x[2]*x[4]+x[3])%5 for x in words},
    ]
    for num,amps in enumerate(cases):
        bits = set(range(6))
        # Recover the common subcube weights by inversion of all pass
        # probabilities on the six axes.
        p = [project(amps,shape,{j for j in bits if not (mask>>j)&1})
             for mask in range(64)]
        for j in bits:
            for mask in range(64):
                if (mask>>j)&1:
                    p[mask] -= p[mask^(1<<j)]
        assert min(p)>=0 and sum(p)==1
        xi = []
        for pat in range(8):
            keep = {2*a+1-((pat>>a)&1) for a in range(3)}
            v = project(amps,shape,keep)
            assert sum(w for mask,w in enumerate(p)
                       if not any((mask>>j)&1 for j in keep)) == v
            xi.append(v)
        for i,x in enumerate(xi):
            recovered = sum(max(0,xi[i^(1<<j)]-x) for j in range(3))
            assert recovered <= 1-x
            if num==1 and i&1:
                assert recovered == 1-x == F(2,3)
        if num==2:
            assert xi[0] == 1 and xi[1] == xi[2] == xi[3] == F(1,3)
    print("Physical tables, orientations per table:",len(cases),8)


def log_lo(x):
    assert F(1,4)<x<4
    q = (x-1)/(x+1)
    return (2*sum(q**j/j for j in range(1,62,2))
            -2*abs(q)**63/(63*(1-q*q)))


def failures():
    n = 30
    v = [F(4,5)**n*F(3,2)**k for k in range(n+1)]
    cap = [F(4*comb(n,k),2**n) for k in range(n+1)]
    x = cap[16]
    y = cap[17]
    t = (1-x*v[16]-y*v[17]-(1-x-y)*v[15])/(v[18]-v[15])
    z = 1-x-y-t
    mix = [z,x,y,t]
    assert all(0<a<=b for a,b in zip(mix,cap[15:19],strict=True))
    assert sum(mix)==sum(a*b for a,b in zip(mix,v[15:19],strict=True))==1
    score = -sum(w*log_lo(t) for w,t in zip(mix,v[15:19],strict=True))
    assert score < F(753267*n,10**9)
    print("Thirty, separate-answer deficit ceiling in billionths:",up(score*10**9))
    # At 31 let patterns choose unrelated rectangular laws. At k=17
    # use the entire survivor box, and at k=18 let the selected
    # support have floor(N) words, where N=D0/lambda.
    n = 31
    lam,f = F(965,1000),F(924,10000)
    N = F(5,2)**n/lam
    sizes = [3**k*2**(n-k) for k in (17,18)]
    assert sizes[0]<N<sizes[1]
    val = F(0)
    for k,m in [(17,sizes[0]),(18,N//1)]:
        val += F(comb(n,k),2**n)*(f+lam-m/N+log_lo(m/N/lam))
    assert val > F(20,1000)
    assert 18*(1-F(N//1,sizes[1])) > 1-F(N//1,sizes[1])
    print("Thirty-one, unrelated patterns refund floor in billionths:",val*10**9//1)


if __name__ == '__main__':
    check_scores()
    check_drift()
    physical()
    failures()
