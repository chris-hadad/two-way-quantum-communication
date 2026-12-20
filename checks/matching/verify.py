"""Replay the ordered-yield paper checks with CPython 3.12 or newer.

From the repository root, run python3 -IBS checks/matching/verify.py.
Both calculations use the standard library.
"""

from hashlib import sha256
import os
from pathlib import Path
import stat
import subprocess
import sys

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "example.py": "fa0da90a51b2cb02568410cc3d07fb6122a694ff2adfe6ef2f2e60d85d1e005b",
    "rates.py": "684fadc381939b5240e21d4ffb1044f9d41764eb51792f23d300d5805cbda27e",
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


def main():
    if (
        not __debug__
        or sys.argv[1:]
        or sys.implementation.name != "cpython"
        or sys.version_info < (3, 12)
    ):
        raise SystemExit(
            "Use CPython 3.12+ with python3 -IBS checks/matching/verify.py"
        )
    for var in THREAD_CAPS:
        os.environ[var] = "1"
    verify_inputs()
    print("Verified two input files by SHA-256.", flush=True)
    for name in PINS:
        print(f"Running {name}", flush=True)
        result = subprocess.run([sys.executable, "-IBS", ROOT / name])
        if result.returncode:
            raise SystemExit(f"Check failed: {name} (exit {result.returncode})")
    verify_inputs()
    print("Both ordered-yield paper checks passed.")


if __name__ == "__main__":
    main()
