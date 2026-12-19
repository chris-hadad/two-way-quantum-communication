"""Run python3 -IBS verify.py DIRECTORY with the three prebuilt executables."""

from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys


def large_sets():
    """Four improvements from the three overlapping cuts, at residual .035."""

    def root(x):
        return Q(isqrt(x * 10**24 // 1), 10**12)

    h = Q(35, 1000)
    p = h + (1 - (1 - Q(100, 27) * h) ** 2) / 2
    for i in range(5):
        # Lower product overlap and upper factor in L <= z P.
        assert 0 < p < Q(1, 4)
        g = (1 + root(1 - 4 * p)) / 2
        z = (Q(1, 2) + root((1 - g) / (2 * g)) + Q(1, 10**12)) ** 2
        assert 0 < z < 1
        if i < 4:
            p = min(p, h / (1 - z))
    assert p < Q(".071677") and z < Q(".498")
    print("For P > 0, P-L < .035 and leading mask size at least four, L < .498 P")


def main():
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python3 -IBS verify.py DIRECTORY")
    folder = Path(sys.argv[1]).resolve()
    for name in ("revproject", "revscalar", "revmerge"):
        if not (folder / name).is_file():
            raise SystemExit(f"Missing executable {name}")

    # Load only the adjacent source modules, even from a different cwd.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import dilation
    import even
    import odd
    import sizes

    large_sets()
    dilation.verify()
    sizes.verify()
    even.verify(folder / "revmerge")
    odd.verify(folder)
    print("Signed bounds verified for 8 through 12")


if __name__ == "__main__":
    main()
