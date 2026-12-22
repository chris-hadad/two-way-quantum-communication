"""Replay feedback certificates, or the separate 180-site check with --counts."""

from hashlib import sha256
from pathlib import Path
import stat
import subprocess
import sys

HERE = Path(__file__).absolute()
ROOT = HERE.parent
PINS = {
    "disjoint.py": "2f43fa9ce5daacaa7cd28c4988e22c42e1cbb8d2c27b2d43d36baa1e8aa02cad",
    "totals.py": "5ac38615e2430fe778695b8f5e144bc894d35cb7aebd665d72ce8dd8b2f02e30",
    "mixed.py": "756553d5876f12bc1ef709b4eefb924cc851ee4002d8267820a566927d92b6e5",
    "selectors.txt": "96032d5253915e68888c01a0d6bca7a97a2d937c50b2df986ccbfeffe6562df5",
    "parity.py": "01c5ebb39a3f9606f8fd7ea8d7ce7c944863695c60f79550550399d8a16ac14c",
    "parity.json": "323665c9f528c6155d2281bf060b74d515046c9d1fbdf0e6b44544d5294bde57",
    "counts.py": "5e9f1d5c727b0210609d9e4819a5ac67a0d841eaeed8a6221b54972ec2ec2fe1",
}
OUTPUTS = {
    "disjoint.py": "d7923d76a32812bc0dfea646d85403624abf1c01d58570bf3ac23692f6e032fe",
    "totals.py": "3632daf915e823e3d32bbb94479ef047a1b33bc9ec7b47a67fa157ff97695a97",
    "mixed.py": "6efd16646c235cb3866bbf46f0fc9ac06c863b4b1a4bbf0949b8a872279acf25",
    "parity.py": "27b65c438c604adb5926ae24eebe532e68d3f388f71fb969dd9cc26f88994b7a",
    "counts.py": "1dd8e82714f287b9da695d9886c14416c39d48c94e883f6711431c6d6fb701e7",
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
        or sys.argv[1:] not in ([], ["--counts"])
        or sys.implementation.name != "cpython"
        or sys.version_info < (3, 12)
    ):
        raise SystemExit("Use CPython 3.12+ with assertions and at most --counts")
    verify_inputs()
    assert {n for n in PINS if n.endswith(".py")} == OUTPUTS.keys()
    counts = bool(sys.argv[1:])
    for name, digest in OUTPUTS.items():
        if (name == "counts.py") != counts:
            continue
        result = subprocess.run(
            [sys.executable, "-IB" if counts else "-IBS", ROOT / name],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            cwd=ROOT,
        )
        if (
            result.returncode
            or result.stderr
            or sha256(result.stdout).hexdigest() != digest
        ):
            sys.stderr.buffer.write(result.stderr[-1200:])
            raise SystemExit(f"Check failed for {name}")
        sys.stdout.buffer.write(result.stdout)
    verify_inputs()
    print(
        "180-site comparison passed."
        if counts
        else "Disjoint, mixed and eight-block checks passed."
    )


if __name__ == "__main__":
    main()
