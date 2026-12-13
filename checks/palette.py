"""Certify the nine-color upper bound by integer and rational arithmetic."""

from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def profiles(total=64, length=9, least=1):
    if length == 1:
        if total >= least:
            yield (total,)
        return
    for i in range(least, total // length + 1):
        for tail in profiles(total - i, length - 1, i):
            yield (i,) + tail


def assignment():
    # Both retained colors in this outside row must be in the union
    # of the removed row and column, and have to be distinct.
    counts = [0] * 4
    for values in product(range(9), repeat=3):
        missing = sum(c % 3 != j for j, c in enumerate(values))
        possible = set()
        for i, j in product(range(3), repeat=2):
            kept = {values[t] for t in range(3) if t != j}
            if len(kept) == 2 and all(c // 3 == i or c % 3 == j for c in kept):
                possible.add(i)
        if len(possible) > 1:
            counts[missing] += 1
    assert counts == [0, 0, 180, 156]
    print("Ambiguous target rows by number missing", counts)


def continuation(d, b, w100, g100):
    # Raise the products to 100 to remove the fractional exponents.
    w = Q(w100, 100)
    u = 1 - Q(1, d[-1])
    z = 1 - (1 - w) / d[-1]
    g = g100
    factor = Q(d[-1], d[0]) ** 100 / 4 ** (100 - g)
    assert factor < 1
    bad = factor / w ** (9 * g)
    good = max(z**b, u * z ** (b - 1), u**2 * z ** max(0, sum(d[:3]) - 18), u**3) ** g
    return prod(d) ** 100 * max(bad, good)


def certify():
    # Generate all positive compositions for the Cartesian comparison,
    # independently of the routine for unordered color sizes.
    rows = [z for z in product(range(1, 7), repeat=3) if sum(z) == 8]
    assert len(rows) == 21
    sizes = set(
        tuple(sorted(a * b for a, b in product(r, c))) for r in rows for c in rows
    )
    assert (4, 6, 6, 6, 6, 9, 9, 9, 9) in sizes
    assert 63**8 < 8**8 * 7**9
    assert all(h**h >= 4 ** (h - 1) for h in range(1, 10))
    tests = {
        (6, 6, 6, 7, 7, 8, 8, 8, 8): (4, 56, 16),
        (6, 6, 7, 7, 7, 7, 7, 8, 9): (5, 58, 15),
        (6, 6, 7, 7, 7, 7, 8, 8, 8): (5, 63, 19),
        (6, 7, 7, 7, 7, 7, 7, 7, 9): (6, 61, 16),
        (6, 7, 7, 7, 7, 7, 7, 8, 8): (6, 59, 17),
        (7, 7, 7, 7, 7, 7, 7, 7, 8): (7, 59, 19),
    }
    count = processed = 0
    plain = 7**9
    largest = 0
    worst = Q(7**9)
    for d in profiles():
        count += 1
        p = prod(d)
        if p <= 7**9:
            continue
        processed += 1
        distance = min(sum(abs(u - v) for u, v in zip(d, s)) for s in sizes)
        assert distance % 2 == 0 and distance > 0
        b = distance // 2
        assert d[0] >= 5 and d[-1] <= 10
        if d in tests:
            expected, w, g = tests.pop(d)
            assert expected == b
            largest = max(largest, continuation(d, b, w, g))
        else:
            plain = max(plain, p)

        def price(w):
            good = p * (1 - (1 - w) / d[-1]) ** b
            bad = p * Q(d[-1], 4 * d[0]) / w**9
            return max(good, bad)

        best = min(price(Q(j, 100)) for j in range(80, 101))
        worst = max(worst, best)
    assert processed == 22
    assert worst == Q(85796988163770387, 2048000000)
    assert worst**500 < 2 ** (9 * 1407) < 3 ** (16 * 500)
    print("Sorted profiles", count, "weighted", processed, "maximum price", worst)
    assert not tests and plain == 43025920
    assert largest < plain**100
    assert plain**20000 < 2 ** (9 * 56353) < 3 ** (16 * 20000)
    print("Full continuation below 2.81765. Largest unweighted product", plain)


if __name__ == "__main__":
    assignment()
    certify()
