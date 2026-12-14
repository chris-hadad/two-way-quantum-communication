"""Paired rotations, complete local maps and actual reduced-state spectra."""

from collections import defaultdict
from itertools import combinations, product
from math import acos, atan, cos, log2, pi, sin, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

SITES = range(8)
CELLS = list(product(SITES, repeat=2))
PARTS = ((0, 1, 2), (3, 4, 5), (6, 7))
BIN = {i: n for n, block in enumerate(PARTS) for i in block}
TRIPLES = list(combinations(SITES, 3))
WORDS = list(product(TRIPLES, repeat=2))
LABELS = {s: n for n, s in enumerate(product(product(*PARTS), repeat=2))}
E = {e: n for n, e in enumerate(product(combinations(SITES, 2), repeat=2))}
GROUPS = list(product(range(3), repeat=2))
BASE = 2 * log2(18) / 3
LIMIT = 16 * log2(3) / 9
TOL = 1e-9


def histories():
    for s in WORDS:
        for x in product(*s):
            loss = tuple(tuple(i for i in a if i != j) for a, j in zip(s, x))
            yield s, x, E[loss]


def swap(i):
    return 8 - i if i in (2, 6) else i


def turn(x, mode):
    a, b = x
    if mode == "axis":
        return swap(a), b
    if b in (2, 6) and a in (2, 6) and (mode == "all" or a == b):
        return swap(a), swap(b)
    return x


def exchange(s, mode):
    a, b = s
    special = tuple(i for i in a if i in (2, 6))
    other = tuple(i for i in b if i in (2, 6))
    if len(special) != 1 or (mode != "axis" and len(other) != 1):
        return s
    if mode == "corner" and special != other:
        return s
    return tuple(sorted(map(swap, a))), b if mode == "axis" else tuple(
        sorted(map(swap, b))
    )


def rotate(x, y, angle):
    if x == y:
        return [(x, 1.0)]
    return [(x, cos(angle)), (y, 1j * sin(angle))]


def check_maps(mode, theta, phi):
    rows = defaultdict(list)
    alice = {}
    characters = set()
    for s in WORDS:
        characters.add(tuple(sum(2**i for i in a) for a in s))
        t = exchange(s, mode)
        assert exchange(t, mode) == s
        for target, amplitude in rotate(s, t, theta):
            if target in LABELS:
                # Each selected row has support disjoint from all other rows.
                assert s not in alice
                j = LABELS[target]
                rows[j].append(amplitude)
                alice[s] = j, amplitude
    assert len(characters) == 56**2 and len(rows) == 18**2
    for v in rows.values():
        assert abs(np.vdot(v, v) - 1) < TOL
    unitary = np.zeros((64, 64), complex)
    bob = defaultdict(list)
    for k, x in enumerate(CELLS):
        y = turn(x, mode)
        assert turn(y, mode) == x
        for target, amplitude in rotate(x, y, phi):
            unitary[CELLS.index(target), k] = amplitude
            bob[x].append((target, tuple(map(BIN.get, target)), amplitude))
    assert np.max(abs(unitary.conj().T @ unitary - np.eye(64))) < TOL
    # Site signs kill all nontrivial Alice characters. Check diagonal orbit
    # normalization by the size of the stabilizer in each permutation group.
    tr = sum(abs(u) ** 2 for _, u in alice.values())
    assert abs(tr * (6 * 120) ** 2 * 56**2 / (18**2 * 40320**2) - 1) < TOL
    assert 56**2 * 64 == 200704
    return alice, bob


def spectrum(state, side):
    rows = defaultdict(dict)
    for (a, b, e), v in state.items():
        if side == "A":
            rows[b, e][a] = v
        else:
            rows[a, b][e] = v
    gram = defaultdict(lambda: defaultdict(complex))
    for row in rows.values():
        for i, x in row.items():
            for j, y in row.items():
                gram[i][j] += x * y.conjugate()
    unseen = set(gram)
    values = []
    pairs = 0
    while unseen:
        i = unseen.pop()
        neighbors = [j for j in gram[i] if j != i and abs(gram[i][j]) > 1e-13]
        assert len(neighbors) <= 1 and (side != "A" or not neighbors)
        if not neighbors:
            values.append(gram[i][i].real)
            continue
        (j,) = neighbors
        unseen.remove(j)
        assert all(k == i or k == j or abs(z) < 1e-13 for k, z in gram[j].items())
        a, d = gram[i][i].real, gram[j][j].real
        c = gram[i][j]
        assert abs(c - gram[j][i].conjugate()) < TOL
        gap = sqrt((a - d) ** 2 + 4 * abs(c) ** 2)
        values.extend([(a + d + gap) / 2, (a + d - gap) / 2])
        pairs += 1
    assert min(values, default=0) >= -TOL
    return values, pairs


def logsum(v):
    return sum(x * log2(x) for x in v if x > 1e-12)


def trial(mode, theta, phi, detailed=False, check_positive=False):
    alice, bob = check_maps(mode, theta, phi)
    out = defaultdict(lambda: defaultdict(complex))
    norm_a = defaultdict(lambda: defaultdict(float))
    norm_e = defaultdict(lambda: defaultdict(float))
    hits = 0
    for s, x, e in histories():
        hits += 1
        if s not in alice:
            continue
        a, u = alice[s]
        for b, g, v in bob[x]:
            z = u * v
            if abs(z) < 1e-14:
                continue
            out[g][a, b, e] += z
            norm_a[g][s] += abs(z) ** 2
            norm_e[g][e] += abs(z) ** 2
    assert hits == 28224
    p_total = q_total = signed = credited = ref = dimension = 0
    for g in GROUPS:
        av, _ = spectrum(out[g], "A")
        ev, cnt = spectrum(out[g], "E")
        p, q = sum(av), sum(norm_a[g].values())
        assert abs(sum(ev) - p) < TOL and abs(sum(norm_e[g].values()) - q) < TOL
        if mode != "axis":
            sgn = int(g == (0, 0)) - int(g == (2, 2))
            diff = sgn * 54 * cos(theta) * sin(theta) * cos(phi) * sin(phi)
            assert abs(p - q - diff) < TOL
        j = logsum(ev) - logsum(av)
        if check_positive:
            assert p > TOL and j > TOL
        k = logsum(norm_e[g].values()) - logsum(norm_a[g].values())
        p_total += p
        q_total += q
        signed += j
        credited += max(j, 0)
        ref += max(k, 0)
        dimension += p * log2(len(PARTS[g[0]]) * len(PARTS[g[1]]))
        if detailed:
            print(
                "  ",
                g,
                f"p {p:.3f} q {q:.3f} I {j / p if p else 0:.9f} loss pairs {cnt}",
            )
    assert abs(p_total - 2916) < TOL and abs(q_total - 2916) < TOL
    return tuple(v / 2916 for v in (credited, ref, dimension, signed))


def main():
    print(f"Independent {BASE:.12f}  Strictly exceed {LIMIT:.12f}")
    print("Mode, angles in units of pi/20, actual, replacement, nominal")
    for mode in ("all", "corner", "axis"):
        for a, b in ((0, 0), (1, 1), (1, -1), (5, 5), (5, -5), (0, 5), (10, -10)):
            y, ref, dim, signed = trial(
                mode, a * pi / 20, b * pi / 20, mode == "all" and a == 5
            )
            assert y >= signed - TOL and y <= BASE + TOL
            print(f"{mode} {a:+3d} {b:+3d}  {y:.12f} {ref:.12f} {dim:.12f}")
            if a == b == 0:
                assert max(abs(x - BASE) for x in (y, ref, dim)) < TOL
            if a == 5 and b == -5:
                assert (
                    abs(
                        y
                        - {
                            "all": 2.347387964112,
                            "corner": 2.550406504074,
                            "axis": 2.515789584175,
                        }[mode]
                    )
                    < TOL
                )
                if mode == "axis":
                    assert y > ref
    actual = []
    for sign in (-1, 1):
        result = trial(
            "corner",
            2 * atan(1 / 64),
            sign * acos(3 / 5),
            detailed=True,
            check_positive=True,
        )
        actual.append(result)
        print("Asymmetric", sign, "actual, replacement, nominal, signed", result)
    assert actual[0][0] > actual[0][1] + 0.0019
    assert actual[1][0] < actual[1][1] - 0.002
    assert abs(actual[0][1] - actual[1][1]) < TOL
    assert actual[0][0] < BASE < LIMIT
    # The exchange can fail on an occupied pair. Also test clipping and a null path.
    s = ((2, 3, 6), (2, 3, 7))
    assert exchange(s, "all") == s and turn((2, 2), "all") == (6, 6)
    assert exchange(((2, 3, 7), (2, 3, 7)), "all") == ((3, 6, 7), (3, 6, 7))
    dark = {(0, (0, 0), 0): 1.0, (0, (1, 1), 1): 1j}
    assert logsum(spectrum(dark, "E")[0]) - logsum(spectrum(dark, "A")[0]) == -2
    assert spectrum({}, "A")[0] == []


if __name__ == "__main__":
    main()
