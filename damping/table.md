# An entropy inequality on four by sixteen cells

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

Here is the finite part of the [ordered comparison](triple.md).
It covers **every pair of nonnegative real tables**. The
combinatorial search is over supports. We never discretize
the weights. All logarithms are natural and terminating
decimals in the certificate are exact.

## Statement

Let $`z,t`$ have at most four rows and sixteen columns.
Use $`z_{i+}`$ for a row sum and $`z_{+j}`$ for a column sum.
Set $`p=\sum z_{ij}t_{ij}`$, $`q_{ij}=z_{ij}t_{ij}/p`$ when
$`p > 0`$, with $`pH(q)=0`$ when $`p=0`$. Define

```math
\begin{aligned}
 k&=14.5,\qquad h=6,\qquad K=k-1,\qquad H_0=h-1,\\
 f_{ij}&=z_{i+}-kz_{ij},\qquad g_{ij}=t_{+j}-h t_{ij},\\
 G(z,t)&=\sum_{ij}\big[f_{ij}g_{ij}-(-f_{ij})_+(-g_{ij})_+\big].
\end{aligned}
```

With $`(a,b,c,d,L)=(.061,1.68925,.021,.0082,.005)`$ we have

```math
\begin{aligned}
 p H(q) \ \le\ P(z,t)
 &= a\|z\|_1\|t\|_1 + b p
   + c\sum_j z_{+j}t_{+j} + d\sum_i z_{i+}t_{i+} \\
 &\quad + \tfrac{L}{2}[G(z,t)+G(t,z)].
\end{aligned}
\quad\text{(1)}
```

The arguments of $`G`$ are swapped **without** transposing
the arrays. In this proof $`H(q)`$ denotes Shannon entropy,
while $`H_0=5`$ is a threshold difference.

Each price is homogeneous and concave separately in the
two tables. At a pair of individual unit cells its value is
$`a+L`$ in different rows and columns, $`a+c-LK`$ in a shared
column, $`a+d-LH_0`$ in a shared row, and $`a+b+c+d`$ at a
match. These are strictly positive. Superadditivity in each
table settles $`p=0`$ and lets us drop entries present on just
one side in proving (1).

## From a continuum to at most 22 positive masses

The deletion argument is adapted from the
[weighted pair](unequal.md#first-contact-and-deletion).
Suppose (1) fails. Add $`\epsilon\sum_{u\ne v}z_u t_v`$
to $`P`$, writing $`u,v`$ for cells, and take the least
nonnegative $`\epsilon`$ making (1) true everywhere. This
exists since $`H(q)\le 2\ln\sum\sqrt{q_u}`$ by Jensen, and
Cauchy–Schwarz and $`\ln\,x\le x-1`$ give
$`pH(q)\le\|z\|_1\|t\|_1-p`$. Normalize both tables to unit
sum for compactness. The difference is continuous, even
at $`p=0`$. At the least such $`\epsilon > 0`$ there must be
equality somewhere, with $`p > 0`$. A one-sided entry could
be dropped at strictly positive savings. Rescale the common
support to $`p=1`$.

Fix a cell with mass $`q > 0`$ and multiply its two entries
by $`s\ge0`$. Subtract $`D q s^2`$ from the augmented price,
where

```math
D=a+b+c+d+LKH_0=2.11695 .
```

The remainder is concave in $`s`$. This removes the only
quadratic in the bilinear part. The two positive parts
multiplied at that cell are nonnegative, convex and
nondecreasing, so their product is convex. At any other
cell at most one factor varies. Both orientations work
this way. The augmented price touches the entropy times
mass $`J(s)`$ from above at $`s=1`$. With the same quadratic
subtracted from both sides, the derivative of the lower
function there is a supergradient of the concave one.
Test its upper tangent at $`s=0`$ to get

```math
-2q\ln\,q=J'(1)\le J(1)-J(0)+Dq
 =-q\ln\,q-(1-q)\ln(1-q)+Dq .
```

For $`0 < q < 1`$ this implies $`-\ln\,q < D+1 < \ln\,23`$.
Thus each mass exceeds $`1/23`$ and the support size $`m`$
is at most 22. A singleton cannot be a contact. We will
prove strict positivity even **without** the extra price
on every one of these possible supports.

## How much a marked crossing costs

Set $`x_u=\sqrt{m q_u}`$, so $`\sum x_u^2=m`$ on the
support. At each cell mark the first orientation if
$`f_{ij}\ge0`$ or $`g_{ij}\ge0`$, and apply the same test
with exchanged arrays for the second orientation. Then
the corresponding summand in $`G`$ is the full product
when marked and zero otherwise. Every missing cell is
marked twice. Write $`n_u=0,1,2`$ for the number of marks.
On the support let $`R_u,C_u`$ denote the sums of $`x`$ on
the **other** entries of the row and column. Use the
entire row and column sums for a missing cell.

For the base price let $`P_0(x)`$ be the first four terms
of (1) evaluated at the two tables $`x,x`$, extended by
zeros. We claim

```math
mP(z,t)\ge P_0(x)+ L\sum_{u\ {\mathrm{missing}}}R_u C_u
        +\sum_{u\ {\mathrm{present}}} F_{n_u}(x_u,R_u,C_u),
\quad\text{(2)}
```

where the correction is zero for an unmarked cell.
For $`n=1,2`$ put

```math
F_n(x,R,C)=A_n x^2-B_n xR-D_n xC+E_n RC .
```

| Term | One mark | Two marks |
| --- | ---: | ---: |
| $`A_n`$ | $`LKH_0/2-.006885-.000698`$ | $`LKH_0`$ |
| $`B_n`$ | $`LH_0/2+.000778`$ | $`LH_0`$ |
| $`D_n`$ | $`LK/2+.00985`$ | $`LK`$ |
| $`E_n`$ | $`.00245`$ | $`L`$ |

Use zero for each coefficient at $`n=0`$.

Here is the verification, including the single-mark
correction. Freeze all marks and expand the price as a
bilinear form. For a pair of cells $`u=(i,j)`$ and $`v=(l,w)`$
let the two flags at $`(i,w)`$ be $`p_1,p_2`$, and at $`(l,j)`$
be $`s_1,s_2`$. The directed coefficients at $`z_u t_v`$
and $`z_v t_u`$ use $`p_1+s_2`$ and $`p_2+s_1`$ marks. Each
counts $`L/2`$ times the factor

```math
(1-h\mathbf{1}_{i=l})(1-k\mathbf{1}_{j=w}).
```

They are positive. In $`mP`$ lower bound the two
directions together by twice the geometric mean of the
coefficients times $`x_u x_v`$. The diagonal addition is
$`n_u LKH_0 x_u^2/2`$.

* In different rows and columns the geometric mean
  pays at least $`a+(E_{p_1+p_2}+E_{s_1+s_2})/2`$.
  This gives the $`RC`$ terms, including missing corners.
* For a shared line the mean pays at least the base
  $`M`$ less $`W(n_u+n_v)/4`$ and a correction. In a
  row take $`(M,W,\delta,e)=(a+d,LH_0,.000698,.000778)`$.
  In a column take $`(a+c,LK,.006885,.00985)`$.
  The correction is zero if neither endpoint is singly
  marked, at most $`e/2`$ if exactly one is, and zero on
  two single marks of the same orientation. For opposite
  single marks use $`2\delta`$. The checker squares these
  inequalities for all sixteen patterns.
* On one line let $`s,t`$ now denote the sums of $`x`$
  on the two colors of singly marked cells. Their
  opposite-color deduction is at most
  $`4\delta st\le\delta(s+t)^2`$. Deduct $`\delta x_u^2`$
  on each singly marked cell of this line and use
  $`e\ge\delta`$ for products with its other entries.
  This gives exactly the stated extra row and column
  allowances. In particular the interaction with a
  nonsingle cell is counted in both directions.

This establishes (2). The rest of the proof removes all
three mark choices at once. Omitting their effect on a
present cell would be unsafe for unequal weights.

## Using the row and column means

Let $`r_u`$ and $`j_u`$ be the row and column **degrees** of
a present cell. In local formulas abbreviate them by $`r,j`$.
Let $`\xi_u,\zeta_u`$ be its row and column means of $`x`$
minus $`x_u`$, respectively, taking means on the support.
Then $`R=(r-1)x+r\xi`$ and $`C=(j-1)x+j\zeta`$.
On each line $`\sum x\xi=-\sum\xi^2`$ for rows and
likewise for columns. Both sums of squares on the entire
support are bounded by $`V=\sum(x_u-1)^2`$.

For an occupied cell define $`w_u`$ as the number of
entries on the support in columns **absent** from its row
plus the number in rows **absent** from its column.
For example if $`r_i`$ are row degrees and $`j_l`$ column
degrees, then at $`(i,l)`$

```math
w_{il}=2m-\sum_{v:(i,v)\ {\mathrm{present}}} j_v
             -\sum_{u:(u,l)\ {\mathrm{present}}} r_u .
```

Each product in the missing-corner term of (2) can be
written as $`(x_u^2+x_v^2-(x_u-x_v)^2)/2`$. Any unordered
pair contributes at most twice. Since
$`\sum_{u < v}(x_u-x_v)^2\le m V`$, the missing term pays
at least $`\tfrac{L}{2}\sum w_u x_u^2-LmV`$. Similarly the
$`a`$ term pays $`a m\sum x_u^2-amV`$. The row and column
terms give **exactly**

```math
\sum_u [(dr+cj)x_u^2-dr\xi_u^2-cj\zeta_u^2].
```

Use $`(s,t)=(.35,.36)`$ through size 17, $`(.32,.34)`$
at 18 and 19 and $`(.25,.27)`$ thereafter. Set
$`\theta_r=0`$ through degree 11 and respectively
$`-.04,-.10,-.16,-.22,-.30`$ at 12 through 16.
These multipliers pay no net cost since each row
has $`\sum(x\xi+\xi^2)=0`$. We need the uniform inequality

```math
F_n\ge -\delta_{rj} x^2+\theta_r x\xi
             -(s-dr-\theta_r)\xi^2-(t-cj)\zeta^2 .
\quad\text{(3)}
```

To compute $`\delta_{rj}`$ substitute for $`R,C`$. With
$`A,B,D',E`$ the four coefficients in the row for $`n`$, put

```math
\begin{aligned}
 f&= A-B(r-1)-D'(j-1)+E(r-1)(j-1),\\
 u&=r(E(j-1)-B)-\theta_r,\qquad v=j(E(r-1)-D'),\\
 S&=s-dr-\theta_r,\quad T=t-cj,\quad W=Erj/2 .
\end{aligned}
```

Set $`u=W=0`$ at $`r=1`$ and $`v=W=0`$ at $`j=1`$, as the
respective deviation vanishes. The matrix with diagonal
$`S,T`$ and off-diagonal $`W`$ is positive definite in every
case checked. Complete the square in $`\xi,\zeta`$ to use
the maximum over zero and the three values

```math
\frac{u^2 T+v^2 S-2uvW}{4(ST-W^2)}-f .
```

This proves (3) without the need to enumerate all marks.

## Closing the bound

The ratio $`g(x)=(2x^2\ln\,x-x^2+1)/(x-1)^2`$ is increasing
for $`x > 0`$ with limit two at one. Its derivative has the
sign of $`(x^2-1-2x\ln\,x)/(x-1)^3`$, which is nonnegative
by differentiation of the numerator. At a possible contact
$`x_u > \sqrt{m/23}`$. Use a lower bound $`\rho`$ for
$`g(\sqrt{m/23})`$. Then $`m H(q)\le m\ln\,m-\rho V`$.
Put

```math
\lambda=\rho-(a+L)m-s-t,\qquad
 U_u=b+am-\ln\,m+dr+cj+Lw_u/2-\delta_{rj}.
```

Adding (2) and (3), with the preceding estimates, gives

```math
m[P-H(q)]\ge\sum_u U_u x_u^2+\lambda V .
\quad\text{(4)}
```

The checker obtains $`\lambda > 0`$ at every size. Each of
these is a lower bound on (4) divided by $`m`$.

1. $`(\sum U_u+(23-m)\min U_u)/23`$ by $`q_u > 1/23`$.
2. $`\frac1m\sum\lambda U_u/(\lambda+U_u)`$ when all
   denominators are positive, by minimizing each
   independent quadratic in $`x_u`$.

Run `python3 -BS checks/table.py` from the repository root. The
[checker](../checks/table.py) enumerates multisets of up to sixteen
nonzero four-bit masks with at most 22 ones. Row relabeling
permits testing just nonincreasing row degrees. Ties remain.
A separate generating-function count checks the unfiltered
totals by size and number of columns. It covers 12,470,139
multisets before the row test and 967,329 after it.
The larger available lower bound is at least .00008601
at every tested support. This contradicts contact.

All operations in (3) are rational. The checker rounds
the square root down in millionths. For $`1\le y\le2`$ it
uses $`2\mathop{\mathrm{atanh}}\nolimits((y-1)/(y+1))`$ through degree 33
and the geometric bound on the remainder, using powers of
two and reciprocation for other arguments. It rounds each
cell cost and each available harmonic term down in units
of $`10^{-8}`$ and rounds the final averages down again.
No floating solution, sign tolerance or fitted probability
appears in the proof. The last positive margin concerns
possible contacts under the stated constants. It does not
determine the best protocol. Changing a coefficient requires
a fresh proof of the estimates that use it.
