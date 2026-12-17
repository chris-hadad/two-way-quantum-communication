"""A direct comparison of three competing replies, using a common chain budget."""

from fractions import Fraction as F
from functools import cache
from itertools import accumulate, combinations_with_replacement, product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled")

pair = run_path(str(Path(__file__).with_name("competing.py")))
D, ceil, insert, parents = (pair[k] for k in ("D", "ceil", "insert", "parents"))

# Symmetric cutoffs in thousandths for the ten unordered pairs of ranks 14..17.
PROFILE = (20, 35, 50, 0, 50, 54, 30, 36, 22, 20)
FACES = (
    (14, 14, 18), (14, 14, 20), (14, 16, 22), (16, 16, 20),
    (16, 17, 19), (16, 18, 18), (17, 17, 18),
)


def table(low, profile):
    cells = combinations_with_replacement(range(low, low + 4), 2)
    return {(x, y): v * (D // 1000) for (a, b), v in zip(cells, profile, strict=True)
            for x, y in ((a, b), (b, a))}


def rows(n, lam, f, grid):
    h = pair["cap"](f, lam)
    a = lam * F(4, 5)**n
    bounds = []
    for _ in range(n + 1):
        bounds.append(pair["rewards"](a, grid, h) if 2 * a > 1 else [0] * grid)
        a *= F(3, 2)
    return bounds


def pay(sizes, arrays):
    """Concave hulls on each suffix. All predecessor types share one budget."""
    k = sum(sizes)
    G = len(arrays[0])
    if len(arrays) == 1:
        return parents(arrays[0], k)
    hulls = [[G - 1] for _ in sizes]
    full = ceil(sum(a * y[-1] for a, y in zip(sizes, arrays, strict=True)), k)
    result = [full] * G
    # Scores are nondecreasing. After every score reaches its final
    # value the optimal continuation is constant.
    last = G - 1
    while last and all(y[last - 1] == y[-1] for y in arrays):
        last -= 1
    if last < 2:
        return result
    if last != G - 1:
        hulls = [[last] for _ in sizes]
    for j in range(last - 1, 0, -1):
        total = 0
        for a, y, hull in zip(sizes, arrays, hulls, strict=True):
            insert(hull, y, j)
            total += a * y[j]
        budget = G - (j - 1)
        pos = [len(hull) - 1 for hull in hulls]
        while budget:
            slope, length, at = 0, 1, None
            for t, index in enumerate(pos):
                if index:
                    hull, y = hulls[t], arrays[t]
                    p, q = hull[index], hull[index - 1]
                    if (y[q] - y[p]) * length > slope * (q - p):
                        slope, length, at = y[q] - y[p], q - p, t
            if at is None:
                break
            used = min(budget, length * sizes[at])
            total += ceil(used * slope, length)
            budget -= used
            pos[at] -= 1
        result[j - 1] = ceil(total, k)
    return result


def types(n, a, b, c):
    s, odd = divmod(a + b + c, 2)
    counts = (n - s, s - c, s - b, s - a)
    assert not odd and min(counts) >= 0
    return counts


def vertices(n, a, b, c, fees):
    groups = types(n, a, b, c)
    levels = [[] for _ in range(n + 1)]
    amount = mass = 0
    for u in product(*(range(t + 1) for t in groups)):
        k = sum(u)
        v = k + a - 2 * (u[1] + u[2])
        w = k + b - 2 * (u[1] + u[3])
        fee = max(fees.get((x, y), 0) for x, y in ((k, v), (k, w), (v, w)))
        multiplicity = 1
        for p, t in zip(u, groups, strict=True):
            multiplicity *= comb(t, p)
        amount += fee * multiplicity
        mass += multiplicity
        levels[k].append((u, fee))
    assert mass == 2**n
    return levels, amount


def residual(n, ds, rewards, fees):
    levels, amount = vertices(n, *ds, fees)
    first = next(k for k, row in enumerate(rewards) if max(row))
    G = len(rewards[0])
    previous = {}
    scores = {}
    nodes = computed = 0
    for k in range(first, n + 1):
        weight = comb(n, k)
        addition = {}
        current, new, known = {}, {}, {}
        for u, fee in levels[k]:
            nodes += 1
            sizes = {}
            if k > first:
                for i, count in enumerate(u):
                    if count:
                        parent = u[:i] + (count - 1,) + u[i + 1:]
                        label = previous[parent]
                        sizes[label] = sizes.get(label, 0) + count
                assert sum(sizes.values()) == k
            key = tuple(sorted(sizes.items())), fee
            if key not in known:
                computed += 1
                if fee not in addition:
                    addition[fee] = [weight * max(0, x - fee) for x in rewards[k]]
                before = pay(tuple(sizes.values()), [scores[t] for t in sizes]) if sizes else [0] * G
                vector = tuple(accumulate(
                    (x + y for x, y in zip(before, addition[fee], strict=True)), max))
                known[key] = new.setdefault(vector, len(new))
            current[u] = known[key]
        previous, scores = current, {i: y for y, i in new.items()}
    assert len(previous) == len(scores) == 1
    return scores[0][-1], amount, nodes, computed


def compare(n, faces, rewards, fees, goal):
    @cache
    def one(x, y, z):
        return residual(n, (x, y, z), rewards, fees)

    results = {}
    for a, b, c in faces:
        assert a <= b <= c
        ends = [one(a, b, c), one(a, c, b), one(b, c, a)]
        assert len({end[1] for end in ends}) == 1
        total = sum(end[0] for end in ends) + ends[0][1]
        results[a, b, c] = total
        print("Triple", a, b, c, "slack in billionths", (3 * goal - total) * 10**9 // (D * 2**n),
              "nodes", sum(z[2] for z in ends), "computed", sum(z[3] for z in ends), flush=True)
    return results


def direct():
    n, lam, f = 26, F(968, 1000), F(89, 1000)
    goal = (f - F(781 * n, 10**6)) * D * 2**n / 4
    result = compare(n, FACES, rows(n, lam, f, 512), table(14, PROFILE), goal)
    assert max(result.values()) < 3 * goal
    return result


if __name__ == "__main__":
    direct()
