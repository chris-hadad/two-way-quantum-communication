"""Offline proof replay. No optimizer, diagnostic fixtures or cached scores needed."""

import json
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
base = Path(__file__).resolve().parent
W = run_path(str(base / "walk.py"))
C = W["ref"]
pinned = C["pinned"]
F = W["F"]
groups = {
    14: "2e50eda397ba3330342ad6946e1475d374a9f0557354db972da5514826f08866",
    15: "76e3b7f56236ee95c155e66c01005d16c6eb6ba24a5f3dee9f1b9bfcabd0347d",
    16: "9b9bc4473dc78b430e2e67ee3c506b7542c44d9ec5c77b24101916ef39710580",
    17: "e203fe2b6f49ea330b46da4826d0ee34e66029701ff9c773e0cbd163c838b0eb",
    18: "9c7510f07f40a0c39229bb30f2e9382cb488436bebcadce502dbe7acd92d0a97",
    19: "cf822100754f1c48051b090b7b9b50a577f3896e6e6f28678917ef315430d30d",
    20: "bb82e0268b5fcfec7b2719fa108e2ec350548b25c2ab1fe08f7ed72a0d6ad973",
    21: "f53bcdb65bcca312d733a254abe16ea04cd1596769e77418dbf07f429d62cc1f",
}


def replay(n):
    if n == 0:
        C["first"]()
        return
    data = pinned(base / f"prices{n}.json", groups[n])
    rows = json.loads(data)
    assert [row[0] for row in rows] == list(range(1 + n // 2))
    count = knots = 0
    max_price = 0
    low = []
    for row in rows:
        source = W["restore"](n, row)
        d = source[1]
        count += (n - d + 1) * (d + 1)
        knots += sum(len(v) - 4 for v in source[7])
        max_price = max(max_price, max((max(v[4:]) for v in source[7]), default=0))
        G = 2048 if (n, d) == (16, 1) else 1024 if n == 14 else 512
        answer = W["walk"](source, G, exact_drift=(n <= 15))
        assert answer > F(n * 781, 10**6)
        low.append(answer * 10**12 // 1)
    print(
        "n, tuples, cells, marked samples, max marked numerator, certificate bytes, lower bounds in trillionths",
        n,
        len(rows),
        count,
        knots,
        max_price,
        len(data),
        low,
        flush=True,
    )


if __name__ == "__main__":
    keys = list(map(int, sys.argv[1:])) if len(sys.argv) > 1 else [0, *sorted(groups)]
    for n in keys:
        replay(n)
