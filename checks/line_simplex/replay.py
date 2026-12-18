"""Verify independent orientation groups. Use -IBS replay.py /path/to/exe [10 11 ...]."""

import hashlib
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Use assertions.")
CASES = ["04"] + [str(i) + str(j) for i in (1, 2, 3) for j in range(5)]


def check(key, stdout, stderr):
    record = stderr.decode().split()
    assert len(record) == 10 and record[:3] == ["pass", *key], record
    count, leaves, depth = map(int, record[3:6])
    assert count == 2 * leaves - 1 and 1 <= depth <= 45
    lines = stdout.decode().splitlines()
    assert len(lines) == count
    pending = [0]
    last = 0
    for line in lines:
        a, b, c = line.split()
        d = pending.pop()
        last = max(d, last)
        if a == "s":
            assert 0 <= int(c) < int(b) < 5
            pending.extend([d + 1, d + 1])
        else:
            assert (
                abs(int(a)) < 100000 and 0 <= int(b) < 100000 and abs(int(c)) < 150000
            )
    assert not pending and last == depth
    return hashlib.sha256(stdout).hexdigest()


def inventory():
    rows = [line.split() for line in Path("tree-hashes.txt").read_text().splitlines()]
    assert [key for key, n, digest in rows] == CASES
    return {key: (int(n), digest) for key, n, digest in rows}


def run(exe, keys):
    leaves = 0
    expected = inventory()
    assert len(set(keys)) == len(keys) and set(keys) <= set(CASES)
    for key in keys:
        t = subprocess.run([exe, *key], capture_output=True)
        if t.returncode:
            print(key, t.returncode, t.stderr.decode(), flush=True)
            raise RuntimeError("inconclusive")
        sha = check(key, t.stdout, t.stderr)
        assert (len(t.stdout), sha) == expected[key]
        leaves += int(t.stderr.split()[4])
        print(t.stderr.decode().strip(), len(t.stdout), sha, flush=True)
    return leaves


if __name__ == "__main__":
    sectors = sys.argv[2:] or CASES
    total = run(sys.argv[1], sectors)
    if sectors == CASES:
        assert total == 82991
    print("Verified", len(sectors), "groups and", total, "leaves.")
