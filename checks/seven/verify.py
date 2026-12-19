"""Recheck the seven-block proof, optionally rebuilding the price tree from zero."""

from hashlib import sha256
import lzma
import math
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
PINS = {
    "bounds.hpp": "8acba521d0686fa3292096e318877425ad5a11bd175bf5c80c28522903e78ea2",
    "example.py": "c1305e76c6a742b89ffecce4d991bf6fa47b7dd9159be1f428d1aba51e8aeb61",
    "exterior.py": "a8dbb18f05414689bb623275e5f15e1c47cd4484a3463574dc9fcbaa75dcce29",
    "family.tree.xz": "07eb3133794c35fd95f7db7829147a16864e59dbac59bfaf046a677fd52d474f",
    "generate.cpp": "584b8221564671ae639fb5bb3de742e9455f5a159792410ce430104600bc34a8",
    "prices.py": "082e038e85d0559c63a889c5e9f5a48fcf55e59d063d7b4de0a7ba2143e91627",
    "scalar.py": "6a2b50f5c05952980061feb58cecb268f23ab8cd8417f9adb822296ad831a80d",
    "verify.cpp": "cbc34c84a8f98457e01cad39cedb7f4f2a6c1525b05c19502e408b8914920308",
}
TREE = "955e44ca9f1596179352b57cb782b50d585e5892e74e934d02bbd98cf3b20e43"


def inputs():
    for name, pin in PINS.items():
        path = ROOT / name
        if (
            path.is_symlink()
            or not path.is_file()
            or sha256(path.read_bytes()).hexdigest() != pin
        ):
            raise SystemExit(f"Missing or altered file {name}")
    tree = lzma.decompress((ROOT / "family.tree.xz").read_bytes())
    if len(tree) != 276924 or sha256(tree).hexdigest() != TREE:
        raise SystemExit("Incorrect tree")
    return tree


def compile_program(work, name):
    exe = work / name
    flags = (
        ["-std=c++17"]
        if name == "generate"
        else ["-std=c++20", "-fno-fast-math", "-ffp-contract=off"]
    )
    args = [
        "clang++",
        *flags,
        "-Wall",
        "-Wextra",
        "-O3",
        "-ftrapv",
        str(ROOT / (name + ".cpp")),
        "-o",
        str(exe),
    ]
    subprocess.run(args, check=True)
    return exe


def regenerate(work, tree):
    exe = compile_program(work, "generate")
    short = subprocess.run([exe, "1"], capture_output=True)
    assert (
        short.returncode == 3
        and not short.stdout
        and short.stderr.startswith(b"unfinished 2 ")
    )
    out = subprocess.run([exe], capture_output=True, check=True)
    assert out.stderr == b"pass 31701 15851 36 16461449 17856091 72299927 125\n", (
        out.stderr[:500]
    )
    assert out.stdout == tree
    print("Regenerated all 15851 leaves from the five initial vertices.", flush=True)


def evidence(output):
    # The order of optional refinements need not be the same on every platform.
    rows = output.decode("ascii").splitlines()
    assert len(rows) == 4
    match = re.fullmatch(
        r"nodes 31701 depth 36 leaves 15851 P 13360 Q 2491 initial 4517535 "
        r"h_splits (\d+) simplex_splits (\d+) extra_depth (\d+) accepted (\d+)",
        rows[0],
    )
    assert match
    left, right, depth, accepted = map(int, match.groups())
    assert accepted == 4517535 + left + right and depth <= 55
    p = re.fullmatch(r"P coarse and full (\d+) (\d+) q pairs tested (\d+)", rows[1])
    q = re.fullmatch(r"Q by tilt" + r" (\d+)" * 6, rows[2])
    assert p and q
    pc, pf, pairs = map(int, p.groups())
    assert 32 * pf <= pairs <= 32 * (pf + left + right)
    n_q = sum(map(int, q.groups()))
    assert pc + pf >= 13360 * 285 and n_q >= 2491 * 285 and pc + pf + n_q == accepted
    value = float(rows[3].removeprefix("least directed pair margin "))
    assert (
        rows[3].startswith("least directed pair margin ")
        and math.isfinite(value)
        and value >= 0
    )
    print(*rows, sep="\n")


def main():
    if not __debug__ or sys.argv[1:] not in ([], ["--regenerate"]):
        raise SystemExit("Use python3 -IBS checks/seven/verify.py [--regenerate]")
    for var in (
        "OPENBLAS_NUM_THREADS",
        "BLIS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OMP_NUM_THREADS",
        "OMP_THREAD_LIMIT",
        "NUMEXPR_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
    ):
        os.environ[var] = "1"
    tree = inputs()
    print("Verified eight inputs. Price tree SHA-256", TREE, flush=True)
    for name in ("example.py", "scalar.py", "prices.py", "exterior.py"):
        subprocess.run([sys.executable, "-IBS", ROOT / name], check=True)
    with TemporaryDirectory() as d:
        work = Path(d)
        if sys.argv[1:]:
            regenerate(work, tree)
        exe = compile_program(work, "verify")
        # Each trial must fail for the specified reason before the true traversal.
        for bad, why in [
            (b"s 0 0\n", b"bad split"),
            (b"s 1 2\n", b"missing node"),
            (b"1100001 0 P\n", b"P price or wage"),
            (b"1100000 1 P\n", b"P price or wage"),
            (b"3500000 0\n", b"Q price versus maximum"),
            (b"s 0 4\ns 0 4\ns 1 4\n3500000 1\n", b"Q wage versus minimum"),
            (b"1100000 0 P\n", b"subdivision limit"),
        ]:
            result = subprocess.run([exe], input=bad, capture_output=True)
            assert result.returncode == 2 and why in result.stderr
        out = subprocess.run([exe], input=tree, capture_output=True, check=True)
        assert not out.stderr
        evidence(out.stdout)
    assert inputs() == tree
    print(
        "Seven saved blocks, all finite first alphabets. Numerical inequalities passed."
    )


if __name__ == "__main__":
    main()
