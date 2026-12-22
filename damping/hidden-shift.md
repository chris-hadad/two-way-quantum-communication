# When a larger Schmidt rank pays less

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

A four-answer measurement on 32 saved flags gives **42.36933
bits of mean log Schmidt rank**. The high-loss target is 42.26567.
The same protocol yields **less than 37.12111 ebits**. The words
inside a large row can have very different probabilities.

There is also a small, genuine advantage to waiting for Bob's
answer. On seven flags, among five possible common cuts, Alice
gains over .000542 ebit by waiting. Both ways of using this
compulsory report lose to silence.

[Seven flags](#seven-flags-and-five-cuts) ·
[Thirty-two flags](#thirty-two-flags-and-a-positive-likelihood) ·
[Check the numbers](../checks/hidden_shift.py)

## Which probabilities count

Use the [five-site experiment](counted.md#what-each-lab-can-do).
A flag is a block with one survivor out of two excitations.
At a fixed public permutation outcome let A be the word of
occupied pairs, with joint law p. Fair independent orientations
given A specify the survivors X and the opposite endpoints E.
Bob reports S from X. Alice announces cuts R separating each
pair, using only A and S. Her probabilities must be the same
under every reversal. The weight of a history is

```math
 p(a)2^{-n}b_s(x)q_s(r\mid a).
```

Use one positive square root per actual outcome, including the
preparation. Sum all presentations of a pair word before taking
that root. Bob sends his cut sides, which are fixed at each loss
and reply. Alice can then read the opposite endpoints without
access to the environment. At each $`(E,S,R)`$ the normalized
weights are the Schmidt probabilities. The exact yield on
repetition is $`Y=H(X\mid E,S,R)`$ in bits. Each of the
[two rate conversions](counted.md#two-normalizations) needs
$`Y\ge (5n/6)\log_2 3`$ to match three rails to first order.

## Seven flags and five cuts

Label the sites modulo five. For each common shift h put a low
endpoint $`h+k_i`$ and a high endpoint $`h+2+j_i`$ in each pair.
The low indices are independent fair bits. Independently take j uniformly
from the ternary words of length seven with sum zero modulo
three, subject to one more rule. Every letter occurs at most
four times, or the counts of 0, 1, 2 are exactly $`(0,5,2)`$.
There are 651 words.

Give the five shifts equal weight in the pair law. If $`C(a)`$
is the set of shifts that can present a, then

```math
 p(a)=\frac{|C(a)|}{5\cdot128\cdot651}.
```

Neither laboratory measures the shift. Alice can use any
stochastic choice of $`r\in C(a)`$, announcing the cut with
small side $`\{r,r+1\}`$ at all seven positions. On unused
inputs isolate the lesser site of each pair. All ten pairs
occur at every position, so no single fixed cut works there.

**Where Alice has a choice.** Changing h by one in either
direction would change every high index by the opposite unit
modulo three, violating the sum test. For $`h+2`$ to work, the
old high indices must avoid 2. Their counts must then be
$`(4,3,0)`$. The old low sites become the new high sites, with
indices 1 and 2. The only admissible new counts are $`(0,5,2)`$.
Thus exactly two old low indices are 1. These conditions also
suffice. The case $`h-2`$ is the second presentation of the
same ambiguity. There are $`5\binom72\binom73=3675`$ doubly
presented pair words and 409,290 with just one presentation.

Bob sends the first $`s=0,1,2,3`$ minimizing the number of his
survivors in $`\{s,s+1\}`$. An early reply uses a single
distribution at a for all s. A late reply can use the answer.

| Optimized choice among compatible shifts | Lower bound | Upper bound |
| --- | ---: | ---: |
| Compulsory report, early | 6.08632918 | 6.08632920 |
| Compulsory report, late | 6.08687149 | 6.08687154 |
| Omit the report | 7.34086842 | 7.34086843 |

All entries are ebits per seven flags. These bounds fix the
report and the family of cuts. They leave other measurements open.

For the lower bounds use the rational probabilities in the
[check](../checks/hidden_shift.py). In the presentation with
counts $`(4,3,0)`$, let t count positions where both indices
are 1. The table, indexed by $`3h+t`$, gives numerators over
$`2^{26}`$ for choosing h over $`h+2`$. The first column is early,
the rest follow the four answers. Silence uses one column
indexed by t alone.

For the upper bounds keep the conditional probabilities T of
that trial in every loss row. Every compatible choice has positive
trial probability. The entropy of any competitor is at most
its mean of $`-\log_2 T(X\mid E,S,R)`$. At a doubly presented A,
late choice maximizes that cost over the two shifts separately
at each S. Early choice maximizes after averaging over S.
The costs agree on permutations of the seven positions, since the pair counts
are fixed by h and t and the trial respects permutations. Thus
the upper bound also covers asymmetric replies. The check counts
the twelve triples of low index, high index and orientation by
their multiplicities. It divides each loss histogram's total by
its number of orderings to recover the mass at one actual loss.

## Thirty-two flags and a positive likelihood

Now use independent uniform pairs. Mark names 0 and 1. Split the
survivors into two halves of sixteen. In each half set a bit if
at least seven names are marked. Flip **both** bits if all four
consecutive groups of eight separately have sum zero modulo five.
Call the resulting pair G. Bob's message S gives G probability
$`2045/2048`$ and each other pair $`1/2048`$. This measurement
uses every name. Changing a single letter can toggle the sum
test and hence the preferred bit of the other half.

In each half Alice uses the corresponding bit of S.
There are six separating cuts of sizes two and three per pair.

* $`q_0`$ chooses independently and uniformly among the six.
* $`q_1`$ does the same unless the pair has exactly one marked
  endpoint. Then put the marked endpoint on the large side for
  bit one and the unmarked endpoint there for bit zero, uniformly
  among the three possible cuts.

Use $`(q_0+7q_1)/8`$ **once per half**, independently between
halves. Take the root of this sum. The two mixture choices are
never read. With c pairs crossing the marked set in a half, a
fraction $`2^{-c}`$ of its $`6^{16}`$ cut words satisfy every
direction requested by the bit. Their weights are
$`w_c=1+7\cdot2^c`$, the rest one, all over $`8\cdot6^{16}`$.

In every positive row all words on the sides opposite E have
positive weight. If K survivors sit on large sides, the rank is
$`3^K2^{32-K}`$. The mean of its logarithm needs only the
probability that the first survivor sits on the large side,
by symmetry. To see how much the weights cost, write

```math
 L=H(E_1,R_1\mid S),\qquad
 g(c)=\log_2(8\cdot6^{16})-\frac{w_c\log_2 w_c}{8\cdot2^c},
```

where $`R_1`$ is the first cut. The function g is the entropy
of the whole half reply given the pairs and the bit. It is the
same for either bit. The crossing count c has marginal law
$`\mathop{\mathrm{Bin}}(16,3/5)`$. Thus

```math
\begin{aligned}
 H(X,E,S,R)&=32\log_2 20+H(S\mid X)+2𝔼 g(c),\\
 H(X,E,S,R)-H(S)-32L &\le Y \le 32 H(X_1\mid E_1,R_1,S).
\end{aligned}
```

The lower bound uses subadditivity given S. The upper bound
also drops the other positions' losses and cuts. All positions
are equivalent up to swapping the two answer bits.

To compute both bounds count X by the first name, marked total
in each half and residue of each group of eight. Attach S by
its likelihood, then a uniform opposite first name among the
other four. At that pair the cut marginal is the same one-to-seven
mixture of the two local choices above. This gives all the
required one-position distributions.

| Quantity per 32 flags | Bits |
| --- | ---: |
| Information $`I(X;S)`$ | 1.97756 |
| Mean log rank | 42.36933 |
| Leading tie | 42.26567 |
| Yield of this instrument | 33.08908 to 37.12111 |
| Silence with $`q_0`$ | 41.35940 |

With silence and uniform balanced cuts each row is flat and
the fair orientations give $`16\log_2 6`$ bits. This is also
an early upper bound by dropping the first report and using the
maximum side-size product six. The large-rank trial loses more
than four ebits even against this simpler choice.

## Reproduction

From the supplement root run

```sh
python3 -BS checks/hidden_shift.py
```

The check uses integer counts and rational sums. Each logarithm
of an integer is evaluated at 60 decimal digits and truncated on
a $`2^{-80}`$ grid. The arguments are below $`10^{60}`$, so
two grid units cover each log error. Each seven-flag cost is a
probability average of differences of two logs. At 32 flags
the sum of absolute log coefficients is below 256 in each
bound. The script allows 1,024 grid units there before comparison.

[Four answers](four-answers.md) · [Reading a finer label](error-controls.md) ·
[Physical model and rates](counted.md)
