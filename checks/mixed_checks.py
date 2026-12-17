"""Direct checks of the charged interpolation and the transfer price."""
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Enable assertions.")

mixed = run_path(str(Path(__file__).with_name("mixed_cuts.py")))
F = mixed["F"]
ceil = mixed["ceil"]


def reference(scores,k,a):
    """All feasible points and interpolations of two points on a small grid."""
    G = len(scores)
    out = []
    for i in range(G):
        pairs = [(max(0,j-i-1)*k, v) for j,v in enumerate(scores)]
        t = G-i
        best = max(F(v)-F(a*x,G) for x,v in pairs if x<=t)
        for x,v in pairs:
            for y,w in pairs:
                if x<t<y:
                    best = max(best, F(v*(y-t)+w*(t-x),y-x)-F(a*t,G))
        out.append(ceil(best.numerator,best.denominator))
    return out


def interpolation():
    total = 0
    for scores in product((0,3,11),repeat=5):
        for k,a in product((1,2,4,15),(0,1,10,25)):
            have = mixed["charged"](scores,k,a)
            need = reference(scores,k,a)
            # The faster calculation may round up separately on several segments.
            assert all(y<=x<=y+4 for x,y in zip(have,need,strict=True))
            total += 1
    print("Complete small-grid score arrays:",total)


def transfer():
    for n in mixed["ROWS"]:
        r = n-1
        _,_,_,unit,goal,K,fees = mixed["constants"](n)
        # Only one balanced low endpoint has restricted support. Its
        # projection has squared norm 1/2, and all others pass with certainty.
        for k in fees:
            at_k = F(r-k,2*r)
            at_K = F(r-K,2*r)
            assert at_k > at_K
            assert at_k == F(r-k,r-K)*at_K
        saving = mixed["LIMITS"][n][1]
        amounts = []
        for cap in (0,5):
            value = mixed["single"](n,2048,cap)
            assert (goal-value)*10**6 < saving*unit
            amounts.append((goal-value)*10**9//unit)
        print("n, grid savings in billionths, omitted and uncapped:",n,*amounts)


if __name__ == "__main__":
    interpolation()
    transfer()
