"""Adverse and cold-start tests for the odd-length certificates."""

from copy import deepcopy
import lzma
from pathlib import Path
from runpy import run_path
import sys
import tempfile

if not __debug__ or len(sys.argv) != 1:
    raise SystemExit("Run python3 -IBS controls.py with assertions and no arguments.")

HERE = Path(__file__).resolve().parent
v = run_path(str(HERE / "verify.py"))
Costs = v["Costs"]


def reject(fn, *args, **kw):
    try:
        fn(*args, **kw)
    except (ValueError, AssertionError, lzma.LZMAError):
        return
    raise AssertionError("incorrect data accepted")


def summaries(n, data):
    cost = Costs(data)
    test = v["check_summary"]
    good = v["HEADERS"][n]
    test(data, cost, good)
    reject(test, data, cost, good.rsplit(" ", 2)[0])
    for index in (2, 6, 9, 10):
        fields = good.split()
        fields[index] = str(cost.allow[0] + 1 if index in (6, 9) else 0)
        reject(test, data, cost, " ".join(fields))
    reject(test, {"extra": data["extra"][:-1]}, cost, good)
    if n == 9:
        eight = run_path(str(HERE.parent / "eight/verify.py"))
        text, check = eight["SUMMARY"], eight["check_summary"]
        check(text)
        reject(check, text.rsplit(" ", 2)[0] + " ")
        reject(check, text.replace("62306018700", "62400000001"))
        reject(check, text.replace("622516540", "624000001"))


def damaged(n):
    read = v["read"]
    decode = v["decode"]
    raw = read(n)
    with tempfile.TemporaryDirectory() as td:
        folder = Path(td)
        path = folder / f"cert{n}.json.xz"
        reject(read, n, folder)
        path.symlink_to(HERE / path.name)
        reject(read, n, folder)
        path.unlink()
        for x in [
            raw[:-1],
            raw + b"!",
            raw[:100] + bytes([raw[100] ^ 255]) + raw[101:],
        ]:
            path.write_bytes(x)
            reject(read, n, folder)
        path.write_bytes(raw)
        assert read(n, folder) == raw
    for x in [raw[:-1], raw[1:], raw + raw, raw + b"!"]:
        reject(decode, n, x)
    obj = decode(n, raw)
    summaries(n, obj)
    bad = deepcopy(obj)
    bad["limit"] += 1
    reject(Costs, bad)
    cost = Costs(obj)
    grid = obj["grid"]
    test = v["check_extra"]
    one = next(t for t in obj["extra"] if t[2] == 0)
    for kind in range(7):
        entry = deepcopy(one)
        pieces = entry[-1]
        if kind == 0:
            pieces[0][1][0] += 1
        elif kind == 1:
            pieces[0][2] += 1
        elif kind == 2:
            pieces[0][0] = 1
        elif kind == 3:
            pieces[0][4] = 1
        elif kind == 4:
            pieces[0][5] = 1001
        elif kind == 5:
            pieces[0][-1].pop()
        else:
            pieces[0][-1].append(pieces[0][-1][0])
        reject(test, cost, entry, grid)
    warm = next(t for t in obj["extra"] if t[3] == 90000)
    drop = deepcopy(warm)
    mask = drop[-1][0][0]
    drop[-1] = [x for x in drop[-1] if x[0] != mask]
    reject(test, cost, drop, grid)
    price = next(r for r in obj["basic"][0] if min(r[-2]) > 0)
    for i in range(4):
        row = deepcopy(price)
        if i == 0:
            row[-1][0][-1] -= 1
        elif i == 1:
            row[-1][0][0] = len(obj["rates"])
        elif i == 2:
            row[-2] = [0, 0, 0]
        else:
            for it in row[-1]:
                it[2:4] = [1, 1]
        reject(cost.table, [row], grid[0], grid[1], basic=True)
    if n == 9:
        edge = next(
            t for t in obj["extra"] if t[2] == 2 and any(r[5] for r in t[-1][0][-1])
        )
        for i in range(4):
            bad = deepcopy(edge)
            rows = bad[-1][0][-1]
            if i == 0:
                next(r for r in rows if r[5])[5] = 10**9 + 1
            elif i == 1:
                next(r for r in rows if r[5])[-2] = [0] * 9
            elif i == 2:
                rows[0][4][-1] += 1
            else:
                d = bad[0].count("2323")
                next(r for r in rows if r[4][-1] == d)[5] = 1
            reject(test, cost, bad, grid)
    assert read(n) == raw and decode(n, raw) == obj
    print(
        n, "summaries, pins, domains, weights, and matching controls passed", flush=True
    )
    return obj


if __name__ == "__main__":
    for n in (9, 11):
        damaged(n)
