# How much more could the signed test earn?

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

The [three-signal gain](gain.md) uses $`f=(1,-1,0,0,0)`$ and
a report with likelihood

```math
b(s|x)=\frac{1+s t U(x)}2,\qquad U(x)=\prod_i f(x_i).
```

Fix this **family**, leaving the strength $`0\le t\le1`$,
the initial joint prior and the subsequent crossing rules
free. All singleton and two-site cuts and all stochastic
mixtures are allowed. The initial public message can select
the coordinates and the strength. Distill the flagged outputs
as in [the physical comparison](gain.md#what-is-a-crossing).

* On **two** successes the best yield is exactly $`\log_2 6`$.
  Every positive strength falls short.
* On **three**, the maximum gain over $`\frac32\log_2 6`$ is
  strictly between $`4.78098`$ and $`4.7813`$ times $`10^{-14}`$
  ebits per triple. The construction attains over 99.99%
  of the maximum **gain**. A gain requires $`0< t<0.00007`$.

The statement applies to a product of such fixed report channels
on disjoint groups even with an arbitrary joint preparation and
joint choice of cuts. Conditional on one group's word and sign,
the other reports and words give no further information on its
orientation. Marginalizing the reply to the cuts in this group
therefore gives a legal local kernel. Bound the full conditional
entropy by the sum of the group entropies given just their own
losses, reports and cuts. This proves the upper bound with
additive group budgets. Concatenation gives the corresponding
lower comparisons. It does not cover a single receiver effect
coupling those groups.

[A bound on overlapping sums](sums.md) and a
[bound on strings of signs](overlap.md) treat larger
families with different restrictions.

## Price every possible word

Use nats, $`n=2`$ or 3, $`h=\frac12\ln6`$, $`m=2^n`$ and
$`V(a)=\prod_i\sum_{j\in a_i} f(j)`$. Reflect sites 0 and 1
on the first axis for the minus report so that both signs can
be studied with $`B(x)=1+t U(x)`$. The reflection reverses
$`V`$. For a fixed tuple of cuts choose any positive weights
$`y_a`$ on the crossing words. At each fixed loss $`e`$ predict
the matching survivor $`x`$ with probability proportional to
$`B(x)y_{x\cup e}`$. A zero likelihood needs no predictive mass.
A zero denominator never occurs on a contributing history.
Write $`D(e)`$ for the sum of these numerators.

Choose one common scalar $`\lambda`$. Suppose **every** crossing
word for every cut satisfies

```math
\frac1m\sum_{x\in a} B(x)
 \left[\ln\frac{D(a\setminus x)}{B(x)y_a}-nh\right]
 -\lambda V(a)\le u .
```

Use zero for terms of zero weight. The predictor may depend on
the cut. This bound suffices for an upper gain of $`u`$ nats.
Multiply by the prior times Alice's probability for this cut,
using the reflected word at minus. Sum all cuts and words
and average the signs. Cross entropy bounds the actual entropy
from above. The baseline is subtracted with its true mass.
The $`\lambda`$ terms cancel because Alice uses one prior and her
replies at each sign sum to one on every word. This cancellation
would fail if the prior could anticipate the report.

For two sites on the small side distinguish zero, one or two
marked sites there. For a singleton distinguish a neutral site
and a mark. Permute the axes and the three neutral sites on
each axis. The marks can also be swapped on any even number of
axes. If some axis keeps the marks together, it can absorb a
parity change. Otherwise retain both possible parities of which
marks are on small sides. This gives 18 and 39 shapes, of which
7 and 11 are entirely balanced. The [checker](../checks/signed_bound.py)
counts all $`15^n`$ actual cut tuples for coverage. At each shape
it builds the full list of words and orientations, recording the
multiplicities of the terms in $`D(e)`$. It combines candidate
word types only after checking that their cost rows agree.
A predictor need not describe an attainable instrument.

## From zero through 0.0004

The cancellation is delicate here. Put $`r=1/2500`$,
$`\alpha=\ln(3/2)`$ and take

```math
\lambda(t)=-\frac{5n\alpha}{2m}t+
 \begin{cases}
 1.5t^2 & n=2,\\
 6.29998t^2-108t^3 & n=3.
 \end{cases}
```

A uniform prediction on the box opposite the loss suffices
for any unbalanced tuple. At zero the missing amount is at least
$`\alpha/2>1/5`$. The perturbation of the mean log volume minus
baseline is at most $`5t`$ since each axis permits one through
four choices. Also $`|\lambda|<3t`$ for $`0< t\le r`$.

For each balanced shape construct $`y_a`$ as a polynomial through
degree four with constant one. For the uniform posterior box
of size $`W`$, separate out $`\ln W-nh`$, which equals
$`(2j-n)\alpha/2`$ if there are $`j`$ size-three factors. The other
logarithms are of polynomials with constant one, from
$`D/W`$ and $`B y_a`$. It suffices to check both rational endpoints
enclosing $`\alpha`$. To see this, separate the **actual** excess
into its log-volume term, the scalar charge and the negative
divergence from uniform on each box. For fixed physical
weights this expression is affine in the parameter replacing
$`\alpha`$. The predictors bound the negative divergence at
each endpoint and may be chosen separately.

Here is how the fourth-degree predictions are generated. Let
$`P`$ take a function of the word, choose a fair orientation and
average over a uniform new survivor in the box opposite the
loss. Let $`J`$ average over all crossing words. At each order
$`k=1,\ldots,4`$, take the current vector $`v`$ of coefficients of
the word prices with the new coefficient of the weights still
zero. Adding a weight coefficient $`z`$ changes this order by
$`(P-I)z`$ by differentiation at the constant weights. Solve
$`(I-P+J)z=v-Jv`$ and use $`z`$ in the weights, rounding after the
first order to a multiple of $`10^{-24}`$. This is a way to
find a test. The proof re-evaluates all prices from the
resulting rational polynomials.

For a logarithm of $`p(t)`$ write $`q`$ for its fourth-order
series, with $`p(0)=1`$. Compute by matching $`p q'=p'`$
through degree three. The sum of the absolute nonconstant
coefficients of $`p`$, weighted by powers of $`r`$, is below
one half. This also certifies positivity. If $`e_i`$ are the
coefficients of $`p q'-p'`$, the absolute error in $`q`$ is at most

```math
\frac{2t^5}{5}\sum_{i\ge4}|e_i|r^{i-4}.
```

This follows by dividing by $`p`$ and integrating. Multiply by
$`B`$, including the discarded fifth-degree term, and use the
largest coefficient at each order across all words, with
the largest absolute remainder. The constant and linear terms
are exactly zero. The resulting bound is
$`t^2(A+B_1t+C t^2+D_1 t^3)`$, with $`D_1`$ nonnegative.

For $`A\le0`$ the program proves strict negativity for every
positive $`t\le r`$. For positive $`A`$ it proves negativity from
$`0.00007`$ to $`r`$ and checks the remaining 70 intervals of
width $`10^{-6}`$. On one with right endpoint $`d`$ use
$`B_2=B_1+d\max(0,C+D_1 d)`$. This leaves
$`t^2(A+B_2t)`$, maximized at the critical point
$`-2A/(3B_2)`$ clipped to the interval. The largest certified
upper bound after conversion to bits is below
$`4.7813\cdot10^{-14}`$.

## The rest of the interval

At strength knots from $`r`$ through 1 the checker proposes
positive weights by exponentiating large row costs and
renormalizing. It rounds the proposals to positive integers
and the common scalar to a rational. The proposal need not
converge. The proof uses integer log bounds to certify every
cost again. No decision about coverage, a sign or the final
constant depends on floating-point accuracy.

For two consecutive knots $`a< b`$ use the same prior and cut
kernels throughout the interval. The homogeneous conditional
entropy at an intermediate point is at most the chord plus

```math
\begin{cases}
 (b-a)^2/[8(1-b)] & b<1,\\
 b-a & b=1 .
 \end{cases}
```

For the sign of the correction, write
the entropy as the sum of $`\phi(\text{loss mass})`$ minus
the sum of $`\phi(\text{cell mass})`$, for $`\phi(z)=z\ln z`$.
The first sum is convex and can only reduce the excess.
By homogeneity it suffices to bound the chord gap of
$`\phi(1+tU)`$ with the unperturbed cell weights, which sum
to one. For $`b<1`$ use the second derivative bound $`1/(1-b)`$.
At the last interval use the same quadratic estimate with
curvature one for $`U=1`$, zero cost for $`U=0`$ and
$`\max_{0\le x\le1}(-x\ln x)=1/e`$ after scaling for $`U=-1`$.
Now take the optimum. Every protocol's two endpoint values
are bounded by the endpoint certificates. All 63 intervals
for pairs and 146 for triples have negative upper excess
even after adding the stated allowance.

### Integer arithmetic

The program removes powers of two. For $`1\le y\le2`$ compute
$`\ln y=2\sum_{i\text{ odd}} z^i/i`$, $`z=(y-1)/(y+1)`$,
through degree 59 in units of $`10^{-25}`$. The geometric
tail costs less than one unit. Round $`z`$ down. At each
multiplication by its square and flooring, the absolute
power error grows by at most three units, since both the
power and $`z`$ are at most one. Including one more unit for
each division gives total error below 3,000 units by
summing $`2(2+3j)`$ for $`j=0,\ldots,29`$ and adding the tail.
The lower and upper endpoints include all binary shifts.
The small-strength calculations then use exact fractions.
Run [signed_bound.py](../checks/signed_bound.py) with assertions enabled.
The tests are a finite computational certificate for a continuum
of strengths. They leave other joint likelihoods open.
