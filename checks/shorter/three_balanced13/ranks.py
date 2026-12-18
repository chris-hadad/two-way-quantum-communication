"""Charge each role at its own rank, then count the common minimum."""

from runpy import run_path
from itertools import accumulate
from hashlib import sha256
from pathlib import Path
from math import comb
import subprocess
import json
import zlib

HERE = Path(__file__).resolve().parent
basic = run_path(str(HERE / "basic.py"))
engine, fields = basic["engine"], basic["fields"]
if not __debug__:
    raise SystemExit("Assertions required")
PINS = "fec174be6b02bb671d8e8cd05e647eb9b92e57dfc8e3f9b314702ab2acbac4a9"


def actual(row, K, g):
    m, h, T, E = row
    assert 0 <= m <= 13 and len(h) == (14 - m) * (m + 1)
    assert all(type(y) is int and -1000000 <= y <= 180000000 for y in h)
    U = engine["scalar"](13, m, 180, g)
    P = {}
    for i, group, *w in E:
        t, j = i % (14 - m), i // (14 - m)
        assert 0 < j <= m and group == 1 and (t, j) not in P
        assert len(w) == K + 1 and w == sorted(w) and w[0] == 0
        P[t, j] = [
            w[a] + (w[a + 1] - w[a]) * b // g
            for a, b in (divmod(i * K, g) for i in range(g))
        ] + [w[-1]]
    A, B, total = fields["prepare"](13, m, T, g)
    zero = [0] * (g + 1)
    for j in range(m + 1):
        previous = zero
        for t in range(14 - m):
            k = t * (m + 1) + j
            C = comb(13 - m, t)
            a = max(1, t)
            terms = [(t, previous)] if t else []
            if j:
                terms.append((j, [a * C * v for v in P[t, j]]))
            adj = [
                (b, [u - a * C * v for u, v in zip(y, B[t, j], strict=True)])
                for b, y in terms
            ]
            paid = fields["advance"](adj, g, a)
            inc = P.get((t, j + 1), zero)
            previous = list(
                accumulate(
                    [
                        x + C * (max(0, 10 * u - 180000000 + h[k]) + w - (m - j) * v)
                        for x, u, w, v in zip(paid, U[k], A[t, j], inc, strict=True)
                    ],
                    max,
                )
            )
        total += comb(m, j) * previous[-1]
    return total


def line(values):
    return " ".join(map(str, values)) + "\n"


def command(exe):
    from shutil import copy

    copy(HERE / "rankmin", exe)


def charge(m, rows, K, terms, exe):
    assert [r[0] for r in terms] == [0, m]
    costs = sum(actual(row, K, 256) * (3 if row[0] == 0 else 1) for row in terms)
    req = [line([m, len(rows)]), line(terms[0][1]), line(terms[1][1])]
    req.extend(line([len(z), *(u for pair in z for u in pair)]) for z in rows)
    req.append("0\n")
    response = subprocess.run(
        [str(exe)], input="".join(req), text=True, stdout=subprocess.PIPE, check=True
    )
    left = []
    for z, v in zip(rows, response.stdout.splitlines(), strict=True):
        margin = (int(v) - costs) // 8192 - 10153000
        if margin < 7000:
            left.append(z)
    return left


def read():
    raw = (HERE / "ranks.z").read_bytes()
    assert sha256(raw).hexdigest() == PINS
    data = dict(json.loads(zlib.decompress(raw)))
    assert set(data) == set(range(2, 9))
    return data
