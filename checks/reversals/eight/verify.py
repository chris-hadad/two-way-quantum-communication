"""Exact reply bound at eight. Called by the common reversal driver."""

from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
import json
from math import factorial
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Enable assertions.")

HERE = Path(__file__).resolve().parent
PINS = {
    "rates8.txt": "81d686669d3a75209dc78334754133239f58c8d2189c5c3e9e2706ddb96af7d2",
    "angles8.json": "7d0016763e257bee3479d6c1211211e236d36f434f93467b1f6f489968c8bc41",
    "prices8.json": "b69c6a6ef213f9ef0ae39ff9e6d365bae21e6b5cb96021de2f4862385a284724",
}
U = 10**9
D = Q(5, 2) ** 8
H = Q(".016")
NU = Q(".0295")
A0 = Q(".949")
PARALLEL = Q(".019")
FLOOR = Q(".79")
CAP = Q(".58")
GRID = 1 << 16
M = 1 << 96
CORNERS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (Q(".09"), Q(".91"), 0)]
SIMPLE = CORNERS[:3]
JOINT = [
    tuple(CAP * x + (1 - CAP) * y for x, y in zip(a, b))
    for a in SIMPLE
    for b in CORNERS
] + [CORNERS[-1]]


def inputs(folder=HERE):
    out = {}
    for name, digest in PINS.items():
        path = folder / name
        assert path.is_file() and not path.is_symlink()
        data = path.read_bytes()
        assert sha256(data).hexdigest() == digest
        out[name] = data
    return out


def constants():
    # Coefficients used by the C++ exponential table.
    e = sum(Q(1, factorial(k)) for k in range(24))
    assert 271828182845904523 < 10**17 * e
    assert 10**17 * (e + Q(2, factorial(24))) < 271828182845904524
    assert 2 * M < (1 << 31) * factorial(31)
    assert NU * (1 - NU) > Q(".0286")
    a, b = Q(".17176"), Q(".12650")
    assert a * a > NU and b * b > H
    assert (a + b) ** 2 < Q(".09")
    lower = 1 - (2 * a + b) ** 2
    for _ in range(2):
        lower = 1 - NU - (b + NU / 2) ** 2 / lower
    assert lower > A0
    v = H + 1 - A0
    assert v < 1 and PARALLEL * (2 - v) ** 2 > v
    assert Q(".12551") ** 2 > Q(".015752")
    assert (Q(".12551") + NU * Q(".09") / 2) ** 2 < A0 * CAP * NU
    assert Q(1152) / D < 1 and rank(1152) > H
    assert (H - Q(".624") / 64) == Q(".00625") > 8 * Q(".000781")
    assert exp_bounds(-4 * Q(2475, 1000))[1] * (1 - FLOOR) < Q(".00002")
    assert Q(3456, 2) > D > Q(165 * 768, 100)
    assert len(JOINT) == 13 and all(sum(r) == 1 for r in JOINT)


@cache
def exp_bounds(x):
    # Horner with exact x/512 and integer interval endpoints in units 1/M.
    assert -256 <= x <= 4
    n, d0 = x.numerator, x.denominator * 512
    a = b = M
    for k in range(30, 0, -1):
        d = d0 * k
        if n >= 0:
            a, b = M + a * n // d, M - ((-b * n) // d)
        else:
            a, b = M + b * n // d, M - ((-a * n) // d)
    a, b = a - 1, b + 1
    assert 0 < a <= b
    for _ in range(9):
        a, b = a * a // M, -(-(b * b) // M)
    return Q(a, M), Q(b, M)


@cache
def rank(B):
    v = B / D
    assert 0 < v < 1
    return sum((1 - v) ** k / k for k in range(2, 61))


@cache
def envelope(m, s, sign, r, left, right):
    if left == 4 * GRID:
        return Q(".79002")
    low_end, u = sorted([Q(sign * left, GRID), Q(sign * right, GRID)])
    lo = s * m * exp_bounds(low_end)[0] / D
    hi = s * m * exp_bounds(u)[1] / D
    y = max(lo, min(Q(1), hi))
    top = y * exp_bounds(1 - y)[1]
    return FLOOR + exp_bounds(-r * Q(left, GRID))[1] * max(0, top - FLOOR)


def rates(raw):
    rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
    assert len(rows) == len(set(rows)) == 172
    out = []
    for row in rows:
        d, C, B, a, s, q = [Q(i, 10**6) for i in row]
        assert Q(".50") <= s <= Q("1.65") and 1 - B + a > 0
        assert C + a >= 0 and B + C > 1 and C - a >= d > 0 and q > 0
        out.append((d, C, B, s, q))
    return out


def plane(rate, B, m, sign, r, left, right, choice):
    row, de, loc, weight = choice
    assert all(type(t) is int for t in choice) and 0 < weight <= U
    assert 0 < de < 100 and loc == 50 and -2 <= row < len(rate)
    if row >= 0:
        d, C, beta, s, q = rate[row]
        common = H - d + q * envelope(m, s, sign, r, left, right)
    else:
        C = 0
        if row == -1:
            common, beta = H, Q(1)
        else:
            common, beta = H - rank(B), B / D
    t, g = beta - C * PARALLEL, C * (1 + PARALLEL)
    assert t > 0 and g >= 0
    w = t * (t + g) / (t + g * (1 - A0))
    delta = Q(de, 100)
    x = (1 - delta) * A0 * w - g
    assert x >= 0
    z = w * (1 / delta - 1) * NU**2 / 4
    return tuple(weight * u for u in (common + z + g * NU, common + z, common - x * NU))


def keys():
    pairs = {(1, 1)}
    for _ in range(8):
        pairs = {
            (b * d, v * k)
            for b, v in pairs
            for d in range(1, 5)
            for k in range(1, d + 1)
        }
    return {(min(b, 1536), min(3456, max(768, v))) for b, v in pairs if b > 1152}


def continuous(data, report=True):
    scale = rates(data["rates8.txt"])
    prices = json.loads(data["prices8.json"])
    logs = json.loads(data["angles8.json"])
    assert prices["unit"] == U and len(logs) == 1 + len(prices["covers"])
    core = keys()
    assert len(core) == 24
    total = pieces = terms = 0
    tight = Q(1)
    inputs_used = set()
    for idx, group in enumerate(logs):
        down, up = 2600, 2475
        if idx == 0:
            rows, vertices = prices["simple"], SIMPLE
        else:
            cover = prices["covers"][idx - 1]
            rows, vertices = cover["prices"], JOINT
            words = set(t for row in cover["layouts"] for t in row)
            if "1414" not in words:
                down = 2920
            if "1413" not in words:
                up = 2620
        assert len(rows) == len(group)
        named = {(r[0], r[1]) for r in rows}
        assert len(named) == len(rows) and named <= core
        assert idx or named == core
        for target, cert in zip(rows, group, strict=True):
            B, m, *values = target
            assert len(values) == len(vertices)
            assert all(type(i) is int and 0 <= i <= U // 10 for i in target)
            c, v, rd, ru, pos, neg = cert
            assert all(type(i) is int for i in (c, v, rd, ru))
            assert (c, v) == (B, m) and (rd, ru) == (down, up)
            total += 1
            for sign, r, block in ((1, Q(ru, 1000), pos), (-1, Q(rd, 1000), neg)):
                left = 0
                assert len(block) >= 2
                for j, (right, coeff) in enumerate(block):
                    assert type(right) is int and coeff
                    if j == len(block) - 1:
                        assert left == right == 4 * GRID
                    else:
                        assert left < right <= 4 * GRID
                    assert sum(k[-1] for k in coeff) == U
                    planes = [
                        plane(scale, B, m, sign, r, left, right, item) for item in coeff
                    ]
                    inputs_used.update(item[0] for item in coeff)
                    a, b, h = [sum(col) for col in zip(*planes, strict=True)]
                    # A convex combination of planes is still an upper bound
                    # before clipping. The table entries themselves are nonnegative.
                    for value, (x, y, z) in zip(values, vertices, strict=True):
                        gap = (value - (x * a + y * b + z * h)) / U
                        assert gap >= 0, (idx, B, m, sign, left, right, gap)
                        tight = min(tight, gap)
                    pieces += 1
                    terms += len(coeff)
                    left = right
    assert inputs_used == set(range(-2, len(scale)))
    assert (total, pieces, terms) == (108, 3358, 5437)
    if report:
        print(
            "Costs",
            total,
            pieces,
            terms,
            "minimum excess in trillionths",
            int(tight * 10**12),
        )


def layouts(raw):
    prices = json.loads(raw)
    stream = []

    def emit(rows):
        stream.append(str(len(rows)))
        for row in rows:
            stream.append(" ".join(map(str, row)))

    emit(prices["simple"])
    stream.append(str(len(prices["covers"])))
    for cover in prices["covers"]:
        emit(cover["prices"])
        emit(cover["layouts"])
    return "\n".join(stream) + "\n"


def scalars(raw):
    lines = raw.decode().splitlines()
    return str(len(lines)) + "\n" + "\n".join(lines) + "\n"


def run(exe, content, *args, status=0):
    result = subprocess.run([exe, *args], input=content, text=True, capture_output=True)
    assert result.returncode == status, (result.returncode, result.stderr[-800:])
    return result.stdout


def verify_rates(out):
    results = [tuple(map(int, line.split())) for line in out.splitlines()]
    assert len(results) == 172
    for j, (idx, count, depth) in enumerate(results):
        assert idx == j and 0 < count <= 2500000 and depth <= 54
    print(
        "Scalar rows, rectangles, depth",
        len(results),
        sum(x[1] for x in results),
        max(x[2] for x in results),
    )


SUMMARY = "verified 24310 24176 13646 46 493684 62306018700 622516540\n"


def check_summary(text):
    # First maximum in hundredths of a billionth, second in billionths.
    assert text == SUMMARY
    first, second = map(int, text.split()[-2:])
    assert first <= 62400000000 and second <= 624000000


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Supply the executable directory.")
    data = inputs()
    constants()
    work = Path(sys.argv[1])
    price, count = work / "revscalar", work / "revlayout8"
    verify_rates(run(price, scalars(data["rates8.txt"])))
    continuous(data)
    text = run(count, layouts(data["prices8.json"]))
    check_summary(text)
    print(text, end="")
    assert inputs() == data
    print("Eight positions, one-reply refund sum at most .624 in the small-swap case")


if __name__ == "__main__":
    main()
