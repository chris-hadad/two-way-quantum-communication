# Why the connected sign measurements cannot beat three rails

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

We now bound the whole measurement family behind the
[connected gain](growth.md), with a free initial preparation
and **all** strengths. There is no expansion in the strength.
It also allows different marked pairs on the same signal and
an arbitrary joint binning of the sign strings.

We make two estimates of how often
the receiver lands on the large side of a cut. To approach
the sector limit, the survivor string must still look nearly
uniform to a particular information test after Alice replies.
That would put it on the large side too often for this report
to explain. The estimates concern the **same** orientation
average. No costs from different stopping rules are added.

## Statement

Use the [physical experiment](sharing.md#physical-order-and-exact-score)
on $`n`$ one-count signals. After any public preparation let $`H`$ be a
set of triples of axes. The triples are distinct. Each axis
occurs in at most two of them. They may share two axes. For each incidence
$`i\in j`$ choose a permutation $`f_{ji}`$ of $`(1,-1,0,0,0)`$
and write $`U_j(x)=\prod_{i\in j}f_{ji}(x_i)`$. Bob's report
channel may have **any** likelihoods of the form

```math
\begin{aligned}
 b_s(x)&=2^{-m}\sum_b k(s|b)\,L_b(x),\\
 L_b(x)&=\prod_{j\in H}(1+b_j U_j(x)),
\end{aligned} \quad\text{(1)}
```

where $`m=|H|`$, $`b\in\{-1,1\}^m`$ and $`k`$ is any stochastic kernel. Use the positive square root
of the resulting likelihood, without needing to read the
individual signs. Individual strengths between zero and one
are obtained by independent flips. This includes zeros, soft
reports, all sign records and reports merging them coherently.
The graph and marks can depend on the public preparation.
Then Alice can choose arbitrary crossing cuts jointly, with
discard, followed by arbitrary collective distillation.

**The yield per original success is at most**

```math
\frac{\ln(5/2)-0.00081}{\ln2} < 1.32076
        < \frac56\log_2 3 .
```

This holds with arbitrary correlations in the prepared word
law, and uniformly in $`n`$. It therefore excludes an improvement
in the linear coefficient by these five-site protocols and
by the [three-plus-five split](sharing.md#physical-rates) with
separately used qutrits. It does not assume an upper bound
on the number of classical bits sent.

One may even use arbitrary initial Alice columns and arbitrary
reply columns vanishing off the indicated crossing words.
Indeed on each refined branch Bob retains orthogonal columns
on the survivor labels, so the physical weights depend only
on the squared norms of Alice's columns. These norms split
additively at each of her instruments. At fixed loss, the entropy
of Bob's pure-component marginal is bounded above by dephasing
in his orthogonal labels, giving the same entropy upper bound.
The result requires (1) for the report seen by Alice, with
diagonal effect, and the crossing condition before the final
distillation. A different coherent choice of basis at Bob need
not have this property.

## The necessary comparison

Condition on a public preparation. Work in nats. $`A`$ is the
word of pairs. $`X`$ chooses one endpoint independently and fairly
given $`A`$. $`E`$ is the complementary word. $`S`$ is Bob's report, $`R`$ the
crossing choice, completed arbitrarily on discards. The exact
diagonal yield $`Y=H(X|E,S,R)`$ upper bounds every stated case.
Let $`\sigma_i`$ be $`+1`$ if $`X_i`$ lies on the larger side of its
cut and $`-1`$ otherwise. Set $`M=n^{-1}𝔼\sum_i\sigma_i`$.
The orientation is fair before Bob, even given $`A`$.

Suppose $`Y\ge n(\ln(5/2)-d)`$ with $`d=0.00081`$. Write $`P`$ for
the actual law, $`U`$ for uniform on all survivor strings and
$`D_0=D(P_X\Vert U)`$. Let $`Q`$ draw $`X`$ uniformly, apply the same
report channel and then draw $`R`$ from the actual marginal kernel
$`P(R|S)`$ independently of $`X`$ given $`S`$. Complete this kernel
arbitrarily on null reports. By the [ordered information inequality](sums.md#two-tests-on-the-same-prior),

```math
\begin{aligned}
 D_0&\le D(P_{X,S,R}\Vert Q)\\
    &=D_0+I(X;R|S)\le nd .
\end{aligned} \quad\text{(2)}
```

We show simultaneously

```math
M < 0.153,\qquad M>0.1537 . \quad\text{(3)}
```

This contradiction proves the theorem.

## How far can Bob steer the orientation?

Let $`J_j(x)`$ indicate that all three sites of $`j`$ are marked.
On axis $`i`$ put

```math
W_i=\sum_{j\ni i}J_j-\tfrac12\prod_{j\ni i}J_j
```

when there are two incident triples. Use just the sum for zero
or one. We claim $`nM\le 𝔼_P\sum_i W_i`$.

Give Alice, for the bound only, the full signs before $`k`$ and
every other survivor. The two possible endpoints at $`i`$ remain
fair before these signs. Her best expected signed bias is
the total variation between the two conditional sign laws,
since she can try to place the likelier endpoint on the larger
side. Only incident signs matter. At a given endpoint, either
zero, one or two of these signs are forced, with the rest
independent fair signs. In these three cases the values of
$`W_i`$ are $`0,1,3/2`$. If neither endpoint forces a sign the
bias is zero. If only one endpoint forces signs, the distance
from uniform is $`1/2`$ for one and $`3/4`$ for two. If both do,
use distance at most one. This proves the claim by averaging
the two endpoint charges. The improvement from $`2`$ to $`3/2`$
matters.

Form a graph with triples as vertices and one
edge per shared axis. It has degree at most three, counting
parallel edges. Let $`J=\{j:J_j=1\}`$ and $`e(J)`$ count induced
edges with their multiplicities. The pointwise two-sign
distance argument gives

```math
nM\le 𝔼_P T,\qquad T=3|J|-e(J)/2 .
```

It still holds when two signs share another axis. In that
calculation every other survivor is fixed and the two sign
draws are conditionally independent.

To bound this quantity, use a second random selection. Put
$`\tau=\ln(6/5)/3`$. Mark each vertex of $`J`$ independently
with probability $`1/6`$. The probability of selecting an
independent set is at least $`(35/36)^{e(J)}`$. Indeed the
events of avoiding both endpoints of each edge are decreasing
in the independent draws. Two decreasing functions have
nonnegative covariance by induction, conditioning on the
last bit and using the same order on their conditional
expectations. Apply this to the successive intersections,
even for repeated events. This is the [Harris–Kleitman inequality](../REFERENCES.md#overlapping-tests-and-preparation). Since $`(35/36)^6>5/6`$,

```math
e^{\tau T}\le
 \sum_{I\subseteq J,\ I\ {\mathrm{independent}}} 5^{-|I|}.
```

To see this, multiply the probability of an independent
set by $`(6/5)^{|J|}`$. Under $`U`$ the indicators indexed by
I are independent with means $`8/125`$. Include all subsets
after averaging the independent ones. If $`m`$ is the number
of triples, the resulting moment is at most
$`(1+8/625)^m`$. Tilting $`U`$ by the exponential of the statistic and using (2), with $`m\le2n/3`$,

```math
M\le \frac{d+(2/3)\ln(1+8/625)}{\tau} < 0.153 .
```

## What near-uniform survivors would require

Set $`\theta=\tfrac12\ln(13/12)`$ and $`z=e^{-\theta}31/30`$.
We prove

```math
\begin{aligned}
 &\ln 𝔼_Q\exp(-\theta\sum_i\sigma_i)\\
 &\qquad\le n(\ln z+0.00027).
\end{aligned} \quad\text{(4)}
```

Tilting $`Q`$ and using (2) gives the lower bound in (3),

```math
M\ge1-\frac{d+\ln(31/30)+0.00027}{\theta}.
```

Under $`Q`$ the cuts can be simulated from the full signs by a
stochastic kernel, regardless of what was measured physically.
For each sign string maximize the exponential moment over
deterministic cut tuples. A small side of size one can be
enlarged to size two for this upper bound, pointwise in $`X`$.
We need not maintain crossing under $`Q`$. For each fixed balanced
tuple, tilting a uniform coordinate by $`e^{-\theta\sigma_i}`$
gives normalizer $`z`$. A small-side site then has probability
$`13/62`$ and a large-side site $`12/62`$.

Compute the remaining factor in the moment by expanding
$`\prod_j(1+b_j U_j)`$ under these independent tilted coordinates,
then averaging the maxima over **fair** independent $`b`$. The
factor $`2^{-m}`$ in (1) is the reason for the fair average.
It does not assert that the physical or reference sign law
is uniform. Let $`\rho_i`$ be half the number of sites marked by both
triples on a shared axis $`i`$. An axis used once in a term contributes a mark
mean of magnitude at most $`1/62`$. An axis used twice contributes
a mean product of magnitude between $`(12/31)\rho_i`$ and
$`(13/31)\rho_i`$. Its sign, including a possible zero, is fixed across all cuts, since the
two mark supports either coincide up to reversal, share a single
mark, or have empty intersection.

### The expansion on connected sets

Use the multigraph with vertices the triples and one edge
per shared axis, counting multiplicities. An axis in just one triple
contributes one unpaired incidence.
Different connected components use disjoint axes. Maximizing
over cuts at each $`b`$ factors across components, as does the
fair sign average. An unused axis costs only $`z`$.

Within a component using $`\ell`$ axes consider a connected nonempty selection
of $`k`$ triples. Let $`a`$ count the axes used exactly once, including
unpaired incidences. Then $`(3k-a)/2`$ are used twice. If
$`a>0`$ the absolute term is bounded by

```math
(13/31)^{(3k-a)/2}(1/62)^a
       \le (0.272)^k(0.025)^a .
```

Per given root there are at most $`\binom{k-1+a}{a}`$ such
sets. Explore in a fixed frontier order, accepting or refusing
a new adjacent vertex, and stop at the k-th accepted vertex
including the root. Every refusal uses a distinct outgoing
edge. Thus there are $`k-1`$ acceptances after the root and
at most $`a`$ refusals. Padding the binary record with refusals
at the end proves the count, including $`k=1`$. Connectivity
gives $`1\le a\le k+2`$ for the positive boundary terms, with
a of the same parity as $`k`$. At one vertex $`a`$ equals three.

### The two smallest exceptions

For now omit $`k=3,a=1`$. This leaves in particular the
$`k=a=2`$ case of two triples sharing two axes. Sum the rooted
bound divided by $`k`$ over $`k`$ through seven and all the indicated
$`a`$. For the tail use the binomial series

```math
\sum_{a\ge0}\binom{k-1+a}{a}v^a=(1-v)^{-k}.
```

Thus the tail from eight per root is at most $`y^8/[8(1-y)]`$
where $`y=0.272/(1-0.025)`$. There are at most $`2\ell /3`$ roots. The [rational check](../checks/twice.py)
gives a total below $`0.000088\ell`$ including the tail.

For $`k=3,a=1`$ the three vertices have four internal edges.
Since there are no loops and multiplicity three would require
a repeated triple, their internal degrees are 3, 3, 2.
The first two vertices have a double edge between them and
each is joined once to the third. The saturated pair belongs
to no other such set. The third vertex cannot be in a
different saturated pair and has only one remaining slot.
It cannot serve two different pairs. Thus these sets are
vertex-disjoint. There are at most $`2\ell /9`$, contributing at
most $`(2\ell /9)0.272^3\cdot0.025 < 0.000112\ell`$.

If the boundary is zero the selection must instead be
the full connected component with every vertex of degree
three. Its vertex count is even. Two vertices would require
a repeated triple, so there are at least four vertices and
six axes. The full term cannot combine with another term
in this component. Keep its sign, a fixed sign times the
product of the b's, hence positive and negative equally
often under the fair average unless zero. Even maximizing
the cut for each $`b`$, this contributes at most

```math
\tfrac12\big[(13/31)^\ell -(12/31)^\ell \big]\prod_i\rho_i .
```

Drop the product for an upper bound. The remaining difference
divided by $`\ell`$ decreases with $`\ell`$, by integrating $`x^{\ell -1}`$ over
the same interval. For four vertices there is no exceptional
three-vertex set above, since the omitted vertex has three
edges into the set. The full term costs less than $`0.000175\ell`$
there. Otherwise a closed component uses at least nine axes,
giving less than $`0.000012\ell`$.

To combine the estimates, a selection with several disconnected
pieces has the product of the individual weights. Sum over
arbitrary collections of positive-boundary pieces, dropping
disjointness. Including the empty set, the result is at most
the exponential of the connected absolute sum. Then add the
nonnegative bound on the averaged full term. Taking the log,
this costs at most

```math
\begin{aligned}
 \ell(0.000088+C_*)& < 0.00027\ell,\\
 C_*&=\max(0.000175,\\
    &\qquad 0.000112+0.000012).
\end{aligned}
```

Summing over components proves (4). The [direct calculation](../checks/product.py)
tests the mark means, orientation prediction and all six-axis
survivor strings. [A second program](../checks/twice.py) checks all
columns on examples using four, five and six axes.

## Why grouping outcomes can matter

On axes numbered 0 through 3, use triples 012 and 013 with
common marks and strength one. Report only their sign product.
The survivors 0000 and 1000 with loss 2222 give deterministic
fine signs $`(+,+)`$ and $`(-,-)`$ respectively. Prepare the two
corresponding pair words with equal probability. Their
off-diagonal entry at that loss is $`1/32`$. The positive
square root of the plus likelihood preserves it. Measuring
the two signs separately and forgetting them destroys it.
Both words can cross the same cuts, keeping 0 and 1 together
opposite 2 on the first axis.

The proof uses full signs to bound a classical guess and a
moment. It never inserts a physical readout. A third incident
triple or a test chosen using a new decision on the survivors
may escape the two estimates. There is no implication for
unrestricted joint quantum effects or for distillation before
the crossing requirement.
