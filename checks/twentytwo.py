"""Price all center arrays at 22. Also run mixed_22.py and one_bit_slice.py."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
shared = run_path(str(HERE / "twentythree.py"))
geo = shared["geometry"]
PIN = "75acf31d968ecad8b8e26809aa74631f5749d6c0382bdd85bbcaccc83679f920"
N, LAM = 22, F(".965")
SLICE_THREE = (1, 21, 22)
SLICE_FOUR = (0, 0, 0, 21, 0, 1, 0, 0)


def schedule():
    content = (HERE / "fees22.json").read_bytes()
    if sha256(content).hexdigest() != PIN:
        raise ValueError("Changed 22-flag input")
    return json.loads(content)


def check(executable):
    data = schedule()

    def bound(labels, fee, grid, jobs):
        return shared["batch"](executable, labels, fee, grid, data["profiles"], jobs, N, LAM)

    faces, jobs = {}, []
    for a, b, c, code, amount in data["faces"]:
        ds = a, b, c
        assert ds not in faces
        faces[ds] = amount
        jobs.append((ds, geo["triples"](N, ds), code, ()))
    assert set(faces) == set(geo["quartet"]["triangles"](N))
    if executable:
        calculated = bound(3, 77, 96, jobs)
        assert all(calculated[t] >= v for t, v in faces.items())

    # Exactly three balanced candidates. Use a separate fee on each count
    # vector on eight more faces, then leave one for the fixed-bit proof.
    needed = {t for t, v in faces.items() if v <= -1540000}
    jobs = []
    for a, b, c, values in data["three"]:
        ds = a, b, c
        assert ds in needed
        needed.remove(ds)
        jobs.append((ds, geo["triples"](N, ds), -1, tuple(values)))
    assert len(jobs) == 8 and needed == {SLICE_THREE}
    if executable:
        saved = bound(3, 77, 256, jobs)
        assert min(saved.values()) > -1540000
        print("Smallest saving on eight extra faces", min(saved.values()), flush=True)

    # Four balanced candidates. Use the original faces and leave a deliberate
    # margin in the decision about which arrays get a direct comparison.
    active = set()
    count = easy = 0
    least = 10**12
    for ds in geo["opposite_pairs"](N):
        count += 1
        amounts = [faces[x] for x in geo["faces"](ds)]
        saving = max(sum(amounts) // 3, max(amounts) - 1600000)
        if saving > 10000:
            least = min(least, saving)
            easy += 1
        else:
            active.update(geo["quadruples"](N, ds))
    assert (count, len(faces), len(active)) == (50284, 458, 5154)
    print("Faces, distances, by faces, remaining types, least by faces",
          len(faces), count, easy, len(active), least, flush=True)
    assert SLICE_FOUR in active
    active.remove(SLICE_FOUR)
    overrides = {}
    for *counts, grid, code in data["overrides"]:
        z = tuple(counts)
        assert z not in overrides and 0 <= code < len(data["profiles"])
        overrides[z] = 77, grid, code, ()
    for *counts, values in data["four"]:
        z = tuple(counts)
        assert z not in overrides
        overrides[z] = 97, 96, -1, tuple(values)
    assert len(overrides) == 571 + 15 and overrides.keys() <= active
    groups = defaultdict(list)
    for z in sorted(active):
        f, grid, profile, values = overrides.get(z, (77, 48, 6, ()))
        groups[f, grid].append((z, z, profile, values))
    print("Remaining for the fixed-bit proof", SLICE_THREE, SLICE_FOUR)
    if not executable:
        print("Coverage only, numerical claims not checked")
        return
    direct = {}
    for (f, grid), tasks in sorted(groups.items()):
        direct.update(bound(4, f, grid, tasks))
    assert direct.keys() == active and min(direct.values()) > 5000
    print("Least direct saving in billionths", min(direct.values()), min(direct, key=direct.get))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--cover", action="store_true", help="Check schedule coverage only")
    group.add_argument("--engine", type=Path, help="Previously verified engine built with -DCHECK_22")
    options = parser.parse_args()
    if options.cover or options.engine:
        check(options.engine.resolve() if options.engine else None)
    else:
        with TemporaryDirectory() as folder:
            binary = Path(folder) / "prices"
            shared["build"](binary, N)
            check(binary)
