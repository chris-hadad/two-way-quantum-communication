# When the majority is already known at the losses

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

A single bit raises the optimum by exactly **one sixth of an
ebit per success** on this preparation. This comparison lets
the earlier experiment omit the test entirely. The absolute
yield of the later experiment is just 0.7641604… per success.
Changing the preparation can do much better even without the bit.

## Which of the three pairs is mixed?

Take three [one-count flags](ordered-rate.md) per word. In each
position call sites 0 and 1 H, and the remaining three L.
Prepare a uniform superposition on the **108** ordered triples
of pairs with one HH, one HL and one LL. There are six ways
to place those roles, six mixed pairs and three LL pairs.
Use all $`10^3`$ designations of the H sets as public outcomes
on the original input. An individual occupied pair is HH,
HL or LL for respectively 1, 6 or 3 designations. Every
input word thus occurs in 108 outcomes. Use squared entry
$`1/108`$ there and zero elsewhere. Every outcome has
probability $`1/1000`$. Relabel coordinates and keep the roles
coherent.

Bob announces which type has a majority among the three
survivors. This is the type of the mixed survivor and the
**minority** among the losses. It is a fair bit even given
Alice's word. Bob measures just the majority, on all 125
survivor columns. Nobody accesses the environment.

On each pure pair Alice isolates one of its two sites chosen
uniformly, independently across pairs. On the mixed pair
she isolates the site of type **opposite** the announced
majority. Apply the positive square root for the announced
cut tuple, with no record of the mixed position.
On unsupported inputs isolate a uniformly chosen occupied
site in each position. Each column sums to one on every
report, including impossible combinations. For an earlier
choice use H versus L on the mixed pair instead.

| Report and timing | Optimum in bits per triple |
| --- | ---: |
| Earlier cuts, majority required or omitted | $`b+1/2`$ |
| Later cuts, majority | $`b+1`$ |
| Later cuts, equality of the first two types | $`b+1/2+1/6`$ |
| Later cuts, both bits | $`b+1/2+1/6`$ |
| Later cuts, all survivor types | $`b+1/2`$ |

Here $`b=\tfrac12\log_2 6`$. Interchanging the responses
to the two majorities gives just **1/2 bit** per triple.
The [direct calculation](../checks/ordered_tables.py) uses the full site
labels. Conditional on the cuts, report and losses the
winning rows have ranks 2, 3, 6, 8 and 12, all flat.

## The gain

The HH pair has one possible survivor given its loss.
The LL pair has either one or two, equally often for the
specified cuts, earning half a bit. Given the roles and
its loss, the mixed survivor is uniform on the majority type,
earning b on average. These statements hold for both strategies.

What can remain uncertain about the roles? Write D for the
survivor majority type and T for the other type. The unique D
loss locates the DD pair. The two T losses may still leave a
choice between the mixed and TT positions. The earlier rule
identifies the mixed position. With the later rule the mixed
loss is always the isolated site and the TT loss is the isolated
site with probability one half. In that event the two placements
have equal conditional probabilities. Exchanging them preserves
the number and weights of compatible histories at these losses
and cuts. Thus another half bit survives. The full words X, E
identify the roles, so adding their remaining uncertainty to
the entropy at fixed roles counts it once. No one learns the
roles by a separate measurement.

## Why a better cut cannot earn more

Here is a prediction proof for **all** cuts, including
singletons and arbitrarily correlated decisions. Take the
observed losses and cuts. Predict the mixed position among
the two T losses, then the survivors uniformly among choices
at each position compatible with that placement. The expected
negative log probability bounds the entropy. Give all the
mass to a unique feasible placement. With two placements,
assign each a weight and normalize. No prior information
about the occupied pairs goes into the prediction.

At the actual mixed position let h and l be the numbers of
H and L sites on the sides of the occupied H and L respectively.
We can also compute these for each competing placement. In
the following costs the within-role contribution from the two
pure positions is always at most half a bit. Indeed the HH
contribution vanishes, and the pure LL pair crosses a split
of the L sites of sizes 1 and 2, with fair orientations even
given the majority, pairs and cuts.

**Later.** Give each candidate weight equal to the square of
its number k of possible mixed survivors of type D. Here k is
h or l, and $`1\le k\le d=|D|`$. On the pure TT position the two
orientations offer alternative mixed counts u and $`d-u`$.
If a placement is impossible we can only overcharge by allowing
that count. The average log price for the mixed label and its
position, conditional on the actual pairs, bit and cuts, is at most

```math
\tfrac12\log_2\left[
 (k^2+u^2)(k^2+(d-u)^2)/k^2\right].
```

For $`d=2,3`$ the expression in brackets is at most $`2d^2`$.
For clarity the maxima over integer u at each k are
$`5,8`$ for two and $`10,13,18`$ for three. Thus the additional
price over $`\log_2 d`$ is at most half a bit.

**Earlier.** Now both orientations of the mixed pair are
equally likely at the same cut tuple. For a T loss of type H
weight each candidate by l. For a T loss of type L weight
it by l when $`h=1`$ and by 4 when $`h=2`$.
These weights may use the majority even on omission since
the losses determine it.

* If neither type is split by the mixed cut, there is no
  ambiguity. The product of the two mixed counts is six.
* If only H splits, $`(h,l)=(1,3)`$. Only an H loss allows
  a swap. The two possible alternative weights on the TT
  position are 0 and 3 or 1 and 2. The additional mean price
  there is below one bit, enough since the product is three.
* If only L splits, $`h=2`$ and $`l\le2`$. Only an L loss
  allows a swap. The two possible alternative weights are
  0 and 4 or 1 and 2. Their factors against weight 4
  have product at most two. The half bit suffices since
  $`4\sqrt2 < 6`$.
* If both split, $`h=1`$ and $`l=1,2`$. At either orientation
  the alternative factors have product at most
  $`(1+1/l)(1+2/l)`$. Indeed the alternative weights can
  be 1 and 2 or a zero and at most 4, and $`1+4/l`$ also
  meets that bound for these l. The product of the mixed
  counts times this bound is $`(l+1)(l+2)/l=6`$.

Thus the two mixed-label and placement charges sum to at
most $`\log_2 6`$ before averaging. Adding the pure contribution
proves the earlier bound. There are ties. For example one can
choose uniformly among straddling cuts splitting both types at
every position. The independent calculation
uses entropy of the two observed sides, gives another proof of
both optima and analyzes the ties. Its [check](../checks/role_check.py)
classifies all 3,375 cut tuples and evaluates the proposed
optimal posteriors in the equality cases. The prediction
proof above covers all competing posteriors.

## What if Bob says more?

Report whether the first two survivor types match. This says
whether the pure TT position is third. Given the losses, both
placements are fair. The new bit resolves the ambiguity unless
the DD position is third, which happens one third of the time.
It costs $`2/3`$ bits given the losses, with or without the
majority. On the exceptional event the same later upper
price applies. Elsewhere there is no placement entropy.
The majority strategy attains this bound with both bits.
With just equality, Alice can identify the exceptional event
when the third pair is pure and equality is false. There she
knows the majority from the third pair and uses the later rule.
Elsewhere she uses the earlier rule. Reading all the types
always resolves the placement and costs one bit given the losses.
Early type separation attains the remaining upper price even
when either additional reading is compulsory.

These results add on independent triples with the stated
reports even if Alice chooses the entire cut word together.
The marginal on each triple is a legal kernel at that timing,
by integrating out the other independent triples. Conditional
subadditivity gives the upper bound and products attain it.
Reading more labels is a different physical measurement.
Flattening them to a single classical bit afterward cannot
restore the interference within each row.

## Fixed source and a changing source

On the exact 108-word law the [common part](common.md)
of X and E is precisely the majority. There are two connected
components in the bipartite graph, checked on all 864 oriented
inputs. Each side of the graph uses a separate copy of the
word alphabet. The fixed-source theorem therefore gives
$`b+1`$ as the limiting optimum per triple **among all joint
reports** costing vanishing conditional information per triple
given the losses.

Now mix the 108-word law with uniform pairs of weight
$`\epsilon`$ on all 1,000 words. Use the square root of the
mixture in each of the 1,000 preparation columns, without
recording the component. The uniform part contributes
$`\epsilon/1000`$ everywhere. Every positive noise makes the
support graph connected since any two survivor strings have
a common opposite word. The fixed-law zero-cost limit then
permits only the optimum on omission. At positive noise the
majority costs strictly positive information. Guessing from
the losses errs with probability at most $`\epsilon`$, so the
cost is at most $`h_2(\epsilon)`$ for $`\epsilon\le1/2`$.
At one part per million it costs about 0.00000801 bits per
triple and the same later rule earns 2.29248251… bits.

By concavity the later score is at least $`(1-\epsilon)(b+1)`$.
For any early rule, disclosing the mixture label in the proof
bounds the score above by
$`(1-\epsilon)(b+1/2)+6\epsilon+h_2(\epsilon)`$.
Six bits suffice since at most four survivors are possible
per fixed lost site. Thus the advantage per flag stays above
0.16665 for $`0\le\epsilon\le10^{-6}`$ and tends to one sixth
on any such sequence tending to zero. For the matching limit
use continuity on the fixed three-letter group, or apply the
same two mixture bounds with the roles of upper and lower
interchanged. The best compulsory early choice also converges
to the earlier value. The support can therefore be connected
at every finite size without removing the limiting advantage.
This example has substantial dependence **within** each
triple, which matters in the [changing-source test](changing.md).
