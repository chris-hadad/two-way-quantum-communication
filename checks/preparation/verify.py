"""Run the two-block preparation checks with CPython 3.12+."""

from hashlib import sha256
from pathlib import Path
import stat
import subprocess
import sys

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "rows.py": "a66858b48892c55cbb074d97327e9caf7803919e5a0bfa82caa47bc33ced3979",
    "prices.txt": "fd9ba8d7e7dd2469a93d85a7c294095be2530e9c2a7755ccf70a1b4ec0b68757",
    "anchors.txt": "01f271d44ac071938377daf2e04df5fee04332122c9960aa175b310f8801c344",
    "coverage.py": "cedaac74821b435289ec612b0068c250b0ada785d3e7d6f28e9a2ddd8dc819b1",
    "choices.py": "9f91e0aa1e2d18946c4e0adb31a2f55a8bdd4e07e09009efe0063445d10919b3",
    "trial.py": "3639f80132c5f0da72c1ed04e18420c666934df1eea9358431cc04fcb687f9a9",
}
OUTPUTS = {
    "rows.py": "e055210507bd94a4429d9a28ab00f28b8609f73d2606177fc84abd0fdda42cfd",
    "coverage.py": "df7d7c3346d3538bdf41025d89406e10fc041ed4d52d1d5d07f9505c6476ebd3",
    "choices.py": "0b60f98695463d9e2966fa83b26ef0fa3087e7b5dfd0b507d137086a6f79ed7f",
    "trial.py": "b3a5a7da6025a421a39326007fcea356c3637abc25e14c8392f0dfa49c7aaff4",
}


def verify_inputs():
    if ROOT.is_symlink() or not ROOT.is_dir() or not stat.S_ISREG(HERE.lstat().st_mode):
        raise SystemExit("Use the original verifier and directory")
    for name, expected in PINS.items():
        path = ROOT / name
        try:
            ok = (
                stat.S_ISREG(path.lstat().st_mode)
                and sha256(path.read_bytes()).hexdigest() == expected
            )
        except OSError:
            ok = False
        if not ok:
            raise SystemExit(f"Missing or altered file {name}")

    if {p.name for p in ROOT.iterdir()} != set(PINS) | {HERE.name}:
        raise SystemExit("Unexpected files in the checks directory")


def main():
    if (
        not __debug__
        or sys.argv[1:]
        or sys.implementation.name != "cpython"
        or sys.version_info < (3, 12)
    ):
        raise SystemExit("Use CPython 3.12+ with assertions and no arguments")
    verify_inputs()
    assert {n for n in PINS if n.endswith(".py")} == OUTPUTS.keys()
    for name, digest in OUTPUTS.items():
        result = subprocess.run(
            [sys.executable, "-IBS", ROOT / name],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            cwd=ROOT,
        )
        if (
            result.returncode
            or result.stderr
            or sha256(result.stdout).hexdigest() != digest
        ):
            raise SystemExit(f"Check failed for {name}")
        sys.stdout.buffer.write(result.stdout)
    verify_inputs()
    print("All two-block preparation checks passed.")


if __name__ == "__main__":
    main()
