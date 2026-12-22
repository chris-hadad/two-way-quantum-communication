# One cut is forced at the optimum

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Use [the overlapping measurement](combined.md) on a triple.
Even a prior chosen from **all distributions on 1,000
edge words**, including correlations and zeros, leaves
the compulsory measurement's best rate strictly below
omission. Its optimum in bits per triple is in

```math
\begin{aligned}
&[3.796580753473010768676407863, \\
&\quad 3.796580753473010768676407864].
\end{aligned}
```

There is a unique best prior in the announced coordinates.
It uses all 216 words crossing the fixed cut $`01\mid234`$
at every position. Both signs require that cut tuple $`r_*`$
on every supported input. No choice after the sign can
improve on it. On dropping the measurement there are many
maximizers, with value $`\tfrac32\log_2 6`$.

## A bound valid even on unused actions

Write $`h_{ae}^s=2+s(U(x)+V(x))`$ on each orientation of
the triple a with loss e, and zero on incompatible
entries. Set $`n_{as}=\sum_e h_{ae}^s`$ and
$`w_s(a)=n_{as}/32`$. The only zero sign probability
is minus at $`(01,01,01)`$.

For a cut tuple r choose positive forecast weights $`z_a`$
on all compatible input words. At e,s,r predict a
proportionally to $`z_a h_{ae}^s`$. Define the cost per
realized sign by

```math
g_{sr}^z(a)=\frac1{n_{as}}\sum_{e:h_{ae}^s>0}
 h_{ae}^s \log_2
 \frac{\sum_j z_j h_{je}^s}{z_a h_{ae}^s}
```

for $`n_{as}>0`$. The sum over j is restricted to compatible
words. For a late reply the expected entropy is at most

```math
\sum_a p_a\sum_{s:w_s(a)>0} w_s(a)\max_r g_{sr}^z(a),
```

where each maximum uses all cuts at a. Use separate
forecasts for different cuts or signs. For early choice
move the maximum **outside** the sign sum. These
inequalities follow from cross entropy. The excess for
the actual actions before taking maxima is the sum of
the row divergences weighted by their true masses.
For positive joint masses on one cut the corresponding
costs before maximization are also the derivatives of
the homogeneous entropy sum. The derivatives of the
logarithms cancel on summing within each row.

## The fixed inputs

A feasible lower bound uses nonnegative joint masses
$`p_a K_s(r\mid a)`$ with the required sums in every input
column. At early timing share those masses across signs.
The homogeneous entropy is concave in these masses, so
averaging a feasible policy over the relabelings that
preserve the entire experiment cannot reduce its yield.

In the [first computation](../checks/combined_checks.py)
classify cuts by coordinate permutations and independent
exchanges of 0,1. The [candidate tables](../checks/README.md#overlapping-signs)
are indexed by cut and edge simultaneously. In each
coordinate concatenate the smaller cut side, a colon
and the occupied pair, sorting the digits within each
part. Use the lexicographically smaller result under the
two possible labelings of 0 and 1. Sort the three strings
and join with commas. Look up the weight, using zero for
absent entries, and normalize over the 512 eligible cut
tuples. This is done separately on the two signs for
late, with one table for early and another for omission.
Every supported input has positive total. Unused inputs
can use a singleton at the lower endpoint on each axis.
The representative calculations cover 373,248, 512,000
and 262,144 labeled combinations of positive-prior edge
words and compatible cut tuples, respectively.

A [second computation](../checks/sign_bounds.py)
also uses a simultaneous exchange of 3 and 4 across
coordinates when it preserves the prior and the sign
channel. For a single component it uses that component's
own symmetries. For each cut orbit transport every
compatible edge word to the representative. Give each
such cell a share of its edge orbit's mass across all
the cut representatives. The shares sum to one over
each edge orbit. The lower estimate rounds the shares to
multiples of $`2^{-90}`$, corrects the largest entry to
restore the sum and averages under the subgroup preserving
the representative cut. Spread this mass over that cut
orbit by the relabelings. The transported law is
invariant, so the total mass on each edge orbit is
uniformly distributed among its words. This gives the
desired prior. The entropy sum at the representatives
has exactly the value on lifting because the conditional
probabilities agree under transport. Null sign columns
can use arbitrary valid replies.

Use the positive forecasts independently on all cut
representatives for the upper estimate and transport
them back. Every input and every cut enters the price
test even if it has no weight in the optimizer. An
initial restriction of the action set missed useful
cuts on the full input. Restoring the omitted actions
and rechecking **all** comparisons closed the intervals.
There is no requirement of symmetry on a competing
kernel. The [17 calculations](../checks/sign_bounds.py)
include the separate component disclosures and both
signs for every late test. The [numerical procedures](../checks/sign_newton.py)
are discovery aids. Their convergence is not a premise.

## Locating the exact optimizer

Restrict first to $`r_*`$ and its 216 words. Let M be the
optimum on this simplex, attained by compactness. Use a
positive rational trial law q with six weights. They
are indexed by the number of occurrences of 2 and the
smaller of the counts of 3 and 4 in the three low endpoints.
The [integer check](../checks/one_cut_bound.py)
bounds the gap between the trial value and the maximum of
the combined derivatives by less than $`10^{-28}`$ bits,
and $`q_a>1/300`$. This proves the numerical bracket above
on M, without deciding optimal support yet.

Let P be any exact optimizer on this restricted simplex.
Write $`r_a=P_a/q_a`$ and similarly $`r_y=P_y/q_y`$ on
a positive trial record $`y=(e,s)`$. The primal gap pays
for the weighted sum of divergences of the posterior
input laws at y. By Pinsker, on each incidence,

```math
\begin{aligned}
&q_a P(y\mid a)|r_a-r_y| \\
&\le P_y\|P_{A\mid y}-q_{A\mid y}\|_1 \\
&\le\sqrt{2\cdot10^{-28}}.
\end{aligned}
```

If the actual row vanishes both incidence ratios are zero.
Write each word as its H endpoints and its L endpoints.
With the H word as the loss and minus sign, the transition
probability is at least $`1/16`$ for every low word.
With the L word as the loss and plus sign it equals
$`1/8`$ for every high word. Thus two input words can
be connected through two shared records, changing the L
word first and then the H word. All $`r_a`$ differ by at
most $`48\cdot300\sqrt{2\cdot10^{-28}}< 10^{-8}`$.
They average to one under q, so P is interior.

Consequently the combined derivative at P equals M
on every one of the 216 words, by stationarity and
homogeneity. Any second optimizer would have zero
divergence on the same rows relative to P. The shared
records force every ratio to be identical and hence
one. Symmetry now implies the six-weight description
for the unique optimum. It is correlated. Fix all
three high names at 0. Denoting low words by subscripts,
the calibrated trial satisfies

```math
q_{222}q_{332}(1+10^{-8})^2
 < q_{232}q_{322}(1-10^{-8})^2 .
```

The same strict ordering holds at P without the factors,
whereas a product law gives equal cross products.

## Pricing all other cuts

Use the sign-specific prices on $`r_*`$ at P on its
compatible inputs, and assign price M per possible sign
on all other inputs. The weighted sum over signs is M
at **every** word. The single-sign prices at P differ
from their trial values by at most
$`\log_2((1+10^{-8})/(1-10^{-8}))< 10^{-6}`$.

The [certificate](../checks/one_cut_bound.py)
checks the unused cut tuples against the trial prices
and a lower bound on M. Sign plus admits 511,784 unused
input-action pairs and minus admits 511,272. On each
such pair the forecast cost falls short of the assigned
trial price by **more than .068825 bits** on plus and
**more than .137205** on minus. The 168 cut orbits use
only the transformations preserving this sign channel
and the stated prices. Each member has a transported
forecast of the same cost. Therefore, with all corrections
included,

```math
H(A\mid E,S,R)\le M-.068\,P(R\ne r_*).
```

The exact optimizer must use $`r_*`$ almost surely. The
preceding proof on its compatible words then forces P.
This also proves equality of the two compulsory timings.
Permuting public coordinates consistently, modifying
null columns or changing a physical implementation
of a kernel is outside this uniqueness statement.

### A second proof of the support

The [other certificate](../checks/combined_support.py)
uses shorter rational weights and 286 cut orbits. Here
q denotes its own normalized trial. Work in bits and
**include** the probability of each sign in its price,
so the derivative for sign s is $`w_s(a)g_{sr}^q(a)`$.

On the fixed cut the combined derivatives at q have
spread below $`10^{-12}`$. Their q average is the trial
value. The weighted sum of posterior divergences at an
exact restricted maximizer P against q is therefore below
that spread. Divergence in bits dominates the sum of
squared differences of square roots of probabilities.
Apply $`-\ln t\ge 1-t`$ to the square root of the
likelihood ratio and sum. In the notation for incidence
ratios above, each positive transition then satisfies

```math
q_a P(y\mid a)
 (\sqrt{r_a}-\sqrt{r_y})^2 < 10^{-12}.
```

The left side is zero on an absent actual row.
Each $`q_a>1/300`$ and each positive transition is at
least $`1/32`$. The roots differ by less than .0001.
The same two shared records connect any two inputs
in four incidences. Since the $`r_a`$ average to one,
their square roots lie within .0004 of one. All incident
roots exceed .9995. Each log in a derivative therefore
changes in absolute value by at most

```math
\frac{2(.0001)}{.9995\ln 2}< .0003 .
```

The weights in one sign derivative sum to at most one.
The trial prices exceed every competing forecast cost
by more than .009 bits on positive cells. Hence replacing
the trial derivatives by the exact ones preserves strict
separation. On words outside the fixed cut use the
certificate's prices $`3.74\,w_s(a)`$. These sum to
$`3.74< M`$. This again forces the maximizing support
and the fixed reply.

In both implementations floating proposals are rounded
to positive integers before pricing. The
[logarithm bounds](../checks/one_cut_bound.py)
use powers of two and the odd series for twice the inverse
hyperbolic tangent. They include all rounding and tails.

### Checking the arithmetic

For a ratio reduced by powers of two to $`u/v`$ between one
and two, take $`r=(u-v)/(u+v)`$. In the single-cut proof use
40 odd terms of $`2\mathop{\mathrm{atanh}}\nolimits(r)`$
rounded down in units of $`2^{-108}`$. The scaled tail is
less than one since $`r\le 1/3`$. Adding 41 units bounds the
true sum from above. Use both bounds also for division
by $`\ln2`$. For unused cuts the upper bound uses the lower
grid point of spacing $`1/4096`$ then
$`\ln(1+t)\le t`$ on its multiplicative remainder.

For the fixed-input Newton calculation the scale is
$`2^{61}`$ with 28 terms on a grid of spacing $`1/1024`$
and three terms for the remaining ratio. At the
residual argument below $`1/2048`$, the scaled tail
starting at degree seven is below one. Allow 33 units
in total for both series and their tails. The separate
[short logarithm check](../checks/combined_logs.py)
uses the lower point at spacing $`1/4096`$ and a cubic
Taylor polynomial with a fourth-degree allowance for
the remainder. These computations bound actual integer
forecasts. The numerical updates only supply proposals.

## Repeated groups

Take any number of triples, with the actual likelihood
a product of these channels and the vector of all their
signs reported. The prior and separating reply can
still be joint. At each group the other pairs and
signs give no further information about the orientations
given that group's pairs and sign. The marginal reply
therefore has a legal kernel at the specified timing.
Conditional subadditivity bounds the score by the sum
of the group optima. Independent repetition attains it.
Equality forces the fixed cuts. On these cuts the same
two shared records, now using vectors of minus and
plus signs, connect all words of the bank with positive
transition probability. The product of the optimal
laws is a maximizer with full support there. Concavity
and equality in the posterior comparison force any
other maximizer to agree with it. This does not treat
a single garbling of the sign vector before it is read.
