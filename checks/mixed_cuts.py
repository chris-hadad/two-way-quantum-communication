"""One singleton with state-dependent drift. Run python3 -BS mixed_cuts.py."""
from fractions import Fraction as F
from itertools import accumulate
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Enable assertions.")

common = run_path(str(Path(__file__).resolve().parent / "competing.py"))
D = common["D"]
parents = common["parents"]
rewards = common["rewards"]
insert = common["insert"]
ceil = common["ceil"]
assert D == 10**12

# f and lambda in thousandths. Rank 13 onward, in millionths.
ROWS = {
    25: (80,960,17,(2500,1000,1700)),
    26: (89,968,17,(0,3700,2700)),
}


def charged(scores,k,a):
    """Restricted parent hull with linear deduction a*k*t/G for offset t."""
    if not a:
        return parents(scores,k)
    G = len(scores)
    y = list(accumulate(scores,max))
    out = [y[-1]]*G
    hull = [G-1]
    for i in range(G-3,-1,-1):
        j = i+1
        insert(hull,y,j)
        budget = G-i
        gain = 0
        for pos in range(len(hull)-1,0,-1):
            x,z = hull[pos],hull[pos-1]
            rise = (y[z]-y[x])*G - a*k*(z-x)
            if rise <= 0:
                break
            used = min(budget,k*(z-x))
            gain += ceil(rise*used,G*k*(z-x))
            budget -= used
            if not budget:
                break
        out[i] = y[j]+gain
    return out


def constants(n):
    f0,lam0,start,seq = ROWS[n]
    f,lam = F(f0,1000), F(lam0,1000)
    h = common["cap"](f,lam)
    unit = D*(2**n)
    goal = (f-F(781*n,10**6))*unit/4
    assert goal.denominator == 1
    r = n-1
    penalties = {k:(D//10**6)*2**r*t for k,t in enumerate(seq,13)}
    return f,lam,h,unit,int(goal),start,penalties


def single(n,G,cap=3):
    """Pair both choices on the singleton cut. Cap is measured in fifths."""
    assert 0 <= cap <= 5
    _,lam,h,unit,_,target,fees = constants(n)
    r = n-1
    first = lam*F(4,5)**r*F(2,5)
    lo = hi = None
    for k in range(n):
        a = first*F(3,2)**k
        if a*4>F(1,2):
            z = [x*comb(r,k) for x in rewards(4*a,G,h)]
            if hi is None:
                assert not fees.get(k)
                hi = z
            else:
                fee = fees.get(k,0)
                prev = parents(hi,k)
                if fee:
                    # The capped deduction gives a maximum over two bounds.
                    assert fee%5 == 0
                    flat = cap*fee//5
                    prev = [max(x-flat,y) for x,y in zip(prev,charged(hi,k,fee),strict=True)]
                hi = [a0+b for a0,b in zip(z,prev,strict=True)]
        else:
            assert not fees.get(k)
        if a>F(1,2):
            z = [x*comb(r,k) for x in rewards(a,G,h)]
            if lo is None:
                lo = z
            else:
                lo = [a0+b for a0,b in zip(z,parents(lo,k),strict=True)]
        if k == target:
            # The factor (r-start_index)/(r-k) moves the low payments to rank k.
            assert max(fees) <= k < r
            fee = sum(v*(r-start_index) for start_index,v in fees.items())
            lo = [v+ceil(fee*min(5*(G-i),cap*G),5*G*(r-k)) for i,v in enumerate(lo)]
    return max(lo)+max(hi)


# Single-candidate excess and saving limits in millionths.
LIMITS = {25:(560,1140), 26:(1110,1530)}


def verify(n):
    _,lam,h,unit,goal,_,_ = constants(n)
    excess,saving = LIMITS[n]
    balanced = common["CHAIN"](lam*F(4,5)**n,n,h,2048)
    one = single(n,2048)
    more = []
    for m in range(2,n+1):
        G = 1024 if m==2 else 128 if m==3 else 64
        more.append(common["joint_shape"](n,m,lam,h,G))
    other = max(one,*more)
    assert (balanced-goal)*10**6 < unit*excess
    assert (goal-other)*10**6 > unit*saving
    assert all(b*balanced+(4-b)*other < 4*goal for b in range(3))
    print("Length, all balanced, one singleton, two or more in billionths:",
          n,*(ceil(x*10**9,unit) for x in (balanced,one,max(more))))
    print("Shapes, minimum saving for any singleton in billionths:",
          n+1,(goal-other)*10**9//unit)
    return balanced, other


if __name__ == "__main__":
    for n in ROWS:
        verify(n)
