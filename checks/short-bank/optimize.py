"""A weighted tangent and a direct rational lower protocol. Standard library."""

from collections import defaultdict, Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import prod
from pathlib import Path
import json
import sys

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Run with assertions enabled, without arguments")

HERE = Path(__file__).resolve().parent
PIN = "836f277f5cb65fe378c14e65f1d6c797c1e92624ca2ab3e6efed2dbb56a19e67"
NAMES = range(5)
EDGES = tuple(combinations(NAMES, 2))
WORDS = tuple(product(EDGES, repeat=2))
CUTS = tuple(combinations(NAMES, 1)) + EDGES
SIDES = tuple(product(CUTS, repeat=2))
LETTERS = tuple(product(NAMES, repeat=2))
GROUPS = ((0, 1, 2, 2, 2), (0, 0, 1, 1, 1))
UNIT = 10**80
BASE = (0, 1)


def cut_class(axis, cut, loss):
    return tuple(sorted((j, i in cut, i == loss) for i, j in enumerate(GROUPS[axis])))


def key(s, r, e):
    return s, cut_class(0, r[0], e[0]), cut_class(1, r[1], e[1])


def crossed(edge, cut):
    return (edge[0] in cut) != (edge[1] in cut)


LEGAL = {
    a: tuple(r for r in SIDES if all(crossed(e, c) for e, c in zip(a, r)))
    for a in WORDS
}
assert (
    len(LEGAL) == 100
    and len(SIDES) == 225
    and all(len(c) == 64 for c in LEGAL.values())
)
P = {(x, y): 0 if y < 2 else (0, 3, 4, 4, 4)[x] for x, y in LETTERS}
assert Counter(P.values()) == {0: 13, 3: 3, 4: 9}
assert P[1, 3] == 3 and P[3, 1] == 0
assert all(0 <= v <= 4 for v in P.values()) and len(P) == 25


def hist(a, s):
    for i, j in product(range(2), repeat=2):
        x = a[0][i], a[1][j]
        e = a[0][1 - i], a[1][1 - j]
        b = P[x] if s else 4 - P[x]
        yield e, b


def vector(tag, values):
    def unpack(v):
        if v == "0":
            return 0
        n, k = map(int, v.split("."))
        assert n > 0 and 0 <= k <= 99
        return n * 10**k

    vec = list(map(unpack, values["late" if tag == "second" else tag]))
    table = {}
    names = {}
    for s, r, e in product(range(2), SIDES, LETTERS):
        j = names.setdefault(key(s, r, e), len(names))
        table[s, r, e] = vec[j]
    assert len(names) == len(vec) == 750
    return table


def floorroot(n, k):
    """Return floor(n**(1/k)), checking both separating powers."""
    assert n >= 1 and k >= 1
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        t = ((k - 1) * x + n // x ** (k - 1)) // k
        if t >= x:
            assert x**k <= n < (x + 1) ** k
            return x
        x = t


@cache
def geom(factors):
    # Each tuple (u,v,k) contributes (u/v)^k before the final root.
    k = sum(a[2] for a in factors)
    top = prod(u**j for u, _, j in factors)
    bot = prod(v**j for _, v, j in factors)
    n = floorroot(top // bot, k)
    assert n**k * bot <= top < (n + 1) ** k * bot
    return n


def shift(tag, a):
    if tag == "second" and not crossed(a[1], BASE):
        return 101, 100
    if tag in ("on", "off") and not crossed(a[0], BASE):
        return (999999 if tag == "on" else 1000001), 1000000
    return 1, 1


@cache
def odd(x):
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    p = t
    score = 0
    for i in range(1, 64, 2):
        score += 2 * p * UNIT // i
        p *= t * t
    assert 2 * p * 10**31 < 65 * (1 - t * t)
    return F(score, UNIT)


@cache
def loglo(x):
    x = F(x)
    assert x >= 1
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    assert k < 500
    return odd(x) + k * odd(F(2))


def loghi(x):
    return loglo(x) + F(1, 10**27)


def evaluate(tag, values):
    z = vector(tag, values)
    grad = Counter()
    support = set()
    top = bot = atoms = 0
    for a in WORDS:
        terms = []
        for ss in [(0, 1)] if tag == "early" else [(0,), (1,)]:
            live = [(s, e, h) for s in ss for e, h in hist(a, s) if h]
            count = sum(v[2] for v in live)
            if not count:
                continue
            roots = {}
            for r in LEGAL[a]:
                factors = []
                for s, e, h in live:
                    support.add((s, r, e))
                    v = z[s, r, e]
                    assert v > 0
                    factors.append((4 * v, h, h))
                    atoms += 1
                roots[r] = geom(tuple(sorted(factors)))
            u = sum(roots.values())
            terms.append((count, u, roots, live))
        assert sum(t[0] for t in terms) == 16
        low = geom(tuple((u, 1, k) for k, u, _, _ in terms))
        high = 1 + geom(tuple((u + 64, 1, k) for k, u, _, _ in terms))
        p, q = shift(tag, a)
        bot += F(4 * low * p, q)
        top += F(4 * high * p, q)
        for _, v, roots, live in terms:
            for r, w in roots.items():
                for s, e, h in live:
                    j = s, r, e
                    grad[j] += -(-(high * p * h * (w + 1) * UNIT) // (4 * q * z[j] * v))
    assert support == {j for j in z if z[j] > 0} == set(grad)
    assert len(support) == 9640 and atoms == 28672
    total = sum(z.values())
    tangent = F(max(grad.values()), UNIT)
    assert (
        bot <= top <= F(sum(grad[j] * z[j] for j in support), UNIT) <= tangent * total
    )
    assert 1 < bot / total < 6
    interval = loglo(bot / total), loghi(tangent)
    assert interval[1] - interval[0] < F(1, 10**12)
    print(tag, "units 1e-14", interval[0] * 10**14 // 1, -(-interval[1] * 10**14 // 1))
    return interval


def law(edge, late):
    # First edge probabilities. Within each class all edges are equally likely.
    if not late:
        return (
            F((468218116, 531781884)[edge[0]], 3 * 10**9)
            if crossed(edge, BASE)
            else F(0)
        )
    mass = [28346353, 349752567, 379937431, 241963649]
    if edge == BASE:
        return F(mass[0], 10**9)
    return F(mass[min(edge[0] + 1, 3)], 3 * 10**9)


def reply(e, s, late):
    """Single distribution before orientation, including on unused words."""
    i, j = e
    if not late:
        return {BASE if crossed(e, BASE) else (i,): F(1)}
    left = [k for k in (2, 3, 4) if k not in e]
    if s:
        if not i:
            return {(0,): F(1)}
        return {c: F(1, 4) for c in EDGES if 0 not in c and crossed(e, c)}
    if e == BASE:
        return {(0, k): F(1, 3) for k in left}
    if i < 2:
        p = F([349225005, 364238158][i], 10**9)
        q = F([79917996, 40363751][i], 10**9)
        out = {BASE: p}
        if i == 0:
            out.update({(0, k): q / 2 for k in left})
        else:
            out[(0, j)] = q
        out.update({tuple(sorted((j, k))): (1 - p - q) / 2 for k in left})
        return out
    p = F(119965491, 10**9)
    assert len(left) == 1
    return {
        (0, i): p / 2,
        (0, j): p / 2,
        tuple(sorted((i, left[0]))): (1 - p) / 2,
        tuple(sorted((j, left[0]))): (1 - p) / 2,
    }


def paid(late):
    assert sum(law(e, late) for e in EDGES) == 1
    rows = defaultdict(list)
    count = 0
    for a in WORDS:
        m = law(a[0], late) * int(crossed(a[1], BASE)) / 6
        second = BASE if crossed(a[1], BASE) else (a[1][0],)
        for s in range(2):
            q = reply(a[0], s, late)
            assert sum(q.values()) == 1 and min(q.values()) > 0
            for first, w in q.items():
                r = first, second
                assert r in LEGAL[a]
                for e, h in hist(a, s):
                    t = m * w * h / 16
                    if t:
                        rows[s, r, e].append(t)
            count += 4 * len(LEGAL[a])
    assert count == 51200 and sum(sum(z) for z in rows.values()) == 1
    low = sum(t * loglo(sum(z) / t) for z in rows.values() for t in z)
    print(
        "explicit",
        "late" if late else "early",
        "rows",
        len(rows),
        "histories",
        sum(map(len, rows.values())),
        "floor 1e-14",
        low * 10**14 // 1,
    )
    return low


def main():
    raw = HERE / "weights.json"
    if raw.is_symlink() or sha256(raw.read_bytes()).hexdigest() != PIN:
        raise SystemExit("Check the row weights")
    values = json.loads(raw.read_bytes())
    assert set(values) == {"early", "late", "off", "on"}
    v = {tag: evaluate(tag, values) for tag in ("early", "late", "on", "off", "second")}
    for tag in ("early", "late"):
        witness = paid(tag == "late")
        assert 0 <= v[tag][1] - witness < F(1, 10**12)
    lo, hi = v["late"]
    early = v["early"]
    assert (lo - early[1]) > F(14295801913, 10**12)
    assert (hi - early[0]) < F(14295801914, 10**12)
    # Maximize with a signed cost on arbitrary off-crossing mass.
    lower = (lo - v["on"][1]) / loghi(F(1000000, 999999))
    upper = (v["off"][1] - lo) / loglo(F(1000001, 1000000))
    cap = (v["second"][1] - lo) / loglo(F(101, 100))
    assert lower > F(270309, 10**6) and upper < F(270311, 10**6)
    assert 0 <= cap < F(1, 10**11)
    print("off the first cut, ppm", lower * 10**6 // 1, -(-upper * 10**6 // 1))
    print("off the second cut, below 1e-11")
    for d in (F(1, 2000), F(9, 1000)):
        slack = d * loghi(F(16) / d) + (1 - d) * loghi(1 / (1 - d))
        assert hi + slack < loglo(6)
        if d == F(1, 2000):
            assert lo - 2 * slack - early[1] > F(29, 10000)
        print("radius", d, "cost in 1e-9 at most", -(-slack * 10**9 // 1))


if __name__ == "__main__":
    main()
