"""Replay the finite first-report checks with CPython 3.12 or newer.

From the repository root, run python3 -IBS checks/reports/verify.py.
All six calculations use the standard library.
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
    "simplex.py": "be25c76c17fa58895087e268af2cff5aaa6ca596fb06b73bf1b7d946c9c56bca",
    "boxes.py": "a0676b5c1f3fdc0a7a8715094bcc0f337425578b47193a4d5ca2c17f060d27fd",
    "groups.py": "5a174dbeee066c968ab3231000c7b86350a6f747588f2fe2fb27cdedb7c9523d",
    "physical.py": "d7e1e5242919746355b1ed4af1f77fa2df9a0ef212fea7243d20c099494a5f77",
    "compression.py": "79977ef8b6b2c49e1377fe603804a93783078fe098b637bde62308e618c9eebf",
    "triple.py": "458aa5274defbf9b3a281c312bb79f63d9ecf6d5a017dea37d2eb24de9888296",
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
        raise SystemExit("Use CPython 3.12+ with python3 -IBS checks/reports/verify.py")
    for var in THREAD_CAPS:
        os.environ[var] = "1"
    verify_inputs()
    print("Verified six input files by SHA-256.", flush=True)
    for name in PINS:
        print(f"Running {name}", flush=True)
        result = subprocess.run([sys.executable, "-IBS", ROOT / name])
        if result.returncode:
            raise SystemExit(f"Check failed: {name} (exit {result.returncode})")
    verify_inputs()
    print("All six first-report checks passed.")


if __name__ == "__main__":
    main()
