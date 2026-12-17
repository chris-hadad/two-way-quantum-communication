"""Upper linear interpolants on the squared-projection grid."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

source = run_path(str(Path(__file__).resolve().parent / "projections.py"))
D = 10**10
Q = source["D"]
assert Q == 100*D


def ceil(a, b):
    return -(-a // b)


def cost(lam, f):
    """Return h rounded up in internal units Q."""
    q = (1-lam)/(1+lam)
    h = f + lam-1 + 2*sum(q**j/j for j in range(1, 32, 2))
    h += 2*abs(q)**33/(33*(1-q*q))
    return ceil(h.numerator*Q, h.denominator)


def log_upper(a, b):
    """Upper bound on Q times log(a/b) for 1/2 <= a/b <= 1."""
    assert 0 < a <= b <= 2*a
    t = (b-a)*Q//(a+b)
    square = t*t//Q
    s, power = 0, t
    for j in range(1, 26, 2):
        s += (2*power)//j
        power = power*square//Q
        if not power:
            break
    return -s


@lru_cache(maxsize=1)
def negative_planes():
    """Refine the shifted squares of the original projection proof."""
    planes = []
    for i in range(3072, 4096):
        b = F(i, 4096)
        w = b*(1-b*b)
        u = source["exp_hi"](1-1/b**2)/b**6
        eps = F(1 if i >= 3374 else 3 if i >= 3280 else 6 if i >= 3202 else 15, 1000)
        t = source["exp_hi"](1-1/(w+eps)**2)
        assert w+eps < b and t <= u*eps**2
        planes.append(tuple(source["up"](Q*x) for x in (u, -2*u*w, u*w*w+t)))
    return sorted(planes, key=lambda row: -row[1])


@lru_cache(maxsize=64)
def lower_lines(A):
    """Lower envelope of the negative-slope upper planes at fixed A."""
    stack = []
    for u, c, d in negative_planes():
        m = c*A.denominator
        b = u*A.denominator+d*A.numerator
        assert not stack or stack[-1][0] > m
        while len(stack) >= 2:
            r, s = stack[-2]
            t, v = stack[-1]
            if (b-v)*(r-t) > (v-s)*(t-m):
                break
            stack.pop()
        stack.append((m,b))
    return tuple(reversed(stack))


def positive(x, y, den, h, m):
    """Tangent line for the positive-slope family at p = m/den."""
    p = min(den, max(den//2, m))
    base = (h+log_upper(p, den))*p*den
    delta = Q*(den-p)
    scale = p*den*(Q//D)
    return (max(0, ceil(base+x*delta, scale)), max(0, ceil(base+y*delta, scale)))


def negative(line, z0, z1, den, h):
    """Secant of the negative-slope plane, then a log tangent."""
    c, d = line
    a = ceil(d*Q+c*z0, den)
    b = ceil(d*Q+c*z1, den)
    m = min(Q, max(Q//2, (a+b)//2))
    base = (h+log_upper(m, Q))*m
    return (max(0, ceil(base+(a-m)*Q, m*(Q//D))),
            max(0, ceil(base+(b-m)*Q, m*(Q//D))))


def row(A, h, G):
    if 2*A <= 1 and 100*h <= 19*Q:
        return [0]*(G+1)
    u = A.numerator
    v = A.denominator*G
    top = ceil(h, Q//D)
    minus = None
    out = [0]*(G+1)
    for i in range(G):
        left, mid, right = 2*i*u, (2*i+1)*u, (2*i+2)*u
        if right <= v and 100*h <= 19*Q:
            continue
        if right <= 2*v:
            candidates = (positive(left, right, 2*v, h, m) for m in (mid, left, right))
        elif left >= 2*v:
            if minus is None:
                minus = list(lower_lines(A))
                z0 = isqrt(left*Q**2//(2*v))
            zm = isqrt(mid*Q**2//(2*v))
            z1 = isqrt(right*Q**2//(2*v))
            lines = set()
            for z in (z0, zm, z1):
                source["at"](minus, z)
                lines.add(minus[-1])
            candidates = [negative(line, z0, z1, A.denominator*Q, h) for line in lines]
            z0 = z1
        else:
            candidates = ()
        # Use both endpoints of one valid line. A constant cap is always legal.
        x, y = min((p for p in candidates if max(p) <= top),
                   key=lambda p: (sum(p), p), default=(top,top))
        out[i] = max(out[i], x)
        out[i+1] = y
    return out


def rows(n, lam, f, G):
    """Return n+1 integer refund profiles with G+1 knots each, in units 1/D."""
    assert type(n) is int and n > 0 and type(G) is int and G > 0
    assert isinstance(lam, F) and isinstance(f, F) and lam > 0 and f > 0
    h = cost(lam, f)
    A = lam * F(4,5)**n
    return [row(A*F(3,2)**k, h, G) for k in range(n+1)]
