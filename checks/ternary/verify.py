"""Rebuild the 0,t,1 table checks. Use --sample only for a quick diagnostic."""

from hashlib import sha256
import os
from pathlib import Path
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "controls.py": "8a964d827fb03af41e109ccf7ed2ee6ddb1845f1ca8fce35d9e2b4986cf738c6",
    "fallback.cpp": "8951a419183a7f7980fb41c54381dcf9851e286a6cc837cb2cd180cd8521e7bd",
    "scalar.cpp": "2dadbdea162cd4d33a015c3af149d469ee3ac3a84fdbd8fc25fad01b807ee62b",
    "sweep.cpp": "b97d38dc2f957da72e8a095871ec178472e8af20d120db5936dc54a06a72166c",
}
THREADS = ("OPENBLAS_NUM_THREADS", "BLIS_NUM_THREADS", "MKL_NUM_THREADS",
           "OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "NUMEXPR_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS")
SAMPLE = (
    "56b551cc7cc1ae55d5c2d913ada588cc1cc19871b654a3b1c1d65dda68b758b4",
    "a6b8d6e927313ebea6c832f3562b68316c8b6f01c70445dcdf798e2ab44d5be6",
    "47a05bfda661e92af99e793bfa33a451bfab6f89c15c001aaf2184f56dba4f53",
    "7b2fd5fdcbdef1793267dabd7a28c59c17511348db2f26f5f812208157f0ae50",
    "c6a53c384edbe28d927c5a8ba9c4c14ca5e1c45d09ab2a5d6944067d664d7c20",
    "eadedd1fad2f2a1f9c2d61eb67c37c8316a32022a690b3023e2cdca6c0de9c96",
    "dba1fc26b137996b9597c04d886e295fd852352e1e31b395f5ef4dfcdd5c66d2",
    "66b64459a74b86a6756d27a8a2882f30413a3af7623986e283a226e22cc8a8c6",
    "1cd60bdb635c37e9cfc01d7cdcc38ae7c5432a84d71172590bf3f240421c3d14",
    "3fd766a31139244c2c5ffedb63b4bae6c72cf84a8c888c4e84a1b2edd21dd6bb",
)
FULL = (
    "4660c8b971ec685d968053de0a759caf85c16a7d789f9cc3dd566d74a704d7c7",
    "8bbe86622990664036c032b632ea0984befac87ac4fa134f02d753ab7bdf361c",
    "684476f120b1913841bebaa4f2b3abb83422373ccccd711988fe0cb0e6a24d97",
    "1dad22c0436c35d2f68d9c5e31d561a93e097d782b7ccb3d6899e756094057dd",
    "54167951c799ccb98f5f189b4e44a5eccad5d1c995ecbccfa261b7b735d2a13e",
    "feee931d4f4d7434b8b35031866aa7707fa6e083a3249a6fab2f3060857c6405",
    "91c3de3e46bc9de0a734097d8490391cbc3bc56a584f15cdd1e2234634222ace",
    "0923b2b60ef11523a305de22cbf1e4122e2a88256790e9926d4f533ced7a4777",
    "f91107a46b74445ee9e8cd3d3174724935fe2ac4cce88ff9f7ea39dbb3e65e2a",
    "471ced89ae32c549797ff2e3de1f36510dd0211a78d81851ea0e42cb5e787bb8",
)
KNOTS = [1, 4, 8, 12, 16, 20, 24, 28, 31, 0]
CHARGE = [165, 165, 131, 92, 80, 92, 131, 165, 165, 0]


def sha(data):
    return sha256(data).hexdigest()


def verified_sources():
    if ROOT.is_symlink() or not ROOT.is_dir():
        raise SystemExit("Invalid verification directory.")
    if not stat.S_ISREG(HERE.lstat().st_mode):
        raise SystemExit("Invalid verifier file.")
    sources = {}
    for name, expected in PINS.items():
        path = ROOT / name
        try:
            if stat.S_ISREG(path.lstat().st_mode):
                sources[name] = path.read_bytes()
        except OSError:
            pass
        if name not in sources or sha(sources[name]) != expected:
            raise SystemExit(f"Missing or altered file {name}")
    if {p.name for p in ROOT.iterdir()} != set(PINS) | {HERE.name}:
        raise SystemExit("Unexpected file in verification directory.")
    return sources


def child(d, command, data=None):
    env = dict(os.environ, TMPDIR=str(d), CLANG_MODULE_CACHE_PATH=str(d/"cache"))
    result = subprocess.run(command, input=data or b"", capture_output=True, cwd=d, env=env)
    if result.returncode or result.stderr:
        sys.stderr.buffer.write(result.stderr)
        raise SystemExit(f"{command[0]} failed (exit {result.returncode})")
    return result.stdout


def build(d, name):
    exe = d / name
    assert not exe.exists()
    assert child(d, ["clang++", "-std=c++20", "-O3", "-Wall", "-Wextra",
                     "-Werror", "-ftrapv", f"{name}.cpp", "-o", exe]) == b""
    return exe


def validate(k, data, sample):
    assert 0 <= k < 10 and sha(data) == (SAMPLE if sample else FULL)[k], k
    assert data.endswith(b"\n")
    lines = data.decode("ascii").splitlines()
    assert len(lines) >= 8
    rows, summary = lines[:-8], lines[-8:]
    header = ("coverage 5 binary 0 neutral 48740 tested" if sample else
              "coverage 4520 binary 11 neutral 16229339 tested")
    assert summary[0] == header
    for r, item in enumerate(summary[1:7]):
        assert item.startswith(f"open {r} ") and len(item.split()) == 4
    mode = "sample" if sample else "full"
    assert summary[-1].startswith(
        f"{mode} {k} knot {KNOTS[k]} charge {CHARGE[k]} visits ")
    assert summary[-1].endswith(f" pending {len(rows)}")
    if k != 9:
        assert int(summary[-2].split()[-1]) == len(rows)
    for j, row in enumerate(rows):
        assert row.startswith("tail ") and len(row) == 30 and set(row[5:]) == set("012")
        assert not j or rows[j-1] < row
    return rows


def merge(streams, sample):
    assert len(streams) == 10
    flags = {}
    for k, data in enumerate(streams):
        for row in validate(k, data, sample):
            word = row[5:]
            assert not flags.get(word, 0) & (1 << k)
            flags[word] = flags.get(word, 0) | (1 << k)
    todo = "".join(f"{x} {flags[x]}\n" for x in sorted(flags)).encode("ascii")
    assert len(flags) == (74 if sample else 28436)
    assert sha(todo) == (
        "481844464cd56fc0692c225915a9ae78f58a64f16c3b748965179f671628f351" if sample else
        "84d55f424105872b7d355c674b81d3f3da496f2524381a59259e9f68e75c5db5"
    )
    return todo


def replay(d, sources, sample):
    for name, data in sources.items():
        (d / name).write_bytes(data)
    tests = child(d, [sys.executable, "-IBS", "controls.py"])
    print(tests.decode("ascii").strip(), flush=True)

    # Compile the exact sweep implementation with a diagnostic entry point.
    prefix, entry, _ = sources["sweep.cpp"].partition(b"\nint main(")
    assert entry
    (d/"compare.cpp").write_bytes(prefix + b"\n" + sources["scalar.cpp"])
    scalar = build(d, "compare")
    for k in range(9):
        assert child(d, [scalar, str(k)]) == b"768000 scalar sign and cut comparisons\n"
    print("6912000 scalar sign and cut comparisons", flush=True)

    fallback = build(d, "fallback")
    gap = child(d, [fallback, "endpoints"])
    assert gap.startswith(b"deterministic 1501 gaps of 1/100, 6 neutral, ")
    print(gap.decode("ascii").strip(), flush=True)

    sweep = build(d, "sweep")
    streams = []
    for k in range(10):
        data = child(d, [sweep, str(k)] + (["sample"] if sample else []))
        rows = validate(k, data, sample)
        print("stage", k, "pending", len(rows), sha(data), flush=True)
        streams.append(data)
    todo = merge(streams, sample)
    count = todo.count(b"\n")
    print("union", count, sha(todo), flush=True)
    output = child(d, [fallback], todo)
    special = 66 if sample else 21975
    assert output.startswith(f"fallback {count} profiles {special} special endpoints ".encode())
    assert output.endswith(b" 0 unresolved\n") and output.count(b"\n") == 1
    print(output.decode("ascii").strip(), flush=True)


def main():
    if (not __debug__ or sys.argv[1:] not in ([], ["--sample"])
            or sys.implementation.name != "cpython" or sys.version_info < (3, 12)):
        raise SystemExit("Use CPython 3.12+ with python3 -IBS checks/ternary/verify.py [--sample]")
    for name in THREADS:
        os.environ[name] = "1"
    sources = verified_sources()
    sample = bool(sys.argv[1:])
    print("Verified four sources by SHA-256.", "Sample only." if sample else "Full run.", flush=True)
    with TemporaryDirectory() as tmp:
        replay(Path(tmp).resolve(), sources, sample)
    verified_sources()
    print("Sample passed. Coverage is incomplete." if sample else "All ternary checks passed.")


if __name__ == "__main__":
    main()
