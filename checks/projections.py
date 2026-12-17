"""Commuting survivor projections. Run python3 -BS projections.py."""
from fractions import Fraction as F
from math import comb, isqrt

if not __debug__:
    raise SystemExit("Run with assertions enabled")

D = 10**12
ROWS = [(31, 965, 924), (29, 959, 889)]


def up(x):
    return -(-x.numerator // x.denominator)


def exp_hi(x):
    """Upper bound on exp(x) for rational x <= 1."""
    if x < -36:
        x = F(-36)
    y = x / 64
    assert abs(y) <= 1
    w = s = F(1)
    for j in range(1, 14):
        w = w * y / j
        s += w
    s += abs(w * y) / 7
    return F(up(s**64 * D), D)


def planes():
    """Upper planes u + v sqrt(A xi) + t A in units 1/D."""
    out = []
    for i in range(182, 257):
        b = F(256, i)
        a = 1 / b**2
        assert 1 <= b and b**2 <= 2
        g = exp_hi(1 - a)
        out.append((a * (2*a - 1) * g, 2 * (1-a) * g / b, F(0)))
    for i in range(192, 256):
        b = F(i, 256)
        w = b * (1-b**2)
        u = exp_hi(1 - 1/b**2) / b**6
        eps = F(1, 100) if b >= F(82, 100) else F(3, 200) if b >= F(4, 5) else F(3, 100)
        t = exp_hi(1 - 1/(w + eps)**2)
        assert b > w + eps and t <= u * eps**2
        out.append((u, -2*u*w, u*w**2 + t))
    return [tuple(up(D*x) for x in row) for row in out]


PLANES = planes()


def cost(f, lam):
    z = 1-lam
    assert 0 < z < 1
    h = f + sum(z**k / k for k in range(2, 10)) + z**10 / (10 * (1-z))
    assert h < F(1, 10)
    return up(h * D)


def lower_lines(A, plus):
    # n * (u + t A) + n * v * z with n = denominator(A) and z = sqrt(A xi)
    lines = []
    for u, v, t in PLANES:
        if (v >= 0) == plus:
            lines.append((v*A.denominator, u*A.denominator + t*A.numerator))
    lines.sort(key=lambda xy: (-xy[0], xy[1]))
    stack = []
    for m, c in lines:
        if stack and stack[-1][0] == m:
            continue
        while len(stack) > 1:
            a, b = stack[-2]
            e, f = stack[-1]
            if (c-f)*(a-e) > (f-b)*(e-m):
                break
            stack.pop()
        stack.append((m,c))
    return stack[::-1]


def at(lines, z):
    while len(lines) > 1:
        m, b = lines[-1]
        v, c = lines[-2]
        if (m-v)*z < (c-b)*D:
            break
        lines.pop()
    m,b = lines[-1]
    return b*D + m*z


def rewards(A, G, h):
    assert A > F(1, 2)
    plus, minus = lower_lines(A, True), lower_lines(A, False)
    out = []
    d = A.denominator*D
    z0 = 0
    for i in range(G):
        z1 = isqrt((i+1)*A.numerator*D*D//(G*A.denominator))
        a = min(at(plus,z1+1), at(minus,z0))
        K = min(D,-(-a//d))
        assert K > 0
        # log(1 - t) <= -t - t^2/2 - t^3/3 - t^4/4
        t = D-K
        v = t + (t*t)//(2*D) + (t**3)//(3*D**2) + (t**4)//(4*D**3)
        out.append(max(0,h-v))
        z0 = z1
    return out


def parents(scores, k):
    """Upper bound over the previous rank using conditional drift."""
    G = len(scores)
    y = []
    w = 0
    for v in scores:
        w = max(w,v)
        y.append(w)
    stack = [G-1]
    out = [w]*G
    for i in range(G-3,-1,-1):
        j = i+1
        while len(stack)>1:
            a,b = stack[-2:]
            if (y[a]-y[b])*(b-j) < (y[b]-y[j])*(a-b):
                break
            stack.pop()
        stack.append(j)
        t = k*j+(G-i)
        if t >= k*(G-1):
            continue
        pos = len(stack)-1
        while k*stack[pos-1] < t:
            pos -= 1
        a,b = stack[pos],stack[pos-1]
        assert k*a <= t <= k*b
        out[i] = y[a] - (-(y[b]-y[a])*(t-k*a)//(k*(b-a)))
    return out


def chain(Astart, n, h, G):
    scores = None
    A = Astart
    for k in range(n+1):
        if A>F(1,2):
            addition = [z * comb(n,k) for z in rewards(A,G,h)]
            if scores is None:
                scores = addition
            else:
                scores = [x+y for x,y in zip(parents(scores,k),addition,strict=True)]
        A *= F(3,2)
    return max(scores) if scores else 0


def prove(n, lam0, f0):
    lam, f = F(lam0,1000), F(f0,10000)
    h = cost(f,lam)
    total = 2**n*D
    goal = f - F(781*n,10**6)
    worst = []
    for m in range(n+1):
        A = lam*F(4,5)**(n-m)*F(2,5)**m
        starts = [(A*4**j,comb(m,j)) for j in range(m+1)]
        raw = h*sum(
            weight*comb(n-m,k) for a,weight in starts
            for k in range(n-m+1) if a * F(3,2)**k > F(1,2)
        )
        if 4*raw < total*goal:
            bound,G = raw,0
        else:
            for G in (64,256,1024,4096,16384):
                bound = sum(weight*chain(a,n-m,h,G) for a,weight in starts)
                if 4*bound < total*goal:
                    break
        assert 4*bound < total*goal, (n,m,G,up(10**9*F(bound,total)))
        worst.append((bound,m,G))
    cap,m,G = max(worst)
    B = up(F(cap*10**9,total))
    assert f-4*F(B,10**9) > F(781*n,10**6)
    print("n, max in billionths, shape, grid:",n,B,m,G)
    print("grids",[g for _,_,g in worst])
    print("deficit in billionths:",f0*100000-4*B)
    return worst


if __name__ == '__main__':
    for row in ROWS:
        prove(*row)
