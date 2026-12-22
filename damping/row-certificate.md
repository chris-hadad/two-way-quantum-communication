# Certifying an entropy bound on every row

[Research home](../README.md) · [Amplitude damping](README.md) · [Mixtures of two crossing designs](../contents.md#mixtures-of-two-crossing-designs) · [Checks](../checks/README.md#changing-the-preparation)

The [63-word theorem](two-crossings.md) uses one price for every
occupied color word a and possible survivor color j. This chapter
gives the proof, the finite data and two tests that explain why the
same proof might fail on a different support.

Use [four colors](two-crossings.md#four-representative-tables) in
each position. There are seven cuts per position, up to exchange of
sides. At fixed loss and cut pair let D be the full opposite box.
For each possible survivor i let $`a_i`$ pair it with the loss.
Take arbitrary nonnegative numbers $`u_i,b_j`$, with u zero outside
the 28 allowed pair words. Set $`z_i=u_i b_i`$ and $`Z=\sum_i z_i`$.
With the supplied [positive prices](../checks/preparation/prices.txt),

```math
 \sum_{i:z_i>0}z_i\ln(Z/z_i)
 \le \sum_{i:u_i>0} u_i\sum_{j\in D} H_{a_i,j}b_j .
```

On a full row of either of the original cut pairs, write
$`H_{ij}=H_{a_i,j}`$, let $`m_i`$ count physical words of color i
and set $`M=\sum_{j\in D}m_j`$. The prices satisfy

```math
 \sum_{j\in D}H_{ij}=\ln(M/m_i),\qquad m_i H_{ij}=m_j H_{ji}.
```

These last identities are checked exactly as linear combinations
of $`\ln 2,\ln 3,1`$. We impose no such symmetry on other replies.

## Reducing to a convex set

Drop all terms on the right outside the positive support of z.
On this support put $`B_{ij}=\sqrt{H_{ij}H_{ji}}`$.
Pairing opposite terms gives

```math
           \sum_{i,j}u_i H_{ij}b_j
                  \ge (\sqrt z)^\top B\sqrt z.
```

We claim the quadratic form suffices. On the nonnegative orthant define

```math
 \begin{aligned}
 f(y)&=y^\top B y+\sum_i y_i^2(\ln y_i^2-1),\\
 g(y)&=By+(y_i\ln y_i^2)_i,\\
 J(y)&=B+\mathrm{diag}(2+\ln y_i^2).
 \end{aligned}
```

Use continuity for f at a zero coordinate. The gradient and Hessian
in the interior are $`2g,2J`$. For any nonnegative unit vector w,
minimizing $`f(\sqrt t\,w)`$ over nonnegative t gives

```math
              -\exp\left(H(w^2)-w^\top B w\right),
```

where $`H(w^2)`$ here denotes entropy, with w squared entrywise.
Thus we need $`\min f\ge -1`$ on each possible row.

A minimum exists by continuity and growth at infinity. It has
nonempty positive support since a small positive multiple of a
coordinate vector gives a negative value. Restrict to its positive
coordinates. At this interior minimum $`g=0`$ and $`J`$ is positive
semidefinite. The first condition and the nonnegative entries of B
give $`y_i\le1`$. Consequently one needs to test only

```math
             K=\{0< y_i\le1,\ J(y)\succeq0\}
```

on **each support**. This set is convex by concavity of the logarithms
on the diagonal. The Hessian makes f convex there. We did not assume
convexity on the full orthant.

## Equality in a row

On each of the 32 full rows of the two original cut pairs, take
$`d_i=\sqrt{m_i/M}`$. The two identities for the prices give
$`g(d)=0`$ and $`f(d)=-1`$. The checker verifies that $`J(d)`$ is
positive definite. This is the unique minimum on K by strict
convexity along an initial portion of each segment from d.

For every other support the [data](../checks/preparation/anchors.txt)
give a vector d with coordinates in $`(0,1]`$ and a symmetric positive
definite matrix W. We check $`J(d)\succ0`$ and

```math
 1+f(d)-\mathrm{tr}(WJ(d))
  -2\sum_i\left|g_i(d)-W_{ii}/d_i\right|>0.
```

Indeed $`f(y)-\mathrm{tr}(WJ(y))`$ is convex on K, since the trace
being subtracted is concave there, and is at most $`f(y)`$.
Its tangent at d gives the bound using $`|y_i-d_i|\le1`$.
This exhausts all possible supports of a minimizing vector, including
proper faces of the 32 rows above. Hence a nonempty equality
support has to be one of those 32, with z proportional to m.
On it equality also requires

```math
                  u_i H_{ij}b_j=u_j H_{ji}b_i .
```

Using $`u_i b_i\propto m_i`$ and the two price identities forces b
constant on that support. Strictly positive discarded payments
would prevent equality. These statements give exactly the row test
used in the [proof of rigidity](two-crossings.md#why-only-the-two-uniform-crossings-can-be-mixed).

## How to check the finite data

Run from the repository root with CPython 3.12 or later, assertions
and [LF output](../checks/README.md#changing-the-preparation).

```sh
python3 -IBS checks/preparation/verify.py
```

[The row program](../checks/preparation/rows.py) takes the first
integer of each data file as its denominator. It reads 448 prices,
three numerators per price multiplying $`\ln2,\ln3,1`$ respectively.
It enumerates pairs of edges and survivor words lexicographically.
Cuts use the side excluding the last color, ordered by increasing
size and then lexicographically. In each cut pair, loop over loss
words and all nonempty subsets of possible survivors, again by
size and then lexicographically. Keep the first occurrence of each
list of pairs (pair word, survivor). This list determines the loss
and the restricted price matrix. There are 752 nonempty rows
and **2,032 distinct supports**. Skip the 32 exact equality cases
when reading the second file. Each of the other 2,000 lines gives d,
then the lower triangle of W in row order.

To find the prices we imposed the two identities, positivity and
the symmetries of the input. For each support we added constraints
from trial distributions using upper tangents of geometric means.
Rounding free coordinates and solving the identities again gave
the prices in the file. Newton steps on
$`f(d)-\tau\ln\det J(d)`$ suggested the second set of data using
$`W=\tau J(d)^{-1}`$. These steps are only for discovery. The
check starts again with the integer data.

With $`S=10^{24}`$ reduce the log argument to $`[1,2]`$ by at
most 20 powers of two. For a reduced argument x floor each of the
40 terms through degree 79 of twice the odd series at
$`(x-1)/(x+1)`$. In units of $`1/S`$ these truncations lose less
than 40 and the tail less than one by geometric comparison at
$`1/3`$. Thus the signed error after reduction is less than 1,000.
The sum of the absolute log multipliers at each price is at most
100. Use a radius of 100,001 in scaled units around the floored price.
Both endpoints are positive. Integer square roots of products of
endpoints bound B. The checker verifies entrywise error below
$`10^{-14}`$ for J including its diagonal logarithm. Dimension is
at most seven. Subtract $`10^{-12}I`$ from the computed J and
check it and W for positive definiteness by exact leading minors.

Use $`g=(J-2I)d`$ and $`f=d^\top(J-3I)d`$ at d. The error from
J in the tangent test is at most $`4\cdot7^2\cdot10^{-14}`$
since the entries of d and W have magnitude at most one.
Round the absolute residuals up and subtract $`10^{-10}`$.
The smallest remaining margin exceeds 0.00002587. This is a
margin in the tangent test. The original inequality can be tight.

The [physical checks](../checks/preparation/coverage.py) separately
verify all site restrictions, the budget on each word and the
two tilted and irregular types of input. They use scale $`10^{42}`$,
at most 255 powers of two, and 50 odd terms through degree 99.
Successive powers are floored after multiplying by at most $`1/9`$,
so the error in each is below two units. Allowing another unit for
each division and one for the tail leaves fewer than 40,000 units
per logarithm after reduction. The weighted tests allow $`10^9`$
units per unit of mass for the price and entropy comparisons.
This covers 16 terms per price with total absolute log multiplier
at most 100 apiece and four representative tables. Printed integers
are scaled diagnostics.

## Why the support matters

The row program also checks obstructions to this kind of proof.
In one change use disjoint small sides on one axis and intersecting
ones on the other. In a second change use three pairs of intersecting
cuts, namely 01 with 01, 01 with 02 and 02 with 01. Color by
memberships in the two small sides on each axis. The disjoint
axis therefore has colors of sizes 2, 2 and 1.

Suppose a fixed nonnegative price system gives the row inequality
for arbitrary u,b and costs at most the silent color forecast at
every uniform crossing and for every b. In each full original
row take b constant one and u proportional to m. Every such row
must be tight by summing the rows at that crossing. Differentiating
with respect to u and b separately gives

```math
 \sum_j H_{ij}=\ln(M/m_i),\qquad
 \sum_j m_j H_{ji}=m_i\ln(M/m_i).
```

For every nonempty subset T of possible survivors on any row, use
$`u_i=m_i,\ b_i=1`$ there and zero elsewhere. Necessarily

```math
 \sum_{i,j\in T}m_i H_{ij}
       \ge \sum_{i\in T}m_i\ln\left(\sum_{j\in T}m_j/m_i\right).
```

The two integer combinations in `obstruction` use arbitrary
multipliers on the equations and nonnegative ones on these
inequalities. Every resulting coefficient on the left is
nonpositive. The right sides are positive, checked by exponentiating
to exact rationals. The first combination uses 96 nonzero factors,
the second 74. This rules out that proof strategy on the two
changed supports. It gives no physical advantage over silence.
