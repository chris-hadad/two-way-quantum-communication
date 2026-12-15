"""Check endpoint prices and posterior coverage on the entire small interval."""

from hashlib import sha256
import lzma
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

ROOT = Path(__file__).resolve().parent
FILE = ROOT / "ten-edges.txt.xz"
PIN = "893f682b01f2df7d70b5a30ce7efe8898e8b56cb5ef709f8fb75018e4b96ce96"
RAW = "36baf504dfb18df70af47ac7fc08884c3cfdb4f5ef699a5bfb131df2d23386a2"
N = 20940


def need(ok, message):
    if not ok:
        raise ValueError(message)


def unpack(folder):
    need(
        FILE.stat().st_size == 22672988
        and sha256(FILE.read_bytes()).hexdigest() == PIN,
        "compressed proof changed",
    )
    data = folder / "proof"
    raw = sha256()
    with lzma.open(FILE, "rb") as src, data.open("xb") as dst:
        while chunk := src.read(1 << 18):
            dst.write(chunk)
            raw.update(chunk)
    need(
        data.stat().st_size == 55587083 and raw.hexdigest() == RAW,
        "expanded proof changed",
    )
    with data.open("rb") as src:
        need(
            src.readline().split() == b"3600 100000 170000 24000".split(), "parameters"
        )
        need(
            src.readline().split() == b"20940 0 712 4800 16000 712 4450".split(),
            "interval",
        )
        for _ in range(N):
            row = src.readline().split()
            extra = src.readline().split()
            need(
                len(row) == 244
                and len(extra) == 6
                and row[0] == b"0"
                and all(x.isdigit() for x in row + extra),
                "invalid row pair",
            )
        need(not src.read(1), "trailing proof data")
    return data


def faults(exe, data):
    with data.open("rb") as src:
        lines = [src.readline().split() for _ in range(4)]

    def bad(needle, edit=None, count=1, end=b"\n"):
        z = [row[:] for row in lines]
        z[1][0] = str(count).encode()
        if edit:
            r, c, x = edit
            z[r][c] = str(x).encode()
        sample = b"\n".join(b" ".join(row) for row in z) + end
        result = subprocess.run([exe], input=sample, capture_output=True, timeout=20)
        need(
            result.returncode == 1
            and needle.encode() in result.stderr
            and b"COVERED" not in result.stdout,
            (needle, result),
        )

    bad("unsupported parameters", (0, 0, 1))
    bad("invalid interval", count=0)
    bad("left knot", (2, 0, 1))
    bad("raw forecast", (2, 9, 0))
    bad("height", (2, 169, 0))
    bad("axis or tilt", (3, 0, 240000000))
    bad("Price 1 at 0 failed", (2, 4, 0))
    bad("Price 1 at 16000 failed", (3, 1, 0))
    bad("missing row", count=2)
    bad("trailing data", end=b"\n1\n")
    bad("unterminated line", end=b"")
    bad("posterior cover incomplete")
    print("Rejected 12 parameter, price, forecast, truncation and coverage faults.")


def early_data():
    from ten_join import BANDS, WEIGHTS

    lines = []
    for index, slopes, knots in BANDS:
        h = WEIGHTS[index] if index is not None else (10**8,) * 9
        lines.extend((h, (len(slopes), len(knots)), *slopes, *knots))
    return "".join(" ".join(map(str, row)) + "\n" for row in lines).encode("ascii")


def build(compiler, directory, filename):
    exe = directory / Path(filename).stem
    subprocess.run(
        [
            compiler,
            "-std=c++17",
            "-O3",
            "-Wall",
            "-Wextra",
            "-Werror",
            str(ROOT / filename),
            "-o",
            str(exe),
        ],
        check=True,
    )
    return exe


def execute(compiler, directory, data):
    from replay import PINS

    for filename in (
        "ten_prefix.cpp",
        "ten_angles.cpp",
        "ten_rows.cpp",
        "ten_dense.cpp",
        "ten_join.py",
        "ten_edges.py",
    ):
        need(
            sha256((ROOT / filename).read_bytes()).hexdigest() == PINS[filename],
            "source changed: " + filename,
        )
    early = build(compiler, directory, "ten_prefix.cpp")
    request = early_data()
    for blob in (request.split(b"\n", 1)[0] + b"\n", request + b"1\n"):
        r = subprocess.run([early], input=blob, capture_output=True)
        need(r.returncode == 1 and b"DIRECT OK" not in r.stdout, "bad early stream")
    early_text = subprocess.check_output([early], input=request)
    need(
        b"DIRECT OK. Knots 18 masks and slopes 4870810 triangles " in early_text,
        "early calculation incomplete",
    )
    print(early_text.decode().strip().splitlines()[-1], flush=True)
    dense = build(compiler, directory, "ten_dense.cpp")
    result = subprocess.check_output([dense])
    targets = [780510, 820000, 875000, 800000, 900000, 970000, 1080000]
    need(
        [
            (int(i), int(j))
            for i, j in re.findall(rb"row (\d+) target (\d+) roots 10 ", result)
        ]
        == list(enumerate(targets))
        and result.endswith(b"PASS for [0.01573, 0.1]\n"),
        "projection failed",
    )
    print(result.decode(), end="", flush=True)
    combined = build(compiler, directory, "ten_angles.cpp")
    faults(combined, data)
    with data.open("rb") as src:
        result = subprocess.check_output([combined], stdin=src).decode("ascii")
    m = re.fullmatch(
        r"Priced 20940 rows in (\d+) boxes and (\d+) steps\n"
        r"COVERED 0 16000 712 4800 712 4450 nodes (\d+), "
        r"single (\d+), mixtures (\d+), depth (\d+)\n",
        result,
    )
    need(m, "incomplete proof")
    boxes, steps, nodes, single, mixtures, depth = map(int, m.groups())
    need(
        steps >= boxes >= 2 * N
        and nodes == 2 * (single + mixtures) - 1
        and 0 < depth <= 160,
        "incomplete traversal",
    )
    print(result, end="", flush=True)
    repeat = build(compiler, directory, "ten_rows.cpp")
    with data.open("rb") as src:
        result = subprocess.check_output([repeat], stdin=src).decode("ascii")
    m = re.search(r"min_slack_floor_units_1e-15=(\d+)\b", result)
    need(
        result.startswith("PASS rows=20940 endpoints=41880 ")
        and m
        and int(m[1]) >= 10000,
        "second price test incomplete",
    )
    print(result.split(" cpu=")[0])
    print("PASS all four ten-edge programs")


def main():
    need(sys.argv[1:] in ([], ["--complete"]), "optional --complete")
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        data = unpack(folder)
        print("Ten-edge data checked. 20940 row pairs, 41880 endpoints.", flush=True)
        if sys.argv[1:]:
            compiler = shutil.which("clang++") or shutil.which("c++")
            need(compiler, "C++17 compiler required")
            execute(compiler, folder, data)
        else:
            print("Data only. Use --complete for the mathematical certificates.")


if __name__ == "__main__":
    main()
