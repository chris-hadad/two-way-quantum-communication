"""A uniform extension from 32 onward. Run python3 -BS drift_tail.py."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from projections import D, F, parents, rewards, comb, cost, exp_hi

if not __debug__:
    raise SystemExit("Enable assertions.")


def strata(n, m, lam):
    r = n-m
    a = lam*F(4,5)**r*F(2,5)**m
    A = [a*F(3,2)**k for k in range(r+1)]
    p = [comb(r,k) for k in range(r+1)]
    surv = [sum(p[k:]) for k in range(r+2)]
    rows = []
    for j in range(m+1):
        lo,hi = 0,r+1
        while lo < hi:
            k = (lo+hi)//2
            if (A[k].numerator << (2*j+1)) > A[k].denominator:
                hi = k
            else:
                lo = k+1
        if lo <= r:
            rows.append((j,comb(m,j),lo))
    return A,p,surv,rows


def finite(n):
    lam = F(95,100)
    f = F(98,1000) if n < 50 else F(18,100)
    if n < 50:
        h = cost(f,lam)
    else:
        h = cost(f-F(1,10),lam)+D//10
    assert 100*h <= 19*D
    gap = (f-F(781*n,10**6))/4
    goal = 2**n*D*gap
    checks = []
    for m in range(n+1):
        r = n-m
        A,p,surv,rows = strata(n,m,lam)
        bound = h*sum(w*surv[lo] for _,w,lo in rows)
        G = 0
        if bound >= goal:
            for G in (32,64,128,256,512,1024,2048,4096):
                val = 0
                for j,w,lo in rows:
                    if h*w*surv[lo]*10000*max(m,1) < goal:
                        val += h*w*surv[lo]
                        continue
                    scores = None
                    for k in range(lo,r+1):
                        y = A[k]*4**j
                        if y > 32:
                            break
                        z = [b*p[k] for b in rewards(y,G,h)]
                        if scores is None:
                            scores = z
                        else:
                            scores = [a+b for a,b in zip(parents(scores,k),z,strict=True)]
                    else:
                        k = r+1
                    val += w*((max(scores) if scores else 0)+h*surv[k])
                if val < goal:
                    bound = val
                    break
        assert bound < goal,(n,m)
        checks.append((bound,m,G))
    worst,m,_ = max(checks)
    slack = 4*(goal-worst)/(D*2**n)
    return slack, n, m, max(g for _,_,g in checks), sum(g>0 for _,_,g in checks)


def reciprocal_bounds():
    # log(3/2), log(4/5), log(2/5), log(4) in units of 10^-6.
    for a,b,limit in ((3,2,405466),(4,5,-223143),(2,5,-916290),(4,1,1386295)):
        q = F(a-b,a+b)
        hi = 2*sum(q**j / j for j in range(1,100,2))
        hi += 2*abs(q)**101/(101*(1-q*q))
        assert hi < F(limit,10**6)
    assert exp_hi(F(69,100))**2 < 4
    assert exp_hi(F(5,8))**2 < F(48,13)
    # sqrt(4/10)+sqrt(1/10) and sqrt(3/10)+sqrt(2/10).
    assert F(9,10) < F(949,1000)**2
    assert F(6,25) < (F(99494,100000)**2-F(1,2))**2
    assert F(1,2)-4*F(949,1000)**56 > F(300*781,10**6)
    assert 4*F(99494,100000)**300 < (1-F(781,2*10**6))**300
    assert F(99494,100000) < 1-F(781,2*10**6)


def quadratic(n):
    """Weighted sum with [1/2 - min(0, log A)^2 / 3]_+."""
    best = 0
    for m in range(56):
        r = n-m
        p = [comb(r,k) for k in range(r+1)]
        surv = [0]*(r+2)
        for k in range(r,-1,-1):
            surv[k] = surv[k+1]+p[k]
        value = 0
        for j in range(m+1):
            a = r*223143+m*916290-j*1386295
            k0 = min(r+1,max(0,-(-a//405466)))
            part = 3*10**12*surv[k0]
            for k in range(k0-1,-1,-1):
                x = a-k*405466
                assert x > 0
                pay = 3*10**12-2*x*x
                if pay <= 0:
                    break
                part += pay*p[k]
            value += comb(m,j)*part
        best = max(best,value)
    slack = F(1,2)-4*F(best,6*10**12*2**n)-F(n*781,10**6)
    assert slack > 0,(n,slack)
    return slack,n


def main():
    reciprocal_bounds()
    rows = [finite(n) for n in range(32,150)]
    worst,n,m,_,_ = min(rows)
    assert worst > F(1,10**10)
    print("Drift, least bank slack in trillionths, n, m:",worst*D//1,n,m)
    print("Shapes, using drift, peak grid:",sum(range(33,151)),sum(x[-1] for x in rows),max(x[-2] for x in rows))
    worst,n = min(quadratic(n) for n in range(150,300))
    print("Quadratic, least bank slack in trillionths, n:",worst*D//1,n)
    print("Infinite tail from 300.")


if __name__ == '__main__':
    main()
