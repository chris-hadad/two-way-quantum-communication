"""Independent small counts, direct amplitude tests and damaged inputs."""

from collections import Counter
from fractions import Fraction as F
from copy import deepcopy
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Use assertions.")
here = Path(__file__).resolve().parent
P = run_path(str(here / "proof.py"))


def motifs():
    cases = 0
    for d in (0, 1, 2):
        r = 4 - d
        size = (r + 1) * (d + 1)

        def idx(v):
            return (v & ((1 << r) - 1)).bit_count() * (d + 1) + (v >> r).bit_count()

        for k in range(6):
            z = [(11 * i + 7 * k) % 17 - 8 for i in range(size)]
            e = [(i + 3 * k) % 4 for i in range(size)]
            h = [(3 * i + 5 * k) % 7 for i in range(size)]
            top = 0
            for g in product((0, 1, 2), repeat=4):
                b = [
                    int(all(bit == 2 or bit == (v >> i) & 1 for i, bit in enumerate(g)))
                    for v in range(16)
                ]
                total = sum(
                    z[idx(v)] * x
                    + sum(
                        (e if i < r else h)[idx(v)] * max(0, b[v ^ (1 << i)] - x)
                        for i in range(4)
                        if (v >> i) & 1
                    )
                    for v, x in enumerate(b)
                )
                top = max(top, total)
                cases += 1
            assert top == P["cap"](r, d, z, e, h)
        # Weighted products of two field mixtures, with the second
        # candidate reversed precisely on the marked block.
        off = ((1 << d) - 1) << r

        def profile(v):
            return F(2 * ((v & 3) == 1) + (v & 4 == 0) + 3 * (v & 10 == 2), 7)

        for p, q in [(1, 1), (1, 2), (4, 4)]:
            x = [profile(v) ** p * profile(v ^ off) ** q for v in range(16)]
            assert sum(z[idx(v)] * value for v, value in enumerate(x)) <= P["cap"](
                r, d, z
            )
    print("Direct motif counts", cases)


def corners():
    count = 0
    # On the whole cell the signed bilinear surrogate must dominate.
    for p, q in [(1, 1), (1, 2), (4, 4), (8, 16), (16, 32)]:
        for G in [3, 8]:
            for sign in [-1, 1]:
                x, y = [P["powers"](a, G)[int(sign < 0)] for a in (p, q)]
                M = P["M"]
                for i, j in product(range(G), repeat=2):
                    for u, v in product(range(4), repeat=2):
                        s = F((3 - u) * x[i] + u * x[i + 1], 3 * M)
                        t = F((3 - v) * y[j] + v * y[j + 1], 3 * M)
                        assert (
                            -sign * s * t
                            >= -sign
                            * F(3 * i + u, 3 * G) ** p
                            * F(3 * j + v, 3 * G) ** q
                        )
                        count += 1
    # Checking only diagonal corners in a mixed cell misses both other corners.
    assert 1 - 0 > max(0 - 0, 1 - 1)
    assert -F(1, 4) < -(F(1, 2) ** 4)  # wrong side for a negative product term
    print("Bilinear interval checks", count)


def orientations():
    tests = 0
    for d in range(4):
        n = 6
        r = n - d
        ordinary = (1 << r) - 1
        marked = ((1 << d) - 1) << r
        counts = Counter()
        flows = Counter()
        for o in range(1 << n):
            roles = [o, o ^ marked, o ^ ordinary, o ^ ordinary ^ marked]
            cutoffs = []
            for v in roles:
                t = (v & ordinary).bit_count()
                j = (v & marked).bit_count()
                counts[t, j] += 1
                cutoffs.append((min(t, r - t), min(j, d - j)))
                # Price the directed edge on its actual lower projection.
                for bit in range(r, n):
                    if (v >> bit) & 1:
                        flows[v ^ (1 << bit)] += 1
            assert len(set(cutoffs)) == 1
            tests += 1
        assert all(
            flows[v] == 4 * (d - (v & marked).bit_count()) for v in range(1 << n)
        )
        for t, j in product(range(r + 1), range(d + 1)):
            assert counts[t, j] == 4 * comb(r, t) * comb(d, j)
    # Deliberately inconsistent scores on the sampled columns are safe
    # only because the second maximum visits every column and row.
    table = [[2, -3, 7], [4, 0, 9], [1, 7, 13]]
    first = [row[0] - 8 for row in table]
    second = [max(row[j] - a for row, a in zip(table, first)) for j in range(3)]
    assert (
        max(row[j] - a - second[j] for row, a in zip(table, first) for j in range(3))
        == 0
    )
    assert any(row[j] > a + 8 for row, a in zip(table, first) for j in range(3))
    print("Common orientation and cancellation checks", tests)


def damaged():
    valid, _, _ = P["read"](131)
    digest = P["CASES"][131][1]
    raw = (here / "p131.json").read_bytes()
    assert sha256(raw[:-1]).hexdigest() != digest
    errors = 0
    for mutate in range(7):
        q = deepcopy(valid)
        if mutate == 0:
            q[5].pop()
        if mutate == 1:
            q[5][0][-1] = -1
        if mutate == 2:
            q[6][0][-1] = -1
        if mutate == 3:
            q[7][0][-1] += 1
        if mutate == 4:
            q[8].append(q[8][0])
        if mutate == 5:
            q[8][0][-1] = q[8][0][2] - 5
        if mutate == 6:
            q[10][1] = 0
        try:
            P["verify"](q, 8)
        except AssertionError:
            errors += 1
    assert errors == 7
    assert P["read"](131)[0] == valid
    print("Damaged prices rejected", errors, "and corrupted digest distinguished")


if __name__ == "__main__":
    motifs()
    corners()
    orientations()
    damaged()
