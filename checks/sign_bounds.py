"""Rebuild the finite comparison, checking bounds with integer arithmetic."""

from collections import defaultdict
from itertools import combinations, permutations, product
from fractions import Fraction
from functools import lru_cache
from sign_cells import setup, solve
from sign_newton import polish

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


# Integer enclosures for logarithms
P = 1 << 61
GRID = 1024


def atanh_lower(u, v, n):
    return sum((2 * P * u**j) // (j * v**j) for j in range(1, 2 * n, 2))


BASE = [atanh_lower(i - GRID, i + GRID, 28) for i in range(GRID, 2 * GRID + 1)]
LN2 = BASE[-1]
assert 2 * P * 9 < 8 * 57 * 3**57
assert 2 * P * 9 < 8 * 7 * 2048**7


def binary_bounds(y, x):
    # Return integer lower and upper bounds in units of 1/P, for y >= x.
    assert y >= x > 0
    k = y.bit_length() - x.bit_length()
    if y < (x << k):
        k -= 1
    a = y * GRID
    b = x << k
    j = a // b
    u = a - j * b
    v = a + j * b
    c = (
        BASE[j - GRID]
        + (2 * P * u) // v
        + (2 * P * u**3) // (3 * v**3)
        + (2 * P * u**5) // (5 * v**5)
    )
    return k * P + (c * P) // (LN2 + 29), k * P + ((c + 33) * P + LN2 - 1) // LN2


V = tuple(range(5))
E = list(combinations(V, 2))
C = list(combinations(V, 1)) + list(combinations(V, 2))
F = (1, 1, -1, -1, 0)
G = (1, 1, -1, 0, -1)
eq = tuple(product(range(10), repeat=3))
cq = tuple(product(range(15), repeat=3))


def words(k):
    if k == 0:
        return [0, 2, 2, 2, 2, 2, 2, 1, 1, 1]
    if k == 1:
        return [1, 13, 13, 13, 13, 13, 13, 7, 7, 7]
    return [0, 3, 3, 2, 3, 3, 2, 0, 2, 2]


def action(lst, p):
    return [lst.index(tuple(sorted(p[i] for i in a))) for a in lst]


@lru_cache(maxsize=None)
def symmetries(k, component):
    # Rebuild the whole acting group independently of the numerical quotient.
    group = []
    for flip in range(2 if k < 2 and component == "both" else 1):
        local = []
        for sw, sw2 in product(range(2), range(2 if component == "f" else 1)):
            p = list(V)
            if sw:
                p[0], p[1] = p[1], p[0]
            if sw2:
                p[2], p[3] = p[3], p[2]
            if flip:
                p[3], p[4] = p[4], p[3]
            ae = action(E, p)
            ac = action(C, p)
            assert [words(k)[a] for a in ae] == words(k)
            for fun, other, which in [(F, G, "f"), (G, F, "g")]:
                if component in (which, "both"):
                    assert tuple(fun[i] for i in p) == (other if flip else fun)
            local.append((ae, ac))
        for perm in permutations(range(3)):
            for i, j, third in product(local, repeat=3):
                group.append((perm, (i[0], j[0], third[0]), (i[1], j[1], third[1])))

    def image(t, p, act, n):
        return act[0][t[p[0]]] * n * n + act[1][t[p[1]]] * n + act[2][t[p[2]]]

    ar = [min(image(t, p, a, 10) for p, a, c in group) for t in eq]
    cr = [min(image(t, p, c, 15) for p, a, c in group) for t in cq]
    stabilizer = {
        c: [(p, a) for p, a, b in group if image(cq[c], p, b, 15) == c] for c in set(cr)
    }
    return ar, cr, stabilizer, len(group), image


def profiles(mode, sign):
    table = []
    for i, j, third in eq:
        row = []
        for p, q, r in product(range(2), repeat=3):
            x, y, z = E[i][p], E[j][q], E[third][r]
            e = 25 * E[i][1 - p] + 5 * E[j][1 - q] + E[third][1 - r]
            u = F[x] * F[y] * F[z]
            v = G[x] * G[y] * G[z]
            signs = (1, -1) if mode == "early" else (sign,)
            for s in signs:
                h = 2 + s * (
                    2 * u if mode == "latef" else 2 * v if mode == "lateg" else u + v
                )
                if h:
                    row.append((h, e + (125 if s < 0 else 0), 3 * (1 + u) + 1 + v))
        table.append(row)
    return table


D = 1 << 90


def round_masses(indices, t, groups, order):
    # Exact stochastic rows. Then average over every cut stabilizer.
    out = [0] * len(t)
    for indices_j in indices.values():
        raw = [int(float(t[i]) * D) for i in indices_j]
        total = sum(raw)
        assert min(raw) >= 0 and total > 0
        rounded = [r * D // total for r in raw]
        j = raw.index(max(raw))
        rounded[j] += D - sum(rounded)
        for i, r in zip(indices_j, rounded):
            out[i] = r
    for members in groups.values():
        assert order % len(members) == 0
        total = sum(out[i] for i in members)
        for i in members:
            out[i] = total * (order // len(members))
    for js in indices.values():
        assert sum(out[i] for i in js) == D * order
    return out


def value(components, table, components_mass, fine=False):
    lo = hi = 0
    for rows in components.values():
        sums = defaultdict(int)
        entries = []
        for i, a in rows:
            if not components_mass[i]:
                continue
            for h, e, uv in table[a]:
                key = e * 9 + uv if fine else e
                z = components_mass[i] * h
                sums[key] += z
                entries.append((key, z))
        for key, z in entries:
            lower_log, u = binary_bounds(sums[key], z)
            lo += z * lower_log
            hi += z * u
    return lo, hi


def certify(k, mode, sign, d, t, z):
    component = {"latef": "f", "lateg": "g"}.get(mode, "both")
    ar, cr, stab, order, image = symmetries(k, component)
    prof = profiles(mode, sign)
    denh = [sum(h for h, e, v in events) for events in prof]
    weights = words(k)
    den = 32 * sum(weights) ** 3
    mult = defaultdict(int)
    for a, (x, y, w) in enumerate(eq):
        assert denh[a] == denh[ar[a]]
        mult[ar[a]] += weights[x] * weights[y] * weights[w]
    bycut = [
        [a for a, (x, y) in enumerate(E) if ((x in S) != (y in S)) and weights[a]]
        for S in C
    ]
    indices = defaultdict(list)
    groups = defaultdict(list)
    components = defaultdict(list)
    i = 0
    for c in sorted(set(cr)):
        for x, y, w in product(*(bycut[j] for j in cq[c])):
            a = 100 * x + 10 * y + w
            if not denh[a]:
                continue
            assert int(d["ci"][i]) == c and int(d["ai"][i]) == a
            indices[ar[a]].append(i)
            groups[(c, min(image(eq[a], p, b, 10) for p, b in stab[c]))].append(i)
            components[c].append((i, a))
            i += 1
    assert i == len(t) == len(z)
    assert set(indices) == {a for a in mult if denh[a] and mult[a]}
    assert len(components) == len(set(cr))
    b = round_masses(indices, t, groups, order)
    comp_mass = [b[i] * mult[ar[int(a)]] for i, a in enumerate(d["ai"])]
    exactden = den * D * order * P
    lower, upper = value(components, prof, comp_mass)
    answer = {"achieved": [Fraction(lower, exactden), Fraction(upper, exactden)]}
    if mode == "late":
        fine = value(components, prof, comp_mass, True)
        answer["fine_fixed"] = [Fraction(v, exactden) for v in fine]
    # Entire global upper bound, positive conditional predictions even at absent cuts.
    maxcost = defaultdict(int)
    probe = [1 + int(float(v) * (1 << 215)) // denh[int(a)] for v, a in zip(z, d["ai"])]
    assert min(probe) > 0
    for c, rows in components.items():
        sums = defaultdict(int)
        for i, a in rows:
            for h, e, _ in prof[a]:
                sums[e] += probe[i] * h
        for i, a in rows:
            cost = sum(
                h * binary_bounds(sums[e], probe[i] * h)[1] for h, e, _ in prof[a]
            )
            maxcost[ar[a]] = max(maxcost[ar[a]], cost)
    cap = Fraction(sum(mult[a] * maxcost[a] for a in indices), den * P)
    answer["optimal"] = [answer["achieved"][0], cap]
    assert cap >= answer["achieved"][0]
    return answer, {
        "rows": len(t),
        "orbits": len(components),
        "used": sum(any(b[i] for i, a in rows) for rows in components.values()),
        "edge_groups": len(indices),
    }


def interval(x, places=13):
    def dec(i):
        u, v = divmod(i, 10**places)
        return f"{u}.{v:0{places}d}"

    lo, hi = x
    return [dec((lo * 10**places).__floor__()), dec((hi * 10**places).__ceil__())]


def run(k, mode, s):
    d = setup(k, mode, s)
    t, _ = solve(d, 75)
    t, z = polish(t, d)
    val, cnt = certify(k, mode, s, d, t, z)
    return val, cnt


def full(k):
    records = {}

    def pair(mode):
        out = []
        for s in (1, -1):
            v, c = run(k, mode, s)
            records[mode + str(s)] = {
                **c,
                **{key: interval(intervals) for key, intervals in v.items()},
            }
            out.append(v)
        return {
            key: [a + b for a, b in zip(out[0][key], out[1][key])] for key in out[0]
        }

    early, c = run(k, "early", 1)
    records["early"] = {
        **c,
        **{key: interval(intervals) for key, intervals in early.items()},
    }
    late = pair("late")
    f = pair("latef")
    g = pair("lateg") if k == 2 else f
    split = [(a + b) / 2 for a, b in zip(f["optimal"], g["optimal"])]
    omit_log = (
        [binary_bounds(6, 1)] if k < 2 else [binary_bounds(20, 3), binary_bounds(5, 1)]
    )
    omit = [
        Fraction(3, 2)
        * sum(
            Fraction(u[i], P) * w
            for u, w in zip(
                omit_log, [1] if k < 2 else [Fraction(3, 5), Fraction(2, 5)]
            )
        )
        for i in range(2)
    ]
    assert omit[0] > late["optimal"][1] and late["optimal"][0] > early["optimal"][1]
    assert (
        early["optimal"][0] > split[1] and late["achieved"][0] > late["fine_fixed"][1]
    )
    summary = {
        "late": late["optimal"],
        "early": early["optimal"],
        "omit": omit,
        "fine_fixed": late["fine_fixed"],
        "coarse_fixed": late["achieved"],
        "split": split,
    }
    for lo, hi in summary.values():
        assert 0 <= hi - lo < Fraction(1, 10**13)
    # Early, late, omission in billionths of a bit, in the published row order.
    displayed = (
        (3662433418, 3672591562, 3877443751),
        (3648918794, 3658540623, 3877443751),
        (3664553789, 3669212293, 3856425892),
    )[k]
    for label, centre in zip(("early", "late", "omit"), displayed):
        lo, hi = summary[label]
        assert (
            centre - Fraction(1, 2) < lo * 10**9 <= hi * 10**9 < centre + Fraction(1, 2)
        )
    return {
        "setting": k + 1,
        "summary": {key: interval(x) for key, x in summary.items()},
        "terms": records,
    }


if __name__ == "__main__":
    for k in range(3):
        result = full(k)
        print("Input", k + 1, result["summary"])
