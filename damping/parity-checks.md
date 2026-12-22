# The signed sum and the shortfall

[Hidden parity](hidden-parity.md) · [Amplitude damping](README.md) ·
[Reproduction](../checks/README.md#feedback)

The [first bound](parity-measurement.md) contains a linear sum
on the edges incident to a test word w. For a term on I, that
sum depends only on $`(A_I,X_{-I})`$. Keep the edges on I,
test that w meets them, and average the other positions by
their fair orientations. Under independent uniform edges, each
position in I gets a uniform companion different from its test
letter. Thus the ordinary transfer $`h_t^*(w)`$ replaces each
$`L_{T_i}`$ in the [polynomial](parity-variance.md) by
$`(3/4)v_{T_i}(w_i)`$. This is also the transfer under the
uniform mixed hypothesis on $`\rho`$.

## What parity changes

Consider one component with density
$`1+\prod_i\sigma_i(A_i)`$ relative to uniform independent
edges. Put

```math
\begin{aligned}
 d_i(x)&=\tfrac14\sum_{y\ne x}\sigma_i(xy),\\
 e_i(x)&=\tfrac14\sum_{y\ne x}\sigma_i(xy)L_{T_i}(xy).
\end{aligned}
```

Summing all four possible companions at each position gives
the exact transfer $`h_t^*(w)+J_t(w)`$ with

```math
 J_t(w)=\sum_I w_{t,I}
     \prod_{i\in I}e_i(w_i)\prod_{i\notin I}d_i(w_i).
```

The survivor density itself is $`1+\prod_i d_i(w_i)`$. For the
[opening example](hidden-parity.md), the local d vector is
$`(1,0,0,-1/2,-1/2)`$ at each position before reversing one
graph to impose odd parity. Exactly the all-zero word is missing.

This difficulty persists arbitrarily close to full support.
For the same unreversed signs use density
$`1-\theta\prod_i\sigma_i`$ with $`0\le\theta\le1`$.
Take h equal to the indicator that all eight edges contain 0.
On its support the density is $`1-\theta`$, so its transfer
is exactly $`1-\theta`$ times the uniform transfer. In contrast
all second moments of functions on at most three edges apiece
stay unchanged, since any product of two such functions leaves
at least one sign unused. A low-degree moment test can miss the
whole effect. We retain the complete signed sum even when it
cancels the ordinary transfer.

## A minimum for each word

For $`\pi\ge\gamma\tau`$ combine the two estimates of
$`\Delta/\gamma`$ in relative weights one and $`a=1.184054`$.
The mean tilt is zero on $`\tau`$ and its quadratic cost is
bounded by the template mean of $`V_t`$. For a single component
we therefore need the average of

```math
 \frac{h_t^*(w)+J_t(w)+a c_t(w)-V_t}{1+a}.
```

Here s has law $`\lambda`$, the template uses $`\tau q_s`$
with the actual marks, and w has law $`\nu_s`$ independently
of the template given s. For a mixture the unsigned terms are
common and J averages linearly. The same cost bound applies to
each component. We may minimize separately for each component
and each w, allowing even the choice of cut to depend on w
when taking the lower bound. The result may be negative at
individual words. Its average uses

```math
 \sum_s\lambda_s\nu_s(w)=1/5^8 ,
```

which follows from completeness of Bob's likelihoods on **all**
words. No component label is supplied to either laboratory.

Here are the finite steps in that minimization.

1. For each [price row](parity-prices.md#the-fifteen-rows) list
   the hit counts in the three coefficient groups. A hit means
   the test letter belongs to the smaller side. This gives
   350 box types in all, fixing $`h_t^*,c_t,V_t`$.
2. At each test letter place its four incident signs
   in all ways. For smaller side size k and hit indicator b,
   fix the first $`k-b`$ companions inside the side. Permuting
   signs covers all choices. Reverse all four signs if necessary
   to make d nonnegative, changing e by the same sign to give
   $`e'`$. Retain both choices at zero.
3. In each group multiply the factors $`20|d_i|+20e_i'Z`$
   through degree four. For each coefficient triple take the
   product of the corresponding three polynomial coefficients,
   multiply by the listed integer and sum. Divide by
   $`10^9 20^8`$. This evaluates J up to the product of reversal
   signs. Retain its extrema for each count of half and full
   magnitudes of d, allowing zero as well. More than four zero
   factors force J to vanish. The all-positive placement must
   reproduce the ordinary transfer.
4. In the conservative check allow either overall sign. In the
   sharper check use the sign of $`\prod_i d_i`$ whenever nonzero.
   The two magnitude counts and this sign, recorded as zero
   when a factor vanishes, give 54 states. Minimize over rows,
   hits and placements at each state.

For the average, the five values of $`2d_i`$ are the positive
degrees minus two. The 252 graphs give the following sorted
lists.

| Values in ascending order | Graphs |
| --- | ---: |
| −2, 0, 0, 1, 1 | 30 |
| −1, −1, 0, 0, 2 | 30 |
| −1, −1, 0, 1, 1 | 60 |
| −1, 0, 0, 0, 1 | 120 |
| 0, 0, 0, 0, 0 | 12 |

Convolve eight such lists, adding counts and multiplying signs,
to count the $`5^8`$ uniform words. The state bounds no longer
depend on the order of the axes, so the 495 multisets suffice.
The least averages rounded down in trillionths are 6,370,904,865
and 6,428,116,251. This proves the first row of the
[comparison](hidden-parity.md#the-comparison) after restoring
the factor $`\gamma`$.

## When a reference edge is missing

For the shortfall comparison use the actual $`\pi q_s`$ to
choose the template. At each a the first bound has
$`\sum_s\lambda_s z_s(a)=1`$, even if that a never occurs.
Consequently

```math
 F(a)\le h_{\max}+\max_u(-u-\beta u^2)
       =h_{\max}+1/(4\beta).
```

Use $`K=.706`$ as an upper bound in the conservative calculation
and the right side itself in the sharper one. Restrict the
**nonnegative** L to the common part of $`\pi,\alpha\rho`$.
Only then replace L by F, which may have either sign. This gives

```math
 \Delta\ge\mathrm E_\pi L
 \ge\alpha\mathrm E_\rho F-\epsilon K .
```

Add $`\alpha a`$ times the orientation bound with $`a=1.36`$.
The ordinary transfer applies under $`\rho`$, so a lower bound
is the minimum over the 350 types of

```math
 \frac{\alpha(h_t^*+a c_t-V_t)-\epsilon K}{1+\alpha a}.
```

Write $`r=.77`$ and replace $`\epsilon`$ by its allowance
$`d+s(\alpha-r)`$. The basic variance multiplier decreases
because $`C_I\le.9`$ and $`s < .1`$. The sharper single-position
multipliers are constant. Bound $`V_t`$ throughout by its value
at r. Let B be the minimum at r. Subtract $`B(1+\alpha a)`$
from each numerator. The slope is at least
$`(B+dK)/r-sK>0`$, checked for each allowance. Thus B works
on the whole closed interval.

| d | s | Conservative floor | Sharper floor |
| ---: | ---: | ---: | ---: |
| .00010 | .0114 | 6,258,510,888 | 6,341,754,221 |
| .00008 | .0066 | 6,265,588,174 | 6,348,721,111 |

These too are in trillionths of a nat per bank. Both conservative
minima occur on row 11 at hits $`(6,0,1)`$, both sharper ones on
row zero at $`(0,4,0)`$.

## Reproducing the calculation

From `checks/feedback` run `python3 -IBS parity.py`. The
[program](../checks/feedback/parity.py) checks the digest of
[the two coefficient tables](../checks/feedback/parity.json)
and uses the Python standard library. The numerical choice of
the 187 integers in each table need not be reproduced to verify
them. Products, sums and pivots are exact. For each logarithm,
exponential and square root use precision 68, moving one decimal
neighbor outward both before and after the correctly rounded
monotone operation. The resulting rational endpoints give
lower prices and upper exponential costs.

As controls, smaller single-position multipliers $`(.5,.7)`$
fail the quadratic test, a tangent on row 14 takes a negative
value, and the conservative calculation with $`d=.0002`$ and
$`s=.0114`$ falls below the tie. A failed lower bound does
not exhibit an achievable rate.
