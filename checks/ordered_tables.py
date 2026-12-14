"""Whole physical histories on three flags. Python 3.10+, with assertions."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, fsum, log2, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled")

SITES = range(5)
EDGES = tuple(combinations(SITES, 2))
WORDS = tuple(product(EDGES, repeat=3))
HIGH = (0, 1)
LOW = (2, 3, 4)
PAIRS_L = tuple(combinations(LOW, 2))
UNIT = 24_000
MOD = (
    ((1000,), (208, 792), (71, 417, 512), (45, 302, 589, 64)),
    ((1000,), (1000, 0), (554, 0, 446), (120, 0, 423, 457)),
    ((1000,), (1000, 0), (1000, 0, 0), (308, 0, 0, 692)),
)


def role(a, high=HIGH):
    return sum(x in high for x in a)


def triple(a):
    return sorted(map(role, a)) == [0, 1, 2]


def prior(a, kind, noise=0):
    if kind == "mod":
        return prod((1, 2, 0)[role(u)] for u in a)
    if not noise:
        return int(triple(a))
    return (noise - 1) * 1000 * triple(a) + 108  # noise is inverse contamination


def prepare():
    # Check the orbit of the 108-word filter for every input using
    # its local incidence counts. The modular preparation is a product.
    for a in EDGES:
        counts = Counter(role(a, h) for h in EDGES)
        assert counts == {2: 1, 1: 6, 0: 3}
        assert sum(counts[t] * (1, 2, 0)[t] for t in counts) == 15
    assert 6 * 1 * 6 * 3 == sum(map(triple, WORDS)) == 108
    assert len(list(permutations((0, 1, 2)))) == 6
    assert sum(prior(a, "mod") for a in WORDS) == 15**3


def report(x, name):
    bits = tuple(u in HIGH for u in x)
    majority = int(sum(bits) >= 2)
    if name == "mod":
        return {s: 17 if sum(bits) % 3 == s else 4 for s in range(3)}
    label = {"omit": 0, "majority": majority, "extra": (majority, bits[0] == bits[1]),
             "fine": bits, "equal": int(bits[0] == bits[1])}[name]
    return {label: 1}


def opposite(a, y):
    return tuple(i + j - x for (i, j), x in zip(a, y))


def separates(edge, cut):
    return (edge[0] in cut) != (edge[1] in cut)


def singletons(u):
    return tuple((v,) for v in u)


def majority_choices(a, name, s, rule):
    menus = [singletons(u) for u in a]
    if triple(a):
        m = next(i for i, u in enumerate(a) if role(u) == 1)
        # Equality alone warrants the later rule only when the two
        # types differ and the last pair is pure.
        if rule == "early" or (name == "equal" and (m == 2 or s)):
            menus[m] = (HIGH,)
        else:
            if name == "equal":
                decision = (role(a[2]) == 0) == bool(s)
            elif name == "extra":
                decision = s[0]
            elif name == "fine":
                decision = int(sum(s) >= 2)
            else:
                decision = s
            menus[m] = ((a[m][int(bool(decision) != (rule == "reverse"))],),)
    for r in product(*menus):
        yield r, UNIT // prod(map(len, menus))


def modular_choices(a, s, rule):
    if HIGH in a:
        yield tuple((u[0],) for u in a), UNIT
        return
    mixed = [i for i, u in enumerate(a) if role(u)]
    t = len(mixed)
    for j in range(t + 1):
        for chosen in combinations(mixed, j):
            options = [(HIGH,) if i in chosen else
                       tuple(c for c in PAIRS_L if separates(u, c))
                       for i, u in enumerate(a)]
            den = prod(map(len, options))
            if rule == "omit":
                p = Q(1, 2**t * den)
            else:
                row = MOD[(s + int(rule)) % 3][t]
                p = Q(row[j], 1000 * comb(t, j) * den)
            if p:
                assert UNIT % p.denominator == 0
                for r in product(*options):
                    yield r, int(p * UNIT)


@lru_cache(maxsize=None)
def log_bounds(n, d):
    """Enclose log2(n/d), n >= d, by integer squaring rounded both ways."""
    assert n >= d > 0
    k = n.bit_length() - d.bit_length()
    if (d << k) > n:
        k -= 1
    d <<= k
    assert d <= n < 2 * d
    scale = 1 << 144

    def side(up):
        def divide(a, b):
            return -(-a // b) if up else a // b

        v, bits = divide(n * scale, d), k
        for _ in range(64):
            w = divide(v * v, scale)
            carry = (w >= 2 * scale)
            v = divide(w, 1 + carry)
            bits = 2 * bits + carry
            assert scale <= v <= 2 * scale
        return bits + int(up and v > scale)

    lo, hi = side(False), side(True)
    assert 0 <= hi - lo <= 2
    return lo, hi


def entropy(counts, mass):
    assert abs(fsum(counts.values()) / mass - 1) < 2e-12
    return fsum((v / mass) * log2(mass / v) for v in counts.values() if v)


def check(name, rule, kind, noise=0, full=False):
    table = {x: report(x, name) for x in product(SITES, repeat=3)}
    messages = sorted(set().union(*(r.keys() for r in table.values())))
    bden = 25 if name == "mod" else 1
    assert all(sum(r.values()) == bden and min(r.values()) > 0 for r in table.values())
    a_count, x_count, x_s, a_s, s_count, es, ars = (Counter() for _ in range(7))
    rs, trs, xrs, axs = (Counter() for _ in range(4))
    rows = defaultdict(list)
    for a in WORDS:
        pa = prior(a, kind, noise)
        # Check every column, even on inaccessible preparation and report pairs.
        for s in messages:
            options = list(modular_choices(a, s, rule) if kind == "mod" else
                           majority_choices(a, name, s, rule))
            assert all(all(map(separates, a, r)) and z > 0 for r, z in options)
            assert sum(z for r, z in options) == UNIT
            assert len({r for r, z in options}) == len(options)
            if name == "equal" and triple(a):
                mixed = next(i for i, u in enumerate(a) if role(u) == 1)
                if s or mixed == 2:
                    assert all(r[mixed] == HIGH for r, _ in options)
                else:
                    assert all(r[mixed] == (a[mixed][int(a[2] == HIGH)],)
                               for r, _ in options)
            if not pa:
                continue
            for x in product(*a):
                b = table[x].get(s, 0)
                if not b:
                    continue
                e = opposite(a, x)
                mass = pa * b * UNIT
                a_count[a] += mass
                x_count[x] += mass
                x_s[x, s] += mass
                a_s[a, s] += mass
                axs[a, x, s] += mass
                s_count[s] += mass
                es[e, s] += mass
                for r, z in options:
                    w = pa * b * z
                    rows[e, s, r].append((a, x, w))
                    if full:
                        side = tuple(int(y in c) for y, c in zip(x, r))
                        assert all((v in c) != t for v, c, t in zip(e, r, side))
                        trs[side, r, s] += w
                        xrs[x, r, s] += w
                        rs[r, s] += w
                        ars[a, r, s] += w
    total = sum(a_count.values())
    assert total == (15**3 if kind == "mod" else (108_000 * noise if noise else 108)) * 8 * UNIT * bden
    assert all(a_count[a] == prior(a, kind, noise) * 8 * UNIT * bden for a in WORDS)
    ranks, changes, forecasts = Counter(), Counter(), Counter()
    minimum = Q(1)
    raw = low = high = 0
    for (e, s, r), cells in rows.items():
        assert len({a for a, x, w in cells}) == len({x for a, x, w in cells}) == len(cells)
        mass = sum(w for a, x, w in cells)
        ranks[len(cells)] += 1
        raw += mass
        minimum = min(minimum, Q(min(w for a, x, w in cells), mass))
        for a, x, w in cells:
            lower, upper = log_bounds(mass, w)
            low += w * lower
            high += w * upper
            if full:
                for _, y, z in cells:
                    # Conditional independent second survivor in this very row.
                    changes[a, y, s] += w * z / mass
                    forecasts[y, s] += w * z / mass
    assert raw == total
    lo, hi = (Q(z, total << 64) for z in (low, high))
    assert hi - lo < Q(1, 10**17)
    y = float(lo)
    ha, hx, hs, hxs, has, haxs, hes = (entropy(c, total) for c in
                                       (a_count, x_count, s_count, x_s, a_s, axs, es))
    price = hes - hxs  # H(E)=H(X), same conditional noise at given X
    prefix = f"{name} {rule} {kind} {noise}"
    print(prefix, "bits/triple", f"{y:.12f}", "extra info", f"{price:.10f}",
          "rows", sorted(ranks.items()), "min", minimum)
    if full:
        assert max(abs(forecasts[k] - v) for k, v in x_s.items()) / total < 1e-12
        pair_only = Counter()
        for (a, z, s), mass in changes.items():
            pair_only[a, z] += mass
        hw, hws, hrs, htrs, hxrs, hars = (entropy(c, total) for c in
                                          (pair_only, changes, rs, trs, xrs, ars))
        assert abs(haxs - has - (3 + hs - has + ha - (hx + hs - hxs))) < 2e-10
        assert hars >= has - 1e-12
        three = (3 * log2(5) + ha - hw, hw + hxs - hws - hx, hws - haxs - y)
        five = (3 * log2(5) - hx, ha + hs - has, hxs + hrs - hs - hxrs,
                htrs - hrs - haxs + has, hxrs - htrs - y)
        for costs in (three, five):
            assert min(costs) > -2e-10
            assert abs(sum(costs) + y - 3 * log2(2.5)) < 2e-10
            print(" ".join(f"{x:.10f}" for x in costs))
    return lo, hi, price


if __name__ == "__main__":
    prepare()
    base = 0.5 * log2(6)
    for name, rule, diff in (
        ("omit", "early", 0.5), ("majority", "early", 0.5),
        ("majority", "late", 1), ("extra", "late", 2 / 3),
        ("fine", "late", 0.5), ("equal", "late", 2 / 3),
        ("majority", "reverse", None),
    ):
        lo, hi, price = check(name, rule, "three", full=rule != "early")
        if diff is not None:
            assert abs(float(lo) - base - diff) < 1e-12
        else:
            assert rule == "reverse" and lo == hi == Q(1, 2)
        if name == "majority":
            assert abs(price) < 1e-12
        if name in {"extra", "equal"}:
            assert abs(price - 2 / 3) < 1e-12
    _, _, cost = check("majority", "late", "three", 10**6)
    assert 0 < cost < 0.000022
    lo, hi, _ = check("omit", "omit", "mod")
    assert abs(float(lo) - 3 * base) < 1e-12
    for rule, low in enumerate((37405583, 36987818, 36766607)):
        lo, hi, _ = check("mod", rule, "mod", full=not rule)
        assert Q(low, 10**7) < lo <= hi < Q(low + 1, 10**7)
    print("All histories and both deficit decompositions passed.")
