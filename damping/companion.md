# A fresh companion that can depend on the old one

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

## Scope and margin

Under the hypotheses of the [pentagon result](pentagons.md), allow
**every independent balanced preparation with each edge mass at
least $`.02`$**. This includes unrelated priors and labelings on
different axes under a single unrestricted finite first report and
joint separating reply. The uniform strict deficit from $`\ln(5/2)`$
is greater than $`.000781`$ nats per saved flag. Thus outward upper
bounds are $`1.32080136`$ ebits per flag, $`.52832055`$ for the direct
leading slope and $`.52832066`$ for the split slope. The stronger
bounds on the earlier regions still add position by position.
The count, channel, repetition and assistance conventions are
unchanged from the [physical comparison](counted.md).

This extension covers the gap left by the previous polygon,
namely a triangle including the new corner with excesses
$`(t,u)=(.7,.3)`$. It uses the same fresh-pair information budget
at all positions, with a different auxiliary draw on this triangle.
A genuine [failure](#a-local-failure-and-repair) of ordinary
resampling at the new corner motivates the change.

The flat five-dimensional volume now covered is exactly
$`1-(4/5)(3/10)^5=.998056`$. In the [slice calculation](pentagons.md#how-much-of-the-polytope-this-covers)
the only exclusions are $`r<.3`$ for one of the ten possible
exceptional edges. They are disjoint. This volume is unrelated
to the frequencies of preparations in a protocol.

## Changing the fresh channel at the actual cost

Use the variables from the [first proof](pentagons.md#information-paid-for-the-fresh-pair),
with $`X'`$ conditionally independent of $`X`$ at the same full loss
word $`E`$ and transcript $`F=(S,R)`$. This time we charge for a change of transition.

For clarity we derive its costs. At site $`i`$ and redrawn survivor $`x`$
let $`Q_x`$ be a stochastic matrix on the four other names, with
stationary law $`K_x`$. Given $`X',E`$ draw the coordinates of $`V`$
independently as $`\{x,j\}`$ with $`j\sim Q_x(E_i,\cdot)`$, allowing
different matrices by site. The plain choice $`Q_x(y,j)=K_{xj}`$
is available everywhere, including the [first 48 rows](pentagons.md).

The conditional loss word given $`X',S`$ has product law with factors
$`K_x`$. Indeed the joint law of $`X',E,S`$ agrees with that of $`X,E,S`$
and the first report is made from the survivors alone. Hence $`V`$
given $`X',S`$ has the original reverse channel by stationarity, so
$`(V,S)`$ has the law of $`(A,S)`$. The loss word given $`X',A,F`$ is
determined by the old endpoint opposite each redrawn survivor.
The information identity therefore gives

```math
\begin{aligned}
 n\ln(5/2)-Y
 &=I(A;S)+I(X';A,R\mid S)\\
 &\ge I(V;A,F)-I(V;A,R\mid X',S)\\
 &\ge \sum_i\left[I(V_i;A,F)
 -𝔼\,D\big(Q_{X'_i}(E_i,\cdot)\Vert K_{X'_i}\big)\right].
\end{aligned}
```

The first inequality drops $`I(X';A,R\mid V,S)\ge0`$. The
second uses unconditional independence of the $`V_i`$ and the
exact conditional product divergence for the penalty. No lab
observes the new word or the actual losses.

Condition on the full original pair word and transcript. For a
possible redrawn site $`x`$ let $`y(x)`$ be the opposite old endpoint
and put $`P_{xj}=Q_x(y(x),j)`$, $`q_x=P(X'_i=x\mid A,F)`$.
For $`x\ne j`$ let $`a=q_xP_{xj}`$, $`b=q_jP_{jx}`$. The fresh edge
$`xj`$ has mass $`a+b`$ against reference $`(2/5)K_{xj}`$. Subtracting
the charged divergence above cancels the terms in $`\ln K_{xj}`$.
The resulting local function is

```math
J_Q(q)=\sum_{x\ne j} q_xP_{xj}
    \ln\left[\frac{5}{2}\frac{q_xP_{xj}+q_jP_{jx}}{P_{xj}}\right].
 \quad\text{(1)}
```

Zero-mass terms have value zero. It replaces $`J_K`$ in the
[earlier local inequality](pentagons.md#information-paid-for-the-fresh-pair).
The common posterior, one cut under reversal, orientation masses,
loss-dependent price and site tilt keep exactly the same constraints.

## Keeping stationarity through interpolation

Here $`t`$ and $`u`$ are the two positive edge excesses on 01 and 34
in the earlier decomposition, $`t\ge u`$. The only new region
needed has vertices $`(.6,.4),(.7,.3),(.7,0)`$, numbered 0, 1 and 2
**within this note**. The first two vertices have zero remaining
cycle coefficient. Vertex 2 may use any of the four cycles through
both 01 and 34. Thus the triangle of laws is represented by the
convex hull of six kernels.

One fixed table $`R_x(y,j)`$ with row sums zero works on that entire
hull. Write

```math
Q_x(y,j)=K_{xj}+R_x(y,j)-\sum_{z\ne x}K_{xz}R_x(z,j).
 \quad\text{(2)}
```

This sums to one, is affine in $`K`$ and has stationary law $`K_x`$
identically. It suffices to check nonnegativity at the six kernels.
Equation (2) imposes stationarity throughout the hull even though
jointly interpolating unrelated stationary matrices and their laws
would in general lose it.

For fixed $`q`$ and endpoints, (1) is concave in $`Q`$. Indeed it
equals $`\sum_x q_x\ln(5q_x)`$ plus a sum over unordered pairs of

```math
a\ln\frac{a+b}{2a}+b\ln\frac{a+b}{2b}.
```

The latter is the perspective of binary entropy minus the linear
term $`(a+b)\ln 2`$. Consequently we may replace the inner $`J_Q`$
by the barycentric combination of its values at the six kernels
for a lower bound. The outer kernel is linear and nonnegative.
Interpolate the potential differences linearly as well. For each
pair of kernels $`i,j`$, check the symmetric average of the old
factor $`K_i`$ times $`J_{Q_j}`$ and price $`V_j`$, and $`K_j`$ times
$`J_{Q_i}`$ and $`V_i`$. In particular the same cuts, likelihoods and
redraw laws enter both terms before minimization. The tilt is
specific to this mixed row and averages to zero on uniform
survivors. Nine rows cover the 21 unordered pairs with repetitions.

[The data](../checks/balanced/qprices.py) use units $`10^{-9}`$. For $`R`$, take the
lexicographically smallest $`(x,y,j)`$ under independent swaps of
01 and 34, obtain the corresponding entry of `ADJUST` (zero if
absent), and subtract its ordinary mean over the four $`j\ne x`$,
holding $`x,y`$ fixed. This construction is equivariant under both
swaps. The potential convention uses the full automorphism group
of each **knot kernel** as in [the previous proof](pentagons.md#why-48-mixed-rows-suffice),
including the singleton-loss extra term. These groups can differ
from the group defining $`R`$. For tilt rows $`(2,2,n)`$ the first
cycle is 01234 and the second in order is 01234, 01243, 10234 or
10243. All other rows need only the base cycle wherever a cycle
appears. Orbits use independent swaps of 01 and 34. The numerical
search used linear upper tangents in $`Q`$ to find promising
adjustments and prices. Its numerical optima play no part in
certification.

## Verification

[stationary.py](../checks/balanced/stationary.py) builds the ordered kernels, transitions
and weighted prices. [stationary.cpp](../checks/balanced/stationary.cpp) checks the
row sums, stationarity and a $`.02`$ floor on allowed companion outputs.
For a positive normalized proposal $`z`$, replace $`q_xP_{xj}+q_jP_{jx}`$
inside the logarithm of (1) by $`z_xP_{xj}+z_jP_{jx}`$. The difference
from the true result is the relative entropy of the fresh unordered
edge law at $`q`$ to that at $`z`$. Thus the result is a linear lower
bound in $`q`$. Do this for both weighted terms and add the mixed
price before minimizing coefficients over each side.

The [ordered simplex proof](pentagons.md#continuous-verification)
and its checks of roots, exact bisection and directed logs apply.
The proposal grid now has 1536 intervals. With proposal denominator
$`2^{32}`$ and companion denominator $`T=4\cdot600\cdot10^9`$ the log
argument has numerator at most $`5\cdot2^{32}T`$ and denominator at
most $`2\cdot2^{32}T`$. Reduction to $`[1,2]`$ by powers of two keeps
both below $`2^{76}`$. The series scales by $`2^{46}`$, safely within
signed 128-bit intermediates. The argument is at least
$`(5/2)2^{-32}`$ and at most $`125`$, so absolute logs are below
32 nats. An accumulated site coefficient before division has
at most eight terms each bounded by $`200 T\cdot32\cdot2^{46}`$.
Stationarity totals fit in 64 bits. The mixed price denominator
is $`2\cdot600\cdot10^9`$. Final directed rounding and checked
64-bit likelihood accumulation are as before.

## A local failure and repair

At knot 1 the light edges 01 and 34 have probabilities $`.02`$
and $`7/150`$, respectively. The matrix $`K`$ has entries $`.05`$ and
$`7/60`$ on those edges. [nine.py](../checks/balanced/nine.py) gives nine profiles,
averaged uniformly over independent swaps of 01 and 34.
`MASS` contains joint profile and original survivor probabilities
in units $`10^{-7}`$. Divide each row by its sum for the common
posterior, then draw the actual loss with channel $`K`$. The cut masks
`CUT` are in lexicographic edge order and are unchanged on reversal.
The two `COLOR` entries per edge give first-color probabilities
in units $`10^{-7}`$ for the smaller and larger original survivor,
respectively. A color is a latent variable in the local comparison.

Condition on cut, loss and color, averaging over the profiles and
relabelings. Draw a new survivor independently from the resulting
distribution of the old one. Thus all local conditional iid
conditions hold. Average over the latent color when evaluating
the fresh-pair projection at the fixed old profile, relabeling
and edge. The survivor marginal is exactly uniform and all
loss-conditioned potential differences cancel. The mean plain
projection is below **.000757971** nats. This obstructs the local
plain test even with the matching local conditional iid constraints.
The adjusted projection (1) using the actual certificate gives
**more than .000796280** on the same witness, after the charge
for dependence on the loss. [witness.py](../checks/balanced/witness.py) verifies
the rational mixture, colors, side masses and both log intervals.
The table does not construct a whole-word first kernel and reply
having these conditional histories.

## The remaining interval and triangle

The [stationary comparison](companion.md) extends to

```math
t+u/6\le 3/4,
```

where $`t\ge u`$ are the two largest values of $`(1-15p_{ij})_+`$.
Equivalently, for the two smallest unordered edge masses $`a\le b`$,
require **$`a\ge 1/60`$ and $`6a+b\ge1/6`$**. This follows by
considering $`b\ge1/15`$ and $`b< 1/15`$ separately.
The bound remains strictly greater than $`.000781`$ nats of
deficit per eligible position. This includes every balanced
preparation with only one pair below $`1/15`$ if that pair has
mass at least $`1/60`$. The [information charge](companion.md#changing-the-fresh-channel-at-the-actual-cost)
continues to apply jointly on arbitrary products because the
transition at each position only needs to preserve its own
companion law. All the same physical assumptions and slope
bounds apply.

Use the existing comparisons up to $`t=.70`$. When $`u=0`$, the
[decomposition](pentagons.md#a-geometric-decomposition) leaves
six possible cycles through 01. From $`t=.70`$ to $`.75`$ the
corresponding interval times this cycle hull is contained in
the convex hull of the twelve endpoint laws. For $`u>0`$ and
$`t>.70`$, the condition is $`u\le6(.75-t)`$. The extra region
is in the triangle spanned by $`(.75,0),(.70,0),(.70,.30)`$,
using only the four cycles through both 01 and 34.
Its third vertex is independent of the cycle.

For the single-edge interval use [these prices](../checks/balanced/single.py).
For the two-edge triangle use [this second set](../checks/balanced/double.py).
Number knots in the order $`(.75,0),(.70,0),(.70,.30)`$, omitting
the last knot on the interval. All conventions and units are as
in the [stationary extension](companion.md#keeping-stationarity-through-interpolation).
For the adjustment to the companion transition use the full
stabilizer of 01 on the interval and the group of independent
swaps of 01 and 34 on the triangle. Use one fixed adjustment
throughout each cell, including when the cycles differ.

For each pair of knots from the first two, check all **ordered**
pairs of cycle placements modulo their simultaneous group action.
This handles arbitrary barycentric weights on the individual
endpoint laws. The first cycle is 01234. For the interval the
second representatives are 01234, 01243, 01423 and 01432. For
the triangle they are 01234, 01243, 10234 and 10243. The mixed
coefficient is symmetric in the two complete endpoint laws.
It is formed before any choice of a minimizing redraw, cut or
posterior. Each pair involving the third triangle knot only needs
the base representative. There are 12 interval rows and 15
triangle rows, all using the [same C++ checker](../checks/balanced/stationary.cpp).

Using the [previous volume computation](pentagons.md#how-much-of-the-polytope-this-covers),
the omitted region now has one uniquely largest excess $`t>.7`$.
When that edge is fixed, integrate in $`r=1-t`$. The entire slice
is omitted for $`r< 1/4`$. For $`1/4< r< 3/10`$ the other excess must
exceed $`6r-3/2`$. In the two probability triples of the earlier
calculation this means the maximum coordinate sum exceeds
$`7-3/(2r)`$. The omitted fraction is therefore

```math
\frac{10}{5/2}\left[\int_0^{1/4} r^4\,dr+
 \frac12\int_{1/4}^{3/10}(3/2-5r)^4\,dr\right]
 =.000859375.
```

This covers 99.9140625% of flat volume.

The [final 27 rows](../checks/balanced/span.py) complete this part of the [fixed-design proof](balanced.md). The other argument handles the remaining volume.
