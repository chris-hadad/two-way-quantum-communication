# Two crossings with one disjoint and one intersecting pair of sides

[Damping](README.md) · [Checks](../checks/README.md#feedback)
· [Prices](mixed-prices.md) · [Rows](mixed-rows.md)
· [Changing the weights](mixed-weights.md) · [Equality](mixed-equality.md)

Save two five-site blocks with one survivor each. At each position a
**balanced cut** separates two sites from three. A pair of such cuts
defines 36 **crossing words**. Each word A consists of two unordered
edges, one crossing each cut. Here are two ways to choose the cuts,
specified by their smaller sides.

| Preparing pair | First position | Second position |
| --- | --- | --- |
| 0 | 01 | 01 |
| 1 | 23 | 02 |

The small sides are disjoint in the first position and meet in one
site in the second. Call this the **mixed case**. Four first edges
and three second edges cross both choices, so the lists share 12
words and their union has 60.

**Result.** Take any mixture of the two uniform crossing laws. Even
with a finite stochastic report from Bob and any joint separating
reply from Alice, the best yield is $`\ln6`$ nats per two saved
blocks. Bob can remain silent. If both weights are positive, every
attaining first report is independent of the surviving names.
The same upper bound survives [small changes of all 60 weights](mixed-weights.md).
[Only the original mixtures attain it](mixed-equality.md) in that range.

This completes the comparison with silence for **every mixture of
two uniform balanced crossings** in [this measurement order](first-tests.md#which-measurement-is-being-tested).
There are 100 preparing pairs. Given one small side at a position,
one choice agrees with it, six meet it in one site and three are
disjoint. Counting both orders and dividing by two gives the following
4,950 unordered choices of distinct preparing pairs.

| Relation of the small sides | Count | Argument |
| --- | ---: | --- |
| One cut in common | 900 | [Predict one survivor at a time](disjoint-inputs.md#one-cut-in-common) |
| Meet in one site twice | 1,800 | [Free weights on 63 words](two-crossings.md) |
| Disjoint twice | 450 | [Divide the cost of a shared word](disjoint-inputs.md) |
| One of each | 1,800 | [Choose prices using the whole likelihood](mixed-prices.md) |

Independent site permutations and exchange of positions cover the
last line from the example. Arbitrary weights on its 60 words,
general mixtures of three or more crossings and unrestricted
preparation on 100 words remain outside this result.

## A bound for each first answer

Let $`I_k(A)`$ indicate crossing pair k. Use
$`(t_0,t_1)=(t,1-t)`$ and $`36\pi(A)=\sum_k t_k I_k(A)`$.
Given A the four orientations are equally likely. Write x for the
two survivors and e for the opposite endpoints. Fix Bob's answer s.
Let $`b(x)`$ be its likelihood on the 25 possible x and $`q(r\mid A)`$
the law of Alice's reply at this answer. A history has mass

```math
                 \tfrac14 \pi(A)b(x)q(r\mid A).
```

The reply may depend on both edges but must be the same for all
four orientations. Each word admits 64 of the 225 cut pairs, including
cuts isolating one site. Keep any finer reply labels. Complete both
kernels also on unused inputs. Take one positive square root per
actual outcome, combining contributions to its probability first.

Bob announces the survivor sides. Alice can then identify and send e
from her own pairs. Given e and r the sides were already determined.
The x in that row label distinct Schmidt terms. If their masses are
$`z_x`$ with sum Z, the contribution in nats is

```math
                  \sum_{x:z_x>0}z_x\ln(Z/z_x).
```

An empty row contributes zero. Write $`Y_b`$ for the sum over e and r.
Summing over s gives $`H(X\mid E,S,R)`$ on repetition.

With Bob silent let Alice choose k with probability
$`t_k I_k(A)/(36\pi(A))`$ at a positive word. This posterior reply
requires no access to a hidden mixture index. Given k the word is
uniform on that crossing. At a fixed loss the survivors are uniform
in the box opposite the loss, a product of two sides. Let $`B_k(x)`$
be the physical size of the box containing x for pair k.

We prove for **every nonnegative b** and every legal reply law that

```math
 Y_b\le C_*(b)=
 \frac{1}{144}\sum_{k,A}t_k I_k(A)
             \sum_{x\in A} b(x)\ln B_k(x).
```

Here $`x\in A`$ selects one endpoint per edge. Shared words occur
in both terms on the right. Their mass on the left stays whole.
Summing over answers replaces b by one. The four box sizes are
4, 6, 6 and 9, giving mean log $`\ln6`$. Thus silence attains the
bound. The [next step](mixed-prices.md) is to choose one comparison
valid for all of Alice's replies to a given answer.

## Channel interpretation

Use the [same collection and concentration rules](counted.md#what-repetition-costs)
including failures and the target error condition. Per pair allow
14 bits for the announced permutations, $`\lceil\log_2 |S|\rceil`$
for Bob's first answer, two for the sides and five for the loss names.
Eight bits cover the 225 cut pairs when the reply is just a cut pair,
as in the attaining protocol. For an arbitrary retained reply label
allow $`\lceil\log_2 |R|\rceil`$ bits instead. Merging labels with the
same cuts can only raise the entropy in an upper bound.

The [direct and split rates](experiment.md#rates-and-resources)
use $`y=\ln6/(2\ln2)`$ ebits per saved block at this optimum.
Their high-loss slopes are $`2y/5`$ and $`\log_2(3)/8+y/4`$, about
0.516993 and 0.521241. Both are below the three-rail slope
$`\log_2(3)/3`$. This comparison leaves general channel capacity open.
