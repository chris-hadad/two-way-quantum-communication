# A sharp test where one exceptional reply matters

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Take three [five-site flags](experiment.md) with the
[dense preparation](#two-preparations). On each, give two
sites a plus sign, two a minus sign and the fifth a zero.
Bob sends a bit. If all three survivors have signs
he sends their product. Otherwise he sends either sign
with equal probability. He uses a **single square root**
for each of the two outcomes. There is no record of
whether his answer was random.

The best reply almost always isolates a pair of equally
signed sites at each position. Yet it **must sometimes
isolate the neutral singleton at all three positions**.
Removing just this one tuple from the 3,375 possible
replies costs more than 0.000062307 ebits per triple.
That is small but much larger than the uncertainty in
the optimization. No mixture using only the other tuples
can match it. The preparation matters. If all pairs had
opposite signs, the neutral singleton would never separate
an occupied pair.

## What the comparison says

These are global optima in ebits per triple for the given
prior and receiver measurement, enclosed within $`10^{-11}`$
before rounding. All joint randomized separating cuts are
allowed unless explicitly restricted.

| Choice | Dense and sparse, respectively |
| --- | --- |
| Best cuts before the required test | 3.6138000473, 3.8134437511 |
| Answer afterward, one tuple forbidden on dense input only | 3.6320705120 |
| Answer afterward, all cuts | 3.6321328190, 3.8143851609 |
| Omit the test | 3.8564258917, 3.8774437511 |

Waiting is worth over 0.01833 bits on the dense input when
the measurement is compulsory. Omission wins by over 0.22429
bits. These values use the entire conditional Schmidt law.
The [optimization proof](unique.md) also certifies the exact
support and uniqueness of the optimal probability kernel on
the supported pair words at each timing. Its finite decimal
tables are feasible witnesses within $`3\cdot10^{-14}`$ bits
of optimality. They need not be exactly optimal themselves.

For independent repetitions of either preparation and the
indicated measurement per triple the optimum adds, even with
a joint response. Integrating out independent triples gives
a legal marginal kernel on one triple at the stipulated
timing, and conditional subadditivity bounds the joint
entropy by the sum of the marginal scores. For a compulsory
earlier choice keep the measurement on every input even
when the cut is known. Apply a restriction on one tuple
separately per triple when using that comparison. This
argument gives the values, without asserting uniqueness
of a kernel across repeated triples.

## Two preparations

Number sites 0 through 4. Use independently prepared
pairs at each position. Here are their probabilities
per **individual edge**. Unlisted edges have zero mass.

* **Dense.** Take $`f=(1,1,-1,-1,0)`$. Each opposite-sign
  edge has probability $`3/20`$. Each edge incident to
  the neutral site has probability $`1/10`$.
* **Sparse.** Take $`f=(1,-1,0,0,0)`$. Each signed-neutral
  edge has probability $`2/15`$ and each neutral-neutral
  edge $`1/15`$. This is the [missing-edge law](missing.md).

Use the [permutation preparation](experiment.md#the-experiment).
The full X and E marginals are both uniform. For
$`s=\pm1`$ write

```math
\begin{aligned}
b_s(x)&=1+s\prod_i f(x_i), \\
d&=s\prod_i\sum_{j\in a_i} f(j).
\end{aligned}
```

The likelihood on survivor word x is $`b_s(x)/2`$. These
are complete columns at all 125 inputs. The three product
values give three distinct likelihood columns. There is
no representation by a stochastic reading of one Boolean
predicate. At fixed A the likelihood of s is $`(8+d)/16`$.
At each s the posterior on the eight possible orientations
is proportional to $`b_s(x)`$ and can include zeros.

## Dense replies

Let k count opposite-sign edges. Basic cuts isolate either
the whole positive pair or the whole negative pair as the
two-site part. On a signed-neutral edge the signed class
is forced within this menu. Each opposite-sign edge gives
two choices. The earlier and omitted strategies use only
basic tuples with equal weights $`2^{-k}`$.

After s, if $`k>0`$, let the product of the three isolated
signs equal s with probability $`p_k`$. Otherwise use the
opposite product. Split uniformly over the $`2^{k-1}`$ choices
in each case. At $`k=0`$, with probability $`u_d`$ isolate the
neutral singleton in all three positions. Use the sole
basic tuple with the remaining probability.

| Parameter | All cuts, then without the tuple |
| --- | --- |
| $`p_1`$ | .13844510902277, .16387569524768 |
| $`p_2`$ | .16455040941798, .19483301054797 |
| $`p_3`$ | .16142021042655, .19083475747046 |
| $`u_{-1}`$ | .02530822671811, 0 |
| $`u_{+1}`$ | .17583706433607, 0 |

A pair of sites with the same nonzero sign never occurs
in this input. On a word outside the support use three
singleton cuts isolating the smaller occupied endpoint
at each position. The rules apply to every s.

What makes the extra tuple useful? For $`s=+1`$ and loss
444 the singleton tuple leaves a flat **rank-32** row
of positive signed triples. Its probability conditional
on the sign is $`u_{+1}/125`$. At loss 044 the same tuple
has eight terms of weight $`u_{+1}/8000`$ and eight of
weight $`u_{-1}/8000`$ before normalizing on the row,
conditional on the sign. At loss 000 it has rank one.
The rank-32 branch alone cannot establish an advantage.
The price test covers the losses on all the other branches.

## Sparse replies

Now k counts signed-neutral pairs. Choose j of these to
use 01 as the small side. In every other position use
an eligible neutral pair as the small side. There are
$`\binom kj 2^{3-j}`$ tuples given j, chosen uniformly.
For each row below the values are probabilities in order
from $`j=0`$, **omitting the final entry**, which is the
remainder. At zero always choose $`j=0`$.

| $`(k,d)`$ | Probabilities before the last |
| --- | --- |
| $`(1,0)`$ | .49157558966302 |
| $`(2,0)`$ | .25163886922078, .52162537072585 |
| $`(3,-1)`$ | .11123533717539, .36994240490830, .34546187294722 |
| $`(3,1)`$ | .13464537633457, .39670655185118, .32627991878060 |

For earlier or omitted use the binomial law with k fair
trials. On a word containing the missing pair use the same
fallback convention. At every actual outcome take the
positive square root of the whole cut probability.
No measurement of k or d is implicit. At the cut tuple
isolating 23 three times, loss 222 and positive report,
the 23 survivors have four different weights. The log
of the rank would overstate the entanglement.

## How sharp is the test?

At a fixed pair word in either supported law the product can have nonzero mean only
at three signed-neutral edges. Its magnitude there is $`1/8`$.
Thus in bits $`I(A;S)=z^3[1-h_2(9/16)]`$, with z equal to
0.8 on the sparse input and 0.4 on the dense one. The
sparse measurement already spends about 0.005786 bits per
triple, enough to exclude three rails. The denser repair
raises the active fraction from $`0.4^3`$ to $`0.8^3`$ and
reduces this cost to about 0.00072324. The first two
[deficit terms](experiment.md#two-comparisons-on-the-same-histories)
leave a ceiling of 1.321687… bits per flag.

On the dense law a neutral loss leaves four equiprobable
sites. At a signed loss the neutral survivor has probability
one quarter and two other survivors have probability
three eighths each. Only three signed losses bias Bob's
report. Its conditional mean then has magnitude $`(3/4)^3`$.
Thus in bits, before the cuts,

```math
\begin{aligned}
 H(X\mid E,S)&=3[0.4+0.8(h_2(1/4)+0.75)]\\
 &\quad-0.512\,h_2(91/128)\\
 & =4.5029038458\ldots .
 \end{aligned}
```

This also leaves room. No edge exceeds 0.15. On any
five-cycle the two neutral edges and one to three opposite
edges give mass between 0.35 and 0.65. The
[frequent-pair](resampling.md#a-frequent-pair) and
[cycle](cycles.md) screens do not resolve this input.

In **every** order, after $`(A,S)`$ and earlier survivors are
given, each of the first two orientations has both
probabilities at least $`1/4`$. Average over the remaining
fair signs, each with mean of magnitude at most one half.
At the last step the two earlier survivors are signed
with probability 0.64. A last opposite-sign pair is then
resolved completely, as is a neutral pair when the report
rules out its signed endpoint, a conditional event of
probability $`1/4`$. The exact mass of a zero orientation
probability averaged over the three positions is
$`0.64(0.6+0.4/4)/3=56/375`$. On the sparse input it is
$`4/375`$. Checking only the one-site marginals can miss
these events.

The [affine mismatch test](syndromes.md#how-much-mismatch-is-allowed)
also leaves the dense case undecided. Use any fixed binary
labels Z and any matrices depending on s. Let r be the
rank on the mixed columns. The divergence K from the
uniform orientation law on the specified syndrome class
is at least $`I(X;S\mid A,Z)`$. Indeed condition further
on all Z in the divergence chain. The remaining reference
is the original fair law given $`(A,Z)`$. The syndrome is
determined by $`(S,Z)`$. Retain the term
$`I(X_1;S\mid A,Z,X_2,X_3)`$. Every binary coloring misses
at least one fifth of the edge mass. When the other two
survivors are signed and the first pair monochromatic,
the information is one bit on opposite signs or
$`h_2(1/4)-1/2`$ bits on a neutral pair. Thus K exceeds
0.03984359 bits and $`𝔼(3-r)\ge0.6`$.
Converting to nats, even the sharper square-root term
alone exceeds 0.199 against the available 0.059. The
remaining syndrome uncertainty is nonnegative. The new
[triangle](triangle.md) and [product](products.md)
tests do exclude a leading win.

## Adverse and changing cases

[Direct enumeration](../checks/sharp_histories.py) checks each timing by
summing the squared amplitudes on the original sites in
both signs, including all nonuniform rows. Swapping only
the sign in the chosen later reply gives 3.55921034
bits per dense triple and 3.81042961 per sparse triple,
below even the respective compulsory earlier optima.
Substituting a fair coin with the same later replies
also loses to omission.

For a full-support control use 99% dense preparation and
1% independent uniform pairs, mixing the **entire triple**
before taking the square root. Retain the same later rule
and fallback. Multiply the signed term of Bob's likelihood
by 0.999. Every survivor column now has both outcomes.
The rate is 3.62289433 bits per triple. The smaller posterior
probability falls below 0.16 on a mass of
$`799/6250+107107/5000000`$ in each order. The two small
probabilities are $`1/2000`$ and $`1/1001`$. The coarse
preparation and first-report deficit is below 0.000649
nats per triple. There are now same-class edges.
The product proof still applies.

Both mixture probabilities may also tend to zero with
the bank size. At fixed triple size the resulting law is
within total variation at most the sum of the two noise
probabilities of the original one, by coupling the coins.
For any kernels on that triple the change in conditional
entropy is at most $`h_2(v)+6v`$ bits at variation v,
by splitting off the common mass and using at most four
possible sites per position at fixed loss. This applies
uniformly to either timing, including optimal choices.
Independent triples retain the comparisons per triple
in the limit. The [rates and rank-weighted error](experiment.md#rates-and-resources)
use the order of limits at fixed survival.
