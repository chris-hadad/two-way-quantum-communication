"""Full twelve-position comparison. The only inputs beyond this folder are the
two pinned arithmetic sources in the eight-position proof."""

from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from itertools import product
import json
import lzma
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise SystemExit("Enable assertions.")

HERE = Path(__file__).resolve().parent
EIGHT = HERE.parent / "eight"
PINS = {
    "rates12.txt": "1f0125a9bd4e76ae7cc03e73b1ec845bec9e161f9d49eead6c8dabadbb1d01a3",
    "angles12.json.xz": "34f8bed3d17157dff8fda25989f611ea963c9870422ad50663730903bce5cfc6",
    "prices12.json": "20ab041c643b6efd4f7948276e76a17aa2ef1cf253310465d895e3497fc3e9fe",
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
D = Q(5, 2) ** 12
H = Q(".026")
NU = Q(".0471")
A0 = Q(".915")
E = Q(".021")
CAP = Q(".60")
GRID = 25 << 16
FLOOR = Q(".79")
UNSPLIT = (0, 100)
CORNERS = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def constants():
    support["constants"]()
    a, b = Q(".2171"), Q(".16125")
    assert a * a > NU and b * b > H
    assert NU * (1 - NU) > Q(".0448")
    assert (a + b) ** 2 < Q(".144")
    lower = 1 - (2 * a + b) ** 2
    for _ in range(3):
        lower = 1 - NU - (b + NU / 2) ** 2 / lower
    assert lower > A0
    assert Q(".15919") ** 2 > Q(".02534")
    assert (Q(".15919") + Q(".144") * NU * (1 - CAP) / 2) ** 2 < CAP * A0 * NU
    assert 2 * CAP > 1 and 3 * (CAP - Q(".144")) > 1 and 2 * Q(".144") < 1
    j = H + 1 - A0
    assert j == Q(".111") and Q(".94") ** 2 < 1 - j
    assert (H + NU) < Q(".020") * Q("1.94") ** 2 and j < Q(".030") * Q("1.94") ** 2
    assert 1 - NU - (b + NU / 2) ** 2 / A0 > Q(".915")
    assert 1 - A0 < 2 * NU and 1 - NU >= Q(".952")
    assert rank(46656) > H and Q(46656) < D < 62208
    assert Q(165 * 24576, 100) < D < Q(147456, 2)
    assert H - Q("17.02") / 1024 == Q(".00937890625") > 12 * Q(".000781")


def decode(raw):
    item = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=2**27)
    plain = item.decompress(raw, max_length=10346386 + 1)
    assert item.eof and not item.unused_data and len(plain) == 10346386
    assert (
        sha256(plain).hexdigest()
        == "479824824ce98f68e1c2bbaf4738e0d330ef2505fa00f2ba8ae9930fbe77fa13"
    )
    return json.loads(plain)


@cache
def rank(B):
    v = B / D
    assert 0 < v < 1
    return sum((1 - v) ** k / k for k in range(2, 61))


def keys():
    pairs = {(1, 1)}
    for _ in range(12):
        pairs = {
            (B * d, m * k)
            for B, m in pairs
            for d in range(1, 5)
            for k in range(1, d + 1)
        }
    return {(min(B, 62208), min(147456, max(24576, m))) for B, m in pairs if B > 46656}


def rates(raw):
    rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
    assert len(rows) == len(set(rows)) == 328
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
def fixed(d, C, beta, nu, delta, sharp):
    t0 = Q(".020") if sharp else E
    t, gamma = beta - t0 * C, (1 + t0) * C
    assert t > 0 and gamma >= 0
    budget = nu if sharp else NU
    assert 2 * (t + budget * gamma) >= t + (1 - A0) * gamma
    w = t * (t + gamma) / (t + gamma * budget)
    assert (A0 - budget) * w >= gamma
    if sharp:
        assert (1 - delta) * A0 * w - gamma >= Q(".030") * C
        x = (1 - delta) * (1 - nu) * w - gamma
    else:
        assert (1 - delta) * (A0 - NU) * w - gamma >= Q(".035") * C
        x = (1 - delta) * Q(".952") * w - gamma
    assert x >= 0
    z = w * (1 / delta - 1) * nu**2 / 4
    return H - d + z + gamma * nu, H - d + z, H - d - x * nu


def plane(tariffs, B, m, sign, down, up, hot, left, right, nu, sharp, item):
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
    h = fixed(Q(d), Q(C), Q(beta), nu, Q(de, 100), sharp)
    assert h[0] >= h[1] >= h[2]
    if sharp and row >= 0:
        return tuple(
            weight * (H + Q("1.012") * (u + add - H) + Q(".000072")) for u in h
        )
    return tuple(weight * (u + add) for u in h)


def continuous(raw, report=True):
    tariff = rates(raw["rates12.txt"])
    data = json.loads(raw["prices12.json"])
    angle = decode(raw["angles12.json.xz"])
    assert data["unit"] == U and len(angle) == 1 + len(data["covers"])
    assert len(data["layouts"]) == 561
    core = keys()
    assert len(core) == 49
    tight = Q(1)
    total = count = terms = 0
    used = set()
    for j, block in enumerate(angle):
        envelope.cache_clear()
        exp_bounds.cache_clear()
        down, up = 2600, 2475
        sharp = False
        if not j:
            rows = data["simple"]
            assert {(r[0], r[1]) for r in rows} == core
            nu, axis = NU, CORNERS
        else:
            group = data["covers"][j - 1]
            rows = group["prices"]
            sharp = group.get("sharp", False)
            assert type(sharp) is bool
            nu, axis = vertices(tuple(group["ratio"]))
            labels = set()
            for index, mask in group["cases"]:
                assert type(index) is type(mask) is int and 0 <= index < 561
                layout = data["layouts"][index]
                assert len(layout) == 12 and all(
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
            assert (B, m) in core and 2600 <= rd <= down and 2475 <= ru <= up
            assert (a, h) == (-1, -1) or 0 <= h <= a <= 12
            if m in (24576, 147456) or not j:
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
                            sharp,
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
        5346,
        192371,
        367665,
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
    assert len(rows) == 328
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
    scalar, layout = work / "revscalar", work / "revlayout12"
    parse(run(scalar, scalars(store["rates12.txt"])))
    continuous(store)
    out = run(layout, layouts(store["prices12.json"]))
    assert (
        out
        == "verified 293930 194744 293369 561 338590574 662 532 29 1526 3626168 17019703016000 17013274762\n"
    )
    print(out, end="")
    assert store == inputs()
    print("Twelve positions, small-swap case at most 17.02")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Supply the executable directory.")
    verify(inputs(), Path(sys.argv[1]))
