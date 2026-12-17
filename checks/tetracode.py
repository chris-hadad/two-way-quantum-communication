"""Exact weights on the four actual pair registers. Run python3 -BS tetracode.py [--full]."""

from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, prod
from sys import argv

if not __debug__:
    raise RuntimeError("Enable assertions")
getcontext().prec = 80
AXES, C = tuple(range(4)), range(3)
words = tuple(product(C, repeat=4))
code = tuple((p, q, (p + q) % 3, (p - q) % 3) for p, q in product(C, repeat=2))
sizes = ((3, 1, 1), (3, 1, 1), (2, 2, 1), (1, 2, 2))
classes = tuple(tuple(c for c, k in enumerate(row) for _ in range(k)) for row in sizes)
names = tuple(
    tuple(tuple(i for i, z in enumerate(row) if z == c) for c in C) for row in classes
)
zero, reverse = (0, 0, 0, 0), (2, 2, 1, 0)
changed = ((0, 3), (0, 3), (0, 4), (1, 3))
precision = 10**18
root = 103371940734024214
unit = 18 * precision
half = unit // 2
den = 9 * 16 * 144 * 16 * unit
if __name__ == "__main__" and argv[1:] not in ([], ["--full"]):
    raise SystemExit("Run python3 -BS tetracode.py [--full]")
full = "--full" in argv


@lru_cache(None)
def lg(x):
    return D(x).ln() / D(2).ln()


def entropy(p):
    return -sum(x * lg(x) for x in p if x)


def slope(x, y):
    delta = (x * x + y * y).sqrt()
    high, low = (x + y + delta) / 2, (x + y - delta) / 2
    return ((1 + x / delta) * lg(high) + (1 - x / delta) * lg(low)) / 2 - lg(x)


lower, upper = D(root) / precision, D(root + 1) / precision
assert slope(lower, D(".5")) > 1 + D("1e-19")
assert slope(upper, D(".5")) < 1 - D("1e-19")
gamma = slope(D(".5"), lower)
assert 0 < slope(D(".5"), upper) - gamma < D("1e-18")
offset = (4 + 2 * lg(3)) / 3


def colors(x):
    return tuple(classes[i][t] for i, t in enumerate(x))


def disjoint(a, b):
    return all(x != y for x, y in zip(a, b))


def third(a, b):
    return tuple((-x - y) % 3 for x, y in zip(a, b))


def cut(a, b, j, shift=1):
    r = list(third(a, b))
    r[j] = (a[j] + shift) % 3
    return tuple(r)


meet = {u: tuple(a for a in code if disjoint(a, u)) for u in words}
decoder = {}
directions = {
    (a, j): tuple(b for b in code if b != a and a[j] == b[j])
    for a in code
    for j in AXES
}


def verify_code():
    assert all(sum(x == y for x, y in zip(a, b)) == 1 for a, b in combinations(code, 2))
    for u in words:
        if u in code:
            assert not meet[u]
            continue
        assert len(meet[u]) == 2
        (b,) = [a for a in code if sum(x != y for x, y in zip(a, u)) == 1]
        (j,) = [i for i in AXES if u[i] != b[i]]
        decoder[u] = j, b
    assert len(decoder) == 72
    for a in code:
        feasible = [r for r in words if disjoint(r, a)]
        assert len(feasible) == 16
        assert {
            cut(a, b, j, t) for j in AXES for b in directions[a, j] for t in (1, 2)
        } == set(feasible)
        for r in feasible:
            (b,) = [b for b in meet[r] if b != a]
            assert sum(disjoint(v, a) and disjoint(v, b) for v in words) == 2
    split_failures = Counter()
    syndrome = {}
    for v, (j, c) in decoder.items():
        a, b = meet[v]
        u, w = third(v, a), third(v, b)
        assert decoder[u] == (j, b) and decoder[w] == (j, a)
        assert c == third(a, b) and a[j] == b[j]
        assert u[j] == w[j] and all(u[i] != w[i] for i in AXES if i != j)
        for word in (v, u, w):
            yes = [
                k
                for k in AXES
                if any(word[:k] + word[k + 1 :] == z[:k] + z[k + 1 :] for z in code)
            ]
            assert yes == [j]
            p, q, m, n = word
            label = ((m - p - q) % 3, (n - p + q) % 3)
            assert syndrome.setdefault(label, j) == j
            if word == v:
                negative = tuple(-x % 3 for x in label)
            else:
                assert label == negative
        # A path rectangle distinguishing no member of this pair
        # would also include either cross. Both have the wrong answer.
        for mask in range(1, 15):
            mixed = tuple(
                x if mask >> k & 1 else y for k, (x, y) in enumerate(zip(u, w))
            )
            if mask in (1 << j, 15 ^ (1 << j)):
                assert mixed in (u, w)
            else:
                assert decoder[mixed][0] != j
                split_failures[mask] += 1
    assert Counter(split_failures.values()) == {54: 8, 72: 6}
    assert Counter(syndrome.values()) == {j: 2 for j in AXES}
    for i, j, color in product(AXES, AXES, C):
        assert sum(u[i] != color and k == j for u, (k, _) in decoder.items()) == 12


def layouts():
    choices = set(permutations((3, 1, 1))) | set(permutations((2, 2, 1)))
    pairs = [tuple(third(v, a) for a in meet[v]) for v in decoder]
    best = (0, 0, 0)
    for size in product(choices, repeat=4):
        volume = {u: prod(size[i][u[i]] for i in AXES) for u in decoder}
        ranks = Counter(volume[u] + volume[w] for u, w in pairs)
        best = max(best, (ranks[40], ranks[39], sum(max(z) == 2 for z in size)))
        if size == sizes:
            assert ranks[39] == ranks[40] == 2
        if all(max(z) == 2 for z in size):
            assert max(ranks) <= 32
    assert best == (2, 2, 2)


def orientations():
    hist = []
    for a in code:
        local = []
        for i, omit in enumerate(a):
            b, c = [t for t in C if t != omit]
            local.append(tuple(product(names[i][b], names[i][c])))
        n = prod(map(len, local))
        assert 144 % n == 0
        for pair in product(*local):
            for coins in product(range(2), repeat=4):
                x = tuple(edge[t] for edge, t in zip(pair, coins))
                e = tuple(edge[1 - t] for edge, t in zip(pair, coins))
                u, v = colors(x), colors(e)
                j, b = decoder[u]
                assert a in meet[v] and a != b and decoder[v][0] == j
                hist.append((a, pair, x, e, u, j, b, 144 // n))
    assert len(hist) == 368 * 16 and sum(row[-1] for row in hist) == 9 * 16 * 144
    return hist


def likelihood(case, j, b):
    out = [0] * 4
    if case == "positive":
        out = [1] * 4
        out[j] += 12
    elif case in ("sharp", "noisy") and j < 2 and b[2] == 0:
        out[j] = 0 if case == "sharp" else 8
        out[1 - j] = 16 - out[j]
    else:
        out[j] = 16
    assert sum(out) == 16 and min(out) >= 0
    return tuple(out)


@lru_cache(None)
def reply(case, group, mode, early, a, edit):
    if early or mode == "tree":
        j = 0 if mode == "tree" else 2
    else:
        j = next((s for s in group if s >= 2), group[0])
    neighbors = directions[a, j]
    assert len(neighbors) == 2
    chance = half
    if j < 2 and a[2] != 0 and mode != "tree":
        if group == (0, 1) and mode == "erase":
            chance = {
                "canonical": half,
                "sharp": 0,
                "noisy": root * 18,
                "positive": half,
            }[case]
        if len(group) == 1:
            chance = {
                "canonical": half,
                "sharp": 0,
                "noisy": unit // 3,
                "positive": half,
            }[case]
    result = []
    for d in neighbors:
        amount = chance if d[2] == 0 else unit - chance
        r = cut(a, d, j)
        if j == 3 and edit and (a, d) == (zero, reverse):
            result += [(r, unit // 18), (cut(a, d, j, 2), 4 * unit // 9)]
        elif j == 3 and edit == 2 and (a, d) == (reverse, zero):
            result.append((cut(a, d, j, 2), amount))
        elif amount:
            result.append((r, amount))
    assert sum(m for r, m in result) == unit
    assert all(disjoint(r, a) and m > 0 for r, m in result)
    return tuple(result)


def ray_of(weights):
    scale = gcd(*weights)
    return tuple(v // scale for v in weights)


@lru_cache(None)
def spectrum(masses, latent, common):
    total = sum(masses)
    assert sum(latent) == total
    diag = D(total) * lg(total) - sum(D(m) * lg(m) for m in masses)
    if len(latent) == 1:
        return diag
    a, b = latent
    # On every nonconstant pair of rays the squared overlap is 0 or 1/2.
    if not common:
        return diag - (D(total) * lg(total) - D(a) * lg(a) - D(b) * lg(b))
    gap = D(a * a + b * b).sqrt() / total
    return diag - total * entropy(((1 + gap) / 2, (1 - gap) / 2))


def portion(hist, case, group, mode="coherent", early=False, edit=0, report=False):
    rows = defaultdict(dict)
    for a, pair, x, e, u, j, b, mass in hist:
        weights = likelihood(case, j, b)
        kept = tuple(weights[s] for s in group)
        if not sum(kept):
            continue
        ray = (1,)
        if mode == "erase":
            ray = ray_of(kept)
        if mode == "tree":
            ray = tuple(int(u[0] == c) for c in C)
        swap = 2 if edit == 2 and pair == changed else int(bool(edit))
        for r, m in reply(case, group, mode, early, a, swap):
            row = rows[r, e]
            assert x not in row
            row[x] = (mass * m * sum(kept), ray)
    ranks, flat, density = Counter(), Counter(), Counter()
    gain, count, least = D(0), 0, F(1)
    for row in rows.values():
        masses = tuple(sorted(m for m, ray in row.values()))
        count += len(row)
        total = sum(masses)
        least = min(least, F(masses[0], total))
        latent = Counter()
        for m, ray in row.values():
            latent[ray] += m
        common = False
        if len(latent) > 1:
            h, k = latent
            assert all(t in (0, 1) for t in h + k)
            common = any(x * y for x, y in zip(h, k))
            if common:
                assert sorted((sum(h), sum(k))) == [1, 2]
        ranks[len(row)] += total
        if masses[0] == masses[-1]:
            flat[len(row)] += total
        density[len(latent)] += total
        gain += spectrum(masses, tuple(sorted(latent.values())), common)
    if edit and group == (3,):
        for t in range(1, 5):
            row = rows[(1, 1, 2, 1), (3, 3, 4, t)]
            side = (3, 4) if t < 3 else (1, 2)
            grid = set(product(range(3), range(3), range(2), side)) | set(
                product((4,), (4,), (2, 3), side)
            )
            if edit == 2 and t in (1, 3):
                grid.remove((0, 0, 0, 4 - t))
            assert set(row) == grid and {m for m, _ in row.values()} == {den // 20736}
    if report:
        print(
            "group",
            group,
            "mass",
            F(sum(ranks.values()), den),
            "bits",
            pretty(gain / den),
            "histories",
            count,
            "rows",
            len(rows),
            "min",
            least,
        )
    return gain / den, ranks, flat, density, count, len(rows), least


def partitions(items):
    if not items:
        yield ()
        return
    for rest in partitions(items[1:]):
        yield ((items[0],),) + rest
        for i, block in enumerate(rest):
            yield rest[:i] + ((items[0],) + block,) + rest[i + 1 :]


def predict(case, groups, mode, early):
    if early or mode == "tree":
        return offset + D(1) / 8
    result = offset
    for g in groups:
        if case == "positive":
            result += D(12 + len(g)) / 128
        elif max(g) >= 2 or case == "canonical":
            result += D(1) / 8
        elif len(g) == 1:
            result += (D(2) + (lg(4) - lg(3) if case == "noisy" else 0)) / 24
        elif mode == "erase":
            result += (D(2) + (gamma if case == "noisy" else 0)) / 24
        else:
            result += D(1) / 8
    return result


def pretty(n):
    return f"{n:.14f}"


def show_distributions(data):
    for i, label in ((1, "ranks"), (2, "flat diagonal"), (3, "density")):
        counts = sum((d[i] for d in data), Counter())
        print(label, " ".join(f"{r}={F(n, den)}" for r, n in sorted(counts.items())))


def verify(hist):
    menus = list(partitions(AXES))
    assert len(menus) == len(set(menus)) == 15
    for case in ("canonical", "sharp", "noisy", "positive"):
        for mode in ("coherent", "erase"):
            for early in (False, True):
                cache = {}
                for groups in menus:
                    for g in groups:
                        if g not in cache:
                            cache[g] = portion(hist, case, g, mode, early)
                    data = [cache[g] for g in groups]
                    assert sum(sum(d[1].values()) for d in data) == den
                    value = sum(d[0] for d in data)
                    assert abs(value - predict(case, groups, mode, early)) < D("1e-18")
                    if groups == menus[0] and not early:
                        assert value > offset + D(3) / 8
                    if full or groups in (menus[0], ((0, 1), (2,), (3,))) and not early:
                        print(
                            case,
                            mode,
                            "early" if early else "late",
                            groups,
                            pretty(value),
                        )
                        show_distributions(data)
    tree = [portion(hist, "canonical", (j,), "tree") for j in AXES]
    assert abs(sum(d[0] for d in tree) - offset - D(1) / 8) < D("1e-60")
    print("exposed first coordinate and sharp answer", pretty(sum(d[0] for d in tree)))
    show_distributions(tree)
    for stage in (0, 1, 2):
        print("noisy reply stage", stage)
        data = [portion(hist, "noisy", (j,), edit=stage, report=True) for j in AXES]
        assert sum(sum(d[1].values()) for d in data) == den
        assert all(sum(d[1].values()) == den // 4 for d in data)
        value = sum(d[0] for d in data)
        print(
            "total",
            pretty(value),
            "advantage",
            pretty(value - offset - D(3) / 8),
            "histories",
            sum(d[4] for d in data),
            "rows",
            sum(d[5] for d in data),
        )
        show_distributions(data)
        assert (
            pretty(value)
            == ("2.84122812542067", "2.83095802969220", "2.83073798423299")[stage]
        )
        assert (sum(d[4] for d in data), sum(d[5] for d in data)) == (
            (14080, 2064),
            (14112, 2076),
            (14112, 2078),
        )[stage]
        assert min(d[6] for d in data) == F(1, 72)
        ranks = sum((d[1] for d in data), Counter())
        flat = sum((d[2] for d in data), Counter())
        assert max(ranks) == 48
        assert F(flat[39], den) == (0, 0, F(13, 3456))[stage]
        assert F(flat[40], den) == (0, F(5, 648), F(5, 1296))[stage]
        if stage == 0:
            assert F(ranks[39], den) == F(1, 54) and F(ranks[40], den) == F(1, 72)
        if stage == 2:
            assert F(ranks[39], den) == F(77, 3456) and F(ranks[1], den) == F(97, 5184)
        y = value / 4
        print(
            "per flag",
            pretty(y),
            "direct",
            pretty(2 * y / 5),
            "split",
            pretty(lg(3) / 8 + y / 4),
        )
    mix = D("0.0001")
    floor = (1 - mix) ** 3 * value
    ceiling = (1 - mix) * (offset + D(3) / 8) + 8 * mix + entropy((1 - mix, mix))
    assert floor > D("2.82988884") and ceiling < D("2.76697154")
    print(
        "positive input and all kernels",
        pretty(floor),
        "ternary ceiling",
        pretty(ceiling),
    )
    n = 10**8
    assert value > D("2.83073798")
    exponent = 2 * n * ((D("2.83073798") - D("2.81") - D(1) / n) / 9) ** 2
    assert exponent > 1061
    print("excluded mass exponent above", int(exponent))


if __name__ == "__main__":
    verify_code()
    layouts()
    verify(orientations())
