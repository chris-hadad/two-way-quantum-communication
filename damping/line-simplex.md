# Five saved flags and any finite report

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

How much would it help to let Bob send an arbitrarily detailed
first answer? In the [ordered experiment](counted.md) on five
saved blocks, **every finite stochastic report** falls short
of the leading coefficient of three rails. This includes a
single coherent outcome for a set of words, a noisy report with
overlapping supports, and a complete report of each word.

**The bound.** Alice may use any joint preparation of the five
pairs. At every survivor word Bob's answer probabilities sum to
one. Given the pairs and Bob's answer Alice may choose a joint
random reply. It must separate each occupied pair and have the
same law on all reversals of the pairs. Each announced outcome
uses one positive square root. With the [conditional entropy at
the true loss](experiment.md), in nats,

```math
 Y=H(X\mid E,S,R),\qquad
 1.082\,[5\ln(5/2)-Y]\ \ge\ 1-e^{-.004245}.
```

Thus $`Y<4.577539`$. A leading tie needs
$`25\ln(3)/6>4.577551`$. The margin is more than .00001251
nats on five flags. The [earlier 5% test](five-letter.md)
has a larger margin on a restricted class. The new bound allows
all relative likelihoods and arbitrary zeros. It concerns the
[high-loss comparison](experiment.md#rates-and-resources)
for this measurement order. It does not settle a different
receiver measurement, a different order or ordinary capacity.

The [missing-letter proof](reversals.md#a-letter-that-can-be-lost)
gives a stronger deficit at five flags, above .00515 nats, and
extends the unrestricted finite-alphabet exclusion to six flags,
with a deficit above .005302707 nats. The calculation below
checks the earlier five-flag bound.

## Why a line matters

Fix one answer and four survivor letters. The fifth letter
gives five likelihoods. For example suppose they are .8, .8,
.1, .1, .1. Alice can put the two large likelihoods together.
A penalty for variation *inside* a side can then vanish on
both sides. Looking just at the cheapest cut on each line
forgets what a single reply has to do.

Before weighting by the likelihood for that answer, Alice
has one distribution of cuts at this position. It must apply
to every line. In particular the probability that any chosen
letter is isolated is the same for every line. There is also
a cost to missing a letter too often. If a fresh coin chooses
an endpoint of each pair after the report, frequent absence
of a name can be tested by comparing the fresh word with a
uniform word. The fresh choices are a calculation only.
Nothing is measured on an extra copy.

## How the bound is checked

[Appendix M of the record](../paper/record.pdf) gives the proof,
including the conversion back from these lines to the actual
entropy. [The editable source](../paper/record.typ) contains
the formulas and constants. The following are useful points
to test.

1. The line sums of the two sides match under the law before
   weighting by Bob's answer. With $`D=(5/2)^5`$, at each
   word write $`m=DQ_X(x)`$ in its survivor box, b for its
   likelihood and t for the mean likelihood there. The
   nonnegative cost from [the line argument](line-prices.md)
   is $`b(1-m+m\ln m)+m[b\ln(b/t)-b+t]`$.
   A word with m and t both zero still costs b.
2. All five directions through a word in its box share
   the same t. After deleting the word, the lines are
   disjoint. This permits the signed redistribution in
   Appendix M. Using a new t for each letter on a side
   would break the argument.
3. Normalize the likelihoods on a nonzero line to sum to
   one and sort them. The whole ordered simplex is spanned
   by the five vectors uniform on nonempty prefixes. For
   descending probabilities, the weight of the prefix
   ending at i is $`i(\beta_i-\beta_{i+1})`$, with
   $`\beta_6=0`$. At each subdivision keep both children.
   One choice of prices at a leaf must pay **all 15 cuts**
   on the entire leaf. The tests include the faces with
   tied or zero probabilities. A different best estimate
   at each corner would not justify interpolation.

Run from the repository root with Python 3.12 or later and
`clang++` supporting C++17, signed 128-bit integers and `-ftrapv`.

```sh
python3 -BS checks/real_lines.py
```

The [driver](../checks/real_lines.py) builds the
[integer verifier](../checks/line_simplex/orient.cpp) and checks
[tails and marked cases](../checks/line_simplex/tails.py),
[physical and adverse examples](../checks/line_simplex/controls.py)
and the [structure of the subdivision](../checks/line_simplex/replay.py).
There are 16 groups, 165,966 simplices visited, **82,991 accepted
leaves** and depth at most 43. The [hash list](../checks/line_simplex/tree-hashes.txt)
checks the regenerated proof trees. An unresolved leaf or an
incomplete tree fails the comparison. No optimizer is required.

For a smaller test append `04` to the command. It checks one
group with 3,252 leaves. All groups are required for the theorem.
An independent internal calculation checked the same subdivision
and prices using a different implementation of the inequalities.
External scrutiny would be especially welcome on the lower bounds
for a half containing a marked letter, and on the direction of
the shift comparison when a likelihood tends to zero.
