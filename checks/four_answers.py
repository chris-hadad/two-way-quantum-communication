"""Check every four-answer configuration at the shorter certified lengths."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import lzma
from pathlib import Path
from runpy import run_path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = {
    "quartet.py",
    "three_centers.py",
    "competing.py",
    "coincidence.py",
    "twentythree.py",
    "affine_refunds.py",
    "projections.py",
}
ENGINES = {
    "axes": "axes.cpp",
    "hinge": "hinge13/hinge.cpp",
    "rankmin": "three_balanced13/rankmin.cpp",
    "direct13": "three_balanced13/direct13.cpp",
    "charged13": "three_balanced13/charged13.cpp",
    "pcheck": "mixed13cover/pcheck.cpp",
    "edges13": "mixed13cover/edges13.cpp",
    "chains": "mixed14/chains.cpp",
    "charged": "mixed14/charged.cpp",
    "edges": "mixed15/edges.cpp",
    "order": "mixed/order.cpp",
    "direct": "shortmixed/direct.cpp",
    "mark": "shortmixed/mark.cpp",
}
CONTROLS = (
    "axis_controls.py",
    "shortblocks/controls.py",
    "three_blocks/controls.py",
    "hinge13/controls.py",
    "paired_orders.py",
    "mixed13cover/controls.py",
    "three_balanced13/controls.py",
    "two_balanced13/first.py controls",
    "two_balanced13/direct.py test 11 12",
    "two_balanced13/controls.py",
    "mixed15/controls.py",
    "mixed14/controls.py",
    "shared/controls.py",
    "mixed/controls.py",
    "shortmixed/controls.py",
    "midmixed/controls.py",
)
THIRTEEN = {
    "balanced": ("shorter.py", "coverage13.py"),
    "three": ("three_balanced13/verify.py",),
    "two": (
        "two_balanced13/heights.py",
        "two_balanced13/direct.py full 11 12",
        "two_balanced13/replay.py",
    ),
    "one-or-none": ("mixed13cover/verify.py",),
}
MIXED = {
    21: ("mixed/singles.py", "mixed/verify.py"),
    20: ("mixed/twenty.py",),
    19: ("shortmixed/verify.py 19",),
    18: ("shortmixed/verify.py 18",),
    17: ("midmixed/verify.py 17",),
    16: ("midmixed/verify.py 16",),
    15: ("mixed15/verify.py",),
    14: ("mixed14/verify.py",),
    13: tuple(job for group in THIRTEEN.values() for job in group),
}


def prepare(tmp, compiled):
    pins = run_path(str(HERE / "replay.py"))["PINS"]
    for name, digest in pins.items():
        if not name.startswith("shorter/") and name not in BASE:
            continue
        source = HERE / name
        if source.is_symlink() or not source.is_file():
            raise SystemExit("Missing " + name)
        data = source.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise SystemExit("Changed " + name)
        unpack = name.endswith(".xz") and name not in {
            "shorter/axes13.json.xz",
            "shorter/more_pairs.json.xz",
        }
        target = tmp / (name.removesuffix(".xz") if unpack else name)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as dest:
            dest.write(lzma.decompress(data) if unpack else data)
    directory = tmp / "shorter"
    for key, path in ENGINES.items():
        source = directory / path
        exe = source.with_suffix("")
        if compiled is None:
            subprocess.run(
                [
                    "clang++",
                    "-std=c++17",
                    "-O3",
                    "-Wall",
                    "-Wextra",
                    "-Werror",
                    source,
                    "-o",
                    exe,
                ],
                check=True,
            )
        else:
            binary = compiled / key
            if not binary.is_file() or binary.is_symlink():
                raise SystemExit("Supply a separately verified executable for " + key)
            shutil.copy(binary, exe)
    return directory


def compute(directory, command):
    name, *args = command.split()
    script = directory / name
    result = subprocess.run(
        [sys.executable, "-IBS", script.name, *args],
        cwd=script.parent,
        stdout=subprocess.PIPE,
        check=True,
    )
    if not result.stdout.strip():
        raise RuntimeError("Empty output from " + command)
    return ("Checking " + command + "\n").encode() + result.stdout


def schedule(directory, groups, jobs):
    """Each child reads the same checked files. Print results in a fixed order."""

    def block(commands):
        return b"".join(compute(directory, command) for command in commands)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = []
        try:
            for commands in groups:
                futures.append(pool.submit(block, commands))
            for result in futures:
                sys.stdout.buffer.write(result.result())
                sys.stdout.buffer.flush()
        finally:
            for pending in futures:
                pending.cancel()


def full(directory, lengths, jobs):
    # The largest groups go first. Advance to a new group as soon
    # as an earlier one exits. Only the final set gives coverage.
    work = {
        (n, None): (f"shared/evidence.py {n}", f"axes.py {n}", *MIXED[n])
        for n in lengths
        if n != 13
    }
    if 13 in lengths:
        work.update({(13, name): commands for name, commands in THIRTEEN.items()})
    order = [
        (13, "two"),
        (14, None),
        (13, "one-or-none"),
        (15, None),
        (16, None),
        (17, None),
        (18, None),
        (19, None),
        (13, "three"),
        (13, "balanced"),
        (20, None),
        (21, None),
    ]
    assert len(set(order)) == len(order) and work.keys() <= set(order)
    print("Length groups", len(work), "concurrency limit", jobs, flush=True)
    schedule(directory, [work[k] for k in order if k in work], jobs)
    for n in sorted(lengths):
        print("Passed both cut shapes at length", n, flush=True)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", nargs="*", type=int, metavar="N")
    parser.add_argument(
        "--controls", action="store_true", help="Small and adverse tests only"
    )
    parser.add_argument(
        "--compiled", type=Path, help="Directory of independently verified programs"
    )
    parser.add_argument(
        "--part",
        choices=tuple(THIRTEEN),
        help="With length 13 only, select a group by the number of balanced answers.",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=3,
        choices=(1, 2, 3),
        help="Maximum number of single-threaded proof groups to run at once (default 3).",
    )
    args = parser.parse_args()
    if args.part and args.lengths != [13]:
        parser.error("Select only length 13 for a partial run.")
    if args.controls and args.lengths:
        parser.error("Use the controls alone.")
    if set(args.lengths) - MIXED.keys() or len(args.lengths) != len(set(args.lengths)):
        parser.error("Choose distinct lengths from " + str(sorted(MIXED)))

    with TemporaryDirectory() as tmp:
        directory = prepare(Path(tmp), args.compiled)
        if not args.lengths:
            schedule(directory, [(test,) for test in CONTROLS], args.jobs)
        if args.controls:
            print("Controls passed. Full verification requires all lengths.")
            return
        if args.part:
            schedule(directory, [THIRTEEN[args.part]], 1)
            print("Selected group only.", args.part)
            return
        full(directory, args.lengths or MIXED, args.jobs)
    if args.lengths:
        print("Selected lengths only.")
    else:
        print("All shorter four-answer comparisons passed.")


if __name__ == "__main__":
    main()
