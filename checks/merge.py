"""Coherent product instruments that pass some ordered tests.

Run python3 -BS checks/merge.py. The count is conditioned on two
one-survivor blocks. Each nonzero weight is a squared column norm.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def ln(x):
    x = Q(x)
    assert x >= 1
    k = x.numerator.bit_length() - x.denominator.bit_length()
    k -= x < 2**k

    def series(y):
        z = (y - 1) / (y + 1)
        assert 0 <= z <= Q(1, 3)
        lo = 2 * sum(z**j / j for j in range(1, 49, 2))
        return lo, lo + 2 * z**49 / (49 * (1 - z * z))

    return tuple(a + k * b for a, b in zip(series(x / 2**k), series(Q(2)), strict=True))


def shape(*rows):
    return [(i, j) for i, n in enumerate(rows) for j in range(n)]


def price(z, t, first, second, loss=(6, 7)):
    """Return the two ordered tests and the incidence pattern masses."""
    masses = Counter()
    for (i, j), u in z.items():
        for (s, r), v in t.items():
            masses[s in (i, *loss), r in (j, *loss)] += u * v
    tests = []
    for axis in (0, 1):
        value = 0
        for i in {x[axis] for x in z}:
            for j in {x[1 - axis] for x in t}:
                f = sum(u * (1 - first * (x[1 - axis] == j or j in loss))
                        for x, u in z.items() if x[axis] == i)
                d = sum(v * (1 - second * (x[axis] in (i, *loss)))
                        for x, v in t.items() if x[1 - axis] == j)
                value += f * d - min(0, f) * min(0, d)
        tests.append(value)
    return masses, tuple(tests)


def old_controls():
    k = Q(34, 5)
    # Accepted and rejected cells in a five-site control. No eight-site bound here.
    z = {(i, i): Q(1, 4) for i in range(4)}
    t = {x: Q(1, 21) for x in product(range(5), repeat=2) if x not in z}
    m1, p = price(z, z, k, k, (4,))
    m2, q = price(z, t, k, k, (4,))
    assert p == (Q(3, 4),) * 2 and q[0] == q[1]
    assert 4 * p[0] + 21 * q[0] <= 0
    assert 4 * m1[True, True] == 1 and 21 * m2[True, True] == 3
    print("Cyclic", p[0], q[0])
    # The original unequal-weight failure, and thin lines with opposed tilts.
    for u, v in [(Q(2, 9), Q(1, 12)), (Q(1, 6) + Q(".04"), Q(1, 6) - Q(".04")),
                 (Q(1, 6) + Q(".049"), Q(1, 6) - Q(".049"))]:
        for cells in (shape(6), shape(1, 1, 1, 1, 1, 1)):
            z = {x: u if i < 3 else Q(1, 3) - u for i, x in enumerate(cells)}
            t = {x: v if i < 3 else Q(1, 3) - v for i, x in enumerate(cells)}
            mass, g = price(z, t, k, k)
            p = mass[True, True]
            assert mass.total() == 1 and mass[False, False] == 0
            j = sum(z[x] * t[x] * ln(p / (z[x] * t[x]))[1] for x in cells)
            assert Q(".133") + (ln(8)[0] - Q("1.1414")) * p + Q(".0129") * (1 + p) + (
                Q(".0189") * sum(g) / 2) > j
    six = shape(3, 3)
    middle = [x for x in shape(3, 3, 3) if x not in [(0, 0), (1, 1)]]
    eight = shape(4, 4)
    for sets, den, expected in [
        ([(shape(3, 3, 1), 5), (shape(4, 3), 3), (eight, 1)], 9, Q(29, 63)),
        ([(six, 22), (middle, 28), (eight, 31)], 81, Q(32, 81)),
    ]:
        charges = 0
        for cells, w in sets:
            z = dict.fromkeys(cells, Q(1))
            _, g = price(z, z, k, k)
            charges += Q(w, den * len(cells)) * sum(g) / 2
        assert charges == expected
        print("Unordered diagonal charge", charges)


def merged(t):
    """Return (equal column weights, output labels, Bob signs) per outcome."""
    heavy = shape(3, 3)
    light = [x for x in shape(6, 6) if x not in heavy]
    weight = {x: Q(1) if x in heavy else t / 6 for x in heavy + light}
    labels = {x: x if x in heavy else "merged" for x in weight}
    out = [(weight, labels, dict.fromkeys(weight, 1))]
    for x, y in combinations(light, 2):
        out.append(({x: t / 6, y: t / 6}, {x: 0, y: 0}, {x: 1, y: -1}))
    return out


def operator_test(parts, t):
    """Ternary phase average on the six light labels, including all mismatches."""
    entries = Counter()
    gains = []
    for z, labels, sign in parts:
        # Light phase variables are independent. Distinct heavy sites
        # remain orthogonal in each laboratory without twirling.
        def same_phase(x, y, u, v):
            delta = Counter((x, v))
            delta.subtract((y, u))
            return all(n % 3 == 0 for cell, n in delta.items() if cell[1] >= 3)

        for x, y, u, v in product(z, repeat=4):
            if labels[x] != labels[u] or labels[y] != labels[v]:
                continue
            if same_phase(x, y, u, v):
                assert z[x] == z[u] and z[y] == z[v]
                entries[x, y, u, v] += z[x] * z[y] * sign[y] * sign[v]
        spectrum = Counter()
        for x in z:
            spectrum[labels[x]] += z[x] * sign[x]
        gains.append(sorted(a * a for a in spectrum.values() if a))
    assert gains == [sorted([Q(1)] * 6 + [t * t])] + [[] for _ in range(15)]
    assert all(v == 0 for (x, y, u, r), v in entries.items() if (x, y) != (u, r))
    for x, y in product(shape(6, 6), repeat=2):
        assert entries[x, y, x, y] == sum(
            z.get(x, 0) * z.get(y, 0) for z, _, _ in parts
        )
    return gains[0]


def check(t, weights, tests):
    parts = merged(t)
    spectrum = operator_test(parts, t)
    p = sum(spectrum)
    assert p == 6 + t**2 and sum(weights) == 1 and min(weights) > 0
    lists = []
    for rows in ((3, 3, 1), (4, 3), (4, 4)):
        z = dict.fromkeys(shape(*rows), Q(1))
        lists.append(([z], Q(len(z)), [Q(1)] * len(z)))
    lists.append(([z for z, _, _ in parts], p, spectrum))
    for k1, k2, s in tests:
        budget = Counter()
        charge = [Q(0), Q(0)]
        for w, (zs, norm, _) in zip(weights, lists, strict=True):
            for z, transpose in product(zs, (False, True)):
                if transpose:
                    z = {x[::-1]: v for x, v in z.items()}
                mass, g = price(z, z, k1, k2)
                for key, value in mass.items():
                    budget[key] += w * value / (2 * norm)
                for j in range(2):
                    charge[j] += w * g[j] / (2 * norm)
        for pattern in product((False, True), repeat=2):
            assert budget[pattern] == Q(5, 3) ** (2 - sum(pattern))
        assert charge[0] == charge[1] and s * charge[0] > 0
        print("t", t, "thresholds", k1, k2, "charge", charge[0])
    bounds = tuple(
        sum(w * sum(r / norm * ln(norm / r)[end] for r in vals)
            for w, (_, norm, vals) in zip(weights, lists, strict=True))
        for end in range(2)
    )
    assert bounds[1] - bounds[0] < Q(1, 10**16)
    assert bounds[0] > Q(16, 9) * ln(3)[1] + Q(".000020")
    print("Yield in bits", f"{float(bounds[0]/ln(2)[1]):.12f}")


if __name__ == "__main__":
    old_controls()
    check(Q(4, 5), [Q(x, 1245) for x in (727, 89, 97, 332)],
          [(Q(34, 5), Q(34, 5), -1), (6, 6, 1)])
    check(Q(5, 6), [Q(x, 347040) for x in (201977, 21495, 23794, 99774)],
          [(k, h, -1) for k, h in product((6, 20), repeat=2)]
          + [(Q(34, 5), Q(34, 5), -1), (5, 5, 1), (25, 25, 1)])
