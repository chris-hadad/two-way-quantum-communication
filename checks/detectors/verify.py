"""Check the seven-file first-measurement note from a clean checkout.

Run python3 -IBS checks/detectors/verify.py with CPython 3.12 or newer.
The only build dependency is clang++ with C++20 and signed 128-bit arithmetic.
"""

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
    "corners.py": "b912138dfa40df83f5a5c6472473eed727911ace44d3f8d9e57a175776047a22",
    "lists.py": "98d57a21d76d1c425913a4f8e96b5aa6777cc4bde70fa71bc2a91c92e16e9915",
    "noise.py": "2fa767048ed1937923e785c6d6aa7b2b0db30047566d0d7a31e7725bb904e55f",
    "visibility.py": "1adb703676d345e706140ea28d2ae54ae58ca6b04c90f721c24d80c0330d91a4",
    "rectangles.cpp": "6e34eda4c80ab3a3831238fb1fbf7ff01298d21c11498db3d23b26e95533baae",
    "binary.cpp": "a46503539482494d2d8a47453121a77275976ce2818d6c1e0e3d6e0b43670149",
}
THREAD_CAPS = (
    "OPENBLAS_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
    "OMP_THREAD_LIMIT",
    "NUMEXPR_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
)


def verify_inputs():
    if ROOT.is_symlink() or not ROOT.is_dir():
        raise SystemExit("Invalid checks directory.")
    if not stat.S_ISREG(HERE.lstat().st_mode):
        raise SystemExit("Invalid verifier file.")
    for name, expected in PINS.items():
        path = ROOT / name
        try:
            valid = (
                stat.S_ISREG(path.lstat().st_mode)
                and sha256(path.read_bytes()).hexdigest() == expected
            )
        except OSError:
            valid = False
        if not valid:
            raise SystemExit(f"Missing or altered file {name}")


def execute(command):
    result = subprocess.run(command, stdin=subprocess.DEVNULL)
    if result.returncode:
        raise SystemExit(f"Check failed at {command[0]} (exit {result.returncode})")


def main():
    if (
        not __debug__
        or sys.argv[1:]
        or sys.implementation.name != "cpython"
        or sys.version_info < (3, 12)
    ):
        raise SystemExit(
            "Use CPython 3.12+ with python3 -IBS checks/detectors/verify.py"
        )
    for var in THREAD_CAPS:
        os.environ[var] = "1"
    verify_inputs()
    print("Verified six input files by SHA-256.", flush=True)
    with TemporaryDirectory() as tmp:
        for name in PINS:
            print(f"Checking {name}", flush=True)
            if name.endswith(".py"):
                execute([sys.executable, "-IBS", ROOT / name])
            else:
                exe = Path(tmp) / Path(name).stem
                execute(
                    [
                        "clang++",
                        "-std=c++20",
                        "-O3",
                        "-Wall",
                        "-Wextra",
                        "-Werror",
                        "-ftrapv",
                        ROOT / name,
                        "-o",
                        exe,
                    ]
                )
                execute([exe])
    verify_inputs()
    print("All first-measurement checks passed.")


if __name__ == "__main__":
    main()
