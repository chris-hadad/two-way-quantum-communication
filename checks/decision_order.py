"""Enumerate physical pairs, endpoint orientations and cuts with integer masses.

Run python3 -BS checks/decision_order.py from the repository root.
This program needs only the standard library.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import floor, log, sqrt
from operator import itemgetter

if not __debug__:
    raise SystemExit("Enable assertions.")


TOL = 5e-11
SITES = range(1, 6)
ORDERS = tuple(permutations(range(3)))


def table(rows, keys):
    """Return entropy and conditional information from fresh projected counts."""
    keys = keys.split()
    total = sum(row[0] for row in rows)

    @lru_cache(None)
    def entropy(fields):
        if not fields:
            return 0.0
        select = itemgetter(*(1 + keys.index(key) for key in sorted(fields)))
        counts = Counter()
        for row in rows:
            counts[select(row)] += row[0]
        return sum((w / total) * log(total / w) for w in counts.values())

    def h(a, c=""):
        conditions = frozenset(c.split())
        return entropy(conditions.union(a.split())) - entropy(conditions)

    def info(a, b, c=""):
        return h(a, c) - h(a, c + " " + b)

    return h, info


def orient(a):
    """All fair independent physical endpoint choices with equal mass."""
    for x in product(*(product(*group) for group in a)):
        e = tuple(
            tuple(u + v - t for (u, v), t in zip(edges, chosen))
            for edges, chosen in zip(a, x)
        )
        yield x, e


def crossing(a, word):
    return len(a) == len(word) and all(
        len(edges) == len(cuts)
        and all((u in side) != (v in side) for (u, v), side in zip(edges, cuts))
        for edges, cuts in zip(a, word)
    )


def report(edges, bit):
    # All edges here join {1,2} to {3,4,5}. Only one side is stored.
    return tuple((u,) if bit else (1, 2) for u, v in edges)


def saturated_rows():
    edges = tuple(product((1, 2), (3, 4, 5)))
    word = (((1, 2),),) * 2
    for a0, a1 in product(edges, repeat=2):
        a = ((a0,), (a1,))
        assert crossing(a, word)
        for x, e in orient(a):
            yield 1, a, x, e, 0, word, word


def ordered_rows(mixture):
    # Each list element is a group of pairs with its relative probability.
    # The two middle axes are correlated. All unlisted possibilities have mass zero.
    laws = (
        (
            (((1, 3),), 1),
            (((1, 4),), 2),
            (((1, 5),), 3),
            (((2, 3),), 1),
            (((2, 4),), 1),
        ),
        (
            (((1, 3), (2, 4)), 1),
            (((1, 4), (2, 4)), 3),
            (((2, 3), (1, 5)), 2),
            (((2, 4), (1, 5)), 1),
            (((2, 5), (2, 3)), 1),
        ),
        ((((1, 3),), 1), (((2, 4),), 3), (((2, 5),), 1), (((1, 5),), 1)),
    )
    for (a0, w0), (a1, w1), (a2, w2) in product(*laws):
        a = (a0, a1, a2)
        for x, e in orient(a):
            t = x[0][0] + x[1][0] + 2 * x[1][1] + x[2][0]
            # Bob uses a noisy sum. Some conditional message cells have zero mass.
            for offset, ws in ((0, 3), (1, 1)):
                s = (t + offset) % 6
                order = ORDERS[s]
                for seed, (event, we) in product((0, 1), mixture):
                    r, q = [None] * 3, [None] * 3
                    state = seed
                    for pos, i in enumerate(order):
                        # Both reports have a shared random bit. Only the real
                        # kernel may read later pairs. Only the ideal may read X.
                        bit = (state + s + pos) % 2
                        later = order[(pos + 1) % 3]
                        real_flip = event == 2 and a[later][0][1] == 5
                        ideal_flip = event == 3 or (
                            event == 1 and (x[i][0] + x[later][0]) % 3 == 0
                        )
                        r[i] = report(a[i], bit ^ real_flip)
                        q[i] = report(a[i], bit ^ ideal_flip)
                        state += a[i][0][1]
                    assert crossing(a, r) and crossing(a, q)
                    yield w0 * w1 * w2 * ws * we, a, x, e, s, tuple(r), tuple(q)


def adverse_rows():
    edges = tuple(combinations(SITES, 2))
    for a0, a1 in product(edges, repeat=2):
        a = ((a0,), (a1,))
        word = []
        for current, other in ((a0, a1), (a1, a0)):
            side = (current[0],)
            if other[1] - other[0] in (1, 4):
                side += (min(set(SITES) - set(current)),)
            word.append((tuple(sorted(side)),))
        assert crossing(a, word)
        for x, e in orient(a):
            yield 1, a, x, e, 0, tuple(word), tuple(word)


def local_rows(rows, orders, i):
    for w, a, x, e, s, r, q in rows:
        order = orders[s]
        pos = order.index(i)
        past, future = order[:pos], order[pos + 1 :]
        u = tuple(a[j] for j in past)
        v = (s, tuple((e[j], q[j]) for j in past), tuple(a[j] for j in future))
        yield (
            w,
            a[i],
            x[i],
            e[i],
            q[i],
            u,
            v,
            s,
            a,
            tuple(x[j] for j in past),
            tuple(q[j] for j in past),
            q,
        )


def interpolation(t):
    n = floor(t)
    return (1 - (t - n)) * log(n) + (t - n) * log(n + 1)


def binary(p):
    return sum(-x * log(x) for x in (p, 1 - p) if x)


def check(rows, orders, adverse=False, saturated=False):
    sizes = tuple(map(len, rows[0][1]))
    n, k = len(sizes), max(sizes)
    total = sum(row[0] for row in rows)
    assert set(row[4] for row in rows) == set(range(len(orders)))
    errors = [
        sum(w for w, a, x, e, s, r, q in rows if r[i] != q[i]) / total for i in range(n)
    ]
    eps = sum(errors) / n
    b = binary(eps) + eps * k * log(15)
    h, info = table(rows, "A X E S R Q")
    actual, ideal = h("X", "E S R"), h("X", "E S Q")
    d, leakage = h("Q", "R"), info("X", "Q", "A S")
    assert abs(h("X", "A") - sum(sizes) * log(2)) < TOL
    assert abs(info("S", "A", "X")) < TOL
    assert abs(info("X", "R", "A S")) < TOL
    assert actual <= ideal + d + TOL
    assert leakage <= d + TOL and d <= n * b + TOL
    score = charge = chain = base = 0
    print(
        f"  rows={len(rows)}, errors={tuple(round(x, 9) for x in errors)}, epsilon={eps:.9f}"
    )
    print("  label  I(A;V|X)    I(X;S|A)    local H     correction  leakage     D")
    for i, ki in enumerate(sizes):
        local = list(local_rows(rows, orders, i))
        g, j = table(local, "a x e q u v s A xp qp Q")
        markov = j("a", "v", "x")
        bias = j("x", "s", "a")
        if adverse:
            expected = log(2) if i == orders[0][-1] else 0
            assert abs(markov - expected) < TOL
        else:
            assert abs(markov) < TOL
            if not saturated:
                assert bias > TOL
        lh = g("x", "e q v")
        cost = j("u", "x q", "a v")
        leak = j("x", "q", "a u v")
        assert abs(leak - j("x", "q", "A s xp qp")) < TOL
        assert leak > -TOL
        term = lh - cost
        assert abs(term - (g("a", "v") - g("e q", "v") + g("x q", "A s xp qp"))) < TOL
        limit = interpolation(2.5**ki)
        if not adverse:
            assert term <= limit + sqrt(2 ** (ki + 1) * max(0, leak)) + TOL
        score += term
        charge += leak
        chain += j("x", "Q", "A s xp")
        base += limit
        values = (markov, bias, lh, cost, leak, term)
        print(
            f"  {i:>3}    "
            + "  ".join(f"{0 if abs(x) < TOL else x:.9f}" for x in values)
        )
    assert abs(ideal - score) < TOL and abs(chain - leakage) < TOL
    assert charge <= leakage + TOL
    if 0 < eps < 1:
        assert charge > TOL and leakage > charge + TOL
    if saturated:
        assert abs(actual - log(6)) < TOL and abs(actual - base) < TOL
    print(f"  actual={actual:.9f}, ideal={ideal:.9f}, sum D={score:.9f}")
    print(
        f"  sum lambda={max(0, charge):.9f}, joint leakage={max(0, leakage):.9f}, "
        f"H(Q|R)={d:.9f}, N b={n * b:.9f}"
    )
    if not adverse:
        upper = base + n * (b + sqrt(2 ** (k + 1) * b))
        assert actual <= upper + TOL
        print(f"  baseline={base:.9f}, claimed bound={upper:.9f}")


if __name__ == "__main__":
    print("Saturating fixed-order control")
    check(list(saturated_rows()), [(0, 1)], saturated=True)
    for name, mix in (
        ("Matched", ((0, 1),)),
        ("Rare discrepancies", ((0, 1022), (1, 1), (2, 1))),
        ("All reports different", ((3, 1),)),
    ):
        print(name, "with all six message-dependent orders")
        check(list(ordered_rows(mix)), ORDERS)
    for order in permutations(range(2)):
        print("Adverse comparison in fixed order", order)
        check(list(adverse_rows()), [order], adverse=True)
    print("PASS")
