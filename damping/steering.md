# A long part can hide a shortfall

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

The goal is to put a survivor into a three-site part more
often without giving away its position. On the [original pair](pool.md) let $`c_i`$ be $`+1`$ at
sites $`0,\ldots,3`$ and $`-1`$ elsewhere. Bob's first local
measurement uses the positive square root and reports $`m=\pm1`$ with effect
$`(1+m u c_i c_j)/2`$ at cell $`(i,j)`$. In a control substitute
$`c_i`$ for the product. For $`u=1/2`$ and two occupied triples
whose signs are both $`++-`$, on report $`+1`$ the five
like-sign hits have probability $`3/19`$ each and the four
others $`1/19`$ each, **given those triples**. On report
$`-1`$ they have $`1/17`$ and $`3/17`$, respectively. The
reports themselves have probabilities $`19/36`$ and $`17/36`$
there. Globally they are fair. Neither lab reads a loss.

## Actual reply and a repair

Alice assigns one of her three occupied sites to a short
part of size two and the others to parts of size three.
She can also steer which unused site joins the short part. On the first axis write $`A,B`$ for the
means of the three signs on each axis of $`S`$. Choose
an occupied representative with sign $`c`$ and an unused
site with sign $`d`$ for the short part. Their weight is

```math
1-wmB[h c+(1-h)d]. \quad\text{(1)}
```

For each pair of sites use its own weight, including when several sites share a sign. Normalize over the 15 possible choices. The sum
is $`15[1-wmB(h-3(1-h)/5)A]`$. Use the uniform law if
this is zero. For the other axis swap the roles of
$`A,B`$ and choose independently given $`S,m`$. For the
control use $`B=1`$ in (1) and the uniform law on the
second axis. The domains are $`0\le u,h\le 1`$ and
$`-1\le w\le1`$. The sign-reversed test uses $`w< 0`$.
Taking $`h=1`$ biases only the occupied representative.
Taking $`h=0`$ biases the unused site alone. A positive
weight on both tries to preserve alternatives under a
swap of the occupied and unused members.

The other two representatives can be placed in either
order, and two of four remaining empty sites go into
the first long part. Take these 12 completions uniformly.
Each resulting ordered partition determines the choices
when $`S`$ is known. Alice uses **one** diagonal Kraus
operator per partition pair with the square root of the
product of these probabilities. She sends only the
partitions. Bob projects onto each pair of parts, reports
the indices and keeps the fine labels. Their measurement
effects sum to identity on every local label, including their
joint use on all 200,704 local pairs. All temporary
work can be coherently uncomputed. No shared seed or
initial Bell pairs are needed.

Condition on the reports. Each compatible word now has
exactly one hit. Alice can reversibly extract the loss
label from her word and the two reported parts. At
fixed loss the probabilities on cells are proportional
to the product of the two instruments' squared
multipliers. Any two of the three original labels
determine the third. The signed reverse information is
$`H(S)-H(E)=H(X\mid E)`$ on each transcript. All values
are nonnegative. An overlap, an empty branch or a zero
amplitude supplies no additional term. The pure ensemble
at fixed losses gives the same upper bound even with
joint PPT continuation, as in [the filling proof](filling.md).
The mean is achievable by reverse hashing. Counting
only how many slots the reported groups contain can
give the wrong answer even about which side of the
physical target a protocol lies on.

## Results in bits per pair

The box column averages the log of the product of the
two reported part sizes. The yield uses the actual
Schmidt probabilities. The crossed mean is the test
in [equation (9)](filling.md#how-far-must-a-repair-go).

| Test and $`(u,w,h)`$ | Box | Yield |
| --- | ---: | ---: |
| No bias (0, 0, 1) | 2.779950 | 2.779950 |
| Joint (0.1, 0.1, 1) | 2.780658 | 2.772907 |
| Opposed (0.1, −0.1, 1) | 2.779242 | 2.771506 |
| Milder reply (0.1, 0.02, 1) | 2.780091 | 2.773475 |
| Joint (0.5, 1, 1) | **2.818152** | **2.461506** |
| One axis (0.5, 1, 1) | 2.863516 | 2.518503 |
| Bias both slots (0.5, 1, 0.5) | 2.797687 | 2.558175 |
| Hard first bit (1, 1, 1) | 2.856353 | 1.812919 |
| Bias only the unused site (1, 1, 0) | 2.779950 | 1.769248 |

The crossed mean is $`4/5`$ whenever $`h=1`$. It is
$`1688945/2082696`$ when both slots are biased and
$`2612/3087`$ when only the unused site is biased.

The repair recovers about $`0.09667`$ ebits at $`u=1/2,w=1`$.
The last row clears the necessary $`0.838732`$ crossed
threshold to these digits and has an even worse yield.
The first bit in this row has the same parity test
as in [the split example](halves.md) but here there is no prior
split of the triples. The one-axis control and every
row in the table miss the actual $`2.817711112\ldots`$
target. The [proof](filling.md) handles every response
with the stated unbiased filling rule.

## Reproduction

Run [the check](../checks/steer.py) with
`python3 -BS checks/steer.py`. The program enumerates the
560 ordered partitions of eight and all their transversals.
It groups by sign multiplicities, preserving the group
index, signs of both lost positions, survivor-group
composition and composition of the short part. Thus
the sign of the unused partner in (1) is fixed for
each possible survivor sign. At a given loss all
candidates of that sign have equal weight. The program
multiplies by their number **after** distinguishing
individual probabilities in the entropy. The masses
use the common denominator $`2\cdot180^2\cdot28224`$
with rational weights relative to uniform partition
selection. It checks the normalization of both
laboratories and the crossed mean separately on the
original sign patterns. For logs, remove powers of two
and expand $`2\mathop{\mathrm{atanh}}\nolimits`$ through degree 45
at argument at most $`1/3`$, with a geometric tail.
Every printed score comes from bounds of width at most
$`2\cdot10^{-18}`$ bits before formatting.
