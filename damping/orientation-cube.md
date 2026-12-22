# Four answers on one cube of orientations

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

Imagine seven saved flags. Once Alice's pairs are fixed, there are
128 ways to choose the survivors. Suppose that for each of Bob's
four possible answers the most favorable choices are exactly
four bit changes from some binary word. Each such sphere has
35 points. Counting the four spheres separately gives 140.

But two centers of the same parity force at least 18 shared points.
Grouping the four centers by parity gives at least two such overlaps
that we can subtract. At most **104 of the 128** choices are covered.
Bob can use the best answer at each point. He still has to use
the same cube for all four.

Here is how to use this observation in the
[five-site experiment](counted.md). The [general four-answer
bound](four-answers.md) rules out a leading tie at every length.
The [proofs at seven through twelve](reversals.md) use further
constraints on the same input law.

The following earlier test works at 7–34 flags. It rules out a leading
tie for every sharp partition into four rectangles and for many
stochastic reports. A second use of the count handles
[arbitrarily biased endpoint probabilities](rounded-masks.md).

## The experiment and the target

Fix one public preparation. Alice has a word A of n unordered
pairs, with arbitrary joint law p. Fair independent coins given A
choose the survivor word X and the opposite endpoints E. Bob
announces S from X, with at most four actual answers. Write
$`b_s(x)`$ for the probability of answer s. The probabilities sum
to one on every word, even words of zero prior probability.

Alice gives one joint reply R from A and S. It specifies a cut
separating each pair, with sides of sizes three and two or four
and one. Her probabilities $`q_s(r\mid a)`$ are unchanged by any
reversals at fixed pairs and answer. Both kernels are complete
also on unused inputs. Use one positive square root per actual
outcome and keep every branch with its true probability.

The [yield on repetition](counted.md#what-each-lab-can-do) in nats
is $`Y=H(X\mid E,S,R)`$. Put $`D=(5/2)^n`$ and
$`\Delta=\ln D-Y`$. Either [conversion to a channel
rate](counted.md#two-normalizations) would require

```math
 \frac{\Delta}{n}\le \ln(5/2)-\frac56\ln 3
                < .000781
```

to tie or beat three rails at leading order. All bounds here
concern this measurement order.

## A test using the sizes of prediction sets

Given the actual loss E, answer s and reply r, predict X one
site at a time. Choose the next site using s, r and the unordered
pairs already recovered from the predictions and losses. At this
site also use the current lost endpoint to choose a nonempty
subset of the opposite cut side. Include every possibility of
positive actual conditional probability. Use no other orientation
information to select the site or subset. On unused inputs fill
in any nonempty subset of the appropriate side.

Predict uniformly on each chosen subset. Let $`k_j`$ be its
size at site j along a history. The normalized forecast on the
loss row is $`T_0`$. Define

```math
 V=\frac{\prod_j k_j}{D},\qquad
 L=\mathrm{𝔼}\,D_{\mathrm{KL}}(P_{X\mid E,S,R}\Vert T_0).
```

Thus V is a normalized product of sizes, and L measures the
average cost of using the forecast on the true rows. Then

```math
 \boxed{\Delta>\delta_n n-\lambda_n(\mathrm{𝔼}V-1)+L}
```

with $`\delta_n=.000810`$ at seven and nine, and .000880 at
the other lengths from 7 to 34. In [the checker](../checks/cube_masks.py),
`VALUES` gives $`\lambda_n`$ in thousandths and a second constant
f in ten-thousandths. All $`\lambda_n`$ lie in $`[.88,1.08]`$.

In particular **a mean V at most one suffices**. Even an excess
at most $`.000026n`$ leaves a deficit above $`.000781n`$. For a
larger excess the correction L may matter. The [rounding
argument](rounded-masks.md) makes a different use of that correction.

## When the mean bound holds

For each answer s, draw a candidate reply using the law
$`p(a)q_s(r\mid a)`$ before applying Bob's likelihood. At any reply
of positive mass use the [conditional pair law](three-reports.md#what-the-different-orientations-share)

```math
 \mu_s(r)=\sum_a p(a)q_s(r\mid a),\qquad
 Q(a)=\frac{p(a)q_s(r\mid a)}{\mu_s(r)}.
```

Under Q, select one side of every cut. That orientation gives a
box of survivor words, the product of the selected sides. Every
orientation has probability $`2^{-n}`$ before the likelihood is
applied. The same Q supplies the pairs for every orientation.

**Reports constant on boxes.** If $`b_s`$ is constant on every
box of each of its possible replies, choose the whole opposite
side at each step. In a box B the product of the sizes is
$`|B|`$. The contribution to the mean V for this s and r, before
multiplication by $`\mu_s(r)`$, is

```math
 \frac1{2^nD}\sum_{x\in B} b_s(x).
```

Sum over the boxes, average over replies and sum over answers.
Since $`2^nD=5^n`$, the result is one.

**Rectangles.** More generally, fix for each s and r a rectangle
of words, a product of one set at each site. In each box let
$`b_s`$ be constant on the intersection with this rectangle and
zero elsewhere. The constant can vary between boxes. Use the
intersections on the cut sides as prediction sets. Empty
intersections need a valid completion but have zero actual
weight. The mean of the likelihood under Q in a nonempty box
is at most the constant. Multiplying by the size of the
intersection gives at most the sum of the likelihood over the
box. The same calculation bounds the mean V by one for arbitrary
p. This includes every sharp four-rectangle partition.

**Uniform endpoint marginals.** Under each Q, suppose the
next endpoint distribution on each side given the recovered
pair prefix is uniform on its own support. Use those supports.
They may vary with the prefix. At a fixed survivor word x,
dividing the transition probabilities of all compatible pairs
by their sum on the required side normalizes each step, or
terminates the path at a zero sum. The resulting sum over
compatible pair words of $`Q(a)/T_0(x\mid E,s,r)`$ is at most one.
Thus the [forecast calculation](long-flags.md#what-we-pay-for-on-a-list-of-pairs)
gives $`\mathrm{𝔼}V\le1`$. The two endpoints can have any coupling.
Using a smaller set conditional on the current loss is possible
when the mean bound is checked separately.

## The common cube

For the calculation fix A and draw one candidate reply for each
answer with its prescribed probabilities $`q_s(r\mid A)`$.
Independent draws suffice. Pad with unused answers if needed.
Label the two endpoints of each pair before the fair coins.
For each candidate, the site order and recovered pair prefixes
are now fixed. Its two possible sizes at each site depend on
**just the bit at that site**. Both sizes are positive integers,
and they sum to at most five because the two prediction sets
are on opposite sides of the cut.

Call such a list of integer pairs a mask. Different answers may
use different masks and may assign the sizes to opposite bit
values. Each mask gives a product divided by D on every coin
vector. Write $`V_s`$ for this value for answer s. Only the
actual reply enters the entropy.

Use $`\lambda=\lambda_n`$ and the function

```math
 D_\lambda(v)=\lambda(v-1)-\ln v,\qquad
 W(v)=[f-D_\lambda(v)]_+ .
```

Here $`[u]_+=\max(u,0)`$. Think of W as the reward for a product
near the best size. On each vector of fair coins,

```math
 \sum_s b_s(X)D_\lambda(V_s)\ \ge\
               f-\max_s W(V_s).
```

The finite comparison below gives, for any four masks,

```math
        \mathrm{𝔼}_{\mathrm{coins}}\max_s W(V_s)
                    < f-\delta_n n .
```

Average over A and the candidate replies to get
$`\mathrm{𝔼}D_\lambda(V)>\delta_n n`$. On the actual row
$`T_0(X)=1/(DV)`$, so conditional cross entropy gives

```math
 \begin{aligned}
 \Delta&=-\mathrm{𝔼}\ln V+L\\
       &=\mathrm{𝔼}D_\lambda(V)-\lambda(\mathrm{𝔼}V-1)+L .
 \end{aligned}
```

This proves the test. The finite comparison itself works for any
integer masks obeying the bit and size rules. That is what
allows [rounded masks](rounded-masks.md) to be used as well.

Here the number of actual labels matters. Bounding the sum of
their maximum likelihoods by four alone would permit many more
masks in the maximum. The [dependent block proof](dependent-block.md)
uses a different count for that case.

## How much four masks can cover

A mask is full when every pair of sizes is three and two. Use
the bit string selecting all the twos as its center. The number
of threes is the Hamming distance from this center. At a
positive reward level let K be the set of distances giving at
least this reward. Each full mask then covers
$`w=\sum_{k\in K}\binom nk`$ points. For centers at distance d
the intersection has size

```math
 B_d=\sum_{i=0}^d\sum_{j=0}^{n-d}
   \binom di\binom{n-d}j
   \mathbf{1}\{i+j\in K,\ d-i+j\in K\}.
```

The i differences from the first center on the d disputed
positions give $`d-i`$ differences from the other. The remaining
j differences count for both.

For $`m\ge2`$ full masks, connect their centers by a tree. Adding
each event after its parent lets us subtract the intersection
on every tree edge from the sum of sizes. Grouping centers by
parity gives a forest with at least $`m-2`$ even-distance edges.
Alternatively, join centers at distance at most $`2n/3`$.
There are at most two components. Three representatives of
different components would have total pair distance above
$`2n`$, impossible since each bit contributes at most two.

Use the better forest, keeping exactly $`m-2`$ edges and adding
one connecting edge. With

```math
 b=\max\left(\min_{d\ \mathrm{even}}B_d,\
                 \min_{d\le2n/3}B_d\right)
```

the union has size at most

```math
       \min\left(2^n,mw-(m-2)b-\min_d B_d\right).
```

Use zero or w for zero or one full mask. Multiply the bound
at each level by the increase from the previous level, starting
at zero. The sum bounds the total maximum reward of the full
masks. K need not be an interval.

For the remaining masks a common bound M on each separate
reward sum suffices at the ordinary lengths. Suppose k sites
have sizes $`(3,2)`$, $`\ell`$ have $`(4,1)`$, and
$`h=n-k-\ell`$ sites have smaller pairs. Their product q lies
among $`2^a3^b`$ with $`a+b\le h`$. By independence of the bits
and the mean size at most two, $`\mathrm{𝔼}q\le2^h`$.

For each q, sum W over the first $`k+\ell`$ bits by adding
the two possibilities recursively. Multiply by $`2^h`$ and
call the result $`Z(q)`$. Its expectation over q equals the
whole reward sum. Find a slope $`s\ge0`$ such that

```math
                Z(q)-M\le s(q-2^h)
```

at every possible q. Take the largest required lower bound
for $`q>2^h`$ or zero, whichever is larger, and check the
remaining values directly. If $`C_m`$ bounds the total maximum
for m full masks, use the largest integer M in the checker's
reward units satisfying

```math
 C_m+(4-m)M < 2^n(f-\delta_n n),\qquad m=0,1,2,3 .
```

Check the case of four full masks directly.

## Seven and nine flags

Use $`(\lambda,f)=(1.054,.037)`$ at seven and $`(1,.0658)`$
at nine. Let $`k=(n+1)/2`$. The checker gives the following
three classes.

* **A** is a full mask. Its positive reward occurs only on
  the sphere of radius k. Write R for the rounded upper reward
  there.
* **B** has one $`(2,2)`$ and all other sites $`(3,2)`$.
  It earns at most R on the radius-k sphere ignoring that
  doubled bit, and zero outside. At seven the same upper
  envelope covers one $`(2,2)`$ and six $`(4,1)`$ pairs.
* **O** comprises all other masks. Up to reordering sites and
  reversing bits there are 789 at seven and 2,000 at nine.

For O let $`C_0,C_1,C_2`$ bound its additional reward when
there are respectively no A masks, one A, or two A masks of
opposite center parity already present. At nine the raw total
suffices for all three bounds. At seven fix O in one ordering
and check the 128 possible A centers. The saving on each sphere
is the sum there of the smaller of R and the O reward. For
$`C_1`$ subtract the smallest saving. For $`C_2`$ subtract the
smallest saving for each parity, since opposite-parity A spheres
are disjoint. Take the worst residual in each case over O masks.
Other masks can only reduce the additional contribution.

A and B cover $`u=\binom nk`$ and $`v=2\binom{n-1}k`$ points
respectively. Two A centers of the same parity force overlap
at least $`q_A`$. An AB pair has overlap at least $`q_B`$ unless
the B center complements A on all retained positions. The
intersection formula, summing over the ignored bit in the AB
case, gives $`(q_A,q_B)=(18,6)`$ at seven and $`(60,20)`$ at nine.

For counts $`a+b+o=4`$ of the three classes start with
$`R(au+bv)`$.

* For $`a=0`$ add $`oC_0`$.
* For $`a=1`$ add $`oC_1`$. If $`b\ge2`$, save $`q_B R`$.
  Indeed if no AB pair intersects, two B centers agree on the
  common positions. With identical omissions they coincide.
  With distinct omissions their intersection has size
  $`\binom{n-2}k+\binom{n-2}{k-1}=v/2\ge q_B`$.
* For $`a=2`$, if AA or any AB intersects, add $`oC_0`$ and
  save $`q_B R`$ when b is positive, $`q_A R`$ otherwise.
  With no intersection of these kinds the A centers have
  opposite parity. Each B forces the A centers to differ only
  at its omitted bit. Thus all B masks have the same envelope.
  Count at most one and add $`oC_2`$.
* For $`a\ge3`$, save $`(a-2)q_A R`$ from the parity forest and
  add $`oC_0`$.

From the `checks` directory run

```sh
python3 -BS cube_masks.py
```

The [program](../checks/cube_masks.py) rounds rewards up to
units of $`10^{-10}`$. It encloses the logarithms of 2, 3 and
5 in units of $`10^{-18}`$ by the odd series in
$`(x-1)/(x+1)`$ through degree 119 with a geometric tail.
The bounds on the fair mean give per-flag deficits of at least
.000821606 and .000817692 at seven and nine before the volume
and row corrections. At the other lengths the comparison is
strict at .000880 over 574,224 scale tests.

[Four answers](four-answers.md) · [Rounding biased predictions](rounded-masks.md)
· [A block of dependent sites](dependent-block.md)
