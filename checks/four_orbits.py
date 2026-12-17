"""Exact replay from physical diagonal inputs. No numerical packages."""

from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from math import comb, prod

if not __debug__:
    raise SystemExit("Enable assertions.")


def distances(c):
    out = [0] * 4
    for x, y in combinations(c, 2):
        out[sum(a != b for a, b in zip(x, y)) - 1] += 1
    return tuple(out)


def box(d, right=False):
    labels = [range(4 - k, 4) if right else range(k) for k in d]
    return list(product(*labels))


def physical():
    core = box((1, 3, 3, 3))
    shapes = [
        (48, box((2, 3, 2, 4))[:39], (122, 271, 258, 90)),
        (1412, box((2, 3, 3, 3))[:39], (117, 264, 264, 96)),
        (33, core + box((1, 1, 3, 4), True), (111, 216, 225, 189)),
        (7, core + box((3, 1, 1, 4), True), (111, 198, 189, 243)),
        (100, box((2, 3, 3, 3))[:40], (120, 276, 280, 104)),
    ]
    # Count local labels and survivor letters directly at one site.
    labels = list(combinations(range(5), 2))
    matches = [int(y not in a) for a in labels for y in range(5)]
    single = [matches.count(i) for i in (0, 1)]
    assert single == [20, 30]
    Z = single[0] ** 4
    target = [
        sum(
            prod(single[i] for i in bits)
            for bits in product((0, 1), repeat=4)
            if sum(bits) == d
        )
        for d in range(5)
    ]
    cover = [F(0) for _ in target]
    for num, c, ds in shapes:
        m = len(c)
        assert m == len(set(c)) and distances(c) == ds
        a = [tuple((j, 4) for j in x) for x in c]
        local = [0] * 5
        physical_losses = set()
        for edges, y in product(a, c):
            d = sum(j not in e for j, e in zip(y, edges))
            local[d] += 1
            if not d:
                physical_losses.add(
                    tuple(next(i for i in e if i != j) for e, j in zip(edges, y))
                )
        assert physical_losses == {(4,) * 4}
        assert local == [m] + [2 * k for k in ds]
        for d in range(5):
            cover[d] += F(num * Z * local[d], 1600 * m)
    assert sum(n for n, c, _ in shapes if len(c) == 39) == 1500
    assert sum(n for n, c, _ in shapes if len(c) == 40) == 100
    assert cover == target
    assert (39**15 * 40) ** 3 > 3**160
    # The most common template alone would leave incorrect weights.
    assert F(2 * 264, 39) != F(27, 2)
    print("complete", target, "gain and adverse control verified")


@lru_cache(None)
def opt(n, m):
    # Recursively upper bound closest-neighbor counts by slice sizes.
    if n == 0:
        assert m in (0, 1)
        return 0, [()]
    choices = []
    for i in range(min(3 ** (n - 1), m) + 1):
        for j in range(i + 1):
            k = m - i - j
            if 0 <= k <= j:
                val = sum(opt(n - 1, w)[0] for w in (i, j, k)) + j + 2 * k
                choices.append((val, (i, j, k)))
    best = max(val for val, _ in choices)
    return best, [triple for val, triple in choices if val == best]


@lru_cache(None)
def down(n, m):
    if m == 0:
        return (frozenset(),)
    if n == 0:
        return (frozenset({()}),)
    return tuple(
        frozenset((i, *x) for i, layer in enumerate(layers) for x in layer)
        for triple in opt(n, m)[1]
        for layers in product(*(down(n - 1, w) for w in triple))
        if layers[2] <= layers[1] <= layers[0]
    )


def ternary():
    profiles = []
    for m, num, ds in [(39, 108, (117, 264, 264, 96)), (40, 252, (120, 276, 280, 104))]:
        assert opt(4, m)[0] == 3 * m
        assert len(down(4, m)) == num
        assert set(map(distances, down(4, m))) == {ds}
        profiles.append(F(2 * ds[1], m))
    actual = (15 * profiles[0] + profiles[1]) / 16
    assert actual > comb(4, 2) * F(3, 2) ** 2
    print("ternary distance-two excess", actual - F(27, 2))


if __name__ == "__main__":
    physical()
    ternary()
