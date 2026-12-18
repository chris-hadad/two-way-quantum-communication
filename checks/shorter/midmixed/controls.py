"""Independent small comparisons for the mixed 16 and 17 calculations."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
check = run_path(str(ROOT / "verify.py"))
cover, field = check["cover"], check["field"]


def oracle(groups, x, divisor):
    """Dual optimum at x by all intersections, including y=x."""
    i = x // 1
    prices = {0}
    functions = []
    for m, row in groups:
        knots = list(enumerate(row))[i + 1 :]
        cut = row[i] + (x - i) * (row[min(i + 1, len(row) - 1)] - row[i])
        knots.append((x, cut))
        functions.append((m, knots))
        for a, v in knots:
            for b, w in knots:
                if a > b and v > w:
                    prices.add(F(v - w, a - b))
    G = len(groups[0][1]) - 1
    return min(
        (
            p * (G - x)
            + sum(m * max(v - p * (y - x) for y, v in knots) for m, knots in functions)
        )
        / divisor
        for p in prices
    )


def dual():
    checks = 0
    for G in (3, 5, 8):
        for counts in ((1,), (6, 1), (3, 2, 2), (1, 1, 2, 1)):
            for seed in range(7):
                groups = [
                    (
                        m,
                        [
                            ((i + 2) * (j * j + seed * j + 5 * seed)) % 31 - 8 * j
                            for j in range(G + 1)
                        ],
                    )
                    for i, m in enumerate(counts)
                ]
                # The first group represents horizontal predecessors. The
                # vertical potentials can have either sign after deduction.
                d = counts[0]
                bound = field["advance"](groups, G, d)
                for x4 in range(4 * G + 1):
                    x = F(x4, 4)
                    k = x // 1
                    have = bound[k] + (x - k) * (bound[min(k + 1, G)] - bound[k])
                    assert have >= oracle(groups, x, d)
                    checks += 1
    increasing = [(3, [0, 0, 1, 1])]
    assert (
        (oracle(increasing, F(1), 3) + oracle(increasing, F(2), 3)) / 2
        == F(5, 6)
        < oracle(increasing, F(3, 2), 3)
        == 1
    )
    print("Signed dual comparisons", checks)


def component():
    """All permissible nonempty subcubes on three or four sites."""
    count = 0
    for n, m in [(3, 1), (4, 2)]:
        r = n - m
        patterns = list(product(range(2), repeat=n))
        labels = list(product(range(r + 1), range(m + 1)))
        idx = {o: labels.index((sum(o[:r]), sum(o[r:]))) for o in patterns}

        def predecessors(o):
            return [o[:i] + (0,) + o[i + 1 :] for i in range(n) if o[i]]

        def pay(T, B, x):
            return sum(
                T[idx[o]] * x[o]
                + B[idx[o]] * sum(max(0, x[p] - x[o]) for p in predecessors(o))
                for o in patterns
            )

        for seed in range(8):
            a = [(i * i + 7 * seed) % 23 - 12 for i in range(len(labels))]
            b = [(5 * i + seed) % 9 for i in range(len(labels))]
            p = 1 + seed % 4
            add, sub, cap = field["prepare"](n, m, [(p, a, b)], 12)
            maximum = 0
            for h in product(*([(None, 0, 1)] * r + [(None, 0)] * m)):
                x = {
                    o: int(all(i is None or i == j for i, j in zip(h, o, strict=True)))
                    for o in patterns
                }
                maximum = max(maximum, pay(a, b, x))
                count += 1
            assert maximum == cap
            # Uniform on two high names at site 0, one low name at site 1,
            # three high names at site 2, all names elsewhere.
            values = {
                o: (F(2, 3) ** o[0] * F(1, 2) ** (1 - o[1]) * F(3, 4) ** o[2]) ** p
                for o in patterns
            }
            assert pay(a, b, values) <= maximum
            for i, z in enumerate(labels):
                for j in range(49):
                    q, h = divmod(j, 4)

                    def interp(row):
                        return F((4 - h) * row[q] + h * row[min(12, q + 1)], 4)

                    assert interp(add[z]) >= (sum(z) * b[i] - a[i]) * F(j, 48) ** p
                    assert interp(sub[z]) <= b[i] * F(j, 48) ** p
    print("Power and edge component tests", count)


def orientation():
    # One row for every word on two balanced and one singleton cut.
    # The projection factors are 2/3 and 1 at the two high balanced
    # registers, 1 and 1/2 at their low registers and 3/4 high at
    # the singleton. This product law is uniform on the chosen names.
    z = ((0, 1), (4, 1), (20, 1))
    n, G = 3, 24
    samples = 4
    cells = list(field["states"]([1, 1, 1]))
    height = field["scalar"](n, 1, 160, G)
    prices = [1234567 * i for i in range(8)]
    edges = []
    for index, v in enumerate(cells):
        for h in (1, 2):
            if v[h]:
                edges.append(
                    [
                        index,
                        h,
                        *[10000 * (h + index + 1) * j * j for j in range(samples + 1)],
                    ]
                )
    powers = [
        [p, [(4 - i * p) * 13000 for i in range(6)], [12000 * i for i in range(6)]]
        for p in (1, 2, 4)
    ]
    for T, E in [(powers, []), ([], edges), (powers, edges)]:
        cost = field["evaluate"](n, z, 160, prices, 3, G, samples, T, E)
        lower = 0
        for index, (a, b, c) in enumerate(cells):
            u, v, j = a, 1 - b, 1 - c
            xi = F(2, 3) ** u * F(1, 2) ** (1 - v) * F(3, 4) ** j
            assert (G * xi).denominator == 1
            lower += max(0, 10 * height[2 * (u + v) + j][int(xi * G)] - prices[index])
        assert lower <= cost
    # A subcube forcing the singleton low is entered from failure
    # when all three high choices reverse that last position.
    T = [(1, [0] * 6, [0] * 5 + [1])]
    assert field["prepare"](3, 1, T, G)[2] == 1
    try:
        field["prepare"](3, 1, [(1, [0] * 6, [0] * 5 + [-1])], G)
        raise RuntimeError("negative drift price accepted")
    except AssertionError:
        pass
    print("Three whole-field comparisons and singleton charge controls")


def rebate():
    """Check the aggregate low-volume prices by raw common words."""
    screen = cover["screen"]
    checked = 0
    with screen["Mark"]() as mark:
        for n, key in [(5, (2, 3, 5)), (6, (4, 1, 0, 1, 2))]:
            dims, low = cover["rebates"](n, key)
            for m in (1, 2):
                levels = cover["low"](n, m)
                for exc, prices in mark.score(dims, m, low, levels):
                    widths = screen["split"](dims, exc)
                    lookup = dict(zip(field["states"](dims), low, strict=True))
                    for offset, amount in enumerate(prices):
                        rev = cover["forms"]["decode"](dims, exc, offset)
                        mask = sum(
                            ((1 << k) - 1) << sum(widths[:i]) for i, k in enumerate(rev)
                        )
                        direct = 0
                        for word in range(1 << n):
                            counts = [
                                ((word >> sum(widths[:i])) & ((1 << v) - 1)).bit_count()
                                for i, v in enumerate(widths)
                            ]
                            z = tuple(
                                counts[i] + counts[i + len(dims)]
                                for i in range(len(dims))
                            )
                            highs = word ^ mask
                            j = (highs >> (n - m)).bit_count()
                            t = highs.bit_count() - j
                            direct += min(lookup[z], levels[t * (m + 1) + j])
                        assert direct == amount
                        checked += 1
        # Three balanced ranks of seven give a genuine low-volume charge
        # at length 16. Negative surplus cannot be credited to the others.
        assert cover["low"](16, 0)[7] > 0 and cover["low"](16, 0)[10] == 0
    print("Low surplus comparisons", checked)


def recovery():
    with TemporaryDirectory() as temp:
        path = Path(temp)
        for name in cover["PINS"]:

            def load():
                if name.endswith(".gz"):
                    return sum(1 for _ in check["adaptive"](name, path))
                return len(cover["read"](name, path))

            try:
                load()
                raise RuntimeError("Missing input accepted")
            except FileNotFoundError:
                pass
            (path / name).write_bytes(b"[]")
            try:
                load()
                raise RuntimeError("Changed input accepted")
            except AssertionError:
                pass
            (path / name).write_bytes((ROOT / name).read_bytes())
            assert load() > 0
    print("Schedules restored after failure", len(cover["PINS"]))


def ablation():
    for n, group in ((16, "10"), (16, "11"), (17, "10")):
        rows = check["adaptive"](f"adapt{group}-{n}.json.gz")
        grid, z, f, samples, W, T, E = next(
            row for row in rows if len(row) == 7 and row[5] and len(row[1]) == 2
        )
        tests = [(T, E), ([], E), (T, []), ([], [])]
        results = [field["four"]([z, f, samples, W, t, e], grid) for t, e in tests]
        assert results[0] > 400000 and max(results[1:]) < 0
        print(n, group, "both, edges, powers, neither", *results)


if __name__ == "__main__":
    dual()
    component()
    orientation()
    rebate()
    ablation()
    recovery()
