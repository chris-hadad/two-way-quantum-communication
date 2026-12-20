"""Replay the matched-preparation checks with CPython 3.12 or newer.

From the repository root, run python3 -IBS checks/marginals/verify.py.
All three calculations use the standard library.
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
    "physical.py": "8f101d9ccd6f749ed2e8dd400a089088bce23cc9744bd0ce65251ffd03968ded",
    "words.py": "af2fc574fc51df21b55f4f28e240d1e0746eb7b2a58477242990709499d93639",
    "bounds.py": "4e746b63b19e7699b94102fbe839b97e14552f6f85b0f73dad1f5e1450dbca8b",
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
        raise SystemExit("Use CPython 3.12+ with python3 -IBS checks/marginals/verify.py")
    for var in THREAD_CAPS:
        os.environ[var] = "1"
    verify_inputs()
    print("Verified three input files by SHA-256.", flush=True)
    for name in PINS:
        print(f"Running {name}", flush=True)
        result = subprocess.run([sys.executable, "-IBS", ROOT / name])
        if result.returncode:
            raise SystemExit(f"Check failed: {name} (exit {result.returncode})")
    verify_inputs()
    print("All three matched-preparation checks passed.")


if __name__ == "__main__":
    main()
