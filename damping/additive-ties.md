# Which reports can tie silence?

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#short-bank)

The [additive report bound](additive-reports.md) is sharp even
for some informative reports. An answer can be harmless when it
gives information already determined by the loss and the reply.
Here is an exact test that also accounts for the preparation.

A balanced cut separates two of the five names from three.
A tuple r of balanced cuts is **neutral** if every first
likelihood is constant on each of its $`2^n`$ boxes, one side
chosen per coordinate. Write $`U_r`$ for the uniform law on
the $`6^n`$ pair words crossing r.

**For a fixed first table in the additive class and a given
preparation, some legal reply attains $`n\ln(6)/2`$ exactly
when the preparation is a mixture of the laws $`U_r`$ for
neutral tuples.**

One direction works for every first table. For a mixture
$`\pi=\sum_r w_r U_r`$, use reply probabilities
$`w_r U_r(a)/\pi(a)`$ on each occupied word a, independently
of the answer. Complete the rule arbitrarily on unused words.
Given the loss and r, the survivors start uniform on the
opposite box. A constant likelihood there preserves uniformity
whenever that answer occurs. The mean log size is the silent
yield.

The [box estimate](additive-boxes.md) shows that at equality
the survivors are independent given the full loss E and
transcript S,R. From here we need only that independence.
Consequently for **any** finite first table the same bound
and tie criterion apply among replies with product posteriors.
In particular a gain on two blocks requires dependence between
the survivors on at least one positive row given E,S,R.

## What a single block forces

Call an occupied pair an edge. We allow arbitrary extra labels
on the reply in the [one-block argument](gain.md#how-strong-is-the-independent-comparison).
Suppose it attains $`\ln(6)/2`$. For any answer and any reply
given positive probability by its kernel at an occupied edge,
consider both endpoints as possible survivors.

* At a positive endpoint the likelihood on its side must have
  two or three positive entries, all equal. The posterior at
  the opposite loss with this answer and reply is uniform on
  those entries. This follows from equality in the one-side
  estimate and in the entropy prediction.
* At a zero endpoint the entire side must have zero likelihood.
  Otherwise its line sum gives strictly positive cost against
  zero contribution. This test uses the reply kernel even at
  an orientation where the answer cannot occur.

Hence every nonzero column has at least two positive names.
At each occupied edge at least one endpoint must be positive
for that column, since the two sides cover the five names.

**A column supported on two or three names.** Both endpoints
cannot be positive, since their disjoint sides would need at
least four positive names. Every edge therefore crosses the
fixed cut separating the support from its complement.
Dropping the transcript bounds the yield by $`H(X\mid E)`$,
at most the mean log size $`\ln(6)/2`$ for that cut.
A tie forces the uniform law on all six crossings. Indeed for
each occupied loss all opposite names are equiprobable, and
starting with any edge this fills all crossings with equal
weight by varying one endpoint at a time. Dropping the transcript
must also preserve entropy. In particular, given a loss the
answer law is the same at every opposite name, so every column
is constant on each side.

**A column supported on four names.** Its missing name z
cannot occur in any occupied edge. Such an edge would force
the four positives onto the side opposite z, exceeding three.
Suppose there is no column of size two or three. Completeness
provides a column positive at z. It has four or five positive
names and is positive at both endpoints of every occupied edge,
since any hole of a four-name column is absent from all edges.
Whichever side contains z in an active reply, uniformity on
its positive names then requires an edge incident to z. This
is impossible.

**All nonzero columns have full support.** For each such
answer s, every active reply r is balanced and the likelihood
is constant on each side. Look at the weights
$`\pi(a)q_s(r\mid a)`$ before the first likelihood. On each
side that likelihood is a positive constant, so the uniform
posterior for each loss gives equal weights on all opposite
choices. The same endpoint argument fills all six crossings
uniformly. Summing over replies for one s expresses the
preparation as a mixture of uniform crossing laws. If any
column is nonconstant, its two level sets fix a unique cut.
Using that column in the argument forces the preparation to
be uniform on this cut, and any other nonconstant column must
fix the same cut.

Thus every one-block equality law covers all five names.
A nonconstant column fixes both the cut and the law.

## Why different restrictions must agree

For product posteriors,

```math
 Y=\sum_i H(X_i\mid X_{-i},E,S,R).
```

In term i first fix $`X_{-i},E_{-i}`$, equivalently the other
pairs and their orientations. The current pair has its law
conditional on the other pairs, and its orientation is fair.
The first table is the restriction at the specified other
survivors. The full reply is a legal one-block reply with
extra labels. Thus every term is at most $`\ln(6)/2`$.
A tie forces equality for every conditioning of positive
probability. Each conditional edge law given the other edges
therefore covers every name.

Fix any active edge at i. Starting with a positive word
containing it, change each other edge in turn to include
a prescribed survivor there. Conditional coverage keeps each
new word positive. Orient those pairs to make the prescribed
names survive. This reaches **every** other survivor word with
the original edge at i.

If any restriction at i has a nonconstant column, its cut must
therefore separate every active edge at i. Each conditional
edge law there is a mixture of uniform crossing laws, now
supported on just the six crossings of this cut. Distinct
balanced cuts have distinct sets of six crossings. Thus every
conditional law is uniform on the very same six edges, making
this pair independent of all the others. Every other nonconstant
restriction must choose this cut too.

## The coordinates left over

Extract these independent uniform factors at all coordinates
having a nonconstant restriction. By varying one name at a time
we see that the first table is constant on combinations of their
sides and ignores all remaining coordinates.

If any coordinates remain, condition on the extracted pairs,
their orientations and the answer. The remaining prior is
unchanged, and the reply rule does not see the remaining
orientations. By the product posteriors the sum of the remaining
entropy terms is their joint conditional entropy averaged over
this conditioning. The [silent log-size bound](first-tests.md#two-benchmarks)
applies at each conditioning and must be tight at each positive
one.

Thus every active remaining cut is balanced and each positive
loss row is uniform on its whole opposite box. For a fixed
reply take a crossing word of positive weight and orient any
endpoint to survive. Holding the losses fixed, uniformity lets
us change that endpoint to every name on its side with the
same weight. The reply uses the same probabilities in all
orientations, so the argument can now change the other endpoint
as well. Repeating across coordinates fills all crossings
uniformly. Summing reply weights expresses the remaining prior
as a mixture of uniform crossing laws. Combining with the
extracted factors gives exactly the claimed neutral tuples.

Finally, for a fixed finite first table the maximum over priors
and replies exists. Duplicate replies carrying the same cuts
can be merged without decreasing conditional entropy by dropping
their extra labels. The remaining probability tables range over
compact sets and entropy is continuous, including at zeros.
Hence when no neutral tuple exists, the optimized yield in the
additive class is **strictly below** silence.
