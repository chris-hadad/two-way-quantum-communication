"""Verify the sphere and local prices on each indicated kernel family."""

from hashlib import sha256
from itertools import combinations, permutations, product
import lzma
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
EDGES = list(combinations(range(5), 2))
UNIT = 1_200_000

# Mode, exchange in millionths of a nat, rows, compressed and raw SHA-256.
TABLES = {
    "one-light": ("A", 14000, 5969,
                  "c9f36aff43778686b28f20043df3242b7794ce0f57ce3f3afd11aec51ad84d68",
                  "19b380460e8ffdcce3cfdf52c83ff5df5eadf6be71f76e84aff55965dc33e9ed"),
    "two-light": ("B", 14000, 12017,
                  "c1e5da444cd321aee5075659508eacbce1f5593b9e9812eb53be5609b58ffced",
                  "a14c28979ed30a632194c24e20bf8d3b1d7b2611ad1bc7e6d299ad75384ca93c"),



}


def kernel(s, j, k):
    # K01=s, deficits in rows 0 and 1 placed at j, k among the low sites.
    b = [s*int(i == j) for i in range(3)]
    c = [s*int(i == k) for i in range(3)]
    return [s]+[400000-a for a in b+c]+[200000+s-b[i]-c[i] for i in (2, 1, 0)]




def endpoints(name):
    if name == "one-light":
        yield kernel(0, 0, 0), 830000, [1800000]*2+[-1200000]*3
        for j, k in product(range(3), repeat=2):
            h = [1026000]*2+[-556000-192000*((i == j)+(i == k)) for i in range(3)]
            yield kernel(50000, j, k), 803000, h
    elif name == "two-light":
        h = [1050000, 1050000, -1100000, -500000, -500000]
        for j, k in product(range(3), repeat=2):
            if j == 0 or k == 0:
                yield kernel(50000, j, k), 800000, h
        yield kernel(60000, 0, 0), 800000, h


    else:
        raise ValueError(name)


def headers(name):
    mode, exchange = TABLES[name][:2]
    cases = list(endpoints(name))
    group = {"A": (0, 0, 1, 1, 1), "B": (0, 0, 1, 2, 2)}[mode]
    count = 0
    for perm in permutations(range(5)):
        if tuple(group[i] for i in perm) != group:
            continue
        count += 1
        for k, floor, bias in cases:
            moved = [k[EDGES.index(tuple(sorted((perm[i], perm[j]))))] for i, j in EDGES]
            assert (moved, floor, [bias[i] for i in perm]) in cases
    assert count == {"A": 12, "B": 4}[mode]
    for k, floor, bias in cases:
        assert sum(bias) == 0 and max(map(abs, bias)) <= 10**8
        assert 0 <= min(k) <= max(k) <= UNIT//3
        assert all(sum(w for pair, w in zip(EDGES, k) if i in pair) == UNIT for i in range(5))
        assert (min(k) == k[0]) and (len(cases) != 6 or sorted(k)[1] == k[9])
        row = [3400, 270000, 250000, 105000, exchange, *k, floor, *bias]
        yield (" ".join(map(str, row))+"\n").encode()


def load(name, source=None):
    _, _, n, archive, expansion = TABLES[name]
    if source is None:
        source = ROOT/(name+".txt.xz")
    data = source.read_bytes()
    if sha256(data).hexdigest() != archive:
        raise ValueError("Archive digest mismatch for "+name)
    raw = lzma.decompress(data)
    if sha256(raw).hexdigest() != expansion:
        raise ValueError("Raw digest mismatch for "+name)
    assert raw.count(b"\n") == n and raw.endswith(b"\n")
    geometry = [str(n).encode()]
    for row in raw.splitlines():
        fields = row.split(b" ")
        assert len(fields) == 219 and all(fields)
        geometry.append(b" ".join(fields[:5]))
    return raw, b"\n".join(geometry)+b"\n"


def invoke(cmd, data=None, negative=False):
    r = subprocess.run(cmd, input=data, capture_output=True)
    if negative:
        if r.returncode not in (1, 2):
            raise ValueError(f"Expected clean refusal by {cmd[0]}")
    elif r.returncode or not r.stdout:
        raise ValueError(f"Solver error {cmd[0]} {r.returncode}\n"
                         + (r.stdout[-400:]+r.stderr[-600:]).decode())
    return r.stdout


def faults(name, mode, folder, first, ball, raw, headers0):
    changed = folder / "wrong.xz"
    for present in (False, True):
        if present:
            changed.write_bytes(lzma.compress(raw[:2600]))
        try:
            load(name, changed)
        except (OSError, ValueError):
            continue
        raise ValueError("Missing or changed proof accepted")
    row = raw[:raw.index(b"\n")].split()
    # A negative upper price on every site cannot pay the positive costs.
    row[:5] = [b"-10000000000"]*5
    changed.write_bytes(b" ".join(row)+b"\n")
    invoke([first], headers0[0]+changed.read_bytes(), True)
    poor = b"1\n10000000000 10000000000 10000000000 10000000000 10000000000\n"
    invoke([ball, mode], poor, True)
    invoke([ball, mode], b"2\n"+poor[2:], True)


def primary(name, first, ball):
    mode, _, n = TABLES[name][:3]
    entries = list(headers(name))
    raw, geom = load(name)
    with TemporaryDirectory() as path:
        faults(name, mode, Path(path), first, ball, raw, entries)
    print(name, "hash and negative controls passed", flush=True)
    for j, hdr in enumerate(entries):
        data = invoke([first], hdr+raw).splitlines()
        assert len(data) == n+1
        nodes = steps = 0
        for i, line0 in enumerate(data[:-1], 1):
            label, seq, a, b, gap = line0.split()
            assert label == b"OK" and int(seq) == i and int(a) > 0 and int(gap) >= 0
            nodes += int(a)
            steps += int(b)
        assert data[-1].decode() == f"SUMMARY {n} 0 {nodes} {steps}"
        print(name, "endpoint", j+1, "rows", n, "nodes", nodes, "steps", steps, flush=True)
    output = invoke([ball, mode], geom).decode().splitlines()
    assert output[-1] == f"COVERED d=2 mode {mode} (conditional on prices and symmetries)"
    assert output[-3].startswith(f"mode {mode} rows {n} ")
    print(output[-3], flush=True)
    print("PASS primary", name, n, len(entries))


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) not in (1, 3):
        raise SystemExit("Use the balanced checker with assertions enabled")
    for name in TABLES:
        if len(sys.argv) == 3:
            primary(name, *sys.argv[1:])
        else:
            entries = list(headers(name))
            raw, geom = load(name)
            print(name, "endpoints", len(entries), "rows", raw.count(b"\n"), "file checks only")
