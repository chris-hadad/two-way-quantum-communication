# Exact thresholds under a bound on the normalized Gram matrices

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

Use the [same occupied-word test](coherence.md) on the composite
Kraus maps. At bank size $`n`$, fix any permitted upper bound
$`b_n\ge1`$ on $`\chi_{j,S}`$ for all contributing rows after
restriction to each public class string. Require $`\log_2 b_n=o(n)`$.
Optimize over complete separable lists admitting such a refinement.
All probabilities below include failures. Alice and Bob never
receive the loss types for free.

The exact vanishing-error rate is
$`C=2.76024129279\ldots`$ bits per measured pair. In this class
the exact **asymptotic** fixed-rank rate with zero error is
$`\log_2(112/19)`$. If $`b_1=1`$, the largest perfect one-pair
rank is five. The lower constructions are separable lists. Their
implementation by ordinary local messages is open. The upper
bounds apply also to LOCC under the same restriction.

## A common finite comparison

For $`0\le u\le4/19`$ put

```math
R_4=8,\quad R_M=4+9u,\quad R_D=16-48u,\qquad
 Z_t(u)=\prod_{i=1}^n R_{t_i}(u).
```

The independent weights on $`4,M,D`$ are $`p=(4,4,1)/9`$.
Set $`A(s)=\max_{0\le u\le8/45}\sum_i p_i R_i(u)^s`$.
Writing $`F_n(K)`$ for the best restricted overlap, we have

```math
\mathrm{𝔼}\min(1,Z_t(u)/(2K))
 \ \le\ F_n(K)\ \le\
        b_n^s A(s)^n/K^s
\quad\text{(1)}
```

for every displayed $`u`$ and every $`0\le s\le1`$.
The longer $`u`$ interval on the left includes equalizing the
two five-hit values. The factor two comes from rounding and
packing the diagonal codes. No claim of exact finite overlap is
made.

### Upper bound with varying prices

At $`0< s<1`$, take the maximizing $`u_s`$. Differentiation gives

```math
\frac{R_D}{R_M}=\min\{4,(4/3)^{1/(1-s)}\}.
```

The maximizer is unique by strict concavity. At $`s=1`$ take
$`u_1=0`$ and at $`s=0`$ take the right limit $`u_0=8/45`$.
Use $`\kappa_i=R_i(u_s)^{s-1}/A(s)`$,
$`a=\kappa_M,\ d=\kappa_D`$. Then $`3/4\le d/a\le1`$.
On five hits replace the [nonnegative table](coherence.md#a-weighted-condition-on-every-separable-decoder)
by

```math
4(a-d)W+(4d-3a)\mathbf1 .
```

Here $`W`$ is the scalar table and $`\mathbf1`$ the table of ones.
The two loss comparisons give constants $`a,d`$, and the row sum
is $`16(a+d)=4aR_M+dR_D`$ because $`d=3a/4`$ or $`u_s=0`$.
On four hits use the constant table $`\kappa_4`$, of row sum
$`32\kappa_4`$. The expected row sum divided by the hit count
is $`\sum_i p_i\kappa_i R_i=1`$.

Repeat the fixed-loss inequality of [the weighted proof](coherence.md).
Before averaging over flags it gives
$`K\mathrm{𝔼}_{t|g}(f_t\prod_i\kappa_{t_i})\le b_n\omega_g/h_g`$
for these new row sums. Thus

```math
\mathrm{𝔼}_t[f_t Z_t(u_s)^{s-1}]
                    \le b_n A(s)^n/K .
```

Apply Hölder to this expectation with power $`s`$ and
$`\mathrm{𝔼}_t[f_t Z_t(u_s)^s]\le A(s)^n`$ with power $`1-s`$.
This proves (1), with the endpoints by continuity.

### Lower bound by complete integer codes

Condition on the public class string and set aside the four-hit
inputs, keeping rank eight on each by the pure response. On the
remaining $`N\ge1`$ five-hit inputs use
[the diagonal code](tight.md#a-code-on-the-actual-alternatives)
with the following shape laws. For a fixed loss of the indicated
type, a shape is a set of compatible alternatives, and two
independent uniform alternatives in it determine the local profile
used to charge off-diagonal code pairs.

* For $`M`$ use a two-by-two square in just one quadrant with
  probability $`8/R_M-1`$, and one such square in each quadrant
  otherwise. Each quadrant offers three available rows and
  columns. The two sizes are four and eight.
* For $`D`$ use a whole row of four with probability
  $`(16/R_D-1)/3`$, and the full four-by-four square otherwise.
  Both endpoints of the mixture are integer shapes. The
  same calculation allows all numbers of rows.
  The extreme choices suffice because the profile costs are
  affine in the reciprocal size.

For both types the expected reciprocal shape size is $`1/R_i`$
and the probabilities lie in $`[0,1]`$. Write $`P_{i,j}`$ for
the induced two-word profile law with replacement. The entries
below are $`R_i P_{i,j}`$.

| Type | $`M_2`$ | $`M_1`$ | $`M_0`$ | $`D_2`$ | $`D_1`$ | $`D_0`$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $`M`$ | 1 | 2 | 1 | 0 | 0 | $`R_M-4`$ |
| $`D`$ | 0 | 0 | 0 | 1 | $`R_D/4+2`$ | $`3R_D/4-3`$ |
| Available per word | 4 | 8 | 4 | 1 | 6 | 9 |

Four times the first row plus the second fits the available
row. Indeed $`R_D\le16`$ and
$`4(R_M-4)+3R_D/4-3=9`$. Thus all six profile budgets hold
at once.

For clarity on the integer and completeness steps, at an output
type $`t\in\{M,D\}^N`$ set $`r=\prod_i R_{t_i}`$,
$`m=1+\lfloor r/2\rfloor`$. For the independent product shape
of size $`d'`$, one has $`\mathrm{𝔼}(1/d')=1/r`$.
Reweight by $`(1-1/d')\mathbf1_{d'\ge m}`$, whose mean is at
least $`1-(m-1)/r\ge1/2`$, and take a uniform $`m`$-subset.
For any profile with an impossible position the two words are
distinct. The distinctness conditioning cancels $`1-1/d'`$.
Thus its expected pair count divided by $`m`$ is at most
$`2(m-1)\prod_i P_{t_i,j_i}\le r\prod_i P_{t_i,j_i}`$.
The wholly physical profile is attained just by equal words
and agrees with $`t`$.

For each such code at fixed losses project Alice onto the
corresponding words and Bob onto the code, including every
relabeling within halves, joint half swap and axis exchange on
each input. Use the squared scale
$`(5L)^N p'_t\lambda_t(C)/(m|G|)`$, where $`p'_t`$ is the
product of $`4/5,1/5`$, $`\lambda_t`$ the reweighted code law
and $`G`$ the relabeling group. As in the diagonal code, each profile is one
orbit. The averaged entries on each orbit are at most one by
the table and the distinct-subset bound, with equality on
every physical pair. Complete deficits by basis product
projectors. The actual output-type probabilities are $`p'_t`$
and the state on each positive outcome is maximally entangled
of rank $`m`$. The fixed losses index the list, with no advance
measurement of the hidden type.

Include the saved ranks and convert any rank $`d''\ge K`$
to $`K`$ by Alice's uniform scaled measurement of $`K`$-subsets
and Bob's matching projection, padding the unused complement.
When $`d''< K`$, embed to attain $`d''/K`$. These refinements
have orthogonal nonzero Bob columns on the original cells.
With $`N=0`$ use only the rank-eight factors. Since
$`m\ge r/2`$, the resulting overlap proves the lower half of (1).

## Exponent, fluctuations and perfect ranks

If $`n^{-1}\log_2 K\to r`$, the limit of
$`-n^{-1}\log_2 F_n(K)`$ is

```math
\max_{0\le s\le1}\{s r-\log_2 A(s)\}.
```

The upper half of (1) gives one direction. For a maximizing
$`s`$, use $`u_s`$ and types with counts within bounded rounding
of $`n p_i R_i(u_s)^s/A(s)`$ in the lower half. The derivative
of $`\log_2 A(s)`$ is the mean log value under these weights
by the maximizing condition, with one-sided derivatives at
the endpoints. The multinomial probability costs the relative
entropy of these weights to $`p`$ to first order. The minimum
in (1) adds the positive part of the rate minus that mean.
Their sum equals the stated expression by the derivative
condition at a maximizer, including endpoints. The factor
two costs at most one bit. This is the
[same type argument](ppt.md#rate-and-exponent) as for
the PPT comparison, now with feasible diagonal lists.

At $`s=0`$ the right derivative gives $`C`$ and the law of
large numbers in the lower bound gives vanishing error below it.
For $`\log_2 b_n=o(\sqrt n)`$, the second order also agrees with
[the signed threshold](signs.md#perfect-targets-and-the-fluctuation-scale).
At $`\log_2 K=n C+x\sqrt n+o(\sqrt n)`$, the overlap tends to
$`1-\Phi(x/\sqrt V)`$, where $`V`$ is the variance of
$`\log_2 R_i(u_0)`$ under $`p`$. Indeed take the lower event
$`Z_t(u_0)\ge2K`$ and use $`z=K2^{-n^{1/4}}/b_n`$ in (2) of
[the weighted proof](coherence.md). Both thresholds have the
same standardized limit.

For perfect outputs, condition instead on **all** five hits and
use the original table. Equation (2) there gives
$`K(19/112)^n\le b_n`$, since
$`(4+3/4)/28=19/112`$. For the lower bound take $`u=4/19`$,
so $`R_M=R_D=112/19<8`$. The code above makes every actual
output rank at least $`(112/19)^n/2`$, giving the claimed
asymptotic zero-error rate. A mean norm limit on the full
mixture alone would not justify conditioning on the rare event.

For one pair $`b_1=1`$ gives $`K\le5`$. An integer code of
size five on $`M`$ uses a two-by-two square and one cell in
the opposite quadrant. On $`D`$ use a full row and one cell
outside that row. The ordered-pair counts in the same six
profiles are $`(5,8,4,0,0,8)`$ and $`(0,0,0,5,14,6)`$.
Four times the first plus the second fits five times the
available row. The same twirl and completion therefore give
a perfect five. This finite conclusion uses the restricted
norm bound. The [unrestricted tradeoff](seven.md) does not
settle perfect rank six.

The [replay](../checks/sharpness.py) enumerates the endpoint shapes
and the two integer codes, checks the affine identities and
tests the finite sampling inequalities. No search over large
product alphabets is needed.
