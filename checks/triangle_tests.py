"""Finite checks for conditioning and the exact likelihood-ratio telescope."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path

from triangle_again import demand, verify

if not __debug__:
    raise RuntimeError("Enable assertions")


EDGES = ((0, 1), (0, 2), (1, 2))
P0 = dict(zip(EDGES, [F(1, 5), F(1, 5), F(3, 5)]))
PI = (F(1, 5), F(2, 5), F(2, 5))
N = 3


def law():
    for k in range(7):
        table = tuple((0, 1 + ((k >> i) & 1), 3 + ((k >> ((i + 1) % N)) & 1)) for i in range(N))
        for c in product(EDGES, repeat=N):
            p, q, r = map(EDGES.index, c)
            weight = 1 + ((p + 2 * q + 3 * r + 3 * k + 5 * p * r + 7 * q * k) % 13)
            a = tuple(tuple(reps[x] for x in edge) for reps, edge in zip(table, c))
            for u in product(*c):
                x = tuple(reps[j] for reps, j in zip(table, u))
                yield table, c, a, u, x, weight


def test_telescope(full):
    mixed = Counter()
    for table, c, a, u, x, weight in law():
        latent = table if full else None
        for i in range(N + 1):
            mixed[latent, u[:i], c[i:]] += weight
    for table, c, a, u, x, _ in law():
        latent = table if full else None
        ratio = (
            F(mixed[latent, (), c], mixed[latent, u, ()])
            * prod(PI[j] for j in u)
            / prod(P0[e] for e in c)
        )
        local = F(1)
        for i in range(N):
            curr = mixed[latent, u[:i], c[i:]]
            nxt = mixed[latent, u[: i + 1], c[i + 1 :]]
            alternate = sum(mixed[latent, u[:i], (e,) + c[i + 1 :]] for e in EDGES if u[i] in e)
            demand(alternate == 2 * nxt, "orientation mismatch")
            kprime = F(curr, alternate)
            baseline = P0[c[i]] / (2 * PI[u[i]])
            local *= kprime / baseline
        demand(ratio == local, "telescope mismatch")


def report(word):
    x, y, z = word
    return 1 + (x + 2 * y + 3 * z + 5 * x * y + 7 * y * z + x * z) % 18


def test_conditioning(full, omit_current=False):
    # The two report probabilities are report(word)/19 and its complement.
    for i in range(N):
        all_mass = Counter()
        for table, c, a, u, x, weight in law():
            word = x if full else u
            suffix = a[i + 1 :] if full else c[i + 1 :]
            reps = table[i] if full else (0, 1, 2)
            pre = word[:i]
            profile = tuple(
                sum(report(pre + (site,) + tail) for tail in product(*suffix)) for site in reps
            )
            context = (pre, profile) if not omit_current else (pre, suffix)
            for s, b in enumerate((report(word), 19 - report(word))):
                all_mass[context, u[i], c[i], a, s] += weight * b
        wu, wusa, wus, wcsa, wcs = [Counter() for _ in range(5)]
        for (w, j, e, a, s), v in all_mass.items():
            wu[w, j] += v
            wusa[w, j, a] += v
            wus[w, j, s] += v
            wcsa[w, e, s, a] += v
            wcs[w, e, s] += v
        orientation = Counter()
        for (w, j, e, a, s), v in all_mass.items():
            orientation[w, e, s, j] += v
        for (w, j, e, a, s), v in all_mass.items():
            if v * wu[w, j] != wusa[w, j, a] * wus[w, j, s]:
                return False
            if v * wcs[w, e, s] != wcsa[w, e, s, a] * orientation[w, e, s, j]:
                return False
    return True


def negative():
    lines = Path(__file__).with_name("triangle-second.txt").read_text("ascii").splitlines()
    k = next(i for i, s in enumerate(lines) if len(s.split()) == 27)
    for rows in (
        lines[:k] + [" ".join(["500000000"] * 27)] + lines[k + 1 :],
        lines[:-1],
        lines + ["0"],
    ):
        try:
            verify(iter(rows))
        except (ValueError, StopIteration):
            continue
        raise ValueError("bad witness passed")


if __name__ == "__main__":
    for full in (False, True):
        test_telescope(full)
        demand(test_conditioning(full), "hidden pair affects orientation")
    demand(
        not test_conditioning(True, omit_current=True),
        "bad conditioning unexpectedly passed",
    )
    negative()
    print(
        "PASS both telescopes and report profiles, detected missing-current leak and rejected corrupted certificates"
    )
