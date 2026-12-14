"""Single-process checks in the original pair and endpoint variables."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import fsum, isclose, log, prod


SITES = range(5)
G = (0, 1, 2, 3, 6)
H = (0, Fraction(3, 2), 2, 3, 4)
L = log(6) / 2


def check(value, expected):
    assert isclose(value, expected, abs_tol=1e-12, rel_tol=1e-12), (value, expected)


def entropy(joint):
    """Entries (conditioning tuple, output) -> positive integer mass."""
    totals = Counter()
    for (given, _), mass in joint.items():
        totals[given] += mass
    return fsum(mass * log(totals[given] / mass)
                for (given, _), mass in joint.items()) / sum(totals.values())


def endpoints(a):
    for x in product(*a):
        yield x, tuple(u + v - j for (u, v), j in zip(a, x))


def syndrome(rows, bits):
    return sum(((row & bits).bit_count() % 2) << i for i, row in enumerate(rows))


def basis(rows, support):
    span = {0}
    selected = set()
    for i in range(support.bit_length()):
        col = syndrome(rows, 1 << i)
        if support & (1 << i) and col not in span:
            span |= {v ^ col for v in span}
            selected.add(i)
    return selected


def local_and_corner_checks():
    for cut, color, e in product(range(1, 31), range(1, 31), SITES):
        opp = [v for v in SITES if ((cut >> v) ^ (cut >> e)) & 1]
        changed = [v for v in SITES if ((color >> v) ^ (color >> e)) & 1]
        t, k, m = len(opp), len(changed), len(set(opp) & set(changed))
        u = 1 - Fraction(t - m, G[t])
        assert Fraction(m, G[t]) <= u
        assert Fraction(m, H[k]) <= min(1, 2 * u)
        assert G[t] * G[5 - t] == H[k] * H[5 - k] == 6
    # For every 3 x 3 matrix and split corner, maximize over independent
    # selected columns separately for each z. Count units of 2^(-|J|).
    for rows in product(range(8), repeat=3):
        for half in range(8):
            sums = Counter()
            for z in range(8):
                key = (z & ~half, syndrome(rows, z))
                sums[key] += 1 << len(basis(rows, half & z))
            assert max(sums.values()) <= 1 << half.bit_count()
    print("4500 local cut/color/endpoint checks and 512 matrices x 27 corners passed")


def original_law():
    # Colors of sizes 1, 2, 1. The branches overlap, and some columns are
    # silent. The redundant third row in (3,6,5) is the XOR of the others.
    colors = ({4}, {3, 4}, {0})
    branches = ((), (3,), (3, 6, 5), (7,))
    pairs = list(combinations(SITES, 2))
    cuts = {pair: [cut for cut in range(1, 31, 2)
                   if ((cut >> pair[0]) ^ (cut >> pair[1])) & 1]
            for pair in pairs}
    joint = Counter()
    charges = [Counter(), Counter()]
    kraft = [defaultdict(Fraction), defaultdict(Fraction)]
    mixed_status = defaultdict(set)
    total_pair_weight = 0
    for a in product(pairs, repeat=3):
        # A strictly positive, correlated prepared law on all 1000 words.
        aw = 1 + (sum(a[0]) * sum(a[1]) + a[2][0] + 3 * a[2][1]) % 11
        total_pair_weight += aw
        active = sum((1 << i) for i, ((u, v), c) in enumerate(zip(a, colors))
                     if (u in c) != (v in c))
        records = []
        for x, e in endpoints(a):
            bits = sum((1 << i) for i, c in enumerate(colors) if x[i] in c)
            records.append((x, e, bits))
        for branch_weight, rows in enumerate(branches, 1):
            fibers = defaultdict(list)
            for x, e, bits in records:
                fibers[syndrome(rows, bits)].append((x, e))
            chosen = basis(rows, active)
            for d, fiber in fibers.items():
                forced = set()
                for i in range(3):
                    count = sum(x[i] == a[i][0] for x, _ in fiber)
                    if count in (0, len(fiber)):
                        forced.add(i)
                    else:
                        assert 2 * count == len(fiber)
                    if active & (1 << i):
                        mixed_status[rows, d, i].add(i in forced)
                assert forced <= chosen
                assert len(fiber) == 1 << (3 - len(chosen))
                # Two random straddling tuples per a,s with variable masses.
                p = 1 + (aw + branch_weight + 2 * d) % 4
                for option, rw in enumerate((p, 5 - p)):
                    r = tuple(cuts[pair][(option + branch_weight + d + i) % 8]
                              for i, pair in enumerate(a))
                    for x, e in fiber:
                        mass = aw * branch_weight * rw
                        row = (e, rows, d, r)
                        assert (row, x) not in joint
                        joint[row, x] = mass
                        for variant, selected in enumerate((forced, chosen)):
                            denom = 1
                            for i, (v, cut, color) in enumerate(zip(x, r, colors)):
                                size = len(color) if v in color else 5 - len(color)
                                t = cut.bit_count() if (cut >> v) & 1 else 5 - cut.bit_count()
                                denom *= H[size] if i in selected else G[t]
                            charges[variant][denom] += mass
                            kraft[variant][row] += Fraction(1, denom)
    assert any(len(status) == 2 for status in mixed_status.values())
    mass = sum(joint.values())
    assert mass == total_pair_weight * 8 * 10 * 5
    value = entropy(joint)
    assert value <= 3 * L
    for weights, sums in zip(charges, kraft):
        check(fsum(m * log(w) for w, m in weights.items()) / mass, 3 * L)
        assert max(sums.values()) <= 1
    print(f"Original law: {len(joint)} joint atoms, {len(kraft[0])} rows, "
          f"H={value:.12f}, mean charges={3*L:.12f}, "
          f"max row sums={[str(max(s.values())) for s in kraft]}")


def hostile_row():
    # E=000 and the reported cut separates site 0 from all others.
    # Site 4 is the only minority site. Bob reports odd parity.
    sums = []
    for free in (4, 6):
        total = Fraction()
        for x in product(range(1, 5), repeat=3):
            if x.count(4) % 2:
                forced = x.count(4) == 1
                total += prod(Fraction(1, H[1] if forced and v == 4 else free) for v in x)
        sums.append(total)
    assert sums == [Fraction(73, 64), Fraction(109, 216)]
    print("Hostile row: naive free denominator 4 gives 73/64, corrected 6 gives 109/216")


def noisy_example():
    pairs = list(product((0, 1), (2, 3, 4)))
    baseline, observed, orientations, hidden = (Counter() for _ in range(4))
    for a in product(pairs, repeat=2):
        for x, e in endpoints(a):
            baseline[e, x] += 1
            d = (x[0] <= 1) ^ (x[1] <= 1)
            for s in (0, 1):
                mass = 4 if s == (x[1] == 0) else 1
                observed[(e, s), x] += mass
                orientations[(a, s, d), x] += mass
                hidden[(e, s), d] += mass
    check(entropy(baseline), 2 * L)
    check(entropy(hidden), 0)
    deficit = log(2) - entropy(orientations)
    check(deficit, (log(2) + 0.2 * log(0.2) + 0.8 * log(0.8)) / 2)
    check(entropy(observed), 2 * L - deficit)
    print(f"Tight baseline={entropy(baseline):.12f}, noisy K={deficit:.12f}, "
          f"H={entropy(observed):.12f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    local_and_corner_checks()
    original_law()
    hostile_row()
    noisy_example()
