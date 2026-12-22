# What a discarded label costs on four flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

On the [tetracode input](error-directions.md), Bob can combine two
noisy answers before measuring them or measure both labels separately
and erase the distinction. Alice hears the same three possible
messages in either case. Even with her response optimized anew,
the second procedure costs **.03672700 ebit per four flags**.

Another change keeps all four messages. Alice can make a row of
forty survivor words exactly flat and then remove one word from it.
The [deletion](#from-forty-to-thirty-nine) costs .00022005 ebit
after counting every affected orientation. The resulting protocol
still beats the best ternary report by **.06576298 ebit**.

[The four reports](#the-four-reports) ·
[All mergers](#all-fifteen-partitions) ·
[The mixed rows](#the-erased-pair) ·
[Full support](#full-support) · [Costs](#costs-and-reproduction)

## The four reports

Use the same 368 pair words as in
[Appendix L of the record](../paper/record.pdf). Write the survivor
colors as $`U=b+\delta e_j`$, with b the nearest codeword, j
the position of the error and $`\delta=\pm1`$. Positions and
answer labels run from 0 to 3. A center b is **marked** when
$`b_2=0`$.

* **Canonical.** Report j.
* **Switched.** On marked centers with $`j<2`$ report $`1-j`$.
  Elsewhere report j. The program calls this case `sharp`.
* **Noisy.** Where the switched rule changes j, give j and
  $`1-j`$ with probability one half each. Elsewhere report j.
* **Positive.** Give j with probability $`13/16`$ and each
  other answer with probability $`1/16`$.

Use one positive square root per actual outcome, without an
earlier measurement of the center, the error or a random seed.
Complete unused survivor columns with a fixed answer and unused
pair columns with cuts isolating the lesser site in each pair.
All logarithms for rates and entropies below are base two.

The table gives ebits per **four** flags on repetition and the
two [high-loss slopes](counted.md#two-normalizations), rounded.
The bit and ternary rows allow both laboratories to redesign their
rules within the indicated alphabet. The other rows fix Bob's
measurement and optimize Alice's reply over all legal site cuts.
In the last two rows the visible groups are 01, 2 and 3.

| Bob's measurement | Late optimum | Direct slope | Split slope |
| --- | ---: | ---: | ---: |
| Omit | 2.51497500 | .25149750 | .35530625 |
| Best bit | 2.63997500 | .26399750 | .36311875 |
| Best ternary | 2.76497500 | .27649750 | .37093125 |
| Canonical | 2.88997500 | .28899750 | .37874375 |
| Switched | 2.80664167 | .28066417 | .37353542 |
| Noisy | 2.84122813 | .28412281 | .37569707 |
| Positive | 2.79622500 | .27962250 | .37288438 |
| Noisy, merge 01 coherently | 2.76497500 | .27649750 | .37093125 |
| Noisy, read and erase within 01 | 2.72824800 | .27282480 | .36863581 |

With **compulsory early choice** Alice must use one response
law at each pair word, regardless of Bob's answer. The optimum
is $`C+1/8=2.51497500\ldots`$ for every fixed report above and
every partition below. Here $`C=(4+2\log_2 3)/3`$ is the name
entropy. Removing Bob's measurement gives an upper bound. To
attain it while keeping the measurement, always target direction
2 uniformly. On that direction the two alternatives at every
loss have identical fine answer distributions, so even a copy
of the finer label costs nothing there.

## All fifteen partitions

A partition of the four labels specifies the visible answer G.
For a coherent merger use the diagonal entry

```math
 \sqrt{B_G(x)},\qquad B_G(x)=\sum_{s\in G} b_s(x).
```

For erasure use the individual entries $`\sqrt{b_s(x)}`$ first,
keeping only the group G available to the laboratories. Alice
may condition on G. The fifteen partitions consist of one with
four singletons, six with one pair, three with two pairs, four
with a triple and one with all labels together.

For the optimized late yield, **add C once** and then add one
entry per group from the table. Entries already include the
probability of the group. Here $`L=\log_2(4/3)`$ and
$`\gamma=.11855203553608\ldots`$ is defined below.

| Rule and visible group | Coherent | Read and erase |
| --- | ---: | ---: |
| Canonical, any G | $`1/8`$ | $`1/8`$ |
| Positive, group of size k | $`(12+k)/128`$ | $`(12+k)/128`$ |
| Switched or noisy, G contains 2 or 3 | $`1/8`$ | $`1/8`$ |
| Switched, singleton 0 or 1 | $`2/24`$ | $`2/24`$ |
| Noisy, singleton 0 or 1 | $`(2+L)/24`$ | $`(2+L)/24`$ |
| Switched, pair 01 | $`1/8`$ | $`2/24`$ |
| Noisy, pair 01 | $`1/8`$ | $`(2+\gamma)/24`$ |

For example every ternary merger of the positive rule earns
$`C+5/16`$. A new three-answer measurement earns $`C+3/8`$.
Its binary counterpart earns $`C+1/4`$, compared with
$`C+7/32`$ for each binary merger of the positive rule.

To prove the entries, recall the
[one-answer bound](error-directions.md#one-eighth-per-answer).
If the largest group likelihood is w, the same sum bounds its
color contribution by $`w/8`$. Targeting a direction in G
attains this for canonical and positive, since the distribution
of the fine label is determined by the error position at the
loss. For switched and noisy, target 2 or 3 whenever available.
For a coherent pair 01 either direction in the pair has full
group likelihood. These choices use the uniform neighbor reply.

## A singleton at zero or one

For the remaining singleton s the wrong direction $`1-s`$ can
give the label only at marked centers. Every line of direction
0 or 1 contains just one such center. Two alternatives therefore
cannot both arrive from that wrong direction.

On each line of direction s call the marked vertex A and the
two others B vertices. At A the likelihood is $`\alpha`$, zero
for switched and one half for noisy. At both B vertices it is
one. Suppress the factor $`1/144`$ from the
[two-alternative calculation](error-directions.md#one-eighth-per-answer).
On an A–B edge let $`x=q_{AB}`$ be Alice's probability of choosing
it at omission A and $`y=q_{BA}`$ the reverse probability. The
two row weights are x and $`\alpha y`$, because the survivor
is centered at the opposite vertex. Write

```math
 G_2(x,z)=(x+z)h_2(x/(x+z)),\qquad G_2(0,0)=0.
```

For switched, only the B–B edge earns anything. Both B vertices
can choose each other with certainty, giving two units per line
and sign. For noisy, concavity gives the tangent bound

```math
 G_2(x,y/2)\le Lx+y
```

at $`x=1/2,\ y=1/3`$. A B–B edge always earns at most the sum
of its two reply probabilities. Thus the whole line earns at
most $`2+L`$. Let A choose uniformly and each B choose A with
probability one third, giving the rest to the other B. Both
bounds are attained. There are three lines and two signs, so
the total factor is $`6/144=1/24`$.

## The erased pair

At a visible group G, a purification of the erased record has
the following unit vector at survivor x whenever $`B_G(x)>0`$.

```math
 z_x=(\sqrt{b_s(x)/B_G(x)}:s\in G).
```

After the [side and loss messages](counted.md#what-each-lab-can-do),
write p for the conditional diagonal probabilities in one row.
The paired state of the laboratories is maximally correlated.
Each marginal has entropy $`H(p)`$. Its joint entropy equals
the entropy of $`\rho=\sum_x p_x|z_x\rangle\langle z_x|`$.
The exact row yield is therefore

```math
 H(p)-S(\rho).
```

[One-way hashing and the separable comparison](grid-rows.md#erased-labels)
give matching lower and upper bounds on repetition. The same
[name table identity](error-directions.md#keeping-the-site-names)
works with this quantum register included alongside the classical
record. Indeed the row expression is the conditional entropy of a
classical survivor given its pure conditional record. The register
depends only on the physical inputs and visible outcome. The chain
rule still applies and strong subadditivity permits pooling extra
cut distinctions. Color replies lift with zero name penalty.

For the visible pair 01, each line in either direction 0 or 1
again has one A and two B vertices. On a B–B edge the erased
vectors coincide. On an A–B edge they are orthogonal for switched,
giving zero. For noisy their squared overlap is one half. The two
eigenvalues of the unnormalized record and the resulting contribution
in the same units as above are

```math
 \lambda_\pm=\frac{x+y\pm\sqrt{x^2+y^2}}2,
```

```math
 P(x,y)=-x\log_2 x-y\log_2 y+
       \sum_{\pm}\lambda_\pm\log_2\lambda_\pm .
```

Use zero for a zero mass times its logarithm. The function P is
homogeneous and concave by conditional entropy. Choose y with
$`P_y(1/2,y)=1`$ and put $`\gamma=P_x(1/2,y)`$. Its tangent gives

```math
 P(x',y')\le\gamma x'+y'.
```

The derivative crosses one between
$`103371940734024214/10^{18}`$ and
$`103371940734024215/10^{18}`$. Crucially, the coefficient of
each marked vertex is the **same in both directions**. A reply
row can spend its unit of probability across the two directions
only once. The three marked vertices and six others therefore
give at most $`3\gamma+6`$ per sign. Target direction zero
throughout, with A choosing uniformly, each B giving y to A
and the rest to the other B. This attains $`(2+\gamma)/24`$
after summing both signs. For switched the same argument sets
the coefficient of A to zero and B always chooses B.

There is a similar distinction even for the canonical report.
If Bob reads the first color and then computes J, supplying
the extra color to Alice gives the
[disjoint upper bound](error-directions.md#when-a-position-can-be-queried-only-once)
of $`C+1/8`$. Discarding the extra color gives the same value.
Always targeting direction zero attains it because both alternatives
have the same first color there. A single projection for J
preserves the other three eighths too.

## From forty to thirty-nine

Return to the four **unmerged noisy** answers and their optimal
late replies. The [example row](error-directions.md#two-survivors-at-one-loss)
has rank 40, with two different weights. We can flatten it and
then delete one specific survivor by changing only Alice's
response on answer 3. Below, omission and reply strings give
colors. Losses, survivors and pairs use site names.

1. At omission 0000 on the edge to 2210 replace the old probability
   $`1/2`$ of reply 1121 by $`1/18`$ for 1121 and $`4/9`$ for
   1122. These cuts differ only at the common position.
2. At omission 2210 on the reverse edge move the whole probability
   $`1/2`$ from 1121 to 1122 on the **single pair word**
   $`(03,03,04,13)`$. Apply the same change to every orientation
   at this answer. Alice sees neither the actual survivor nor
   the loss.

At reply 1121 and loss $`(3,3,4,t)`$ the first change gives the
flat survivor set

```math
 G_t=\left(\{0,1,2\}^2\times\{0,1\}
       \ \cup\ \{4\}^2\times\{2,3\}\right)\times B_t,
```

```math
 B_1=B_2=\{3,4\},\qquad B_3=B_4=\{1,2\}.
```

The first box has 36 words from omission 2210, with 72 possible
name assignments to the pairs. The second has four from omission
0000, with eight assignments. Each word now has the same
unconditional mass,

```math
 \frac{1/2}{144\cdot72}
 =\frac{1/18}{144\cdot8}
 =\frac1{20736}.
```

Step 2 removes exactly $`(0,0,0,4-t)`$ for t equal to 1 or 3.
The rows at 2 and 4 remain flat of rank 40. The four transferred
histories change eight rows in total.

| Losses | Reply 1121 | Reply 1122 |
| --- | --- | --- |
| 3341 and 3343 | Flat rank 40 becomes flat rank 39 | Rank 4 becomes rank 5 with weights $`(8,8,8,8,1)/33`$ |
| 0001 and 0003 | Rank 2 becomes rank 1 | A new rank 1 row appears |

No mass is thrown away. All sixteen orientations of each affected
input enter the calculation with their actual answers. The table
gives total probability on **flat** rows of each indicated rank,
and the full yield in ebits per four flags.

| Noisy reply | Histories | Rows | Flat 39 | Flat 40 | Yield |
| --- | ---: | ---: | ---: | ---: | ---: |
| Optimized | 14,080 | 2,064 | 0 | 0 | 2.841228125421 |
| Step 1 | 14,112 | 2,076 | 0 | $`5/648`$ | 2.830958029692 |
| Both steps | 14,112 | 2,078 | $`13/3456`$ | $`5/1296`$ | 2.830737984233 |

Including unequal rows, the final probability of rank 39 is
$`77/3456`$. The largest rank is 48. Each answer still has mass
one quarter. The four contributions are .698120312590 twice,
.722493750120 and .712003608933. Step 2 alone raises the mean
log rank from 2.991869047152 to 2.992243004509 while **reducing**
the yield. One can check this by weighting the logarithms of
the ranks in the printed rank distributions. The modified
responses give attainable values. Only the first row optimizes
the reply for this noisy measurement.

## Full support

The advantage survives even if every pair word, answer and
legal cut has positive probability. Mix the pair law with the
uniform law on all 10,000 pair words, the noisy likelihood with
uniform on the four answers, and the final reply with uniform
on all $`8^4`$ tuples of separating cuts for that input. Use
weight $`\epsilon=10^{-4}`$ in each mixture. Implement each
resulting kernel directly with one square root per outcome.

Let $`Y_d`$ denote the yield after both steps above. Conditional entropy
is concave in each separate mixture, so the new yield is at least

```math
 (1-\epsilon)^3Y_d>2.82988884.
```

For any ternary strategy on the same new preparation, conditioning
on the prior mixture label costs at most $`h_2(\epsilon)`$.
On the original input apply the exact ternary bound. On the
uniform part each loss permits at most $`4^4`$ survivors. Thus
the new ternary optimum is at most

```math
 (1-\epsilon)(C+3/8)+8\epsilon+h_2(\epsilon)
 <2.76697154 .
```

The exact flat rows above concern the sparse preparation.
[Appendix L](../paper/record.pdf) also gives a gap exceeding
one tenth of a bit by mixing the canonical four-answer rule
directly, without requiring the deletion.

## Costs and reproduction

Each group of four flags can use 28 public bits for the
preparation permutation, two for four first answers or four
for twelve transcripts, sixteen for the cuts, four for the
sides and ten for the recovered losses. These are sufficient
lengths in addition to count, split and concentration records.
For the deletion the yield per flag is .707684496058, with
direct and split slopes .283073798423 and .375041436605.
Both fall below the three-rail slope $`\log_2(3)/3`$.

For a finite check take $`10^8`$ collected groups and request
281,000,000 Bell pairs. In all three noisy stages the smallest
positive conditional Schmidt probability is $`1/72>2^{-9}`$.
The independent surprises on repetition lie in $`[0,9]`$ bits
with mean above 2.83073798 per group. The bounded-sum inequality
puts the expected mass of product probabilities above
$`2^{-281000001}`$ below $`e^{-1061}`$. As in the
[concentration argument](counted.md#what-repetition-costs),
abort if this mass exceeds half or projection selects it. On
success the remaining normalized probabilities are at most
$`2^{-281000000}`$. A product fallback gives trace norm error
at most $`4e^{-1061}`$ plus twice the collection failure
probability. This finite estimate uses pure rows only.

From the supplement root run

```sh
python3 -BS checks/tetracode.py --full
python3 -BS checks/transcripts.py
```

The [site calculation](../checks/tetracode.py) checks all
$`4\cdot15\cdot2\cdot2=240`$ choices of rule, partition,
readout and timing. It sums integer masses for each actual
answer, cut and loss. It checks the deletion word by word.
The [transcript calculation](../checks/transcripts.py) verifies
the separate exposed protocols.

Logarithms and square roots use 80-digit decimal arithmetic.
The nonconstant erased vectors have squared overlap zero or
one half. With integer masses below $`10^{26}`$ the smaller
positive normalized eigenvalue is at least $`1/(4\cdot10^{26})`$
by the determinant bound, leaving more than 50 significant
digits after the subtraction in the square root formula. The
derivative tests at the bracket endpoints have margins above
$`10^{-19}`$ and the change in the other derivative is below
$`10^{-18}`$. The replay uses the lower endpoint as a rational
reply and compares totals to within $`10^{-18}`$ ebit. The
analytical optimum uses the root between the endpoints.

[The error position](error-directions.md) · [Four answers](four-answers.md)
· [Physical model and rates](counted.md)
