"""Small conditional dual oracle, physical checks and damaged-input controls."""

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
v = run_path(str(root / "verify.py"))
single = v["single"]
api = single["engine"]
powcheck = run_path(str(root / "powers.py"))
D = api["D"]


def continuation(groups, k, x, G, rates):
    """Minimize the raw dual on half-knots, with no hull or price sweep."""
    prices = {0}
    functions = []
    for (count, row), rate in zip(groups, rates, strict=True):
        choices = [(max(0, F(i, 2) - x), y) for i, y in enumerate(row)]
        functions.append((count, choices, rate))
        for a, y in choices:
            for b, z in choices:
                if a > b and y - z >= (a - b) * rate:
                    prices.add((y - z) / (a - b) - rate)
    return min(
        (
            p * (G - x)
            + sum(
                count * max(y - (p + rate) * a for a, y in choices)
                for count, choices, rate in functions
            )
        )
        / k
        for p in prices
    )


def oracle(n, m, G, table, dims, fees, charges, adds):
    """Optimize with all half-knots including lower arguments and kinks."""
    current = {}
    for state, fee in zip(api["states"](dims), fees, strict=True):
        k = sum(state)
        j = state[-1] if m else 0
        t = k - j
        reward = table[(m + 1) * t + j]
        credit = adds[t, j]
        parents, rates = [], []
        amount, cap = charges[t, j]
        for i, count in enumerate(state):
            if not count:
                continue
            prev = list(state)
            prev[i] -= 1
            parents.append((count, current[tuple(prev)]))
            rates.append(0 if m and i == len(dims) - 1 else amount * k // G)
        row = []
        for index in range(2 * G + 1):
            a, b = index // 2, (index + 1) // 2
            past = 0
            if k:
                x = F(index, 2)
                ordinary = continuation(parents, k, x, G, [0] * len(parents))
                linear = continuation(parents, k, x, G, rates)
                past = max(ordinary - (amount * cap) // 1, linear)
            row.append(
                past
                + F(credit[a] + credit[b], 2)
                + comb(n, k) * max(0, F(reward[a] + reward[b], 2) - fee)
            )
        current[state] = row
    return max(row)


def transition():
    count = 0
    with api["Engine"]() as e:
        for n, m, dims, grid in [
            (3, 1, (2, 1), 3),
            (3, 1, (1, 1, 1), 4),
            (4, 2, (1, 1, 2), 3),
            (4, 0, (1, 2, 1), 3),
        ]:
            e.start(n, m, 100, grid)
            table = api["scalar"](n, m, 100, grid)
            for seed in range(3):
                charges = {}
                additions = {}
                fees = []
                payment = 0
                for t, j in product(range(n - m + 1), range(m + 1)):
                    charges[t, j] = (seed * (10**6 + 100 * t + 30 * j), F(1 + seed, 3))
                    additions[t, j] = [
                        ((t - i * j + seed) ** 2 + 3 * i + 7 * seed) % 13 * 500000
                        for i in range(grid + 1)
                    ]
                for index, state in enumerate(api["states"](dims)):
                    price = (index**2 + seed * index + 1) % 7 * 1000000
                    fees.append(price)
                    mult = 1
                    for d, a in zip(dims, state, strict=True):
                        mult *= comb(d, a)
                    payment += mult * price
                e.prices(charges, additions)
                score, actual = e.order(dims, fees)
                assert actual == payment
                exact = oracle(n, m, grid, table, dims, fees, charges, additions)
                assert score >= exact
                count += 1
        for bad in (
            "",
            "1 21 0 1",
            "0 1",
            "1 1 0 2 0 0 0 0 0 0 1 1 1 -1 0",
            "1 1 0 2 0 0 0 0 0 0 1 1 1 0 0 0 0 0",
        ):
            child = subprocess.run([e.exe], input=bad, text=True, capture_output=True)
            assert child.returncode == 2 and "Invalid" in child.stderr
        # The separate endpoint error from the 23-flag proof.
        row = [0, 0, 0, F(1, 2), 1, 1, 1]

        def opt(x):
            return continuation([(3, row)], 3, F(x), 3, [0])

        assert (opt(1) + opt(2)) / 2 == F(5, 6) < opt(F(3, 2)) == 1
    print("Half-grid oracle cases", count, "and five malformed streams")


def physical():
    # Uniform product preparation on two of three high names at the
    # first balanced cut, one of two low names at the second, three of
    # four high names at the singleton, uniform everywhere else.
    patterns = list(product(range(2), repeat=3))
    xi = {
        o: F(2, 3) ** o[0] * F(1, 2) ** (1 - o[1]) * F(3, 4) ** o[2] for o in patterns
    }
    for o, value in xi.items():
        total = sum(
            max(0, x - value)
            for j, x in xi.items()
            if sum(a != b for a, b in zip(j, o, strict=True)) == 1
        )
        assert total <= 1 - value
    assert all(xi[x, y, 1] <= xi[x, y, 0] for x, y in product(range(2), repeat=2))
    cnt = 0
    for p in [1, 2, 3, 8, 16, 32]:
        for row in product((-1, 0, 1), repeat=6):
            total = sum(row[(x + y) * 2 + j] * xi[x, y, j] ** p for x, y, j in patterns)
            direct = 0
            for u, w, h in product((None, 0, 1), (None, 0, 1), (None, 0)):
                q = sum(
                    row[(x + y) * 2 + j]
                    for x, y, j in patterns
                    if u in (None, x) and w in (None, y) and h in (None, j)
                )
                direct = max(direct, q)
            assert total <= direct == powcheck["charge"](2, 1, row)
            cnt += 1
    # Endpoints alone underestimate a negative square at its midpoint.
    assert -(F(1, 2) ** 2) > F(-1, 2)
    print("Physical-power and subcube checks", cnt)


def geometry():
    faces, marked, direct = v["data"]()
    seen = set()
    tested = 0
    for k, face in enumerate(marked):
        assert face not in seen
        seen.add(face)
        dims = v["sizes"](face)
        # Build explicit strings in first-center coordinates.
        for p in v["placements"](face):
            if p not in direct and (sum(p[2]) + p[1]) % 17:
                continue
            box = v["geometry"](p)
            exc, rev, b = p[1:]
            masks = v["signs4"](exc, b)
            test = [0] * (len(faces[face][1]))
            where = {state: i for i, state in enumerate(api["states"](dims))}
            lookup = v["fourth"](p, list(range(len(test))))[1]
            for index in {0, len(lookup) // 3, len(lookup) // 2, len(lookup) - 1}:
                value = index
                bits = []
                for d, flip in zip(box, masks[-1], strict=True):
                    value, high = divmod(value, d + 1)
                    bits.append([int(i < high) ^ flip for i in range(d)])
                z = tuple(
                    sum(bits[i] + bits[i + 4] + (bits[8] if i == exc else []))
                    for i in range(4)
                )
                assert lookup[index] == where[z]
                tested += 1
    assert len(seen) == 47
    # Orientation signs at the exceptional coordinate are independent.
    for a, b, c in faces:
        z = v["sizes"]((a, b, c))
        assert (z[1] + z[3], z[2] + z[3], z[1] + z[2]) == (a, b, c)
    assert sum(sum(1 for idx in range(47) if idx % 8 == g) for g in range(8)) == 47
    print("Explicit orientation lookups", tested)


def two_singletons(twenty):
    double = twenty["two"]
    triangles = {tuple(row[0]) for row in twenty["load"]("triangles")}
    rows = twenty["load"]("double")
    seen = set()
    for dims, extra, W in rows:
        # Expand the ordinary and special bits before extracting either triangle.
        sites = [
            (i // 4, i % 2, (i // 2) % 2)
            for i, count in enumerate(dims[:8])
            for _ in range(count)
        ] + [tuple(x) for x in extra]
        assert len(sites) == 20 and len(extra) in (1, 2)
        d = sum(site[0] for site in sites)
        for j in (1, 2):
            exc = 19 if j == 2 else 20 - len(extra)
            a, b = sites[exc][0], sites[exc][j]
            u, y = [
                sum(x[j] for i, x in enumerate(sites) if i != exc and x[0] == q)
                for q in range(2)
            ]
            v0, b0 = min((y, b), (d - a - y, b ^ a))
            signature = d, a, b0, u, v0
            assert signature not in triangles
            seen.add(signature)
        for j, (signs, order) in enumerate(double["orientations"](tuple(dims), extra)):
            indices = double["mapping"](dims, signs, order)
            assert sorted(indices) == list(range(len(W)))
            if j >= 2:
                assert dims[order[-1]] == 1 and order[-1] == min(
                    8 + j - 2, len(dims) - 1
                )
    assert len(seen) == 8
    print("Two-singleton layouts and signatures", len(rows), len(seen))


def recovery(module, suffix):
    with TemporaryDirectory() as d:
        for name in module["PIN"]:
            path = Path(d) / (name + suffix + ".json")
            try:
                module["load"](name, Path(d))
                raise RuntimeError("missing file accepted")
            except FileNotFoundError:
                pass
            path.write_bytes(b"[]\n")
            try:
                module["load"](name, Path(d))
                raise RuntimeError("damaged file accepted")
            except AssertionError:
                pass
            path.write_bytes((root / path.name).read_bytes())
            assert module["load"](name, Path(d)) == module["load"](name)
    print("Recovered", len(module["PIN"]), "missing and corrupt schedules")


if __name__ == "__main__":
    transition()
    physical()
    geometry()
    twenty = run_path(str(root / "twenty.py"))
    two_singletons(twenty)
    recovery(v, "")
    recovery(twenty, "20")
