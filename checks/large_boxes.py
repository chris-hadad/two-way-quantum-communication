"""Four first answers when most actual large boxes have nearly uniform marginals."""

from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement as multisets, permutations, product
from math import comb, isqrt, prod
import sys

if not __debug__:
    raise SystemExit("Enable assertions.")

SIDE = (11, 12, 13, 14, 22, 23)
PEAK = {7: 66500, 8: 21000, 9: 64000, 10: 23000, 11: 51000, 12: 27600}
SHIFT = {7: Q(215, 10000), 9: Q(5, 100), 11: Q(4, 100)}
DEPTH = {7: 11, 9: 6, 11: 6}
MICRO = 10**6
UNIT = 10**15
BASE = Q(95, 100)


def ceil(y):
    return -(-y // 1)


def upper(z):
    """An upper bound on exp(-z) for nonnegative rational z."""
    assert z >= 0
    term = total = Q(1)
    for j in range(1, 32):
        term *= z/j
        total += term
    return 1/total


@cache
def squares():
    data = []
    for i in range(810, 1000):
        b = Q(i, 1000)
        s = b*(1-b**2)
        u = ceil(UNIT*upper(1/b**2-1)/b**6)
        remainder = ceil(UNIT*upper(1/(s+Q(1, 100))**2-1))
        assert s+Q(1, 100) < b and remainder*10**4 <= u
        assert (s*UNIT).denominator == 1
        data.append((int(s*UNIT), u, remainder))
    return data


def large(a, target, ratio):
    """Try all poles. A single valid square is sufficient."""
    num, den = a.numerator, a.denominator
    r = isqrt((a*ratio*UNIT**2)//1)
    assert r*r <= a*ratio*UNIT**2 < (r+1)**2
    cap = target*den*UNIT**3 // 1
    for s, u, e in squares():
        inner = (UNIT**2 - 2*s*r)*den + s*s*num
        assert inner >= 0
        if u*inner + e*num*UNIT**2 <= cap:
            return True
    return False


def exp_lower(z):
    return 1-z+z*z/2-z**3/6


def charge(n, m, peak, word, ratio):
    """Find a fee in millionths, verifying the chosen value directly."""
    v = m*Q(2, 5)**n
    beta = SHIFT[n] if word else Q(0)
    if v <= 1:
        y = (1-v)/(1+v)
        log_floor = 2*sum(y**j/j for j in range(1, 24, 2))

    def passes(trial):
        d = Q(trial, MICRO)
        if word:
            lam = 1+beta-d
            target = lam*exp_lower(beta)
        else:
            lam = Q(1)
            target = exp_lower(d)
        assert lam > 0
        if target >= 1:
            return True
        if v <= 1:
            if word:
                return lam*v <= 1 and log_floor + lam*v - 1 >= beta
            return log_floor + v - 1 >= d
        return large(v*lam, target, ratio)

    lo, hi = -ceil(beta**2*MICRO), peak+1
    assert passes(lo)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if passes(mid):
            lo = mid
        else:
            hi = mid
    assert passes(lo)
    return lo


@cache
def products(signature):
    if not signature:
        return {1: 1}
    counts = Counter()
    for p, w in products(signature[:-1]).items():
        for k in divmod(signature[-1], 10):
            counts[k*p] += w
    return dict(counts)


def ranks(n, word, ratio=BASE):
    peak = PEAK[n] if word or n != 9 else 62000
    volumes = {2**i*3**j for j in range(n+1) for i in range(2*(n-j)+1)}
    cost = {m: charge(n, m, peak, word, ratio) for m in volumes}
    assert all((-2500 if word else 0) <= v <= peak for v in cost.values())
    scores = {}
    for signature in multisets(SIDE, n):
        box = products(signature)
        assert sum(box.values()) == 2**n
        assert sum(v*w for v, w in box.items()) == prod(
            sum(divmod(a, 10)) for a in signature
        )
        scores[signature] = sum((peak-cost[v])*(v if word else 1)*w for v, w in box.items())
    assert len(scores) == comb(n+5, 5)
    rows = sorted(((s, a) for a, s in scores.items()), reverse=True)
    return rows, {m: peak-c for m, c in cost.items() if c < peak}


@cache
def matching(first, second):
    """All relative alignments, modulo changing the order of the axes."""
    if not first:
        return ((),)
    seen = set()
    for t in set(second):
        j = second.index(t)
        for tail in matching(first[1:], second[:j]+second[j+1:]):
            seen.add(tuple(sorted(((first[0], t), *tail))))
    return sorted(seen)


@cache
def joins(a, b, count):
    def letters(side):
        i, j = divmod(side, 10)
        return (i,)*i+(j,)*j+(0,)*(5-i-j)

    first = letters(a)
    types = sorted({tuple(sorted((v, w) for v, w in zip(first, other) if v*w))
                    for other in permutations(letters(b))})
    groups = []
    for cols in multisets(types, count):
        hist = {(1, 1): 1}
        for col in cols:
            nxt = Counter()
            for k, z in hist.items():
                for u, v in col:
                    nxt[k[0]*u, k[1]*v] += z
            hist = nxt
        groups.append(tuple((u, v, z) for (u, v), z in hist.items()))
    return groups


def joint_score(a, b, profit):
    """Minimum pair saving. Cache the longest block conditional on the other products."""
    best = MICRO * 5**len(a)
    count = 0
    for alignment in matching(a, b):
        groups = [joins(x, y, c) for (x, y), c in Counter(alignment).items()]
        groups.sort(key=lambda g: -len(g[0]))
        memory = {}

        def partial(i, j):
            if (i, j) not in memory:
                memory[i, j] = [sum(z*min(profit.get(i*u, 0), profit.get(j*v, 0))
                                    for u, v, z in one) for one in groups[0]]
            return memory[i, j]

        for tail in product(*groups[1:]):
            hist = {(1, 1): 1}
            for cols in tail:
                nxt = Counter()
                for (u, v), z in hist.items():
                    for x, y, w in cols:
                        nxt[u*x, v*y] += z*w
                hist = nxt
            scores = [0]*len(groups[0])
            for (i, j), z in hist.items():
                for k, sub in enumerate(partial(i, j)):
                    scores[k] += z*sub
            count += len(scores)
            best = min(best, min(scores))
    assert count and best >= 0
    return best, count


def saving(order, pair):
    total = 0
    for j, i in enumerate(order):
        if j:
            total += max(pair[i, k] for k in order[:j])
    return total


def seven():
    """Saving for three or four full seven-site signatures."""
    high = list(map(set, combinations(range(5), 3)))
    axes = {tuple(sorted(int(i in a) + 2*int(i in b) + 4*int(i in c)
                         for i in range(5))) for a, b, c in product(high, repeat=3)}
    assert len(axes) == 15 and 5**7 < 2**17
    # Pack counts in 17-bit fields at indices k1 + 8*k2 + 64*k3.
    shifts = [tuple(17*((m & 1) + 8*((m >> 1) & 1) + 64*(m >> 2)) for m in col)
              for col in sorted(axes)]
    visits = 0
    first = second = 12*5**7

    def visit(x, steps, start):
        nonlocal visits, first, second
        if not steps:
            visits += 1
            both = sum((x >> (17*(4*73+(i-4)*step))) & 131071
                       for step in (1, 8, 64) for i in range(8))
            three = (x >> (17*4*73)) & 131071
            first = min(first, both-three)
            second = min(second, 4*both-3*three)
            return
        for i in range(start, len(shifts)):
            visit(sum(x << j for j in shifts[i]), steps-1, i)

    visit(1, 7, 0)
    assert (visits, first, second) == (116280, 15648, 63464)
    print("Triple types and minima", visits, first, second)


def words(n, ratio=BASE):
    rows, profit = ranks(n, True, ratio)
    peak, d = PEAK[n], DEPTH[n]
    unit = 5**n
    pair = Counter()
    assert rows[0][1] == (23,)*n
    tests = 0
    for i, j in multisets(range(d), 2):
        amount, count = joint_score(rows[i][1], rows[j][1], profit)
        pair[i, j] = pair[j, i] = amount
        tests += count

    hits = 0
    best_other = Q(0)
    full = None
    if n == 7:
        seven()
    for group in multisets(range(d+1), 4):
        hits += 1
        total = sum(rows[i][0] for i in group)
        take = max(saving(order, pair) for order in set(permutations(group)))
        if n == 7 and group[2] == 0:
            take = max(take, profit[648]*15648 + pair[0, group[3]])
            if group[3] == 0:
                take = max(take, profit[648]*Q(63464, 3))
        charge0 = peak - Q(total-take, unit)
        if group[3] == 0:
            full = charge0
        elif charge0 < peak-best_other:
            best_other = peak-charge0
    assert hits == comb(d+4, 4)
    rest = peak-best_other
    print(n, "signatures, pairs, placements, groups", len(rows), comb(d+1, 2), tests, hits)
    print(n, "full, other, floor in billionths", full, rest, min(full, rest)*1000//1, flush=True)
    if n == 9:
        # A second, separately valid bound on the same tuples. Only full shapes need credit.
        _, q = ranks(9, False, ratio)
        assert all(m not in q for m in products((23,)*9) if m != 3888)
        cross = min(comb(i, i//2)*comb(9-i, 5-i//2) for i in range(0, 9, 2))
        assert cross == 60 and 4*comb(9, 5)-2*cross == 384
        floor = Q(62000*(512-384), 512)
        return min((23*full+2*floor)/25, 23*rest/25)
    return min(full, rest)


def even(n, ratio=BASE):
    rows, _ = ranks(n, False, ratio)
    top, signature = rows[0]
    val = PEAK[n] - Q(4*top, 2**n)
    print(n, "signatures, largest refund, type, floor in billionths",
          len(rows), top, signature, val*1000//1, flush=True)
    return val


# Round the nominal bound down, the penalty up, and use a smaller allowance.
# Units are billionths of a nat and millionths of actual probability.
EXPECTED = {
    7: (6537161, 68620419, 15000),
    8: (8654187, 21000000, 114000),
    9: (8357547, 64198783, 20000),
    10: (9187812, 23000000, 59000),
    11: (11470267, 51122346, 56000),
    12: (10551890, 27600000, 42000),
}


def controls():
    # A selected marginal can be flat when the pre-report marginal is not.
    # On the high side of a 2:3 cut a full-support line can be flattened.
    prior = (Q(9, 10), Q(1, 20), Q(1, 20))
    likelihood = (Q(1, 18), Q(1), Q(1))
    reduced = [a*b for a, b in zip(prior, likelihood, strict=True)]
    assert reduced == [Q(1, 20)]*3 and sum(reduced) == Q(3, 20)
    # The squared sum of roots divided by three is (sqrt(18)+2)^2/60.
    assert Q(22+4*5, 60) < BASE and 18 < 5**2
    assert charge(9, 3888, 62000, False, BASE) == 0
    # At one site a 2:2 support and a 2:3 support meet on four names.
    counts = {tuple(sorted((v, w) for _, v, w in group)) for group in joins(22, 23, 1)}
    assert counts == {((2, 1), (3, 3)), ((2, 2), (3, 2))}
    # Equal support sizes on two sides still give two different orientations.
    assert products((22,)*7) == {128: 128}


def main():
    if any(s not in {str(n) for n in PEAK} for s in sys.argv[1:]):
        raise SystemExit("Choose distinct lengths between 7 and 12.")
    choose = list(map(int, sys.argv[1:])) or list(PEAK)
    if len(set(choose)) != len(choose):
        raise SystemExit("Choose distinct lengths between 7 and 12.")
    controls()
    for n in choose:
        lower = words(n) if n % 2 else even(n)
        f, beta = Q(PEAK[n], MICRO), SHIFT.get(n, Q(0))
        pen = (beta+(f-beta)/(1+beta-f))*MICRO if n % 2 else Q(PEAK[n])
        if n == 9:
            pen = max(pen, 62000)
        print(n, "nominal lower, penalty upper in billionths, safe error in millionths",
              lower*1000//1, ceil(1000*pen), (lower-781*n)*MICRO//pen)
        m, p, good = EXPECTED[n]
        assert lower*1000//1 == m and ceil(1000*pen) == p
        assert good >= 15000 and m*MICRO - p*good > 781000*n*MICRO
        print("Large-box exception test", n, PEAK[n], m, p, good)
    print("All six lengths passed." if set(choose) == PEAK.keys() else "Partial comparison only.")


if __name__ == "__main__":
    main()
