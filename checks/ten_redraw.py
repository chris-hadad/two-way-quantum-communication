"""Enumerate two-axis message laws, then redraw from the conditional loss law."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import fsum, log


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def edge(u, v):
    return tuple(sorted((u, v)))


def mass(pair, d, high):
    count = sum(x in high for x in pair)
    return ((Q(".2") + d) / 3, (Q(".4") - d) / 3, d)[count]


def reports(x, a, control):
    if control:
        accept = int(x in ((0, 0), (0, 3), (1, 1), (1, 2)))
        if accept and a in (((0, 2), (0, 2)), ((0, 2), (1, 3)), ((1, 2), (1, 2))):
            yield accept, (((0, 1), (0, 1)), ()), 1
        else:
            yield accept, (tuple((pair[0],) for pair in a), a), 1
        return
    # Both reporters see all their own letters. Neither report is coordinatewise.
    px = Q(1 + (3 * x[0] + x[0] * x[1] + 4 * x[1]) % 9, 10)
    for report, p in ((0, 1 - px), (1, px)):
        prob = Q(1 + (sum(a[0]) + 3 * sum(a[1]) + 4 * report) % 7, 8)
        for mode, weight in ((0, 1 - prob), (1, prob)):
            cuts = []
            for i in range(2):
                low, high = a[i]
                extra = sum(a[1 - i]) + report + mode
                cuts.append(
                    tuple(
                        y
                        for y in range(5)
                        if y == low or (y != high and ((y + extra) % 3 == 0))
                    )
                )
            yield report, (tuple(cuts), ()), p * weight


def enumerate_rows(ds, control=False):
    groups = ((0, 1), (0, 1) if control else (1, 4))
    pool = defaultdict(lambda: defaultdict(Q))
    for left, right in product(permutations(range(5), 2), repeat=2):
        x, e = tuple(zip(left, right))
        a = tuple(map(edge, x, e))
        weight = mass(a[0], ds[0], groups[0]) * mass(a[1], ds[1], groups[1]) / 4
        if not weight:
            continue
        for s, r, likelihood in reports(x, a, control):
            pool[s, r, e][x] += weight * likelihood
    rows = []
    for (s, r, e), possible in pool.items():
        total = sum(possible.values())
        for x, w in product(possible, repeat=2):
            weight = possible[x] * possible[w] / total
            a, b = tuple(map(edge, x, e)), tuple(map(edge, w, e))
            sides = tuple(xi in cut for xi, cut in zip(x, r[0]))
            assert sides == tuple(wi in cut for wi, cut in zip(w, r[0]))
            assert sides == tuple(ei not in cut for ei, cut in zip(e, r[0]))
            rows.append(
                (weight, dict(X=x, A=a, E=e, W=w, B=b, S=s, R=r, F=(s, r), D=sides))
            )
    assert sum(weight for weight, _ in rows) == 1
    return rows


def close(left, right):
    assert abs(left - right) < 3e-12, (left, right)


def measure(rows, order):
    for _, row in rows:
        for word, letters in (
            ("X", "xy"),
            ("D", "ij"),
            ("B", "bc"),
            ("E", "ef"),
            ("A", "uv"),
        ):
            for k, letter in zip(order, letters):
                row[letter] = row[word][k]
        row["m"], row["n"] = (row["R"][0][k] for k in order)
    data = [(float(weight), row) for weight, row in rows]
    values = {}

    def H(fields):
        fields = "".join(sorted(set(fields)))
        if fields not in values:
            dist = defaultdict(float)
            for weight, row in data:
                dist[tuple(row[k] for k in fields)] += weight
            values[fields] = fsum(-p * log(p) for p in dist.values())
        return values[fields]

    def cond(a, z):
        return H(a + z) - H(z)

    def info(a, b, z=""):
        return cond(a, z) - cond(a, b + z)

    def expected_loss(letter, fields, subset):
        counts, totals = defaultdict(float), defaultdict(float)
        for weight, row in data:
            z = tuple(row[k] for k in fields)
            assert row[letter] in subset(row)
            counts[z, row[letter]] += weight
            totals[z] += weight
        # A positive smoothing perturbation keeps the bound nontrivial on null atoms.
        return fsum(
            -weight
            * log(
                (counts[z, row[letter]] + 0.00001)
                / (totals[z] + 0.00001 * len(subset(row)))
            )
            for weight, row in data
            for z in [tuple(row[k] for k in fields)]
        )

    C, c = log(2.5), 5 * log(3) / 6
    delta = 2 * C - cond("X", "EF")
    initial, G = info("A", "S"), info("X", "E", "FD")
    ledger = []
    for pos, (letter, side, bit, loss, cut) in enumerate(
        zip("xy", "ij", "bc", "ef", "mn")
    ):
        past, sides = "x"[:pos], "i"[:pos]
        Z, F = "S" + past, "F" + past
        H0 = cond(letter, Z)
        T, T1 = cond(letter, "A" + Z), cond(side, "B" + F)
        V = cond(letter, F + side)
        Y, Y1 = cond(letter, "E" + F), cond(letter, "B" + F + side)
        J, charge = info(letter, "BR", Z), info(side, "A", "F" + sides)
        U = H0 - T - V
        r, j = info(letter, "R", Z), info(side, past, "F" + sides)
        k = info(letter, "B", F + side)
        before = info(past, "B", "F" + sides)
        after = info(past + letter, "B", "F" + sides + side)
        close(J, H0 - T1 - Y1)
        close(J, U + T - T1 + k)
        close(J, r + charge + after - before)
        close(U, r + charge - j)
        assert T1 < T + 3e-12 and Y1 > Y - 3e-12

        # Score the actual original coordinate under cut and loss forecasts.
        def allowed(row):
            return tuple(
                u for u in range(5) if (u in row[cut]) != (row[loss] in row[cut])
            )

        def own_side(row):
            return tuple(u for u in range(5) if (u in row[cut]) == row[side])

        source = expected_loss(letter, Z + cut + loss, allowed)
        second = expected_loss(letter, Z + cut + side, own_side)
        full = expected_loss(letter, Z + cut, lambda row: range(5))
        assert source > max(Y, Y1) - 3e-12 and second > V - 3e-12
        assert r > H0 - full - 3e-12
        for alpha, eps in ((0.17, 0.0036), (0.2275, 0.0036), (0.20, 0.01)):
            t = 1 / (1 + alpha)
            early = H0 - T - t * (1 + eps) * source - (1 - t) * second + t * eps * c
            assert t * (J + eps * (c - Y) + alpha * U) > early - 3e-12
            for lam in (0, 0.10, 0.73, 1):
                late = H0 - (1 - lam) * T - lam * T1 - (1 + eps) * source + eps * c
                assert J + eps * (c - Y) > late - 3e-12
        ledger.append(
            (J, U, charge, r, j, T - T1, Y1 - Y, info(bit, "S" + past + letter))
        )
    close(initial + sum(item[0] for item in ledger), delta)
    for split in (0, 1, 2):
        taken = (
            initial
            + sum(item[1] for item in ledger[:split])
            + sum(item[2] for item in ledger[split:])
        )
        spare = (
            G
            + sum(item[4] for item in ledger[:split])
            + sum(item[3] for item in ledger[split:])
        )
        close(taken + spare, delta)
        local = sum(item[7] for item in ledger[:split])
        assert (
            local
            < info("bc"[:split], "S") + sum(item[0] for item in ledger[:split]) + 3e-12
        )
    print(
        "order",
        order,
        "Delta",
        round(delta, 8),
        "T-T'",
        [round(v[5], 8) for v in ledger],
        "Y'-Y",
        [round(v[6], 8) for v in ledger],
        "late r",
        round(ledger[1][3], 8),
    )


def adaptive_control():
    rows = enumerate_rows((Q(".01"), Q(".10")), True)
    keep = [(w, r) for w, r in rows if r["F"][0] == 1 and r["R"][1] == ()]
    for prefix in (0, 1):
        sub = [(w, r) for w, r in keep if r["X"][0] == prefix]
        values = []
        for key in ("A", "B", "E"):
            pool = defaultdict(lambda: defaultdict(Q))
            for w, row in sub:
                pool[row[key]][row["D"][1]] += w
            entropy = sum(
                -float(p) * log(p / sum(group.values()))
                for group in pool.values()
                for p in group.values()
            ) / float(sum(w for w, _ in sub))
            values.append(entropy)
        close(values[0], prefix * log(2))
        close(values[1], log(2) / 2)
        close(values[2], 0)
        print("adaptive control", prefix, "T, T', H(D2|E)", values)


if __name__ == "__main__":
    for pair in (("0", ".01"), (".005", ".015"), ("0", ".10")):
        experiment = enumerate_rows(tuple(map(Q, pair)))
        print("d", pair, "redrawn histories", len(experiment))
        for ordering in ((0, 1), (1, 0)):
            measure(experiment, ordering)
    adaptive_control()
