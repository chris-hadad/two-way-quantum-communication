# A tetrahedral measurement under white noise

[Research home](../README.md) · [Qubit instruments](README.md) · [Checks](../checks/README.md#qubit-instruments)

The [qubit counterexample](shared-choice.md) uses two labels.
Here the classical label itself takes four values. There is
a measurable difference between the rank conditions and
projective simulation for the example in [Khandelwal and
Tavakoli, arXiv v2, p. 3](https://arxiv.org/pdf/2503.00956v2#page=3).
We use **uniform random label and maximally mixed output**
for white noise, as described for two labels on the same page,
now normalized for four. This comparison concerns the example
at the end of [Section IV.1 of the preprint](https://arxiv.org/html/2503.00956v2#S4.SS1).
The general simulation theorem is also in the journal article.

Let $`n_i`$ be the four unit vectors of a regular tetrahedron,
$`P_i=(I+n_i\cdot\sigma)/2,\ c=\sqrt{2/3},\ b=1/\sqrt3`$.
The noise-free instrument uses Kraus operators $`P_i/\sqrt2`$.
With visibility v it becomes

```math
 L_i^v(X)=\frac v2\mathop{\mathrm{tr}}\nolimits(P_i X)P_i+
          \frac{1-v}{8}\mathop{\mathrm{tr}}\nolimits(X)I .
```

The normalized Choi noise at each label is $`I_4/16`$. We obtain

| Largest allowed v | Exact | Approximate |
| --- | ---: | ---: |
| Projective simulation P | $`1/(3-2c)`$ | .731525 |
| Rank conditions R | $`1-1/(3+\sqrt2)`$ | .773459 |

The preprint's reported value near .773 agrees with the
second line. We address this explicit noise map. Merely
fixing the probabilities of the labels would leave the
output states unspecified. For example, applying input
depolarization instead gives the [ordinary measurement threshold](shared-choice.md#the-exact-threshold)
c, since the state at each label stays $`P_i`$.

## A short way to test the discrepancy

At every label read the binary output $`P_i,I-P_i`$.
This gives eight effects

```math
 G_{i+}=\tfrac14(AI+v n_i\cdot\sigma),\qquad
 G_{i-}=\tfrac14 BI,\quad
 A=(1+v)/2,\quad B=(1-v)/2 .
```

For P this must be a projectively simulable measurement,
[including for an identity projection](shared-choice.md#the-two-bit-test).
Conversely a simulator of the eight effects implements the
whole instrument by preparing $`P_i`$ or $`I-P_i`$ according
to the sign.

Write a general plus effect as $`p_i I+x_i\cdot\sigma`$.
Use $`a=\sum p_i`$ and $`r=\sum n_i\cdot x_i`$. A projective
split with both outputs assigned plus labels has $`a=1,r\le c`$.
With one plus it has $`a=1/2,r\le1/2`$. With none it has
$`a=r=0`$. Thus all mixtures satisfy

```math
       r\le(2c-1)a+1-c .
```

Here $`(a,r)=(A,v)`$. At **$`v=3/4`$** the required inequality
$`v\le cv+(1-v)/2`$ is false, since $`c<5/6`$.

At equality mix two procedures with probabilities v and $`1-v`$.
First use the [uniform six edges](shared-choice.md#the-exact-threshold),
assigning both results a plus sign. In the second procedure
choose i uniformly and measure along $`n_i`$. Return i plus
on success. Otherwise return j minus for an independent uniform
j. The plus effects are

```math
 \frac v4(I+c n_i\cdot\sigma)+\frac{1-v}{8}(I+n_i\cdot\sigma).
```

Each minus effect is $`(1-v)I/8`$. These are the targets at the
first threshold. Convexity covers every smaller visibility.

## Why the rank conditions pass

Here is a wider calculation that also checks the second
threshold. Keep the two indicated output states at each label.
Allow independent radial coefficients x and y, using

```math
 G_{i+}=(AI+x n_i\cdot\sigma)/4,\qquad
 G_{i-}=(BI+y n_i\cdot\sigma)/4,\quad
 A+B=1,\quad |x|\le A,\quad|y|\le B .
```

Use real parameters. The maps are completely positive and
their sum preserves trace. For this family the exact test
for R is

```math
       b|x+y|\le c\left(\sqrt{A^2-x^2}+\sqrt{B^2-y^2}\right).
```

For a quick check at $`v=3/4`$, put $`x=v,\ y=0`$,
$`A=7/8,\ B=1/8`$. This inequality reads
$`6\le\sqrt2(\sqrt{13}+1)`$, which holds. Thus the same
instrument that failed the binary readout test passes R.

For an ordered pair of distinct labels i,j use
$`d=(n_i-n_j)/(2c)`$ and $`h=(n_i+n_j)/(2b)`$.
These unit vectors are perpendicular, with $`n_i=cd+bh`$.

To see necessity, keep the mixture weights in all the Choi
pieces. Read the two signs in each. At outcome i of a piece
with labels i,j record the two components along d and h of
the resulting effect's Bloch vector. For the outcome at j
reverse d, keeping h. At a one-label piece use one arbitrary
partner for both signs. For each sign, sum these pairs of
components over all pieces and labels. Call the totals
$`(X_+,s),(X_-,-s)`$. Indeed each piece has zero total
Bloch vector, so the two h sums cancel. Each effect
$`pI+u\cdot\sigma`$ is positive, giving $`\|u\|\le p`$.
Thus the two lengths are bounded by A and B respectively.
Project onto the corresponding $`n_i`$ to get

```math
             cX_{+}+bs=x,\qquad cX_{-}-bs=y.
```

Equivalently

```math
 |s-bx|\le c\sqrt{A^2-x^2},\qquad
 |s+by|\le c\sqrt{B^2-y^2}.
```

The two intervals meet exactly under the rank inequality above.

For any s in the intersection put at each ordered incidence the effects

```math
 \frac{AI+(((x-bs)/c)d+s h)\cdot\sigma}{12},\qquad
 \frac{BI+(((y+bs)/c)d-s h)\cdot\sigma}{12}.
```

The two inequalities guarantee positivity. The pair i,j totals
$`I/6`$ over both directions and flags. Each label in this pair
has trace $`1/6`$ before the Choi normalization. These pieces
give the required separable Choi contributions on preparing
the indicated states. Summing the three partners at i recovers
the two effects by $`\sum_j d_{ij}=3c n_i`$ and
$`\sum_j h_{ij}=3b n_i`$, with the sums over other vertices.

## The physical region

Put $`t=\min(A,B)`$. The exact **P** condition is the support
inequality for every real $`l,m`$

```math
 lx+my \le (A-t)c|l|+(B-t)c|m|+
 t\max\left\{|l-m|,\sqrt{l^2+m^2+2lm/3}\right\}.
```

There is a simple finite alternative. Define the compact convex set K
as the convex hull of the segment from $`(-1,1)`$ to $`(1,-1)`$
and the ellipse **with its interior**

```math
                  u^2-2uv/3+v^2\le 8/9 .
```

Then $`(x,y)`$ must belong to the sum of the rectangle with half
widths $`(c(A-t),c(B-t))`$ centered at zero and $`tK`$.
Its support function is precisely the right side of the support inequality.

To prove this, resolve a projective simulation into projectors
along an axis and its opposite, each assigned to a fine label
including its sign. A constant assignment covers the trivial
measurement. For each fine effect use its scalar coefficient
and Bloch vector in the basis $`I,\sigma`$. Sum the scalars by
sign and the projections of the vectors onto their respective
$`n_i`$ by sign. The target totals are $`A,B,x,y`$.

* Two plus signs give $`(A,x,y)=(1,u,0)`$ with
  $`|u|\le c`$, all attainable by varying the axis. Two minus
  signs give $`A=0,x=0, |y|\le c`$.
* One of each sign gives $`A=1/2`$, and
  $`(2x,2y)=(n_i\cdot w,-n_j\cdot w)`$ for a unit axis w.
  With $`i=j`$ these pairs cover the segment. Otherwise the two
  tested vectors have inner product $`1/3`$, so their projections
  cover the stated ellipse. Indeed the least squared norm for
  the prescribed projections is the quadratic form of the inverse
  of their two-by-two Gram matrix. A third direction supplies the
  remaining norm.

Each such tuple is attainable in the stated family by averaging
over the proper rotations of the tetrahedron and relabeling
vertices accordingly. This averages every sign over the four
vertices and leaves only its parallel Bloch component by the
threefold stabilizer of a vertex. All operations are choices
of measurement axis, classical labels and states.

With weight $`2s`$ on mixed signs the other two weights must be
$`A-s,B-s`$, for $`0\le s\le t`$. The rectangles and ellipse
description therefore applies with s instead of t, maximizing
over s. K contains the square $`[-c,c]^2`$. For equal corner
signs use the ellipse, and for opposite signs use the segment.
Thus these sets are nested, with the maximum at s equal to t.
This proves the physical test and gives simulations throughout the region.

## A slice that distinguishes the two tests

For $`y=0,\ x\ge0`$, the physical test permits exactly
$`x\le\min(A,c(A-B)+B)`$. Indeed $`(1,0)`$ is in K since

```math
     (1,0)=\tfrac34(1,1/3)+\tfrac14(1,-1).
```

The first point is on the ellipse, the second on the segment.
Equivalently choose the plus axis $`n_i`$ and distribute the
minus label uniformly over all four names. For $`A\ge B`$
add the largest first coordinate in the rectangle to B times
this point. For $`A< B`$ the same point scaled by A attains
$`x=A`$. No point of K has larger first coordinate.
For R the upper limit is A when $`bA\le cB`$, and otherwise
$`c\sqrt{A^2-c^2B^2}+bcB`$. This follows by maximizing
$`c\sqrt{A^2-s^2}+bs`$ for $`|s|\le\min(A,cB)`$.

For example $`A=3/5,\ B=2/5,\ x=59/100`$ passes the rank test, since
$`\sqrt{A^2-x^2}=\sqrt{119}/100`$. It fails the physical test, since
$`40+20c<59`$. All eight effects are positive definite.

Under white noise $`x=v,\ y=0,\ A=(1+v)/2`$. For $`v\ge1/2`$,
we have $`v>bcB`$ and $`bA>cB`$. The rank inequality becomes

```math
  v\le c\sqrt{A^2-c^2B^2}+bcB,\qquad
  (1-2B)(b^2-2(1+bc)B)\le0
```

where the second form follows by subtracting $`bcB`$ and
squaring. This gives the claimed $`1-b^2/(1+bc)`$.
In particular $`3/4`$ passes. At zero visibility the instrument
is simulable, so convexity again supplies the interval.

The [exact checker](../checks/instruments/flags.py) works in
quadratic number fields. It checks both sets of eight effects
at the critical visibilities, including positivity and the
paired trace and normalization for R, and tests both rational
witnesses. The Pauli calculations use a
[different symmetry](pauli.md).
