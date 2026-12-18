"""Small independent exact tests of the projection, grouping and directed prices."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod
from pathlib import Path
from runpy import run_path
import json
from hashlib import sha256

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
W = run_path(str(Path(__file__).resolve().parent / "walk.py"))


def projection():
    # Physical pairs cross both directions of every cut, including the
    # singleton at the last site of the fourth reply in the second test.
    pairs = list(product((0, 1), (2, 3)))
    words = list(product(pairs, pairs, [(0, 2), (1, 2)]))
    amps = {a: (i * i + 5 * i + 1) % 7 for i, a in enumerate(words)}
    norm = sum(x * x for x in amps.values())
    assert norm > 0

    def likelihood(x):
        k = 0 if x[0] in (0, 1) else (x[0] + 3 * x[1] + x[2]) % 4
        return [F(2 * (i == k) + (i == (k + 1) % 4), 3) for i in range(4)]

    for x in product(range(5), repeat=3):
        assert sum(likelihood(x)) == 1
    directions = set()
    transitions = nulls = empties = 0
    for mix in (False, True):
        total = defaultdict(F)
        for s in range(4):
            origin = (3 if s & 1 else 0) + (4 if s & 2 else 0)
            sizes = [2, 3, 2, 3, 2, 3]
            if mix and s == 3:
                sizes[-2:] = [1, 4]
            # Endpoints indexed in the current reply's low/high order.
            a0 = {
                tuple(
                    pair[k ^ ((origin >> i) & 1)]
                    for i, pair in enumerate(a)
                    for k in (0, 1)
                ): x
                for a, x in amps.items()
            }

            def project(mask):
                bins = defaultdict(int)
                for a, x in a0.items():
                    bins[tuple(a[i] for i in range(6) if not mask >> i & 1)] += x
                return F(
                    sum(y * y for y in bins.values()),
                    norm * prod(sizes[i] for i in range(6) if mask >> i & 1),
                )

            # Weight of components having nonuniform directions exactly on m.
            mass = {}
            for m in range(64):
                mass[m] = project(63 ^ m) - sum(
                    v for a, v in mass.items() if not a & ~m
                )
                assert mass[m] >= 0
                empties += int(
                    mass[m] > 0 and any((m >> (2 * i)) & 3 == 3 for i in range(3))
                )
            assert sum(mass.values()) == 1
            field = {}
            counts = defaultdict(list)

            def count(v):
                return (v & 3).bit_count(), v >> 2

            for w in range(8):
                v = w ^ origin
                mask = sum(1 << (2 * i + ((v >> i) & 1)) for i in range(3))
                field[v] = project(mask)
                assert field[v] == sum(a for m, a in mass.items() if not m & mask)
                t, j = count(v)
                counts[t, j].append(v)
                value = F()
                for a, b in amps.items():
                    x = tuple(a[i][(w >> i) & 1] for i in range(3))
                    value += F(b * b, norm) * likelihood(x)[s]
                total[w] += value
                nulls += int(value == 0)
            for (t, j), level in counts.items():
                assert len(level) == comb(2, t)
                drift = defaultdict(F)
                number = defaultdict(int)
                for v in level:
                    x = field[v]
                    number[x] += 1
                    for i in range(3):
                        y = field[v ^ (1 << i)]
                        directions.add((x > y) - (x < y))
                        drift[x] += max(0, y - x)
                for x, c in number.items():
                    assert drift[x] <= c * (1 - x)
                for h in ((t - 1, j), (t + 1, j), (t, j - 1), (t, j + 1)):
                    if h not in counts:
                        continue
                    pairs0 = [
                        (v, v ^ (1 << i))
                        for v in level
                        for i in range(3)
                        if count(v ^ (1 << i)) == h
                    ]
                    for side, group in enumerate((level, counts[h])):
                        for knot in {field[v] for v in group}:
                            p = F(
                                sum(field[a[side]] == knot for a in pairs0), len(pairs0)
                            )
                            assert p == F(
                                sum(field[v] == knot for v in group), len(group)
                            )
                    transitions += len(pairs0)
            # Motif cap with signed means and nonnegative downward charge.
            for power in (1, 2, 4):
                theta = (4, -9, 8, -6)
                beta = (0, 5, 2, 7)

                def score(z):
                    return sum(
                        theta[v.bit_count()] * x
                        + beta[v.bit_count()]
                        * sum(
                            max(0, z[v ^ (1 << i)] - x) for i in range(3) if v >> i & 1
                        )
                        for v, x in z.items()
                    )

                extreme = 0
                for motif in product((-1, 0, 1), repeat=3):
                    a, b = motif.count(1), motif.count(0)
                    z = {
                        v: int(
                            all(
                                h < 0 or h == ((v >> i) & 1)
                                for i, h in enumerate(motif)
                            )
                        )
                        for v in range(8)
                    }
                    expected = sum(
                        comb(3 - a - b, k)
                        * (theta[a + k] + (b * beta[a + k + 1] if b else 0))
                        for k in range(4 - a - b)
                    )
                    assert score(z) == expected
                    extreme = max(extreme, expected)
                assert score({v: x**power for v, x in field.items()}) <= extreme
        assert len(total) == 8 and set(total.values()) == {F(1)}
    assert directions == {-1, 1} and empties and nulls
    # With uniform amplitudes on the six crossing pairs, the two
    # projections coincide. The whole adjacent measure is diagonal.
    uniform = [F((6 // width) * width**2, 6 * width) for width in (2, 3)]
    assert uniform == [1, 1]
    # A fixed low name and a uniform high name give projections 1/2 and 1.
    # Reversing the sign at the high endpoint would spend 1/2 with budget 0.
    x, y = F(1), F(1, 2)
    assert max(y - x, 0) <= 1 - x < max(x - y, 0)
    print(
        "Physical orientations, ordered incidences, empty components, null masses",
        64,
        transitions,
        empties,
        nulls,
    )


def prices():
    # Enumerate slopes independently. Verify a common supporting price at
    # both endpoints for a single class or unequal sizes, including floors.
    G = 3
    vectors = list(combinations_with_replacement((-2, 0, 2), G + 1))
    cases = 0
    for a in vectors:
        for b in vectors:
            groups = [(2, a), (1, b)]
            for floor in (0, 2, 17):
                bound = W["advance"](groups, G, 2, floor)
                lower = F(floor, G)
                prices = {lower}
                for _, v in groups:
                    for i in range(G):
                        for j in range(i + 1, G + 1):
                            prices.add(max(lower, F(v[j] - v[i], j - i)))

                def value(k, p):
                    return (
                        (p - lower) * (G - k)
                        + sum(
                            m * max(y - p * max(0, i - k) for i, y in enumerate(v))
                            for m, v in groups
                        )
                    ) / 2

                for left in range(G):
                    best = min(value(left + 1, p) for p in prices)
                    assert any(
                        value(left + 1, p) == best
                        and value(left, p) <= bound[left]
                        and best <= bound[left + 1]
                        for p in prices
                    )
                    cases += 1
    # Separate optima would miss the interior point, at which all
    # three predecessor arguments can be two at once.
    v = (0, 0, 1, 1)

    def bad_bound(x):
        return min(
            (p * (G - x) + 3 * max(y - p * max(i - x, 0) for i, y in enumerate(v))) / 3
            for p in [F(0), F(1, 2), F(1)]
        )

    assert bad_bound(1) == F(2, 3) and bad_bound(2) == 1
    assert F(3, 2) + F(3, 2) / 3 == 2
    assert (F(2, 3) + 1) / 2 < 1
    # Identical endpoints give no charge. A falling move is free as well.
    for i, j in product(range(7), repeat=2):
        x, y = F(i, 6), F(j, 6)

        def v(z):
            return min(z, F(1, 2))

        assert v(y) - max(0, y - x) <= v(x)
    print("Two-class signed interval tests", cases)


def damaged_inputs():
    ref = W["ref"]
    path = ref["ROOT"] / "prices21.json"
    raw = path.read_bytes()
    data = json.loads(raw)

    def must_fail(operation):
        try:
            operation()
        except (AssertionError, FileNotFoundError):
            return
        raise AssertionError("a malformed check succeeded")

    must_fail(
        lambda: ref["pinned"](path.with_suffix(".absent"), sha256(raw).hexdigest())
    )
    must_fail(lambda: ref["pinned"](path, sha256(raw[:-1]).hexdigest()))
    d, g, cuts, edges = data[3]
    for row in (
        [d, g, cuts[:-1], edges],
        [d, g, cuts, edges + edges[:1]],
        [d, g, cuts, [[0, 0] + [0] * (g + 1)]],
        [d, g, cuts, [[0, 1] + [-1] * (g + 1)]],
    ):
        must_fail(lambda: W["restore"](21, row))
    assert ref["pinned"](path, sha256(raw).hexdigest()) == raw
    assert W["restore"](21, data[3])[:2] == [21, 3]
    theta, beta = [0] * 22, [0] * 22
    must_fail(lambda: W["restore"](21, [*data[3], theta, [-1, *beta[1:]]]))
    must_fail(
        lambda: W["restore"](21, [*data[3], theta, beta, [[2, *theta, *beta[:-1], -1]]])
    )
    print("Rejected eight damaged or missing inputs and recovered")


def shifted():
    """Brute-force suffix prices, including nonmonotone shifted arrays."""
    G = 3
    schedules = (0, 2, 6)
    count = 0
    for a in product((-2, 0, 1), repeat=4):
        for b in ((2, -2, 0, -1), (-1, 3, -1, 2)):
            groups = [(2, a), (1, b)]
            top = W["advance"](groups, G, 2, schedules)
            for left in range(G):
                right = left + 1
                floor = F(schedules[left], G)
                choices = {floor}
                for _, v in groups:
                    for i in range(G):
                        for j in range(i + 1, G + 1):
                            choices.add(max(floor, F(v[j] - v[i], j - i)))

                def val(x, p):
                    return (
                        (p - floor) * (G - x)
                        + sum(
                            m * max(v[t] - p * (t - x) for t in range(x, G + 1))
                            for m, v in groups
                        )
                    ) / 2

                opt = min(val(right, p) for p in choices)
                assert any(
                    val(right, p) == opt <= top[right] and val(left, p) <= top[left]
                    for p in choices
                )
                count += 1
    # Verify fractional crossing at and on either side of a shared knot.
    tests = 0
    for p in (2, 3, 8, 16, 21, 32):
        for i in range(4):
            mid = F(2 * i + 1, 8)
            for z in range(9):
                x = F(8 * i + z, 32)
                lower = mid**p + p * mid ** (p - 1) * (x - mid)
                upper = ((8 - z) * F(i, 4) ** p + z * F(i + 1, 4) ** p) / 8
                assert lower <= x**p <= upper
                for j in range(33):
                    y = F(j, 32)
                    assert p * F(i, 4) ** (p - 1) * max(0, y - x) <= max(0, y**p - x**p)
                    tests += 1
    print("Shifted signed suffix tests and power comparisons", count, tests)


def block_caps():
    """Check two-block counts independently on all 243 possible nonempty motifs."""
    r, d = 3, 2
    low = (1 << r) - 1
    a = {
        (t, j): (-1) ** t * (2 * t + 3 * j + 1)
        for t in range(r + 1)
        for j in range(d + 1)
    }
    e = {(t, j): (3 * t + j + 1) % 6 for t in range(r + 1) for j in range(d + 1)}
    count = 0
    for motif in product((-1, 0, 1), repeat=r + d):
        A, B = motif[:r].count(1), motif[:r].count(0)
        C, D = motif[r:].count(1), motif[r:].count(0)
        top = 0
        for t in range(A, r - B + 1):
            for j in range(C, d - D + 1):
                top += (
                    comb(r - A - B, t - A)
                    * comb(d - C - D, j - C)
                    * (a[t, j] + B * e.get((t + 1, j), 0) + D * e.get((t, j + 1), 0))
                )
        indicator = [
            int(all(m < 0 or m == ((v >> i) & 1) for i, m in enumerate(motif)))
            for v in range(1 << (r + d))
        ]
        brute = 0
        for v, x in enumerate(indicator):
            t, j = (v & low).bit_count(), (v >> r).bit_count()
            brute += a[t, j] * x + e[t, j] * sum(
                max(0, indicator[v ^ (1 << i)] - x) for i in range(r + d) if v >> i & 1
            )
        assert top == brute
        count += 1
    print("Two-block subcubes", count)


def contrast():
    ref = W["ref"]
    payload = json.loads((ref["ROOT"] / "p213.json").read_bytes())
    a = W["walk"](payload, 512, False)
    b = W["together"](payload, 512)
    c = W["walk"](payload, 512)
    assert max(a, b) < F(16390, 10**6) < F(16401, 10**6) < c
    print(
        "18+3 without marked transfers, ordinary full traversal, with transfers, trillionths",
        *(x * 10**12 // 1 for x in (a, b, c)),
    )
    row = json.loads((ref["ROOT"] / "prices15.json").read_bytes())[1]
    source = W["restore"](15, row)
    derivative = W["walk"](source, 512)
    full = W["walk"](source, 512, exact_drift=True)
    assert derivative < full
    print(
        "14+1 derivative allowance and full increments, trillionths",
        derivative * 10**12 // 1,
        full * 10**12 // 1,
    )


if __name__ == "__main__":
    projection()
    prices()
    shifted()
    block_caps()
    damaged_inputs()
    contrast()
