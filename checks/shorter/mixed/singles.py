"""Lengths and cut counts handled before the three-balanced comparison."""

from pathlib import Path
from runpy import run_path

engine = run_path(str(Path(__file__).with_name("engine.py")))
Engine, D, F = (engine[k] for k in ("Engine", "D", "F"))
states, apply = engine["states"], engine["apply"]
N = 21
FEE = 61
BANK = D * 2**N
C = BANK * (FEE * 1000 - N * 781) // (4 * 10**6)


def prepare(e, m):
    e.start(N, m, FEE, 240 if m <= 3 else 40)
    if m == 1:
        apply(e, 14, F(3, 5), {11: 1630, 12: 1225}, 1)
    if m == 2:
        apply(e, 13, F(4, 5), {9: 400, 10: 1100, 11: 1450, 12: 50}, 2)


def alone(e):
    m = e.m
    v, w = e.order([N - m, m], [0] * ((m + 1) * (N - m + 1)))
    assert not w
    return v


def two_balanced(e, d):
    dims = [N - d, d]
    w = [
        1500000
        if {x + y, x + d - y} <= {11, 12, 13} and 12 in (x + y, x + d - y)
        else 0
        for x, y in states(dims)
    ]
    v, payment = e.order(dims, w)
    return 2 * v + payment


def price(d, b, j, t, k):
    if not j or t not in (10, 11, 12) or k not in (11, 12, 13):
        return 0
    if (d + b) % 2 == 0:
        return 1500000 if (t, k) == (11, 12) else 0
    return 1800000 if (d, b, t) == (0, 1, 11) else 1000000


def mixed_pair(balanced, mixed, d, b):
    dims = [N - 1 - d, d, 1]
    w = [price(d, b, j, x + y, x + d - y + (j ^ b)) for x, y, j in states(dims)]
    v, payment = mixed.order(dims, w)
    w = [price(d, b, j ^ b, x + d - y, x + y + j) for x, y, j in states(dims)]
    u, check = balanced.order(dims, w)
    assert payment == check
    return u + v + payment


def billionths(score):
    return score * 10**9 // BANK


def main():
    with Engine() as balanced, Engine() as mixed:
        singles = []
        for m in range(N + 1):
            e = balanced if m == 0 else mixed
            prepare(e, m)
            singles.append(billionths(C - alone(e)))
        assert len(singles) == 22 and singles[0] > -1020000 and singles[1] > 975000
        assert min(singles[2:]) > 1250000
        assert singles[1] >= 976722 and min(singles[5:]) >= 1953000
        print("Single savings in billionths", *singles)
        close = [billionths(2 * C - two_balanced(balanced, d)) for d in range(19)]
        assert min(close) > -1800000
        prepare(mixed, 1)
        other = [
            billionths(2 * C - mixed_pair(balanced, mixed, d, b))
            for d in range(12)
            for b in (0, 1)
        ]
        assert min(other) > 70000
        print("Two balanced through distance 18", *close)
        print("Mixed through distance 11 with both signs", *other)
        worst = min(
            singles[0] + 3 * singles[1],
            4 * singles[1],
            2 * singles[0] + singles[1] + min(singles[2:]),
            min(close) + 2 * singles[1],
            min(other) + singles[0] + singles[1],
        )
        assert worst > 20000
        print("Minimum whole-tuple saving", worst)
        print(
            "Orderings, active cells, all cells",
            *(
                getattr(mixed, k) + getattr(balanced, k)
                for k in ("orderings", "active", "cells")
            ),
        )


if __name__ == "__main__":
    main()
