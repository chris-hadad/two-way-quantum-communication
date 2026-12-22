# Two orders can agree on every mean and still disagree

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

In the [four-answer proof](shared-edges.md) the same projection
is used on every visit to the same set of surviving sites.
How much of that requirement do we need?

Here is a negative test at 21 flags. We can make two relaxed
calculations agree on **all 76 means**, even on means realized
by a mixture of genuine fields, and both calculations still
miss the [leading threshold](competing-answers.md).
Their distributions at a given position disagree. Neither
relaxation gives a physical gain.

## Two orders on 18 and 3

At a fixed word of pairs let the four balanced centers be obtained
by reversing neither, either or both of the two blocks. For
each candidate count its high bits on the 18 ordinary and three
marked positions by $`t,j`$. Its field $`x`$ is the squared
projection of the joint square-root law onto the uniform directions
of the survivors. Fix a word of orientation bits. Before selection
the four sets of counts are

```math
 \{t,18-t\}\times\{j,3-j\},
```

with repetitions counted. Write $`\mu(t,j)`$ for the mean
projection at those counts. This is before applying any
answer likelihood.

Use the [backward relaxation](backward-prices.md) twice. In the
first calculation remove one high bit uniformly from all the
high bits left. In the other hold the three marked bits fixed
and remove ordinary highs only. Each calculation may condition
the next projection on its current value. At a projection x
the weighted sum of the expected positive increases, with weights
equal to the numbers of possible removals of each type, must be
at most $`1-x`$. The calculation also specifies the probability
of voting for each answer conditional on its projection. At the
same word the four unconditional vote probabilities must sum
to one. They can be coupled by choosing one winner and then
using the conditional projection laws given its identity.

Require both calculations to have the same $`\mu`$. Also require
at each count c the following inequality on all the means,
where b runs through the neighboring counts. The multiplicities
for decreasing and increasing t and decreasing and increasing
j are $`t,18-t,j,3-j`$ respectively.

```math
 \sum_b m_{cb}[\mu(b)-\mu(c)]_+\le1-\mu(c).
```

Every real field satisfies it by averaging the pointwise
increase bound and using convexity. There are 258 directed
edges and 788 nonempty subsets of directions. Keeping the
positive parts tests all those subsets at once.

## What the prices show

The deficit for a leading tie is less than the payment the
proof must establish. Here we bound a proposed payment **from
above** to show that it cannot establish that deficit. The
threshold is $`21[\ln(5/2)-(5/6)\ln3]>.016390317665`$ nats.
For each of the two orders, at every positive multiplier
$`\lambda`$, the following are upper bounds on the mean price
of the chosen candidate.

| Common means | Price at most | Smallest slack in the mean tests, at least |
| --- | ---: | ---: |
| [Every first edge](../checks/edge_means.json) | $`.016296162634-.000000099\lambda`$ | .000000049 |
| [Mixture of real fields](../checks/physical_means.json) | $`.016372751211-.000000099\lambda`$ | .1008818 |

Taking the minimum over candidates or clipping it from above
can only decrease the payment. A weighted average of the two
proofs with linear charges that cancel on the common means
also fails. The tests do not require the same selected
submeasure in the two calculations.

A real field obeys a sharper necessary condition. Write
$`h(c)=𝔼[(x-1/2)_+\mid c]`$ before voting. The change of
this function along an edge is at most the positive increase
of x. Hence at $`c=(13,1)`$ the following expression must
be nonpositive.

```math
 \mu(c)-1+13h(12,1)+5h(14,1)+h(13,0)+2h(13,2)-21h(c).
```

For the four calculations in the table it exceeds .21233.
The first row violates a restriction even on the means.
A subcube with a mandatory ordinary highs and b mandatory
ordinary lows gives the following probability of passing at
ordinary count t, or zero if the marked requirements fail.

```math
 u_t=\binom ta\binom{18-t}b
  \bigg/\left[\binom{18}{a+b}\binom{a+b}a\right].
```

Over the 190 choices of a and b, the largest value of
$`2u_{13}-u_{12}-u_{14}`$ is $`5/612`$. At marked count
zero the first row gives more than .035055. This test no
longer separates the second row.

## Making the second set of means physically

Set $`v=.110992550712`$, $`w=.302645351939`$ and
$`\epsilon=10^{-7}`$. The second row has

```math
 \mu(t,j)=(1-\epsilon)
   (1-v-w+vj/3+w\,\mathbf1_{\{j=2\}}/3)+\epsilon/2 .
```

Start with uniform independent endpoint registers. On a
marked low register use $`L=(1,-1)`$ and on a marked high
register use $`T=(1,0,-1)`$. Use the following nonnegative
amplitudes relative to uniform, normalizing in squared norm.
Choose a distinguished marked position i uniformly.

* With weight $`2v`$ take $`1+L_i`$. Half the squared mass
  always passes. The other half passes when i is high.
* With weight $`5w/2`$ take $`1+L_aL_bT_i`$, with a and b
  the other marked positions. The constant component has
  mass $`3/5`$. The other component passes exactly when a
  and b are high and i is low.
* Use the remaining nonnegative weight for the uniform law.

Use this mixture with probability $`1-\epsilon`$. For the
balance take one coordinate with low amplitude supported at
a single name and high amplitude proportional to
$`(1,2-\sqrt3,0)`$. Both its projections are $`1/2`$ and
all other registers are uniform.

Fix one pair word $`A_0`$ and the uniform preparation on all
pair words. For each answer separately, choose balanced cuts
crossing it with the prescribed center. Order names to put
$`A_0`$ at a maximum of every component law $`Q_l`$ in
this mixture, whose weights are $`\rho_l`$. At a pair word
A prescribe the reply probability

```math
 q_s(l\mid A)=\rho_l Q_l(A)/Q_l(A_0),
```

using zero on noncrossing inputs. These probabilities sum to at
most one everywhere and to one at the fixed word. Complete the
rest at each pair word with a separate legal separating reply.
Different labels may specify identical cuts. By uniformity the
conditional pair laws of the distinguished replies are exactly
the proposed laws. Constant first likelihoods of one quarter
suffice. This realizes the means at a common pair word. At
$`(13,3)`$ the two relaxed vote probabilities differ by more
than .479293. At $`(13,0)`$ their second moments differ by
more than .104164.

## Reproducing both examples

Run `python3 -IBS checks/shared_means.py`. The [checker](../checks/shared_means.py)
reads two JSON arrays. Each starts with the grid denominator G,
then in the second file the numerators of v and w in trillionths,
then two records for the full and held orders. Each record has
root distributions, transition rows and local price tests.

A root starts with j and has t equal to 18. A row gives
$`t,j,i`$, the numerator of the vote probability, then one
distribution per active removal type, ordinary first. The
projection is $`i/G`$. Sparse lists give alternating knot and
probability numerators with denominator $`10^{14}`$, also
used for votes. Assign unused probability to knot 1. Missing
rows do not vote and move to knot 1. The ordinary and marked
parent weights at a nonroot child of the full walk are
$`(18-t)/(21-t-j)`$ and $`(3-j)/(21-t-j)`$. The held walk
has only ordinary parents. The full walk blends incoming
distributions to form the child law. A physical field needs
the actual child law on **each** incident edge.

For either record let b be the mean field of that main walk.
Use the displayed means above for the second file and set
the first file's target to $`(1-\epsilon)b+\epsilon/2`$
using its full walk. Replace a whole walk with probability
$`\epsilon`$ by the deterministic profile
$`[\mu-(1-\epsilon)b]/\epsilon`$ computed for that walk.
It lies between .49 and .51. Even 21 increases therefore
cost at most .42. At a word let S be the sum of the four
main vote probabilities. It differs from one by less than
$`10^{-12}`$. Each replacement votes conditionally with
probability $`[1-(1-\epsilon)S]/(4\epsilon)`$. The resulting
probabilities sum to one exactly.

At rank $`k=t+j`$ use $`B=3^k2^{21-k}`$ and $`D=(5/2)^{21}`$.
A local price record gives k, i, M. For $`p=M/B\le x=i/G`$
take independent losses and survivor square-root densities

```math
 y_+=\sqrt x+\sqrt{(1-x)(1-p)/p},\qquad
 y_-=\sqrt x-\sqrt{(1-x)p/(1-p)}
```

on fractions p and $`1-p`$, with the uniform law when p is
one. These have second moment one and squared mean x. Retaining
only the larger level in the affinity formula bounds the price
above by $`\ln(D/M)+\lambda[B/(D y_+^2)-1]`$. Use $`M=1`$
on unused and replacement states. The replacement contribution
has slope at most −.99 per unit of its vote mass.

Weight the votes by $`4\binom{18}t\binom3j/2^{21}`$.
Square roots and logarithms use outward integer bounds in units
of $`10^{-17}`$, using range reduction and the odd logarithm
series through degree 49 with a geometric tail. This verifies
the price directions in the table. The independent price of a
single box makes no assertion about realizing all of these laws
by one preparation.
