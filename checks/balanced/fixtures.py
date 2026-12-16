"""Small acceptance, rejection, and directed point controls for ball.cpp."""
import decimal
import itertools
import random
import re
import subprocess
import sys
from decimal import Decimal as D

decimal.getcontext().prec = 90
M = 10**10
Q = 1 << 61
LIMIT = 1 << 56
GROUPS = {"A": "00111", "B": "00122", "U": "00000"}


def encode(rows):
    return str(len(rows)) + "\n" + "".join(" ".join(map(str, v)) + "\n" for v in rows)


def run(mode, data, status, *options):
    p = subprocess.run([sys.argv[1], mode, *map(str, options)], input=data, text=True,
                       capture_output=True, timeout=15)
    assert p.returncode == status, (options, p)
    whole = f"COVERED d=2 mode {mode} (conditional on prices and symmetries)"
    if status or "--point" in options:
        assert "COVERED d=" not in p.stdout, p
    else:
        assert p.stdout.splitlines()[-1] == whole, p
    if status == 1:
        assert "UNRESOLVED" in p.stderr, p
    if status == 2:
        assert p.stdout.splitlines()[-1] == "UNCOVERED" and " ray " in p.stdout, p
    if not status and "--point" in options:
        assert p.stdout.splitlines()[-1] == "POINT ONLY", p
    return p.stdout


def controls():
    # U can move the zero to any leading site. A and B cannot. Site 2
    # can receive site 4's zero in A but stays fixed in B.
    for row, success in [((1, 1, 1, 1, 0), "U"), ((1, 0, 1, 1, 0), "AU"),
                         ((1, 0, 0, 1, 1), "AU"), ((1, 0, 0, 1, 0), "ABU")]:
        for mode in GROUPS:
            run(mode, encode([row]), 0 if mode in success else 2)
    run("B", "1\r\n+0 0 0\t0 0\r\n", 0)
    run("B", encode([(-100*M,)*5]), 0)
    run("B", encode([(100*M,)*5]), 2)
    r = (-2*M, -2*M, 2*M, 2*M, 2*M)
    out = run("B", encode([r, tuple(-x for x in r)]), 0)
    assert "leaves 1 " in out and "mixed 1 " in out

    # Each singleton can have price 0, the rest price c. The critical
    # c is exactly 2 ln(1+sqrt(2)), with equality at the uniform pair.
    c = int(2*M*(1+D(2).sqrt()).ln())

    def family(mode, price):
        return [tuple(0 if j == i else price for j in range(5))
                for i in {"A": (1, 4), "B": (1, 2, 4), "U": (4,)}[mode]]

    for mode in GROUPS:
        run(mode, encode(family(mode, c)), 0)
        run(mode, encode(family(mode, c+1)), 2)
    b = family("B", c)
    run("B", encode(b), 1, "--limit", 1)
    run("B", encode(b[:1]+b[2:]), 2)
    run("B", encode(b).replace("3\n", "4\n", 1), 1)
    # All five original vertices pass, but the ray e0 + e2 fails.
    x = 4*M
    hole = [(0, M, x, x, x), (x, x, 0, x, x), (x, x, x, 0, M)]
    out = run("B", encode(hole), 2)
    assert int(re.search(r"steps (\d+)", out)[1]) > 1
    run("B", encode(hole), 2, "--point", 0, 1, 1, 0, 0)

    for text in ("", "0\n", "-1\n", "1\n0 0 0 0\n", "1\n0 0 0 0 0",
                 "2\n0 0 0 0 0\n", "1\n0 0 0 0 0\n\n", "1\n0 0 0 0 0 0\n",
                 "1\n0 0 0 0 +-1\n", "1\n0 0 0 0 0.0\n", "1\n0 0 0 0 0\0\n",
                 "1\n0 0 0 0 9223372036854775808\n", "1\n0 0 0 0 -1000000000001\n"):
        run("B", text, 1)
    for mode in ("X", "AB", ""):
        run(mode, encode(b), 1)
    for ray in ((0,)*5, (-1, 1, 1, 1, 1), (LIMIT, 1, 0, 0, 0)):
        run("B", encode(b), 1, "--point", *ray)
    # The true margin is tinier than the integer enclosure.
    run("B", encode([(0, 100*M, 0, 0, 0)]), 1, "--point", LIMIT-1, 1, 0, 0, 0)


def points():
    rng = random.Random(314159)
    count = 0
    for mode, groups in GROUPS.items():
        perms = [p for p in itertools.permutations(range(5))
                 if "".join(groups[j] for j in p) == groups]
        assert len(perms) == {"A": 12, "B": 4, "U": 120}[mode]
        rays = [(0, 1, 0, 0, 0), (0, 0, 5, 4, 0), (1,)*5, (1, LIMIT-1, 0, 0, 0)]
        rays += [tuple(rng.randint(0, LIMIT//5) for _ in range(5)) for _ in range(12)]
        for k, ray in enumerate(rays):
            lo, hi = [(2*M, 100*M), (-100*M, 100*M), (-M, 3*M)][k % 3]
            rows = [tuple(rng.randint(lo, hi) for _ in ray) for _ in range(5)]
            norm = D(sum(x*x for x in ray)).sqrt()
            margins, scaled = [], []
            for v in rows:
                a = [(-D(t)/(2*M)).exp() for t in v]
                dot, p = max((sum(x*a[j] for x, j in zip(ray, p)), p) for p in perms)
                b = min([0] + [v[j] for x, j in zip(ray, p) if x])
                margins.append(dot-norm)
                scaled.append((dot-norm)*(D(b)/(2*M)).exp()/sum(ray))
            out = run(mode, encode(rows), 2 if max(margins) < 0 else 0, "--point", *ray)
            m = re.search(r"scaled margin \[(-?\d+), (-?\d+)\] / (\d+)", out)
            low, high, unit = map(int, m.groups())
            assert unit == Q and low <= max(scaled)*Q <= high and high-low < 1000, out
            count += 1
    return count


if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("usage: python3 -B fixtures.py EXECUTABLE")
    controls()
    print(f"Ball controls passed, including {points()} directed point checks.")
