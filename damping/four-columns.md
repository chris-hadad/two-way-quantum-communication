# The cost of one answer and the price of a hidden transcript

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

With five flags let Bob's first surviving letter decide whether
to read the others all at once or in pairs. Should he tell Alice
which letter it was? In the [example below](#numerical-controls)
that disclosure costs more than .16 nats. The point of a single
coherent report is that its likelihood can be calculated in stages
even if none of those intermediate results is revealed.

The [four-coordinate proof](four-axis.md) pays
for every subtree. This gives a way to test the entire optimized
response at one posterior, including one that occurs very rarely.
It also charges a report that hides the results of smaller
queries. Work in nats in the [ordered experiment](counted.md).

## One answer fixes a posterior

At four flags fix the announced pair law p, and set
$`\pi_x=2^{-4}\sum_{a\ni x}p_a`$. For a nonnegative likelihood h,
let $`J_p(h)`$ be the maximum, over one complete joint separating
reply, of the mass $`\sum_x\pi_x h(x)`$ times the conditional entropy
given the reply and the true loss. Use zero at a null column. The
function is positively homogeneous. To implement one column,
rescale to $`h\le1`$ and complete the other answer by subtraction.
There is one positive square root per actual output.

Let $`P(p,h)`$ be the four-split price, starting at $`\alpha=p`$ and
$`\beta=h`$. Use the same two orders and thresholds in every split.
Write $`D(p,h)`$ for its bilinear base, meaning the terms with
coefficients $`a,b,c,d`$ only, averaged over the splits. At each
of the eight sets of crossings let $`f`$ be the Alice factor and
$`g_h`$ the Bob factor as in [the definition](four-local.md#a-price-fixed-before-the-messages).
Use Alice's pair weights first and Bob's survivor weights second
in that definition. In this chapter h denotes a whole likelihood.
The thresholds remain 36 and $`11/2`$ and $`L=.00291`$.
Then
```math
 \begin{aligned}
 \Lambda_p(h)&=\tfrac1{16}
   [D(p,h)+(L/8)\sum f_+ g_h],\\
 \chi_p(h)&=(L/128)\sum(-f)_+(g_h)_+,\\
 J_p(h)&\le P(p,h)/16=\Lambda_p(h)-\chi_p(h).
 \end{aligned}
```
Indeed each crossed summand is $`f_+g_h-(-f)_+(g_h)_+`$.
After this particular report Alice splits p and the two
readouts split the local lists. Superadditivity along this
subtree and the terminal table bound prove the inequality,
including at entries present in just one list. All orientations
enter the matched mass with the same factor $`1/16`$.
The linear functional $`\Lambda_p`$ is nonnegative on nonnegative
columns. Its coefficients include values for unused words.

For a posterior $`\sigma`$ supported on $`\{\pi>0\}`$ let
$`h_\sigma(x)=\sigma_x/\pi_x`$ on the support and zero elsewhere.
The optimal conditional yield at this posterior is
$`J_p(h_\sigma)`$. In particular
$`\Lambda_p(h_\sigma)`$ is an explicit affine majorant in the
problem of maximizing the average yield over distributions of
posteriors with a specified mean.
In any maximizing finite decomposition
$`\pi=\sum_s w_s \sigma_s`$ one may keep at most
$`|\mathrm{supp}\,\pi|\le625`$ posteriors. Indeed, normalize
each nonzero column by its actual mass. Conversely take columns
$`w_s h_{\sigma_s}`$ on support, completing unused inputs to sum
to one. Compactness follows from continuity on the fixed finite
supports and compact reply simplexes, coalescing extra cut labels
before measurement. If the posterior vectors are linearly
dependent, vary the weights in the direction of nondecreasing
payoff until at least one vanishes. No bound on the original
alphabet was assumed.

The estimate on the whole envelope is
```math
 \begin{aligned}
 Y&\le 3.66203-\Gamma,\\
 \Gamma&=\frac{L}{128}\sum f_+(-g_1)
      +\Lambda_p(\mathbf{1}_{\{\pi=0\}})
      +\sum_s w_s\chi_p(h_{\sigma_s}).
 \end{aligned}
 \quad\text{(1)}
```
Here $`g_1`$ is evaluated on all 625 words. Its two values are
$`5-2(11/2)=-6`$ and $`125-8(36)=-163`$.
Thus all three deductions are nonnegative. The first uses
one common p for every outcome. The second follows by
$`\sum_s w_s h_{\sigma_s}=\mathbf{1}_{\{\pi>0\}}`$. Zeroing unused words
to obtain this upper bound sends them to a separate null
branch in the accounting. It changes no physical probability
and does not allow omitting the original likelihood completion
when testing its alphabet or its maxima. Equivalently one can
sum $`\Lambda_p(b_s)-\chi_p(b_s)`$ on the original complete
columns. This gives another valid upper bound, no smaller
because the price is superadditive and nonnegative on the
omitted inputs.

A nonzero first deduction occurs whenever, conditional on
a row pair, some triple of names occurs as compatible
endpoints in less than $`1/36`$ of the mass, or, conditional on
a triple of pairs, some name belongs to the last pair with
probability below $`2/11`$. Condition only on positive marginals.
As an example, under uniform p the first two deductions vanish
but the last can be strictly positive. Thus a uniform one-word
prior for the survivors alone does not make the calculation
indifferent to the likelihood.

## Follow the fine transcript on paper

Now allow any length n. Suppose Bob's kernel admits the
following classical factorization. First take the letters
$`X_B`$ on a fixed subset B. Given these letters and each
recorded prefix, choose a group of at most four unused
positions outside B and a finite stochastic query depending
on just these new letters, $`X_B`$ and the prefix. Continue
until all remaining positions have been queried, adding silent
steps as necessary. Let T contain $`X_B`$ and all query answers.
The actual S is a stochastic function of T alone. In particular
queries expressed on overlapping sets are allowed if deleting
B from those sets leaves disjoint groups. Repeated consultations
of B with no new positions can be absorbed into the recorded
prefix probabilities. No lab has to measure T. Use a single
positive root of the resulting total S likelihood.

For $`j=1,2,3,4`$ set
```math
 (U_1,U_2,U_3,U_4)=
 \left(\frac{\ln6}2,\frac{3\ln6+\ln7}4,
       \frac{21969}{8000},3.66203\right).
```
The first three are the [bounds through three flags](three-reports.md#what-a-combined-answer-can-hide).
At each visited node u with new group $`G_u`$ of size four
use $`\Gamma_u`$ from (1) for the conditional pair law of the
group and its actual query. For smaller groups use zero.
With $`Z=(E,S,R)`$ and the whole joint law from the factorization,
```math
 Y\le\sum_u\Pr(u)(U_{|G_u|}-\Gamma_u)+ I(X;T\mid Z).
 \quad\text{(2)}
```
Condition first on T. The letters in B are then fixed.
On that transcript use entropy subadditivity on the groups
and drop the other groups' losses in each term. Average over
paths through each node. Before its query, the prefix uses
only outside positions. The new orientations at a fixed group
pair word are therefore fair and independent of all outside
data. The current likelihood depends only on the group survivors
and the fixed prefix. At fixed group pairs, prefix and answer,
integrating the outside variables gives a legal reply kernel
for the rest of the transcript, S and the actual cuts, since
the group is never queried again. The group law can change
arbitrarily across prefixes. This proves the first term as an
upper bound on $`H(X\mid Z,T)`$. The information term is added
exactly by the chain rule. Conditioning directly on an unobserved
alternative reply would have no such justification.

In particular, disjoint groups of up to **four** with T exposed
cannot reach the target at any length. For a leading tie with B
empty, every such factorization must hide more than
$`.00000274055n+\sum_u\Pr(u)\Gamma_u`$ nats. For nonempty B
the required information increases by $`.9155075|B|`$.
Indeed $`U_j/j\le.9155075<5\ln(3)/6-.00000274055`$.
At varying bank lengths use the corresponding non-strict
lower limit with the exact constant and actual flag weights.
This comparison includes every first alphabet and every p.

Two upper estimates for the information term make (2) usable
without giving out T. By construction $`T`$ is independent of
$`(E,R)`$ given $`(X,S)`$, so
```math
 I(X;T\mid Z)=I(X;T\mid S)-I(E,R;T\mid S)\le I(X;T\mid S).
```
Alternatively write $`T=(X_B,T')`$ and use
$`I(X;T\mid Z)\le |B|\ln4+H(T'\mid X_B,S)`$, since E excludes
one name on each repeated coordinate. Thus even with feedback
on every query, when $`T'`$ is exposed given $`X_B,S`$, a leading
tie needs
```math
  (\ln4-.9155075)|B|
  \ge n(5\ln(3)/6-.9155075)+\sum_u\Pr(u)\Gamma_u .
```
For instance, if the repeated positions form at most .000005
of a growing bank and the rest of the transcript is exposed in
this sense, the strict separation is uniform. For one repeated
position on a short bank the last bound can be loose.

The [four-position example](error-directions.md) explains
why hidden and repeated records must be distinguished. Requiring
a disjoint tree of proper queries to compute the optimal direction
and expose its history costs at least 3/8 bit on that preparation.
A different disjoint tree with twelve answers attains the original
score. Allowing returns gives a four-answer implementation. The
[earlier parity control](three-reports.md#what-a-combined-answer-can-hide)
shows an entire bit lost by disclosing a two-stage transcript.
Neither illustration changes the physical high-loss comparison.

## Numerical controls

From the repository root with assertions enabled run

```sh
python3 -BS checks/column_checks.py
```

The [program](../checks/column_checks.py)
uses rational arithmetic for the posterior calculation, including
the unused inputs and both orders of the price. With a uniform
preparation, silence costs nothing in (1). The sum of the four
letters modulo five costs exactly $`306423/6400000`$, giving
3.61415140625 nats as the ceiling.
With a balanced rectangular preparation, silence also gives zero
deduction. All five names are present with adequate conditional
weight, including the less frequent names.

On the 320-pair correlated test with 368 possible survivor words,
the sharp two-column rule yields a ceiling of 3.249153851 nats,
rounded up. A noisy four-answer checksum there yields
3.238341240. One pair word and an unused answer give 2.651829133.
These are prices for the tested columns, without reoptimizing the
prior or counting a matched cell as an entire transcript.

For the overlapping example on five positions number the pairs
02, 12, 03 and 13 from zero to three in that order. Choose uniformly
among the words whose five indices sum to zero modulo eight.
Use the cut 01 versus 234 at every position. There are 156 pair
words, hence 4,992 equally likely histories with their true losses.
Number positions from zero. If the first survivor x is odd, report
the parity of the sum at positions 1 and 3 plus x, and the parity
of the sum at positions 2 and 4 plus x. For even x, report the
parity of the sum on positions 1 through 4 and a zero. Use one
projection per reported pair of bits. Direct summation gives
.8366497254 nats, against
.6721553391 when also exposing the letter. Their difference agrees
with the .1644943863 conditional information charge. The entropy
checks here use floating point as diagnostics only.
