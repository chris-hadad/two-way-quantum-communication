"""Full-order continuation with signed powers and a shared four-role price."""

from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from runpy import run_path
import gzip
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from first import ROOT, PARENT, FIELD, report, pack, unpack

CORE = run_path(str(PARENT / "shortmixed/core.py"))
ENGINE = PARENT / "mixed13cover/pcheck.cpp"
CODE_HASH = "dcbb93b91563a97b461e387b3bdc6d5f1ea3df111bb3de5c9d37fb85fa699cfc"
THRESHOLD = 5000
PRICE = 160
GRIDS = {11: 72, 12: 72}


def digest(raw):
    return sha256(raw).hexdigest()


def keys(k):
    data = gzip.decompress((ROOT / f"pending{k}.txt.gz").read_bytes())
    shapes = [unpack(bytes.fromhex(line)) for line in data.decode().splitlines()]
    assert shapes == sorted(set(shapes))
    b, m = divmod(k, 10)
    for z in shapes:
        assert sum(h for a, h in z) == 13 and all(0 <= a < 32 and h > 0 for a, h in z)
        assert (
            sum(h for a, h in z if a & 8) == b and sum(h for a, h in z if a & 16) == m
        )
    return shapes


def load(k):
    raw = (ROOT / f"direct{k}.json.gz").read_bytes()
    P, fees = json.loads(gzip.decompress(raw))
    assert len(dict(fees)) == len(fees)
    assert len(set((c, p) for c, p, a, b in P)) == len(P) and all(
        0 <= c <= 3 for c, p, a, b in P
    )
    return P, dict(fees)


def profile(z, W):
    s = (0, 0, sum(x for a, x in z if a & 8), sum(x for a, x in z if a & 16))
    for v in CORE["states"]([c for _, c in z]):
        ranks = []
        for i in range(4):
            h = sum(
                (c - x if (2 * tag >> i) & 1 else x)
                * (32 if i >= 2 and tag & (2 << i) else 1)
                for x, (tag, c) in zip(v, z)
            )
            assert 0 <= h < 128
            ranks.append(h)
        key = 0
        for val in sorted(ranks[:2]) + (
            sorted(ranks[2:]) if s[2] == s[3] else ranks[2:]
        ):
            key = 128 * key + val
        yield W.get(key, 6000000)


class Charged(CORE["Direct"]):
    def start(self, k, G, P, W):
        if self.n:
            self.send([0])
        self.n = 13
        self.f = PRICE
        self.send([13, G])
        for m in range(3):
            for row in FIELD["base"]["scalar"](13, m, PRICE, G, multiplier=960):
                self.send(row)
        total = 0
        groups = []
        for i, m in enumerate((0, 0, *divmod(k, 10))):
            terms = [r[1:] for r in P if r[0] == i]
            a, b, cap = FIELD["field"]["prepare"](13, m, terms, G)
            groups.append((m, a, b))
            total += cap
        self.send([-(-total // 10)])
        for m, a, b in groups:
            self.send([m])
            for row in a.values():
                self.send([-(-x // 10) for x in row])
            for row in b.values():
                self.send([x // 10 for x in row])
        self.send([1, 6000000, len(W)])
        for key, value in W.items():
            self.send([key, value])


@contextmanager
def checker():
    assert digest(ENGINE.read_bytes()) == CODE_HASH
    with Charged(ENGINE.with_suffix("")) as worker:
        yield worker


def schedule(k, worker, shapes, G, mode="full"):
    P, W = load(k)
    worker.start(k, G, P, W)
    if mode == "test":
        subset = shapes[:: max(1, len(shapes) // 12)]
        a = worker.batch([(z, 0) for z in subset])
        b = worker.batch([(z, list(profile(z, W))) for z in subset])
        assert a == b
        report("rank and explicit agreement", len(a), min(a), max(a))
        return
    results = []
    for i in range(0, len(shapes), 384):
        batch = shapes[i : i + 384]
        result = worker.batch([(z, 0) for z in batch])
        results.extend(result)
        if i % 3840 == 0:
            report(
                k,
                G,
                "profile completed",
                len(results),
                "below floor",
                sum(v < THRESHOLD for v in results),
            )
    assert len(results) == len(shapes)
    pending = [(v, z) for v, z in zip(results, shapes, strict=True) if v < THRESHOLD]
    good = [v for v in results if v >= THRESHOLD]
    report(
        k,
        G,
        "profile",
        len(good),
        min(good, default=None),
        "pending",
        len(pending),
        "minimum",
        min(results),
        "states",
        worker.states,
        "distinct",
        worker.distinct,
    )
    return pending


def encode(rows):
    return "".join(f"{pack(z).hex()} {v}\n" for v, z in rows).encode()


if __name__ == "__main__":
    mode = sys.argv[1]
    assert sys.argv[2:] == ["11", "12"]
    assert mode in ("test", "full")
    with checker() as worker:
        for k in map(int, sys.argv[2:]):
            pending = schedule(k, worker, keys(k), GRIDS[k], mode)
            if mode == "test":
                continue
            out = encode(pending)
            dest = ROOT / f"refine{k}.txt.gz"
            assert gzip.decompress(dest.read_bytes()) == out
            print(dest.name, digest(out), flush=True)
    report("checked", mode)
