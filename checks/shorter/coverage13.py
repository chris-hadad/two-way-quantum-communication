"""Join the thirteen-flag balanced calculations on literal column counts."""

from fractions import Fraction as F
from hashlib import sha256
import json
import lzma
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Use assertions.")

HERE = Path(__file__).resolve().parent
A = run_path(str(HERE / "shorter.py"))
PAIRS = run_path(str(HERE / "paired_orders.py"))
HINGES = run_path(str(HERE / "hinge13/verify.py"))
THREE = run_path(str(HERE / "three_blocks/verify.py"))
TARGET = F(13 * 781, 10**6)
PACKED = "190c5e67ce0168ac6da67d136e2e494ee71d1278c99b3e4a35167a4ddff2c4fa"
PLAIN = "de513fbe404a02f84157111bbb9b95f45a6085fa771274a0d99d85fd502ace29"


def more():
    content = (HERE / "more_pairs.json.xz").read_bytes()
    assert sha256(content).hexdigest() == PACKED
    raw = lzma.decompress(content)
    assert sha256(raw).hexdigest() == PLAIN
    rows = json.loads(raw)
    assert len(rows) == 8
    for _, grid, row in rows:
        assert grid == 136
        yield row


def joint():
    for name, (digest, types, _) in PAIRS["TABLE"].items():
        if any(h >= 8 for h, _ in types):
            continue
        raw = (HERE / name).read_bytes()
        assert sha256(raw).hexdigest() == digest
        row = json.loads(raw)
        assert row["types"] == types
        yield row
    yield from more()


def geometry(row):
    assert (row["n"], row["L"], row["f"]) == (13, 960, 160)
    return HINGES["geometry"](row["types"])


def check_partition(data, triple, hinged, coupled):
    separate = set(map(tuple, data["separate"]))
    assert len(separate) == len(data["separate"]) == 47
    edges = {tuple(x[0]) for x in data["edges"]}
    assert edges.isdisjoint(separate)
    assert set(triple) & edges == {(0, 0, 0, 5, 0, 5, 3, 0)}
    for group, expected in ((set(triple) - edges, 12), (hinged, 25), (coupled, 10)):
        assert len(group) == len(set(group)) == expected
        for row in group:
            separate.remove(row)
    assert not separate


def run():
    data = A["source"]()
    # The seven complementary configurations are the complete
    # thirteen-site group in shortblocks/proof.py.
    assert sorted(map(tuple, data["paired"])) == [
        (0, 0, 0, 13 - j, 0, j, 0, 0) for j in range(6, -1, -1)
    ]
    blocks = run_path(str(HERE / "shortblocks/proof.py"))
    for j in range(7):
        row, grid, _ = blocks["read"](130 + j)
        assert row[:2] == [13, j] and row[3:5] == [960, 150]
        assert blocks["verify"](row, grid) > TARGET
    print("All seven complementary pairs pass", flush=True)

    triple = set()
    for split, (grid, prices) in THREE["read"]().items():
        r, a, b = split
        assert THREE["verify"](prices, grid, split) > TARGET
        triple.add((0, 0, 0, r, 0, a, b, 0))
    print("Thirteen three-class checks, one earlier overlap", flush=True)
    hinged = HINGES["ledger"]()
    assert len(hinged) == 25 and min(hinged.values()) > 0
    coupled = []
    for row in joint():
        counts = geometry(row)
        value = PAIRS["price"](row, 136)
        assert value > TARGET
        coupled.append(counts)
        print("Joint", counts, value, value * 10**12 // 1, flush=True)
    check_partition(data, triple, hinged, coupled)
    print("Reserved cases covered by counts", 7, 12, 25, 10)
    print(
        "Together with shorter.py", 4302 + 7 + 12 + 25 + 10, "balanced configurations"
    )


if __name__ == "__main__":
    run()
