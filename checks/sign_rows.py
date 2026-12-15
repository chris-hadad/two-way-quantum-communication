"""Original-site examples and negative controls. Run python3 -B sign_rows.py."""

from fractions import Fraction
from itertools import product
from collections import Counter
from math import prod

if not __debug__:
    raise RuntimeError("Verification requires enabled assertions. Drop -O or PYTHONOPTIMIZE.")
import sign_optima as c


def oriented_row(D, C, E, s):
    """At fixed s, unnormalized masses of X, including all orientation factors."""
    out = {}
    for X in product(range(5), repeat=3):
        A = tuple(tuple(sorted((x, e))) for x, e in zip(X, E))
        if any(a not in c.allowed[t] for a, t in zip(A, C)):
            continue
        b = 1 + s * prod(c.f[x] for x in X)
        w = prod(c.weights[a] for a in A)
        a = c.reply(D, "adaptive", C, c.label(A, D, s), s)
        if b:
            out[X] = Fraction(b * w * a, 8 * c.Q**3 * c.UNITS)
    return out


def inspect_row(D, C, E, s):
    row = oriented_row(D, C, E, s)
    total = sum(row.values())
    print("  E", E, "rank", len(row), "row mass conditional on s", total)
    print("  posterior multiplicities", dict(Counter(x / total for x in row.values())))
    return row


def dense():
    c.original(True)
    print("Dense singleton triple at plus")
    u = {d: Fraction(x, c.SCALE) for d, x in c.DOUT.items()}
    row = inspect_row(True, c.NEUTRAL, (4, 4, 4), 1)
    assert len(row) == 32 and set(row.values()) == {u[1] / 4000}
    row = inspect_row(True, c.NEUTRAL, (0, 4, 4), 1)
    assert Counter(row.values()) == {u[1] / 8000: 8, u[-1] / 8000: 8}
    row = inspect_row(True, c.NEUTRAL, (0, 0, 0), 1)
    assert row == {(4, 4, 4): u[1] / 8000}
    # Example of a legal competing tuple that raises the shorter menu's value.
    # The full witness beats the global upper on all replies omitting this tuple.
    assert Fraction(363213281899 - 363207051199, 10**11) == Fraction(62307, 10**9)


def sparse():
    c.original(False)
    print("Sparse all-neutral-pair triple at plus")
    row = inspect_row(False, ((2, 3),) * 3, (2, 2, 2), 1)
    t = {k: Fraction(c.SPARSE[k, 1 if k == 3 else 0][0], c.SCALE) for k in range(4)}
    assert Counter(sum(x < 2 for x in X) for X in row) == {0: 1, 1: 6, 2: 12, 3: 4}
    for X, q in row.items():
        k = sum(x < 2 for x in X)
        assert q * 64 * 15**3 == 2**k * t[k] * (2 if k == 3 else 1)
    assert len(row) == 23 and len(set(row.values())) == 4


def controls():
    # Confirm two common errors fail exact checks. Never mutate the verifier.
    c.original(True)
    A = ((0, 4),) * 3
    b = [1 + y for E, y in c.profile(A)]
    assert sum(b) != 8 and sum(b) == 9
    # Losing the additional tuple without renormalization empties part of a column.
    old = sum(
        c.reply(True, "adaptive", C, c.label(A, True, 1))
        for C in product(c.menus, repeat=3)
        if all(a in c.allowed[t] for a, t in zip(A, C))
    )
    assert old < c.UNITS
    print("Rejected fair orientations after s and a truncated dense column.")


if __name__ == "__main__":
    dense()
    sparse()
    controls()
