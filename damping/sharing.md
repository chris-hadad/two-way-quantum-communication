# Four triples sharing six survivors

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

Four triples can share six signals and still earn more than
two disjoint triples at the same individual test strength in the signed family.
The comparison allows each shared signal to be used twice.
At a better strength the older [disjoint example](gain.md)
wins by a factor of about nine in the gain.

Here is the whole experiment, from preparation to physical
rates. The [growing version](growth.md) works on connected
families of unbounded size. [A separate limit](overlap.md)
covers all strengths and all preparations for those sign
measurements. The high-loss optimum remains open.

## Physical order and exact score

Write $`v`$ for survival. The channel has Kraus operators
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice prepares a coherent equal sum over the ten ways to
excite two of five sites, keeping an orthogonal label of the
pair. She sends the sites to Bob.
His counts 0, 1, 2 have probabilities $`(1-v)^2,2v(1-v),v^2`$.
The vacuum gives no credit. Two survivors give rank ten. With one
survivor each orientation has initial amplitude $`\sqrt{v(1-v)/10}`$.
The normalized purification is

```math
20^{-1/2}\sum_{x\ne e}|\{x,e\}\rangle_A|x\rangle_B|e\rangle_E.
```

Only Bob has the survivor label. No one can read $`E`$. Group $`n`$
one-counts in arrival order. We use $`n=6`$ below.

Use positive square roots of all indicated conditional probabilities,
with no phases. To prepare any word distribution $`p`$ at a public
outcome, use all tuples $`g`$ of independent site permutations with
probability $`10^n p(g^{-1}a)/120^n`$ on occupied word $`a`$. Each pair
maps to every other pair 12 times, proving completeness. Report $`g`$
and use the new coordinates. No operation on the environment is
needed to rename a summation index.

In those coordinates, Bob announces $`s`$ with likelihood $`b_s(x)`$
and Alice announces the cut tuple $`r`$ with probability $`q_s(r|a)`$.
On each axis the pair straddles the reported cut. The squared
amplitude for this history is

```math
2^{-n}p(a)b_s(x)q_s(r|a),\quad x\in a,\quad e=a\setminus x .
```

To get any posterior use precisely these factors through the
current report and normalize. The kernels must sum to one even
on unreachable inputs. Cutting a pair does not distinguish the
orientations of that pair. Bob now measures only his survivor
sides. The side string was determined by $`r`$ and $`e`$ on each
pure component. Alice can then compute the opposite endpoints
from her own pairs and the side string. They equal $`e`$. She can
report them without distinguishing the survivors. At fixed $`e,s,r`$
the remaining vectors are pure with distinct Schmidt labels $`x`$
and squared weights given by the normalized row of this table.
Thus the exact mean yield is

```math
Y=H(X|E,S,R).
```

Pure-state concentration attains it on repetitions, and the
[pure decomposition upper bound](information.md) gives the
same limit even for joint PPT distillation. In particular the
side readout makes the reverse hashing score nonnegative and
equal to this entropy in the mean. A discard earns zero. In a
bound we may assign it valid cuts instead.

## Two measurements

On sites 0 through 4 let $`f=(1,-1,0,0,0)`$. Call the first two
marks and the rest neutrals. Use the four triples

```math
ℋ=(123,\ 145,\ 246,\ 356)
```

with axis numbers 1 through 6. Write $`U_j(x)`$ for the product
of $`f`$ on the survivors of triple $`j`$, and $`V_j(a)`$ for the product
of the sums of $`f`$ over the occupied pairs on $`j`$. Put
$`t=1/125000`$, $`c=121/320`$ and $`\mu=64ct`$.

* **One sign.** For $`s=\pm1`$ put $`b=s(-1,1,1,1)`$. The
  likelihood is $`(1+t\sum_j b_j U_j(x))/2`$.
* **Four signs.** The report is the vector $`b\in\{-1,1\}^4`$
  with likelihood $`\prod_j[(1+t b_j U_j(x))/2]`$.

Both operators are diagonal in the original labels. The first
sum has magnitude at most two before multiplication by $`t`$. When
all sites are marked the four terms multiply to minus one, and
an unmarked site kills at least two terms. The second measurement
uses the same survivors in multiple tests, retaining the entire
sign vector. The positive roots commute and their product implements
this measurement. Summing all outcomes gives one in either case.

## The same preparation and reply for both

For each balanced cut with a two-site small side use the uniform
law on its six crossing pairs. Define $`Q`$ by mixing over the three
choices with two small neutrals. This gives $`1/9`$ on each pair
except 01, where it is zero. Define $`D`$ by mixing over the six
choices with a mark and a neutral on the small side. The weights
on pairs with zero, one and two marks are $`1/9,1/12,1/6`$ per pair.
Write $`D^j Q^{\bar j}`$ for $`D`$ on the triple and $`Q`$ on its complement,
with independent choices. Prepare

```math
p=\frac{Q^6+\mu\sum_j D^j Q^{\bar j}}{1+4\mu}.
```

Alice's reply uses the same mixture with the following changes,
keeping the individual cut labels.

1. Multiply the main $`Q^6`$ term by $`1+ct\sum_j b_j V_j(a)`$.
2. For each auxiliary term $`j`$, condition its three $`D`$ choices on
   the product of the small marked signs being $`-b_j`$.
   This is a fair parity before conditioning.

For each word these new masses still sum to $`p`$. To see this,
the signed one-axis average over $`D`$ choices, weighting each by
the sign of its small mark, is $`Q(a)\sum_{i\in a}f(i)/4`$.
This follows on all ten pairs by counting the crossing cuts.
Consequently the conditioning changes the j-th product law
by $`-b_j V_j Q^6/64`$. These changes cancel the main tilt
exactly. All weights are nonnegative. Divide the resulting
masses by $`p`$ to obtain her conditional probabilities. A word
with zero $`p`$ may use any crossing tuple. There are 967,383
positive words. In particular this measurement is complete
on all $`50^6`$ local input pairs including the impossible ones.
The two stages do not postselect an advantageous preparation.

On every nontrivial division of the six axes the two receiver
likelihoods have a nonzero two-by-two minor for the indicated
sign $`(-1,1,1,1)`$. So does Alice's main reply as a function of
the pairs. The [checker](../checks/six.py) uses all-mark inputs and,
for Alice, pairs consisting of that mark and site 3 with the
cut 34. The prior is constant on these words. Both orientations
are legitimate. A change of grouping cannot turn these refined
operators into products. Nor can an incoherent lottery realize
the same operation with the same reported outcome. A single
Kraus operator gives a rank-one positive matrix in the
operator-vector representation, so every finer Kraus vector
would have to be proportional to it. The likelihood alone
would not prove this assertion about an arbitrary instrument.

## Exact comparisons

The baseline is $`3\log_2 6`$ ebits per six. Subtract it in
every row. The displayed changes are rounded.

| Operation | Change in ebits |
| --- | ---: |
| One sign | $`+1.04147390039\cdot 10^{-14}`$ |
| Four signs | $`+1.04147390330\cdot 10^{-14}`$ |
| Fair coin in place of the sign, with the same replies | $`-6.83996\cdot 10^{-12}`$ |
| Reverse the sign in Bob's likelihood only | $`-2.73733\cdot 10^{-11}`$ |
| Commit the preparation's cuts early, with either prescribed measurement | $`-6.84149\cdot 10^{-12}`$ |
| Measure one lottery triple and retain its index, using the one-sign replies | $`-2.05140\cdot 10^{-11}`$ |
| Two disjoint signed triples with individual strengths at most $`t`$ | below $`+8.89\cdot 10^{-15}`$ |
| Two copies of the [stronger disjoint example](gain.md) at its own strength | $`+9.56196\cdot 10^{-14}`$ |

**Earlier choices.** Optimizing over every prior and every early
cut rule with an optional first receiver report gives exactly
the baseline. Ignore the report in the upper entropy estimate.
Orientations are then fair given words and cuts, so the mean
log size per axis is at most $`\log_2(6)/2`$. Independent uniform
balanced crossings attain it. This particular $`p`$ also attains it
by using its mixture of uniform crossings before Bob. A joint
distillation at the end is already included.

For the compulsory one-sign report at this fixed prior, **every**
early rule loses at least $`4.208\cdot10^{-12}`$ bits. On a
balanced box, let $`G=-U_1+U_2+U_3+U_4`$. Its uniform mean
has magnitude at most $`1/4`$ by multilinearity since each
side mean of $`f`$ has magnitude at most $`1/2`$. Predict $`X`$ before
the report by the uniform box and after it by the Bayesian
update with the actual likelihood. The decrease in expected
log cost for a true $`x`$ is the divergence of its binary report
law from the uniform-box report law. In nats this is at least
$`t^2(|G(x)|-1/4)_+^2/2`$ by the binary second derivative bound.
If any cut is unbalanced the fair orientation cost on the
word has already lost at least $`\ln(3/2)/2`$, more than the
entire charge. Average with the full survivor law below.
Together with the table this brackets the optimal early loss
between 4.208 and 6.842 times $`10^{-12}`$ bits. For four signs
keep only the first component for the same upper test. Its
mark product has uniform-box mean of magnitude at most $`1/8`$
on balanced cuts, and absolute value one with probability at
least $`1/27`$ under the prepared survivor law. Thus the optimal
mandatory early loss is between 1.309 and 6.842 times $`10^{-12}`$
bits by the same calculation. No equality to the feasible
early rule is assumed.

**Disjoint tests.** For any one signed triple at strength
$`0\le u\le1/2500`$, the [word price](binary.md#from-zero-through-00004)
also gives an upper gain of $`0.00004812u^2`$ nats.
[Recheck](../checks/disjoint.py) the same rational polynomial weights
and residual at both log endpoints on all eleven balanced
shapes. After the exactly vanishing constant and linear
coefficients, bound $`A+Bu+Cu^2+Du^3`$ by
$`A+r\max(0,B+r\max(0,C+rD))`$, $`r=1/2500`$. The unbalanced
constant gap covers $`8r`$. The [group argument](sums.md#grouping-and-one-limitation)
covers joint priors and joint replies, every division into
triples and public lotteries of such divisions. Matching the
coefficient of each triple does allow twice as many terms
here. It does **not** match the maximum bias, total variation,
information or number of transmitted bits. With freely tuned
strengths the existing disjoint protocol does better.

**A different lottery.** Choose $`j`$ uniformly and measure just
its term at strength $`4t`$, reversing its interpretation when
the coefficient is negative. This has the same coarse sign
likelihood as the one-sign test. Keep the index as a flag and
use the same response ignoring that index. The loss in the
table illustrates the cost of revealing it. Even forgetting
the index after measurement gives a mixture whose rate cannot
exceed the flagged one. A different optimized response to
that stronger individual test is outside this comparison.

## Prior, ranks and reconstruction

The one-axis survivor laws of $`Q`$ and $`D`$ in units of $`1/72`$
are respectively $`(12,12,16,16,16)`$ and $`(15,15,14,14,14)`$.
Use the **same mixture of products** as in $`p`$, replacing $`Q`$
and $`D`$ by these two laws. On all 15,625 strings the resulting
$`H(X)-6`$ is between 7.849705 and 7.849706 bits. This excludes
$`5\log_2 3=7.9248125\ldots`$ at preparation even with collective
PPT continuation. No separate later penalty needs to be
deducted. In either actual measurement the conditional
orientation information in the cuts is at most that of the
report given the word. Comparing with independent fair signs
bounds this in nats by $`4t^2`$ for either protocol, using
$`\ln z\le z-1`$ and the product rule at fixed $`x`$. This is far
below the amount required to win. Indeed for $`0 < u\le1`$,
Gibbs comparison with the fair orientations at each word
gives, in nats,

```math
uY\le I(X;R|A)+n\ln[(2^u+3^u)/2].
```

Tilt by the product of survivor-side sizes to power $`u`$.
The moment under the fair coins is largest for a balanced cut
by concavity, and the mean divergence from the fair law given
the cuts is $`I(X;R|A)`$. The entropy cannot exceed mean log
size. Already $`u=1/2`$ requires more than 0.0046 nats per
success for the three-rail threshold. The report bounds above
use the same nats convention.

### Two calculations of the small difference

Here is how [six.py](../checks/six.py) computes the small differences.
For each fixed cut, work with the twelve actual ordered
crossings per coordinate. Compress identical marks and sides,
keeping their multiplicities. For each actual loss $`e`$ the
number of survivors is $`3^k2^{6-k}`$ when $`k`$ coordinates have a
large survivor side. Each has positive weight. Sum the cell
weights in that row before taking any log. If a loss type
represents several actual losses, divide the counts by that
multiplicity and repeat the resulting row that many times.
The main template uses cut 34, and the first auxiliary uses
04 on 123 and 34 elsewhere.

The four triples can be permuted arbitrarily by permuting
their six pairwise intersections. Swapping marks at one
intersection flips the two incident coefficients. Thus in
the main term only the parity of $`b`$ matters, and in an
auxiliary template, after normalizing its cuts, the first
sign is minus and only the product of the remaining signs
matters. The three axes outside 123 can flip any two of
those three signs. With early choices the first sign is fair
instead. The equal multiplicities are taken **before**
multiplying by the likelihood. The script checks the sign
orbits and both total normalizations. To evaluate each integer
log remove powers of two, then sum 55 odd terms of the
atanh series with argument at most $`1/3`$, rounding down in
units of $`10^{-47}`$. The tail costs less than one unit.
Using opposing endpoints in the signed sum gives intervals
narrower than $`10^{-38}`$ bits. The [second calculation](../checks/second_six.py) starts with
the mark lists for the two survivor sides and counts their
multiplicities for each loss. It verifies all $`4^6`$ word
classes against all sixteen sign choices and separates the
expected log rank from the entropy loss. It sums the odd
series for log ratios at 72 decimal places, checking the
geometric tail for each input. Its intervals give a difference
between the four-sign and one-sign gains of about
$`2.90769\cdot10^{-23}`$ bits. The [growth test](growth.md)
checks what these finite gains can imply at large sizes.

## Physical rates

For $`Y`$ measured in **bits per group** of $`n`$ successes, at fixed $`0 < v < 1`$ pool the
public one-counts and leave fewer than $`n`$ unused. The direct
rate per use is

```math
\frac{2v(1-v)Y/n+v^2\log_2 10}{5}.
```

In the [three-plus-five split](groups.md#the-split-that-survives)
use its 30 choices per original three-excitation word with
squared multiplier $`1/30`$. The one-count yields a qutrit
with probability $`1/3`$, the five-site flag with $`2/3`$.
Keep the qutrit separate. This gives the one-count term
$`3v(1-v)^2[(\log_2 3)/3+2Y/(3n)]/8`$. Discard the higher
counts there. Both slope comparisons require more than
$`5\log_2(3)/6`$ bits per success. Neither pays for another
measurement by using the qutrit for free.

For contrast, [two independent uses of the separable list](triple.md#the-complete-list)
would give $`(3\log_2(15)+20)/4`$ bits per six, above the
threshold since $`15^3 2^{20}>3^{20}`$. The triple uses
shapes of rank 16 with weights $`93,6,5`$ over 104, deleting
one uniform word with probability $`3/8`$. For a shape of
final size $`m`$ the orbit scales its projector by squared factor
8000 times its probability divided by $`m`$ and the group order.
Every exact mismatch pattern of size $`k`$ on six axes then has
total $`20^{6-k}30^k`$, giving completeness by transitivity.
This has no specified local order. A public lottery testing
the two projectors succeeds only with probability $`1/512^2`$.
Indeed each random triple test has
mean rank $`125/8`$ against 8,000 original histories.

Take large independent banks for each fixed group size.
Use a strict frequency slack for the counts and a fixed
target log rank below the average. Schmidt projection onto
types on repeated pure flags gives the entropy asymptotically.
One can instead truncate large Schmidt probabilities and use
[majorization](https://arxiv.org/pdf/quant-ph/9811053#page=1).
For six signals the checker verifies each normalized
probability exceeds $`1/1024`$. Thus with $`10^{32}`$ independent
groups the target floor of $`10^{32}(3\log_2 6+5\cdot10^{-15})`$
Bell pairs has trace norm error below $`4e^{-32}`$ after
collection. Indeed the self-information lies in $`[0,10]`$
bits and the mean exceeds the target per group plus
$`4\cdot10^{-15}`$ even after reserving one extra bit.
Hoeffding bounds the expected weight above the reciprocal
of twice the target rank by $`e^{-32}`$. Abort on flags with
more than half that weight, or on projecting onto an excluded
coefficient. This costs at most twice the expected weight
in total. Otherwise the retained probabilities renormalize
to at most the reciprocal rank. Use a product fallback.
A shortage after $`N`$ channel blocks has its own probability
at most $`\exp(-2N\epsilon^2)`$ at frequency slack $`\epsilon`$,
and costs twice that in trace norm. Compare slopes only after
taking the bank limit at fixed survival and removing slack.
This is a sufficient idealized size, with no assertion of
practical resolution or necessary sample size.
