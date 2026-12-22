# Can more first outcomes share the same correction?

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

Here is a limitation on the natural first attempt, allowing
arbitrary real three-site contrasts and arbitrarily many first
outcomes. Fix one main cut with small side 34 on all axes.
At the same positive quadratic benefit there is a unique type
of contrast minimizing the leading mass needed on **uniform
balanced auxiliary tables**. It is the two-mark product of [the earlier experiment](gain.md),
up to rescaling, relabeling and splitting duplicate outcomes.
This is a mass statement. The entropy cost per unit of that
mass can depend on the contrast.

Let $`L=\{0,1,2\}`$. For each outcome $`s`$ with probability
parameter $`p_s>0`$ use a tensor $`T_s`$ on $`L^3`$, extended by
zero elsewhere, summing to zero on every line. Assume
$`\sum p_s=1`$, $`\sum p_s T_s=0`$. Bob uses
$`p_s(1+\epsilon T_s(x))`$. Take a main crossing table with
word weights $`(1+k\epsilon T_s(\ell))/216`$, where $`\ell`$ is
the triple of large endpoints and $`k>0`$. On each other balanced
cut $`c`$ add a uniform crossing table of mass $`\epsilon w_{s,c}`$.
Divide by the total mass, which must be common across outcomes.
All these rules can be used for small positive $`\epsilon`$ once
the pre-likelihood word totals agree.

For reference, [the curvature formula](variation.md)
gives quadratic benefit in nats

```math
\frac{2(9\ln(3/2)-1)k-7k^2-1}{432}\sum_s p_s\|T_s\|_2^2
```

with counting norms. Indeed the three nonconstant factors
are on large sides, and all three are selected as survivors
with probability $`1/8`$. Conditional on the losses, the main
tilt is fixed when all three large sides are losses and has
mean zero otherwise. The other tables have zero constant
and linear excess over the curvature price before multiplication
by their order-$`\epsilon`$ masses. At fixed
$`k=(9\ln(3/2)-1)/7`$ the displayed coefficient is positive.

## The forced mass

For a centered vector $`f`$ on $`L`$, let $`d_c(f)`$ be $`-f(i)`$
if the small side is $`L\setminus\{i\}`$, $`f(i)/2`$ if it
is $`\{i,j\}`$ for $`i\in L`$, $`j\notin L`$, and zero for 34.
Summing over small sides crossing a given edge gives $`f`$
of its large endpoint on a main crossing edge and zero
otherwise. This is the signed incidence identity from
[the signed construction](latin.md#balancing-the-two-physical-columns).
It is unique. For a vector $`b`$ in the kernel, write
$`u_i=\sum_{c\ni i} b_c`$. The zero sum on $`ij`$ gives
$`2b_{ij}=u_i+u_j`$. Summing over $`j\ne i`$ gives
$`u_i=-\sum_j u_j`$, forcing all entries to vanish.

The three-axis incidence map is invertible too. The centered
tensors are spanned by products of centered vectors, by
expanding in a constant and two centered vectors per axis.
Thus the preimage of the main perturbation is
$`d_c(T_s)=a_c T_s(i_1,i_2,i_3)`$, where $`a_c`$ is the product
of the three coefficients $`-1`$ or $`1/2`$ above, zero if any
axis has side 34. In particular $`\sum_c d_c(T_s)=0`$.
For each index triple the coefficients sum to zero and
their absolute values sum to eight.

For a common prior the quantities $`w_{s,c}+k d_c(T_s)`$
must be independent of $`s`$ by invertibility. Their smallest
feasible common values are $`k\max_s d_c(T_s)`$. Define

```math
r(i)=\frac12(\max_s T_s(i)-\min_s T_s(i)).
```

Summing the positive and negative parts of $`a_c`$ separately
gives minimum total auxiliary mass before normalization
$`8\epsilon k\sum_i r(i)`$. Choosing those common values
attains it with complete nonnegative tables. The same
constraint holds to first order if higher-order adjustments
are allowed under this main response and these leading
auxiliary tables.

## Rigidity at equality

On each centered line take the pair of outcomes realizing
the range at one index. Their difference sums to zero on
the line. Hence the range there cannot exceed the sum of
the other two ranges. Applying this half-line-sum inequality
on the three axes in turn gives
$`\max_i r(i)\le \sum_i r(i)/8`$. Also the scalar variance
of the $`T_s(i)`$ at fixed $`i`$ is at most $`r(i)^2`$, by
centering at the midpoint of the range instead of its mean.
Consequently

```math
\sum_s p_s\|T_s\|_2^2
 \le \sum_i r(i)^2 \le \frac18\left(\sum_i r(i)\right)^2 .
```

For a nonzero gain, equality requires exactly eight positive
ranges of equal size. Each nonempty slice must have at least
four positive entries by the line inequalities in the other
axes. At least two slices per axis are needed, so the support
is a two-by-two-by-two box. Equality in the variance bound
requires the two endpoints of every positive range, with
equal probability and midpoint zero. Each outcome must then
alternate along every line of that box. This gives exactly
the two signs of one product of two-mark vectors with equal
aggregate probabilities.

This obstruction motivated moving weight between neutral
placements in [the five-name protocol](marked-gain.md). It leaves
open other leading measures on main cuts, other reply tilts
and nonperturbative mechanisms.
