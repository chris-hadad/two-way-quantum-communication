# A test at any point in the conversation

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

The [projective measurement theorem](first.md) starts before Bob
gets information from Alice. What can we still test if either lab
can speak first and both can return to the same systems? We can
check a proposed protocol at any stopping rule. To beat three
rails, it must leave enough room at **every** such rule.

Use nats and the [true state and separable comparison](first.md#the-two-states-on-the-actual-pair)
$`\rho,\sigma`$ on a pair of one-survivor blocks. Their relative
entropy is $`\ln R`$ with $`R=64/9`$. Start with $`m`$ independent
pairs and any finite sequence of local operations and classical
messages. The parties may couple their copies. There is no
access to the losses. Choose one node on each complete history
using only the reports available by that node. No conditional
product structure at the chosen nodes is needed. This differs
from [stopping a product bank](strong.md#variable-lengths) in
the exponential estimate.

## How much could the continuation earn?

Apply the same prefix maps to $`\rho^{\otimes m}`$ and
$`\sigma^{\otimes m}`$. At the stopped nodes $`t`$ write $`p_t,q_t`$
for their probabilities and $`\rho_t,\sigma_t`$ for their
normalized residual states. Omit terms with $`p_t=0`$ from
weighted sums but keep the branches in both instruments.
Domination ensures $`q_t>0`$ and finite divergence on true
support. Define

```math
\begin{aligned}
 J_t &= D(\rho_t\Vert\sigma_t),\\
 M_t &= \max\{D(\rho_{t,A}\Vert\sigma_{t,A}),
              D(\rho_{t,B}\Vert\sigma_{t,B})\},\\
 \Delta &=m\ln R-D(p\Vert q)-\sum_t p_t J_t .
 \end{aligned}
```

Here $`\Delta\ge0`$ is the loss in data processing through
the stopped channel including its reports. An upper bound
on the distillable nats per bank, even with joint completely
PPT-preserving processing across repetitions, is

```math
\sum_t p_t(J_t-M_t)
 =m\ln R-\Delta-D(p\Vert q)-\sum_t p_t M_t .
\quad\text{(1)}
```

Indeed $`\sigma_t`$ stays separable under the local prefix.
Use [marginal subtraction](first.md#a-local-marginal-can-be-subtracted)
on each branch, choosing there which marginal to subtract.
The [rate argument for public flags](first.md#why-this-bounds-a-rate)
bounds the regularized cost by the resulting weighted sum.
The mean positive reverse coherent information after further
local processing is achievable on repetitions by hashing and
discarding negative outcomes. Thus (1) bounds this finite
mean too. For variable target ranks on a single bank the
same rate argument bounds $`𝔼[F\ln K]`$ by (1) plus
$`\ln2`$, with $`F`$ the overlap and $`K`$ the target rank.
This includes the actual probability of every branch.

For the mean positive score to exceed the
[three-rail benchmark](pool.md#threshold-and-matched-strategy)
we must therefore have

```math
\Delta+D(p\Vert q)+\sum_t p_t M_t
 < m\left(\ln(64/9)-\frac{16}9\ln3\right)
 < 0.008570 m .
\quad\text{(2)}
```

A reliable rate exceeding that benchmark by a fixed margin
requires the same inequality for sufficiently large banks.
The test retains full density matrices, including all phases.
For a quick lower bound on $`M_t`$, take the larger of the two
marginal trace distances, using half the trace norm. Twice
its square suffices by Pinsker's inequality. Use the true
branch probabilities when adding these estimates.

## Which losses can be added?

At a node $`t`$ with children $`j`$, the difference
$`J_t-\sum_j p_{j\mid t}J_j`$ splits into the nonnegative
one-step data-processing loss and the classical divergence
of the two conditional flag laws. Summing these differences
with node probabilities telescopes. We can thus accumulate
the first two costs in (2) across successive splits.

The two marginal divergences in $`M_t`$ cannot in general be
added. Nor can one charge the same persistent difference at
every time step. Inserting deterministic identity reports
would then increase the charge without changing the available
resource. Instead minimize (1) over stopping rules by working
backward. Use $`J_t-M_t`$ at a leaf. At each earlier node take
the lesser of $`J_t-M_t`$ and the weighted sum of the child
bounds using the true conditional probabilities.

## Two different reports from Alice

Consider two alternative initial instruments on each axis.
In the [balanced partition](pool.md#threshold-and-matched-strategy)
Alice reports parts of sizes $`3,3,2`$ with one occupation in each.
In the [other split](groups.md#the-split-that-survives) she
reports parts of sizes three and five, with one occupation
in the first and two in the second. Each instrument includes
every permuted choice of its parts, with a common squared
scale given by the reciprocal of the number of choices
compatible with a fixed triple. That number is constant by
symmetry, so each instrument is complete.

Both filters are diagonal in Alice's word labels. The true
and comparison flag laws agree because their Alice marginals
agree. The filters preserve the orthogonality of physical
and impossible inputs, so the joint divergence on every flag
is still $`\ln R`$ and $`\Delta=0`$. Alice's marginal divergence
is zero. In the comparison Bob remains uniform, since the
word filter is diagonal and the phase average removes every
off-diagonal survivor entry at a fixed word. In the true state,
a part with $`j`$ occupied sites and size $`d`$ receives probability
$`j/3`$, distributed uniformly inside the part. Thus its
contribution to Bob's divergence on one axis is
$`(j/3)\ln(8j/(3d))`$. Add the two axes to obtain the table.

| Initial information | Allowance from (1) in nats per pair | Cost in nats per pair |
| --- | ---: | ---: |
| None | $`\ln(64/9)`$ | 0 |
| One per part of sizes $`3,3,2`$ | $`2\ln(18)/3`$ | 0.03474400 |
| One in three, two in five | $`(2\ln3+4\ln(5/2))/3`$ | 0.00752934 |

The balanced partition already spends too much before Bob
acts. The split into three and five leaves just
$`0.001040655\ldots`$ nats per pair above the benchmark.
Both allowances are attainable under separable operations.
The balanced one is attainable by ordinary local decisions.
For the other split Bob can project onto the four products
of the reported parts and still attain the larger allowance
with [separable continuation](groups.md#the-split-that-survives).
Applying the fresh-pair theorem after this Alice report
would therefore give a false conclusion.

A complete list of product Kraus operators without a local
order has a root and leaves but no specified intermediate
reports on which to apply (2). The test does not decide
whether such a list can be implemented by local decisions.
