"""Run the exact readout, visibility and Pauli checks with CPython 3.12+."""

from hashlib import sha256
from pathlib import Path
import stat
import subprocess
import sys

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "readouts.py": "4061c153551f98d970b1b94b99ec446dcc5efa07eec75385f7b4151f181ccee6",
    "frames.py": "97e2a8ec9342523c8490b43d2ff64a622715dabfb35a1f558046860c016bf56a",
    "pauli.py": "050e37a396cd9ce5bbdab88eaa51ecf90a11c91f2bb072e60e000a8bb340d6d2",
    "sharp.py": "e56fd28ca611e2eef774870427d4d89d50422155ec441f3cd994e5de8889ced9",
    "endpoint.py": "72124735273d5447f4ea3eae8e6d84cdea2b937fe9c7a99d0211fd5e23344eb5",
}
OUTPUTS = {
    "readouts.py": "13af0cc9106806e217c70e9708f2e2a92a6abdfb398e2c535bca1ebe7028b69d",
    "frames.py": "72d372c07eb784fb7bb116923053a30a8470ca4290837e1953127fee15b31397",
    "pauli.py": "ed854d262b3a19c038421c50b1b7c62159506b76dc6ae9f9d50c2ca10ba9b6b3",
    "sharp.py": "2c05884e444d064b19b69fa6c94a0d8c565f512b2fcb56f27655ef326e326c06",
    "endpoint.py": "0a699172fde8c37b56d044d65c45c9c0d280cb36e920b4b49efdb0a1b3c2d920",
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
    assert PINS.keys() == OUTPUTS.keys()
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
    print("All readout, visibility and Pauli checks passed.")


if __name__ == "__main__":
    main()
