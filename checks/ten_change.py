"""Exact posterior perturbation and parity constants. Python standard library."""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

from ten_join import BANDS, WEIGHTS

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

edges = tuple(combinations(range(5), 2))
units = (1,) + (13,) * 6 + (7,) * 3


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def mark_table():
    names = {
        k: [i for i, e in enumerate(edges) if sum(x >= 2 for x in e) == k]
        for k in range(3)
    }
    marks = set()
    for a, b, n in [(1, 1, 25), (1, 2, 8), (0, 1, 2), (0, 2, 3)]:
        marks.update(sorted(product(names[a], names[b]))[:n])
    check(len(marks) == 38, "mark count")
    check(sum(units[i] * units[j] for i, j in marks) == 5000, "fair mark")
    return tuple(tuple(int((i, j) in marks) for j in range(10)) for i in range(10))


def positive_log(x):
    x = F(x)
    check(1 <= x <= 2, "range")
    u = (x - 1) / (x + 1)
    a = 2 * sum(u**j / j for j in range(1, 45, 2))
    return a, a + 2 * u**45 / (45 * (1 - u * u))


def log(x):
    x = F(x)
    check(x >= 1, "positive log required")
    z = 0
    while x > 2:
        z += 1
        x /= 2
    a, b = positive_log(x)
    c, d = positive_log(2)
    return a + z * c, b + z * d


def adverse():
    # The posterior v is uniform within the reported class.
    lo, hi = log(2)
    for shift in (-1, 1):
        step = F(shift, 1000)
        d = F(".01") + step
        p = [F(t, 100) for t in units]
        y = [d] + [(F(".4") - d) / 3] * 6 + [(F(".2") + d) / 3] * 3

        def kl(a, b, end):
            return sum(
                x * (log(x / z)[end] if x >= z else -log(z / x)[1 - end])
                for x, z in zip(a, b)
                if x
            )

        loss = 0
        for high in (True, False):
            direction = [sum((x < 2) == high for x in e) for e in edges]
            norm = F(2, 5) if high else F(3, 5)
            actual = [z * n / (2 * norm) for z, n in zip(y, direction)]
            reference = [z * n / (2 * norm) for z, n in zip(p, direction)]
            check(sum(actual) == sum(reference) == 1, "Bayes")
            loss += norm * (kl(reference, p, 0) - kl(actual, p, 1))
        xi = kl(y, p, 1)
        check(abs(loss + 2 * step * lo + xi) < F(1, 10**15), "test sign")
        increase = 2 * step * lo
        check((loss if shift < 0 else increase) > 23 * xi, "linear-price test")
        print(
            "shift",
            step,
            "xi upper, positive perturbation lower",
            float(xi),
            float(loss if shift < 0 else increase),
        )


def constants():
    q = F
    l2, h2 = log(2)
    c = 5 * log(3)[0] / 6
    kappa = log(q(5, 2))[1] - c
    check(log(5)[1] < q("1.61") and log(q(5, 2))[1] ** 2 < q(".85"), "small logs")
    check(
        4 / (sum(q(1, factorial(i)) for i in range(7)) * q(".999")) ** 2 < q(".55"),
        "one-sided tilted surprise",
    )
    # All late forecasts are normalized on at most four sites.
    late = q("1.0036") * log(4 * 10**10)[1] + q(".1") * log(10**10)[1] + q(".024")
    late += q(".17") * log(480000000)[1]
    check(late < 31 and q(".27") * h2 < q(".2"), "late range")
    check(q(".17") * log(480000000)[1] < q("3.4"), "HL increment")
    mean = log(5)[1] + q(".0036") * 5 * log(3)[1] / 6 + q(".10") + q(".0048")
    check(mean < q("1.72"), "reference average")
    check(
        (q("30.8") * mean + q("6.2")) / (1 - q(31, 6000)) < 60, "tilted second moment"
    )

    data = BANDS

    check([b[0] for b in data[:4]] == [2, 5, 8, 13], "certified families")
    for which, _, grid in data[:4]:
        ratios = WEIGHTS[which]
        check(min(ratios) >= 67000000 and max(ratios) <= 108000000, "early weights")
        for d, r, e, b in grid:
            check(q(117, 100) * abs(b) <= 20000, "bias")
    check(log(q(4 * 108, 67))[1] * q("1.1736") < q("2.34"), "early range")
    check(
        q("1.17") * (32 * q(".708") + 6) < 35 and q(".708") ** 2 > q(1, 2),
        "original constant",
    )
    check(q(".02") * q(".708") / q("1.6") < q(".009"), "bias from xi")
    price = 11 + q("1.17") * (q("1.55") + q("1.70")) + q(".009") + q(".00127")
    check(price < 15, "reduced constant")
    check(
        q("1.17") * q(".0024") + q(".000712") + q(".0036") * kappa < q(".015"),
        "trivial large-error case",
    )
    print("original and strengthened constants pass, coefficient upper", float(price))

    marks = mark_table()
    for side, goal in enumerate((q(".668279"), q(".176442"))):
        ans = 0
        for j, w in enumerate(units):
            s = sum(
                v * (marks[i][j] if side == 0 else marks[j][i])
                for i, v in enumerate(units)
            )
            ans += sum(q(z * w, 10000) * log(q(100, z))[0] for z in (s, 100 - s) if z)
        print(
            "all-other-pairs charge at slot",
            side + 1,
            "lower in 1e-12",
            ans * 10**12 // 1,
        )
        check(ans > goal, "all-others threshold")

    target = q("1.2736")
    _, r, e, _ = next(x for x in data[3][2] if x[0] == 10000)
    credit = q(117, 100) * q(r * e, 10**12) + (1 - q(r, 10**6)) * q(".000712")
    gap = (credit - q("1.27") * kappa) / target
    check(gap > q(".00003306946"), "one percent gap")
    for n, coef, goal in [
        (10**12, 35, q(".000010")),
        (10**12, 15, q(".000023")),
        (10**11, 15, q(".000002")),
    ]:
        # Bound sqrt(ln 2 / n) by a rational ceiling.
        from math import isqrt

        x = q(1 + isqrt(h2 * 10**32 // n), 10**16)
        check(x * x * n > h2, "root")
        loss = (coef * x + (q("1.27") * h2 / n if coef == 35 else 0)) / target
        check(gap - loss > goal, "parity guarantee")
        print(
            "n",
            n,
            "coefficient",
            coef,
            "parity gap lower in 1e-12",
            (gap - loss) * 10**12 // 1,
        )


if __name__ == "__main__":
    constants()
    adverse()
