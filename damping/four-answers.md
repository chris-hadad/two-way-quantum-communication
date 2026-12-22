# Four answers, four blocks and two different limits

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

Suppose the receiver can send twice as many different answers as a
bit allows. What should he say? On one input, he should **locate an
error without giving away the value of the symbol**. That report gains
exactly one eighth of an ebit over the best three answers. Replace it
by a test of each symbol and the gain can disappear.

Now allow a new input and as many different answers as we like.
Can the same four saved blocks match the leading high-loss rate of
three rails? **No.** The order of the measurements matters. A list of
product operations can reach the target and even exceed it, while
the two ordered measurements fall short. The upper bound on the
ordered yield misses the target by just over .00001096 nats.

[Try the example](error-directions.md) · [Examine the price](four-axis.md) · [Read the record](../paper/record.md) · [Run the checks](../checks/README.md#the-preprint-and-its-companion-results)

## Count everything the two laboratories learn

One [saved flag](counted.md) is a five-site block where exactly one
of two excitations made it to Bob. Alice keeps a coherent label of
the occupied pair. Work at a fixed announced preparation of n flags.
It gives an arbitrary joint law $`p`$ on words A of unordered pairs.
Given A, orient each pair independently with a fair coin to obtain
the surviving word X and the lost word E. These are probability
coordinates of the state. Neither lab gets a copy of E.

1. Bob reports S with likelihoods $`b_s(x)`$ on X. They add to one
   at **every** word. In a four-answer protocol S takes at most
   four values, regardless of the number of flags.
2. Alice gives one joint reply R with conditional probabilities
   $`q_s(r\mid a)`$. Her cuts separate the two occupied sites at each
   position. The two side sizes may be 1 and 4 or 2 and 3. At fixed
   pair word and report she uses the same law on all orientations.
   Complete even the unused columns.
3. Use one positive square root per announced outcome, preserving
   coherence inside it. Each lab may continue with collective
   distillation of the resulting states.

The exact yield in nats per collection on repetition is

```math
 Y=H(X\mid E,S,R).
```

Bob can name the side on which each survivor sits. At a fixed loss
the cuts already determine these sides. Alice can then read only
the opposite sites. Each resulting pure state has the conditional
Schmidt probabilities in Y. The same ensemble gives the separable
comparison bounding collective continuation. See Proposition 1 of
the [record](../paper/record.pdf). Reading a finer answer and
discarding its record can change the state.

With $`y=Y/(n\ln 2)`$ in ebits per flag, the [two channel
constructions](counted.md#two-normalizations) have slopes $`2y/5`$
and $`(\log_2 3)/8+y/4`$. Matching $`(\log_2 3)/3`$ in either
requires at least $`(5/6)\log_2 3`$ ebits per flag. Equivalently,

```math
 \Delta=n\ln(5/2)-Y,\qquad
 \frac{\Delta}{n}\le\ln(5/2)-\frac56\ln3
 =.000780491317\ldots .
```

For every entry in the [alphabet and J table](#which-lengths-are-covered)
we prove **more than .000781 nats of deficit per flag**. In
those cases the two slopes are below .528320541 and .528320651,
compared with .5283208335 or more from three rails. The same
bounds hold under mixtures of these table entries, weighting
each by the number of flags consumed. First take many uses at a
fixed survival probability, pool counts, account for failures and
leftovers and let the error vanish. Only then take survival to zero.

## One target, two sides of the inequality

| Four saved flags | Mean yield in nats |
| --- | ---: |
| [One report, one separating reply](four-axis.md), any finite first alphabet | At most 3.662030 |
| Target for a leading tie | $`(10/3)\ln 3=3.6620409622\ldots`$ |
| [Complete unordered list](four-axis.md) of diagonal product operations with separating cuts | $`(15\ln39+\ln40)/16=3.665144\ldots`$ |

The first proof separates one position from the other three.
A single such split can undercharge an impossible input. Averaging
over **all four** choices pays for those inputs and controls the
entropy for arbitrary real weights. See [how it applies to local
trees](four-local.md) and [what the bound charges on one particular
first answer](four-columns.md).

The last row is the exact optimum for the stated list problem.
All 6,250,000 input pairs enter completeness, even incompatible
ones. The list alone supplies no local implementation. At five or
more flags even a whole family of [comparisons on every split](split-limits.md)
admits such winning lists. A successful extension must use additional
structure. The earlier line prices at five and six use the ordering
of the five likelihoods on each line of words. The
[proofs using loss probabilities and reversals](reversals.md)
give a strict bound through six flags for any finite alphabet and
complete the four-answer result at seven through twelve.

## Which lengths are covered?

Count actual answers, or use the sum of the largest likelihood in
each column,

```math
 J=\sum_s\max_{x\in[5]^n}b_s(x).
```

J can be much smaller than the number of answers. Splitting any
answer in fixed proportions preserves J. The two middle columns
below give **alternative** sufficient conditions for the stated
deficit bound. The [later seven-flag proof](noisy-seven.md)
excludes a leading tie there for any finite first alphabet.

| Flags | At most this many answers | Or at most this J | Argument |
| ---: | ---: | ---: | --- |
| 1–2 | Any finite | Any | [Integer support sizes](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths) |
| 3 | Any finite | Any | [Read out the opposite endpoints](three-reports.md#why-three-flags-were-already-covered) |
| 4 | Any finite | Any | [All four axes](four-axis.md) |
| 5 | Any finite | Any | [All likelihoods on a line](line-simplex.md) and [the missing letter at the loss](reversals.md) |
| 6 | Any finite | Any | [The missing letter across directions](reversals.md) |
| 7 | 4 | 3.023 | [Four likelihood columns and clipped boxes](reversals.md) and [earlier comparisons](opposite-chains.md) |
| 8, 10, 12 | 4 | 4 | [Reversals and common integer sizes](reversals.md) |
| 9, 11 | 4 | 3.023 | [Word prices and shared cuts](reversals.md) and [earlier comparisons](opposite-chains.md) |
| 13–21 | 4 | 3.023 | [Shared projections](shared-edges.md) and [earlier comparisons](opposite-chains.md) |
| 22–25 | 4 | 3.023 | [Fixed and moving orientations](competing-answers.md) and [earlier comparisons](long-flags.md) |
| 26 | 4 | 3.138 | [Four centers](competing-answers.md) and [shortening](signed-tail.md) |
| 27 | 4 | 3.295 | [Common events](competing-answers.md) and [shortening](suffix-prices.md) |
| 28 | 4 | 3.417 | [Pairs of centers](competing-answers.md) and [shortening](suffix-prices.md) |
| 29 | 4 | 4.0001 | [One reply at a time](competing-answers.md) |
| 30 | 4 | 3.658 | [Competition between replies](competing-answers.md) and [shortening](suffix-prices.md) |
| 31 onward | 4 | 4.0001 | [One reply and the tail](competing-answers.md) |

The [calculation for longer banks](../checks/projection_rates.py) uses a joint
comparison at 22–28 and 30. Where J is below four, the last column
also identifies the separate test using just J. The earlier
[signed estimates](signed-tail.md) and [comparison at 33](suffix-prices.md)
remain available.

At seven, nine and eleven the four-answer proofs count actual
labels. The earlier comparison for $`J\le3.023`$ throughout
7–12 remains valid. At six the earlier [line prices for four
answers](line-prices.md) and [individual refund bound for J at
most 3.053](flag-counts.md) remain available.

The [first unrestricted finite-alphabet result at five](line-simplex.md)
uses both sides of each cut. The earlier test of
[nearly constant positive likelihoods](five-letter.md) improved
that bound. The [missing-letter proof](reversals.md) gives a
deficit above .00515 nats at five and .005302707 at six for
every finite alphabet. The [separate test on dominant answers](dominant.md)
already excluded deterministic reports at either length and also
excluded reports at six with fewer than 91 words whose most likely
answer has probability below .95.
The separate tests allowing exceptional words can give a
smaller gap than the table.

The [earlier bounds](three-answers.md)
also work for J at most five from 89, six from 128 and seven from
165. See [the length arithmetic](../checks/answer_lengths.py).

## A challenge at 32 flags

At 32 the [projection calculation](competing-answers.md)
rules out a four-answer tie. A [noisy measurement](hidden-shift.md)
illustrates why a test using only the rank can mislead. The following three
earlier necessary conditions are still useful for comparison.

* The four maxima must sum to more than 3.889. Each answer must
  also occur with actual probability above .17644. These are
  different tests.
* [Bob must give more than 1.663 bits of information](first-information.md)
  about X on this entire collection. Given the answer, a suitable
  list occupying less than a fifth of the original probability mass
  must capture X over 77% of the time.
* At a possible answer and reply draw pairs with probabilities
  proportional to $`p(a)q_s(r\mid a)`$, **before** applying Bob's
  likelihood. Pick one side of each cut and read the endpoint on
  that side. At least one such choice at one positive reply must
  give **dependent endpoints**. The [rounding argument](rounded-masks.md)
  even allows unequal marginal probabilities.

The information test exceeds 1.04 bits throughout 7–32 and applies
to any finite alphabet. With four answers [rectangular partitions](orientation-cube.md)
fail. At many lengths we can even allow [a block of dependent
sites](dependent-block.md). A protocol still needs to realize all
its replies from one common preparation. A single favorable
orientation says little about the mean.

A leading tie in this order requires **at least five actual first
answers and at least eight flags**. Neither number is known to
suffice. Coherent changes of basis, other orders of measurement,
nonseparating replies and the ordinary two-way capacity of the
amplitude-damping channel remain separate questions.
