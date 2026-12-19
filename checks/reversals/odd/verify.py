"""Complete odd-length price and enumeration check. Called by the common reversal driver."""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
import json
import lzma
from pathlib import Path
from runpy import run_path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Enable assertions.")

HERE = Path(__file__).resolve().parent
SCALARS = HERE.parent / "eight/scalars.cpp"
DIGEST = "f4e44518ad68ad027d97d823ece69cc88e57e9c66cc90e77fb716c088ef456f8"
PINS = {
    9: (
        114728,
        "88b00e228fbe372c7c12565743ab7016050afbb60d014ef1217915f2d288b381",
        1846663,
        "8b714911de75bcbb0e27e0484058548c895b2375701555f35248f010c7b23277",
    ),
    11: (
        30676,
        "dd9f82d30544763e5632a07b0f3226b6886c41888845139c1742b93ac559d3ba",
        372023,
        "7d5a5786d79d2fd6f912c4fc9231af76ec4a4f70248bb4a2bb9da303661a935a",
    ),
}
AXES = {
    f"{a}{5 - a}{j}{k}"
    for a in (1, 2)
    for j in range(1, a + 1)
    for k in range(1, 6 - a)
}
Costs = run_path(str(HERE / "prices.py"))["Costs"]


def digest(data):
    return sha256(data).hexdigest()


def decode(n, raw):
    stream = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=2**27)
    size, pin = PINS[n][2:]
    plain = stream.decompress(raw, max_length=size + 1)
    assert stream.eof and not stream.unused_data and len(plain) == size
    assert digest(plain) == pin
    data = json.loads(plain)
    assert set(data) == {"n", "grid", "limit", "rates", "basic", "joint", "extra"}
    assert data["n"] == n
    return data


def read(n, folder=HERE):
    size, pin = PINS[n][:2]
    src = folder / f"cert{n}.json.xz"
    assert src.is_file() and not src.is_symlink() and src.stat().st_size == size
    raw = src.read_bytes()
    assert digest(raw) == pin
    return raw


def modes(layout, mask):
    groups = []
    for i, axis in enumerate(layout):
        code = (max(0, mask) >> (2 * i)) & 3
        if not groups or groups[-1][:2] != [axis, code]:
            groups.append([axis, code, 0])
        groups[-1][2] += 1
    return groups


def canonical(layout):
    choices = [[0] for _ in layout]
    for i, item in enumerate(layout):
        eligible = int(item[0] > item[2]) + 2 * int(item[1] > item[3])
        choices[i] = [k for k in range(4) if (k & eligible) == k]
    for row in product(*choices):
        if all(
            a != b or row[j] <= row[j + 1]
            for j, (a, b) in enumerate(zip(layout, layout[1:]))
        ):
            yield sum(c << (2 * j) for j, c in enumerate(row))


def field(cost, layout, mask, paired):
    runs = modes(layout, mask)
    result = set()
    for counts in product(*(range(k + 1) for _, _, k in runs)):
        B = m = 1
        eligible = hot = 0
        for upper, (code, flags, num) in zip(counts, runs):
            for side, copies in enumerate((num - upper, upper)):
                d, k = int(code[side]), int(code[2 + side])
                B *= d**copies
                m *= k**copies
                eligible += (k < d) * copies
                hot += ((flags >> side) & 1) * copies
        if B < cost.low:
            continue
        if mask == -1 or not cost.left < m < cost.right:
            eligible = hot = -1
        key = (min(B, cost.big), min(cost.right, max(cost.left, m)), eligible, hot)
        result.add((*key, counts) if paired else key)
    return result


def partition(start, stop, spans):
    last = start
    for a, b in sorted(spans):
        assert a == last < b <= stop
        last = b
    assert last == stop


def cover(boxes):
    # All boxes used in the file cover the full rectangle even before sorting.
    for a, b, c, d in boxes:
        assert 0 <= a < b <= 1563 and 1040 <= c < d <= 5000
    ends = sorted({0, 1563} | {x for r in boxes for x in r[:2]})
    for low_end, u in zip(ends, ends[1:]):
        partition(1040, 5000, [(c, d) for a, b, c, d in boxes if a <= low_end < u <= b])


def check_extra(cost, entry, endpoints):
    layout, band, mode, step, pieces = entry
    assert len(layout) == cost.n and all(s in AXES for s in layout)
    assert layout == sorted(layout) and -1 <= mode <= 2 and 0 <= band < 11
    assert all(type(k) is int for k in (band, mode, step))
    assert pieces and 0 <= step <= 500000
    first = layout == ["2323"] * cost.n
    second = layout == ["2322"] + ["2323"] * (cost.n - 1)
    if mode == 2:
        assert cost.n == 9 and "2323" in layout
    if mode == 0:
        assert second and step == 500000
        expected = {0}
    elif step:
        assert mode in (1, 2)
        expected = set(canonical(layout))
    else:
        assert mode in (-1, 2)
        expected = {-1}
    fields = {k: field(cost, layout, k, mode == 2) for k in expected}
    spans = defaultdict(list)
    for mask, box, lo, hi, tag, part, rows in pieces:
        assert all(type(x) is int for x in [mask, lo, hi, tag, part, *box])
        assert mask in expected and (len(box) == 4 if mode == 0 else box == [])
        if tag:
            assert first if tag in (1, 3) else second and tag == 2
        if mode == 2:
            assert not tag
            for r in rows:
                assert len(r) == 8 and all(type(t) is int for t in r[4])
            got = {(*r[:4], tuple(r[4])) for r in rows}
        else:
            got = {tuple(r[:4]) for r in rows}
        assert len(rows) == len(got) and got == fields[mask]
        spans[mask, tuple(box)].append((lo, hi))
        cost.table(rows, lo, hi, tag, part, layout, step, box, paired=mode == 2)
    assert {m for m, _ in spans} == expected
    for intervals in spans.values():
        partition(endpoints[band], endpoints[band + 1], intervals)
    if mode == 0:
        cover([b for _, b in spans])


def continuous(data):
    cost = Costs(data)
    grid = data["grid"]
    assert len(grid) == 12 and grid[0] == 0 and grid[-1] == 64000
    assert all(type(v) is int for v in grid) and all(
        x < y for x, y in zip(grid, grid[1:])
    )
    for i, (a, b) in enumerate(zip(data["basic"], data["joint"], strict=True)):
        for rows in (a, b):
            assert all(row[2:4] == [-1, -1] for row in rows)
            cost.table(rows, grid[i], grid[i + 1], basic=rows is a)
    assert len(data["basic"]) == 11
    for entry in data["extra"]:
        check_extra(cost, entry, grid)
    cost.report()
    return cost


def stream(data):
    lines = []

    def emit(values):
        lines.append(" ".join(map(str, values)))

    def sheet(rows):
        emit([len(rows)])
        for row in rows:
            b, m, a, h = row[:4]
            vals = row[-2]
            if len(row) == 8:
                a, h = sum(x * 10**j for j, x in enumerate(row[4])), -2
            emit([b, m] + ([a, h] if len(vals) == 9 else []) + vals)

    for first, second in zip(data["basic"], data["joint"], strict=True):
        sheet(first)
        sheet(second)
    emit([len(data["extra"])])
    for layout, band, mode, _, pieces in data["extra"]:
        emit([*layout, band, mode, len(pieces)])
        for mask, _, _, _, _, _, table in pieces:
            emit([mask])
            sheet(table)
    return "\n".join(lines) + "\n"


def run(exe, data, code=0):
    result = subprocess.run([str(exe)], input=data, text=True, capture_output=True)
    assert result.returncode == code, (result.returncode, result.stderr[-1000:])
    return result.stdout


def scalar_text(rows):
    return str(len(rows)) + "\n" + "".join(" ".join(map(str, r)) + "\n" for r in rows)


def rates(exe, rows):
    lines = run(exe, scalar_text(rows)).splitlines()
    assert len(lines) == len(rows)
    leaves = depth = 0
    for i, result in enumerate(lines):
        j, v, d = map(int, result.split())
        assert j == i and 0 < v <= 2500000 and 0 <= d <= 54
        leaves += v
        depth = max(depth, d)
    print("Scalar rows, leaves, depth", len(rows), leaves, depth, flush=True)


HEADERS = {
    9: "stages 9 48620 2609324 8744900 26426400 3268910714 41430 138720847 3267547208 669",
    11: "stages 11 167960 19404600 111248480 112312200 13399699479 82093 410548837 13386341964 70",
}
FINER = {9: (799, 691715), 11: (130, 49506)}


def check_summary(data, cost, line):
    assert line == HEADERS[cost.n]
    fields = line.split()
    assert int(fields[-1]) == len(data["extra"])
    assert max(int(fields[6]), int(fields[9])) <= cost.allow[0]


def count_result(data, cost, out):
    records = iter(out.splitlines())
    line = next(records)
    check_summary(data, cost, line)
    print(line, flush=True)
    counts = Counter()
    visits = 0
    tight = {}
    for j, (_, _, mode, _, pieces) in enumerate(data["extra"]):
        for k, (_, _, _, _, tag, part, _) in enumerate(pieces):
            key, case, index, tries, peak = next(records).split()
            assert key == "case" and int(case) == j and int(index) == k
            assert int(tries) > 0 and int(peak) >= 0
            visits += int(tries)
            counts[mode] += 1
            diff = (
                (1000 - part) * cost.allow[0]
                + part * cost.allow[tag]
                - 1000 * int(peak)
            )
            assert diff >= 0, (case, index, diff)
            tight[tag] = min(diff, tight.get(tag, diff))
    assert next(records, None) is None
    assert (sum(counts.values()), visits) == FINER[cost.n]
    print(
        "Finer cases, pieces, visits",
        len(data["extra"]),
        sum(counts.values()),
        visits,
        sorted(counts.items()),
    )
    print("Minimum slack in trillionths", sorted(tight.items()))


def verify(n, work):
    original = read(n)
    assert (
        SCALARS.is_file()
        and not SCALARS.is_symlink()
        and digest(SCALARS.read_bytes()) == DIGEST
    )
    data = decode(n, original)
    rates(work / "revscalar", data["rates"])
    cost = continuous(data)
    out = run(work / f"revodd{n}", stream(data))
    count_result(data, cost, out)
    assert read(n) == original and digest(SCALARS.read_bytes()) == DIGEST
    print("Small endpoint error checked at", n, "flags", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("9", "11"):
        raise SystemExit("Supply length 9 or 11 and the executable directory.")
    verify(int(sys.argv[1]), Path(sys.argv[2]))
