# The four-class boundary for coherent grouping

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

With five classes of survivor cells, even a joint
PPT continuation falls short of three rails. With four, one
grouping up to relabeling passes the threshold under separable
operations (SEP). Whether local operations and classical
communication (LOCC) can do so remains open. The distinction
matters because SEP allows a complete list of product operators
without specifying how the two labs could select them through
local decisions. [Completely PPT-preserving operations](sector.md)
include both models.

## Statement and interpretation

Take two [eight-site blocks with one survivor each](pool.md).
No measurement beyond the survivor counts is prescribed at the
start. Alice applies any quantum instrument and announces an
outcome. Given that outcome, divide each axis of Bob's grid
into parts $`A,B,C`$ of sizes $`3,3,2`$. The nine rectangles
cover his 64 cells. Number them in row order from $`AA=0`$
to $`CC=8`$. Group the rectangles into nonempty classes.

Bob projects onto a class, tells Alice which one and retains
the whole superposition within it. Both partitions and the
grouping can depend on Alice's announcement. The labs begin
without shared entanglement and can then distill jointly over
many pairs. For an upper bound we allow any PPT continuation.

Write $`Y`$ for reliably distilled ebits per original pair.
The ceilings hold uniformly over the choices and can be
averaged when these vary. All logs below use base two.

| Classes | Groupings | Upper bound on $`Y`$ |
| --- | ---: | --- |
| 7 to 9 | 499 | $`2\log(18)/3=2.77995000\ldots`$, attained by LOCC |
| 6 | 2,646 | $`\log(675/2)/3=2.79958123\ldots`$, attained by SEP |
| 5 | 6,951 | $`\log(7.010) < 2.809415`$ |
| 4, excluding the split below | 7,766 | $`\log(7.049) < 2.817419`$ |
| 4, the split and its relabelings | 4 | $`(2\log 3+4\log(5/2))/3=2.81921246\ldots`$, attained by SEP |

A leading gain over three rails requires **strictly more than**
$`16\log(3)/9=2.81771111\ldots`$ per pair. At four classes
the only possibility, up to interchanging the two long parts
on either axis, is

```math
 (0)\quad(12)\quad(36)\quad(4578).
\quad\text{(1)}
```

Each parenthesis lists the individual rectangle indices in
one class. Thus each axis separates one three-site part from
its five-site complement. In the construction attaining the
last row, the three-site part depends on Alice's announcement.

The [first information comparison](classes.md) gives the first
two ceilings. At four and five classes it can exceed the target
for groupings we will exclude. We strengthen it in two steps.
We first use occupation data already determined by the losses
and Bob's report. We then remove some remaining coherences,
charging for the entropy increase. The loss register stays
inaccessible throughout.

## The split that survives

On each axis Alice uses one instrument with an outcome for
every three-site part. For a given part she projects onto
triples with exactly one site in it. Every triple admits
$`3\binom52=30`$ choices of the part. Scaling each projector
by $`1/\sqrt{30}`$ therefore gives a complete instrument.
Alice announces the choice on each axis. Bob's four class
projectors sum to the identity on his entire grid.

Conditionally on the chosen part, the occupied site inside
and the two occupied sites outside range independently and
uniformly. Whichever side contains the survivor, the other
side's occupations factor out with their loss labels. Per axis,
with probability $`1/3`$ Alice and Bob have a maximally
entangled state of rank three. With probability $`2/3`$ they
have the count-one state with two occupations on five sites.
Its purification, with $`i,j`$ in that complement, is

```math
 \frac1{\sqrt{20}}\sum_{i\ne j}
   |\{i,j\}\rangle_A |i\rangle_B |j\rangle_E .
```

The [separable sector protocol](sector.md#a-separable-protocol-with-less-than-one-ebit-of-loss)
loses less than one ebit on the whole product, giving rates
$`\log 3`$ and $`\log(5/2)`$ on the respective factors.
Weighting by the probabilities and using both axes gives
the last row. The upper bound below matches it for arbitrary
Alice instruments, so SEP and PPT have the same optimum here.
For six classes use this split on one axis and the ordinary
balanced partition on the other. The Cartesian products of
the parts give six classes and the rate is

```math
 \frac{\log 3+2\log(5/2)+\log 18}{3}=\frac{\log(675/2)}3 .
```

The [independent local partition](pool.md#threshold-and-matched-strategy)
on the five-site factor earns $`(1+\log 3)/2`$, restoring the
original independent mean. A strategy treating the two kinds
of factors separately would need more than $`5\log 3/6`$ on
the five-site factor to beat three rails. The upper bounds
make no additivity assumption about LOCC.

## A comparison whose data come from the original input

Let $`S=(S_1,S_2)`$ denote the occupied triples and $`X=(i,j)`$
one cell in their product. Each of the 28,224 compatible
histories has amplitude $`1/168`$ and loss label
$`E=S\setminus X`$, removing one site per axis. Complete
operations must also act on the other 172,480 pairs of local
basis labels.

After any Alice report we can keep **orthogonal** Alice
labels with the same column norms for an upper bound. To
recover the actual state, Alice maps these labels to the
normalized original columns with independent random signs
per site multiplied over each occupied word. She uses all
sign choices as outcomes with a common amplitude scale
equal to the inverse square root of their number. Distinct
words give distinct characters, so the effects sum to the
identity. Bob corrects the signs on the survivors after Alice
announces the choice. What remains depends only on the loss
and disappears on tracing it. The signs commute with the
class projectors. This [exact simulation](information.md#coherent-inputs-and-the-first-alice-outcome)
uses Bob's orthogonal input labels. Replacing both labs'
columns by orthogonal ones on a later path can change even
the probabilities, as the [phase experiment](exchange.md)
illustrates.

Thus we may take any prior on $`S`$, with $`X`$ uniform on
its nine hits given $`S`$. Let $`Z`$ be Bob's class. At fixed
class and loss the vector of the two labs has amplitudes
equal to square roots of conditional history weights.
Distinct losses have disjoint joint basis support. Now
pinch Alice's register on any label $`W=W_Z(S)`$, meaning
that we delete coherence between different values of $`W`$.
Within one loss the resulting pieces are orthogonal pure
states with the corresponding weights. Different losses
stay orthogonal. The average entropy increase is therefore
exactly $`H(W\mid E,Z)`$.

An upper bound on distillation, including a PPT continuation,
is

```math
 I(S;X\mid Z,W)+H(W\mid E,Z).
\quad\text{(2)}
```

To see this, repeat the state many times. Pinch first on
the sequence of $`W`$ labels and then on each lab's empirical
types within every fixed pair of flags $`Z,W`$. The first
pinching costs the sum of the stated entropies. For the
second the number of types is polynomial in repetitions
at fixed alphabet, so its entropy cost is at most logarithmic.

Use the [separable comparison for local types](information.md#proof-with-local-types).
Given the flags, compatible weights still factor into a
function of the occupied words and a function of the survivors.
At fixed types all compatible pairs have equal amplitudes.
Average the uniform product of the two type classes over
opposite site phases, as in the [sector comparison](sector.md#the-original-histories-and-the-upper-test).
On compatible inputs this separable reference equals the
conditional state times the fraction of compatible pairs.
Its relative entropy cost is the log of the reciprocal
fraction. This is the mutual information on those types,
since each local type class has a uniform marginal. The
chain rule for types that are local functions bounds the
average by the mutual information given just the flags.

Give each comparison block its true probability. Because the
reference is block diagonal in the pinches, the extra relative
entropy before pinching is exactly the entropy increase.
Divide by the number of repetitions to bound the regularized
relative entropy of entanglement. The [target test](#several-pairs-and-the-test-without-an-actual-first-bit)
then gives (2), also when repeating a finite bank. For a
weaker bound we may condition the entropy term on only the
loss counts within parts. Dropping the term altogether
requires a reason that the chosen label costs nothing.

## Components and the certificate

Write $`u`$ for a pair of occupation count vectors. The
[checker](../checks/groups.py) uses one digit per part.
The nine possibilities on one axis appear in lexicographic order.

```math
 012,\ 021,\ 030,\ 102,\ 111,\ 120,\ 201,\ 210,\ 300.
```

Rectangle $`i`$ has area $`d_i`$ and hit count $`h_i(u)`$,
the product of its two occupation counts. For class $`z`$
put $`g_z(u)=\sum_{i\in z}h_i(u)`$. Form a bipartite graph
for each class. On the left use all count pairs $`u`$,
including those of zero prior weight. On the right use
loss counts $`\ell`$. Join the two when removing a hit in
this class from $`u`$ gives $`\ell`$.

Either endpoint determines the connected component $`w`$
of an edge. Choosing that component as $`W`$ in (2) costs
zero since $`E,Z`$ determine it. The first comparison used
one group of counts per class. Components give finer groups,
which we call strata. We may split them again if we pay
for learning the extra label.

Take any positive integer weights $`r_u`$. Given class
$`z`$ and stratum $`w`$, assign rectangle masses proportional
to

```math
 q_i=\sum_{u\in w}r_u h_i(u),\qquad i\in z,
```

and spread each mass uniformly over the $`d_i`$ cells.
The weights define a predictor independently of the true
prior. A zero mass can occur only on an impossible rectangle
in this stratum. For each $`u`$ use the corresponding stratum
in every visited class and form

```math
 P_u=\prod_{z:g_z(u)>0}
 \left[
   g_z(u)^{-g_z(u)}
   \prod_{\substack{i\in z\\h_i(u)>0}}
     \left(\frac{d_i\sum_{j\in z}q_j}{q_i}\right)^{h_i(u)}
 \right].
\quad\text{(3)}
```

The average of $`(\log P_u)/9`$ under the **actual** prior
bounds the first term in (2). The numerator charges the
cross entropy of the cell prediction. The factors involving
$`g_z`$ subtract the exact entropy of a hit given the word,
class and stratum.

For (1) use a simpler prediction, uniform on each entire
class. Writing $`D_z=\sum_{i\in z}d_i`$, this gives a product
of $`(D_z/g_z)^{g_z}`$ over visited classes. Checking all
81 patterns bounds it by $`75^6/2^{12}`$, with equality when
each triple has one site in the designated three-site part.
Taking the log and dividing by nine proves the last ceiling.

### Why the five-class exception disappears

Consider $`(0)(12)(36)(48)(57)`$ and its three relabelings.
In class $`(12)`$ the first survivor necessarily lies in
$`A`$. The loss counts therefore fix **all** the first-axis
occupation counts. Ignoring this information can hide a
bias on the other axis. The [explicit prior](classes.md#the-bound-and-its-sharpness-as-a-comparison)
shows how the first comparison can exceed the target.

Use the component in every class. For (3) initialize a
nine-by-nine weight array to ones. The rows and columns
use the displayed count order starting at zero. Replace
the central block with indices 3 through 5 by

```math
 \begin{pmatrix}
 1&1722&1\\
 1722&164&3197\\
 1&3197&1
 \end{pmatrix}.
```

All 81 products are below $`7.010^9`$. The other 6,947
groupings pass the bound without the component subdivision.

### When the components themselves are insufficient

Merge $`(12)`$ and $`(36)`$ to get $`(0)(1236)(48)(57)`$.
Now the loss need no longer determine which axis supplied
a survivor in $`A`$. Even the component comparison can
exceed the target. To see this, use count vector $`111`$
on one axis. Choose $`120`$ on the other with probability
$`7/20`$ per ordering of the two axes, or $`102`$ with
probability $`3/20`$ per ordering. Use uniform words within
each of these four patterns. A diagonal Alice filter and
its relabelings realize this prior.

For this example, take the true integer weights $`7,7,3,3`$
and ignore all unused strata. The prediction is exact by
site symmetry inside rectangles. The product of (3) over
the four patterns, raised to their respective weights,
exceeds $`3^{320}`$. Dividing its log by $`9\cdot20`$
gives about 2.81865435 bits for the comparison alone.
The function `component_example()` checks this example.

For a better bound observe that every rectangle in a given
class has the same number of survivor coordinates in $`A`$.
Thus the total $`t`$ of occupations in the two $`A`$ parts
is determined by the losses and the class. We can split
on it at zero cost.

When $`t\ne2`$, bound the rate before projection conditional
on that value of $`t`$. Indeed $`Z`$ is a function of $`X`$,
so $`I(S;X\mid Z,t)\le I(S;X\mid t)`$. Use subadditivity of
the survivor entropy, replace the two axis marginals by
their mean and equalize probabilities within $`A`$ and its
complement. The mean marginal has mass $`t/6`$ on three sites
and $`1-t/6`$ on five. Subtracting $`\log 9`$ for the nine
hits gives the upper bound

```math
 \frac13\log\frac{2^6 3^t5^{6-t}}{t^t(6-t)^{6-t}},
 \qquad 0^0=1.
```

Integer powers show this is below 2.8 for each such $`t`$.

For $`t=2`$ compute $`P_u`$ using components. For a second
bound pinch onto the full occupied count pair **only** in
class $`z_*=(1236)`$. Write $`\widetilde P_u`$ for (3)
on these finer strata. To charge for the pinching let
$`\ell(u,i)`$ be the loss counts after removing a hit in
rectangle $`i`$ from pattern $`u`$. For fixed $`u,\ell`$
the removed pair of parts is unique. Predict $`u`$ given
$`\ell,z_*`$ with weights $`r_u h_i(u)`$ over all ways to
reach those loss counts in this class. Explicitly, put

```math
\begin{aligned}
 M_\ell&=\sum_{u'}\sum_{\substack{j\in z_*,\ h_j(u')>0\\
                 \ell(u',j)=\ell}} r_{u'} h_j(u'),\\
 Q_u&=\widetilde P_u
     \prod_{\substack{i\in z_*\\h_i(u)>0}}
     \left(\frac{M_{\ell(u,i)}}{r_u h_i(u)}\right)^{h_i(u)} .
\end{aligned}
```

After taking the log and dividing by nine, the extra factors
in $`Q_u`$ charge the cross entropy for the second term of
(2). The prediction uses the losses only in the proof.

Start the array at ones again. In rows 0 through 2 and
columns 6 and 7 insert the first matrix below, and insert
its transpose in the opposite corner. In the central
block with indices 3 through 5 use the second matrix.

```math
 \begin{pmatrix}
 2525&2246\\
 2172&7051\\
 1031&643
 \end{pmatrix},
 \qquad
 \begin{pmatrix}
 1&1270000000&1\\
 1270000000&1430000000&3020000000\\
 1&3020000000&39000
 \end{pmatrix}.
```

For **each** of the 21 patterns with $`t=2`$, the integer
check gives

```math
 (P_u^{97}Q_u^3)^5 < 2^{12672}.
```

Take the same weighted average of the two bounds for
every prior. Its cost is below $`12672/(5\cdot900)=2.816`$
bits. The weights 97 and 3 specify a combination of
inequalities in the proof. They require no extra operation.

### How to reproduce the comparison

Run `python3 -B checks/groups.py` from the repository root
with NumPy and one numerical thread. The [program](../checks/groups.py)
starts from all 28,224 histories and checks the reduction
to counts, including removal of each possible hit. To
enumerate partitions it adds the last rectangle to each
existing class in turn or puts it in a new class. It checks
that the orbits under axis exchange and the two long-part
swaps are disjoint and verifies their totals against the
labeled counts.

| Classes | First predictor | Component subdivision | Special calculation | Split attained by SEP |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 6,947 | 0 | 4 | 0 |
| 4 | 7,722 | 40 | 4 | 4 |

Outside the explicit cases, floating-point iterations
increase the weights on patterns with large log products.
Each proposed integer array must pass the inequalities by
exact cross multiplication on every pattern. An unsuccessful
search stops with the partition that failed. The [first
comparison](classes.md#scaling-and-verification) has its own
integer checks for the other class counts.

## Several pairs and the test without an actual first bit

For a finite bank Alice may begin with a joint instrument.
Use the sign simulation with independent signs per signal.
Bob projects each fresh pair in turn, with order, partitions
and groupings chosen from Alice's announcement and earlier
class reports. Then allow any joint PPT continuation.

Given all words and a complete class transcript, the hits are
independently uniform on the selected portions of their grids.
Use the joint tuples of words and losses in (2). Each component
or auxiliary pinching label depends only on the words and
reports. Bound the joint conditional entropies by the cross
entropies of the product of the local predictors, including
the loss-count predictors. Average each charge conditional
on the words and the reports already made. Just before its
projection the fresh grid still has nine equiprobable hits.
This yields the sum of the bounds without independence of
the posterior occupations.

For $`t\ne2`$ one can use the product of the equalized site
predictions **conditioned on the class**. At a fixed word
the mean log charge then decreases from the pre-projection
charge by the relative entropy of the true class distribution
to the predicted one. For the $`t=2`$ calculation take the
97-to-3 mixture independently on each eligible pair in the
proof.

The same bounds can apply without a physical projection.
Fix the whole projection rule before the subsequent actions.
Suppose at every credited refined output and every fixed
original loss, **at most one class transcript contributes a
nonzero vector**. Insert the projections, ignore their flags
and run the proposed local tree. Tracing out distinct losses
then gives exactly the original credited states and their
probabilities, with all interference inside each contributing
class intact. In particular this holds if each credited
terminal Bob map is supported in a single class of a grouping
fixed after Alice's report. The intervening operations may
revisit the signals or change bases. Selecting a different
grouping in hindsight for each eventual branch would break
the argument.

For an average of positive reverse coherent information,
give every credited refinement a public flag and use
[reverse hashing on repeated outcomes](pool.md#threshold-and-matched-strategy)
with arbitrarily small slack. For targets of varying Schmidt
ranks the upper bound charges the sum of branch probability
times target overlap times log rank, less at most one bit
in total. Here is why the overlap enters.

Repeat the entire operation on $`l`$ independent copies and
test the reported maximally entangled targets. Let $`V`$
be the sum of log ranks on passes. On a separable comparison
input, condition on the reported flags. The output state
is PPT, so simultaneous passes on any subset have probability
at most the inverse product of the corresponding ranks.
This follows by partial transposition of the target projectors.
Expand $`2^V`$ as a product with one factor
$`1+(K-1)\mathbf 1_{\mathrm{pass}}`$ for each reported rank
$`K`$. Its expectation under the comparison is at most $`2^l`$.
Data processing to this classical test and the log-sum
inequality bound relative entropy from below by the true
mean of $`V`$ minus $`l`$. Divide by $`l`$ and take the
regularization. A nominal dimension alone gives no credit.

Finally use the [pooling law](pool.md#threshold-and-matched-strategy).
Grow the bank at fixed positive survival, leaving at most
one success unused, before reducing survival. A pair ceiling
$`Y`$ gives a leading coefficient at most $`3Y/16`$ under
this procedure. For achievability under SEP on (1), use the
typical flag frequencies and a fixed output rank slightly
below the typical product of available ranks on the log
scale. Return a product state on shortage. No auxiliary
entanglement is supplied. Processing the other counts
separately adds no linear term. The ceilings leave open
receivers outside the projection and insertion hypotheses.
