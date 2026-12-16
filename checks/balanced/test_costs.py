"""Deterministic bounded controls for costs.cpp and bounds_test.cpp."""
import random
import subprocess
import sys
from decimal import Decimal as D, getcontext
from itertools import combinations

getcontext().prec = 80
getcontext().Emax = 10**9
getcontext().Emin = -10**9
COSTS, BOUNDS = sys.argv[1:]
Q, U, V = 2**54, 10**6, 10**10
KDEN, PDEN = 1200000, 3000000
PARAMS = [3400, 270000, 250000, 105000, 14000]
K = [52000, 348000, 400000, 400000, 348000, 400000, 400000, 252000, 252000, 148000]
ZERO_K = [0] + [400000]*6 + [200000]*3
TARGET = [815000, 1050000, 1050000, -700000, -700000, -700000]
RNG = random.Random(8287)
LN2, C_STAR = D(2).ln(), D(3).ln()*5/6
EDGES = list(combinations(range(5), 2))


def need(test, message):
    if not test:
        raise RuntimeError(message)


def line(fields):
    return (" ".join(map(str, fields)) + "\n").encode()


def expect(data, status, *flags):
    proc = subprocess.run([COSTS, *flags], input=data, capture_output=True, timeout=30)
    need(proc.returncode == status, (proc.stdout, proc.stderr, status))
    return [s.split() for s in proc.stdout.decode("ascii").splitlines()]


def oracle(queries):
    proc = subprocess.run([BOUNDS], input=b"".join(queries), capture_output=True, timeout=30)
    need(proc.returncode == 0, (proc.returncode, proc.stderr))
    return [list(map(int, row.split())) for row in proc.stdout.splitlines()]


def cli():
    # Constant c, no exchange, K uniform. The orientation entropy is at most
    # ln 2 with equality at uniform f. The largest split is 4 versus 1.
    eps, lam, gamma = [D(x)/U for x in PARAMS[:3]]
    uniform = line(PARAMS[:3] + [0, 0] + [300000]*10 + [0]*6)
    c = D("1.4")
    shift = lam*(1 + D(4)**((1+eps)/lam)).ln() - c
    threshold = c + (1-lam)*LN2 + gamma*((shift/gamma).exp()-1) - eps*C_STAR
    below, above = int(V*threshold)-1, int(V*threshold)+2
    raw = [int(c*V)]*160 + [0]*54
    ok, no = line([above]*5 + raw), line([below]*5 + raw)
    branch = line([19144000000]*5 + [15*V//10, 13*V//10, 13*V//10, 15*V//10]*4 + raw[16:])
    lines = expect(uniform + ok + branch, 0)
    need(lines[0][:2] == ["OK", "1"] and lines[1][:2] == ["OK", "2"], lines)
    need(int(lines[1][2]) > 1 and int(lines[1][4]) >= 0, lines)
    need(lines[2][:3] == ["SUMMARY", "2", "0"], lines)
    need(expect(uniform + no + ok, 1) == [["NO", "1"]], "first failure")
    lines = expect(uniform + no + ok, 1, "--screen")
    need(lines[0] == ["NO", "1"] and lines[1][:2] == ["OK", "2"], lines)
    need(lines[2][:3] == ["SUMMARY", "2", "1"], lines)

    header = PARAMS + K + TARGET
    loose = [100*V]*5 + [80*V]*160 + [20*V, -20*V]*25 + [0]*4
    h, sample = line(header), line(loose)
    expect(h + sample, 0)
    # Both a very large normalized N and an excessively large positive exponent
    # give NO. Neither can wrap to an affordable price.
    for c in [-80*V, -V]:
        expect(h + line(loose[:5] + [c]*160 + loose[165:]), 1)
    extreme = [U, U-1, U, U, 693147] + ZERO_K + [-V, V, V, 0, -V, -V]
    expect(line(extreme) + line(loose[:215]+[6931470000-1, 6931470000, 1, 0]), 0)
    low = [1, 1, 1, 0, 0] + ZERO_K + [0]*6
    expect(line(low) + sample, 0)
    expect(line(low) + line(loose[:5] + [-80*V, 80*V]*80 + loose[165:]), 1)

    malformed = [b"", h, h + b"\n", h + sample[:-1], h + sample + b"123",
                 h + line(loose[:-1]), h + sample[:-1] + b" 1\n",
                 h + b"0"*16384 + b"\n", h + sample.replace(b"0", b"\x00", 1)]
    for bad in [b"-", b"--1", b"+1", b"1.0", b"18446744073709551616", b"-9223372036854775808"]:
        malformed.append(h + bad + b" " + line(loose[1:]))
    for idx, bad in [(0,-100*V-1), (4,100*V+1), (5,-80*V-1), (164,80*V+1),
                     (165, -20*V-1), (214,20*V+1), (215,-1), (215,140000000),
                     (216,140000001), (218,-1)]:
        w = loose.copy()
        w[idx] = bad
        malformed.append(h + line(w))
    for idx, bad in [(0,0), (0,U+1), (1,0), (1,U), (2,0), (2,U+1), (3,-1),
                     (3,U+1), (3,0), (4,-1), (4,72781), (5,-1), (6,KDEN+1),
                     (14,147999), (15,-V-1), (16,0), (20,V+1)]:
        fields = header.copy()
        fields[idx] = bad
        malformed.append(line(fields) + sample)
    for i in range(4):
        tail = [0]*4
        tail[i] = 1
        malformed.append(uniform + line(loose[:215] + tail))
    for data in malformed:
        expect(data, 2, "--screen")
    print(f"CLI controls passed including the near-threshold pair and {len(malformed)} malformed inputs")


def arithmetic():
    logs = sorted(set([1, Q, 5*Q, V] + [RNG.randint(1,5*Q) for _ in range(400)]
                      + [2**e + t for e in range(1,57) for t in (-1, 0, 1)]
                      + [(256+j)*(Q//256)+t for j in range(256) for t in (-1, 0, 1)]))
    exp = [(RNG.randint(0,204*Q), RNG.randint(1,2*U)) for _ in range(500)]
    exp += [(max(0,int(k*LN2*Q*a/U)+t),a)
            for k in range(56) for a in (1, 900000, 999999, 2*U) for t in (-1,0,1)]
    terms = [(RNG.randint(-124*Q,124*Q), RNG.randint(1,U), RNG.randint(0,KDEN)) for _ in range(400)]
    terms += [(int(j*LN2*Q*g/U)+t,g,k) for g,k in [(1,1),(U,KDEN),(250000,52000)]
              for j in range(61) for t in (-1,0,1)]
    penalty = []
    for eta in [2, 105000, U] + [RNG.randint(2,U) for _ in range(80)]:
        a = int(LN2*eta)*(V//U)
        penalty += [(a,t,eta) for t in (0,1,a-1,RNG.randrange(a))]
    values = iter(oracle([b"l " + line([x]) for x in logs]
                         + [b"e " + line(z) for z in exp]
                         + [b"n " + line(z) for z in terms]
                         + [b"p " + line(z) for z in penalty]))
    for x in logs:
        low, high = next(values)
        need(low <= (D(x)/Q).ln()*Q <= high and high-low<5000, (x, low, high))
    for x, a in exp:
        value, = next(values)
        exact = (-D(x)*U/(Q*a)).exp()*Q
        need(exact <= value <= exact + 5000, (x, a, value, exact))
    for x, g, k in terms:
        value, = next(values)
        exact = (D(x)*U/(Q*g)).exp()*D(g*k)/(U*PDEN)
        if value==-1:
            need(exact > D("239.99999"), (x,g,k,exact))
        else:
            need(exact <= D(value)/Q <= exact + D("1e-10"), (x,g,k,value,exact))
    for a,t,eta in penalty:
        value, = next(values)
        u, v = D(a)*U/(V*eta), D(a-t)*U/(V*eta)
        exact = D(eta)/U*((1-(-u).exp())/(1-(-v).exp())).ln()
        need(exact <= D(value)/Q <= exact + D("1e-12"), (a,t,eta,value,exact))
    need(next(values,None) is None,"extra response")
    print(f"80-digit controls passed for {len(logs)} logs, {len(exp)} decays, "
          f"{len(terms)} exponential charges and {len(penalty)} B values")


def independent_row(header, row):
    eps, lam, gamma, eta, a = [D(x)/U for x in header[:5]]
    tau = 1 + eps
    weights = dict(zip(EDGES,header[5:15]))
    ell, *bias = [D(x)/10**9 for x in header[15:]]
    v = [D(x)/V for x in row[:5]]
    it = iter([D(x)/V for x in row[5:165]])
    cuts = {r:{x for x in range(5) if r & (1<<x)} for r in range(1,16)}
    cost = {(x,e,r):next(it) for i,j in EDGES for r,S in cuts.items() if (i in S) != (j in S)
            for x,e in ((i,j),(j,i))}
    z = {(x,b):D(row[165+x*10+i])/V for i,b in enumerate(EDGES) for x in range(5)}
    t = D(row[215])/V
    ll = dict(zip(EDGES[7:],[D(x)/V for x in row[216:]]))
    def shift(b):
        candidates = []
        for r,S in cuts.items():
            if len(S.intersection(b))!=1:
                continue
            total = D(0)
            for side in (S,set(range(5))-S):
                e, = set(b)-side
                s = sum((-(cost[x,e,r]+z[x,b])/tau).exp() for x in side)
                total += s**(tau/lam)
            candidates.append(lam*total.ln())
        need(len(candidates)==8, "wrong cut count")
        return max(candidates)
    shifts = {b:shift(b) for b in EDGES}
    def deductions(x,b):
        if b not in ll:
            return D(0)
        if x<2:
            return t
        return min(ll[tuple(sorted((x,e)))] for e in b if x!=e)
    penalty = eta*((1-(-a/eta).exp())/(1-((t-a)/eta).exp())).ln() if a else D(0)
    def beta(x):
        n = sum(D(weights[b])/PDEN*((z[x,b]+shifts[b]-deductions(x,b))/gamma).exp() for b in EDGES)
        high = sum(weights[e,x] for e in (0,1)) if x>=2 else 0
        return v[x]-gamma*(n-1)-ell-bias[x]+eps*C_STAR-penalty*high/KDEN
    pairs = {}
    for (x,e,r), c in cost.items():
        b = tuple(sorted((x,e)))
        pairs[x,e,3*r] = c + ll.get(b,0)
        if a and b in ll:
            pairs[x,e,3*r+1] = c+a-(eta*LN2 if x>e else 0)
            pairs[x,e,3*r+2] = c+a-(eta*LN2 if x<e else 0)
    result = oracle([b"r " + line(header+row)])
    bounds = result[0]
    need(len(bounds)==15,"missing normalization or budget")
    for b,value in zip(EDGES,bounds[:10]):
        need(shifts[b] <= D(value)/Q <= shifts[b]+D("1e-12"),(b,shifts[b],D(value)/Q))
    worst = D(0)
    for x,value in enumerate(bounds[10:]):
        err = beta(x)-D(value)/Q
        need(0 <= err < D("5e-9"),(x,beta(x),D(value)/Q,err))
        worst = max(worst,err)
    for i,j,k,code,cx,cy in result[1:]:
        need(weights[i,j]==k, (i,j,k))
        for x,e,price in ((i,j,cx),(j,i,cy)):
            exact = pairs.pop((x,e,code))
            need(exact <= D(price)/Q <= exact + D("1e-13"),(x,e,code,price,exact))
    need(not pairs,"missing directed costs")
    return len(result[1:])*2,worst


def rows():
    cases = []
    for t in [0,1,103000000,139999999]:
        row = [RNG.randint(-V,2*V) for _ in range(5)]
        row += [RNG.randint(13000000000,15000000000) for _ in range(160)]
        row += [RNG.randint(-V//10,V//10) for _ in range(50)]
        row += [t, 1, 120000000, 140000000]
        cases.append((PARAMS+K+TARGET,row))
    extreme = [U,U-1,U,U,693147]+ZERO_K+[V,V,-V,0,-V,V]
    row = [100*V, -100*V, 0, V, -V] + [-V, 80*V]*80 + [20*V,-20*V]*25
    cases.append((extreme,row+[6931470000-1,6931470000,0,1]))
    # The positive exponent is still appreciable at the smallest gamma.
    low = [1,1,1,0,0]+ZERO_K+[0]*6
    cases.append((low,[2*V]*5 + [13862830000]*160 + [0]*54))
    outcomes = [independent_row(header,row) for header,row in cases]
    print(f"Verified {sum(n for n,_ in outcomes)} directed prices plus all shifts and budgets "
          f"on {len(cases)} rows. Max beta rounding loss {max(e for _,e in outcomes):.3e} nats.")


if __name__ == "__main__":
    cli()
    arithmetic()
    rows()
