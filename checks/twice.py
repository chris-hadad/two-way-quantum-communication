"""All-strength estimate with double edges, signs and stochastic binning."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Enable assertions.")


def log_bounds(x):
    r = (x - 1) / (x + 1)
    assert 0 < r <= Q(1, 2)
    lo = sum(2 * r**j / j for j in range(1, 61, 2))
    return lo, lo + 2 * r**61 / (61 * (1 - r**2))


def estimates():
    d = Q(81, 10**5)
    assert Q(35, 36) ** 6 > Q(5, 6)
    upper = (3 * d + 2 * log_bounds(Q(633, 625))[1]) / log_bounds(Q(6, 5))[0]
    assert upper < Q(153, 1000)
    z = Q(272, 1000)
    b = Q(25, 1000)
    total = sum(
        Q(comb(k - 1 + a, a), k) * z**k * b**a
        for k in range(1, 8)
        for a in range(1, k + 3)
        if (a - k) % 2 == 0 and (k, a) not in ((1, 1), (3, 1))
    )
    y = z / (1 - b)
    total += y**8 / (8 * (1 - y))
    assert Q(2, 3) * total < Q(88, 10**6)
    assert Q(2, 9) * z**3 * b < Q(112, 10**6)
    for n, cap in ((6, 175), (9, 12)):
        assert (Q(13, 31) ** n - Q(12, 31) ** n) / (2 * n) < Q(cap, 10**6)
    assert 88 + max(175, 112 + 12) < 270
    lower = (
        1 - 2 * (d + log_bounds(Q(31, 30))[1] + Q(27, 10**5)) / log_bounds(Q(13, 12))[0]
    )
    assert lower > Q(1537, 10000)
    bound = Q(132076, 10**5)
    assert log_bounds(Q(5, 2))[1] - d < bound * log_bounds(Q(2))[0]
    assert bound * log_bounds(Q(2))[1] < Q(5, 6) * log_bounds(Q(3))[0]
    print("Incompatible orientation requirements", float(upper), float(lower))


def direct(edges):
    n = len(set().union(*edges))
    m = len(edges)
    assert set().union(*edges) == set(range(n))
    counts = Counter(i for edge in edges for i in edge)
    assert all(k <= 2 for k in counts.values())
    pairs = [
        (j, k)
        for j, k in combinations(range(m), 2)
        for _ in set(edges[j]).intersection(edges[k])
    ]
    masks = tuple(product((0, 1), repeat=m))
    independent = [a for a in masks if not any(a[j] and a[k] for j, k in pairs)]
    for mask in masks:
        live = sum(mask)
        both = sum(mask[j] * mask[k] for j, k in pairs)
        weight = sum(
            Q(1, 5) ** sum(a)
            for a in independent
            if all(x <= y for x, y in zip(a, mask))
        )
        # Raise to the sixth power to clear the fractional exponent.
        assert weight**6 >= Q(6, 5) ** (6 * live - both)

    signs = tuple(product((-1, 1), repeat=m))
    marks = (1, -1, 0, 0, 0)
    # Full, single and empty intersections of the marks on shared axes.
    for mode in range(3):
        hist = Counter()
        raw = Counter()
        for x in product(range(5), repeat=n):
            u = tuple(
                prod(marks[(x[i] + mode * j) % 5] for i in e)
                for j, e in enumerate(edges)
            )
            hist[u] += prod(12 + int(x[i] in (i % 5, (i + 1) % 5)) for i in range(n))
            raw[u] += 1
        avg = Q()
        for u in hist:
            terms = {b: prod(1 + x * y for x, y in zip(u, b)) for b in signs}
            assert sum(terms.values()) == 2**m
            # A nonlinear noisy merge. The plus probability is one quarter
            # or three quarters according to a strict majority.
            bins = [
                sum((2 + s * (1 if sum(b) > 0 else -1)) * v for b, v in terms.items())
                for s in (-1, 1)
            ]
            assert min(bins) > 0 and sum(bins) == 4 * 2**m
            avg += raw[u] * sum(
                Q(1, 5) ** sum(a)
                for a in independent
                if all(not flag or val for flag, val in zip(a, u))
            )
        assert avg == 5**n * sum(Q(8, 625) ** sum(a) for a in independent)
        assert avg <= 5**n * Q(633, 625) ** m
        for bvec in signs:
            direct_sum = sum(
                freq * prod(1 + y * v for y, v in zip(bvec, u))
                for u, freq in hist.items()
            )
            expanded = sum(
                prod(v**flag for v, flag in zip(bvec, mask))
                * prod(
                    sum(
                        (12 + int(x in (i % 5, (i + 1) % 5)))
                        * prod(
                            marks[(x + mode * j) % 5]
                            for j in range(m)
                            if mask[j] and i in edges[j]
                        )
                        for x in range(5)
                    )
                    for i in range(n)
                )
                for mask in masks
            )
            assert direct_sum == expanded
    print("Axes, triples, shared axes, direct words", n, m, len(pairs), 5**n)


if __name__ == "__main__":
    estimates()
    for size in (2, 3, 4):
        graph = [(0, 1, 2), (0, 1, 3), (2, 3, 4), (2, 3, 5)][:size]
        if size == 4:
            graph = [(0, 1, 2), (0, 1, 3), (2, 4, 5), (3, 4, 5)]
        direct(graph)
