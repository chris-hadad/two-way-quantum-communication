"""Recheck the small-strength coefficient of the disjoint signed comparator."""

from fractions import Fraction as Q

import signed_bound as sb

if not __debug__:
    raise SystemExit("Enable assertions.")


def price(tab, alpha):
    # Use the common word price and polynomial remainder from the strength
    # certificate. Here the output is a bound proportional to t squared.
    _, rows, counts = tab
    y = [[Q(1)] + [Q(0)] * sb.DEG for _ in rows]
    kernel = sb.resampling(tab)
    for j in range(1, sb.DEG + 1):
        terms = [p[j] for p, _ in sb.coefficients(3, tab, y, alpha)]
        avg = sum(v * c for v, c in zip(terms, counts)) / sum(counts)
        correction = sb.solve(kernel, [v - avg for v in terms], counts)
        for row, d in zip(y, correction):
            row[j] = d if j == 1 else Q(round(d * 10**24), 10**24)
    bound = Q()
    for polynomial, tail in sb.coefficients(3, tab, y, alpha):
        zero, linear, a, b, c = polynomial
        assert zero == linear == 0 and tail >= 0
        b += max(0, c + sb.LIMIT * tail) * sb.LIMIT
        bound = max(bound, a + sb.LIMIT * max(0, b))
    return bound


def main():
    assert sb.LIMIT == Q(1, 2500) and sb.DEG == 4
    rates = []
    for shape, tab in sb.gettabs(3).items():
        if all(abs(k) < 3 for k in shape):
            for endpoint in sb.reduced(3, 2):
                rates.append(price(tab, Q(endpoint, sb.UNIT)))
    assert len(rates) == 22 and max(rates) < Q(4812, 10**8)
    assert Q(1, 5) > 8 * sb.LIMIT
    limit = 2 * Q(4812, 10**8) / 125000**2 * Q(sb.UNIT, sb.L2)
    assert limit < Q(889, 10**17)
    print("Disjoint coefficient in nats below 0.00004812.")
    print("Two disjoint signed triples, matched ceiling (bits)", float(limit))


if __name__ == "__main__":
    main()
