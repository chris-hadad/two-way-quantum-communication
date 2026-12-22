# An entropy bound on the whole box

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#short-bank)

The [additive report bound](additive-reports.md) needs a
prediction of the whole survivor word from the loss and the
two reports. We will use the same cost on each coordinate as
in the [one-block proof](gain.md#how-strong-is-the-independent-comparison).
The difficulty is that the likelihood of an answer can be one
sum across all the coordinates. The prediction need not factor.

## From a box to the physical yield

Fix a first answer with likelihood b, a reply r and a loss e.
The possible survivors lie in a box $`D=\prod_i D_i`$, where
$`D_i`$ is the side of cut i opposite $`e_i`$. Write

```math
\begin{aligned}
 \alpha&=\ln(3/2),\qquad \rho=8/9,\\
 B_i(x)&=\sum_{j\in D_i} b(x_{-i},j),\\
 L(x)&=\frac{\sum_i B_i(x)}{b(x)}\qquad (b(x)>0).
\end{aligned}
```

Here $`(x_{-i},j)`$ replaces coordinate i by j. Each line sum
uses the entire side, even names excluded by the preparation.
The estimate we need is

```math
 W_D(b)=\sum_{x\in D:\,b(x)>0}e^{-\alpha L(x)}\le\rho^n.
```

Moreover, equality requires the positive cells to form a
Cartesian product with two or three names on each axis and b
constant there.

On a positive row of the history table, divide the summands
by $`\rho^n`$, then normalize the resulting masses upward to
sum to one. Predict x with this distribution Q. By nonnegative
relative entropy the mean of $`-\ln Q(x)`$ bounds the row entropy.
Per unit of history weight before multiplication by b the cost
is at most

```math
 b(x)\ln(1/Q(x))\le n b(x)\ln\rho+\alpha\sum_i B_i(x).
```

Use zero cost at a zero likelihood, keeping the nonnegative
right side there even on an empty row.

Fix a pair word a, answer s and legal r. Average over its
orientations **before** multiplication by b. For the term
$`B_i`$, hold the other orientations fixed and average at i
first. The two survivors use opposite sides, giving half the
sum over all five names, independent of the cut. Thus we can
sum $`q_s(r\mid a)`$ over replies, then sum $`b_s`$ over answers
using completeness at every word. The total on each a is

```math
 n(\ln\rho+5\alpha/2)=\frac n2\ln6.
```

For a tie the box estimate must be tight on every positive row,
since upward normalization otherwise saves a strictly positive
amount. The true posterior must equal Q. On the stated product
support all the ratios $`B_i/b`$ are constant, so Q is uniform
there. We will use this [conditional independence](additive-ties.md)
to characterize the preparations that allow equality.

## Why one sum is enough

For a product over disjoint groups, $`B_i/b`$ on a positive cell
uses only the factor containing i. Thus W multiplies across the
groups. Intersect each side with the allowed set $`C_i`$ first.
An empty intersection gives zero, and deleting excluded names
does not change any line sum at a positive cell.

It remains to prove the estimate and its equality condition for
$`b(x)=\sum_i u_i(x_i)`$ with nonnegative functions. Write
$`d_i=|D_i|`$ and $`S_i=\sum_{j\in D_i}u_i(j)`$. Side sizes
are from one through four. Direct summation gives

```math
 L(x)=\sum_i d_i+\frac{\sum_i(S_i-d_i u_i(x_i))}{b(x)} .
```

We induct on the number of coordinates and, for fixed length,
on the sum of the side sizes.

**One side.** Normalize the nonzero table to probabilities
$`z_j`$. Then W is the sum of $`f(z_j)`$, where
$`f(z)=e^{-\alpha/z}`$ for positive z and $`f(0)=0`$. At a
maximum any two positive entries have equal derivatives.
For unequal entries $`x< y`$ set $`t=y/x`$. Then

```math
 \alpha/x=\frac{2t\ln t}{t-1},\qquad
 f''(x)+f''(y)>0.
```

Indeed $`f''(x)=f'(x)(\alpha-2x)/x^2`$, so the sign reduces
to $`(t^2+1)\ln t>t^2-1`$. The difference and its derivative
vanish at one and the second derivative is
$`2\ln t+1-1/t^2>0`$ above one. Moving mass between these two
entries contradicts maximality. A uniform positive support of
size k gives $`k(2/3)^k`$, at most $`\rho`$ with equality just
at two and three.

**A singleton.** When another coordinate remains, add the
singleton's constant to its function and drop the singleton.
This subtracts one from L, so the original W is $`2/3`$ times
the reduced one, strictly below the bound.

## Combining two equal sizes

If two sides have size d, split their square into d perfect
matchings. Any specified matching can come first, followed
by cyclic shifts. On one matching use the sum of the two
functions as a single function of d names. Its total is the
sum of the two old totals. The formula for L shows that the
original L exceeds the reduced one by d. Summing over matchings
costs a factor $`d(2/3)^d\le\rho`$ against the inductive bound.

For equality, d must be two or three, and **every** perfect
matching must give equality since we can start with any one.
If the two functions vanish identically, the product support
lifts directly by restoring both full sides. Otherwise fix a
pair with positive sum on a matching. Every choice of the other
names then has positive likelihood. By equality on that matching,
the remaining functions sum to a constant c and the remaining
sides all have size two or three.

We have reduced to a matrix $`u_i+v_j+c`$. On each permutation
diagonal at least two entries are positive and the positive
entries agree.

* At size two both diagonals are positive throughout. Equality
  within each diagonal forces both functions constant.
* At size three any two positive cells in different rows and
  columns agree, since they extend to a permutation. If all
  cells are positive, two in a common row or column have a
  third cell disjoint from both. Thus the whole matrix is constant.
* If a cell vanishes, c and both minima are zero. Suppose both
  functions have a positive maximum, at row i and column j.
  Pair any other row k with a column of value zero. If
  $`u_k>0`$ this gives a smaller positive cell disjoint from
  $`(i,j)`$, impossible. Hence every other row has value zero,
  and likewise every other column. A diagonal through
  $`(i,j)`$ now has only one positive cell. This contradiction
  leaves just one nonzero function, whose positive values must
  agree on two or three names.

This proves the required product and constancy after lifting
the matching.

## Removing a fourth name

With no singleton or repeated size, a side h of size four can
only occur alongside sides of size two or three, unless we are
already in the one-side case. Transfer its minimum to one other
function and write its values as $`0,t_1,t_2,t_3`$. At fixed
other names put

```math
\begin{aligned}
 p&=\sum_{i\ne h}u_i(x_i),\qquad T=t_1+t_2+t_3,\qquad
 D'=\sum_{i\ne h}d_i,\\
 K&=\frac{T+\sum_{i\ne h}[S_i+(4-d_i)u_i(x_i)]}{p}
 \ge 2+T/p\qquad (p>0).
\end{aligned}
```

The last bound uses $`S_i\ge u_i(x_i)`$ and $`d_i\le3`$.
For positive p the ratio L is $`D'+Kz`$ with
$`z=p/(p+t_j)`$ on a retained name and $`z=1`$ on the first
name. Delete that first name. This decreases each retained L
by z, since its line sum loses p. Relative to the deleted
summand in W, the increase for **each** retained name is

```math
\begin{aligned}
 e^{\alpha K(1-z)}(e^{\alpha z}-1)
 &\ge \alpha z\, e^{\alpha(1/z-z/2)}\\
 &\ge \alpha^2 e^{1-\alpha/2}>1/3 .
\end{aligned}
```

Indeed $`K\ge1+1/z`$, $`e^y-1\ge y e^{y/2}`$ for nonnegative
y by the series for the hyperbolic sine, and
$`z e^{\alpha/z}\ge e\alpha`$ by minimization. For the strict
bound use $`\alpha>2/5`$, $`e>8/3`$ and
$`e^{-\alpha/2}=\sqrt{2/3}>4/5`$.

The three increases more than pay for the deletion. At zero p
the deleted cell already vanishes and the others are unchanged.
Thus W can only increase, strictly if any p is positive.
Equality can only restore a whole zero slice, preserving the
product support. The induction now leaves just
[the two-by-three box](additive-grid.md).

## A limit of this prediction

A Boolean OR can give a two-by-three matrix with rows 111 and
101. On its five positive cells the ratios L are 4, 4, 4, 5, 5
in some order. This gives $`W_D/\rho^2=13/12`$ by direct
summation. The prediction fails even though the
[noisy binary property theorem](two-noisy.md) rules out a gain
for a two-block report of that predicate.
