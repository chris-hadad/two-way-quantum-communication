"""Two candidates with a singleton each at length 20."""

from itertools import product


def singles(d):
    """Both balanced candidates plus one with a singleton. Sort the balanced pair."""
    for a in [0, 1]:
        k = d - a
        for u, v, b in product(range(20 - k), range(k + 1), range(2)):
            if (v, b) <= (k - v, b ^ a):
                yield d, a, b, u, v


def opposite(signature):
    d, a, b, u, v = signature
    return d, a, b ^ a, u, d - a - v


def blocks(size, p, q):
    for overlap in range(max(0, p + q - size), min(p, q) + 1):
        yield (size - p - q + overlap, p - overlap, q - overlap, overlap)


def shapes(pending):
    """Use the sorted balanced pair from the first mixed candidate."""
    for first, other in product(sorted(pending), repeat=2):
        if first[0] != other[0]:
            continue
        d, a, b, u, v = first
        for second in sorted({other, opposite(other)}):
            _, c, g, y, z = second
            if a == c:
                # Common exceptional position.
                for left in blocks(19 - d + a, u, y):
                    for right in blocks(d - a, v, z):
                        yield left + right + (1,), ((a, b, g),)
            # Distinct exceptional positions. h is the first mixed sign at the
            # second exceptional site. j is the second sign at the first site.
            for h, j in product(range(2), repeat=2):
                for left in blocks(18 - d + a + c, u - h * (1 - c), y - j * (1 - a)):
                    for right in blocks(d - a - c, v - h * c, z - j * a):
                        yield left + right + (1, 1), ((a, b, j), (c, h, g))


def orientations(dims, special):
    """Signs and dimension order at every candidate. Put its singleton last."""
    assert min(dims) >= 0 and sum(dims) == 20 and len(dims) == 8 + len(special)
    for vertex in range(4):
        if vertex == 0:
            signs = (0,) * len(dims)
        else:
            bit = (2, 0, 1)[vertex - 1]
            signs = tuple((i >> bit) & 1 for i in range(8)) + tuple(
                r[vertex - 1] for r in special
            )
        order = list(range(len(dims)))
        if vertex == 2 and len(special) == 2:
            order[-2:] = reversed(order[-2:])
        yield signs, order


def mapping(dims, signs, order):
    start = 1
    strides = []
    for n in dims:
        strides.append(start)
        start *= n + 1
    result = [0]
    for i in order:
        if dims[i]:
            values = range(dims[i], -1, -1) if signs[i] else range(dims[i] + 1)
            result = [k * strides[i] + z for k in values for z in result]
    return result
