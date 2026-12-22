# All balanced five-site designs with a cap on each pair

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

Alice prepares two occupied sites among five, assigning
probability $`p_{ij}`$ to each unordered pair. Every site
must occur with probability $`2/5`$ and no pair with
probability above $`2/15`$. Keep the instances where just
one excitation arrives. Bob can send one message about
the **entire word** of survivors. Given that message and
all the pairs, Alice chooses a separating cut in each
position. Both messages can be arbitrarily long, joint
and stochastic. Distillation can be collective.

**No fixed design of this kind beats three rails at
first order in the survival probability.** For every
length, with independent pair draws, the yield per saved
block is less than **1.32080136 ebits**. At least
$`5\log_2(3)/6=1.32080208393\ldots`$ would be needed to
tie. This excludes a very small possible advantage left
open by the simpler ceiling $`\log_2(5/2)`$.

## Two tests for a list of different designs

At each position let $`x\le y`$ be its two smallest pair
probabilities, including zeros and ties. Site names can
vary independently. Either test below suffices on its own.
Apply the same test to the **whole list**.

| Proof | Requirement at each position | Upper bound in ebits per saved block |
| --- | --- | ---: |
| [Change the companion](companion.md) | $`x\ge1/60`$ and $`6x+y\ge1/6`$ | 1.32080136 |
| [Predict on the redraw](light.md) | $`x\le1/60`$ or $`6x+y\le1/6`$ | 1.32080109 |

These regions exhaust the choices at **one** position.
Repeating any one law therefore works. A list crossing
both regions may fail both tests. One cannot simply add
the two bounds when the laboratories can couple the
positions. [An earlier comparison](join.md) illustrates
the issue on a line of inputs. The question here also
differs from the [nonlinear gain](threshold.md), which
allows correlated initial pairs and compares with silence.

Try putting $`1/15`$ on each edge of a five-cycle and
$`2/15`$ everywhere else. Both incident sums and the
cap are correct. All twelve such designs and their
mixtures actually give less than **1.32077394** ebits.
The [cycle calculation](pentagons.md) needs four types
of coefficients. Testing each of the twelve separately
would miss the mixed coefficients.

At the other extreme, remove the edge 01, put $`2/15`$
on each crossing between 01 and 234, and $`1/15`$
on each pair among 234. This is a boundary case of
the second proof. Now increase 01 to .02. Take .02
away from both 02 and 12, add .02 to both 23 and 24,
and take .02 away from 34. The degrees are unchanged.
Here $`y=7/150`$ and $`6x+y=1/6`$, so **both proofs apply**.
A simpler fresh draw fails on a [local model](companion.md#a-local-failure-and-repair)
at this very input. The real experiment redraws the
survivor at the same loss and transcript.

## Where to challenge the argument

* Is the change of companion [fully paid](companion.md#changing-the-fresh-channel-at-the-actual-cost)?
  The actual old loss may help predict the new one.
* Can a joint code over many positions evade the
  [one likelihood across ten edges](light.md#the-fine-likelihood)?
  The proof averages over the later orientations, preserving
  one reply on reversal.
* Can we really mix predictions on the same input?
  [The cost of splitting](split-forecast.md) is what
  makes a five-dimensional ball test sufficient.
* [Run the full calculation](../checks/README.md#balanced-designs).
  The integer checks certify the continuous inequalities.
  The probability argument connecting them to the experiment
  is a mathematical proof open to scrutiny.

## Rates and limits

Use [the original count experiment](counted.md). With
pairs A, survivors X, losses E and reports $`F=(S,R)`$,
the operators have the positive square roots of the
specified probabilities on their diagonals. Bob can
announce the survivor sides without refining a fixed
loss component. Alice can then identify and announce E.
The resulting average Schmidt entropy is $`Y=H(X\mid E,F)`$.
Count all outcomes at their true probabilities. One can
also give both laboratories the loss word as a converse.
A conditional rank counts positive histories and is at most
$`4^n`$. Apply the [overlap and error requirements](counted.md#what-repetition-costs)
when lengths or target ranks grow.

Put $`b=Y/(n\ln 2)`$ in ebits. The two leading slopes in
the [direct and split constructions](counted.md#two-normalizations)
are $`2b/5`$ and $`\log_2(3)/8+b/4`$, respectively. They are
below .52832055 and .52832066, against
$`\log_2(3)/3=.52832083357\ldots`$. The comparison is
uniform in block length and the report alphabets. It
does not settle fixed positive survival, arbitrary input
preparations or general coherent instruments.
