# Repeated parity checks and a new choice of parts

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

For every fixed positive number $`t`$ of five-site successes the **exact**
optimum for the following protocol is $`t\log_2(6)/2`$ ebits.
The rule allows arbitrary joint choices by Alice, repeated
parity checks by Bob and new final parts chosen after a reply.
Even unrestricted subsequent local distillation on repetitions
cannot raise the rate. The [trial](#an-ordered-trial-on-physical-sites)
has a rank-13 outcome with a genuine three-signal interaction
at both labs. The [other calculation](crossing.md) allows much
more general measurements after a different first report.

Use the [five-site input](guesses.md#two-ways-to-obtain-the-signal).
For a tuple of occupied pairs $`S`$ write $`x\in S`$ when each
survivor lies in its own pair. Write $`e=S\setminus x`$ for
the other endpoints. The amplitude on each of the $`20^t`$
histories is $`20^{-t/2}`$. The losses stay inaccessible.

1. Alice may first use any instrument. On each report nominate
   one two-site part per axis. Its complement has three sites.
   Let $`b(x)`$ be the vector of membership bits.
2. Bob can announce arbitrary binary linear functions of these
   bits, retaining the sites coherently. Alice can perform any
   instrument and reply between reports. The number of reports
   and the linear functions can depend on previous announcements.
   The membership bits refer to the same parts throughout this step.
3. Based on the conversation, including a final arbitrary Alice
   response, choose **new** partitions of the five sites into
   parts of size at most three. Bob reports the parts containing
   his survivors without reading the sites. Retain every flag.
   Allow arbitrary joint LOCC on all these outputs.

More generally, up through the choice in step 3 allow any
complete product list after the initial Alice report. Each
refined Bob effect must be diagonal, proportional to the
indicator that $`b(x)`$ belongs to some affine subspace over
$`𝔽_2`$. The subspace can vary with the outcome.
In step 3 use the original site labels, which are accessible
by local isometry since the retained columns are orthogonal.
The list need not itself be implementable by a conversation.
In the ordered version a sequence of parity results on a
fixed path gives just such an affine subspace.

## Why the later choices cannot help

Fix the first report, a word $`S`$ with positive squared column
norm and a refined prefix $`u`$ before Bob's new parts are read.
Given $`S`$ the initial $`2^t`$ hits have equal probability.
On this prefix their weights have been multiplied by
$`a_u(S)c_u\mathbf 1\{b(x)\in L_u\}`$ for some nonnegative
numbers and affine subspace $`L_u`$. Indeed first and subsequent
Alice operators act on the individual columns and Bob has
orthogonal columns. Taking the diagonal entries of completeness
on the original input gives

```math
\sum_u a_u(S)c_u\mathbf 1\{b(x)\in L_u\}=1
```

for **every** $`x`$. For a general first map, $`a_u`$ is the
ratio of the final squared column norm to the first one.
One can refine all Kraus paths for the bound.

Call an axis crossing if the two sites of $`S_i`$ start in
different parts. Restrict $`b`$ to the hit cube of this word.
The noncrossing bits are fixed. On the crossing bits the
conditional set is an affine subspace with uniform weights.
Every coordinate there is either constant or equally likely
to take its two values, by translation inside that subspace.
Call a crossing coordinate **forced** when constant and put
these coordinates in $`F`$. All other hits, including those on
noncrossing coordinates, are individually fair coins. They
can be correlated.

Write $`D_i(x_i)`$ for the new part containing the actual site.
For an upper bound consider the pure component at fixed loss
$`e`$ and all reports. Its Schmidt rank is at most the number of
survivor tuples $`y`$ satisfying

```math
y_i\in D_i(x_i)\setminus\{e_i\},\qquad b(y)\in L_u .
```

We have dropped every Alice restriction on the alternative
words. The count is bounded by

```math
\prod_{i\notin F}|D_i(x_i)\setminus\{e_i\}|
   \prod_{i\in F} d_i(x_i),
\quad\text{(1)}
```

where $`d_i(x_i)`$ is the size of the **initial** part containing
$`x_i`$. First choose the sites outside $`F`$. At most one assignment
of the remaining membership bits is now possible. Otherwise the
difference of two assignments is a nonzero vector supported on
$`F`$ in the direction space of $`L_u`$. Adding it to the **actual**
bits preserves all noncrossing coordinates and gives an allowed
point of the original hit cube, contradicting forcedness.
The required bit can differ from the original one. If the
original hit is in the three-site part there are at most three
choices. If it is in the two-site part, the same bit gives at
most two choices and a changed bit gives at most two because
the new part has size at most three and contains $`x_i`$.

On an unforced axis average the logarithm of the first factor
using the fair coin. If the two occupied sites are in the
same new part, the factor is at most two. Otherwise the product
of their part sizes is at most six. The average is therefore
at most $`\log_2(6)/2`$. On a crossing axis, conditional on
$`S`$, the initial bit is fair. The unforced prefixes each use
it fairly. By completeness the remaining forced occurrences
collectively use it fairly as well, even when $`F`$ depends on
the path. The second factor therefore has the same average
logarithm on the forced occurrences. Summing proves the bound.

Giving the fixed-loss pure decomposition with flags to the
parties can only increase their opportunities. On repetitions
the mean log rank bounds the achievable reliable rate by
Schmidt rank monotonicity on refined local paths and the
product rule for ranks. In particular a rank $`r`$ vector has
overlap at most $`\min(1,r/K)`$ with a rank $`K`$ maximally
entangled target. Typical sums of log ranks give the claim.
The argument uses the decomposition for an upper bound only.
For equality omit step 2, use uniform balanced transversal
reports by Alice and have Bob read the corresponding parts.
The two possible ranks 2 and 3 occur equally often per axis.
See [the physical accounting](pool.md#threshold-and-matched-strategy).
This gives leading coefficient $`\log_2(6)/5`$, below three rails.

## An ordered trial on physical sites

Take $`t=3`$. In each coordinate Alice uses the ten possible
two-site choices $`P`$, multiplying by $`1/\sqrt 6`$ on words
crossing $`P`$ and by zero elsewhere. Every occupied pair crosses
six choices. Relabel the reported choices to $`P=\{1,2\}`$ on
sites 0 through 4. There are now $`6^3`$ possible words and
1,728 equal histories. Bob reports $`h`$, the parity of how many
survivors lie in $`\{0,1\}`$. For $`h=1`$ Alice reports $`j`$, the
parity of how many occupied pairs contain 0. For $`h=0`$ set
$`j=0`$ without measuring. Bob reads parts using $`P`$ on every
axis except when $`(h,j)=(1,0)`$, when on the last axis he uses
$`\{3,4\}`$ and its complement. All later decisions are projectors
or deterministic choices defined even off the physical support.

At $`(1,1)`$ with every survivor outside $`P`$, the 13 allowed
survivor strings are exactly those in $`\{0,3,4\}^3`$ with an odd
number of zeros. Every one occurs with every loss in $`P^3`$.
The passive labels separate and leave a maximally entangled
state of rank 13. The probability is $`13/216`$. The Alice
support has 104 words. Both supports have a nonzero two-by-two
minor on every one-versus-two cut, since each is a strict
subset of the product of its two projections. The trial uses
three groups $`\{0,3\}`$,
$`\{1,2\}`$ and $`\{4\}`$ for Alice's first support. Bob can
distinguish finer sites in the reports.

For $`S=(\{0,2\},\{0,2\},\{0,2\})`$ these two Bob reports
together force all three actual hits to be 0. Treating the
final parts as extra linear checks in the **old** membership
bits would price the candidates at $`2^3`$. At the actual loss
there are 13. This breaks that extension of the forcing
argument. Keeping the new parts separate as in (1) is valid.

Across all 23 positive-probability final transcripts the mean
clipped reverse information is only 2.43984134 bits per triple.
For a transcript with counts $`n_s,n_e`$ at its words and losses,
its numerator in the sum over all 1,728 histories is the
positive part of
$`\log_2(\prod_e n_e^{n_e}/\prod_s n_s^{n_s})`$. These are
the actual marginal spectra because the maps are diagonal
and each two labels fix the third. [The checker](../checks/alternatives.py)
uses integer products and includes every other outcome.
Run `python3 -BS checks/alternatives.py` from the repository root for this trial
and the contrary complete list in [the crossing proof](crossing.md).
Neither test rules out other ways of changing the code during
the conversation.
