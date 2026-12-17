"""Geometry and adverse checks for the 23-step mixed comparison."""

from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

here = Path(__file__).resolve().parent
proof = run_path(str(here / "mixed_23.py"))
N, unit, goal, micro, transfer = (
    proof[k] for k in ("N", "unit", "goal", "micro", "transfer")
)


def fails(call, *args):
    try:
        call(*args)
    except (AssertionError, ValueError):
        return
    raise AssertionError("Accepted a broken input")


def geometry():
    # Partition the coordinates by which center differs alone.
    recovered = set()
    for a in range(N + 1):
        for b in range(N - a + 1):
            for c in range(N - a - b + 1):
                recovered.add(tuple(sorted((a + b, a + c, b + c))))
    assert len(recovered) == 514 and recovered == proof["triples"]()
    assert (0, 0, 0) in recovered and (0, N, N) in recovered
    assert (13, 14, 19) in recovered and (13, 14, 21) not in recovered
    assert (3, 13, 15) not in recovered
    dummy = {d: goal for d in range(21)}
    proof["cover"](recovered, dummy)
    fails(proof["cover"], recovered - {(0, 0, 0)}, dummy)
    fails(proof["cover"], recovered, dict(list(dummy.items())[:-1]))


def adverse():
    source = (here / "mixed_fees_23.json").read_bytes()
    table = proof["read_prices"](source)
    fails(proof["read_prices"], source[:-1])
    fails(proof["fees"], 3, table[3][3:])
    assert len(proof["read_prices"](source)) == 21
    # Keep the constants and grids but remove the transfers.
    x = transfer["one"](N, 4096, False)
    y = transfer["two"](N, 512, False)
    assert x > goal and y > goal - 1277 * micro
    print(
        "Savings without transfer, lower billionths",
        *((goal - s) * 10**9 // unit for s in (x, y)),
    )
    # The first price search used a grid too coarse for the short target.
    d = 12
    small = proof["end"](d, 512, table[d][2:])
    assert small > goal + 211 * micro
    print("Coarse distance-12 excess, lower billionths", (small - goal) * 10**9 // unit)


if __name__ == "__main__":
    geometry()
    adverse()
