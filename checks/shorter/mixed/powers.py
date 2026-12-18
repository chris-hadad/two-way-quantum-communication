"""Pay signed powers of each rank average by testing all possible subcubes."""

from math import comb
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
engine = run_path(str(root / "engine.py"))
D, scalar, up = engine["D"], engine["scalar"], engine["up"]


def bounds(p, G):
    """Ceiling on x^p and floor on both neighboring midpoint tangents."""
    denom = (2 * G) ** p
    return [
        (
            up((2 * i) ** p * D**2, denom),
            min(
                (2 * j + 1) ** (p - 1) * (2 * i * p - (2 * j + 1) * (p - 1))
                for j in (i - 1, i)
                if 0 <= j < G
            )
            * D**2
            // denom,
        )
        for i in range(G + 1)
    ]


def charge(r, m, row):
    """Maximum total signed weight on a nonempty subcube or zero."""
    val = 0
    for a in range(r + 1):
        for b in range(r - a + 1):
            for c in range(m + 1):
                part = sum(
                    comb(r - a - b, t) * comb(m - c, j) * row[(b + t) * (m + 1) + j]
                    for t in range(r - a - b + 1)
                    for j in range(m - c + 1)
                )
                val = max(val, part)
    return val


def estimate(n, m, f, G, powers):
    r = n - m
    table = scalar(n, m, f, G)
    corrections = [[0] * (G + 1) for _ in table]
    total = 0
    for p, row in powers:
        assert type(p) is int and 1 <= p <= 128 and len(row) == len(table)
        assert all(type(w) is int for w in row)
        total += charge(r, m, row)
        endpoints = bounds(p, G)
        for target, w in zip(corrections, row, strict=True):
            if w:
                for i, limits in enumerate(endpoints):
                    target[i] += w * limits[w > 0]
    for index, (cost, corr) in enumerate(zip(table, corrections, strict=True)):
        t, j = divmod(index, m + 1)
        peak = max(v - z // (D**2) for v, z in zip(cost, corr, strict=True))
        total += comb(r, t) * comb(m, j) * peak
    return total
