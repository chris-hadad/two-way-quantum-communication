"""Hidden settings and all-action disclosure bounds on the one-percent input."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod
from marks import EDGES, MARKS, P, SINGLE, SITES, U, W, X, lg, outward


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def simulation():
    # (mass in units of 1/24, three binary labelings, plus chance on ---)
    for bits in product((-1, 1), repeat=3):
        if prod(bits) == -1:
            yield 2, tuple((1, -1, b, b, b) for b in bits), F(0)
    blank = (1, 1, -1, -1, -1)
    yield 5, (blank,) * 3, F(4, 5)
    for i in range(3):
        yield 1, tuple((1, 1, -1, 1, 1) if i == j else blank for j in range(3)), F(0)
    for bits in product((0, 1), repeat=3):
        if sum(bits) >= 2:
            for letter in (3, 4):
                marks = tuple(1 if j == letter else b for j, b in enumerate(blank))
                yield 1, tuple(marks if b else blank for b in bits), F(0)


def check_simulation():
    settings = list(simulation())
    assert sum(w for w, _, _ in settings) == 24
    assert len(settings) == len({m for _, m, _ in settings}) == 16
    for x, values in zip(X, MARKS):
        mean = F(0)
        for w, maps, q in settings:
            labels = [m[i] for i, m in zip(x, maps)]
            mean += w * (prod(labels) + 2 * q * (max(labels) < 0))
        assert mean == 8 * sum(values)
    columns = {tuple(sum(v) for x, v in zip(X, MARKS) if x[0] == i) for i in SITES}
    assert len(columns) == 5
    print("plus numerators", sorted(Counter(3 + sum(m) for m in MARKS).items()))


@cache
def column(mark):
    # Group by the occupied endpoint marks. Retain every allowed placement
    # of the other three sites, recording side size and sum of marks.
    mass, choices = Counter(), defaultdict(set)
    for (i, j), w in zip(EDGES, SINGLE):
        a, b = sorted((mark[i], mark[j]))
        mass[a, b] += w
        other = [mark[k] for k in SITES if k not in (i, j)]
        for bits in product((0, 1), repeat=3):
            d = 1 + sum(bits)
            z = a + sum(u * v for u, v in zip(bits, other))
            choices[a, b].add(((a, d, z), (b, 5 - d, sum(mark) - z)))
    assert sum(mass.values()) == 100
    return mass, choices


@cache
def charge(box, q):
    marks, sizes, sums = zip(*box)
    d, z, m = map(prod, (sizes, sums, marks))
    if q is None:
        # Single component, fair at zero. This includes deterministic parity.
        return tuple(
            (1 + s * m) * lg(d + s * z, 1 + s * m)[1] if 1 + s * m else 0
            for s in (-1, 1)
        )
    # Allow both outcomes on the all-negative cell, regardless of q.
    bottom = prod((i - j) // 2 for i, j in zip(sizes, sums))
    rank = ((d - z) // 2, (d + z) // 2 + bottom)
    plus = q if max(marks) < 0 else int(m == 1)
    return tuple(2 * lg(n)[1] if b else 0 for n, b in zip(rank, (1 - plus, plus)))


def cap(marks, q=None):
    weights, options = zip(*(column(mark) for mark in marks))
    total = 0
    for names in product(*weights):
        best = (0, 0)
        for cut in product(*(d[k] for d, k in zip(options, names))):
            by_sign = tuple(map(sum, zip(*(charge(box, q) for box in product(*cut)))))
            best = tuple(map(max, best, by_sign))
        total += sum(best) * prod(d[k] for d, k in zip(weights, names))
    return F(total, 16 * 10**6 * P)


def worst(family, q):
    return max(cap(m, q) for m in combinations_with_replacement(family, 3))


def show(label, bound):
    print(label, outward(bound, bound, 8)[1])


if __name__ == "__main__":
    check_simulation()
    # D signs can be flipped on any axis, which only renames the parity.
    d = worst(((1, -1, -1, -1, -1), (1, -1, 1, -1, -1)), None)
    together = [(1, 1, -1, -1, -1), (1, 1, -1, 1, -1), (1, 1, -1, 1, 1)]
    p0, p1 = (worst(together, q) for q in (0, 1))
    binary = (d + 2 * (3 * p0 + p1) / 4) / 3
    assert p0 < p1 and binary < F(3576, 1000)
    for label, v in zip(
        ("D", "P q=0", "P q=1", "binary disclosed"), (d, p0, p1, binary)
    ):
        show(label, v)
    w, u = cap((W,) * 3), cap((U,) * 3)
    selector = (w + 2 * u) / 3
    assert selector < F(3718, 1000)
    for label, v in zip(("W", "U or V", "selector disclosed"), (w, u, selector)):
        show(label, v)
