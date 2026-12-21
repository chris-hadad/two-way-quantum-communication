"""Run the two-block and additive checks on copies of the pinned files."""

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
    "additive.py": "1e353563b72aa5823adf5e3379a9533f83b7995a1add9ee82afdef152e7a4028",
    "columns.py": "fc981a0c4f073152a8aeac2bcbe07d8f8626218f8e1ace857c2d29328ca3adf0",
    "optimize.py": "9d846564aec61419422220dd45b2ef5ab7713329e7b6928f4ab9f851d3e465a2",
    "quadrants.cpp": "a1c881b0c669c19f25e5226ac2f04577fe1f5ac9482cfc759cbb9ea8af4290bb",
    "quadrants.py": "ed22f6ba929a59178eab995088e057924946253a490e8db1d7670fa084566baf",
    "weights.json": "836f277f5cb65fe378c14e65f1d6c797c1e92624ca2ab3e6efed2dbb56a19e67",
}


def sources():
    if ROOT.is_symlink() or not stat.S_ISREG(HERE.lstat().st_mode):
        raise SystemExit("Use the original verifier and directory")
    inputs = {}
    for name, pin in PINS.items():
        path = ROOT / name
        try:
            if stat.S_ISREG(path.lstat().st_mode):
                inputs[name] = path.read_bytes()
        except OSError:
            pass
        if name not in inputs or sha256(inputs[name]).hexdigest() != pin:
            raise SystemExit(f"Missing or altered file {name}")
    return inputs


def main():
    if not __debug__ or len(sys.argv) != 1 or sys.version_info < (3, 12):
        raise SystemExit("Use Python 3.12+ with assertions and no arguments")
    for name in ("OPENBLAS_NUM_THREADS", "BLIS_NUM_THREADS", "MKL_NUM_THREADS",
                 "OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "NUMEXPR_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
        os.environ[name] = "1"
    inputs = sources()
    with TemporaryDirectory() as tmp:
        work = Path(tmp).resolve()
        for name, blob in inputs.items():
            (work / name).write_bytes(blob)
        for name in ("columns.py", "optimize.py", "additive.py", "quadrants.py"):
            print("Checking", name, flush=True)
            subprocess.run([sys.executable, "-IBS", name], check=True, cwd=work)
        print("Checking quadrants.cpp", flush=True)
        flags = ["-std=c++20", "-O3", "-Wall", "-Wextra", "-Werror", "-ftrapv"]
        exe = work / "quadrants"
        subprocess.run(["clang++", *flags, "quadrants.cpp", "-o", exe], check=True, cwd=work)
        subprocess.run([exe], check=True, cwd=work)
        assert all((work / name).read_bytes() == blob for name, blob in inputs.items())
    assert sources() == inputs
    print("All short-bank checks passed.")


if __name__ == "__main__":
    main()
