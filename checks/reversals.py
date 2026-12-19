"""Reproduce the six-flag and four-answer bounds in Appendices R to V."""

from hashlib import sha256
import os
from pathlib import Path
from runpy import run_path
import subprocess
import sys
from tempfile import TemporaryDirectory

CHECKS = Path(__file__).resolve().parent
ROOT = CHECKS / "reversals"
FLAGS = ("-std=c++17", "-O3", "-ftrapv")
STRICT = ("-Wall", "-Wextra", "-Werror")
BUILD = {
    "revsix": ("short/revsix.cpp", ()),
    "revcolumns": ("short/revcolumns.cpp", ()),
    "revseven": ("short/revseven.cpp", ()),
    "revscalar": ("eight/scalars.cpp", STRICT),
    "revlayout8": ("eight/layouts.cpp", STRICT),
    "revlayout10": ("ten/layouts.cpp", STRICT),
    "revlayout12": ("twelve/layouts.cpp", STRICT),
    "revproject": ("signs/projection.cpp", STRICT),
    "revmerge": ("signs/merge.cpp", STRICT),
    "revwords": ("words/intersections.cpp", STRICT),
    "revlayers": ("words/layers.cpp", STRICT),
    "revodd9": ("odd/counts.cpp", (*STRICT, "-DLEN=9")),
    "revodd11": ("odd/counts.cpp", (*STRICT, "-DLEN=11")),
}
BINS = {
    "6": ("revsix",),
    "7": ("revcolumns", "revseven"),
    "signs": ("revscalar", "revproject", "revmerge"),
    "scales": (),
    "words": ("revwords", "revlayers"),
    "8": ("revscalar", "revlayout8"),
    "9": ("revscalar", "revodd9"),
    "10": ("revscalar", "revlayout10"),
    "11": ("revscalar", "revodd11"),
    "12": ("revscalar", "revlayout12"),
    "controls": (),
}
REQUIRES = {
    "8": ("signs",),
    "9": ("signs", "scales", "words"),
    "10": ("signs",),
    "11": ("signs", "scales", "words"),
    "12": ("signs",),
}
USAGE = (
    "Use python3 -IBS checks/reversals.py "
    "[6 7 8 9 10 11 12 signs scales words controls] [--compiled DIRECTORY] "
    "or --build DIRECTORY. Omit groups for all checks."
)


def inputs():
    pins = run_path(str(CHECKS / "replay.py"))["PINS"]
    for name, expected in pins.items():
        if not name.startswith("reversals/") and name not in (
            "reversals.py",
            "projections.py",
        ):
            continue
        p = CHECKS / name
        if (
            p.is_symlink()
            or not p.is_file()
            or sha256(p.read_bytes()).hexdigest() != expected
        ):
            raise SystemExit("Missing or changed " + name)


def choices(args):
    if len(args) == 2 and args[0] == "--build":
        return list(BINS), Path(args[1]), "build"
    directory = None
    if len(args) >= 2 and args[-2] == "--compiled":
        args, directory = args[:-2], Path(args[-1])
    if len(set(args)) != len(args) or any(a not in BINS for a in args):
        raise SystemExit(USAGE)
    required = set(args)
    for k in args:
        required.update(REQUIRES.get(k, ()))
    return [k for k in BINS if not args or k in required], directory, "check"


def build(folder, names):
    if any((folder / name).exists() or (folder / name).is_symlink() for name in names):
        raise SystemExit("Use a fresh build location.")
    for name, (src, flags) in BUILD.items():
        if name in names:
            subprocess.run(
                ["clang++", *FLAGS, *flags, src, "-o", str(folder / name)],
                cwd=ROOT,
                check=True,
            )


def compare(key, work):
    def invoke(src, *args):
        subprocess.run([sys.executable, "-IBS", src, *args], cwd=ROOT, check=True)

    if key in ("6", "7"):
        invoke("short/verify.py", key, str(work))
    elif key in ("signs", "words"):
        invoke(key + "/verify.py", str(work))
    elif key == "scales":
        invoke("scales/check.py")
        invoke("scales/edge.py")
    elif key in ("9", "11"):
        invoke("odd/verify.py", key, str(work))
    elif key == "controls":
        invoke("odd/controls.py")
    else:
        folder = {"8": "eight", "10": "ten", "12": "twelve"}[key]
        invoke(folder + "/verify.py", str(work))


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    selected, directory, action = choices(sys.argv[1:])
    inputs()
    for name in (
        "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OMP_NUM_THREADS",
        "OMP_THREAD_LIMIT",
        "BLIS_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "NUMEXPR_NUM_THREADS",
    ):
        os.environ[name] = "1"
    names = {name for key in selected for name in BINS[key]}
    if directory is not None and (directory.is_symlink() or not directory.is_dir()):
        raise SystemExit("Supply an existing directory.")
    if action == "build":
        build(directory.resolve(), names)
        print(f"Built {len(names)} programs. No numerical result yet.")
        return
    with TemporaryDirectory() as td:
        work = directory.resolve() if directory is not None else Path(td).resolve()
        if directory is None:
            build(work, names)
        for name in sorted(names):
            p = work / name
            if p.is_symlink() or not p.is_file() or not os.access(p, os.X_OK):
                raise SystemExit(f"Missing executable {name}")
        for k in selected:
            print("Checking", k, flush=True)
            compare(k, work)
    inputs()
    if selected == list(BINS):
        print("All reversal checks passed at six through twelve flags.")
    else:
        print("Selected groups only:", *selected)


if __name__ == "__main__":
    main()
