"""Literal small-cube checks and adverse inputs for both integer programs."""

from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path
import subprocess

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
a = run_path(str(HERE / "basic.py"))
s, c = a["s"], a["c"]
held = run_path(str(HERE / "held.py"))
rng = Random(6443)


def index(z, y):
    k = 0
    for d, v in zip(z[::-1], y[::-1], strict=True):
        k = k * (d + 1) + v
    return k


def raw_counts(z, x):
    start = 0
    out = []
    for d in z:
        out.append(sum(x[start : start + d]))
        start += d
    return tuple(out)


def brute_shifts(z, e, m, low, mix):
    d = s["split"](z, e)
    n = sum(z)
    center = s["states"](d)
    left = []
    for word in product((0, 1), repeat=n):
        y = raw_counts(d, word)
        x = tuple(y[i] + y[i + len(z)] for i in range(len(z)))
        left.append((word, low[index(z, x)]))
    for counts in center:
        u = sum(([1] * h + [0] * (w - h) for w, h in zip(d, counts)), [])
        score = 0
        for word, b in left:
            y = [p ^ q for p, q in zip(word, u)]
            score += min(b, mix[sum(y[:-m]) * (m + 1) + sum(y[-m:])])
        yield score


def must_fail(exe, data):
    p = subprocess.run(
        [exe], input=data, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    assert p.returncode == 2 and "Invalid" in p.stderr


def shift_check():
    with s["Mark"]() as mark:
        for z in (
            (0, 1, 3),
            (1, 1, 1, 1),
            (2, 1, 2),
            (3, 2, 0, 1),
            (0, 1, 0, 2, 4),
            (5, 1, 1, 1),
        ):
            n = sum(z)
            for m in (1, 2):
                for values in [1, 20000000]:
                    rows = [rng.randint(0, values) for _ in s["states"](z)]
                    mix = [rng.randint(0, values) for _ in range((n - m + 1) * (m + 1))]
                    for e, sums in mark.score(z, m, rows, mix):
                        assert list(brute_shifts(z, e, m, rows, mix)) == sums
        # Product cap 2^38 times 20 million must fit, including the top corner.
        top = 20000000
        assert mark.score([19], 1, [top] * 20, [top] * 38) == [
            ((1,), [top * 2**19] * 38)
        ]
        for bad in ("20 1 1 20", "5 1 2 2 1", "6 1 1 6 -1", "6 1 1 6 20000001", "0 5"):
            must_fail(mark.exe, bad + "\n")
        print("Grouped correlations", mark.calls, mark.jobs, mark.count)


def shape_check():
    for n in (4, 5, 6):
        for key, z in s["all_two"](n):
            assert a["swap"](a["swap"](key)) == key
            for e in s["marks"](z, 1):
                for j, r in enumerate(s["states"](s["split"](z, e))):
                    shape = c["shape"](n, key, e, j)
                    pairs = [code for code, m in shape for _ in range(m)]
                    at = next(k for k, code in enumerate(pairs) if code & 16)
                    a0, b0 = pairs[at] & 1, (pairs[at] >> 2) & 1
                    u = sum(code & 5 == 4 for i, code in enumerate(pairs) if i != at)
                    v = sum(code & 5 == 5 for i, code in enumerate(pairs) if i != at)
                    assert a["alternative"](key, e, r) == (key[0], a0, b0, u, v)
    print("Both mixed origins checked exhaustively at lengths 4–6")


def curve_check():
    with c["Direct"]() as dr, s["mix"]["Engine"]() as cr:
        for n in (7, 12, 18, 19):
            for g in (7, 22, 57):
                profiles = {}
                tasks = []
                for z in [
                    ((0, 1), (1, n - 3), (6, 1), (19, 1)),
                    ((1, n - 4), (2, 1), (5, 1), (11, 1), (20, 1)),
                    ((1, 1), (2, n - 3), (22, 2)),
                    ((1, 2), (3, n - 3), (30, 1)),
                ]:
                    keys = list(c["profile_keys"](z))
                    fees = [rng.randrange(16000000) for _ in keys]
                    for key, v in zip(keys, fees):
                        if key % 3:
                            profiles[key] = v
                    tasks.append((z, fees))
                dr.start(n, 160, g, [(3000000, profiles)])
                raw = dr.batch(tasks)
                simple = dr.batch([(z, 0) for z, w in tasks])
                for (z, w), x, y in zip(tasks, raw, simple, strict=True):
                    actual = [profiles.get(k, 3000000) for k in c["profile_keys"](z)]
                    assert held["evaluate"](cr, z, 160, g, [0] * 4, w) == x
                    assert held["evaluate"](cr, z, 160, g, [0] * 4, actual) == y
        for bad in ("20", "19 0", "18 513", "19 32 -1", "0 1"):
            must_fail(dr.exe, bad + "\n")
        print("Whole-order comparisons", dr.count, dr.states, dr.distinct)


if __name__ == "__main__":
    shift_check()
    shape_check()
    curve_check()
