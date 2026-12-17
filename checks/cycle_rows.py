"""Actual named histories for the cyclic input, including the deleted grid.

Run python3 -BS checks/cycle_rows.py from the repository root.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise SystemExit("Enable assertions")

if __package__:
    from . import cycle_controls as control
else:
    import cycle_controls as control

D, lb = control.D, control.lb

NAMES = ((0, 1), (2, 3), (4,))
COLOR = (0, 0, 1, 1, 2)
EDGES = tuple(combinations(range(5), 2))
GRID = set(product(NAMES[1], range(4), NAMES[0]))
DROP = (2, 0, 0)
LOSS = (0, 4, 2)
OLD = (NAMES[1], NAMES[2], NAMES[0])
NEW = ((0,), NAMES[2], NAMES[0])
SELECTED = {tuple(tuple(sorted(z)) for z in zip(LOSS, x)) for x in GRID - {DROP}}
P = Q(2, 3)


def source(p, n):
    """Enumerate unordered pair words. Return integer weights and omissions."""
    den = 3 * p.denominator * 8 * (6 if n == 3 else 1)
    law = {}
    for a in control.OMISSIONS:
        sign = p if a in control.plus else 1 - p
        if not sign:
            continue
        axes = []
        for c in a:
            i, j = sorted(set(range(3)) - {c})
            axes.append(tuple(product(NAMES[i], NAMES[j])))
        if n == 3:
            axes.append(tuple(product(NAMES[0], range(2, 5))))
        w = den * sign / (3 * prod(map(len, axes)))
        assert w.denominator == 1
        for word in product(*axes):
            assert word not in law
            law[word] = w.numerator, a
    assert len(law) == (20 if p in (0, 1) else 40) * (6 if n == 3 else 1)
    assert sum(m for m, _ in law.values()) == den
    return law, den


def colors(x):
    return tuple(COLOR[t] for t in x[:2])


def signal(x, kind):
    if kind == "joint" and x == (4, 4, 4):
        return (100, 101, 199)
    if isinstance(kind, tuple):
        # A sharp partition is indexed by its reversed pair and diagonal subset.
        i, j, k, mask = kind
        words = (
            [control.cycle[i], control.cycle[i][::-1]]
            + [(j, j)] * (mask % 2)
            + [(k, k)] * (mask // 2)
        )
        b = int(colors(x) in words)
        return 400 * b, 400 * (1 - b)
    report = control.sym_bit if kind in ("bit", "adverse") else control.noisy
    j = control.WORDS.index(colors(x))
    return tuple(100 * row[j] for row in report)


def allowed(word, cut):
    return len(word) == len(cut) and all(
        (x in side) != (y in side) for (x, y), side in zip(word, cut)
    )


def lift(r, n):
    return tuple(NAMES[c] for c in r) + (NAMES[0],) * (n - 2)


def reply(word, a, s, kind):
    """No access to the actual orientation or loss in this function."""
    if not a:
        return [(tuple((u,) for u, v in word), 10000)]
    if kind in ("bit", "adverse") or isinstance(kind, tuple):
        i, _, k = kind[:3] if isinstance(kind, tuple) else (0, 1, 2)
        if s:
            r = control.target(a, i)
        elif i not in a:
            r = i, i
        elif kind == "adverse":
            r = a[::-1]
        else:
            r = control.target(a, k)
    else:
        r = control.target(a, s)
    cut = lift(r, len(word))
    if kind == "joint" and not s and word in SELECTED:
        assert cut == OLD
        return [(cut, 9800), (NEW, 200)]
    return [(cut, 10000)]


def pure_rows(p, n, kind):
    law, den = source(p, n)
    likelihood = {x: signal(x, kind) for x in product(range(5), repeat=n)}
    assert all(sum(b) == 400 and min(b) >= 0 for b in likelihood.values())
    rows = defaultdict(dict)
    split = Counter()
    answers = len(next(iter(likelihood.values())))
    for word in product(EDGES, repeat=n):
        m, a = law.get(word, (0, None))
        for s in range(answers):
            replies = reply(word, a, s, kind)
            assert sum(q for _, q in replies) == 10000
            assert all(q > 0 and allowed(word, r) for r, q in replies)
            if not m:
                continue
            for x in product(*word):
                b = likelihood[x][s]
                if not b:
                    continue
                e = tuple(u + v - t for (u, v), t in zip(word, x))
                for r, q in replies:
                    row = rows[s, r, e]
                    assert x not in row
                    row[x] = m * b * q
                    if n == 3 and kind == "full":
                        # An extra answer, paid for by the side known from E.
                        label = 3 if s == 0 and x[2] >= 2 else s
                        assert label == (3 if s == 0 and e[2] < 2 else s)
                        split[label] += row[x]
    den *= 2**n * 400 * 10000
    if n == 3 and kind == "full":
        assert [split[i] * 6 for i in range(4)] == [den, 2 * den, 2 * den, den]
    return rows, den


def entropy(row):
    total = sum(row)
    return sum(m * (lb(total) - lb(m)) for m in row)


def analytic_checks():
    """Direct, two- and three-flag tests on both sides of symmetry."""
    for p, n in product(
        (Q(0), Q(1, 10), Q(3, 10), 1 - P, Q(1, 2), P, Q(7, 10), Q(9, 10), Q(1)), (2, 3)
    ):
        x = D(p.numerator) / p.denominator
        color = control.expected(x) if 0 < p < 1 else D(1) / 4
        extra = D(4) / 3 + (n - 2) * lb(6) / 2
        gap = control.bit_gap(x) if 0 < p < 1 else D(1) / 12
        for kind in ("full", "bit"):
            rows, den = pure_rows(p, n, kind)
            assert sum(sum(row.values()) for row in rows.values()) == den
            y = sum(entropy(row.values()) for row in rows.values()) / den
            assert abs(y - (extra + color - (gap if kind == "bit" else 0))) < D("1e-80")
        if p in (Q(1, 2), P):
            print(f"p={p}, flags={n}, three answers {color + extra:.12f}, bit {y:.12f}")
    # Both reversals at the two remaining indices lose entropy.
    rows, den = pure_rows(Q(1, 2), 3, "adverse")
    y = sum(entropy(row.values()) for row in rows.values()) / den
    assert f"{y:.12f}" == "3.334962500721"
    print(f"Two reversals at symmetry: {y:.12f}")
    for i in range(3):
        j, k = sorted(set(range(3)) - {i})
        for mask in range(4):
            rows, den = pure_rows(P, 3, (i, j, k, mask))
            y = sum(entropy(row.values()) for row in rows.values()) / den
            assert abs(y - control.deterministic() - D(4) / 3 - lb(6) / 2) < D("1e-80")
    print(f"Twelve deterministic ties: {y:.12f}")


def grids(kind):
    rows, den = pure_rows(P, 3, kind)
    rank, flat, branch, value, new = [Counter() for _ in range(5)]
    least = Q(1)
    for (s, r, e), row in rows.items():
        m = sum(row.values())
        rank[len(row)] += m
        if len(set(row.values())) == 1:
            flat[len(row)] += m
        branch[s] += m
        value[s] += entropy(row.values()) / den
        least = min(least, Q(min(row.values()), m))
        if r == NEW:
            new[len(row)] += m
    assert den == 13_824_000_000 and sum(rank.values()) == sum(branch.values()) == den
    assert len(SELECTED) == 15
    assert set(rows[0, OLD, (1, 4, 3)]) == GRID
    assert len(set(rows[0, OLD, (1, 4, 3)].values())) == 1
    for k in rank:
        assert rank[k] % 40000 == flat[k] % 40000 == 0
        rank[k] //= 40000
        flat[k] //= 40000
    sizes = (1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30)
    regular = (
        0,
        0,
        0,
        28800,
        50400,
        0,
        14400,
        21600,
        21600,
        36000,
        21600,
        21600,
        21600,
        43200,
        21600,
        43200,
    )
    changed = (
        24,
        22,
        5,
        28802,
        50377,
        18,
        14420,
        21605,
        21600,
        36000,
        21603,
        21585,
        21600,
        43177,
        21585,
        43177,
    )
    uniform = (
        24,
        22,
        0,
        27200,
        24000,
        7,
        14408,
        0,
        12000,
        14400,
        15,
        8800,
        0,
        0,
        7200,
        0,
    )
    assert set(rank) <= set(sizes) and sum(rank.values()) == 345600
    count = sum(map(len, rows.values()))
    y = sum(value.values())
    if kind == "joint":
        assert (
            tuple(rank[k] for k in sizes) == changed
            and tuple(flat[k] for k in sizes) == uniform
        )
        assert (count, len(rows), least) == (4410, 452, Q(49, 2995))
        assert tuple(branch[i] for i in range(3)) == (
            4608000000,
            4608480000,
            4607520000,
        )
        deleted = rows[0, NEW, LOSS]
        assert set(deleted) == GRID - {DROP} and len(set(deleted.values())) == 1
        assert sum(deleted.values()) == 600000 and sum(new.values()) == 4880000
        assert new == {
            1: 960000,
            2: 880000,
            3: 200000,
            4: 720000,
            7: 720000,
            8: 800000,
            15: 600000,
        }
        assert f"{y:.14f}" == "3.50924433866056"
        print("All ranks on the new reply:", sorted(new.items()))
    else:
        assert (count, len(rows), least) == (4320, 420, Q(1, 60))
        assert tuple(rank[k] for k in sizes) == regular and (flat[15], flat[16]) == (
            12000,
            9600,
        )
    print(kind, "histories", count, "pure labels", len(rows), "minimum", least)
    print("Rank units", sorted(rank.items()), "flat only", sorted(flat.items()))
    print("Answers", [(s, m, f"{value[s]:.12f}") for s, m in sorted(branch.items())])
    print(
        f"Per triple {y:.14f}, per flag {y / 3:.12f}, direct {2 * y / 15:.12f}, split {lb(3) / 8 + y / 12:.12f}"
    )
    return y


def guarantees():
    full, joint = grids("full"), grids("joint")
    bit = full - control.bit_gap(D(2) / 3)
    assert full > joint > bit
    eps = D(1) / 10**5
    lower = (1 - eps) ** 3 * joint
    upper = (1 - eps) * bit + 6 * eps - eps * lb(eps) - (1 - eps) * lb(1 - eps)
    assert (
        lower > D("3.50913906")
        and upper < D("3.50334811")
        and lower - upper > D(".0057")
    )
    print(f"Full support lower {lower:.12f}, binary upper {upper:.12f}")
    n = 2 * 10**10
    assert joint > D("3.50924433")
    exponent = 2 * n * (D("3.50924433") - D("3.509") - D(1) / n) ** 2 / 36
    assert exponent > 64
    print(f"Bounded-sum exponent {exponent:.8f}")


def profile(blocks, early):
    """Reconstruct positive reply proposals on the actual named words."""
    law, den = source(P, 3)
    den *= 8 * 4 * control.M
    histories = labels = 0
    profiles = []
    ranks = Counter()
    for block in blocks:
        q = control.certify(blocks if early else (block,))[2]
        rows = defaultdict(dict)
        for word, (m, a) in law.items():
            for x in product(*word):
                j = control.WORDS.index(colors(x))
                code = tuple(v[j] for v in block)
                if not sum(code):
                    continue
                e = tuple(u + v - t for (u, v), t in zip(word, x))
                for k, r in enumerate(control.valid[a]):
                    cut = lift(r, 3)
                    assert allowed(word, cut)
                    t = q[4 * control.OMISSIONS.index(a) + k] * m * sum(code)
                    assert t > 0 and x not in rows[cut, e]
                    rows[cut, e][x] = t, code
        count = 0
        value = D(0)
        for terms in rows.values():
            joined = Counter()
            for w, code in terms.values():
                joined[code] += w
            total = sum(joined.values())
            count += total
            value += entropy([w for w, _ in terms.values()])
            codes, masses = tuple(joined), tuple(joined.values())
            rays = {tuple(Q(x, sum(c)) for x in c) for c in codes}
            state_rank = len(rays)
            if state_rank > 1:
                if all(v in (0, 4) for c in codes for v in c):
                    value -= entropy(masses)
                else:
                    if len(block) == 2:
                        state_rank = 2
                    if len(block) == 3 and len(codes) == 3:
                        assert control.gram(codes, True)[1] > 0
                    adj = control.corrections(codes, masses, True)
                    value += sum(w * g for w, g in zip(masses, adj))
            ranks[len(terms), state_rank] += total
            labels += 1
            histories += len(terms)
        profiles.append((count, value / den))
    assert sum(ranks.values()) == sum(k for k, _ in profiles) == den
    y = sum(v for _, v in profiles)
    assert abs(y - control.timing(blocks, early)[0] - D(4) / 3 - lb(6) / 2) < D("1e-14")
    print(
        "early" if early else "late",
        "histories",
        histories,
        "rows",
        labels,
        "answer (mass,ebits)",
        [(f"{D(t) / den:.9f}", f"{v:.9f}") for t, v in profiles],
    )
    print(
        "Support and state rank by mass",
        [(key, f"{D(v) / den:.10g}") for key, v in sorted(ranks.items())],
    )
    return y


if __name__ == "__main__":
    analytic_checks()
    guarantees()
    for name, blocks, targets in control.comparisons():
        print(name)
        for early, value in zip((True, False), targets):
            assert f"{profile(blocks, early):.8f}" == value
