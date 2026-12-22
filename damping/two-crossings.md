# A free choice of 63 weights and a rigid optimum

[Research home](../README.md) · [Amplitude damping](README.md) · [Mixtures of two crossing designs](../contents.md#mixtures-of-two-crossing-designs) · [Checks](../checks/README.md#changing-the-preparation)

[All mixtures of two designs](mixed-inputs.md) · [Disjoint small sides](disjoint-inputs.md)

[The experiment](first-tests.md) · [The row inequality](row-certificate.md)
· [Check the numbers](../checks/README.md#changing-the-preparation)

For two saved blocks, try the following way to give Bob something
useful to measure. Alice can arrange that either of two very different
pairs of cuts would work, depending on which sites are occupied.
Bob might have information about that choice. Alice can vary the
weights to exploit it. Can they beat the best yield with Bob silent?

At each position use sites 0 through 4. Consider these two cut pairs,
written by their smaller sides.

| Cut pair | First position | Second position |
| --- | --- | --- |
| One | 01 | 01 |
| Two | 02 | 02 |

A cut separates an occupied edge if one site is on each side.
A word A of two edges **crosses** a cut pair if both edges are
separated. Each pair of cuts has 36 crossings. At one position
just three edges cross both cuts, namely 03, 04 and 12. This
gives nine common words and **63 words in the union**.

**Result.** Allow any probabilities on the union, including zeros.
Bob may make any stochastic first report with a finite number of
answers. Alice may respond with **any** separating cuts, including
cuts with a singleton. The largest yield on repetition is
$`\ln 6`$ nats per two saved blocks. The only preparations attaining
it are mixtures of the two uniform crossing laws. If both weights
are positive, every attaining first report is independent of the
surviving names.

This applies after independent permutations of the sites at the two
positions, giving 1,800 different supports. The small sides must
intersect in one site on each axis. The probabilities need not depend
just on which cuts work. We have not settled free preparation on all
100 words.

## Keeping the full physical law

Use [one filter per actual result](counted.md#what-each-lab-can-do).
Write x for the surviving sites and e for the two opposite sites.
Take one law $`\pi`$ on A, with all four orientations equally
likely. For a first answer s and reply r the history has mass

```math
            \tfrac14\pi(A)b_s(x)q_s(r\mid A).
```

Use the same reply probabilities on every orientation at given
A and s. At each A there are 64 legal replies among 225.
Complete both kernels even on unused inputs. Bob sends his sides,
Alice discloses the opposite names and the yield is the average
conditional entropy of x given e,s,r. In particular, the contribution
of a row with masses $`z_i`$ and total Z is

```math
         \sum_{i:z_i>0}z_i\ln(Z/z_i).
```

Actual mass is included. Use the [same repetition, failure and
error rules](counted.md#what-repetition-costs) in each public
setting. No information about a mixture component is available
to either laboratory.

For the lower bound take a mixture of uniform crossings. At A
Alice selects a covering pair of cuts in proportion to its
contribution to that word. She can implement this stochastic reply
without measuring any mixture index. Given the reply the crossing
is uniform. At each orientation the survivor is uniform in its
box given the loss. The four log sizes average to $`\ln6`$.
Bob need make no first measurement.

## Four representative tables

Give the sites four colors, namely the singletons 0, 1, 2 and
the doublet 34. No occupied edge joins two sites of one color.
Use i,l for the survivor and opposite color words. Let $`m_i`$
count site words with color i. An occupied color word a is a
pair of edges of colors. Its multiplicity $`m_a=m_i m_l`$
is independent of orientation. There are 28 possible a.

Let T choose one representative per color and position, uniformly
and independently. There are four tables. Write $`T_i,T_a`$ for
the corresponding physical words. **Weight the color experiment at
that table** by

```math
                    p_T(a)=m_a\pi(T_a).
```

The total mass may differ between tables. It averages to one.
The tables only evaluate a sum in the proof. If one instead used
the same law of colors on every table one could lose the dependence
between occupied sites and colors.

Fix one likelihood b and the associated replies. At T evaluate both
kernels on its representatives. Restrict each reply to those sites,
merging equal restrictions into one color cut pair. Let
$`Y_{T,b}`$ be the resulting color yield including mass. Then the
physical yield on this answer obeys

```math
 \begin{aligned}
 Y_b &\le 𝔼_T Y_{T,b}\\
     &\quad+\tfrac14\sum_A\pi(A)\sum_{x\in A}
                      b(x)\ln m_{\mathrm{col}(x)} .
 \end{aligned}
```

To prove this, keep the original reply names first. Write
$`\phi(u)=u\ln u`$ with value zero at zero. The entropy is a sum
of row terms minus a sum of cell terms, each using this function.
A site entry of mass u contributes $`m_i m_l u`$ at a fraction
$`1/(m_i m_l)`$ of the tables. Thus its mean cell term is
$`\phi(u)+u\ln(m_i m_l)`$. For a physical loss v of color l
let $`Z_T`$ be the color row total with that reply. The original
row mass is $`𝔼[Z_T\mid T_l=v]/m_l`$. Jensen's inequality gives
a mean row term at least the original row term plus the row mass
times $`\ln m_l`$, summed over v. The loss terms cancel. Merging
reply names at each T can only increase entropy.

## An exact budget at each word

Here is where the [separate certificate](row-certificate.md)
enters. For each a and each survivor color word j it provides a
strictly positive number $`H_{a,j}`$. At a fixed loss and reply
let D be the whole opposite color box. For a possible survivor i
let $`a_i`$ be its pair word with that loss. Write
$`u_i=p_T(a_i)q(r\mid a_i)/4`$ with the restricted reply kernel.
The certificate bounds the row entropy of
$`z_i=u_i b(T_i)`$ by

```math
              \sum_{i:u_i>0}u_i\sum_{j\in D}H_{a_i,j} b(T_j).
```

It allows **arbitrary** pre-measurement masses u.
At a fixed a and r the four orientations give four boxes partitioning
the 16 survivor words. Summing over the reply probabilities now
removes r. Thus the whole answer costs at most

```math
 \frac14 𝔼_T\sum_a p_T(a)
 \left[\sum_j H_{a,j}b(T_j)+\sum_{i\in a}b(T_i)\ln m_i\right].
```

Sum the answers. Every likelihood factor becomes one. For each a
choose either of the two original cut pairs it crosses. On each of
its four boxes D, with i the corner in D, the certificate gives

```math
       \sum_{j\in D}H_{a,j}=\ln(M/m_i),\qquad
       M=\sum_{j\in D}m_j .
```

After adding the name cost the four terms are the logs of 4, 6,
6 and 9, in some order. Their mean is $`\ln6`$ separately on
**every** word. This proves the upper bound.

## Why only the two uniform crossings can be mixed

Equality requires all the row bounds to be tight at every table
of positive mass. Normalize such a table temporarily. Take a
likelihood b that is positive somewhere on this table and any
restricted reply r with positive mass **before** multiplying by b.
For each r box D meeting the support of b, take the corner in D
of any word using r. Its contribution to the row bound is strictly
positive. The row must therefore be nonempty.

The [row equality test](row-certificate.md#equality-in-a-row) forces
the positive cells to be one whole box of one of the two covering
cut pairs, with b constant there. Any further positive b inside D
would incur a strictly positive unused payment. So would a positive
pre-measurement mass at a zero cell in that row. Consequently the
support of b inside D is exactly that covering box. Every word
using r crosses its covering cut pair.

Every box of the first covering partition meets every box of
the second in one color word. Disjoint boxes cannot come from
different partitions. Thus b is constant on the four boxes of
one partition, including any zero boxes. If different replies
ever require different partitions, this already forces b constant
everywhere. There are now two possibilities.

* **Some likelihood varies on the table.** All words of positive
  mass cross the same covering cut pair, since every word uses
  some reply before multiplication by that likelihood. Drop both
  messages in the color entropy. At loss l forecast i in the
  opposite box proportionally to $`m_i`$. With the name cost,
  this forecast again gives exactly $`\ln6`$. Hence it is correct
  on every occupied row. It follows that $`p_T(a)/m_a`$ stays
  constant as we move one endpoint within its own side. To see
  this orient that endpoint as survivor and fix the loss. All
  new endpoints occur with the prescribed proportions. These
  moves reach the entire crossing.
* **Every likelihood is constant.** Choose one positive answer.
  Every used reply has all four boxes nonempty. Each is a whole
  covering box, so the reply is exactly the corresponding pair
  of cuts. The equality test gives weights proportional to
  $`m_i`$ on every occupied row. The same endpoint moves show
  that the mass at each such reply is proportional to $`m_a`$
  on its entire crossing. Sum over replies.

Undo the normalization. In either case $`\pi(T_a)`$ is a linear
combination of the two crossing indicators with nonnegative
coefficients. Use both coefficients zero at a null table. The words
with edge 02 twice and edge 01 twice occur on every table. Each
crosses just one of the cut pairs. So the coefficients are the
same for all four tables. Every allowed site word occurs on some
table. This proves the claimed mixture form. For interior mixtures
only the constant alternative is possible on each table. All tables
contain survivor 00, so each likelihood is constant on all 25 sites.

## Moving off the optimum

For an explicit test take the first uniform crossing with weight
$`1-t`$ and the second with weight t. Multiply each word by
$`1+t f(A)`$, where f is the indicator that its first edge
contains 3 minus the indicator that it contains 4. This remains
normalized, since the two names are on the same side of both
cuts. Take $`0<t\le1/4`$. The 27 newly possible words carry
total mass $`3t/4`$. Nevertheless the exact deficit of **optimized
silence** is quadratic at zero. In nats it equals

```math
          \frac{(1+t)\ln(1+t)+(1-t)\ln(1-t)}6 .
```

To see this, let w be the two weights, and let $`z(A)`$ be
the sum of the weights of cut pairs separating A. Set
$`h(A)=1+t f(A)`$ on the union and zero outside. Then
$`36\pi(A)=z(A)h(A)`$. Each covering cut pair has h sum 36.
Any other cut pair has at most 30 crossings in the union by
[enumeration](../checks/preparation/coverage.py). For a bound of
36 on its h sum as well, use the following count. The sum is affine in t.
At zero it is at most 30. At one quarter [the check](../checks/preparation/coverage.py)
tests all 225 cut pairs and finds the maximum 36.

For any silent reply, given r forecast A on that crossing with
probabilities at least $`h(A)/36`$. This gives
$`\ln36-H(A\mid R)\ge 𝔼_\pi\ln h(A)`$. Let L be the sides
of the survivor. At fixed A,r they are independent fair bits.
Given L,r the two words X,E determine A and conversely.
Each of X and E with r determines L. Interchanging X and E
preserves the law. Therefore

```math
 2H(X\mid E,R)=H(A\mid R)-I(X;E\mid L,R).
```

The posterior reply using w on the legal options attains both
bounds, since the conditional word weights are exactly
$`h(A)/36`$ and the four endpoints are independent at fixed r.
Evaluating the average log gives the displayed formula.

The [site program](../checks/preparation/coverage.py) also tests a
complete three-answer channel, with probabilities
$`t(i+1)/12,\ t(j+1)/12`$ and the residual at survivor ij. The
two rare answers use half the uniform legal reply and half a cut
chosen by the word and answer. The common answer uses the silent
posterior kernel. At $`t=1/4`$ the yield is about 1.648109 nats,
below optimized silence. Even at $`t=2^{-32}`$ the exact
silent deficit is positive. The proof above covers every other
choice of these kernels on the union.

[Why the row bound works](row-certificate.md) ·
[Three answers can still beat a bit on a different family](three-choices.md)
