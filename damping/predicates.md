# Can any noisy Boolean rule beat three rails?

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

A [later proof](labels.md) covers **all** joint reporting
on fixed binary site labels at every length. This earlier
calculation uses a different, finite certificate. Its masks,
worst cases and failure controls remain reproducible.

Take three or four saved blocks. In each block, color each
of the five sites with one of two colors. Bob has one survivor
in each block. He can use any Boolean function of the survivor
colors, with any error probabilities on its two possible
values and **any finite number of reported outcomes**.
Can a clever rule improve the linear coefficient of the
three-rail code as survival tends to zero?

**Every rule in this family falls short.** Even if the occupied pairs have an
arbitrary joint preparation and Alice chooses all her cuts
together after the report, the rate is below **1.3200 ebits
per saved block**. The [two physical comparisons](ordered-rate.md#two-rates-per-channel-use)
both require more than 1.320802. Here are the computer-assisted
upper bounds, rounded up.

| Number of saved blocks | Ebits per saved block |
| ---: | ---: |
| Three | 1.319737081 |
| Four | 1.317970 |

The same bounds add over disjoint groups with product report
channels, even with joint preparation and joint cuts across
groups. The two colors and one rule per group are fixed given
the public preparation. The result allows a genuinely joint
measurement. Bob applies **one** positive diagonal square
root for the outcome he reports. Reading the colors separately
could lose coherence. All of Alice's bipartitions, including
one versus four, are allowed if each separates its occupied
pair. Both laboratories can distill jointly after that reply.

For a lower control use uniform independent pairs across
fixed two-versus-three cuts, color by the cuts and keep
those cuts. The loss already specifies the survivor color
on every position. Thus Bob's report costs no yield and the
two side sizes occur equally often, giving $`\log_2(6)/2`$
ebits per block. The two upper prices are not asserted to
be optimal. A [report with three likelihood columns](missing.md),
a hidden mixture of rules, or a joint encoding across groups
requires further analysis. The [binary parity bound](syndromes.md)
covers a different family at every length.

## Covering a continuum with one line

Use the [physical history](ordered-rate.md#from-physical-amplitudes-to-probabilities).
Given a word a of k pairs, each orientation x has initial
probability $`2^{-k}`$. Bob's likelihood at x for message s
is $`w_s(f(x))`$, where f takes values $`-1,+1`$.
Omit identically zero outcomes and write

```math
\begin{aligned}
 \mu_s&=(w_s(+1)+w_s(-1))/2,\\
 w_s(f(x))&=\mu_s(1+t_s f(x)).
 \end{aligned}
```

Here $`|t_s|\le1`$, $`\sum_s\mu_s=1`$ and $`\sum_s\mu_s t_s=0`$.
Use any stochastic completion for an unused sign.
The reference weights need not be the observed frequencies.

At fixed losses e and cuts r let A be the Cartesian product
of the sides opposite e. It contains every possible survivor.
Divide the allowed biases into D equal intervals. When the
bias t is in the cell centered at u, predict x in A with
probability proportional to $`1+u f(x)`$. This forecast is
strictly positive, even at the two extreme values of t.
It may give mass to impossible survivors. Its expected
negative log probability bounds the true conditional entropy.

At fixed a and any separating r the resulting price, before
multiplication by $`\mu_s`$, is

```math
\begin{aligned}
 L_{a,r,u}(t)&=2^{-k}\sum_{x\in a}(1+t f(x))\\
 &\qquad\cdot\log_2\frac{\sum_{z\in A_x}(1+u f(z))}
                             {1+u f(x)} .
 \end{aligned}
```

Here $`A_x`$ uses the loss opposite x in a. At fixed midpoint
this is affine in t. For **each a** the certificate supplies
a single line $`\alpha_a+\beta_a t`$ above every cut price at
**both endpoints of every cell**. It therefore covers the
whole interval. At a shared endpoint test both forecasts.

Sum over Alice's choice of r given a, s and then over s
with the reference weights. The slope cancels exactly.
Averaging over the one common preparation gives the upper
bound $`\max_a\alpha_a`$. A separate slope for each reply
or a different preparation for each outcome would not
justify that cancellation.

### More than one group

Use the product of the forecasts for the disjoint groups
to predict the whole word, retaining the actual losses and
all reports. The true posterior need not factor.
At fixed full a and message tuple the negative log
forecast is a sum. In the term for one group g, averaging
the orientations of another group h gives the factor

```math
\mu_{s_h} 2^{-k_h}
 \sum_{x_h\in a_h}(1+t_{s_h} f_h(x_h)).
```

It is nonnegative, and sums to one over the reports of h.
First upper-bound the g charge by its common line for
**every** joint reply. Sum Alice's whole kernel, then
sum the other factors and cancel g's slope. This proves
addition without factoring Alice's choices or the pair law.

A single report of the parity of two nonconstant signs
illustrates a limitation. Its likelihood for equal signs
on their two-by-two input table is the identity matrix.
This has rank two, so it cannot be a product column.
Other arguments may apply to that case.

## Counting the cases

Call the smaller color class 1. A color exchange can be
absorbed into the truth table and a constant color can be
treated as an ignored input. For an axis with i sites
of color 1 and j occupied sites of that color, record
the color counts in each cut side. For unlike endpoints
list the side of the color-0 endpoint first. For like
endpoints one may sort the two sides since it just
permutes the orientations. The following counts include
all ways to place the remaining three sites.

| i | j | Side records |
| ---: | ---: | ---: |
| 1 | 0 | 3 |
| 1 | 1 | 4 |
| 2 | 0 | 3 |
| 2 | 1 | 6 |
| 2 | 2 | 2 |

Multiply counts along the word to get each color string's
multiplicity in a box. Count the actual orientations
separately, with the last coordinate changing fastest in
the index of a truth-table entry. No symmetry of the
physical competitor is assumed.

**How many distinct rules?** First put the singleton-color
axes first. Permute axes only within equal color sizes,
and allow complementing the output. For a permutation
with c cycles on the binary words there are $`2^c`$ fixed
rules. Composing with output complement fixes none since
the all-zero input is fixed. Thus the count is the mean
of $`2^{c-1}`$ over the allowed permutations. This follows
also by counting pairs of a rule and a permutation fixing
it, with each orbit contributing the group size. The
counts for zero through k singleton axes are as follows.

| k | Counts by number of singleton axes | Total |
| ---: | --- | ---: |
| 3 | 40, 80, 80, 40 | 240 |
| 4 | 1,992, 6,528, 9,344, 6,528, 1,992 | 26,384 |

The [triple verifier](../checks/predicate_three.py)
deliberately uses another enumeration. Sort the three
pairs of indices i, j together with the inputs of the rule.
For all 35 multisets retain all 128 tables with the
zero-input sign fixed negative and the full product of
cut choices. Complementing the output just reflects the
grid. There are 4,480 groups and 224,256 cut and rule
combinations. The [four-flag verifier](../checks/predicate_four.cpp)
marks each orbit explicitly, checking all 65,536 masks for
coverage at each of the five axis types. Its 26,384 representatives
give 1,038,792 groups and **174,799,760** cut tuples
when multiplied by all corresponding pair and cut choices.
[An independent census](../checks/predicate_count.py)
checks these counts without computing the prices.

## Exact arithmetic

Write a midpoint as $`u=U/D`$ for U odd between $`1-D`$ and
$`D-1`$, and an endpoint as $`t=j/D`$ with $`j=U\pm1`$.
For a box containing m labels of positive sign out of n
words, the log argument at actual sign h is $`z/d`$, where

```math
\begin{aligned}
z&=(D+U)m+(D-U)(n-m), \\
d&=D+Uh.
\end{aligned}
```

Bound $`Q\log_2(z/d)`$ above by an integer L.
Use the sum of $`(D+jh)L`$ over all orientations.
The price unit per group is $`1/(2^k DQ)`$. Take the largest
integer charge $`M_j`$ over all cut choices and both applicable
forecasts at each endpoint. In these units the least
possible intercept is

```math
\max\left\{M_0,\ \max_{a< 0< b}
            \frac{bM_a-aM_b}{b-a}\right\}.
```

Here a, b denote grid indices. Each positive index gives
a lower bound on the slope, each negative one an upper
bound. Comparing every such pair gives this formula.
Both programs construct a rational slope and test all
inequalities again.

* At three, $`D=128`$ and $`Q=4096`$. Find the least L
  with $`z^Q\le 2^L d^Q`$ by integer powers. The maximum
  intercept divided by the price scale and by three is
  **3437989/2605056**.
* At four, $`D=32`$ and $`Q=16384`$. Normalize the ratio to
  the interval from one to two by extracting the integer
  part of its base-two logarithm. Round the normalized ratio
  up to a multiple of $`2^{-48}`$. Square it 14 times,
  rounding up each time and dividing by two, also upward,
  whenever the result reaches two. Double the collected
  integer at each step and add one on each such division.
  Thus the integer plus the log of the normalized remainder
  bounds $`2^j\log_2(z/d)`$ after j steps. Add one at the end
  if the remainder exceeds one. The final upper bound per
  flag is **4491473/3407872**.

The four-flag implementation uses unsigned 128-bit products
for the normalized squaring numerator, below $`2^{99}`$. At
the default grid the unnormalized numerator is below
$`2^{16}`$. Even allowing the supported grids through 128 cells,
the log bound is at most $`16Q`$, and all 16 orientation terms
sum to less than $`2^{31}`$ in the stated units. The intercept
and slope comparisons fit signed 64-bit integers. The final
fraction check uses the default grid. All decisions use
integer inequalities.

## Try to break the bound

For each size the largest intercept occurs with site 4
alone in color 1, testing whether 4 occurs at least once.
Use the pair 01 on every position except the last, where
the pair is 04. The [literal triple calculation](../checks/literal_three.py)
tests 512 cut tuples. At index 84 the two forecasts give
16,484,960 and 16,477,488 in scaled units. Keeping only
the latter misses the largest charge. A coarser 16-cell
triple run at $`Q=1024`$ fails to certify the threshold.
The [literal quadruple calculation](../checks/literal_four.py)
uses exact integer powers to check 4,096 cut tuples and
65,536 boxes at the largest four-flag case. The active
indices are −32 and 20. A check of these two cases alone
does not prove coverage.

[Run both full certificates and the failure cases](../checks/README.md#one-noisy-rule)
· [Compare the physical rates](ordered-rate.md#two-rates-per-channel-use)
