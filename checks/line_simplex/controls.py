"""A dependent physical instrument, exact loss accounting and negative tests."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
import runpy
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Use assertions.")

BASIS = tuple(product(range(5), repeat=5))
ORIENTATIONS = tuple(product((0, 1), repeat=5))
D = F(5, 2) ** 5
N = 5**5
P = [F(i, 10) for i in (1, 2, 3, 4)]
A = [(1, 1, 2, 3, 2), (1, 2, 3, 2, 2), (3, 2, 1, 2, 2), (2, 3, 2, 1, 1)]


# Each local pair has form {0,k}. Other pair columns can use any separating reply.
def vector(x):
    h = sum(x) + prod(1 + i for i in x)
    return tuple(F((0, 1, 2, 2, 4, 5, 6)[(s + h) % 7], 20) for s in range(7)) + (F(0),)


def answer(s, j):
    p = F((90, 95, 117, 130, 150, 201, 500, 0)[s], 1000)
    d = F(j - 2, 100) if s != 7 else F(0)
    return p + d, p - d, 1 - 2 * p


def sides(r):
    return tuple((0,) if i % 2 == r else (0, 4) for i in range(5))


def history(j, o):
    return (
        tuple(a * b for a, b in zip(A[j], o)),
        tuple(a * (1 - b) for a, b in zip(A[j], o)),
    )


class Logs:
    """Sum of rational multiples of log rationals."""

    def __init__(self):
        self.c = Counter()

    def put(self, a, x):
        if a:
            assert x > 0
            self.c[F(x)] += a

    def reduce(self):
        out = Counter()
        for x, a in self.c.items():
            for n, b in ((x.numerator, a), (x.denominator, -a)):
                i = 2
                while i * i <= n:
                    while n % i == 0:
                        n //= i
                        out[i] += b
                    i += 1
                if n > 1:
                    out[n] += b
        return {k: v for k, v in out.items() if v}


@lru_cache(None)
def series(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    v = 2 * sum(z**k / k for k in range(1, 32, 2))
    return v, v + 2 * z**33 / (33 * (1 - z * z))


@lru_cache(None)
def ln(x):
    k = 0
    while x > 2:
        x /= 2
        k += 1
    while x < 1:
        x *= 2
        k -= 1
    a, b = series(x)
    t, u = series(F(2))
    return a + k * (t if k >= 0 else u), b + k * (u if k >= 0 else t)


def report(name, s):
    # Round once after each individual logarithm to avoid huge denominators.
    lo = hi = 0
    for x, a in s.c.items():
        u, v = ln(x)
        lo += (a * (u if a > 0 else v) * 10**15) // 1
        hi -= -(a * (v if a > 0 else u) * 10**15) // 1
    assert (lo // 10**6) == (hi // 10**6)
    print(name, lo // 10**6, "billionths, down")
    return F(lo, 10**15)


def physical():
    likelihood = {x: vector(x) for x in BASIS}
    assert all(sum(v) == 1 and max(v) < F(1, 2) for v in likelihood.values())
    # Each nonempty likelihood has rank at least two across every split.
    zero = (0,) * 5
    for s in range(7):
        for mask in range(1, 16):
            i, j = next(t for t in range(5) if mask >> t & 1), 4

            def cell(a, b):
                x = list(zero)
                x[i] = a
                x[j] = b
                return likelihood[tuple(x)][s]

            assert any(
                cell(a, b) * cell(c, d) != cell(c, b) * cell(a, d)
                for a, b, c, d in product(range(5), repeat=4)
            )
    for s, j in product(range(8), range(4)):
        v = answer(s, j)
        assert min(v) >= 0 and sum(v) == 1
        for r in range(3):
            assert all(0 in k and y not in k for k, y in zip(sides(r), A[j]))
    delta, g, correlation = Logs(), Logs(), Logs()
    delta.put(1, D)
    rows = defaultdict(Counter)
    orientations = {}
    raw = Counter()
    mu = Counter()
    seen = Counter()
    occurrences = 0
    for j, o, s, r in product(range(4), ORIENTATIONS, range(8), range(3)):
        x, e = history(j, o)
        p = P[j] / 32 * answer(s, j)[r]
        t = p * likelihood[x][s]
        raw[s, r, o, x, e] += t
        mu[s, r] += p
        if not t:
            continue
        occurrences += 1
        rows[e, s, r][x] += t
        assert orientations.setdefault((e, s, r), o) == o
        seen[x, s, r] += 1
    assert sum(raw.values()) == 1 and max(seen.values()) == 4
    for v in rows.values():
        total = sum(v.values())
        for w in v.values():
            delta.put(-w, total / w)
    # The log terms in c aggregate to sum m b log(m b/t).
    # The constant terms cancel over all boxes, including unused words.
    total_b = linear = F(0)
    for s in range(8):
        assert sum(mu[s, r] for r in range(3)) == 1
        assert mu[s, 0] == mu[s, 1] == F((90, 95, 117, 130, 150, 201, 500, 0)[s], 1000)
        for r in range(3):
            if not mu[s, r]:
                continue
            total_b += mu[s, r] * sum(v[s] for v in likelihood.values()) / N
            for o in ORIENTATIONS:
                xs = Counter()
                loss = Counter()
                both = Counter()
                for j in range(4):
                    x, e = history(j, o)
                    w = raw[s, r, o, x, e]
                    xs[x] += w
                    loss[e] += w
                    both[x, e] += w
                box = sum(xs.values())
                linear -= box
                if not box:
                    continue
                for w in xs.values():
                    g.put(w, D * w / box)
                for (x, e), w in both.items():
                    if w:
                        correlation.put(w, w * box / (xs[x] * loss[e]))
    assert total_b == 1 and total_b + linear == 0
    check = Logs()
    for term, sign in ((delta, 1), (g, -1), (correlation, -1)):
        for x, a in term.c.items():
            check.put(sign * a, x)
    assert not check.reduce()
    print("occurrences", occurrences, "actual positive loss rows", len(rows))
    assert report("Delta", delta) > 3
    assert (
        report("G", g) > 0
        and report("omitted conditional information", correlation) > 0
    )
    assert not any(t for (s, *_), t in raw.items() if s == 7)


def heavy():
    # The law of X-s on a uniform prior. Every line through the exceptional
    # atom tilts toward the same first name. All other lines are shifts of w.
    w = [F(i, 25) for i in (9, 7, 5, 4, 0)]
    eps = F(2, 25)
    weight = {x: (1 - eps) * prod(w[i] for i in x) + eps * (not any(x)) for x in BASIS}
    assert sum(weight.values()) == 1
    assert N * max(weight.values()) > 267 and 4 * max(weight.values()) < F(35, 100)
    # Lower bound the single-letter split by looking just at zero events.
    p = w[0]
    a = (1 - eps) * p + eps
    b = (1 - eps) * p**4 + eps
    c = (1 - eps) * p**5 + eps
    z = Logs()
    for x, y in [
        (c, a * b),
        (a - c, a * (1 - b)),
        (b - c, (1 - a) * b),
        (1 - a - b + c, (1 - a) * (1 - b)),
    ]:
        z.put(x, x / y)
    assert report("projected dependence", z) > F(".04")
    fee = (1 - b) * F(".75") * 2 * F(".0975") ** 2
    assert fee > F(".012")
    print("minimum hidden-level deduction on unchanged lines", fee)
    # A four-name example with two unequal heights attaining g=0 on
    # matched halves. Splitting the column into top-k masks has a real cost.
    v = (F(7, 20), F(7, 20), F(3, 20), F(3, 20), F(0))
    charge = Logs()
    for fraction, n in [(F(2, 5), 2), (F(3, 5), 4)]:
        for i in range(n):
            charge.put(fraction / n, 1 / (n * v[i]))
    assert report("two-height top-k charge", charge) > F(".19")


def six_line():
    # Common h and m_j prices cannot repair this unconstrained extension.
    d = F(5, 2) ** 6
    rare = F(1, 2) / (d - 2)
    assert rare == F(32, 15497)
    assert 2 * (1 - rare) + rare * d == F(5, 2)
    assert (1 - rare) / 2 > F(".15")
    value = rare * (F(".75") * (1 + 5 * F(".87")) + F(".015")) - (1 - rare) * F(
        ".131"
    ) * F(".041")
    assert value < F(".002957")
    print("six-flag local upper bound", value)


def failures(exe):
    check = runpy.run_path("replay.py")["check"]
    err = b"pass 0 4 3 2 1 1 1 1 1"
    good = b"s 1 0\n-27313 0 0\n-27313 0 0\n"
    check("04", good, err)
    for bad, log in [
        (b"", err),
        (good[:-12], err),
        (good.replace(b"s 1", b"s 0"), err),
        (good, err.replace(b"0 4", b"1 4")),
    ]:
        try:
            check("04", bad, log)
        except (AssertionError, ValueError, IndexError):
            continue
        raise AssertionError("malformed group accepted")
    result = subprocess.run([exe, "0", "4", "1"], capture_output=True)
    assert (
        result.returncode == 3
        and not result.stdout
        and result.stderr.startswith(b"unfinished ")
    )
    pins = runpy.run_path("replay.py")["inventory"]()
    assert len(pins) == 16
    assert len(good) != pins["04"][0]
    print("four malformed records and one early stop rejected")


if __name__ == "__main__":
    physical()
    heavy()
    six_line()
    failures(sys.argv[1])
