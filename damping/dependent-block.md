# A block of sites can be arbitrarily dependent

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

With at most four first answers at 27 flags, **15 sites can share
any joint distribution** in each survivor box, provided that
block and the other twelve
individual names are independent as a collection. Even then the
leading rate falls short of three rails. At 25 flags the block
can contain 14 sites.

The key is to assign a single integer to the entire block on
each choice of its survivor sides. We need that integer to
work no matter which sides are selected outside. Two scales
differing by a factor of two cannot both give a large score.
That observation puts a common integer within reach, even for
a probability vector with millions of entries.

## The condition and the lengths

Use the [ordered five-site experiment](counted.md#what-each-lab-can-do)
at one public preparation. The word A of unordered pairs has
joint law p. Orient the pairs independently and fairly to give
the survivor X and the opposite endpoints E. Bob reports S
from X, with a finite alphabet and likelihoods summing to one
on every word. Alice makes one joint reply R from A and S,
separating each pair with either cut shape. Her probabilities
stay unchanged under all reversals at fixed A and S. Complete
unused inputs, use one positive square root per actual outcome
and retain the probabilities of all branches.

The report may have more than four answers. Require only

```math
                  J=\sum_s\max_x b_s(x)\le4 ,
```

where $`b_s(x)`$ is the likelihood and the maximum includes
unused words. For each s and each reply of positive mass use
the [pair law before applying the likelihood](rounded-masks.md#which-distribution-to-test)

```math
 Q(a)=\frac{p(a)q_s(r\mid a)}{\sum_{a'}p(a')q_s(r\mid a')}.
```

Here $`q_s(r\mid a)`$ is Alice's reply probability. For this Q
choose a block of at most the indicated size. For **every**
choice of one side of each cut, read the endpoint names on the
chosen sides. Under Q the block of selected names and the
individual selected names outside must be independent as a
collection. The block may depend on s and r. Inside it the law
is arbitrary. Outside, the individual laws can have any bias.
The two endpoints of a pair need not be independent.

Under these hypotheses the following lengths have a strict
deficit in nats.

```math
     \boxed{\Delta=n\ln(5/2)-H(X\mid E,S,R)>.000782 n .}
```

| Flags | Block size | Flags | Block size |
| ---: | ---: | ---: | ---: |
| 12 | 2 | 23 | 11 |
| 14 | 4 | 24 | 2 |
| 15 | 3 | 25 | 14 |
| 16 | 5 | 26 | 2 |
| 17 | 4 | 27 | 15 |
| 18 | 6 | 29 | 13 |
| 19 | 2 | 31 | 9 |
| 20 | 5 | 32 | 2 |
| 21 | 7 | 33 | 2 |
| 22 | 4 | 34 | 12 |

The [general four-answer theorem](four-answers.md) holds at
every length. The [short-length proofs](reversals.md) allow arbitrary
joint preparations and replies with four labels. The table here gives
a separate conditional deficit above .000782 nats per flag and allows
any finite alphabet with J at most four. It also checks the two longer
lengths by this method. A [leading tie](counted.md#two-normalizations)
would require less than .000781 deficit per flag.

## One rank for any finite probability vector

Write $`\phi(t)=t e^{1-t}`$ and $`c_*=.946`$. For a probability
vector p with at most M entries, there exists an integer
$`1\le k\le M`$ such that **for every positive t**

```math
        F(t)=\sum_{i:p_i>0}p_i\phi(t/p_i)
                      \le\max(c_*,\phi(kt)).
```

Call a scale t active when $`F(t)>c_*`$. At any such t it
suffices by the [two-line comparison](rounded-masks.md#two-lines-for-the-count)
that

```math
 \#\{i:p_i>.45t\}\le k\le\#\{i:p_i\ge.225t\}.
```

To see the new thresholds, take the roots of $`\phi(h)=c_*`$.
They lie between .70 and 1.375. For the lower count, use
$`\phi(1/.45) < .70 c_*`$. For the upper count, the tangent
comparison at $`x=.225h`$ is

```math
               e^{h-1/.225}\le 1-h+.225h^2 .
```

The left side increases and the right side decreases up to
1.375, where the check passes. Convexity through $`h/2`$ and
concavity thereafter give the rest of the tangent comparison
just as for the two lines with floor .935.

For $`u\ge2v>0`$ we have

```math
                   \phi(u)+\phi(v) < 1.887 < 2c_* .
```

Indeed for $`v\le1/2`$ use $`\phi(1/2)+1`$ and for
$`v\ge1`$ use $`1+\phi(2)`$. In between it suffices to bound
$`\phi(2v)+\phi(v)`$ on 512 closed intervals. The
[checker](../checks/rounded_blocks.py) uses the [directed
exponential grid](rounded-masks.md#checking-the-continuous-inequalities)
for these bounds and a degree-30 Taylor upper bound for the
negative exponential in the tangent comparison. Its next-order
remainder is negative.

Average the two-scale inequality under p. No two active scales
have ratio at least two. Consequently the lower count at **any**
active scale is at most the upper count at **every** active scale,
since $`.45=2(.225)`$. Each upper count is at least one. Otherwise
every argument $`t/p_i`$ on the support would exceed $`1/.225`$,
where $`\phi`$ is below the floor. Choose k at least one between
the extreme counts. With no active scales take one. This proves
the claim for arbitrary finite p.

## Combining the block and the individual names

Use the [loss-row comparison](rounded-masks.md#keep-the-entropy-correction-on-each-loss-row).
Put $`D=(5/2)^n`$, choose $`\lambda,f`$ from `ROWS` in
[the block check](../checks/rounded_blocks.py), and write

```math
 c_n=\lambda e^{1-f-\lambda}>c_*,\qquad
 W(v)=[f+\lambda+\ln v-\lambda v]_+ .
```

In a given orientation of the block use its Q marginal on
the selected sides. This distribution is the same for every
choice of the outside sides. Its rank from the preceding claim
is at most the size of its box of words.

On a loss row let T be the Q marginal of the whole survivor
word on the corresponding orientation. Let K be the product
of the block rank and the [rounded individual sizes](rounded-masks.md#one-integer-for-every-scale).
In the sum below first apply the affine inequality to the
individual sites, one at a time. Their slopes lie in the unit
interval. Their floor .935 is less than $`c_*`$. Finally apply
the common rank inequality to the one remaining block. This gives

```math
       \sum_{x:T(x)>0} T(x)\phi(t/T(x))
                    \le \max(c_n,\phi(tK)) .
```

Take $`t=\lambda/D`$. Since K is fixed on the row, the ratio
$`B_E`$ of the loss-row comparison is at most one. It follows
that with $`V=K/D`$ we have

```math
                    \Delta\ge f-\mathrm{𝔼}W(V).
```

This inequality uses only the row argument. The orientations
will be counted separately for each answer below.

## Earlier pairs and impossible predictions

One may first use [an adaptive sequence](rounded-masks.md#depending-on-earlier-pairs)
with conditional endpoint marginals uniform on their supports.
At each stop apply the block condition on the remaining sites
given the recovered pair prefix. The site choices and block use
the reply, the answer and earlier pairs, with no dependence on
orientation bits at a fixed pair word. This includes arbitrary
conditional joint laws on the entire remaining block after
such a prefix. If the prefix size product is $`K_0`$, the
conditional comparison on the rest uses $`t=\lambda K_0/D`$.

Another option is to predict first the block marginal, then
the outside names sequentially in a fixed order for this stop.
At each such site and side require one integer fitting that
side and one slope in the affine inequality, common to all
preceding pair paths after the stop, including the block.
For a fixed survivor word sum the compatible probabilities
divided by the forecast from the end of this sequence first,
then over the block, then the uniform prefix. Each stage gives
at most one by normalization as in the loss-row proof.

A forecast can predict a pair word of zero Q probability on a
real loss row. Where that happens matters.

* **During the initial uniform sequence**, if the pair prefix
  becomes impossible before the block opens, it may continue
  deterministically with all remaining integers one.
* **Once the block forecast has begun**, keep the common suffix
  integers and slopes along every forecast path. Copy the
  distribution from a positive path at this stop whenever a
  conditional transition is undefined. Such a path exists by
  positivity at the stop. This preserves the common coefficients
  needed to sum backwards across the block predictions.

For a check, take twelve sites. On nine uniform prefix sites
use selected product $`4^4 3^4`$, including a deterministic site.
Use a two-site block with one fixed pair and two disjoint
choices on the other site of probabilities $`2/3,1/3`$. End
with a uniform two-name side. Fix a loss making the less likely
block choice impossible. A deterministic continuation just on
that choice would give three equiprobable forecast continuations
of the prefix.

Put $`t=.932\cdot4^4 3^4/(5/2)^{12}`$ and
$`C(y)=\max(c_n,\phi(y))`$. Under that replacement the conditional
mean ratio would be

```math
 \frac{\phi(3t)}3\left(\frac1{C(kt)}+\frac2{C(2kt)}\right)>1.03
```

for **every** block rank from one through sixteen. The checker
verifies all sixteen failures. The common-coefficient rule
avoids this error.

## Counting each answer separately

Replace the likelihood in the expectation of the nonnegative
reward by its global maximum for that answer. Since $`J\le4`$,
it suffices to bound the fair mean of W at every fixed pair word
and candidate reply by strictly less than $`(f-.000782n)/4`$.
The actual probabilities outside that term are unchanged.

Let r now denote the tabulated block size. If the block is
smaller, pad it with individual sites, including earlier sites
if necessary. At a fixed pair word and reply the block is
chosen before the orientations. Multiplying by the additional
selected sizes still gives an integer at most the product of
the selected side sizes. It depends only on bits inside the
enlarged block.

Outside it let k sites have sizes $`(3,2)`$, j have $`(4,1)`$
and $`h=n-r-k-j`$ have smaller pairs. On the first $`k+j`$
sites the product y has multiplicities

```math
 y=2^{k-i+2v}3^i,\qquad w_y=\binom ki\binom jv
```

for $`0\le i\le k`$ and $`0\le v\le j`$. With $`q=\lambda/D`$,
the reward sum at a fixed remaining product z is

```math
       L(z)=\sum_y w_y[f+\lambda+\ln(yz/D)-qyz]_+ .
```

Let M be the block box size at the current orientation and u
the product on the h smaller sites. Their combined integer
is at most $`X=Mu`$. It is fixed when we average over the
first $`k+j`$ bits. Bound the sum by the maximum of L over
$`0 < z\le X`$. For a block of size two with $`h=0`$, use
the integer maximum on $`1,\ldots,M`$ instead. Both bounds
increase weakly with the upper limit for this fixed histogram.

## Finding the maximum without sampling

For the continuous maximum check zero, the value at X and
a finite list of stationary values. At a positive interior
maximum the strictly positive terms form a consecutive interval
of y values. Its largest is less than twice its smallest, since
$`\phi(qyz)>c_n>.946`$ forces $`.70 < qyz < 1.375`$.
Keep just those terms. Their unclipped sum lies below or
equals L everywhere and agrees there, so also has a maximum
there. This works even if a discarded term is exactly at its
clipping point.

For a candidate interval put $`A=\sum w_y`$ and $`B=\sum w_y y`$.
The stationary point and the value of the unclipped sum are

```math
          z_*=\frac{A}{qB},\qquad
          A(f+\lambda-1-\ln(\lambda B/A))+\sum w_y\ln y .
```

Enumerate all the indicated intervals. At integer X admit the
value when $`\lceil z_*\rceil\le X`$.

Among the smaller sites count d of type $`(3,1)`$. Enlarge the
other smaller pairs to $`(2,2)`$. This raises the upper limit
weakly while leaving the first $`k+j`$ sites fixed. Sum over
orientations for every d and every number of singleton cuts
in the block. At each step multiply the upper limit by each
possible size in turn. The enlarged sites contribute an exact
factor $`2^{h-d}`$. The result is a sum over $`2^n`$ orientations.
Compare four times the sum to $`2^n(f-.000782n)`$.

## Reproducing the comparison

From the `checks` directory run

```sh
python3 -BS rounding.py
python3 -BS rounded_counts.py
python3 -BS rounded_blocks.py
```

All 167,344 shape tests pass. The smallest per-flag bound,
rounded down in billionths, is 782,215 at 31 flags. In the
[block program](../checks/rounded_blocks.py), `ROWS` gives
n, r, $`\lambda`$ in thousandths and f in millionths. Rewards
round up in units of $`10^{-18}`$. The [cube arithmetic](../checks/cube_masks.py)
supplies the endpoints for the logarithms of 2, 3 and 5.
For other logarithms scale by integer powers of two to $`[1,2)`$.
Round down the first fifteen positive terms of the odd series in
$`(x-1)/(x+1)`$. Taking the reciprocal argument gives an upper
bound. For the floor use Taylor through degree 20 with error
at most $`2/21!`$ for $`\exp(f+\lambda-1)`$.

A direct twelve-site check gives the same worst bound rounded
down to 832,736 billionths per flag. Build the 1,024-orientation
histogram for each multiset of ten ordinary pairs, using all
six possible shapes. For each of the three block shapes try
every integer from one through the box size on that full
histogram. These 9,009 tests use no stationary points, real
scales or recursive sums of envelopes.

Why keep all six shapes? In the direct calculation enlarging
an ordinary pair changes the histogram itself. With nine ordinary
$`(4,1)`$ sites and two such block cuts, replacing the last
ordinary $`(1,1)`$ by $`(2,2)`$ **lowers** the direct sum by
more than .8. The program checks the decrease with two-sided
bounds. Monotonicity in the upper limit holds at a fixed
histogram.

[Four answers](four-answers.md) · [The orientation cube](orientation-cube.md)
· [Rounding biased predictions](rounded-masks.md)
