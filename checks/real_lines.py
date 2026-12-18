"""Five flags with arbitrary finite first answers. Run from a clean export."""

import argparse
from hashlib import sha256
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "groups", nargs="*", help="Optional distinct group codes for a partial check"
    )
    parser.add_argument(
        "--engine", type=Path, help="Use a separately verified build of orient.cpp"
    )
    args = parser.parse_args()
    if args.engine and (args.engine.is_symlink() or not args.engine.is_file()):
        parser.error("Supply a separately verified executable for orient.cpp.")
    directory = Path(__file__).resolve().parent
    inputs = run_path(str(directory / "replay.py"))["PINS"]
    for name, digest in inputs.items():
        if name.startswith("line_simplex/"):
            path = directory / name
            if (
                path.is_symlink()
                or not path.is_file()
                or sha256(path.read_bytes()).hexdigest() != digest
            ):
                raise SystemExit("Missing or changed " + name)
    source = directory / "line_simplex"
    groups = ["04"] + [f"{i}{j}" for i in (1, 2, 3) for j in range(5)]
    if set(args.groups) - set(groups) or len(set(args.groups)) != len(args.groups):
        parser.error("Use distinct entries of " + str(groups))

    def python(*argv):
        subprocess.run([sys.executable, "-IBS", *argv], cwd=source, check=True)

    with TemporaryDirectory() as tmp:
        exe = args.engine.resolve() if args.engine else Path(tmp) / "orient"
        if not args.engine:
            subprocess.run(
                ["clang++", "-std=c++17", "-O3", "-ftrapv", "orient.cpp", "-o", exe],
                cwd=source,
                check=True,
            )
        python("tails.py")
        python("controls.py", exe)
        python("replay.py", exe, *args.groups)
    if set(args.groups or groups) == set(groups):
        print("All five-flag line comparisons passed.")
    else:
        print("Selected groups only.")


if __name__ == "__main__":
    main()
