# What a third answer buys

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

On three saved five-site blocks, Bob can preserve **one quarter
of an ebit more than any binary report in this order** by using three
possible answers. This compares the best strategies on **one
specified input**, including arbitrary stochastic choices on both
sides. Alice can redesign her entire reply for each competing
measurement. A fourth answer
reaches the maximum on this triple.

| Bob's possible answers | Best if Alice commits early | Best if Alice waits |
| ---: | ---: | ---: |
| 1, including silence | 9/4 | 9/4 |
| 2 | 9/4 | 5/2 |
| 3 | 9/4 | 11/4 |
| 4 or more | 9/4 | 23/8 |

Entries are ebits per **triple** on repetition. They concern
the [ordered experiment](counted.md). The best late
three-answer row gives $`11/12`$ ebits per flag. The best silent
strategy with the input **free** gives $`\log_2(6)/2`$ per flag.
A tie with three rails at leading order would require
$`5\log_2(3)/6`$. These are three different comparisons.

## The input and the rule

Call the five sites red, red, blue, blue and white. Distinguish
the two red sites and the two blue sites by their names.
Use each color exactly once as an **omission**, in uniformly
random order over the three positions. At a position occupy
the two colors other than its omission. Within those colors
use independent uniform names. This gives 96 equally likely
words of unordered site pairs. Prepare their coherent amplitudes
by Alice's public permutation filter. Neither party measures an
omission, a name or a color along the way.

Orient each pair fairly to choose the survivor and the loss.
Each color occurs twice across the combined survivor and loss
words. If Bob's three colors omit blue, the losses contain
blue twice. If his colors form a permutation, so do the losses.
These properties concern the state in the site bases. Bob can
implement a projection onto any union of the corresponding words.

For three answers Bob reports the missing color, using red on
any permutation. For a reported blue, Alice separates blue
from everything else at both positions where her pair contains
it. At the other position she has red and white. She isolates
a predetermined one of them. Use the same rule cyclically.
On impossible inputs complete the columns by any legal cuts
and a fixed report on a constant survivor word.

For example, suppose the lost colors are blue, blue, red.
The omissions are red, white, blue or white, red, blue. The
two survivor words are white, red, white and red, white, white.
Both report blue. Both get the **same cuts**. After the
ordinary side and loss readout, a whole bit of uncertainty
between the two possibilities survives, in addition to the
within-color information. The choice of blue does not disclose
which history occurred.

## Why splitting a color into individual names cannot help

Here is the general reduction behind the example. It works
for any length, partitions that vary by position, any joint
law on pairs of **different** classes, and an arbitrary fixed
limit on the first alphabet. Let $`U,V`$ be the surviving and
lost class words. Independently of the class pairs and fair
orientations, draw a table $`L`$ of one site name for each class
at each position. Its entries can be correlated arbitrarily.
Prepare just the resulting marginal law on site pairs. The
table is a mathematical coupling. It is never measured.

Write $`X=L_U`$, $`E=L_V`$, and let $`F=(S,R)`$ denote the actual
transcript through the separating reply. The identity

```math
 H(X\mid E,F)=H(X\mid U,E)+H(U\mid V,F,L)-I(L;F\mid E) \quad\text{(1)}
```

uses the original physical law. Indeed, $`E`$ includes V and
the chosen names reveal nothing further about U given V.
At fixed L the site and class words determine each other on
their supports. Finally, $`F`$ is independent of L given $`X,E`$,
because these specify both laboratory inputs. Expand
$`I(X,L;F\mid E)`$ in both orders and subtract from $`H(X\mid E)`$.

At a fixed table each site likelihood restricts to a class
likelihood, and each actual cut restricts to a cut on the
representatives. It separates the two occupied classes, even
if the original cut split a class. Deleting further distinctions
among replies can only raise the conditional entropy. Thus the
second term in (1) is at most the best class yield at the same
alphabet size and timing. Conversely, use a class report and
lift each class cut to a union of classes. Then $`I(L;F\mid E)=0`$.
It follows that the exact site optimum is

```math
 Y_{\rm site}^*=H(X\mid U,E)+Y_{\rm class}^* . \quad\text{(2)}
```

The same statement holds with any fixed class likelihood,
including a coherent merger. For an arbitrary fixed site
likelihood (1) still holds, but the optimum in (2) need not
be attainable with that likelihood.

In the example the first term is two bits. Indeed, four
doublet names appear among the occupied sites. Each survives
with probability one half. The independence of the whole table
from the class pairs matters. Consider instead one position
with classes $`\{0,1\},\{2,3\},\{4\}`$ and equiprobable site
edges $`02,24,14`$. The class edges form a uniform triangle.
The class optimum on omission is half a bit, since at most
two choices remain and a specified isolated endpoint is lost
only half the time. Isolating a uniformly chosen endpoint
attains the bound. The individual names are fixed by the two
classes on each edge, but the first class changes name with
its partner. At the site level one fixed cut $`04\mid123`$
leaves $`2/3`$ bit from the two internal vertices of the path.
There is no independent table giving this input.

## Paying for the whole conversation

In the class problem write $`a`$ for the omitted permutation
and $`u,v`$ for survivor and loss colors. All 48 orientations
with their omissions are equally likely. A class cut isolates
one color, so write the reply as a word $`r`$ with
$`r_i\ne a_i`$. All 24 nonconstant words v have exactly two
possible omissions. In a fixed loss row only these two can
contribute. To retain a bit the actual reply must be legal
on both omissions.

* If v repeats color c, the position of its other color
  must omit c. The other two omissions can be put in either
  order. To be legal on both, r must isolate c on both
  repeated positions. At the third position it can isolate
  either available color.
* If v is a permutation, the two alternative omissions are
  its two derangements. Only $`r=v`$ works on both.

Fix a. Each possible r therefore preserves ambiguity on
**two** of the eight orientations if r contains a repeated
color, **one** if r is a permutation. This is an upper
bound on the number of orientations receiving a bit even
before checking Bob's likelihood or the equality of branch
weights. For each possible answer s, average this indicator
over Alice's reply kernel on $`a,s`$. Bob's likelihood is at
most one. So the contribution of s is at most $`1/4`$ bit.
For an early choice sum Bob's likelihoods first. The one
reply kernel must serve all s, and the bound remains $`1/4`$.

For $`m\le3`$ choose m distinct colors as targets. Bob reports
the missing color whenever it is one of them, otherwise
a fixed target. Alice uses the rule above. On each targeted
repetition, neither record distinguishes the two equiprobable
possibilities. The yield is $`m/4`$ class bits. A single fixed
target attains the early bound even when the given report
is compulsory. The report is already determined by the loss
word. Merging any two answers of the three-target test before
taking the square root attains $`1/2`$ class bit if Alice targets
one of the two on the merged branch. Optimizing over **all**
binary likelihoods cannot improve that score.

### The last eighth of a bit

The repeated-color rows contribute at most $`3/4`$ bit.
For permutation losses the three permutations $`a,u,v`$
are distinct and have the same parity. Within each of the two
parity classes label its three permutations $`i,j,k`$. Fix s.
Let $`b_i`$ be its likelihood at survivor i. Let $`q_{ij}`$
be the probability at omission i of replying with k, where
k is the permutation other than i and j. At loss k the
two eligible histories have weights $`b_j q_{ij}`$ and
$`b_i q_{ji}`$ before division by 48. Their entropy payment
in bits is at most

```math
 (x+y)h_2(x/(x+y))\le2\sqrt{xy}\le b_iq_{ij}+b_jq_{ji},
 \qquad x=b_jq_{ij},\quad y=b_iq_{ji}.
```

Here $`h_2`$ is binary entropy. For the first inequality set
$`t=x/y\ge1`$. The derivative of
$`(1+t)h_2(t/(1+t))/\sqrt t`$ has the sign of
$`(t-1)\ln(1+1/t)-\ln t\le0`$. Use continuity at zero mass.
The last inequality interchanges the two likelihoods
before taking the arithmetic mean. Sum over unordered edges,
using $`\sum_{j\ne i}q_{ij}\le1`$, and then over s using
$`\sum_s b_i=1`$. Both parity classes together contribute
at most $`6/48=1/8`$ bit. To attain it, reserve a fourth
report for permutation words. On this report choose
uniformly between the two legal permutation replies at a.
The compatible histories remain equally likely on the
shared reply. The total is $`7/8`$ class bit.

## One report on many triples

Take k independent copies of the class preparation, still
allowing Bob and Alice to act on the whole bank. The site
names may use any independent table as in (1). Use
$`C_k=H(X\mid U,E)`$ for the whole bank. With independent
uniform names $`C_k=2k`$.

Let $`(N_0,N_1,N_2,N_*)`$ count k independent draws from
four equally likely categories. These are the three
repeated loss colors and the permutation event. For
$`m=1,2,3`$ the exact late optimum is

```math
 \boxed{Y_m=C_k+\mathrm{𝔼}\max_{0\le j< m} N_j.} \quad\text{(3)}
```

The early optimum, including silence, is $`C_k+k/4`$.

For the upper bound at fixed omissions, sample one potential
reply tuple from each kernel, independently of the orientations.
This evaluates a sum of bounds on the actual support sizes.
No unused reply is supplied as entropy conditioning. The log
rank in class bits on the actual row is at most the number
of triples where that reply would preserve the alternative
omission. Average over the first likelihoods, then bound the
chosen count by the maximum of the m counts.

Fix all other triples and consider this maximum before adding
one triple. It rises by one precisely if some current leader
scores. Each leader can score with probability at most $`1/4`$,
so the chance is at most the number of leaders divided by
four. Distinct repeated-color targets at this triple give
disjoint events of probability $`1/4`$ each. Making this
replacement one triple at a time proves (3). With early
commitment there is just one row for this argument.

For equality Bob reports the first color attaining the largest
selected count, using a fixed tie order. Alice targets that
color at every triple. The count vector is determined by
the losses alone. At every match both histories survive
with equal weight. At every miss only one survives.
Ties and overlapping hits require no extra public record.
Thus the upper count is attained exactly, for any k.
The optimum increases strictly at each of the first two
alphabet enlargements. For example the new color can occur
on all k triples, defeating every old target simultaneously.

The same strict comparison holds at any length $`n\ge3`$ by
padding one triple with independent uniform crossing pairs
across fixed cuts of sizes two and three. With any joint
measurement, condition on the padding **pairs and orientations**
to bound the triple term in the chain rule where the padding
survivors come first. These data are already given by the
losses and those survivors. At fixed padding the first
likelihood on the triple and the reply restricted to it
are legal, with any refinement of the reply charged. The
padding term is bounded above by dropping the reports and
the triple losses, giving $`H(X_{\rm pad}\mid E_{\rm pad})`$ before either
report, exactly $`(n-3)\log_2(6)/2`$. The independent strategy
attains both bounds. The advantage on this padded example
is a quarter of a bit over the whole bank.

### How large is the advantage?

For fixed m in (3), the count expectation is

```math
 k/4+d_m\sqrt k+o(\sqrt k),\qquad
 (d_1,d_2,d_3)=\left(0,\frac1{2\sqrt\pi},\frac3{4\sqrt\pi}\right).
```

The centered counts divided by $`\sqrt{k}`$ converge in
distribution to $`(Z_j-\bar Z)/2`$ for four independent
standard normals and their mean. Their bounded second
moments justify taking expectations of the maximum.
For two normals use the absolute difference. For three
the range equals half the sum of the three pairwise
absolute differences, and symmetry halves its expectation
again. A third answer gives a growing advantage of order
$`\sqrt k`$ bits in total, vanishing per flag. See
[the rate calculation](answer-rate.md) for growing alphabets.

The fourth category cannot simply be used as a fourth
color. At two triples with four answers the class optimum
is **19/16**, below the four-cell count prediction $`5/4`$.
At fixed omissions group the eight orientations at each
triple by the alternative omission. The five groups have
sizes $`2,2,2,1,1`$. Each possible reply tuple guesses a
point in this five-by-five grid. The mean maximum number
of correct coordinates equals one minus the probability
of no match plus the probability of a perfect match.
If four points use four distinct groups on zero, one or
two coordinates, the uncovered mass in units of $`1/64`$
is at least 4, 2 or 1 respectively. The perfect-match
mass is at most 16, 14 or 13. A fourth distinct group
requires a size-one group. Using the same point for both
size-one penalties maximizes the upper bound. Duplicating
a point cannot improve coverage. Thus the mean is at
most $`19/16`$. Four repeated-color targets $`00,11,22,01`$,
using the first best match, attain it.

## Full support and costs

Mix the 96-word preparation with the uniform law on
all 1,000 pair words at weight $`1/100`$. At every survivor
replace the three-target rule by a uniform answer with
weight $`1/100`$. At every pair and answer replace Alice's
choice by the uniform distribution on all legal cut
tuples with weight $`1/100`$. Implement each resulting kernel
with one square root per actual outcome. Every allowed
column has full support. By concavity of conditional
entropy applied three times, the late yield is at least

```math
 (.99)^3\,11/4>2.668 .
```

For any binary policy on this same input give the
preparation mixture indicator to the entropy calculation.
Restoring it costs at most $`h_2(.01)`$. Each survivor has
at most four sites available given the loss. Thus the
binary yield is at most

```math
 .99(5/2)+.01(6)+h_2(.01)<2.616.
```

The separation survives without a single forbidden class
pair or zero response probability. Disclosing a hidden
choice in the physical experiment would require a new
calculation.

For the uniform-name example, in every row the number of
doublet survivors is known from the losses. Each color was
used twice. Each such survivor adds one to log rank and the
number per triple has law $`1+\mathrm{Bin}(2,1/2)`$. On the
deterministic optimum at $`m\le3`$ the Schmidt weights are
flat and the rank is two to the power of this name count
plus the matched count. The four-answer rows on a single
triple are also flat. Repeated-color rows retain one class
bit. Permutation rows retain it only when the reply matches
the loss, giving $`3/4+(1/4)(1/2)=7/8`$ overall.
At three answers the single-triple
leading coefficients in the direct and split constructions
are $`11/30`$ and $`\log_2(3)/8+11/48`$ respectively. Use
[the count probabilities and rank convention](counted.md#two-normalizations),
including rank ten on two survivors in the direct rate.

On one triple 21 public bits suffice for the permutation
filter, two for the first answer, twelve for cuts, three
for sides and seven for losses, besides the count records,
any split notices and concentration. Use $`k`$ times the
nonanswer costs and $`\lceil\log_2 m\rceil`$ answer bits for
a joint selection. Scores may be computed and uncomputed
locally. No entanglement, readout of inaccessible losses,
secret seed or quantum side link is supplied. At any fixed
finite k, repeat independent banks at fixed interior survival.
Take positive slack on supply before forming banks. The
count shortage probability for N parents and frequency
slack $`\epsilon`$ is at most $`\exp(-2N\epsilon^2)`$ per
required category. Discard incomplete banks. On flat
rows the sum of the log ranks concentrates directly.
For unequal weights use Schmidt type concentration and the
[overlap-weighted converse](counted.md#what-repetition-costs).
Send the number of repetitions to infinity before removing
slacks, varying k and then taking the high-loss limit.

[Check the counts](../checks/permutations.py)
