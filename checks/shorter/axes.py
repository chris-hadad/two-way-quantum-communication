"""Verify all balanced four-center configurations in the ordered experiment."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate, product
import json
from math import comb, prod
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Use assertions.")

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent
shared = run_path(str(HERE / "shared/walk.py"))
scalar = shared["A"]
ordinary = run_path(str(PRIOR / "twentythree.py"))
geometry = ordinary["geometry"]
UNIT = 10**8
PINS = {
    14: "4ba4467dbc0f98af3dba27a467c8ea9e4357e5737e469151e17e9fea2afb1393",
    15: "e5bb4d45ed7e202b6778eed9bdf43e777b9d08587b4b6b39205235b7a5cf7629",
    16: "a688653120bb4a0cbcb4e5d7d041f51fee2eb87a460314c1e97e7c80963ffe8d",
    17: "0184d4cffe4b5faa31d1c65d6405efe9c7003108b6625d29154e8b35f716ff0b",
    18: "0b18afdfb8ce961430e37d8da65db027c8cb5f2743612ddaaed08ec86fe4751e",
    19: "6f3f92166c73cbbbe6fd6235b5179fd6d19170692f86d155a65e059bfe50793d",
    20: "72a64e764e539344fa6ff300896f82c074cddc1d8e6d194dbf2fbe8691b6af45",
    21: "da6bd918bfa3a46029459ef2f0da48de14fad7788a37abbc8687225407b9b292",
}


def checked(n):
    data = (HERE / f"axes{n}.json").read_bytes()
    if sha256(data).hexdigest() != PINS[n]:
        raise ValueError("Changed four-center schedule")
    source = json.loads(data)
    assert source["n"] == n and source["lambda"] == {14: 975, 16: 970, 17: 970}.get(
        n, 960
    )
    assert 0 < source["low"] <= n and 0 < source["threshold"] < 150
    return source


def build(target):
    from shutil import copy

    copy(HERE / "axes", target)


def run(executable, lines):
    data = "\n".join(lines) + "\n"
    answer = subprocess.run(
        [str(executable)], input=data, text=True, stdout=subprocess.PIPE, check=True
    )
    return [tuple(map(int, line.split())) for line in answer.stdout.splitlines()]


def interval(x):
    """Lower and upper bounds on log(x), using rational range reduction."""

    def local(v):
        assert 1 <= v <= 2
        t = (v - 1) / (v + 1)
        lo = 2 * sum(t**j / j for j in range(1, 44, 2))
        return lo, lo + 2 * t**45 / (45 * (1 - t * t))

    assert x > 0
    shift = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2) ** shift:
        shift -= 1
    a, b = local(x / F(2) ** shift)
    logs = [shift * y for y in local(F(2))]
    return a + min(logs), b + max(logs)


def rebates(n, lam, c):
    """Integer floors for a lower bound on the excess when all ranks are low."""
    values = []
    for k in range(n + 1):
        v = F(4, 5) ** n * F(3, 2) ** k
        if lam * v > 1:
            values.append(0)
        else:
            lo, hi = interval(v)
            x = max(0, (lam * (v - 1) - hi - c) * UNIT // 1)
            assert x == max(0, (lam * (v - 1) - lo - c) * UNIT // 1)
            values.append(x)
    assert not any(values[n // 2 + 3 :])
    return values[: n // 2 + 3]


def joins(n):
    all_counts = set()
    distance_count = 0
    for edges in geometry["opposite_pairs"](n):
        distance_count += 1
        for z in geometry["quadruples"](n, edges):
            assert len(z) == 8 and min(z) >= 0 and sum(z) == n and z not in all_counts
            all_counts.add(z)
    return distance_count, sorted(all_counts)


def line(values):
    return " ".join(map(str, values))


def histogram(exe, n, cases):
    rows = run(exe, [line((n, 0, len(cases))), *map(line, cases)])
    for z, (steps, *freq) in zip(cases, rows, strict=True):
        assert steps * (1 + max(z)) == prod(v + 1 for v in z)
        assert len(freq) == n // 2 + 3 and min(freq) >= 0 and sum(freq) <= 2**n
    return rows


def unpack(data, grid, fee, profiles):
    n = data["n"]
    heights = ordinary["knots"](fee, grid, n, F(data["lambda"], 1000))
    lines = [line((n, data["low"], grid)), *map(line, heights), str(len(profiles))]
    for profile in profiles:
        assert len(profile) == 210 and min(profile) >= 0 and max(profile) <= 2000
        lines.append(line(10000 * v for v in profile))
    return lines


def first_pass(exe, data):
    n, c = data["n"], data["threshold"]
    dist, cases = joins(n)
    h = histogram(exe, n, cases)
    # Four coincident centers are used only to run a single uncharged chain.
    lines = unpack(data, 1024, c, [[0] * 210])
    ((single, paid, _, _),) = run(exe, lines + ["1", line((n, *([0] * 8)))])
    assert paid == 0 and 0 < single <= UNIT * 2**n // 5
    box = rebates(n, F(data["lambda"], 1000), F(c, 1000))
    left = set()
    least = UNIT
    for z, (_, *freq) in zip(cases, h, strict=True):
        extra = sum(v * w for v, w in zip(box, freq, strict=True))
        margin = (c * 100000 - 78100 * n) * 2**n - 4 * single + extra
        if 10 * margin <= 5000 * 2**n:
            left.add(z)
        else:
            least = min(least, 10 * margin // 2**n)
    print(
        n,
        "distance arrays, counts, single, first-pass minimum, remaining",
        dist,
        len(cases),
        single,
        least,
        len(left),
        flush=True,
    )
    return left


def batch(exe, data, grid, profiles, jobs):
    """Use The four changes of origin. Check the charge independently from every root."""
    n = data["n"]
    uses = {}
    for z, profile, values in jobs:
        assert z not in uses
        if profile >= 0:
            assert profile < len(profiles) and not values
            uses[z] = [(geometry["recenter"](z, 4, i), profile, ()) for i in range(4)]
        else:
            assert profile == -1 and len(values) == prod(1 + a for a in z)
            uses[z] = [ordinary["move_origin"](z, values, bit) for bit in (0, 1, 2, 4)]
    keys = sorted({key for group in uses.values() for key in group})
    lines = unpack(data, grid, 150, profiles)
    lines.append(str(len(keys)))
    lines.extend(line((*z, profile, *values)) for z, profile, values in keys)
    results = {}
    for key, (amount, paid, states, distinct) in zip(
        keys, run(exe, lines), strict=True
    ):
        assert 0 < distinct <= states <= prod(1 + t for t in key[0])
        assert min(amount, paid) >= 0 and max(amount, paid) <= UNIT * 2**n // 5
        results[key] = amount, paid
    return {z: combine([results[v] for v in paths], n) for z, paths in uses.items()}


def combine(rows, n):
    assert len(rows) == 4 and len({p for _, p in rows}) == 1
    cost = sum(x for x, _ in rows) + rows[0][1]
    return (15000000 - 78100 * n) * 10 - (-(-10 * cost // 2**n))


def points(z):
    return [v[::-1] for v in product(*(range(u + 1) for u in z[::-1]))]


def flipped(z, v, c):
    return tuple(a - b if (2 * h >> c) & 1 else b for h, (a, b) in enumerate(zip(z, v)))


def count(z, v):
    return prod(comb(a, b) for a, b in zip(z, v, strict=True))


def move(v, h, step):
    return v[:h] + (v[h] + step,) + v[h + 1 :]


@lru_cache(maxsize=16)
def rates(n, lam, grid):
    return scalar["rows"](n, F(lam, 1000), F(15, 100), grid)


def moments(n, grid, powers):
    """Signed powers and exact rebates for downward increments of the powers."""
    top = 0
    change = [[0] * (grid + 1) for _ in range(n + 1)]
    rebates = [[0] * (grid + 1) for _ in range(n + 1)]
    for p, *values in powers:
        assert type(p) is int and 1 <= p <= 128
        assert len(values) == 2 * (n + 1) and all(type(x) is int for x in values)
        w = [x * 1000 for x in values[: n + 1]]
        b = [x * 1000 for x in values[n + 1 :]]
        assert min(b) >= 0
        top += 4 * max(
            0,
            max(
                sum(
                    comb(n - i - j, k) * (w[k + i] + (j * b[k + i + 1] if j else 0))
                    for k in range(n - i - j + 1)
                )
                for i in range(n + 1)
                for j in range(n - i + 1)
            ),
        )
        den = (2 * grid) ** p
        for x in range(grid + 1):
            exact = (2 * x) ** p
            below = min(
                (2 * u + 1) ** (p - 1) * (2 * x * p - (2 * u + 1) * (p - 1))
                for u in (x - 1, x)
                if 0 <= u < grid
            )
            for k in range(n + 1):
                coeff = k * b[k] - w[k]
                change[k][x] -= (-coeff * (exact if coeff >= 0 else below)) // den
                rebates[k][x] += b[k] * below // den
    return top, change, rebates


def crossing(z, samples, cut, edges, lam, grid=128, powers=()):
    """Hold the other counts fixed while ordering the largest block."""
    n = sum(z)
    r = z.index(max(z))
    R = z[r]
    cells = points(z)
    table = dict(zip(cells, cut, strict=True))
    assert min(cut) >= 0 and 1 <= samples <= 256
    flips = [
        a
        for a in range(4)
        if all(
            ((h * 2 >> (a ^ c)) ^ (h * 2 >> c) ^ (h * 2 >> a)) & 1 == 0
            for c in range(4)
            for h, size in enumerate(z)
            if size
        )
    ]
    roots = sorted({min(c ^ a for a in flips) for c in range(4)})
    assert sorted(c ^ a for a in flips for c in roots) == list(range(4))
    for a in flips:
        assert all(table[flipped(z, v, a)] == w for v, w in table.items())

    def interpolate(q):
        assert len(q) == samples + 1 and q == sorted(q) and q[0] == 0
        y = [
            (q[j] * (grid - u) + q[j + 1] * u) * 1000 // grid
            for j, u in (divmod(i * samples, grid) for i in range(grid))
        ]
        return y + [q[-1] * 1000]

    potential = {}
    for c, idx, h, *q in edges:
        assert c in roots and 0 <= idx < len(cells)
        v = cells[idx]
        assert 0 <= h < 8 and h != r and v[h] > 0 and (c, v, h) not in potential
        potential[c, v, h] = interpolate(q)

    unit = scalar["D"]
    assert unit == 10**10
    costs = rates(n, lam, grid)
    total, change, discount = moments(n, grid, powers)
    total += sum(count(z, v) * table[v] * 1000 for v in cells)
    for c in roots:
        for marked in cells:
            if marked[r]:
                continue
            weight = count(z, marked)
            prior = [0] * (grid + 1)
            for t in range(R + 1):
                v = move(marked, r, t)
                w = table[flipped(z, v, c)] * 1000
                m, mult = max(1, t), comb(R, t)
                groups = [(t, prior)] if t else []
                deductions = [0] * (grid + 1)
                for h in range(8):
                    if h == r:
                        continue
                    if (c, v, h) in potential or (powers and v[h]):
                        q = potential.get((c, v, h), [0] * (grid + 1))
                        groups.append((v[h], [m * mult * y for y in q]))
                    q = potential.get((c, move(v, h, 1), h))
                    if q is not None:
                        deductions = [
                            a + (z[h] - v[h]) * b for a, b in zip(deductions, q)
                        ]
                k = sum(v)
                if powers:
                    assert sum(wt for wt, row in groups) == k
                    groups = [
                        (wt, [val - m * mult * d for val, d in zip(row, discount[k])])
                        for wt, row in groups
                    ]
                upper = shared["advance"](groups, grid, m)
                prior = list(
                    accumulate(
                        [
                            a + mult * (max(b - w, 0) - d + ch)
                            for a, b, d, ch in zip(
                                upper, costs[k], deductions, change[k], strict=True
                            )
                        ],
                        max,
                    )
                )
            total += len(flips) * weight * prior[-1]
    return (1500000000 - 7810000 * n - (-(-total // 2**n))) // 10


def schedule(exe, data):
    n = data["n"]
    left = first_pass(exe, data)
    scores = {}
    special = set()
    for z in data["paired"]:
        z = tuple(z)
        assert z[3] + z[5] == n and 0 <= z[5] <= n // 2
        left.remove(z)
        special.add(z)
    for z, sample, fees, fields, *extra in data["edges"]:
        z = tuple(z)
        left.remove(z)
        assert len(extra) <= 1
        grid = 256 if extra or sample > 16 and n <= 17 else (128 if n >= 20 else 156)
        if n == 14 and extra and sample == 46:
            grid = 1024
        scores[z] = crossing(z, sample, fees, fields, data["lambda"], grid, *extra)
    print(
        n,
        "ordered with extra edges, minimum margin, paired reserve",
        len(scores),
        min(scores.values(), default=None),
        len(special),
        flush=True,
    )

    groups = defaultdict(list)
    for z, v in data["cuts"]:
        z = tuple(z)
        left.remove(z)
        groups[160].append((z, -1, tuple(v)))
    for z, g, i in data["overrides"]:
        z = tuple(z)
        left.remove(z)
        groups[g].append((z, i, ()))
    g, i = data["default"]
    groups[g].extend((z, i, ()) for z in sorted(left))
    for grid, cases in sorted(groups.items()):
        group = {}
        for start in range(0, len(cases), 1500):
            group.update(
                batch(exe, data, grid, data["profiles"], cases[start : start + 1500])
            )
        assert not scores.keys() & group.keys() and len(group) == len(cases)
        print(
            n,
            "grid, cases, minimum margin",
            grid,
            len(cases),
            min(group.values()),
            flush=True,
        )
        scores.update(group)

    # The other program checks all complementary cases, including every reserved row.
    assert not special.intersection(scores)
    assert min(scores.values()) > 0, min(scores.items(), key=lambda pair: pair[1])
    print(
        n,
        "cases after first pass excluding paired, minimum, digest",
        len(scores),
        min(scores.values()),
        sha256(line(sorted(scores.items())).encode()).hexdigest(),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int, choices=sorted(PINS))
    parser.add_argument(
        "--engine", type=Path, help="Use a separately verified build of axes.cpp"
    )
    args = parser.parse_args()
    data = checked(args.length)
    if args.engine:
        schedule(args.engine.resolve(), data)
    else:
        with TemporaryDirectory() as temp:
            engine = Path(temp) / "axes"
            build(engine)
            schedule(engine, data)


if __name__ == "__main__":
    main()
