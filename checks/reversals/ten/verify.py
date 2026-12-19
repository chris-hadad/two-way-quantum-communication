"""Full ten-position comparison. The only inputs beyond this folder are the
two pinned arithmetic sources in the eight-position proof."""

from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise SystemExit("Enable assertions.")

HERE = Path(__file__).resolve().parent
EIGHT = HERE.parent / "eight"
PINS = {
    "rates10.txt": "44941b17f451485804345709c8cdf60071254d2689d29f4c30894fba8dd6dac5",
    "angles10.json": "677cedfa7150ea389562218fe87ea2f7e185a14ac29cc1018e3620ae435d98b4",
    "prices10.json": "561745f1e777e82d3185223022eec439bc7c746c4f7a3f74417272761e0ae653",
}
BASE = {
    "scalars.cpp": "f4e44518ad68ad027d97d823ece69cc88e57e9c66cc90e77fb716c088ef456f8",
    "verify.py": "ad1ce33b1f39912c277671355cd6d64e440e4c42785e43abb9b0387f5baf770d",
}


def inputs(folder=HERE):
    all_data = {}
    for root, digests in ((folder, PINS), (EIGHT, BASE)):
        for name, pin in digests.items():
            p = root / name
            assert p.is_file() and not p.is_symlink()
            raw = p.read_bytes()
            assert sha256(raw).hexdigest() == pin
            all_data[name] = raw
    return all_data


inputs()
support = run_path(str(EIGHT / "verify.py"))
exp_bounds = support["exp_bounds"]
scalars = support["scalars"]
run = support["run"]
U = 10**9
D = Q(5, 2) ** 10
H = Q(".022")
NU = Q(".0396")
A0 = Q(".929")
E = Q(".026")
CAP = Q(".61")
GRID = 25 << 16
FLOOR = Q(".79")
UNSPLIT = (0, 100)
CORNERS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def constants():
    support["constants"]()
    a, b = Q(".199"), Q(".14833")
    assert a * a > NU and b * b > H
    assert NU * (1 - NU) > Q(".038")
    assert (a + b) ** 2 < Q(".121")
    lower = 1 - (2 * a + b) ** 2
    for _ in range(2):
        lower = 1 - NU - (b + NU / 2) ** 2 / lower
    assert lower > A0
    j = H + 1 - A0
    assert j < 1 and E * (2 - j) ** 2 > j
    assert Q(".14678") ** 2 > Q(".02154")
    assert (Q(".14678") + Q(".121") * NU / 2) ** 2 < CAP * A0 * NU
    assert 2 * CAP > 1 and 3 * (CAP - Q(".121")) > 1 and 2 * Q(".121") < 1
    assert rank(6912) > H and Q(6912) < D < 10368
    assert Q(165 * 4096, 100) < D < Q(23328, 2)
    assert H - Q("3.628") / 256 == Q(".007828125") > 10 * Q(".000781")


@cache
def rank(B):
    v = B / D
    assert 0 < v < 1
    return sum((1 - v) ** k / k for k in range(2, 61))


def keys():
    pairs = {(1, 1)}
    for _ in range(10):
        pairs = {
            (B * d, m * k)
            for B, m in pairs
            for d in range(1, 5)
            for k in range(1, d + 1)
        }
    return {(min(B, 10368), min(23328, max(4096, m))) for B, m in pairs if B > 6912}


def rates(raw):
    rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
    assert len(rows) == len(set(rows)) == 309
    out = []
    for row in rows:
        d, C, B, a, s, q = (Q(k, 10**6) for k in row)
        assert 1 - B + a > 0 and C + a >= 0 and C + B > 1
        assert C - a >= d > 0 and Q(".50") <= s <= Q("1.65") and q > 0
        out.append((d, C, B, s, q))
    return out


def vertices(interval):
    lo, hi = interval
    assert type(lo) is type(hi) is int and 0 <= lo < hi <= 100
    lo, hi = Q(lo, 100), Q(hi, 100)
    if interval == UNSPLIT:
        return NU, [
            tuple(CAP * x + (1 - CAP) * y for x, y in zip(a, b))
            for a, b in product(CORNERS, repeat=2)
        ]
    assert hi <= CAP or lo >= CAP
    res = []
    for a, b in product(CORNERS, repeat=2):
        if hi <= CAP:
            s, x = a[0], a[2] * lo / hi
        else:
            s = (CAP * a[0] + (hi - CAP) * b[0]) / hi
            x = (CAP * a[2] + (lo - CAP) * b[2]) / hi
        assert min(s, x, 1 - s - x) >= 0
        res.append((s, 1 - s - x, x))
    return NU * hi, res


@cache
def envelope(m, s, sign, down, up, hot, left, right):
    # On a flagged upward side the exponent is minimized at the
    # prescribed minimum displacement, clamped to the test interval.
    if left == 4 * GRID:
        return Q(".79002")
    a, b = Q(left, GRID), Q(right, GRID)
    low_end, u = sorted((sign * a, sign * b))
    lo = s * m * exp_bounds(low_end)[0] / D
    hi = s * m * exp_bounds(u)[1] / D
    r = max(lo, min(Q(1), hi))
    fee = r * exp_bounds(1 - r)[1]
    need = Q(max(0, hot), 25)
    pivot = a if sign < 0 else max(a, min(need, b))
    cost = (up if sign > 0 else down) * pivot + (up + down) * max(
        0, need - max(0, sign * pivot)
    )
    return FLOOR + exp_bounds(-cost)[1] * max(0, fee - FLOOR)


@cache
def fixed(d, C, beta, nu, delta):
    t, gamma = beta - E * C, (1 + E) * C
    assert t > 0 and gamma >= 0
    w = t * (t + gamma) / (t + gamma * (1 - A0))
    x = (1 - delta) * A0 * w - gamma
    assert x >= 0
    z = w * (1 / delta - 1) * nu**2 / 4
    return H - d + z + gamma * nu, H - d + z, H - d - x * nu


def plane(tariffs, B, m, sign, down, up, hot, left, right, nu, item):
    row, de, sym, weight = item
    assert all(type(k) is int for k in item) and 0 < weight <= U
    assert 0 < de < 100 and sym == 50 and -2 <= row < len(tariffs)
    if row >= 0:
        d, C, beta, s, q = tariffs[row]
        add = q * envelope(m, s, sign, down, up, hot, left, right)
    else:
        C, add = 0, 0
        if row == -1:
            d, beta = 0, 1
        else:
            d, beta = rank(B), B / D
    h = fixed(Q(d), Q(C), Q(beta), nu, Q(de, 100))
    assert h[0] >= h[1] >= h[2]
    return tuple(weight * (x + add) for x in h)


def continuous(raw, report=True):
    tariff = rates(raw["rates10.txt"])
    data = json.loads(raw["prices10.json"])
    angle = json.loads(raw["angles10.json"])
    assert data["unit"] == U and len(angle) == 1 + len(data["covers"])
    assert len(data["layouts"]) == 113
    core = keys()
    assert len(core) == 44
    tight = Q(1)
    total = count = terms = 0
    used = set()
    for j, block in enumerate(angle):
        down, up = 2600, 2475
        if not j:
            rows = data["simple"]
            assert {(r[0], r[1]) for r in rows} == core
            nu, axis = NU, CORNERS
        else:
            group = data["covers"][j - 1]
            rows = group["prices"]
            nu, axis = vertices(tuple(group["ratio"]))
            labels = set()
            for index, mask in group["cases"]:
                assert type(index) is type(mask) is int and 0 <= index < 113
                layout = data["layouts"][index]
                assert len(layout) == 10 and all(
                    len(x) == 4 and x.isascii() and x.isdigit() for x in layout
                )
                labels.update(layout)
            if "1414" not in labels:
                down = 2920
            if "1413" not in labels:
                up = 2620
        for row, segment in zip(rows, block, strict=True):
            B, m, a, h, rd, ru, pos, neg = segment
            assert all(type(x) is int for x in segment[:6])
            assert (B, m) in core and (rd, ru) == (down, up)
            assert (a, h) == (-1, -1) or 0 <= h <= a <= 10
            if m in (4096, 23328) or not j:
                assert (a, h) == (-1, -1)
            assert all(type(x) is int for x in row)
            key = [B, m, a, h] if j else [B, m]
            assert row[: len(key)] == key
            values = row[len(key) :]
            assert len(values) == len(axis) and all(0 <= v <= U // 10 for v in values)
            total += 1
            for sign, pts in ((1, pos), (-1, neg)):
                end = 0
                bounded = sign > 0 and h == 0
                cap = a * (GRID // 25) if bounded else 4 * GRID
                assert pts
                for k, (right, coeff) in enumerate(pts):
                    assert type(right) is int and coeff
                    if (not bounded and k == len(pts) - 1) or cap == 0:
                        assert end == right == cap
                    else:
                        assert end < right <= cap
                    assert sum(item[-1] for item in coeff) == U
                    entries = [
                        plane(
                            tariff,
                            B,
                            m,
                            sign,
                            Q(rd, 1000),
                            Q(ru, 1000),
                            h,
                            end,
                            right,
                            nu,
                            item,
                        )
                        for item in coeff
                    ]
                    used.update(item[0] for item in coeff)
                    S, L, X = [sum(col) for col in zip(*entries, strict=True)]
                    for q, (u, v, w) in zip(values, axis, strict=True):
                        diff = (q - (S * u + L * v + X * w)) / U
                        assert diff >= 0, (j, B, m, a, h, sign, k, diff)
                        tight = min(tight, diff)
                    count += 1
                    terms += len(coeff)
                    end = right
                assert end == cap
    assert used == set(range(-2, len(tariff))) and (total, count, terms) == (
        1250,
        30364,
        48268,
    )
    if report:
        print(
            "Terms",
            total,
            count,
            terms,
            "minimum excess in trillionths",
            int(tight * 10**12),
        )


def layouts(data, short=False):
    p = json.loads(data)
    stream = []

    def emit(seq):
        stream.append(str(len(seq)))
        for row in seq:
            stream.append(" ".join(map(str, row)))

    emit(p["simple"])
    if not short:
        emit(p["layouts"])
        stream.append(str(len(p["covers"])))
        for group in p["covers"]:
            stream.append(" ".join(map(str, group["ratio"])))
            emit(group["prices"])
            emit(group["cases"])
    return "\n".join(stream) + "\n"


def parse(text):
    rows = [tuple(map(int, line.split())) for line in text.splitlines()]
    assert len(rows) == 309
    for i, (index, leaves, depth) in enumerate(rows):
        assert i == index and 0 < leaves <= 2500000 and depth <= 54
    print(
        "Scalar rows, rectangles and depth",
        len(rows),
        sum(x[1] for x in rows),
        max(x[2] for x in rows),
    )


def verify(store, work):
    constants()
    scalar, layout = work / "revscalar", work / "revlayout10"
    parse(run(scalar, scalars(store["rates10.txt"])))
    continuous(store)
    out = run(layout, layouts(store["prices10.json"]))
    assert (
        out
        == "verified 92378 91681 584 108885 113 343 8986332 3625883548000 3626997273\n"
    )
    print(out, end="")
    assert store == inputs()
    print("Ten positions, small-swap case at most 3.628")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Supply the executable directory.")
    verify(inputs(), Path(sys.argv[1]))
