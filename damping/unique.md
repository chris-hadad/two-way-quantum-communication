# How to prove which replies are indispensable

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

This gives a global certificate for the [two sign
experiments](sign.md). At the exact optimum **every
compatible positive-prior entry of the stated menu is
positive and all other entries have zero weight**. After
identical cut outcomes are combined, the kernel is unique
on those inputs. The result concerns the fixed preparation,
measurement and timing. It imposes no uniqueness on quantum
implementations, on null columns or on kernels for repeated
banks.

## Conditional entropy as a function of the cuts

Write i for one cell consisting of a cut tuple and a
supported pair word A crossing it. Let $`w_i=p_A q_i`$,
where $`q_i`$ is its reply probability given A. Sum over
cuts in that column to get $`p_A`$. At the later timing
optimize for the positive sign alone. Switching the signed
classes in position one bijects the two conditional problems,
and the two kernels can be chosen separately. With an earlier
reply keep both signs in a common optimization. On omission
use no sign.

Row j specifies the cuts, the sign when used and the loss
word. A cell i appears at most once on this row. Its mass is
$`a_{ji} w_i`$ where the orientation factors on compatible
histories are $`b_+/8`$ for the positive-sign problem,
$`b_s/16`$ for early and $`1/8`$ on omission. Recall that
$`b_s=1+s\prod f`$ without the one half. Thus the positive-sign
problem includes the posterior reweighting of A.
Drop zero entries of the orientation factor only.

Let $`R_j=\sum_i a_{ji}w_i`$. In bits the homogeneous concave
objective is

```math
F(w)=\sum_{j,i}a_{ji}w_i\log_2\frac{R_j}{a_{ji}w_i}
```

with zero contributions at zero mass. A positive test vector
v on each compatible cut gives forecasts $`Q_{ji}`$ proportional
on row j to $`a_{ji}v_i`$. Put
$`g_i=\sum_j a_{ji}\log_2(1/Q_{ji})`$. These are the derivatives
at v. More importantly, throughout the whole nonnegative cone

```math
\sum_i w_i g_i-F(w)
 =\sum_{j:R_j>0} R_j D_2(P_j\Vert Q_j)\ge0 ,
```

where $`P_{ji}=a_{ji}w_i/R_j`$ and the divergence uses base two.
Any $`\lambda_A`$ dominating every derivative in its column
gives the upper bound $`U=\sum_A p_A\lambda_A`$.

## All columns, including unused cuts

Take the rational policy W from the tables as test on its
active cuts. Use the largest upward-rounded derivative at
each pair type $`(k,d)`$ for $`\lambda_A`$. For earlier replies
and omission the prices are independent of which sign
class is positive. For every other tuple use separate
positive trial entries, found by increasing log weights
where the cost is high and then rounding to integers.
The forecasts have no implementation requirement.

[The verifier](../checks/sign_optima.py)
classifies all 3,375 cut tuples by sorting the signed
values on each smaller side and then sorting the three
lists. This is the exact orbit under coordinate permutations
and within-class site relabelings. There are 120 dense
and 84 sparse representatives. Each forecast is transported
to all members of the orbit. Within a representative every
supported word and every orientation is considered. No
restriction to symmetric competing replies is needed.
The variant omitting the all-neutral singleton tuple drops
precisely one orbit of size one.

The log calculations reduce to a ratio $`x\in[1,2]`$ by
powers of two. For $`t=(x-1)/(x+1)`$ use 18 terms of the
odd-power series for $`2\,\mathrm{atanh}(t)`$, rounding down
in units of $`2^{-66}`$, allowing one unit per term and a
tail bounded by $`2t^{37}/[37(1-t^2)]`$. Divide by opposing
bounds for $`\ln2`$. [Direct histories](../checks/sharp_histories.py) use
a different enclosure by repeated directed squaring.
The seven primal and dual intervals all have width below
$`3\cdot10^{-14}`$ bits. In particular, using limits before
display rounding, the dense loss on forbidding the singleton
tuple exceeds $`0.000062307`$ bits.

The earlier and omitted witnesses attain their optima
exactly. At fixed A their active derivatives coincide.
For the dense law, at each position a loss outside the
isolated pair gives two equally likely survivors there.
A loss inside gives probabilities .3, .3 and .4, with
.4 on the neutral site. With j losses inside, the magnitude
of the mean sign product is $`0.6^j`$. Whenever the actual
product is nonzero its sign agrees with that mean.
Of the $`\binom3j`$ orientations with j inside, exactly
$`\binom kj`$ have nonzero product since all signed-neutral
pairs must lose their neutral site. The remaining log
charges depend only on k after summing orientations,
including the two signs for early. On the sparse law the
omitted rows are uniform and sign-balanced. The earlier
measurement deducts $`1/8`$ bit precisely on words of three
signed-neutral pairs. Using the exact common derivative
instead of its upward enclosure therefore retains the upper
bound on all unused cuts by the strict margin below.

## Why no other tuple can enter with tiny mass

For all seven settings the code verifies the following
bounds. Let L be the lower estimate of $`F(W)`$.

* Every trial derivative on the menu lies within $`10^{-8}`$
  of its column price. Every off-menu forecast derivative
  lies more than 0.05 below its price.
* In each column some active cell has joint mass
  $`m_A>10^{-5}`$. The sum of orientation factors at a cell
  is at most $`9/8`$.

Add $`h=10^{-8}`$ to a largest such entry in column A of
W, calling the result $`W_A`$. Along this segment the
contributing row totals cannot decrease. The log gradient
on the chosen cell therefore falls by at most
$`(9/8)\log_2(1+h/m_A)`$. The verified total error is
below .005, so

```math
F(W_A)\ge F(W)+h(\lambda_A-.005).
```

Take any feasible policy V with off-menu masses $`z_A`$ and
$`T=\sum_A z_A>0`$. Let P be its on-menu part. Different
cuts have separate rows, so
$`F(V)\le F(P)+\sum_A z_A(\lambda_A-.05)`$.
The following replacement on the menu is feasible,

```math
V'=\frac{P+\sum_A (z_A/h)W_A}{1+T/h}.
```

Its columns sum to their original masses. Take one root
per recombined outcome. Concavity gives

```math
\begin{aligned}
&F(V')-F(V) \\
&\quad\ge\frac{T}{1+T/h}\left(.045-\frac{U-L}{h}\right)>0 .
\end{aligned}
```

This excludes arbitrarily small off-menu entries. It does
not rely on rounding any optimizer coordinate to zero.

## Why every remaining entry is positive

Fix an exact optimum $`W^*`$, which exists by compactness.
Use the forecast at W on the menu. The sum of weighted
divergences of its actual rows from the trial rows is at
most $`U-L`$. Put $`r_i=W_i^*/W_i`$ and $`s_j=R_j^*/R_j(W)`$.
The inequality $`D_2(P\Vert Q)\ge\sum(\sqrt P-\sqrt Q)^2`$
follows from $`-\ln t\ge1-t`$ on the square-root likelihood
ratio and $`\ln2< 1`$. Thus

```math
a_{ji}W_i(\sqrt{r_i}-\sqrt{s_j})^2\le U-L .
```

On a zero optimal row all its incident ratios vanish. Every
positive oriented trial entry is at least $`2\cdot10^{-6}`$,
so the difference of roots is below $`1/5000`$.

For each active tuple connect any two cells sharing a
positive row. [Exact graph and inverse checks](../checks/sign_support.py)
show every cell is within three edges of an anchor with trial
reply probability at least 0.1. Its ratio $`t_C`$ for cut
tuple C is therefore at most ten. It follows that
$`|\sqrt{r_i}-\sqrt{t_C}|< 6/5000`$ and $`|r_i-t_C|<.01`$.

Take all active cuts as columns of a square matrix M of
trial **reply probabilities**. Select its input rows as
follows, one for each active tuple. In a basic dense tuple
pair the first isolated site with 4 on each axis. For
the extra tuple select $`(02,04,04)`$. For sparse tuples
replace 01 by the pair 02 and every small neutral side
by the pair consisting of that side. This need not be
a positive diagonal selection. Exact rational elimination
gives $`\|M^{-1}\|_\infty< 40`$ in every setting.
[A second test](../checks/cut_geometry.py) builds these matrices from the
original cut probabilities, rounds a proposed inverse W and
checks $`\|I-WM\|_\infty< 10^{-6}`$ and
$`\|W\|_\infty< 40(1-\|I-WM\|_\infty)`$ with integer products.
The geometric series gives the same strict bound.

The corresponding optimal matrix has the form
$`M^*=M\,\mathop{\mathrm{diag}}\nolimits (t)+E`$ with $`\|E\|_\infty<.01`$
using the row sums of M. Both matrices have row sums one,
so $`\|t-\mathbf{1}\|_\infty<.4`$. Every compatible active
entry is therefore positive. Also $`M^{-1}M^*`$ is invertible,
since its diagonal part has entries above .6 and the
perturbation has norm below .4.

Any two optima would have identical conditional distributions
on each positive row by strict concavity of entropy applied
to their midpoint. Their ratios must be constant on each
connected cut graph. The column constraints on the selected
inputs and invertibility of $`M^*`$ force those constants to
be one. This proves uniqueness.
