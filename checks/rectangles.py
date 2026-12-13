"""Separate at rank seven. Run python3 -BS rectangles.py.

Check the opposite rectangles and a complex branch in full input coordinates.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def labels():
    """Rebuild the alphabet directly from the two occupied triples."""
    words = [a for a in combinations(range(8), 3) if a[0] < 4 <= a[2]]
    cells = [(i, j) for i in range(8) for j in range(8) if i // 4 == j // 4]
    majority, sums, d = defaultdict(list), defaultdict(list), defaultdict(list)
    profiles = {}
    for pair in product(words, repeat=2):
        h = pair[0][1] // 4
        if h != pair[1][1] // 4:
            continue
        for x in cells:
            count = sum(y in a for y, a in zip(x, pair))
            m = x[0] // 4 == h
            profiles[pair, x] = ("M" if m else "D") + str(count)
            delta = tuple(
                (tuple(z for z in a if z != y), -1 if y in a else y)
                for a, y in zip(pair, x)
            )
            xi = tuple(tuple(sorted((*a, y))) for a, y in zip(pair, x))
            sums[xi].append((pair, x))
            if m:
                majority[delta].append((pair, x))
            elif count == 2:
                d[delta].append((pair, x))
    assert Counter(profiles.values()) == {
        name: L * n for name, n in zip(
            ["M2", "M1", "M0", "D2", "D1", "D0"], [4, 8, 4, 1, 6, 9]
        )
    }
    assert len(d) == 72 and all(len(rows) == 16 for rows in d.values())
    m2 = [rows for rows in majority.values() if profiles[rows[0]] == "M2"]
    assert len(m2) == 256 and all(len(rows) == 18 for rows in m2)
    return majority, sums, profiles


def conjugate_dot(u, v):
    return sum(x.conjugate() * y for x, y in zip(u, v))


def squared(u):
    return conjugate_dot(u, u).real


def swap(u, k):
    return tuple(u[j * k + i] for i in range(k) for j in range(k))


def tensor_sum(group, a, c, k):
    return tuple(sum(a[s][i] * c[x][j] for s, x in group)
                 for i in range(k) for j in range(k))


def pricing():
    majority, sums, profiles = labels()
    # Directly swap the two Bob indices in each nonzero matrix entry.
    transposed = {
        ((s, y), (t, x)) for rows in majority.values()
        for (s, x), (t, y) in product(rows, repeat=2)
    }
    # All subsequent complex arithmetic here is on Gaussian integers.
    # Each real component is initially at most 2 in absolute value.
    rng = Random(1729)
    k = 3

    def column():
        return tuple(complex(rng.randint(-2, 2), rng.randint(-2, 2))
                     for _ in range(k))

    a = {s: column() for s in sorted({s for s, _ in profiles})}
    c = {x: column() for x in sorted({x for _, x in profiles})}
    count = trace = price = slack = kept = 0
    for rows in sums.values():
        (tag,) = {profiles[key] for key in rows}
        assert len(rows) == dict(M2=1, M1=3, M0=9, D2=1, D1=2, D0=8)[tag]
        for left, right in product(rows, repeat=2):
            opposite = left[1][0] // 4 != right[1][0] // 4
            expected = tag[0] == "M" or (tag == "D0" and opposite)
            assert ((left, right) in transposed) == expected
            count += expected
        if tag[0] == "M":
            u = tensor_sum(rows, a, c, k)
            trace += len(rows)
            price += squared(u)
            cost = squared(u) - conjugate_dot(u, swap(u, k))
            assert cost.real >= 0 and not cost.imag
            slack += cost.real
            if tag == "M2":
                ((s, x),) = rows
                term = squared(a[s]) * squared(c[x]) - squared([conjugate_dot(a[s], c[x])])
                assert term == cost
                kept += term
        if tag == "D0":
            groups = [[key for key in rows if key[1][0] // 4 == h] for h in (0, 1)]
            assert [len(g) for g in groups] == [4, 4]
            for group in groups:
                for (s, x) in group:
                    z = tuple(next(i for i in b if i // 4 == x[0] // 4) for b in s)
                    assert all(i != j for i, j in zip(z, x))
                    assert z in {y for _, y in group}
            u, v = (tensor_sum(group, a, c, k) for group in groups)
            trace += 8
            price += squared(u) + squared(v)
            cost = squared([x - y for x, y in zip(u, swap(v, k))])
            slack += cost
            kept += cost
    all_target = physical = 0
    for rows in majority.values():
        term = squared([sum(conjugate_dot(c[x], a[s]) for s, x in rows)])
        all_target += term
        if profiles[rows[0]] == "M2":
            physical += term
    assert trace == 25 * L and count == len(transposed)
    assert price - all_target == slack
    assert price - physical >= kept > 0
    print(f"Verified {len(profiles)} pairs, {count} transposed entries, price {price:g}.")


L = 1152
if __name__ == "__main__":
    pricing()
