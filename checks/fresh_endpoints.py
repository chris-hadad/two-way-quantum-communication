"""Small original-law fixtures. Masses are exact. Entropy checks use floats."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import log, fsum


def make_fixture(name):
    labels = range(5)
    pairs = list(combinations(labels, 2))
    sides = list(map(frozenset, pairs))
    even = frozenset((0, 2))
    n = 2
    words = list(product(pairs, repeat=n))
    if name == "sharp":
        words = [a for a in words if all(len(even.intersection(t)) == 1 for t in a)]
    if name == "point":
        words = [((0, 4), (1, 3))]
    prior = [1 if name != "noisy" else 1 + (j * j + j) % 13 for j in range(len(words))]
    total = sum(prior)
    source = []
    posterior = defaultdict(lambda: defaultdict(F))
    for a, weight in zip(words, prior):
        for orient in product(range(2), repeat=n):
            x = tuple(pair[b] for pair, b in zip(a, orient))
            e = tuple(pair[1 - b] for pair, b in zip(a, orient))
            parity = sum(x) % 2
            channel = [(parity, F(1))]
            if name == "sharp":
                channel = [(tuple(int(j in even) for j in x), F(1))]
            if name == "noisy":
                channel = [(parity, F(2, 3)), (1 - parity, F(1, 3))]
            if name == "bin":
                channel = [((3 * x[0] + 2 * x[1] + x[0] * x[1]) % 5, F(1))]
            for s, ps in channel:
                valid = [[c for c in sides if len(c.intersection(t)) == 1] for t in a]
                if name == "sharp":
                    messages = [((even, even), F(1))]
                else:
                    r1 = tuple(v[s % len(v)] for v in valid)
                    r2 = tuple(v[(s + 3) % len(v)] for v in valid)
                    messages = [(r1, F(1, 4)), (r2, F(3, 4))]
                for r, pr in messages:
                    z = tuple(int(xi in c) for xi, c in zip(x, r))
                    assert z == tuple(int(ei not in c) for ei, c in zip(e, r))
                    mass = F(weight, total * 2**n) * ps * pr
                    source.append((a, x, e, s, r, z, mass))
                    posterior[e, s, r][x] += mass
    joint = []
    for a, x, e, s, r, z, mass in source:
        post = posterior[e, s, r]
        normalizer = sum(post.values())
        for w, weight in post.items():
            assert z == tuple(int(wi in c) for wi, c in zip(w, r))
            for f in product(*a):
                row = dict(A=a, X=x, E=e, S=s, R=r, Z=z, W=w, F=f)
                for i in range(n):
                    row[f"O{i}"] = (s, w[:i], f[i + 1 :])
                    for name0 in ("F", "X", "W", "Z"):
                        row[f"{name0}{i}"] = row[name0][i]
                joint.append((row, mass * weight / (normalizer * 2**n)))
    assert sum(p for _, p in joint) == 1
    return n, joint


def check(name):
    n, joint = make_fixture(name)
    cache = {}

    def masses(names):
        table = defaultdict(F)
        for row, p in joint:
            table[tuple(row[k] for k in names)] += p
        return table

    def H(names):
        key = tuple(sorted(set(names)))
        if key not in cache:
            cache[key] = -fsum(float(p) * log(float(p)) for p in masses(key).values())
        return cache[key]

    def hc(a, b):
        return H(a + b) - H(b)

    def mi(a, b, c=()):
        return hc(a, c) - hc(a, b + c)

    def eq(a, b):
        assert abs(a - b) < 1e-11, (a, b)

    Y = hc(("X",), ("E", "S", "R"))
    T = hc(("X",), ("A", "S"))
    delta = n * log(2.5) - Y
    price = (
        n * log(5)
        - H(("X",))
        + mi(("A",), ("S",))
        + mi(("X",), ("R",), ("S",))
        + mi(("Z",), ("A",), ("S", "R"))
        + mi(("X",), ("E",), ("Z", "S", "R"))
    )
    eq(delta, price)
    eq(Y, hc(("W",), ("E", "S", "R", "A", "F")))
    dp = d = h = hq = 0.0
    for i in range(n):
        o = (f"O{i}",)
        dp += log(5) - hc((f"F{i}",), o)
        d += mi((f"W{i}",), ("A", "R"), o)
        h += hc((f"Z{i}",), ("A", "R") + o)
        hq += hc((f"W{i}",), o)
    eq(dp + d, n * log(5) - hc(("F",), ("S",)) + mi(("W",), ("A", "R"), ("S",)))
    eq(mi(("W",), ("E",), ("A", "R", "S", "Z")), 0)
    eq(delta, dp + d + mi(("A",), ("S",), ("F",)))
    eq(hq - d, Y + T)
    assert dp + d <= delta + 1e-11 and h <= T + 1e-11 and Y <= hq - d - h + 1e-11
    assert Y < 0.7276 * n + 2.9 * T + 41.9 * delta
    if name == "sharp":
        eq(T, 0)
        eq(Y, 0.5 * n * log(6))
    left, right = masses(("S", "W0", "X1")), masses(("S", "W0", "W1"))
    tv = sum(abs(left[key] - right[key]) for key in set(left) | set(right)) / 2
    if name == "parity":
        assert tv > 0
    print(
        f"{name:7} atoms={len(joint):5d} Y/n={Y / n:.8f} T/n={T / n:.8f} "
        f"delta/n={delta / n:.8f} (dp+d)/n={(dp + d) / n:.8f} TV={tv}"
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for fixture in ("sharp", "point", "parity", "bin", "noisy"):
        check(fixture)
