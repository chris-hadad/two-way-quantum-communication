# Changing the order on the same state

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

At **13 through 21 saved flags** four possible first answers
cannot match the leading three-rail coefficient in the
[five-site experiment](counted.md). Alice may correlate all the
pairs. Bob may use a noisy measurement on the whole survivor
word. Alice's subsequent reply may be stochastic, use both
cut sizes and depend jointly on all the pairs and the first
answer. As in the [longer calculation](competing-answers.md),
keep one positive square root for each actual outcome, and
the same reply law under all reversals of the pairs.

For the actual survivors X, losses E, answer S and reply R,
the deficit obeys

```math
 \Delta=n\ln(5/2)-H(X\mid E,S,R)>.000781 n .
```

A tie requires less than .000781 nats per saved flag.
This is a statement about a leading coefficient under a
particular restriction on local operations. It does not
determine the rate at a fixed survival probability.

This chapter checks the earlier proof for 13 through 21 flags.
The [reversal and word arguments](reversals.md) handle seven
through twelve. Together with the [other lengths](four-answers.md#which-lengths-are-covered),
they give a strict four-answer bound at every length.

## A calculation that changes its answer

Take 21 flags. Imagine four candidates, one possible reply
to each answer at a fixed word of pairs. All the cuts are two
against three. Let the candidates choose opposite sides to count
as high on two blocks of 18 and three positions, giving all
four combinations. High means the survivor is on the larger
side. Every candidate sees the same orientation coins.

To bound the yield, fix a nonnegative fee on each orientation
and look at what each candidate can claim beyond the fee.
[Appendix N](../paper/record.pdf) prices this excess along a
random order of the positions. Here are three lower bounds on
the *same* deficit contribution in nats with the same numerical
fees and the same interpolation grid.

| Calculation | Lower bound |
| --- | ---: |
| Fix three marked bits and order the other 18 | .011648977204 |
| Order all 21 | .014457034940 |
| Order 18 and transfer a price across the other three directions | **.016621992329** |

The working threshold is .016401. The first two checks fall
short. The last clears it. No new message was introduced.

## What the extra price uses

At each hypothetical reply there is a law Q of the pairs
before Bob's likelihood is applied. Put its square-root
amplitudes on the two endpoint registers at every position.
For a set I of high choices let the number $`x_I`$ be the
squared norm after projecting the survivor registers onto
uniformity. Project onto a uniform vector or its orthogonal
complement at each of the registers. The squared masses of
the resulting components give a mixture of indicators of
subcubes, including the empty set. When a component fails,
at most one single flip can make it pass. Thus

```math
 \sum_{J\sim I}(x_J-x_I)_+\le1-x_I.
```

A random ordering uses some of this budget for earlier
members of the chain. The other directions compete for
the same budget. For each marked downward edge from I to
J we can add a function of $`x_J`$ to the cost at I and
subtract it at J. The sum does not change. We must debit
**the same function at the same projection**. A walk with
[the correct mean at every count](common-means.md) can still
miss this condition.

A second use of the components is that $`x_I^p`$ for a
positive integer p is again a mixture of subcube indicators.
Intersect p independent draws of a component. We can now
subtract signed powers of the projection and a nonnegative
multiple of the positive change of each power. Pay for their
sum by testing all possible subcubes, since the positive part
is convex. The same subcube has to cover every rank in one
such test.

## At thirteen keep the two refunds together

For two candidates let the refunds be $`R_1,R_2`$ at the
same word and use $`P=\max(R_1,R_2)`$. Do the same for the
other pair to obtain Q. For nonnegative fees $`w,v`$ pay

```math
 \max(w,v)+[P-w]_++[Q-v]_+ .
```

This covers the larger of P and Q. The two members of a pair
can use different joint laws. Where their larger sides pick
the same member of each occupied pair, follow the same order
of those positions. Fix the other orientations. A product of
powers of the two projected squared norms still has a useful
description. Independently draw subcubes for the powers and
intersect after reversing all the bits on which they disagree.
Thus an inequality checked on each subcube also prices the
product. This is a calculation on probabilities, with no
physical copies or observations added.

One [case](../checks/shorter/pair13_060c1d01.json) has twelve
positions of type 6 and one of type 29, in the notation of
[Appendix O](../paper/record.pdf). The first two candidates
are balanced. The other two isolate a name on the last
position, with opposite high choices there. The two pairs
agree internally on their twelve ordinary bits.

The excess over .010153 nats must be positive to use this
certificate. A grid of 224 intervals gave only .010129454700
as a lower bound, rounded down. At 384 intervals the same
prices give the exact lower bound

```math
 \frac{26062086719}{2560000000000}>.010180502624.
```

That improvement comes from verifying the interpolation more
closely. Every point of each rectangle must be covered. In
[the joint calculation](../checks/shorter/paired_orders.py)
one vector of prices can be guessed from selected knots.
The other vector is computed against **all** entries of the
two-dimensional table. Check the inequality at all four
corners and use the two linear interpolants. Restricting
both maxima to selected knots would lose the proof.

## Counting the cases

With balanced cuts throughout, record where each candidate
would see the smaller side. These are four binary words.
Up to reversing the coin at a position, its type consists
of the other three candidates' disagreements with candidate
one. We count every possible filling of these eight types,
including different fillings of the same distance matrix.

With a singleton cut somewhere, there are also shape bits.
First use separate bounds on one, two or three candidates.
If all four boxes are small at once we can charge a common
credit. We can compute this for many placements of the last
candidate at once by a binary convolution. For the remaining
cases we use the entire four-candidate configuration.

| Flags | All-balanced configurations | Mixed configurations left after preliminary bounds |
| ---: | ---: | ---: |
| 13 | 4,356 | 61,975 and 853 with one balanced, 41,370 with two, 94,533 with three |
| 14 | 6,341 | 132,617 |
| 15 | 9,064 | 93,958 |
| 16 | 12,743 | 76,338 |
| 17 | 17,643 | 45,933 |
| 18 | 24,093 | 62,826 |
| 19 | 32,479 | 43,352 |
| 20 | 43,270 | 10,320 plus 104 |
| 21 | 57,019 | 46,018 |

At 13 the last column counts representations after different
first comparisons. The three-balanced list still has a
rank test that reduces it to 58,212. With no balanced
candidate the individual bounds suffice. [The final join](../checks/shorter/coverage13.py)
for balanced cuts at 13 requires all 54 reserved cases.

At 20 and 21 the last column includes the cases that can use
the previous three-candidate fee on the fourth role as well.
Only 1,831 and 3,254 of the 10,320 and 46,018 respectively
need the alternative four-way fee. The additional 104 at 20
have two candidates with a singleton cut. Every calculation
uses one multiplier for all the cases at a length. For example,
at 14 the multiplier is .975 for both columns. The conclusion
needs **both** columns.

## Reproduction and failure controls

**Checking the stored exceptions.** At 14 through 17 take
the smaller (count, bit) pair under balanced exchange for each
choice of mixed label. Then compare the resulting full signatures.
At 18 and 19 in the case
of two balanced candidates and two candidates with one singleton
each, the [verifier](../checks/shorter/shortmixed/basic.py)
compares the entire five-entry signature under exchange of the
two balanced labels. The singleton bit comes before the last
count here. Also exchange the mixed labels, again testing both
balanced orders. Keep equal minima. For example, at 18 use
`(17,1,0,0,15)` in place of the equivalent `(17,1,1,0,1)`.
See the [correction record](../PROVENANCE.md#the-one-bit-paper-and-the-extended-record).

[Appendices N and O](../paper/record.pdf) give the inequalities, price
units and counts. See [the program guide](../checks/README.md)
for exact dependencies. Use the [driver](../checks/four_answers.py)
from the root.

```sh
python3 -BS checks/four_answers.py --controls
python3 -BS checks/four_answers.py
```

The first command includes the three orders at 21. It also
checks a case at 14 where omitting the signed edge terms
changes the certified margin from .000005637 to −.001923811
nats. At 16 the two types of charge can both matter. On the
same test the margin is negative with either one alone,
positive with both. An estimate below threshold says nothing
about whether a physical protocol attains a tie.

The second command verifies all lengths in the table.
To repeat just a length, append its number. Every grid interval
needs an upper bound valid between the knots. Every file used
to select fees or correction terms is pinned. A missing or
changed input, interrupted run or unproved case gives no
conclusion for the affected length.
