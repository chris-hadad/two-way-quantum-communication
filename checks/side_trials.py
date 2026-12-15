"""Small direct checks of the report, the reverse chains and the first obstruction."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import log

from side_price import ln

if not __debug__:
    raise RuntimeError("Assertions required")


def barrier():
    # Site 0 represents the entire H class. Conditional-on-L likelihood.
    divergence = ln(F(5, 3))[0]
    revealed = F(2, 3) * ln(F(5, 6))[1] + F(1, 3) * ln(F(5, 3))[1]
    assert revealed < F(96, 1000) * divergence
    z = (1821, 492, 451, 414)
    norm = F(2 * z[0] + sum(z[1:]), 5)
    penalty = 0
    for i, j in combinations(range(4), 2):
        w = F(2, 15) if i == 0 else F(1, 30)
        side = F(4, 5) if i == 0 else F(3, 5)
        for a, b, t in [(i, j, side), (j, i, 1 - side)]:
            penalty += w * z[a] / norm * ln(F(z[a], z[a] + z[b]) / t)[1]
    assert penalty < F(133, 10**5)
    print("Barrier", float(revealed / divergence), float(penalty))


edges = tuple(combinations(range(5), 2))
letters = tuple(product(range(5), repeat=2))


def reply(a, bad):
    i, j = a
    if j == 1:
        return {(0, 2): F(1)}
    if i < 2 and bad:
        return {(0, 1): F(1)}
    if i == 0:
        return {(0, k): F(1, 2) for k in range(2, 5) if k != j}
    if i == 1:
        return {(0, j): F(1)}
    return {(0, k): F(1, 2) for k in a}


def masses(a, law):
    def edge_mass(e):
        if e[1] == 1:
            return F(0)
        return F(1 + (e[0] < 2), 15)

    m, n = map(edge_mass, a)
    if not m * n:
        return F(0)
    types = tuple(e[0] < 2 for e in a)
    if law == "standard":
        return m * n
    if law == "mixed":
        return F(1, 36) if all(types) else F(0)
    assert law == "coupled"
    if types[0] != types[1]:
        return F(0)
    return F(1, 72) if all(types) else F(1, 18)


def rows(law, bad):
    output = []
    all_reports = {}
    for x in letters:
        color = tuple(t < 2 for t in x)
        all_reports[x] = {
            (color, i): F(24 if sum(x) % 5 == i else 19, 100) for i in range(5)
        }
        assert sum(all_reports[x].values()) == 1
    assert len({tuple(tab.items()) for tab in all_reports.values()}) >= 5
    for a in product(edges, repeat=2):
        r1, r2 = (reply(e, bad) for e in a)
        choices = {(u, v): r1[u] * r2[v] for u in r1 for v in r2}
        assert sum(choices.values()) == 1
        if not masses(a, law):
            continue
        for x in product(*a):
            e = tuple(sum(pair) - j for j, pair in zip(x, a))
            for r, pr in choices.items():
                d = tuple(j in h for j, h in zip(e, r))
                assert all((j in h) != b for j, h, b in zip(x, r, d))
                for report, ps in all_reports[x].items():
                    output.append(
                        (a, x, e, (report, r), d, masses(a, law) * ps * pr / 4)
                    )
    assert sum(w for *_, w in output) == 1
    return output


def profile(law, bad):
    table = rows(law, bad)

    def h(f):
        out = defaultdict(int)
        for a, x, e, r, d, w in table:
            out[f(a, x, e, r, d)] += w
        return -sum(float(t) * log(float(t)) for t in out.values())

    # All entropy calculations below are floating diagnostics.
    y = h(lambda a, x, e, r, d: (x, e, r)) - h(lambda a, x, e, r, d: (e, r))
    gamma = (
        h(lambda a, x, e, r, d: (e, d, r))
        + h(lambda a, x, e, r, d: (x, d, r))
        - h(lambda a, x, e, r, d: (e, x, r))
        - h(lambda a, x, e, r, d: (d, r))
    )
    loss = (
        h(lambda a, x, e, r, d: (a, r))
        + h(lambda a, x, e, r, d: (d, r))
        - h(lambda a, x, e, r, d: (a, d, r))
        - h(lambda a, x, e, r, d: r)
    )
    for order in ((0, 1), (1, 0)):
        errors = sharp = 0
        jtotal = ktotal = atotal = htotal = itotal = 0
        for i in range(2):
            coarse = defaultdict(lambda: [0, 0])
            fine = defaultdict(lambda: [0, 0])
            counts = defaultdict(lambda: defaultdict(int))
            for a, x, e, r, d, w in table:
                t = order[i]
                pre = tuple(d[z] for z in order[:i])
                after = tuple(a[z] for z in order[i + 1 :])
                z = tuple(x[z] for z in order[:i])
                ctx = r, after, pre
                coarse[ctx][int(d[t])] += w
                fine[r[0], a, z][int(x[t] == a[t][0])] += w
                vals = (r, after, pre, z, a[t], x[t], e[t], d[t])
                for key in (
                    "01",
                    "012",
                    "014",
                    "0124",
                    "0123",
                    "01234",
                    "0127",
                    "01237",
                    "012347",
                    "01267",
                    "012357",
                    "0123567",
                    "01257",
                ):
                    counts[key][tuple(vals[int(b)] for b in key)] += w
            hh = {
                k: -sum(float(v) * log(float(v)) for v in line.values())
                for k, line in counts.items()
            }
            atotal += hh["014"] + hh["012"] - hh["01"] - hh["0124"]
            itotal += hh["0124"] + hh["0123"] - hh["012"] - hh["01234"]
            jtotal += hh["01267"] + hh["012357"] - hh["0127"] - hh["0123567"]
            ktotal += hh["0127"] + hh["01234"] - hh["012"] - hh["012347"]
            htotal += hh["01257"] - hh["0127"]
            errors += (
                sum(sum(v) for v in coarse.values() if min(v) < F(38, 100) * sum(v)) / 2
            )
            sharp += sum(sum(v) for v in fine.values() if min(v) == 0) / 2
            if not bad:
                assert min(min(v) / sum(v) for v in coarse.values()) >= F(19, 43)
        assert sharp == {"mixed": F(1), "coupled": F(1, 2), "standard": F(4, 5)}[law]
        assert errors == (sharp if bad else 0)
        assert atotal + jtotal <= gamma + loss + 1e-9
        assert ktotal <= loss + 1e-9
        assert y <= min(log(6) + atotal + itotal - gamma, htotal) + 1e-9
    print(law, bad, len(table), float(errors), float(sharp), y / log(2) / 2)


if __name__ == "__main__":
    barrier()
    for law, bad in (
        ("standard", False),
        ("mixed", False),
        ("coupled", False),
        ("standard", True),
    ):
        profile(law, bad)
