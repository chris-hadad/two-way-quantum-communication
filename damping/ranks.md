# All target sizes with orthogonal receiver columns

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

On one [measured pair](tight.md), allow any complete
list of product Kraus operators $`A_j\otimes B_j`$ to local
dimension $`K`$, retaining all outcomes. On each operator
require the nonzero columns of $`B_j`$ on the original
survivor basis to be pairwise orthogonal. Equivalently
$`B_j^\dagger B_j`$ is diagonal there. Alice has no such
condition. This restriction is on a refinement to the
actual target registers. A later erasure or merging of
survivor labels need not preserve it.

Let $`\lambda_k`$ be the largest possible top eigenvalue of
the following matrix on $`k`$ distinct cells of a four-by-four
square. Its entry is one for cells sharing a row or column,
**including** the diagonal, zero otherwise. For $`K\ge6`$
put $`k=\min(K,16)`$. The exact maximum overlap is

```math
F(K)=
 \begin{cases}
 1,&1\le K\le5,\\
 \dfrac{4\min(K,8)+25+\lambda_k}{9K},&K\ge6 .
 \end{cases}
\quad\text{(1)}
```

The formula uses a maximum of at most the number of partitions
inside a four-by-four box. In particular

```math
\lambda_6=1+\frac{3}{\lambda_6-3}+\frac{2}{\lambda_6-2},
 \qquad \lambda_7=2+\sqrt7 ,
```

where the first root is above four. At rank six the value is
$`0.98632967\ldots`$ and at seven it is
$`(55+\sqrt7)/63`$. These are achievable by separable
operations. A protocol ordered by local messages for the
optima is unknown. The unrestricted comparison at rank
seven has a [different proof](seven.md).

The price for the upper bound and the weights in the
matching construction can be tested on the same small grid.

## Upper bound

On four hits the exact local rank is eight in the sense of
the PPT comparison. Its contribution to $`9K F`$ is at most
$`4\min(K,8)`$. On five hits write $`L=1152`$ and set $`a_S=A_j|S\rangle`$,
$`c_x=\overline{B_j|x\rangle}`$ for one product operator. For
a fixed loss $`e`$ write $`S_x=e\cup x`$ at each permitted
cell, with

```math
z_x=|\langle c_x,a_{S_x}\rangle|.
```

The contribution to $`9K F`$ from these inputs is at most
$`L^{-1}\sum_{j,e}(\sum_x z_x)^2`$. All loss indices here are
part of the density matrix.

Use a scalar price $`W(S,y)`$ of one on the whole majority
quadrant and on the opposite cells differing in both
coordinates from the singleton. Use zero elsewhere. The
row sum is $`16+9=25`$. On exchanging survivors at one mixed
loss, every $`W(S_x,y)`$ equals one. On a singleton loss the
matrix of **unpriced** entries is exactly the row-or-column
matrix above. The paid terms cost at most $`25L`$ summed
over all operators and losses. Indeed for $`b_y=\|c_y\|^2`$
use the arithmetic mean of $`z_x^2 b_y/b_x`$ and
$`z_y^2 b_x/b_y`$ in place of $`z_x z_y`$ for nonzero columns.
Symmetry of the price at a loss makes the two sums equal.
For fixed $`S`$, sum $`z_x^2/b_x`$ over its possible hits.
Orthogonality bounds this by $`\|a_S\|^2`$. Extend the sum
over $`y`$ to the whole alphabet and use
$`\sum_j\|a_S\|^2 b_y=1`$ on every product input.

At most $`k`$ entries of $`z`$ are nonzero at a singleton
loss. The omitted quadratic form is at most
$`\lambda_k\sum_x z_x^2`$. Padding with zeroes permits
smaller supports. The latter squared norms sum to at most
$`L`$ by completeness on the physical singleton pairs and
Cauchy-Schwarz. This proves the upper half of (1).

## Which cells to use

The matrix of a set of cells is $`NN^\top-I`$, where each row
of $`N`$ is the incidence vector of its two endpoints among the
four rows and four columns. By the variational formula for
$`N^\top N`$ we can maximize $`\sum_{(i,j)}(u_i+v_j)^2`$
with nonnegative $`u,v`$ and $`\|u\|^2+\|v\|^2=1`$.
Sort both vectors decreasingly. The $`k`$ largest summands
can be chosen in a top-left shape with nonincreasing row
lengths, resolving ties toward earlier coordinates. So
only those shapes need to be compared.

At six cells an optimizer has rows $`(4,1,1)`$, at seven
$`(4,1,1,1)`$. The [rational check](../checks/ranks.py) proves all
other shapes up to transposition are below $`17/4`$ or
$`23/5`$ respectively by positive definiteness. In the two
displayed shapes set the central component to one. On
the other sites of the first row use $`1/(\lambda-3)`$,
and in the first column use $`1/(\lambda-k+4)`$.
The central eigenvector equation gives precisely the two
values in the introduction, both larger than the respective
competitor thresholds. A positive eigenvector gives the
top eigenvalue by the row sum bound after diagonal similarity.

Take any nonnegative maximizing eigenvector $`u`$ of norm
one, extended by zero. Write

```math
d=\left(\sum_x u_x\right)^2-\lambda_k .
```

This is the weighted count of ordered pairs differing in
both positions. We need $`1\le d\le9`$. The upper bound is
the maximum row sum of the doubly different adjacency.
For the lower bound the full row-or-column matrix has
eigenvalue seven on constants, three on single-coordinate
contrasts and minus one on double contrasts. Hence
$`\lambda_k\le3+(\sum u_x)^2/4`$, giving $`d\ge3\lambda_k-12`$.
This suffices from seven upward by monotonicity. At six,
with $`a=1/(\lambda_6-3), b=1/(\lambda_6-2)`$ the direct
value $`12ab/(1+3a^2+2b^2)`$ exceeds one by
$`17/4<\lambda_6<43/10`$.

## Matching product list

Use [the six profiles](tight.md#a-code-on-the-actual-alternatives)
in the order $`M_2,M_1,M_0,D_2,D_1,D_0`$, with counts
$`(4,8,4,1,6,9)`$ per occupied word. Each label $`M`$ or $`D`$
on a physical outcome will be a property of the product
operator, never supplied to either lab beforehand.

On a fixed singleton loss take the selected support of $`u`$.
Use the local amplitudes $`\sqrt{u_x}`$ on both corresponding
labels and map them to matching distinct target indices.
Only matched indices survive physically. Its squared
coefficients on product inputs are $`u_x u_y`$.
It uses profile totals

```math
(0,0,0,1,\lambda_k-1,d)
```

and yields target score $`K F_D=(\sum u_x)^2`$ on its
physical part. Since $`\lambda_k\le7`$ the fifth total fits.

At a fixed mixed loss take subsets of the two three-by-three
squares of allowed alternatives. Project the matching word
and cell labels to distinct output indices. For sizes $`(r,s)`$
use the first $`r`$ in one square and first $`s`$ in the other
in row-major order, **except** that $`(4,0)`$ uses a two-by-two
square. The ordered counts are

| Sizes | $`M_2`$ | $`M_1`$ | $`M_0`$ | $`D_0`$ |
| --- | ---: | ---: | ---: | ---: |
| $`(4,0)`$ | 4 | 8 | 4 | 0 |
| $`(3,3)`$ | 6 | 12 | 0 | 18 |
| $`(5,1)`$ | 6 | 12 | 8 | 10 |

Normalize each by its number of physical hits $`r+s`$.
Use the three rows with probabilities $`1-p,p/4,3p/4`$
where $`p=(9-d)/8`$. The normalized totals become
$`(1,2,1,0,0,2p)`$ and the mean score $`K F_M`$ is $`4+2p`$.
Together with the singleton this fills every profile except
possibly $`D_1`$, since $`8p+d=9`$.

Explicitly use all simultaneous relabelings by within-half
permutations, joint half exchange and axis exchange on
the announced coordinates. Divide the squared scale by
the group size. For the singleton use total squared scale
$`L`$ and for each mixed row use $`4L`$ times its probability
divided by $`r+s`$. Transitivity makes the summed diagonal
effect constant on each profile. The totals just checked
therefore permit completion by individual basis projectors
on all remaining cells of zero physical weight. The output
states already fit in dimension $`K`$. They contribute
$`4(4+2p)+\lambda_k+d=25+\lambda_k`$ to $`9K F`$.
On four hits use the rank-eight result, reducing larger ranks
by the uniform subset procedure or embedding smaller ones.
All the receivers have orthogonal nonzero columns.
For $`K\le5`$ use [the complete rank-five code](sharpness.md#exponent-fluctuations-and-perfect-ranks)
and subset reduction. This proves (1) at every rank.
