"""Reproduce the eight-block bounds with the standard library alone."""

from hashlib import sha256
import os
from pathlib import Path
import stat
import subprocess
import sys

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "prefixes.py": "a1439733a860c901e720ede03891dc0613758755ba7811573025d51e3d39ef1e",
    "swap.py": "e806870e991a5a32059d7cacf9729c4510e323d84c01ece99096fb25bc9391d6",
    "signal.py": "bf5fc158a4afa075c5bb2d0dd6ac01cca52c1eb0dea6a7ab760572b1a7da22ac",
}


def verify_inputs():
    if ROOT.is_symlink() or not stat.S_ISREG(HERE.lstat().st_mode):
        raise SystemExit("Use regular files in the original checks directory.")
    for name, expected in PINS.items():
        path = ROOT / name
        try:
            valid = (stat.S_ISREG(path.lstat().st_mode)
                     and sha256(path.read_bytes()).hexdigest() == expected)
        except OSError:
            valid = False
        if not valid:
            raise SystemExit(f"Missing or altered file {name}")


def main():
    if (not __debug__ or sys.argv[1:] or sys.implementation.name != "cpython"
            or sys.version_info < (3, 12)):
        raise SystemExit("Use CPython 3.12+ with python3 -IBS checks/eight-tests/verify.py")
    for name in (
        "OPENBLAS_NUM_THREADS", "BLIS_NUM_THREADS", "MKL_NUM_THREADS",
        "OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "NUMEXPR_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
    ):
        os.environ[name] = "1"
    verify_inputs()
    for name in PINS:
        print(f"Checking {name}", flush=True)
        result = subprocess.run([sys.executable, "-IBS", ROOT / name], stdin=subprocess.DEVNULL)
        if result.returncode:
            raise SystemExit(f"{name} failed with exit {result.returncode}")
    verify_inputs()
    print("All eight-block checks passed.")


if __name__ == "__main__":
    main()
