# How many answers can help?

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

A detector has 449 possible answers. Can the last one really
help if the other laboratory can redesign the entire experiment
to make do with 448?

**Yes, for a sufficiently weak report on eight saved blocks.**
The gain is tiny. The point of the example is that it compares
with **every** shorter measurement under the same signal bound.
Both the input and the way Alice responds can change.

[Check the numbers](../checks/README.md#how-many-answers)
· [Why 449](simplex.md)
· [What counts as one measurement](one-preparation.md)
· [What to challenge](#where-to-try-to-break-the-result)

## The experiment

In each block Alice sends two excitations across five sites,
keeping an orthogonal label of the occupied pair. A qubit in
its excited state survives amplitude damping with probability
$`v`$. Save a block when Bob counts exactly one survivor.
The normalized state including the inaccessible loss register is

```math
\frac1{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Take n such blocks, also called flags. At each public preparation
Alice can give the word A of unordered pairs **any joint law**
in squared amplitudes by a [permutation filter](counted.md#what-each-lab-can-do).
The survivor X picks one endpoint independently and fairly
at each pair. The loss E is the opposite word.

1. Bob reports once, using a finite list of likelihoods
   $`b_i(x)`$ summing to one on **every** survivor word.
   At eight this includes all 390,625 words, even ones that
   Alice's preparation never uses.
2. Alice sees the answer. From A and i she chooses a cut at
   every position, separating the two occupied sites. She may
   isolate a single site or put two sites against three.
   This can be any stochastic joint reply R. The same reply
   probabilities must serve all $`2^n`$ orientations of A.
3. The instruments use one positive diagonal square root per
   actual outcome. Bob announces the survivor sides. These
   were already determined on each loss component by E and R.
   Alice now knows which endpoints are opposite and announces
   them. Neither laboratory reads the environment.

Given E, i and R, distinct survivors have distinct local labels
at both ends. The conditional probabilities are the squared
Schmidt coefficients. Concentrating the announced pure states
on repetitions gives $`Y=H(X\mid E,i,R)`$ in matching units.
This also bounds subsequent collective distillation. See
[the resource and error account](counted.md#what-repetition-costs).
There is no initial shared entanglement.

If Alice must commit to her cuts before learning i, dropping i
from the entropy gives an upper bound. Each pair then contributes
at most the average log size of its two sides, at most
$`B=\ln(6)/2`$ nats. Bob can attain $`nB`$ by staying silent
with the input uniform on the crossing edges of fixed balanced
cuts. The small gains here all compare with that optimum.

## What does weak mean?

Divide each likelihood by its average over all survivor words,
dropping just the identically zero ones. This gives a profile
for each answer, with mean one. Measure the distance between
two profiles by the root mean square of their difference over
the same words. Call the largest distance the **diameter**.

For example, take two likelihoods $`(1+t g(x))/2`$ and
$`(1-t g(x))/2`$, where g is +1 at one word, −1 at another
and zero elsewhere. Their diameter is $`2t\sqrt{2/5^n}`$.
Splitting either answer into copies in fixed proportions
does not change it. Giving a rare answer its own profile
can change it substantially. The uniform mean in this definition
can differ from the actual probability of the answer.

This definition permits arbitrarily many outcomes. A large change on a few
words may contribute very little to the average. [A different
weak-measurement problem](weak-length.md) limits the largest
deviation at every word. It has a different optimum.

## Three comparisons

* **At fixed length.** Under a diameter bound t approaching
  zero, every increase in the allowed number of answers helps
  through $`1+8\binom n3`$ answers for $`n\ge3`$. The
  [sharp coefficient](simplex.md) stops increasing there.
  There are eight ways to combine two independent contrasts
  on each of three large sides. At eight blocks there are
  56 choices of the triple. The resulting 448 directions
  accommodate 449 equally spaced vertices.
* **With one experiment already chosen.** Compressing its
  answers can lose much more than designing a new short
  experiment. For the 449 equally spaced choices, the best
  two-way grouping keeps only $`2/449`$ of the gain coefficient
  of a newly designed bit. This includes stochastic groupings.
  [See the calculation](shortening.md).
* **When the length can grow.** Even a diameter tending
  exponentially to zero can preserve a positive gain per
  block over silence. [The coding result](report-cost.md)
  determines the exact exponents for an empirical decision
  task. The [two orders of limits](report-limits.md#a-hard-subexponential-cap)
  give different answers. A [finite example](rare-columns.md)
  shows how changing the likelihood on seldom-used words
  makes this possible.

## The three-rail test

Let $`y=Y/(n\ln2)`$ be ebits per saved block. Counting the
two-survivor rank of ten in the five-site parent gives
$`[2v(1-v)y+v^2\log_2 10]/5`$ ebits per channel use.
An [eight-site split](counted.md#two-normalizations) gives
$`v(1-v)^2(\log_2 3+2y)/8`$ for its one-count contribution.
Both need at least $`5\log_2(3)/6`$ ebits per saved block
to match the leading coefficient of
[three rails](https://arxiv.org/html/2410.22295v2#S2.SS2).
Take repetitions at fixed design and survival first and remove
collection and concentration slacks before comparing slopes.

**A bounded diameter cannot accomplish this on long banks.**
From eight blocks on, a tie already needs diameter above
1.13857. It must eventually grow exponentially. The
[two-moment test](rms.md) has no bound on the number of
answers. At shorter lengths a [different proof](noisy-seven.md)
already excludes every finite report. The unrestricted question
at eight and the ordinary two-way channel capacity remain open.

## Where to try to break the result

* The [common price](one-preparation.md#one-price-across-answers)
  must hold at the same pair word for every answer. What would
  change if the experiment allowed a new preparation after i?
* The [sum over boxes](rms.md#one-random-box-with-all-its-loss-rows)
  uses different weights from those of the observed boxes.
  Does any step count Bob's likelihood twice?
* In the [coding argument](report-cost.md#why-the-quantum-yield-survives)
  a randomly selected table is fixed before any measurement.
  Check which indices the labs reveal, and whether the entropy
  calculation conditions on more information than they possess.

These are internal research results. See the
[contribution account](../AI-ASSISTANCE.md#how-many-answers)
and [sources](../REFERENCES.md#likelihoods-and-communication).
