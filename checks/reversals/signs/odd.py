"""Nine and eleven. Keep the signed charge on both projection and merged cells."""

from fractions import Fraction as Q
from functools import cache
from math import factorial, isqrt
from pathlib import Path
from runpy import run_path
import subprocess

from sizes import sweep, window

if __name__ == "__main__" or not __debug__:
    raise SystemExit("Use python3 -IBS verify.py DIRECTORY")

HERE = Path(__file__).resolve().parent
PHASE = run_path(str(HERE.parents[1] / "projections.py"))
S = 10**9
# n, leading mass h, residual s in millionths, then the two branch
# bounds in billionths. Either P >= h+s or L >= h suffices.
CASES = ((9, 31500, 22000, 2965327608, 2968315465), (11, 24500, 14500, 13211688369, 13135932180))
RAW = (HERE.parent / "ten/rates10.txt").read_text(encoding="ascii").splitlines()
ROWS = [tuple(map(int, r.split())) for r in RAW] + [(0, 0, 10**6, 0, 10**6, 0)]


def up(a, b):
    return -(-a // b)


def fee(n):
    return 35000000 if n == 9 else 36000000


def coefficients():
    assert PHASE["D"] == S * 1000
    for row in PHASE["PLANES"]:
        u, c, d = (up(t, 1000) for t in row)
        assert u >= 0 and d >= 0
        if c < 0:
            assert c * c <= 4 * u * d
        yield u, c, d


PLANES = tuple(coefficients())
assert len(PLANES) == 139


@cache
def affine(n, a, b, grid, target):
    # Volume ratio a/b. The two affine coefficients are in units 1/S.
    # Choose one affine price before looking at either parity.
    H = fee(n)
    positive = [(H - S + u + up(d * a, b), c, u) for u, c, d in PLANES if c >= 0]
    negative = [(H - S + u + up(d * a, b), c, (3 * u) // 4) for u, c, d in PLANES if c < 0]
    data = []
    root = isqrt(S * S * a // b) + 1
    low = 0
    for i in range(grid):
        high = isqrt(S * S * (i + 1) * a // (b * grid))
        if S * i > H * grid:
            denom = isqrt(S * S * i // grid) + isqrt(S * (S * i - grid * H) // grid)
            lag = up(root * S, denom)
        else:
            lag = None
        best = (10**30,)
        for t, c, u in positive:
            v = t + up(c * (high + 1), S)
            best = min(best, (v * S - target * u, v, u))
        for t, c, u in negative:
            w = 0 if lag is None else max(0, u + c * lag // S)
            v = t + up(c * low, S)
            best = min(best, (v * S - target * w, v, w))
        _, v, w = best
        assert w >= 0 and v <= H
        data.append((v, w))
        low = high
    return data


def fields(n, j, grid, h, s, active):
    yield f"{n} {j} {grid} {int(active)}"
    for a in range(n - j + 1):
        for b in range(j + 1):
            x = Q(2 ** (n - j - a + n) * 3**a * 4**b, 5**n)
            if x <= Q(72, 100):
                assert (1 - x) ** 2 / 2 > Q(fee(n), S)
                yield "0"
                continue
            table = affine(n, x.numerator, x.denominator, grid, h if active else 21000000)
            yield "1"
            for m in [h] if active else [0, h, s, h + s]:
                yield " ".join(str(max(0, v - w * m // S)) for v, w in table)


def legal(n, j, active):
    def marked(m):
        for a in range(m + 1):
            for b in range(m - a + 1):
                for c in range(m - a - b + 1):
                    yield (m - a - b - c, a, b, c)

    count = 0
    for x in marked(n - j):
        for y in marked(j):
            A, B, C = (a + b for a, b in zip(x[1:], y[1:]))
            if active:
                count += 2 * int(A == 2 and B + C == 0)
            elif A + C and B + C and (A + C) % 2 == (B + C) % 2 == 0:
                count += 4 if A + B else 2
    return count


def bounds(binary, row):
    n, h, s, budget, _ = row
    assert 0 < s <= h and h + s == (53500 if n == 9 else 39000)
    ceilings = []
    # Entries by merger capacities (1,16),(4,4),(2,12),(3,8),(4,9),(6,6).
    leading = [0] * 6
    for j in range(n + 1):
        grid = 128 if j <= 1 else 64
        if j == 2:
            grid = 512 if n == 9 else 256
        instructions = list(fields(n, j, grid, h * 1000, s * 1000, False))
        instructions.extend(fields(n, j, 256, h * 1000, s * 1000, True))
        text = subprocess.check_output([binary], text=True, input="\n".join(instructions) + "\n")
        a, b = [list(map(int, t.split())) for t in text.splitlines()]
        assert len(a) == 2 and len(b) == 8 and b[-2] == 0
        assert a[-1] == legal(n, j, False) and b[-1] == legal(n, j, True)
        ceilings.append(a[0])
        for sign in range(2):
            for marked in range(3):
                k = 2 * (2 - marked) + sign
                leading[k] = max(leading[k], b[sign * 3 + marked])
    print("Dispersed", n, h, s, ceilings, flush=True)
    print("Active", n, h, leading, flush=True)
    assert ceilings[2] == max(ceilings) == budget
    return leading


def check_scalar(exe):
    # The scalar kernel starts its exponential enclosures with these
    # two consecutive integer bounds on e * 10^17.
    assert len(RAW) == 309
    e = sum(Q(1, factorial(j)) for j in range(24))
    assert 271828182845904523 < e * 10**17 < (e + Q(2, factorial(24))) * 10**17 < 271828182845904524
    data = "\n".join([str(len(RAW))] + RAW) + "\n"
    lines = subprocess.check_output([exe], input=data, text=True).splitlines()
    assert len(lines) == len(RAW)
    count = 0
    for i, t in enumerate(lines):
        j, q, depth = map(int, t.split())
        assert i == j and q > 0 and 0 < depth <= 54
        count += q
    assert count == 62989853
    print("Angular checks", len(lines), count, flush=True)


def ceil(x):
    return -(-x // 1)


def upper_root(x):
    return Q(isqrt(int(x * S * S)) + 1, S)


def angles(n, nu):
    H = Q(fee(n), S)
    sq, err = upper_root(H), upper_root(nu)
    assert (sq + err) ** 2 < Q(1, 2)
    a = 1 - (sq + 2 * err) ** 2
    assert a > 0 and 1 - nu - (sq + nu / 2) ** 2 / a > Q(9, 10)
    lower = 1 - nu - (sq + nu / 2) ** 2 / Q(9, 10)
    eps = Q(".028")
    t = H + 1 - lower
    assert Q(".945") ** 2 < 1 - t and t < eps * Q("1.945") ** 2
    return lower, eps


def planes(n, nu):
    a, eps = angles(n, nu)
    H = fee(n)
    for d, C, B, _, s, q in ROWS:
        T, G = B - eps * C, (1 + eps) * C
        assert T > 0
        w = T * (T + G) / (T + (1 - a) * G)
        for step in (25, 50, 80, 100, 140, 180, 230, 300, 400, 500, 600, 700):
            delta = Q(step, 1000)
            X = a * w * (1 - delta) - G
            if X < 0:
                continue
            Z = w * (1 / delta - 1) * nu * nu / 4
            row = [H - 1000 * d + ceil(1000 * v) for v in (Z + G * nu, Z, -X * nu, 0)]
            yield s, q, *row


def table(n, nu, weight, grid):
    pool = list(planes(n, nu))
    scales = sorted({s for s, *rest in pool})
    # Strict improvement preserves the earliest scalar row and smaller delta.
    for i in range(3 * grid + 1):
        F = {s: ceil(S * window(s, i, grid)) for s in scales}
        best = 10**20
        for s, q, A, B, C, D in pool:
            v = (F[s] * q + 999999) // 1000000
            a, b, c, d = max(0, A + v), max(0, B + v), max(0, C + v), max(0, D + v)
            score = weight * a + 10 * b + 8 * c + 4 * d
            if score < best:
                best, data = score, (a, b, c, d)
        yield i, data


def merged(binary, n, million, weight):
    nu = Q(million, 10**6)
    grid = 320
    print("Inactive", n, million, weight, flush=True)
    return sweep(binary, n, grid, table(n, nu, weight, grid))


def combine(binary, row, active):
    n, h, s, _, budget = row
    H = Q(fee(n), S)
    # Below the cutoff use the light allowance on the merged half.
    # Above it also apply the parity saving to the active half.
    if n == 11:
        cutoff = Q(".0089")
        small = (9000, 16)
        large = (15000, 12)
    else:
        cutoff = Q(".004")
        small = (5000, 12)
        large = (22600, 14)
    lead = Q(h, 10**6)
    r = Q(s, 10**6)
    assert cutoff < r < lead and r < Q(".035")
    small_box = max(
        min(4**i * 3**j * 2 ** (n - m - j), 4 ** (m - i) * 3 ** (n - m - j) * 2**j)
        for m in range(n + 1)
        for i in range(m + 1)
        for j in range(n - m + 1)
    )
    assert small_box == (2592 if n == 9 else 15552) and small_box <= Q(".72") * Q(5, 2) ** n
    for x, (m, _) in [(cutoff, small), (r, large)]:
        u = Q(m, 10**6)
        assert 0 < u < Q(1, 2) and u * (1 - u) > x
    lo = merged(binary, n, *small)
    hi = merged(binary, n, *large)
    w = H - sum((2 * lead) ** k / (2 * k) for k in range(1, 10))
    assert w > 0
    full = ceil(S * 2 ** (n - 2) * w)
    part = ceil(S * 2 ** (n - 2) * (w - min(cutoff, w) / 2))
    costs = [
        max(x + min(z, full), y + min(z, part)) for x, y, z in zip(lo, hi, active, strict=True)
    ]
    print("Combined", row, full, part, costs, flush=True)
    expected = (
        [2968315465, 2266224525, 2630882697, 2500566232, 2763644679, 2957807377]
        if n == 9
        else [10417814719, 11065828524, 10896832831, 11225798716, 12418464609, 13135932180]
    )
    assert costs == expected and max(costs) == budget


def direct(exe, grid):
    # A full 9-bit cube. Each of the four cost fields is independent of
    # the projection bin in the first control. In the second, a fixed
    # mixture of subcube indicators supplies the actual projection bins.
    n, j = 9, 2
    masks = [a for a in range(1, 512) if a.bit_count() % 2 == 0]
    z = [
        sum(
            w
            for w, r, s in ((2, 0, 0), (1, 9, 16), (2, 64, 1), (2, 128, 96))
            if (i & r) == r and not (i & s)
        )
        for i in range(512)
    ]
    table = {}
    commands = []
    for active in (False, True):
        commands.append(f"9 2 {grid} {int(active)}")
        for a in range(8):
            for b in range(3):
                commands.append("1")
                for p in [1] if active else range(4):
                    values = [
                        1000 * ((120 * a + 297 * b + 151 * p + 53 * k + 19 * a * b * p + 17) % 359)
                        for k in range(grid)
                    ]
                    commands.append(" ".join(map(str, values)))
                    table[a, b, p] = values
    data = subprocess.check_output([exe], input="\n".join(commands) + "\n", text=True)
    main, active = [tuple(map(int, v.split())) for v in data.splitlines()]
    # Indicator expansion on two binary events, using the direct sums
    # of each Walsh coefficient over all labelled orientations.
    v = [
        [
            table[(i % 128).bit_count(), (i >> 7).bit_count(), p][min(grid - 1, grid * z[i] // 7)]
            for i in range(512)
        ]
        for p in range(4)
    ]
    walsh = {
        k: [sum((-1 if (k & i).bit_count() % 2 else 1) * x for i, x in enumerate(col)) for col in v]
        for k in masks + [0]
    }
    best = 0
    lead = [0] * 6
    for a in masks:
        for u in (-1, 1):
            if a.bit_count() == 2:
                t = (a >> 7).bit_count() + 3 * (u < 0)
                lead[t] = max(lead[t], (walsh[0][1] - u * walsh[a][1]) // 2)
            for b in masks:
                for w in (-1, 1):
                    if a == b and u == w:
                        continue
                    value = 0
                    for p in range(4):
                        f = u * (-1 if p & 1 else 1)
                        g = w * (-1 if p & 2 else 1)
                        value += (
                            walsh[0][p]
                            + f * walsh[a][p]
                            + g * walsh[b][p]
                            + f * g * walsh[a ^ b][p]
                        )
                    assert value % 4 == 0
                    best = max(best, value // 4)
    assert best <= main[0] and all(a <= b for a, b in zip(lead, active[:6], strict=True))
    assert (best, main[0]) == ((110612000, 110612001) if grid == 1 else (104165000, 173839408))
    if grid == 1:
        # At most one unit of upward error per transition.
        assert main[0] - best <= n and all(
            b - a <= n for a, b in zip(lead, active[:6], strict=True)
        )
    assert main[1] == legal(n, j, False) and active[7] == legal(n, j, True)
    print("Full labelled cube", grid, best, main[0], lead, active[:6])


def adverse():
    # At w=0 a negative-slope plane cannot retain the proposed
    # 3u/4 loss payment without also changing the linear term.
    u, c, d = next((u, c, d) for u, c, d in PLANES if c < 0)
    y = Q(-c, 2 * u)
    assert u * y * y + c * y + d < 3 * u * y * y / 4
    for v in (Q(0), Q(1, 3), Q(1, 2), Q(3, 4), Q(1)):
        assert u * y * y + c * y * v + d >= 3 * u * y * y * (1 - v * v) / 4
    # A partial leading atom must leave a nonzero active allowance.
    for n, h, s, _, _ in CASES:
        x = Q(h, 10**6)
        assert x / (1 - 2 * x) < Q(fee(n), S)
        assert h > s
    print("Negative-plane and partial-atom controls passed")


def verify(folder):
    cube = folder / "revproject"
    check_scalar(folder / "revscalar")
    adverse()
    direct(cube, 1)
    direct(cube, 13)
    for row in CASES:
        combine(folder / "revmerge", row, bounds(cube, row))
