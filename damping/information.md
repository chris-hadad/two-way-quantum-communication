# Information left after a message

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

An upper bound on the full continuation can be much simpler than
an optimization over filters. It applies to arbitrary finite
pools of the [count sectors](sector.md). In this note all
entropies use base two. Let $`S,X,E`$ denote the tuples of occupations,
survivors and losses. A diagonal path has conditional probability law

```math
               P(s,x)\ \propto\ u(s)b(x)\mathbf 1_{\{x\subseteq s\}}.
```

The amplitudes are the positive square roots, up to removable
local phases. The environment keeps $`E=S\setminus X`$. The classical
variables below describe squared amplitudes. The protocol need not
read them.

**Bound.** The two-way distillation rate after this path, even with
PPT assistance, is at most

```math
                      \min\{ I(S;X), H(X\mid E)\}. \quad\text{(1)}
```

This is an upper bound on joint processing of repeated states.
The two bounds hold for each normalized branch. In averaging
over public outcomes one can take the smaller bound or a convex
combination separately on each outcome. When $`u`$ and $`b`$ are constant the first term is exactly the
relative entropy rate of [Pirandola, Lemma 5 and Appendix C](https://arxiv.org/html/2611.29650v1#A3).
The [separable construction](sector.md) attains it asymptotically
before filtering. General posterior laws need not admit that
construction.

## Proof with local types

Write $`E_R`$ for relative entropy to the separable states and
$`E_R^\infty`$ for its per-copy regularization. Both upper bounds
in (1) hold for $`E_R^\infty`$. For the second, condition the density
matrix on each environmental record in the proof. The pure state
at fixed $`e`$ has Schmidt probabilities $`P(X|e)`$. Comparing it
with the corresponding diagonal mixture costs $`H(X|e)`$ in relative
entropy. Joint convexity gives the result. These flags are never
supplied to a physical protocol.

For the first, pinch $`l`$ copies locally on the empirical histograms
of the entire letters $`S`$ and $`X`$ on the respective sides. There
are at most $`(l+1)^{|\mathrm{𝒮}|+|\mathrm{𝒳}|}`$ joint outcomes.
An upper bound for the pinched state plus the log of this count
is an upper bound on the original $`E_R`$. Indeed use a pinched
separable comparison. The additional relative entropy is exactly
the entropy increase of pinching, bounded by this logarithm by
writing the pinching as a uniform phase average.

Within newly fixed types with positive mass, every compatible
sequence of pairs has the same amplitude magnitude. Twirl the
uniform product of the two **type classes** by independent opposite
site phases on every copy. As in [the original comparison](sector.md#the-original-histories-and-the-upper-test),
the nonnegative-difference blocks equal the conditional state
times the fraction of compatible pairs. Its relative entropy to
this separable reference equals the log of the product of type
class sizes divided by the compatible count. This is precisely
the classical mutual information of the two sequences given
their local types. The conditional marginals are uniform in
the type classes by permutation transitivity. The log fractions
average to at most $`l I(S;X)`$, since conditioning both sequences
on the two local types decreases mutual information **on average**
by the chain rule. Use identical flag probabilities in the
comparison and divide by $`l`$. Sending $`l`$ to infinity proves (1).
Only a polynomial number of type labels was pinched. Pinching the
individual positions would generally have a linear cost.

For clarity about flags and limits, the regularized upper bound
is subadditive on products by taking tensor products of
comparisons. For a finite publicly flagged mixture its value is
at most the flagged average of the regularized values. To see this,
in $`l`$ copies condition on all flags and collect identical states.
For any $`\epsilon>0`$, by subadditivity one can bound the cost
of $`m`$ copies of each type by $`m(E_R^\infty+\epsilon)`$ plus a
constant for that type, by using blocks of a sufficiently large
fixed size and treating the remainder separately. Divide by $`l`$
before taking $`\epsilon`$ down to zero. This proof works for each
fixed finite bank even when instruments depend on its length.

Finally if a PPT operation on a state gives target overlap $`F`$ at
rank $`K`$, the input has $`E_R^\infty\ge F\log_2 K-1`$.
On $`l`$ replicas test every output, and let $`Z`$ count passes.
For a separable comparator the output is PPT. Its probability of
passing a specified subset of $`j`$ tests is at most $`K^{-j}`$ by the
swap bound on the corresponding marginal. Expanding
$`\prod_i(1+(K-1)\mathbf 1_{\{\mathrm{pass}_i\}})`$ bounds its
mean of $`K^Z`$ by $`2^l`$. Relative entropy data processing and
tilting this comparison law by $`K^Z`$ give at least
$`l(F\log_2 K-1)`$ before the operation. Divide by $`l`$.
This argument does not assume additivity of distillable entanglement.

## Coherent inputs and the first Alice outcome

The bound includes an arbitrary first Alice filter followed by
Bob projecting onto any part of his survivor basis. More generally
Alice may have any column vectors $`\alpha_s`$, with no orthogonality
assumption, so the pure path has amplitudes
$`\sqrt{b(x)}|\alpha_s\rangle|x\rangle|s\setminus x\rangle`$.
The occupation weight is $`u(s)=\|\alpha_s\|^2`$ since $`x,e`$ determine
$`s`$. This output can be obtained deterministically by LOCC from
the orthogonally labeled version with weights $`u,b`$.

Indeed Alice maps $`|s\rangle`$ to
$`\chi_\theta(s)|\alpha_s\rangle/\|\alpha_s\|`$ with a common
amplitude factor equal to the inverse square root of the number
of sign choices. Here $`\chi_\theta(s)`$ multiplies independent
site signs over $`s`$, one sign per site per sector. Use an arbitrary
unit vector on a zero column. Summing the squared effects over
these choices gives the identity by orthogonality of distinct
characters. Alice announces the choice. Bob removes the sign
on $`x`$. The remaining sign depends only on $`e`$ and vanishes
on tracing the environment. Every outcome gives the desired
state exactly. Mixtures and local ancillas are covered by keeping
purifications on Alice's side. This argument also applies to
arbitrary posterior $`u`$ from a prepared input before the channel.
The argument requires orthogonal surviving labels on Bob’s side.

## A cost of the hidden switch

For one survivor from three on eight sites, conditional on $`S`$,
the survivor is uniform on its three sites. A uniform transversal
of parts $`(3,3,2)`$ assigns probability $`1/6`$ to each of the two
sites in its small part and $`1/9`$ to each other site. Suppose that
at an Alice outcome the survivor marginal in every sector is some
mixture of these laws with at most two choices of the small part
per sector. The choices, other partition details and correlations
between sectors can be arbitrary. At least four sites per sector
then have probability $`1/9`$. The other four have total probability
$`5/9`$. By (1), entropy subadditivity and equalizing those four,
the yield **per success**, even with unrestricted continuation, is
at most

```math
           \frac49\log_2 9+\frac59\log_2(36/5)-\log_2 3
                =1.40611355\ldots .
```

This is below $`(8/9)\log_2 3`$. It applies to arbitrarily large
finite pools with the same marginal condition, including the
[coherent switch](pool.md). The bound on the slope is below
0.527293. Merely changing the operations following that first
announcement cannot make this class win. Three disjoint choices
with equal weights already evade this particular marginal test.
A conditional rate bound for each pair is not an assumption that
processing the pairs independently is optimal.
