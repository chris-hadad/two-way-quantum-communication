"""Direct five-site check of the overlapping measurement and its physical witnesses."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from math import fsum, log2, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
DATA = HERE
EDGES = tuple(combinations(range(5), 2))
CUTS = tuple(combinations(range(5), 1)) + EDGES
ELIGIBLE = {
    a: tuple(i for i, c in enumerate(CUTS) if (a[0] in c) != (a[1] in c)) for a in EDGES
}
H = (0, 1)
AXES = (0, 1, 2)
U = 1 << 116


def likelihood(x):
    # Numerator over four for the positive report
    return 2 + (-1) ** sum(j > 1 for j in x) * ((3 not in x) + (4 not in x))


def hl(x):
    return sum((j < 2) << i for i, j in enumerate(x))


def density(name):
    if name == "free":
        table = json.loads((HERE / "one-cut.json").read_text())
        raw = table["numerator_by_type"]
        law = {}
        for a in product(EDGES, repeat=3):
            if all(x in H and y not in H for x, y in a):
                cnt = Counter(y for _, y in a)
                law[a] = raw[str((cnt[2], min(cnt[3], cnt[4])))]
        assert len(law) == 216 and sum(law.values()) == table["main_denominator"]
        return law
    counts = {
        "missing": (0, 2, 2, 2, 2, 2, 2, 1, 1, 1),
        "full": (1, 13, 13, 13, 13, 13, 13, 7, 7, 7),
        "dense": (0, 3, 3, 2, 3, 3, 2, 0, 2, 2),
    }[name]
    single = dict(zip(EDGES, counts))
    return {
        a: prod(map(single.get, a))
        for a in product(EDGES, repeat=3)
        if all(map(single.get, a))
    }


def mass_entropy(row):
    s = sum(row)
    return fsum(v * log2(s / v) for v in row if v)


def entropy(counter):
    return mass_entropy(counter.values()) / sum(counter.values())


def sides(x, cut):
    return sum((j in CUTS[k]) << i for i, (j, k) in enumerate(zip(x, cut)))


@lru_cache(None)
def axis(a, c):
    def label(p):
        return "".join(map(str, p))

    def flip(p):
        return sorted((1, 0, 2, 3, 4)[j] for j in p)

    return min(
        label(CUTS[c]) + ":" + label(a), label(flip(CUTS[c])) + ":" + label(flip(a))
    )


def lookup(a, cut):
    return ",".join(sorted(axis(t, k) for t, k in zip(a, cut)))


def tables(name, law):
    # Two independent directions of enumeration, including every compatible tuple.
    if name == "free":
        return ({}, {}), {a: (1, 1) for a in law}
    raw = json.loads((DATA / (name + ".json")).read_text())
    rules = raw["minus"], raw["plus"]
    seen = [set(), set()]
    totals = {}
    for a in law:
        keys = Counter(lookup(a, r) for r in product(*(ELIGIBLE[t] for t in a)))
        assert sum(keys.values()) == 512
        totals[a] = tuple(
            sum(m * tab.get(k, 0) for k, m in keys.items()) for tab in rules
        )
        for idx, tab in enumerate(rules):
            seen[idx].update(tab.keys() & keys.keys())
            assert totals[a][idx] > 0
    assert all(
        set(tab) == used and min(tab.values()) >= 1 for tab, used in zip(rules, seen)
    )
    return rules, totals


def reports(a):
    out = []
    for x in product(*a):
        h = likelihood(x)
        e = tuple(sum(t) - j for t, j in zip(a, x))
        assert all(j in t and j != k for j, t, k in zip(e, a, x))
        out.append((x, e, (4 - h, h)))
    return out


def posterior(law):
    mass = 32 * sum(law.values())
    sx = Counter()
    sa = Counter()
    xmass = Counter()
    ea = Counter()
    smass = Counter()
    e_mass = Counter()
    hist = Counter()
    same = Counter()
    kbar = 0
    # All orders are tested by permutation invariance of p and both sign columns.
    for a, v in law.items():
        for perm in permutations(AXES):
            assert law[tuple(a[j] for j in perm)] == v
        kbar += v * sum((j < 2) != (i < 2) for i, j in a)
        for x, e, counts in reports(a):
            for order in permutations(AXES):
                assert likelihood(tuple(x[j] for j in order)) == counts[1]
            for s, h in enumerate(counts):
                if not h:
                    continue
                w = h * v
                hist[a, x, s] = w
                sx[x, s] += w
                sa[a, s] += w
                smass[s] += w
                xmass[x] += w
                e_mass[e, s] += w
                ea[a, s, hl(x)] += w
                same[a[0], x[1:], s] += w
    assert sum(sx.values()) == sum(hist.values()) == mass
    # The input reference p is on unordered pairs. Orientation entropy is exactly three.
    t = entropy(hist) - entropy(sa)
    k = 3 - kbar / sum(law.values()) - entropy(hist) + entropy(ea)
    cost = 3 * log2(5) - entropy(xmass) + entropy(law) + entropy(smass) - entropy(sa)
    residual = entropy(hist) - entropy(e_mass)
    lower, pinsker = [], []
    for c in CUTS:
        penalty = []
        squared = 0
        for a, tail, s in same:
            if s != 0 or (a[0] in c) != (a[1] in c):
                continue
            plus = same.get((a, tail, 1), 0)
            minus = same[a, tail, 0]
            probs = [likelihood((j,) + tail) for j in a]
            assert 8 * plus == sum(probs) * (plus + minus)
            squared += (plus + minus) * (probs[0] - probs[1]) ** 2
            penalty.append(
                mass_entropy([minus, plus])
                - (plus + minus) * sum(mass_entropy([p, 4 - p]) for p in probs) / 8
            )
        lower.append(fsum(penalty) / mass)
        pinsker.append(Fraction(squared, 32 * mass))
    min_uncut = Fraction(
        min(
            sum(w * ((a[0][0] in c) == (a[0][1] in c)) for a, w in law.items())
            for c in CUTS
        ),
        sum(law.values()),
    )
    # Exact tails of the fine probabilities, with A and the earlier survivors given.
    tail = Counter()
    for i in AXES:
        bins = defaultdict(lambda: [0, 0])
        for (a, x, s), w in hist.items():
            bins[a, x[:i], s][x[i] == a[i][0]] += w
        assert sum(map(sum, bins.values())) == mass
        for w in bins.values():
            tail[Fraction(min(w), sum(w))] += sum(w)
    zero = Fraction(tail[0], 3 * mass)
    rare = Fraction(sum(v for q, v in tail.items() if q < Fraction(4, 25)), 3 * mass)
    assert k > -1e-11 and t > 0
    return {
        "T": t,
        "HXS": entropy(sx) - entropy(smass),
        "first": cost,
        "before": residual,
        "zero": zero,
        "rare": rare,
        "K": k,
        "rank": kbar / sum(law.values()),
        "fine": min(lower),
        "nats": min(pinsker),
        "uncut": min_uncut,
    }


def direct(name):
    law = density(name)
    profile = posterior(law)
    rules, denom = tables(name, law)
    orientations = {a: reports(a) for a in law}
    total = 32 * sum(law.values())
    cut_menu = (
        [(CUTS.index(H),) * 3] if name == "free" else product(range(15), repeat=3)
    )
    records = Counter()
    rank_hist = Counter()
    rank_count = Counter()
    mass = heads = exceptions = intervals = 0
    charge, ranks, t_left, hx, hd = [], [], [], [], []
    minbits = 0
    rate_reverse = []
    used = set()
    ordered = 0
    for r in cut_menu:
        words = tuple(product(*([a for a in EDGES if i in ELIGIBLE[a]] for i in r)))
        for s in (0, 1):
            rows = defaultdict(list)
            past = [defaultdict(lambda: [0, 0]) for _ in AXES]
            xcount = Counter()
            dcount = Counter()
            reversed_rows = defaultdict(list)
            for a in words:
                if a not in law:
                    continue
                ordered += 1
                v = 1 if name == "free" else rules[s].get(lookup(a, r), 0)
                if v == 0:
                    continue
                num = v * law[a] * U
                base = denom[a][s]
                scaled = num // base
                assert scaled > 0
                records[a, s] += v
                for x, e, pair in orientations[a]:
                    h = pair[s]
                    if pair[1 - s]:
                        reversed_rows[e].append(scaled * pair[1 - s])
                    if not h:
                        continue
                    d = sides(x, r)
                    assert d + sides(e, r) == 7
                    w = scaled * h
                    rows[e].append((w, hl(x), h))
                    xcount[x] += w
                    dcount[d] += w
                    for i in AXES:
                        past[i][a[i + 1 :], d % (1 << i)][(d >> i) & 1] += w
                    mass += w
                    intervals += h
                    heads += 1
            rate_reverse.extend(mass_entropy(row) for row in reversed_rows.values())
            if not rows:
                continue
            used.add(r)
            hx.append(mass_entropy(xcount.values()))
            hd.append(mass_entropy(dcount.values()))
            for p in past:
                # Each of at most 8,000 oriented words loses <4 scaled units.
                exceptions += sum(
                    sum(w) for w in p.values() if 50 * (min(w) + 32000) < 19 * sum(w)
                )
            for cells in rows.values():
                weights = [w for w, _, _ in cells]
                size = len(weights)
                raw = sum(weights)
                high = raw + sum(h for _, _, h in cells)
                bits = (high - 1).bit_length() - min(weights).bit_length() + 1
                assert min(weights) * (1 << bits) >= high
                minbits = max(minbits, bits)
                rank_count[size] += 1
                rank_hist[size] += raw
                charge.append(mass_entropy(weights))
                ranks.append(raw * log2(size))
                values = Counter()
                for w, i, _ in cells:
                    values[i] += w
                t_left.append(mass_entropy(values.values()))
    assert records == Counter({(a, s): v[s] for a, v in denom.items() for s in (0, 1)})
    assert ordered == 2 * (1 if name == "free" else 512) * len(law)
    assert sum(rank_hist.values()) == mass <= total * U < mass + intervals
    normal = total * U
    y, hr, remaining, hxr, hdr = [
        fsum(items) / normal for items in (charge, ranks, t_left, hx, hd)
    ]
    b, side_loss, g = profile["HXS"] - hxr, hdr - profile["T"], hxr - hdr - y
    assert min(b, side_loss, g) > -1e-9
    assert abs(3 * log2(2.5) - y - (profile["first"] + b + side_loss + g)) < 1e-9
    assert y < hr + 1e-10 and remaining > -1e-10
    benchmark, nh, nr, bits = {
        "missing": (3.672591561749, 143864, 11473, 8),
        "full": (3.658540623162, 1173936, 95098, 12),
        "dense": (3.669212293495, 24273, 1973, 7),
        "free": (3.796580753473, 2944, 223, 7),
    }[name]
    assert (heads, sum(rank_count.values()), minbits) == (nh, nr, bits)
    assert abs(y - benchmark) < 1e-9
    assert 5 * exceptions > 3 * normal
    assert profile["zero"] > Fraction(57, 1000)
    if name != "free":
        assert (
            profile["nats"]
            == {
                "missing": Fraction(23, 6000),
                "full": Fraction(161, 40000),
                "dense": Fraction(3, 800),
            }[name]
        )
        assert profile["uncut"] >= Fraction(1, 5)
        assert y - fsum(rate_reverse) / normal > 0.018
        assert profile["first"] < 0.0025 and remaining > 0.58
    else:
        assert len(used) == 1 and not remaining and not profile["uncut"]
    print(
        name,
        "bits",
        round(y, 10),
        "support",
        round(hr, 9),
        "reversed",
        round(fsum(rate_reverse) / normal, 9),
    )
    print(
        "prefix",
        str(profile["zero"]),
        str(profile["rare"]),
        "coarse",
        round(exceptions / (3 * normal), 8),
    )
    print(
        "pre",
        " ".join(
            f"{key}={float(v):.9f}"
            for key, v in profile.items()
            if key not in ("zero", "rare")
        ),
    )
    print("after", " ".join(f"{v:.9f}" for v in (b, side_loss, g, remaining)))
    print(
        "counts",
        heads,
        sum(rank_count.values()),
        len(used),
        "ranks",
        sorted(rank_count.items()),
        "range bits",
        minbits,
    )
    print(
        "mass by rank",
        [(r, round(rank_hist[r] / normal, 9)) for r in sorted(rank_hist)],
    )


if __name__ == "__main__":
    assert len(ELIGIBLE) == 10 and all(len(c) == 8 for c in ELIGIBLE.values())
    assert Counter(likelihood(x) for x in product(range(5), repeat=3)) == Counter(
        {k: v for k, v in [(0, 13), (1, 38), (2, 24), (3, 36), (4, 14)]}
    )
    for case in ("missing", "full", "dense", "free"):
        direct(case)
