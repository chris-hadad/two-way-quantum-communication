# Shortening a given first experiment

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

[How many answers can help?](how-many.md) · [The fixed-report formula](one-preparation.md)

The [diameter theorem](simplex.md) optimizes all likelihoods
with one bound. A different question is what remains if Bob
must start from a given list. On the optimal signal space this
is exactly a least-squares quantization problem to second order.

Fix $`n\ge3`$ and a balanced tuple c. Write $`B=\ln(6)/2`$ and $`d=8\binom n3`$.
Use functions $`g_i`$
in its d-dimensional equality space, probabilities $`p_i>0`$,
pointwise weighted mean zero and pairwise uniform RMS distances
at most one. The first likelihoods are $`p_i(1+t g_i)`$.
Each map $`K(j\mid i)`$ from Bob's answer alone defines new
columns by summing the old probabilities with those weights.
Use **one square root per new column**. No fine answer has
been measured in this replacement. For the comparison allow
all preparations and all legal replies anew.

Under the reference law p let $`G=g_i`$ and send i through K
to obtain j. Each new normalized direction is
$`𝔼[G\mid j]`$. The diameter cannot grow and the
directions stay in the same equality space. For any tuple
the upper bound (3) of the [hierarchy](simplex.md) is at
most the full squared norm times $`\alpha_n/2`$. At c there is
equality, even after the map. Thus by the
[fixed-report theorem](one-preparation.md) the optimum is

```math
nB+\tfrac12 \alpha_n t^2\left(
   𝔼\Vert G\Vert_u^2-𝔼\Vert G-𝔼[G\mid j]\Vert_u^2
                               \right)+O_n(t^3).
```

The error is at most $`50 C_n^3t^3`$, uniformly even if the
routing, likelihoods or weights vary. One can use the **same**
prior in the lower construction for all maps by keeping the
[upper envelope in (4)](one-preparation.md#a-common-preparation-that-reaches-the-price).

For a limit of k new answers deterministic grouping suffices
for the best quadratic coefficient. Indeed at fixed centroids
the cost is linear in each routing probability and assigning
each point to a nearest centroid cannot increase it. Replacing
each resulting centroid by its weighted mean helps again.
This is the familiar [least-squares condition](https://doi.org/10.1109/TIT.1982.1056489).
It asserts no general advantage to deterministic first
measurements. For any fixed list of m distinct directions,
each extra answer up to m helps at small enough positive t.
In fact splitting a positive-variance group into two with
different means strictly decreases the cost. For reduction
from m to $`m-1`$ the exact minimum loss in variance is

```math
\min_{i < j}\frac{p_i p_j}{p_i+p_j}
                           \Vert g_i-g_j\Vert_u^2 .
```

This remains positive at arbitrarily small fixed nonzero
reference masses. The sufficient t can depend on those masses.

With m equally likely vertices at distance one, $`m\le d+1`$,
any grouping into k nonempty sets loses $`(m-k)/(2m)`$.
The factors multiplying $`\alpha_n t^2/4`$ are

```math
1-1/m,\qquad (k-1)/m,\qquad 1-1/k
```

for the full list, its best k-way summary, and the best newly
designed k-way first measurement, respectively. The group
formula follows from the pairwise variance identity applied to
each set before averaging. At eight with $`m=449`$, the ratio
of the gain coefficient of the best reduced bit to that of a
new bit is $`2/449`$. The common diameter and timing matter.

## Arbitrarily long irredundant lists at the same length

For $`m\ge2`$ take m equally spaced points from $`-1/2`$ to $`1/2`$ on any unit
line in the equality space, with equal probabilities. The
variance is $`(m+1)/(12(m-1))`$. Sorted nearest-centroid groups
are contiguous, with a fixed choice at ties. A group of r
points costs $`r(r^2-1)/(12m(m-1)^2)`$. The best k-group cost
is the sum of these quantities for groups differing in size by
at most one, by discrete convexity. Thus no finite universal
number of **coarse** reports preserves every such measurement,
even at fixed n. This is consistent with the exact support cap
for **redesigns**. Even the two endpoints alone, chosen with
equal probability, strictly beat the full list at small t for
$`m\ge3`$. Conversely the original experiment itself is a
stochastic processing of those two columns, with row probabilities
$`p_i(1\pm2z_i)`$ for the points $`z_i`$. Using the summed
likelihood coherently is essential in either direction.

## Eighteen answers outside the small-maximum test

Here is a second control at eight. It needs a specified support
condition on the reoptimized inputs. Use three active positions
and five controls. On each control require that the input pair
crosses 01 against 234. The active part of a new preparation may
be arbitrary and all eight positions may be correlated. Allow
every legal joint reply, including other cuts on the controls.

Let H be the five-bit string recording which control endpoints
survive by those fixed sides. It is uniform given every supported
pair word and known from the lost controls. On a unit equality
direction g for three flags take the 18 scalar positions
$`z_i=\pm j/18,\ j=1,\ldots,9`$. At each H choose probability
weights $`\lambda_i(H)`$ symmetric in the signs. Read H
as a binary integer. When $`H < 31`$ give each of the first
eight magnitudes $`1/160`$ per sign and add $`9/20`$ per
sign to magnitude $`1+(H\bmod8)`$. The ninth is absent.
At $`H=31`$ give the ninth magnitude $`1/200000`$ per sign
and the other sixteen labels equal shares of the remainder. Bob's likelihoods are

```math
b_i(x)=\lambda_i(H)(1+t z_i g(x_1,x_2,x_3)).
```

These are complete and nonnegative at small t. Their sum of
maxima is at least $`16(1/160+9/20)+1/100000=7.30001`$,
using the zero uniform mean of g. The last two labels have
combined physical mass $`10^{-5}/32`$. They overlap the
dense labels in the last context.

The five controls can contribute at most $`5B`$. Indeed after
dropping all reports the survivor conditioned on the opposite
endpoint lies on its other side, with both side choices fair.
For the remaining entropy keep H and drop the rest of the
control losses. Given H the active preparation is unchanged,
the active orientations are fair before the likelihood and the
first rule is exactly the displayed active list at that H.
Marginalizing the control pairs given the active ones produces
a legal kernel for the active cuts. Even revealing all the
control cuts as additional reply labels cannot increase this
upper bound. This proves the average of the respective
three-position bounds, plus $`5B`$. The lower bound uses one
common active prior and [reply (4)](one-preparation.md#a-common-preparation-that-reaches-the-price) with uniform crossing controls.
The reply for a fixed $`z_i`$ uses no H, and the control rows
are uniform on their survivor sides even given all other data.

Consequently the full list beats every stochastic reduction
to at most 17 labels at small positive t, **in yield** under
the stated support restriction. The upper calculation even
allows the routing to depend on H. At $`H=31`$ the variance
loss is at least $`1/(400000\cdot18^2)`$. Indeed adjacent
points are at least $`1/18`$ apart and every weight there is
at least $`1/200000`$. Elsewhere use just nonnegative loss.
The lower construction and every reduced list use the same
three-position error bound. With $`C_3=2744`$ and
$`\alpha_3>.0015`$, $`0 < t\le10^{-26}`$ suffices since
$`100C_3^3 t < .0015/(32\cdot800000\cdot18^2)`$. No claim on arbitrary
changes to the five control supports follows.

These are coherent replacements. Measuring i, using it to
choose the cuts and then discarding it can leave a mixture.
For a worked example of that distinction see [what goes
wrong on one block](noisy-seven.md#where-a-false-gain-comes-from).
The [grouping checks](../checks/reports/groups.py) cover the
interval calculation and the control counts.
