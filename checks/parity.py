"""An explicit 252-use policy at half survival, counting every branch.

This recurrence counts survivors. The initial calculation counted losses. All comparisons use integer or rational
lower bounds in units of 2^-48 bits.
"""

import argparse
from fractions import Fraction as F
from functools import cache
from math import comb
from pathlib import Path
import lzma

from certify import UNIT, logfloor, read


@cache
def lg(z):
    z = F(z)
    a, b = z.numerator, z.denominator
    # Shift first so that the integer logarithm always sees a ratio >= 1.
    u = max(0, b.bit_length() - a.bit_length() + 1)
    return logfloor(a << u, b) - u * UNIT


def mix(a, b):
    return a * lg((a + b) / a) + b * lg((a + b) / b)


def four(d, f):
    # Mass 1 for the common occupancy with the loss on this side.
    # The relative rare mass matches its geometric dimension ratio.
    r, s = d // 2, d - d // 2
    t = F((r - 1) * (s - 1), 4 * comb(f, 2))
    main = F(lg(r * s), 2) + lg(comb(f, 2))
    rare = F(lg(r * s), 2) + lg(F((r - 1) * (s - 1), 4))
    return 1 + t, main + t * rare + mix(F(1), t)


def three(d, f, p):
    # The unambiguous no-loss side uses a transversal split in two groups.
    a = (1 - p) / 3
    normal = a * (lg(comb(f, 2)) + 2 * lg(d) + lg((f // 2) * (f - f // 2)))
    return normal + p * lg(F(comb(d, 3), d)) + mix(a, p)


@cache
def leaf(n, k):
    k = min(k, n - k + 1)
    y = F(0)
    if n == 8 and k == 4:
        p = F(1, 23)
        y = (1 - p) * lg(12) + mix((1 - p) / 2, p)
    if k == 4:
        for d in range(4, n // 2 + 1):
            a, x = four(d, n - d)
            b, z = four(n - d, d)
            y = max(y, (x + z) / (a + b))
    if k == 3:
        for d in range(3, n - 1):
            for j in range(1, 11):
                y = max(y, three(d, n - d, F(j, 200)))
    return y // 1


@cache
def probabilities(k, q, i):
    """Count all ways to put q survivors in the two occupied sets."""
    pairs = tuple(
        (j, comb(i, j) * comb(k - i, q - j))
        for j in range(max(0, q - k + i), min(i, q) + 1)
    )
    assert sum(w for _, w in pairs) == comb(k, q)
    return pairs, comb(k, q)


def evaluate(rules, parity=True):
    @cache
    def value(n, k, q):
        assert 0 <= q <= k <= n
        if not q or n == k:
            return 0
        if q == k:
            return lg(comb(n, k))
        if n <= 72 and q > n - k:
            return value(n, n - q, n - k)

        def split(occupied, survived, i, extra):
            size = i + extra
            pairs, denom = probabilities(occupied, survived, i)
            total = 0
            for j, w in pairs:
                total += w * (
                    value(size, i, j) + value(n - size, occupied - i, survived - j)
                )
            return total // denom

        loss_dim = comb(n, k - q)
        best = logfloor(max(loss_dim, comb(n, k), comb(n, q)), loss_dim)
        if n <= 72:
            for u, b in {(k, q), (n - q, n - k)}:
                for i in range(1, u // 2 + 1):
                    # Interchanging the two groups permits a half range at ties.
                    last = (n - u) // 2 if 2 * i == u else n - u
                    for extra in range(last + 1):
                        best = max(best, split(u, b, i, extra))
        elif (n, k, q) in rules:
            sign, i, extra = rules[n, k, q]
            u, b = (k, q) if sign == 1 else (n - q, n - k)
            best = split(u, b, i, extra)
        if parity and q == k - 1:
            best = max(best, leaf(n, k))
        return best

    numerator = sum(comb(97, q) * value(252, 97, q) for q in range(98))
    return numerator, 252 * 2**97 * UNIT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--ordinary", action="store_true", help="Disable the three coherent actions."
    )
    ordinary = parser.parse_args().ordinary
    with lzma.open(
        Path(__file__).with_name("cuts-252.txt.xz"), "rt", encoding="ascii"
    ) as src:
        rules = read(src)
    assert len(rules) == 21411
    assert leaf(12, 4) > lg(45) and abs(leaf(12, 4) - lg(48)) < 5
    assert lg(F(1, 3)) < 0
    num, den = evaluate(rules, parity=not ordinary)
    if ordinary:
        assert num == 3428304169494763492682373092290765000818359208
        assert num * 10**12 > 305020785266 * den
        print("Ordinary comparison", num, den, "beats 0.305020785266")
        return
    assert num == 3442697943788660178497611000192822172070033692
    assert num * 10**10 > 3063014185 * den
    print("Parity certificate", num, den, "beats 0.3063014185")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
