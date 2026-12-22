# A useful bit already known at the losses

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Can Bob help Alice choose the cuts without reducing the
entropy of the survivors given the losses? **Yes.** The
answer can be worth more than a tenth of an ebit per flag
against the best earlier choice on the same preparation.
This advantage persists even if the earlier protocol can
omit Bob's test.

There is a substantial price in the initial preparation.
The best separate crossing procedure free to choose its
own inputs earns 1.29248125… ebits per flag. The present
protocol earns 0.69601439…. Its significance is the
difference between choices at a fixed input, and the
ability to solve both optimizations at growing length.
It does not improve the strongest absolute rate.

## The experiment

Use bits. Take **two** [one-count flags](resampling.md#the-law-and-the-identity)
per word. In each position distinguish two sites H and
call the remaining three L. Pick the pair word by a single
coherent filter with these masses.

| Pairs in order | Mass | Distribution within the class |
| --- | ---: | --- |
| HH, LL | $`a=7/20`$ | Uniform over three |
| LL, HH | $`a=7/20`$ | Uniform over three |
| HL, HL | $`m=3/10`$ | Uniform over 36 |

Call the first two classes pure in type and the third
mixed. Nobody reads the class. For every designation of the
two H sets, use the square root of this law on the original
pair labels. Each fixed word occurs in the three classes
for 3, 3 and 36 designations respectively. The squared
entries sum to one. The 100 announcements are equiprobable
and all give the stated input after relabeling.

Bob sends one bit. Are the two survivor types different?
There are always exactly two H endpoints among all four
endpoints, so **the bit is a function of the two losses**.
The yes probability is $`17/20`$, comprising both pure classes
and half the mixed mass. This does not give Alice access to
either loss.

Call a cut with small side consisting of one H and one L a
G cut. Use only separating cuts. On pure words Alice uses
independent uniform G cuts. On a mixed word she responds as
follows.

* At no, use H versus L at both positions.
* At yes, independently at each position put the H endpoint
  on the small side with probability $`3/5`$ and the L endpoint
  there otherwise. Choose uniformly among the G cuts doing
  so. There are two when H is small and one when L is small.

Use the reply on all words where specified, including
unreachable report combinations. On all other pair words
use independent uniform separating G cuts. Apply one positive
diagonal root per actual outcome, with no record of the
individual survivor types. For fixed losses, these types
can still differ between terms of the same pure state.

## Both optima

| Timing at this preparation | Ebits per two flags, rounded |
| --- | ---: |
| Optimal early cuts, Bob's test optional or required | 1.191199728823 |
| Proposed reply | 1.392028796184 |
| Best reply after the bit | 1.392045344760 |
| Proposed rule with yes and no interchanged | 0.827744375108 |
| Read both survivor types, then use the proposed reply | 0.827744375108 |

The gain of the simple rule per flag lies between
0.1004145336807 and 0.1004145336808. For the last row
the fine result is physically read. At fixed losses,
different type patterns have orthogonal local supports, so
discarding this fine flag after the measurement cannot
restore the original coherence. The flag can also be
kept for the displayed achievable score.

Here is the proof of global optimality in the two menus.
The earlier choice may depend on the entire pair word.
At either timing allow all 225 pairs of cuts, all stochastic
splittings and subsequent collective distillation. Use
the entropy at the actual loss and transcript. With early
cuts the bit costs nothing and cannot improve the score,
since the losses already determine it.

### Pricing a cut

In a loss row there are at most two competing branches.
A pure word can only overlap a mixed word. On a pure
word the HH coordinate has a unique survivor given loss
and cut. At the LL coordinate one L is separated from
the other two. Thus the average log size on the pure
word is $`1/2`$ bit, with two choices just when the isolated
L is lost. Orientations at a pure word are fair even after
the bit.

For a mixed word at fixed cuts let $`h_i,l_i`$ be the
numbers of H and L sites on the respective sides of the
occupied H and L. Put $`D=h_1 l_1 h_2 l_2`$. The within-class
mean log size is $`(\log_2 D)/2`$ both before the bit and
conditional on either bit. Each orientation at each
position is still fair. At no there is no overlap and
the maximum $`\log_2 6`$ is attained by H versus L.

For an upper bound, predict the survivors given losses,
cuts and any public bit. Each row with two possible classes
gets a probability p for mixed and $`1-p`$ for pure. Within
a class predict uniformly over its possible survivors.
If only one class is possible give it all the mass. The
expected negative log prediction probability bounds the
entropy. We can choose p by the cuts and the losses, since
these specify which types would be on which sides in
the mixed alternative.

First take two G cuts. Mark each position 1 if the mixed
H endpoint sits on the small side and 0 otherwise.
For a mark pair $`i,j`$, $`D=2^{i+j}`$. In a row with
competing classes use

```math
p_{ij}=
 \begin{cases}
 D/36 & \text{early},\\
 \sqrt D/(2b) & \text{at yes},
 \end{cases}
```

where $`b\ge 13/4`$ will be chosen below. At a mixed input
two out of four orientations have competition, exactly the
two at yes. Thus the mixed upper prices including the
class prediction are $`\log_2 6`$ early and $`\log_2(2b)`$
at yes. For any fixed pure word and these cuts the four
loss orientations encounter the four mark pairs once
each. Its upper price is

```math
U(p)=\tfrac12-\tfrac14\sum_{i,j}\log_2(1-p_{ij}).
```

For other cut pairs either there is no possible pure word
or only one of the two pure classes is possible. Indeed
to admit both, each cut must split H and L separately.
In a competing row use $`p=(D/36)^2`$ early or $`p=D/(4b^2)`$
at yes. At most one orientation in four can compete on
a mixed word, or one of the two at yes. This gives the
same mixed upper prices.

For clarity, if a pure class is possible, let d count the
non-G cuts. When $`d=1`$ we have $`D\le8`$ on competing rows,
and when $`d=2`$ we have $`D\le12`$. A G cut contributes
at most 2, a non-G cut splitting H at most 3, and a
non-G cut splitting L at most 4. A pure word can compete
on only a fraction $`2^{-d}`$ of its loss orientations.
At each non-G cut the lost site must be on the side
lacking the other type. These statements are also
[checked over all 225 pairs](../checks/second_reply.py).

With $`d=1`$, the chosen p is at most $`2/36`$ early and
$`\sqrt2/(2b)`$ at yes. The two middle terms of the pure
price suffice. With $`d=2`$, it is at most $`4/36`$ early
and $`1/b`$ at yes, so the largest term suffices. No
assumption of symmetry of the competitor was needed.
For an input or a row where the putative competitor is
absent the same bound only becomes easier.

### When the prices are achieved

Keep the uniform G choices on pure words. For the mixed
class use G cuts with the specified probabilities of
each mark pair, then uniform choices subject to the marks.
Assign any remaining probability to H versus L at both
positions.

Early, use probabilities

```math
\frac{a}{m}\frac{p_{ij}}{1-p_{ij}} .
```

They sum to less than one. At yes use this same expression
with the second set of prices and choose b so it sums
to one. At $`b=13/4`$ the sum exceeds one. It decreases
continuously to zero, giving a unique solution.
At no use the fixed cuts.

For any mark pair, independent label permutations within
H and within L spread its mass uniformly over the 36 pairs
of G cuts. This also holds for each pure class. At a fixed
competing loss type and two fixed G cuts, there is one
corresponding orientation of a mixed mark pair and one of
the competing pure class. Both have the same factor $`1/4`$
in the **unconditional** mass, as pure words always give
yes. Within each type the actual losses are uniform on the
same choices, and conditional on them the corresponding
survivors are uniform within class. This follows also by
permuting the two L labels outside each small side. Hence
the prediction probabilities above are exact. H versus L
achieves the full mixed price when used early or at no.
The optima in bits per two flags are consequently

```math
\begin{aligned}
 Y_0&=2a U(p^{\rm early})+m\log_2 6,\\
 Y_1&=2a U(p^{\rm yes})+\tfrac m2\log_2(12b).
 \end{aligned}
```

The [direct check](../checks/free_reply.py) uses rational feasible marks
and a separate upper price at yes, tight to less than
$`10^{-19}`$ bits per flag. The exact optimizer at yes
has correlated marks. Implementing the much simpler
independent marks costs under 0.00001655 bits per word.

## Many groups and a stronger comparison

For independent repetitions, even an arbitrary joint
early choice has legal one-word marginals. The same holds
after the specified bit string, since the other words
are independent before the cuts. Conditional subadditivity
bounds the whole entropy by the sum of the corresponding
one-word scores. Independent choices attain the sum. This
also covers additional refinements in the early public
record by dropping them for the upper bound.

In fact $`Y_1`$ is the limiting optimum among **all** joint
first reports with $`I(X^N;S\mid E^N)=o(N)`$ on N copies of
this two-flag law. In the [component theorem](common.md)
the shared component label is the count of H survivors.
The graph on one H survivor is connected across the
two copies of the alphabet. Mixed edges connect each
ordering of the two types to the opposite ordering
completely, and pure edges join those parts. Counts zero
and two give separate complete bipartite components. Knowing
which of these last two occurred cannot improve the no
branch. H versus L already attains the log size for each
of the two counts individually. This proves the stronger
claim. The [full-support perturbation](common.md#why-the-law-must-be-fixed)
shows why fixing the source in this assertion matters.
