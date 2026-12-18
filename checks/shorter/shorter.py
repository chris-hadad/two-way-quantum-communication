"""Check the initial balanced coverage and enumerate every reserved group at thirteen."""

from collections import Counter
from hashlib import sha256
import json
import lzma
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Use assertions.")

HERE = Path(__file__).resolve().parent
A = run_path(str(HERE / "axes.py"))
PIN = "286e486c4a3d7bba04aeedbce1779e0d49e5e1636d20429a59828924ce63ced5"
PLAIN = "cb282dc921213389098cd85481cc6b8a3409772078d7d11ad9065639d9bbb507"


def source():
    raw = (HERE / "axes13.json.xz").read_bytes()
    assert len(raw) == 4682704 and sha256(raw).hexdigest() == PIN
    original = lzma.decompress(raw)
    assert len(original) == 15640999 and sha256(original).hexdigest() == PLAIN
    d = json.loads(original)
    assert (d["n"], d["lambda"], d["threshold"], d["low"]) == (13, 960, 22, 7)
    assert d["default"] == [80, 0] and len(d["profiles"]) == 1 and not d["overrides"]
    return d


def strata(engine, data):
    remaining = A["first_pass"](engine, data)
    assert len(remaining) == 1972
    pairs = sorted(tuple(z) for z in data["paired"])
    assert pairs == [(0, 0, 0, 13 - j, 0, j, 0, 0) for j in range(6, -1, -1)]
    separate = list(map(tuple, data["separate"]))
    assert len(separate) == len(set(separate)) == 47
    for key in pairs + separate:
        remaining.remove(key)

    results = {}
    direct = []
    for key, w in data["cuts"]:
        z = tuple(key)
        remaining.remove(z)
        direct.append((z, -1, tuple(w)))
    for key, g, fees, edges in data["edges"]:
        z = tuple(key)
        remaining.remove(z)
        grid = {10: 156, 14: 204}[g]
        results[z] = A["crossing"](z, g, fees, edges, 960, grid)
    assert Counter(row[1] for row in data["edges"]) == {10: 213, 14: 38}
    assert len(results) == 251 and min(results.values()) > 0
    print("Marked edges", len(results), min(results.values()), flush=True)

    profiles = [(z, 0, ()) for z in sorted(remaining)]
    assert len(profiles) == 1390 and len(direct) == 277
    for jobs, grid in ((profiles, 80), (direct, 160)):
        costs = A["batch"](engine, data, grid, data["profiles"], jobs)
        assert not results.keys() & costs.keys() and min(costs.values()) > 0
        results.update(costs)
        print("Grid", grid, len(costs), min(costs.values()), flush=True)
    assert len(results) + len(separate) + len(pairs) == 1972
    print("Separate two-block calculation", len(pairs))
    print("Further arrangements", len(separate))
    for z in separate:
        print("separate", *z)
    print(
        "Initial coverage",
        4356 - 1972 + len(results),
        "of",
        4356,
        sha256(str(sorted(results.items())).encode()).hexdigest(),
    )


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        executable = Path(temp) / "checker"
        data = source()
        A["build"](executable)
        strata(executable, data)
