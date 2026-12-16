"""Adverse profiles, one exact physical realization, and the volume calculation."""

from fractions import Fraction as Q
from math import comb
import subprocess
import sys

from rows import D, EDGES, SITES, P, coefficients, edge, encode, node, require, rows, separated


def log_range(r):
    """Rational lower and upper bounds. The log of zero is never evaluated."""
    require(r > 0, "positive argument")
    n = 0
    while r < 1:
        r *= 2
        n -= 1
    while r >= 2:
        r /= 2
        n += 1

    def terms(q):
        z = (q - 1) / (q + 1)
        return sum(2 * z**j / j for j in range(1, 32, 2))

    approx = terms(r) + n * terms(Q(2))
    err = (abs(n) + 1) * Q(18, 8 * 33 * 3**33)
    return approx - err, approx + err


def profile(a, b, weights, parts, physical=False):
    belief = [Q(z, sum(weights)) for z in weights]
    cuts = {g: sum(1 << int(i) for i in s) for g, s in zip(EDGES, parts)}
    k, v = coefficients(a, b, SITES)
    base = node(0)[0]
    lo = hi = fee = Q(0)
    for g in EDGES:
        x, y = g
        m = cuts[g]
        require(separated(m, x, y), "one separating cut")
        s = belief[x] + belief[y]
        q = {}
        for old, loss in ((x, y), (y, x)):
            side = [u for u in SITES if not separated(m, old, u)]
            if physical:
                require(a == b == 0, "actual law on the cycle only")
                raw = {u: belief[u] * base[edge(u, loss)] *
                       (cuts[edge(u, loss)] == m) for u in side}
            else:
                raw = {u: Q(1) for u in side}
            for u in side:
                q[u] = (belief[old] / s) * raw[u] / sum(raw.values())
                if u != old:
                    fee += s * q[u] * v[m, loss, old, u] / (4 * D * P)
            require(sum(q[u] for u in side) == belief[old] / s, "orientation")
        require(sum(q.values()) == 1, "redraw mass")
        for h in EDGES:
            i, j = h
            mass = q[i] + q[j]
            if mass:
                lower, upper = log_range(5 * mass / 2)
                c = s * k[g, h] * mass / (4 * D**2)
                lo += c * lower
                hi += c * upper
    return lo, hi, fee


def profiles():
    belief = (404, 325, 102, 90, 79)
    cuts = ("12", "2", "3", "4", "2", "3", "4", "34", "04", "04")
    bound = Q(780492, 10**9)
    lo, hi, fee = profile(0, 0, belief, cuts)
    require(hi < bound < lo + fee, "cycle profile")
    print("cycle unpriced", float(hi), "fee", float(fee))
    # First report s has b(s|x)=l_x/1000. Use the indicated cut on both reports.
    # The complement has probability 4/5 and posterior (1000-l_x)/4000.
    for w in (belief, tuple(1000 - a for a in belief)):
        lo, hi, fee = profile(0, 0, w, cuts, physical=True)
        require(fee == 0 and lo > bound, "physical redraw")
        print("actual projection", float(lo), float(hi), "fee", fee)
    lo, hi, fee = profile(0, 4, (313, 104, 88, 420, 75),
                          ("1", "2", "01", "4", "23", "1", "34", "2", "34", "4"))
    require(hi + fee < bound, "skipped middle knot")
    print("direct 0 to 4 mixed row with no tilt", float(hi + fee))


def volume():
    # Integrate r^4 for r in [0,1] and
    # r^4 - 6*r^2*(r-1)^2 + 4*r*(r-1)^3 + (5/2)*(r-1)^4 on [1,2].
    def integral(z):
        return sum(Q(comb(4-z, j), z+1+j) for j in range(5-z))

    full = Q(1, 5) + integral(0) - 6*integral(2) + 4*integral(3) + Q(5, 2)*integral(4)
    outside_one = Q(3, 10)**5 / 5 + Q(3, 10)**5 / 30
    fraction = 1 - 10 * outside_one / full
    require(full == Q(5, 2) and fraction == Q(997732, 10**6), "volume")
    print("covered fraction", fraction)


def rates():
    ln2 = log_range(Q(2))[0]
    ln3 = log_range(Q(3))[1]
    c = log_range(Q(5, 2))[1]
    for d, bounds in ((782000, (132079991, 52831997, 52832029)),
                      (800000, (132077394, 52830958, 52831380))):
        y = (c - Q(d, P)) / ln2
        rates = (y, 2*y/5, ln3/(8*ln2) + y/4)
        require(all(z < Q(m, 10**8) for z, m in zip(rates, bounds)), "rates")
        print("outward bounds", *(str(Q(m, 10**8)) for m in bounds))


def rejection(checker):
    cert = list(rows())
    key, target, tilt, k, v = cert[0]
    for name, row in (
        ("unpriced", (key, target, tilt, k, dict.fromkeys(v, 0))),
        ("low target", (key, 780492, tilt, k, v)),
    ):
        r = subprocess.run([checker], input="1\n" + encode(row) + "\n", text=True,
                           capture_output=True, check=False)
        require(r.returncode == 1 and "Failure:" in r.stderr, "rejection")
        print("rejected", name, r.stderr.strip())


if __name__ == "__main__":
    profiles()
    volume()
    rates()
    if len(sys.argv) == 2:
        rejection(sys.argv[1])
