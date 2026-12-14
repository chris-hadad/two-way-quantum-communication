"""Independent preparations and one sign. Exact masses and entropy bounds."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, prod

from ranking import EDGES, LN2, SCALE, SITES, inside, linear_log

if not __debug__:
    raise SystemExit("Enable assertions.")

F = (1, -1, 0, 0, 0)
CUTS = EDGES[1:]  # all balanced small sides except 01
Q_CUT, D_CUT = (3, 4), (0, 4)


def mark(r):
    return sum(F[j] for j in r)


def column(a, cut, sign, u, early=False):
    """Integers in units of 1/[8 (36(num + den))^3] before orientation."""
    m, n = u.numerator, u.denominator
    marks = tuple(map(mark, cut))
    j = sum(map(abs, marks))
    if j == 0 and not early:
        return 64 * n**3 + sign * m**3 * prod(map(mark, a))
    if j == 3 and not early:
        return 8 * m**3 * (1 - sign * prod(marks))
    return 8 * m**j * (2 * n) ** (3 - j)


def crossings(r):
    return [a for a in EDGES if len(set(a).intersection(r)) == 1]


def prior(u):
    masses = Counter()
    m, n = u.numerator, u.denominator
    for r in CUTS:
        for a in crossings(r):
            masses[a] += m if mark(r) else 2 * n
    assert set(masses) == set(EDGES)
    assert sum(masses.values()) == 36 * (m + n)
    for a in EDGES:
        count = Counter(tuple(sorted(p[i] for i in a)) for p in permutations(SITES))
        assert count == dict.fromkeys(EDGES, 12)
        assert sum(count[b] * masses[b] for b in EDGES) == 12 * sum(masses.values())
    differing = sum(masses[i, j] for i, j in EDGES if F[i] != F[j])
    assert 3 * differing == 2 * sum(masses.values())
    return masses


def verify_by_word(u, p):
    expected = {a: 8 * prod(p[b] for b in a) for a in product(EDGES, repeat=3)}
    for sign in (-1, 1):
        got = Counter()
        for r in product(CUTS, repeat=3):
            for a in product(*(crossings(cut) for cut in r)):
                w = column(a, r, sign, u)
                assert w >= 0
                got[a] += w
        assert got == expected and len(got) == 1000
    t = 5 * u**3 / 121
    for x in product(SITES, repeat=3):
        y = t * prod(F[i] for i in x)
        assert abs(y) < 1 and (1 + y) / 2 + (1 - y) / 2 == 1


def compare_environment(u, p):
    # A mixture of uniform triangles. This kernel simulates each conditional
    # loss law from the pair but does not simulate the joint orientation.
    m, n = u.numerator, u.denominator
    triangles = {
        tri: (3 * m, 2 * n + Q(m, 2), 2 * m)[sum(i < 2 for i in tri)]
        for tri in combinations(SITES, 3)
    }
    assert all(v >= 0 for v in triangles.values())
    for edge in EDGES:
        assert sum(w for t, w in triangles.items() if set(edge) <= set(t)) == p[edge]
    for x, e in permutations(SITES, 2):
        mass = sum(
            triangles[tuple(sorted((x, e, j)))] for j in SITES if j not in (x, e)
        )
        assert mass == p[tuple(sorted((x, e)))]
    total = 2 * sum(p.values())
    den = Counter()
    price = Counter()
    for a, w in p.items():
        price[w] -= 2 * w
        for e in a:
            den[e] += w
    for d in den.values():
        price[d] += d
    cap = linear_log(price, total)
    print("H(X|E), per flag", f"{float(cap[0]):.14f}")
    assert cap[1] - Q(2, 3) < Q(6, 5)
    price = Counter({total: total})
    for d in den.values():
        price[d] -= d
    mi = linear_log(price, total)
    print("H(X) - 1, per flag", f"{float(mi[0]) - 1:.14f}")
    assert mi[1] - 1 < Q(131, 100)
    return den


def score(u, probe=1, early=False):
    m, n = u.numerator, u.denominator
    t = 5 * u**3 / 121
    a0, b0 = t.numerator, t.denominator
    total = 8 * (36 * (n + m)) ** 3 * 8 * 2 * b0
    count = 0
    coeff, size, refinement = Counter(), Counter(), Counter()
    logs = {
        name: Counter() for name in ("r", "xr", "ar", "tr", "atr", "xtr", "etr", "xetr")
    }
    for j in range(4):
        cuts = (D_CUT,) * j + (Q_CUT,) * (3 - j)
        copies = comb(3, j) * 6**j * 3 ** (3 - j)
        signs = (-1, 1) if early or j < 3 else (-1,)
        if not early and j < 3:
            # Swapping the two marks on a Q axis interchanges signs.
            signs, copies = (1,), 2 * copies
        for s in signs:
            loss, cell, fine = Counter(), Counter(), Counter()
            marginal = {name: Counter() for name in logs}
            for a in product(*(crossings(c) for c in cuts)):
                weight = copies * column(a, cuts, s, u, early)
                for x in product(*a):
                    e = tuple(sum(pair) - i for pair, i in zip(a, x))
                    sides = tuple(i in r for i, r in zip(x, cuts))
                    assert sides == tuple(i not in r for i, r in zip(e, cuts))
                    rank = prod(2 if bit else 3 for bit in sides)
                    w = weight * (b0 + probe * s * a0 * prod(F[i] for i in x))
                    assert w > 0 and (e, x) not in cell
                    count += w
                    loss[e] += w
                    cell[e, x] = w
                    fine[e, tuple(F[i] for i in x)] += w
                    variables = dict(e=e, t=sides, a=a, x=x, r=cuts)
                    for name, table in marginal.items():
                        table[tuple(variables[k] for k in name)] += w
                    size[rank] += w
            assert len(loss) == 125 and len(cell) == 1728
            for name, table in marginal.items():
                for w in table.values():
                    assert w % copies == 0
                    logs[name][w // copies] += w
            for w in fine.values():
                refinement[w] += w
            degrees = Counter(e for e, x in cell)
            for e, w in loss.items():
                assert degrees[e] == prod(3 if i in r else 2 for i, r in zip(e, cuts))
                coeff[w] += w
            for (e, x), w in cell.items():
                assert loss[e] < w * 32
                coeff[w] -= w
                refinement[w] -= w
    assert count == total and sum(size.values()) == total
    extra = coeff.copy()
    extra[6] -= 3 * total // 2
    size[6] -= 3 * total // 2
    gain, volume = linear_log(extra, total), linear_log(size, total)
    assert gain[1] - gain[0] < Q(1, 10**51)
    print("Odds, sign, early", u, probe, early, "gain, size gain")
    print(*(f"{float(v[0]):.14g}" for v in (gain, volume)))
    if u == Q(3, 5000) and probe == 1 and not early:
        resolved = linear_log(refinement, total)
        print(
            "Fine trits given to both labs, actual reply", f"{float(resolved[0]):.12f}"
        )
        check_costs(u, total, logs, gain, resolved)
    return gain, volume


def check_costs(u, total, logs, gain, resolved):
    p = prior(u)
    tables = {name: Counter() for name in ("a", "x", "s", "as", "xs")}
    t = 5 * u**3 / 121
    for a in product(EDGES, repeat=3):
        for x in product(*a):
            for s in (-1, 1):
                w = (
                    8
                    * prod(p[i] for i in a)
                    * (t.denominator + s * t.numerator * prod(F[i] for i in x))
                )
                v = dict(a=a, s=s, x=x)
                for name, table in tables.items():
                    table[tuple(v[j] for j in name)] += w
    for name, table in tables.items():
        logs[name] = Counter()
        for w in table.values():
            logs[name][w] += w
    assert all(sum(c.values()) == total for c in logs.values())
    # The r keys already include the sign. Logs store sum of w log w.
    costs = [Counter({5: 3 * total, total: -total})]
    costs[0].update(logs["x"])
    for terms in (
        ("as", "", "a", "s"),
        ("xr", "s", "xs", "r"),
        ("atr", "r", "ar", "tr"),
        ("xetr", "tr", "xtr", "etr"),
    ):
        a, b, c, d = terms
        price = logs[a].copy()
        price.update(logs[b] if b else {total: total})
        price.subtract(logs[c])
        price.subtract(logs[d])
        costs.append(price)
    bounds = [linear_log(c, total) for c in costs]
    assert all(a > 0 for a, b in bounds)
    print("Five costs in bits", *(f"{float(a):.12g}" for a, b in bounds))
    objective = linear_log({5: 3, 2: -3, 6: Q(-3, 2)})
    assert sum(a for a, b in bounds) + gain[0] <= objective[1]
    assert sum(b for a, b in bounds) + gain[1] >= objective[0]
    assert resolved[1] < 3 * Q(6, 5)
    d = Q(4 + 5 * u, 12 * (1 + u))
    early = d**3 * t**2 * Q(49, 128) * Q(SCALE, LN2[1])
    assert early > Q("1.6e-24")
    print("Mandatory early lower cost", f"{float(early):.10g}")


def main():
    u = Q(3, 5000)
    for odds in (u, Q(1, 1000)):
        p = prior(odds)
        verify_by_word(odds, p)
        compare_environment(odds, p)
    gain, volume = score(u)
    inside(gain, "7.34248e-28", "7.34249e-28")
    assert volume[0] > 100 * gain[1]
    for q in (score(u, -1), score(u, 0), score(u, 1, True), score(Q(1, 1000))):
        assert q[0][1] < 0
    inside(score(u, 0, True)[0], "-1e-51", "1e-51")
    # Loss 333, all-Q cut 34. Both x=000 and x=110 contribute at each
    # sign, with the same fine product but orthogonal fine mark records.
    e = (3,) * 3
    words = [(0, 0, 0), (1, 1, 0)]
    for s in (-1, 1):
        assert len({tuple(F[i] for i in x) for x in words}) == 2
        assert all(prod(F[i] for i in x) == 1 for x in words)
        for x in words:
            a = tuple((i, j) for i, j in zip(x, e))
            assert column(a, (Q_CUT,) * 3, s, u) > 0
    groups = 10**58
    slack = gain[0] - Q("4e-28") - Q(1, groups)
    assert slack > 0 and 2 * groups * slack**2 / 25 > 80
    print("Independent priors, all signs and the fine-record contrast passed.")


if __name__ == "__main__":
    main()
