# Choosing the next pool by feedback

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

The [single-message result](soft.md) can be used **repeatedly**
on a long stream. It also has a five-site version. The receiver
may process the selected groups in any order, with arbitrary
correlations on Alice's side and feedback when choosing the next
group. The restriction is to finish each group in one receiver
instrument. We also give a necessary amount of further processing
if a group can be revisited without coupling it to other groups.

A [later comparison](length.md) removes the limit of eight
five-site successes in the one-intervention problem.
The [quantum version](rotation.md) also allows changes of
basis. A [three-signal test](triple.md) allows arbitrarily
many returns with its stated terminal condition.

## Five sites and up to eight successes

Take $`2\le t\le8`$ one-survivor blocks at $`(5,2)`$. Under the
single-message hypotheses the mean credited yield in nats is
at most

```math
                  t\,[\ln(5/2)-0.0008]
                    < t\,\frac56\ln3 . \quad\text{(1)}
```

Only the constants and the number of losses per axis change.
Equations (2) through (8) below refer to [the paired proof](soft.md). In (2) replace
$`\ln(64/9)`$ by $`t\ln(5/2)`$, nine by $`2^t`$ in the conditional
uniformity argument, and take the axis with smallest marginal
divergence. Suppose $`\delta< 0.0008t`$. Its marginal divergence
is below $`0.0008`$. The chosen-axis survivor law is $`a_i/2`$.
The binary tests give

```math
     0.36< a_i< 0.44,\quad a_i+a_j< 0.84\ (i\ne j),\qquad
               2^t\max_x p(x)< 0.32 .
```

For the last inequality test the whole cell against $`5^{-t}`$,
separately at each permitted length. One must not use the
one-coordinate marginal instead. With $`\lambda=0.03`$ the price
$`\ell_i=\lambda/a_i`$ still lies between $`1/16`$ and $`3/28`$.
The proof with three substantial sites applies unchanged with
0.32 in place of 0.315. The case $`k=3`$ cannot occur there.

In the other case again let $`b`$ be the total posterior weight
outside the first two sites and $`w=\sqrt{d/2}`$. There is only
one loss on the axis, so use $`\theta=\min(b,1/8)/0.45`$ in (7)
since $`-\ln(0.32)-1+0.32>0.45`$. If $`w\ge0.105`$ then
$`d+\sum r_i\ell_i\ge2w^2+0.03/0.44>0.089`$.
Otherwise $`b\ge0.16-w`$ by the prior bound on the first two
sites and Pinsker. Use the price floor $`0.03/0.44`$ and for
each light site
$`u_i-r_i+\ell_i\ge0.36+0.03/0.36-1/8-w`$.
It follows that

```math
 d+L+\sum_i r_i\ell_i
 \ge 0.068+2(1-0.125/0.45)w^2+(0.16-w)(0.249-w)>0.09.
```

Thus (5) holds even without $`\delta`$ on the left. The average
price now equals $`5\lambda/2=0.075`$, leaving a gap at least
$`0.014>0.0008t`$ in this case. If the initial divergence already
met the cutoff, use (2) alone. This proves (1).
The [checks](../checks/soft.py) verify the constants and the separate
whole-cell screens. At nine successes this last probability
check fails. That leaves the receiver’s performance there open.

## A selection rule which may depend on the whole history

Start with any finite bank of the independent conditional states.
At each step Alice may operate jointly and message at will.
Choose a fresh group using public information, including previous
results. Bob applies one instrument to the group, with refined
effects diagonal on its cell basis, and reports its outcome.
His quantum outputs from this group are set aside. Conditional
isometries retaining the orthogonal labels are allowed.
Use groups of two $`(8,3)`$ successes or two through eight $`(5,2)`$
successes. The choices need not be fixed before Bob's count
outcomes are known. Single unused blocks may be discarded.
Finish with the positive part of reverse coherent information
on the **whole** output of each transcript.

The bound is the sum of the corresponding per-group bounds,
averaged over group selection. In particular the coefficient
cannot beat three rails. For a variable list of groups all statements
apply conditionally on each actual decision to open a group.

To prove this, dephase in the proof as for (2) of the paired
argument. On a refined path write the classical weights as an
arbitrary function of the entire occupation tuple times one
factor on each of Bob's chosen groups. Given the occupations
and that path the losses in different groups are independent,
and each local transition depends only on the local occupations.
Data processing from the occupation law and the product of its
marginals to the loss law and the product of its marginals gives

```math
                H(S)-H(E)\le\sum_G [H(S_G)-H(E_G)] .
```

The positive part is bounded by the sum of the positive parts.
The partition may vary from path to path here.

Now fix a node just before processing $`G`$. Conditional on the
grid tuple in $`G`$ the survivor tuple there is uniform, since
nothing has acted on those Bob labels and all histories with
the same occupations have equal weights there. Its grid prior
includes the effects of every earlier action. All **subsequent**
messages after Bob acts on $`G`$, considered together, depend on
$`S_G`$ and the current message but are independent of $`X_G`$ given
these. To see this, at each full descendant the contribution
of untouched and other previously used labels can be summed out
into a multiplier depending on $`S_G`$ alone. The only surviving
$`X_G`$ multiplier is the one fixed at this step. Summing all
continuations recovers the node's conditioned mass by completeness.
This is exactly the abstract Alice response allowed in the proof
of (2), including the option to discard. Apply (1) above or
[the eight-site bound](soft.md) and average over the nodes.
No simultaneous fixed partition of the raw channel inputs is used.

## What a revisit must change

Allow later diagonal receiver actions **inside** an already
opened group, retaining the same disjoint groups and no cross-group
receiver effects. Consider the event that the group is used
again, decided before the second action there. Up to this decision,
the public information after the first message remains a response
conditionally independent of the group's survivor given its
occupations and that first message. On a revisited branch the
remaining mean local score is at most the remaining classical
mutual information. Indeed, conditioned on the group's complete
local labels, every message elsewhere is an Alice-type update,
and each receiver message on the group is a Bob-type update.
Both can only decrease mutual information on average. The
terminal clipped score is bounded by mutual information since
its signed version subtracts a nonnegative mutual information.

In (2) the leaf penalty on the revisited paths can therefore
be replaced by zero after the response cost $`I(X;J|M)`$.
For a simple quantitative comparison, instead credit zero on
these paths in the one-message theorem and then restore at
most $`\ln 64`$ nats per revisited pair. For homogeneous eight-site
pairs a leading gain over three rails requires the **mean**
revisited fraction to exceed

```math
          \frac{0.009-\ln(64/9)+(16/9)\ln3}{\ln64}>0.00010.
```

This weak necessary condition rules out spending a vanishing
fraction of such revisits. No claim covers arbitrary overlapping
regroupings after a first receiver operation. If a later receiver
action depends on the earlier group's quantum label, it can no
longer be folded into an Alice message. The proof isolates that
specific failure.

The [later proof for repeated local decisions](ordered.md)
allows arbitrarily many returns to these pairs when the
receiver's final effects are flat. A [generalization to unequal
weights](unequal.md#revisits-and-the-rate) now covers all
accumulated diagonal receiver effects in that bank model.
For a particular first
bit, [a different proof](comparison.md) allows arbitrary
diagonal weights and collective actions across pairs.
