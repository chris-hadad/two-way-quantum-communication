"""Certify a two-way code at survival 1/2 by integer arithmetic."""

from functools import lru_cache
from math import comb
from pathlib import Path
import lzma

BITS = 48
UNIT = 1 << BITS


def logfloor(a, b):
    """Lower bound for 2^BITS times log2(a/b) when a >= b."""
    assert a >= b >= 1
    p = a.bit_length() - b.bit_length()
    p -= a < b << p
    base = 1 << 160
    x = (a * base) // (b << p)
    assert base <= x < 2 * base
    for _ in range(BITS):
        x = x * x // base
        high = x >= 2 * base
        if high:
            x //= 2
        p = 2 * p + high
    return p


def read(lines):
    actions = {}
    for row in lines:
        n, k, q, direction, i, left = map(int, row.split())
        assert 0 <= q <= k <= n <= 252 and direction in (-1, 1)
        count = k if direction == 1 else n - q
        assert 1 <= i < count and 0 <= left <= n - count
        assert (n, k, q) not in actions
        actions[n, k, q] = direction, i, left
    return actions


def verify(actions):
    reached = set()

    @lru_cache(None)
    def value(n, k, q):
        assert 0 <= q <= k <= n
        if (n, k, q) not in actions:
            # Either hashing direction or discard.
            m = comb(n, k - q)
            return logfloor(max(comb(n, k), comb(n, q), m), m)
        reached.add((n, k, q))
        sign, i, left = actions[n, k, q]
        if sign == -1:
            k, q = n - q, n - k
        t = i + left
        assert 0 < t < n
        prob, weighted = 0, 0
        for a in range(max(0, q - (k - i)), min(q, i) + 1):
            # Given the two groups, count assignments of all survivors.
            w = comb(i, a) * comb(k - i, q - a)
            prob += w
            weighted += w * (value(t, i, a) + value(n - t, k - i, q - a))
        assert prob == comb(k, q)
        return weighted // prob

    numerator = sum(comb(97, j) * value(252, 97, j) for j in range(98))
    denominator = 252 * (1 << 97) * UNIT
    assert reached == set(actions)
    assert numerator * 10**10 > 3050207852 * denominator
    return numerator, denominator, value.cache_info().currsize


def check():
    for n in range(1, 85):
        assert logfloor(1 << n, 1) == n * UNIT
        assert logfloor((1 << n) - 1, 1) < n * UNIT
        assert logfloor(3 << n, 2) == logfloor(3, 2) + n * UNIT
    with lzma.open(
        Path(__file__).with_name("cuts-252.txt.xz"), "rt", encoding="ascii"
    ) as source:
        lines = source.read().splitlines()
    for bad in (["252 97 41 1 98 0"], ["252 97 41 1 12 -1"], lines[:1] * 2):
        try:
            read(bad)
        except AssertionError:
            continue
        raise AssertionError("bad policy accepted")
    actions = read(lines)
    num, den, visited = verify(actions)
    print("Cuts", len(lines), "visited states", visited, "lower bound", num / den)
    print("Certificate", num, den, "beats 0.3050207852")
    try:
        verify({})
    except AssertionError:
        print("Hashing alone fails the target")
    else:
        raise AssertionError("empty policy passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
