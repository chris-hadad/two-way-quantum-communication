"""Scalar interpolation controls. Run python3 -BS affine_checks.py."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

affine = run_path(str(Path(__file__).with_name("affine_refunds.py")))
rows = affine["rows"]
D, Q = affine["D"], affine["Q"]
assert D == 10**10 and Q == 10**12


def exp_lower(x):
    # The first omitted Taylor term in Lagrange form has even degree.
    p, d = 1, 1
    for j in range(23, 0, -1):
        d *= j*x.denominator
        p = d+x.numerator*p
    return F(p, d)


def direct(A, xi, value, lam, f):
    """Compare a sampled interpolant with a scalar bound via exp, without logs."""
    q = A*xi
    if q <= F(1, 2):
        assert q <= 2*lam**2*exp_lower(2*(value-f-lam)+1)
    elif q <= 1:
        assert q <= lam*exp_lower(value-f-lam+q)
    else:
        # Evaluate all planes with an independent square-root precision.
        S = 10**17
        z = isqrt(q.numerator*S*S//q.denominator)
        a, b = A.numerator, A.denominator
        peak = min((u*b+d*a)*S+c*z*b for u,c,d in affine["negative_planes"]())
        K = min(1, F(peak, b*S*Q))
        assert K <= lam*exp_lower(value-f-lam+1)


def profile(n, lam, f, G, stride):
    table = rows(n, lam, f, G)
    assert len(table) == n+1
    peak = -(-affine["cost"](lam, f)//(Q//D))
    count = 0
    for k, row in enumerate(table):
        assert len(row) == G+1 and all(type(t) is int and 0 <= t <= peak for t in row)
        A = lam*F(4, 5)**n*F(3, 2)**k
        for i in sorted(set(range(0, 2*G+1, stride)) | {1, 2*G-1, 2*G}):
            y = F(row[i//2]+row[(i+1)//2], 2*D)
            direct(A, F(i,2*G), y, lam, f)
            count += 1
    return count


def near_zero():
    # Include coarse cells crossing the peak very near the left boundary.
    count = 0
    for A in (F(1,2), F(3,4), F(1), F(97,10), F(10**9)):
        for lam,f in ((F(945,1000),F(73,1000)), (F(3,2),F(3,10))):
            h = affine["cost"](lam, f)
            for G in (1, 32, 192):
                row = affine["row"](A, h, G)
                for xi in (F(0), F(1,10**18), F(1,10**9), F(1,2*G), F(1,G)):
                    value = ((1-G*xi)*row[0]+G*xi*row[1])/D
                    direct(A, xi, value, lam, f)
                    count += 1
    return count


def bad_chord():
    # At rank 13 take 13/16 of the survivor names, uniformly, independent
    # of the loss. The two endpoint examples also have integral supports.
    n, k = 23, 13
    lam, f = F(945,1000), F(73,1000)
    size = 3**k * 2**(n-k)
    assert size % 16 == 0
    A = lam*F(size, 1)/F(5, 2)**n
    assert F(1, 2) < A*F(3, 4) < A*F(7, 8) < 1
    q1, q2, q3 = (A*F(j, 16) for j in (12, 13, 14))
    # Establish two upper endpoint heights and a strictly larger midpoint.
    assert q1 < lam*exp_lower(F(54829,10**6)-f-lam+q1)
    assert q3 < lam*exp_lower(F(73274,10**6)-f-lam+q3)
    assert q2*exp_lower(f+lam-q2-F(67018,10**6)) > lam
    assert 2*67018-54829-73274 > 2*2966
    y = rows(n, lam, f, 8)[k]
    assert F(y[6]+y[7], 2*D) > F(67018, 10**6)


if __name__ == "__main__":
    total = 0
    for f0 in (73, 90, 126):
        total += profile(23, F(945,1000), F(f0,1000), 72, 1)
    for lam0, G in ((915,32), (1000,64), (945,128), (1045,192), (945,512)):
        total += profile(23, F(lam0,1000), F(90,1000), G, max(1,G//24))
    print("Direct scalar points, extra origin checks", total, near_zero())
    bad_chord()
    print("Separate endpoint choices miss by more than .002966.")
