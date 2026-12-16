"""Read literal early data and drive the two-placement integer proof."""
from ast import literal_eval
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys


def records():
    src = Path(__file__).resolve().parent/"bands.py"
    bands = literal_eval(src.read_text().split("BANDS = ")[1])[:6]
    assert len(bands) == 6
    joins = [0, 36000, 54000, 93000, 150000, 240000, 375000]
    for i, (weights, slopes, left, right) in enumerate(bands):
        assert len(weights) == 9 and all(len(s) == 3 and not s[2] for s in slopes)
        assert [left[0], right[0]] == joins[i:i+2]
        points = [left[0], right[0]] if i < 5 else [240000, 250000, 300000, 375000]
        yield weights, slopes, left, right, points


def blend(left, right, x, placement):
    u = F(x-left[0], right[0]-left[0])
    assert 0 <= u <= 1
    a, b = (v[1:3]+v[3+placement] for v in (left, right))
    data = [27*((1-u)*low+u*r) for low, r in zip(a, b)]
    assert len(data) == 7 and all(t.denominator == 1 for t in data)
    return tuple(map(int, data))


def stream(bands):
    yield [len(bands)]
    for weights, slopes, left, right, points in bands:
        yield weights
        yield [len(slopes)]
        for s in slopes:
            yield s[:2]
        yield [len(points)]
        for placement in range(2):
            for x in points:
                yield [x, *blend(left, right, x, placement)]


def text(bands):
    return "".join(" ".join(map(str, line))+"\n" for line in stream(bands))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    data = list(records())
    if len(sys.argv) == 3 and sys.argv[2] == "--pilot":
        data = data[:1]
    elif len(sys.argv) != 2:
        raise SystemExit("python3 -B run.py executable [--pilot]")
    subprocess.run([Path(sys.argv[1]).resolve()], input=text(data), text=True, check=True)
