"""Exact joint prices for two mixed candidates at thirteen, joined by column types."""

from hashlib import sha256
from fractions import Fraction
import json
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Use assertions.")

HERE = Path(__file__).resolve().parent
pair = run_path(str(HERE / "paired_orders.py"))
TARGET = Fraction(10153, 10**6)
ROWS = {
    "060c1d01": (
        384,
        "78b70c6d8e788c59490aa6667d7b33df1c40c4ba09567e2cb072855f498f98be",
        10180502624,
    ),
    "01010301060a1d01": (
        136,
        "5d32ac910b89b81052281c9a6e02cb4f80f6b7a7a233ea25307490a527c59915",
        10193740894,
    ),
}


def read(key):
    grid, digest, floor = ROWS[key]
    raw = (HERE / f"pair13_{key}.json").read_bytes()
    assert sha256(raw).hexdigest() == digest
    item = json.loads(raw)
    types = item["types"]
    assert bytes(x for row in types for x in row).hex() == key
    assert types == sorted(types) and len(dict(types)) == len(types)
    assert item["n"] == 13 and item["L"] == 960 and item["f"] == 160
    assert all(0 <= tag < 32 and n > 0 for tag, n in types)
    assert [sum(n for tag, n in types if tag & m) for m in (8, 16)] == [1, 1]
    return grid, item, floor


def cost(key):
    grid, item, floor = read(key)
    value = pair["price"](item, grid)
    assert value * 10**12 // 1 == floor and value > TARGET
    return value


if __name__ == "__main__":
    for key in ROWS:
        value = cost(key)
        print(key, value, (value - TARGET) * 10**9 // 1, flush=True)
