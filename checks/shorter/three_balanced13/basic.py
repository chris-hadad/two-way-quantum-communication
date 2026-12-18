"""Enumerate triples of balanced candidates and all positive singleton counts."""

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from itertools import permutations
from math import prod
import json
import zlib

if not __debug__:
    raise SystemExit("Assertions required")
HERE = Path(__file__).resolve().parent
prior = run_path(str(HERE.parent / "shortmixed/basic.py"))
c = prior["c"]
s = prior["s"]
engine = s["mix"]
fields = run_path(str(HERE.parent / "midmixed/fields.py"))
simple = run_path(str(HERE.parent / "mixed/powers.py"))
N = 13
FLOORS = {
    40: (0, -12, 781, 1927),
    45: (
        0,
        124,
        1197,
        2370,
        2386,
        2711,
        3293,
        3319,
        3596,
        3897,
        3403,
        4137,
        3814,
        4712,
    ),
    55: (0, 166, 1666, 3174),
}
COUNTS = [19355, 22278, 10950, 13222, 9450, 5610, 5311, 4630, 526, 2889, 114, 198, 0]


def saving(f, count, score):
    return (f * 1000 - N * 781) * 250 * count - (-(-10 * score // (1 << N)))


def verified():
    packed = (HERE / "basic.z").read_bytes()
    assert (
        sha256(packed).hexdigest()
        == "ad0e3f732f4bf0c2804e9c6792a37b8f76358a8ee9588a7e22f60497bfba1423"
    )
    singles, terms, groups = json.loads(zlib.decompress(packed))
    scores = {}
    for f, m, g, powers, edges in singles:
        G = 1024 if f == 45 and m <= 2 else 640 if m == 1 else 384
        scores[f, m] = fields["single"](
            N, m, g, powers, edges, multiplier=960, f=f, grid=G
        )
    assert len(terms) == 6
    for m, T in enumerate(terms, 4):
        scores[45, m] = saving(45, 1, simple["estimate"](N, m, 45, 512, T))
    faces = {}
    with engine["Engine"]() as e:
        for m in range(10, 14):
            e.start(N, m, 45, 48)
            v, w = e.order([N - m, m], [0] * ((m + 1) * (14 - m)))
            assert not w
            scores[45, m] = saving(45, 1, v)
        assert set(scores) == {
            (f, m) for f, L in FLOORS.items() for m in range(1, len(L))
        }
        for key, v in scores.items():
            assert v >= 1000 * FLOORS[key[0]][key[1]], (key, v)
        print("Single lower savings in billionths", sorted(scores.items()), flush=True)
        for f, rows in groups:
            assert f in FLOORS and f not in faces
            faces[f] = {}
            e.start(N, 0, f, 184)
            for value, ds, W in rows:
                key = tuple(ds)
                assert key not in faces[f]
                z = s["face"](N, *key)
                assert len(W) == prod(x + 1 for x in z)
                cost = 0
                common = None
                for flip in [(0, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 1)]:
                    p, q = e.order(z, [W[i] for i in prior["reverse"](z, flip)])
                    cost += p
                    if common is None:
                        common = q
                    assert q == common
                amount = saving(f, 3, cost + common)
                assert amount >= 1000 * value - 500, (key, value, amount)
                faces[f][key] = value
            assert set(faces[f]) == {key for key, z in s["all_three"](N)}
            print(
                f,
                "triangles, minimum nominal saving",
                len(faces[f]),
                min(faces[f].values()),
                flush=True,
            )
        assert set(faces) == set(FLOORS)
        print("Orders and states", e.orderings, e.active, e.cells, flush=True)
    return faces


def normalize(z):
    """Restart the column signs at the new first label. The mixed candidate stays last."""
    choices = []
    for a, b, d in permutations((0, 1, 2)):
        row = []
        for h, r in z:
            u = 2 * h
            tag = ((u >> b) & 1) + 2 * ((u >> d) & 1) + 4 * ((u >> 3) & 1)
            if (u >> a) & 1:
                tag ^= 7
            row.append((tag + (h & 16), r))
        choices.append(tuple(sorted(row)))
    return min(choices)


def remaining(faces, mark, m):
    before = mark.count
    todo = set()
    for key, z in s["all_three"](N):
        allowed = (45, 40, 55) if m <= 3 else (45,)
        if any(faces[f][key] + FLOORS[f][m] >= 10 for f in allowed):
            continue
        pending = None
        for f in allowed:
            score = faces[f][key] + FLOORS[f][m]
            batch = mark.score(z, m, s["low_three"](z, f), s["low"](N, m, f))
            cases = {
                (e, i)
                for e, v in batch
                for i, q in enumerate(v)
                if score + q // (100 << N) < 10
            }
            pending = cases if pending is None else pending & cases
            if not pending:
                break
        for e, i in pending:
            todo.add(normalize(c["shape"](N, key, e, i)))
    assert len(todo) == COUNTS[m - 1], (m, len(todo))
    print(
        "m, shifts, direct cases, count cells",
        m,
        mark.count - before,
        len(todo),
        sum(prod(x + 1 for k, x in z) for z in todo),
        flush=True,
    )
    return sorted(todo)


if __name__ == "__main__":
    faces = verified()
    with s["Mark"]() as mark:
        for m in range(1, 14):
            remaining(faces, mark, m)
        print("Total", mark.calls, mark.jobs, mark.count, sum(COUNTS))
