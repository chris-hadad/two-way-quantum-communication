"""Adverse directed tests and a two-position erasure telescope."""
from collections import defaultdict, namedtuple
from fractions import Fraction as F
from itertools import combinations, product
from math import fsum, log
from pathlib import Path
import subprocess
import sys

from margins import ln, rounded
from run import blend, records, text

SITES = range(5)
EDGES = list(combinations(SITES, 2))


def design(d, share):
    a = 5*d/2
    return dict(zip(EDGES, (
        a, F(1, 3)-a, F(1, 3), F(1, 3), F(1, 3)-a*share,
        F(1, 3)-a*(1-share), F(1, 3), F(1, 6)+a, F(1, 6)+a*share, F(1, 6)-a*share)))


def adverse(app):
    band = next(records())
    weights, _, left, _, _ = band
    K = design(F(0), F(1))
    f = [F(3, 20)]*2+[F(7, 30)]*3
    unit = 10**8

    def cost(x, y, side):
        h = len(side & {0, 1})
        low = len(side)-h
        p = q = unit
        if h and low:
            p = weights[low-1] if y < 2 else weights[3+2*(h-1)+low-1]
            q = weights[6+low] if h == 1 and low < 3 else p
        return sum(t*ln(F(h*w+low*unit, w if x < 2 else unit))[0]
                   for w, t in [(p, 2509), (q, 425)])/2925

    def edge_cost(x, y):
        for m in range(1, 31):
            side = {j for j in SITES if m >> j & 1}
            if x in side and y not in side:
                yield f[x]*cost(x, y, side)+f[y]*cost(y, x, set(SITES)-side)

    top = (ln(F(5))[1]+ln(F(3))[1]/390
           + (sum(f[j]*left[3][j] for j in SITES)-left[2])/10**6)
    for x, y in EDGES:
        orientation = sum(t*ln((f[x]+f[y])/t)[0] for t in (f[x], f[y]))
        top -= K[x, y]*(orientation+max(edge_cost(x, y)))
    assert top < F(-6678, 10**7)
    print("reversed bias margin at most", rounded(top, True))

    # Q = 0 is insufficient on v = (0,0,1/3,1/3,1/3).
    missing = F(157, 1000)*ln(F(5, 3))[0]-(2*ln(F(5, 6))[1]+ln(F(5, 3))[1])/3
    assert missing > F(31, 1000)
    print("erasure shortfall without compensation at least", rounded(missing))

    good = text([band]).splitlines()
    j = next(i for i, s in enumerate(good) if len(s.split()) == 8)
    endpoint = list(map(int, good[j].split()))
    for change, reason in [
        (endpoint[:3]+[-t for t in endpoint[3:]], "zero support"),
        (endpoint[:-1]+[endpoint[-1]+1], "bias center"),
    ]:
        lines = good.copy()
        lines[j] = " ".join(map(str, change))
        bad = subprocess.run([app], input="\n".join(lines)+"\n", text=True, capture_output=True)
        assert bad.returncode == 2 and "ERROR "+reason in bad.stderr
    print("verifier rejected both alterations")


def group(law, key):
    dist = defaultdict(F)
    for row, prob in law.items():
        dist[key(row)] += prob
    return dist


def condition(law, key):
    contexts = group(law, key)
    joint = group(law, lambda row: (key(row), row.S))
    return fsum(float(p)*log(contexts[c]/p) for (c, _), p in joint.items())


def close(u, v):
    assert abs(u-v) < 1e-10, (u, v)


def experiment():
    perm = (3, 0, 2, 4, 1)
    A = design(F(0), F(1))
    B0 = design(F(18, 1000), F(2, 3))
    B = {tuple(sorted((perm[x], perm[y]))): v for (x, y), v in B0.items()}
    K = A, B
    for kernel in K:
        for x in SITES:
            assert sum(kernel[b] for b in EDGES if x in b) == 1
    x, y = sorted(2*p/5 for p in B.values())[:2]
    assert F(1, 60) < x < F(1, 50) and 6*x+y < F(1, 6)
    H = (0, 1), perm[:2]
    bands = list(records())
    rho = [F(blend(*bands[j][2:4], z, 0)[0], 27000000) for j, z in [(0, 0), (5, 270000)]]
    History = namedtuple("History", "X A S R")
    law = defaultdict(F)
    for a, b in product(EDGES, repeat=2):
        if not A[a]:
            continue
        for x, y in product(a, b):
            report = F((3*x+7*y+x*y) % 11, 10)
            for s, u in enumerate((report, 1-report)):
                if not u:
                    continue
                z = F((sum(a)+3*sum(b)+s) % 4+1, 5)
                for branch, v in enumerate((z, 1-z)):
                    masks = tuple([m for m in range(1, 16) if ((m >> i) ^ (m >> j)) & 1]
                                  [(s+branch+sum(a)+sum(b)) % 8] for i, j in (a, b))
                    law[History((x, y), (a, b), s, masks)] += A[a]*B[b]*u*v/25
    assert sum(law.values()) == 1

    def terms(i, key):
        mass = group(law, key)
        names = group(law, lambda r: (key(r), r.X[i]))
        pairs = group(law, lambda r: (key(r), r.A[i]))
        D = A = Q = 0.
        for z, p in mass.items():
            f = [names[z, j]/p for j in SITES]
            D += float(p)*fsum(float(t)*log(5*t) for t in f if t)
            h, k = [f[j] for j in H[i]]
            Q += float(p*max(0, F(27, 100)-(h+k+min(h, k))/2))
            for b, w in K[i].items():
                t = sum(f[j] for j in b)
                assert pairs[z, b] == p*w*t
                if w and t:
                    A += float(p*w*t)*log(5*t/2)
        return D, A, Q

    def reversal(i, earlier, key):
        directed = group(law, lambda r: (key(r), r.X[i], r.A[i]))
        names = group(law, lambda r: (key(r), r.X[i]))
        joint = group(law, lambda r: (key(r), r.X[i], r.A[i], tuple(r.A[j] for j in earlier), r.R))
        for (z, x, b, prev, answer), p in list(joint.items()):
            y, = set(b)-{x}
            assert directed[z, x, b] == names[z, x]*K[i][b]
            assert p*names[z, y] == joint[z, y, b, prev, answer]*names[z, x]

    def info(view):
        return condition(law, lambda r: None)-condition(law, view)

    start = info(lambda r: r.A)
    refine = jensen = 0.
    for order in [(0, 1), (1, 0)]:
        paid = final = 0.
        for marks in product((False, True), repeat=2):
            prob = (rho[0] if marks[0] else 1-rho[0])*(rho[1] if marks[1] else 1-rho[1])
            current = start
            prefix = 0.
            for n, i in enumerate(order):
                prev = tuple(j for j in order[:n] if marks[j])
                later = order[n+1:]

                def before(r):
                    return (r.S, tuple(r.X[j] for j in prev), tuple(r.A[j] for j in later))
                D, A0, Q = terms(i, before)

                def view(r):
                    return (tuple(r.X[j] for j in order[:n+1] if marks[j]),
                            tuple(r.A[j] for j in later))
                new = info(view)
                close(new-current, marks[i]*D-A0)
                paid += float(prob)*(float(rho[i])*D-A0)
                current = new
                if marks[i]:

                    def fine(r):
                        return (before(r), tuple(r.A[j] for j in order[:n] if not marks[j]))
                    df, _, qf = terms(i, fine)
                    reversal(i, prev, fine)
                    assert df >= D-1e-10 and qf >= Q-1e-10
                    refine = max(refine, df-D)
                    jensen = max(jensen, qf-Q)
                    prefix += terms(i, lambda r: (r.S, tuple(r.X[j] for j in prev)))[0]
            close(prefix, current)
            final += float(prob)*current
        close(start+paid, final)
    assert refine > .001 and jensen > .0001
    print(f"two-axis laws {len(law)} histories, refinement gain {refine:.10f},"
          f" convexity gain {jensen:.10f}")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("python3 -B early_tests.py executable")
    adverse(Path(sys.argv[1]).resolve())
    experiment()
