"""Check all outcomes of the half-survival eight-site coherent perturbation."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb
from functools import cache


def subsets(xs, k):
    return map(frozenset, combinations(sorted(xs), k))


def allpaths(p, rare_reads=True):
    # Start from all C(8,4)*4 conditional original histories (S,X,E).
    sites = frozenset(range(8))
    law = {0: p / 2, 2: 1 - p, 4: p / 2}
    for s in subsets(sites, 4):
        for e in s:
            x = s - {e}
            prior = F(1, 280)
            for g in subsets(sites, 4):
                i = len(g & s)
                if i not in law:
                    continue
                w = prior * law[i] / (comb(4, i) * comb(4, 4 - i))
                leftloss = len(g & x) % 2
                h = g if leftloss else sites - g
                assert e in h
                rare = len(h & s) == 4
                assert rare == (len(h & x) == 3)
                for pair in subsets(h, 2):
                    if not rare and len(pair & s) != 1:
                        continue
                    z = w / (6 if rare else 4)
                    a = pair if len(pair & x) < 1 + rare else h - pair
                    assert e in a
                    for guess in a:
                        if rare == rare_reads and guess != e:
                            continue
                        keep = guess == e
                        branch = (g, leftloss, pair, a, guess, keep)
                        yield (
                            branch,
                            e,
                            s,
                            x,
                            rare,
                            z / (1 if rare == rare_reads else 2),
                        )


@cache
def logs(q):
    """Rational lower and upper endpoints for log2(q) for q>=1."""
    assert q >= 1
    p = q.numerator.bit_length() - q.denominator.bit_length()
    p -= q < 2**p
    y = (q - 2**p) / (q + 2**p)

    def lnseries(t):
        a = sum(2 * t**i / i for i in range(1, 41, 2))
        return a, a + 2 * t**41 / (41 * (1 - t * t))

    a, b = lnseries(y)
    lower, u = lnseries(F(1, 3))
    return p + a / u, p + b / lower


def check(p, rare_reads):
    branches = defaultdict(list)
    paths = 0
    for t, e, s, x, r, w in allpaths(p, rare_reads):
        branches[t].append((e, s, x, r, w))
        paths += 1
    assert sum(w for rows in branches.values() for *_, w in rows) == 1
    score = dephased = omitting = F(0)
    for t, rows in branches.items():
        # One environment record, distinct A and B basis labels,
        # constant amplitudes on the common alternative.
        assert len({e for e, *_ in rows}) == 1
        assert len({s for _, s, *_ in rows}) == len(rows)
        assert len({x for _, _, x, *_ in rows}) == len(rows)
        counts = Counter(r for *_, r, w in rows)
        assert counts[False] in (0, 12) and counts[True] in (0, 1)
        assert (len(rows) == 13) == t[-1]
        mass = sum(w for *_, w in rows)
        for *_, r, w in rows:
            a = w * logs(mass / w)[0]
            score += a
            if t[-1]:
                omitting += a
            dephased += w * logs(F(counts[r]))[1]
    assert abs(dephased - (1 - p) * logs(F(12))[1]) < F(1, 10**15)
    print(
        "rare_reads",
        rare_reads,
        "histories",
        paths,
        "branches",
        len(branches),
        "yield",
        float(score),
        "dephased",
        float(dephased),
        "success only",
        float(omitting),
    )
    return score


PRIMES = (2, 3, 5, 7, 11)


@cache
def powers(m):
    assert m > 0
    v = []
    for p in PRIMES:
        a = 0
        while m % p == 0:
            m //= p
            a += 1
        v.append(F(a))
    assert m == 1
    return tuple(v)


@cache
def interval(v):
    lo = hi = F(0)
    for p, a in zip(PRIMES, v):
        lower, h = logs(F(p))
        lo += a * (lower if a >= 0 else h)
        hi += a * (h if a >= 0 else lower)
    return lo, hi


@cache
def conventional(n, k):
    """Optimal ordinary log dimension as a vector of rational prime exponents."""
    assert 1 <= k <= n <= 12
    if k in (1, n):
        return powers(1)
    m = max(comb(n, k), comb(n, k - 1), n)
    best = tuple(a - b for a, b in zip(powers(m), powers(n)))
    for u in {k, n - k + 1}:
        # A split with a zero-occupancy child only discards sites.
        # One such site suffices by recursion, in either orientation.
        if u < n:
            v = conventional(n - 1, u)
            if v != best:
                if interval(v)[0] > interval(best)[1]:
                    best = v
                else:
                    assert interval(v)[1] < interval(best)[0]
        for i in range(1, u):
            for a in range(n - u + 1):
                d = i + a
                # The loss is on the left with probability i/u.
                left = conventional(d, i)
                right = conventional(n - d, u - i)
                lp = powers(comb(d, i))
                rp = powers(comb(n - d, u - i))
                v = tuple(
                    (i * (lhs + y) + (u - i) * (x + r)) / u
                    for lhs, r, x, y in zip(left, right, lp, rp)
                )
                if v != best:
                    if interval(v)[0] > interval(best)[1]:
                        best = v
                    else:
                        assert interval(v)[1] < interval(best)[0]
    return best


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    p = F(1, 23)
    rival = interval(conventional(8, 4))[1]
    for n, dimension in [(8, 12), (12, 45)]:
        # The equal 2+2 occupied cut into halves, then a transversal
        # split in the lossy half, achieves this dimension exactly.
        assert dimension == comb(n // 2, 2) * (n // 4)
        assert conventional(n, 4) == powers(dimension)
    y = check(p, True)
    other = check(p, False)
    assert y > other and y - rival > F(60, 1000)
    print(
        "conventional",
        float(rival),
        "sector gain",
        float(y - rival),
        "per use gain vs same block",
        float((y - rival) / 32),
    )
