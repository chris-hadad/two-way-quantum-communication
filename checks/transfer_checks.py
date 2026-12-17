"""Direct geometry, rank-normalization and slope tests."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

check = run_path(str(Path(__file__).with_name("transfer.py")))
ceil = check["ceil"]


def reference(x, y, a, b, price):
    """Compare every pure choice and mixture of two pure choices."""
    G = len(x)
    k = a+b
    out = []
    for i in range(G):
        t = G-i
        pts = []
        for s, z in enumerate(x):
            u = a*max(0, s-i-1)
            for start_index, w in enumerate(y):
                v = b*max(0, start_index-i-1)
                pts.append((u+v, G*(a*z+b*w)-price*k*u))
        best = max(ceil(r, k*G) for c, r in pts if c <= t)
        for c, r in pts:
            if c >= t:
                continue
            for d, s in pts:
                if d > t:
                    best = max(best, ceil((d-t)*r+(t-c)*s, (d-c)*k*G))
        out.append(best)
    return out


def slopes():
    count = 0
    for x in product((0, 3, 11), repeat=4):
        for y in ((0, 7, 9, 10), (3, 2, 1, 11), (9, 8, 7, 1), x):
            for a, b in ((1, 1), (2, 3), (11, 2), (13, 2)):
                for price in (0, 1, 5, 23):
                    direct = reference(x, y, a, b, price)
                    fast = check["linear_two"](x, y, a, b, price)
                    assert all(u <= v <= u+2*len(x)
                               for u, v in zip(direct, fast, strict=True))
                    count += 1
    print("Direct charged-hull comparisons", count)


def components():
    # Low three bits encode balanced directions. Each of five registers
    # can forbid neither choice, high, low or both. The latter gives zero.
    count = 0
    for low, high in product(range(32), repeat=2):
        passed = [int(not (p & high or (31-p) & low)) for p in range(32)]
        for i, v in enumerate(passed):
            gain = sum(max(0, passed[i ^ b]-v) for b in (1, 2, 4) if b & i)
            for j, w in enumerate(passed):
                if not (i & 7 & ~j):
                    assert gain <= 1-w
                    count += 1
    print("Component transfers", count)
    # Physical product laws. Restrict one high endpoint to a fixed name.
    # All other endpoints are uniform over their full cut sides.
    for bit, width in ((8, 4), (1, 3)):
        xi = [F(1, width) if p & bit else F(1) for p in range(32)]
        i, j = 31, 31 ^ bit
        assert xi[j]-xi[i] > 1-xi[j]


def normalization():
    for n in check["ROWS"]:
        _, _, _, unit, goal, _, saving = check["constants"](n)
        r = n-2
        for t in (11, 12, 13):
            # Pick the balanced superset first or last, then the retained
            # singleton. Each pair contributes one unit either way.
            assert 2*comb(r, t)*comb(r-t, 14-t) == 2*comb(r, 14)*comb(14, t)
            source = F(comb(r, t), comb(n, t+2))
            assert check["scaled_price"](n, t, 2, 500)*source == F(unit, 2000)
        target = F(2*comb(r, 14), comb(n, 15))
        assert check["scaled_price"](n, 14, 1, 1500)*target == F(3*unit, 2000)
        raw1 = check["one"](n, transfer=False)
        raw2 = check["two"](n, transfer=False)
        assert (goal-min(raw1, raw2))*10**6 < unit*saving
        print("Without transfers, n, savings in billionths",
              n, *((goal-x)*10**9//unit for x in (raw1, raw2)))


if __name__ == "__main__":
    components()
    slopes()
    normalization()
