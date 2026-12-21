"""Run both qubit-instrument checks with the Python standard library."""

from hashlib import sha256
from pathlib import Path
import stat
import subprocess
import sys

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "flags.py": "09eb667df80074c74a04292c123ac9ce6f799919662bbb362ffa96027cdf7d48",
    "pauli.py": "2c1260b4a648a139af3122b04d5be99a2334bf6593bf6255ff47665fddef65ec",
}
OUTPUTS = {
    "flags.py": "623c13d45da05a3b6ab4194dcf9a2267244f838752d554b3b18c9b78964b7191",
    "pauli.py": "ac4dd0739fdf199184f19c7d8ca52c56baf8ef1474c4c1a9df0dbf1478d546e5",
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


def main():
    if not __debug__ or sys.argv[1:] or sys.version_info < (3, 12):
        raise SystemExit("Use Python 3.12+ with assertions and no arguments")
    verify_inputs()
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
    print("All qubit instrument checks passed.")


if __name__ == "__main__":
    main()
