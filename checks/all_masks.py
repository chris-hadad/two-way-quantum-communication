"""Optional cross-check without the staircase reduction. Reuse the exact verifier."""

from itertools import combinations, product
from cut_masks import D, check, checked_slope_ratios, logs, positive_part_check, ray

if not __debug__:
    raise SystemExit("Enable assertions.")


def main():
    cells = count = 0
    for choice in product((1, 2), repeat=10):
        q = [[0] * 5 for _ in range(5)]
        for (i, j), k in zip(combinations(range(5), 2), choice, strict=True):
            q[i][j] = k
            q[j][i] = 5 - k
        slopes = checked_slope_ratios(q, ray(q))
        check(logs(min(slopes))[0] >= 4 * D, choice)
        cells += positive_part_check(q)[0]
        count += 1
    check(count == 1024, count)
    print("All", count, "binary patterns passed, using", cells, "secant cells.")


if __name__ == "__main__":
    main()
