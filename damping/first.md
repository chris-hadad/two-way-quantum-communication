# What a first projective measurement costs

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

Take two independent uniform [eight-site blocks](sector.md#the-original-histories-and-the-upper-test)
with three initial excitations each. Bob has reported exactly one
survivor in each block. He now holds two eight-dimensional systems.
Can he beat three rails by starting with a joint projection?
The labs have no shared entanglement in advance and no access
to the loss registers.

**Theorem.** Suppose Bob starts each fresh pair with any projective
measurement on his 64-dimensional input having at least two nonzero
outcomes. He may keep the whole projected state and report the
outcome. The projectors may be complex, entangled across the two
blocks and of arbitrary ranks. Even with joint distillation across
pairs by completely PPT-preserving operations, the asymptotic rate
in ebits per pair is at most

```math
\frac{\ln(64/9)-725/75264}{\ln 2}
 =2.8161778644\ldots < \frac{16}9\log_2 3.
\quad\text{(1)}
```

The last term is the [three-rail benchmark](pool.md#threshold-and-matched-strategy) expressed
per pair. The same ceiling bounds the mean positive reverse
coherent information after any finite local continuation. If
the projections precede all joint processing and the choices use
only counts, earlier projection labels and independent coins,
the target overlap at any fixed excess above the ceiling [decays exponentially](strong.md).

A pair is **fresh** if it is still an independent copy of the
count-conditioned state when Bob's measurement is chosen and
applied. Alice may also perform operations that can be deferred
until after this step. Her use of a report about this very pair
to guide Bob can change the conclusion, as in the
[four-class example](groups.md). A projection on an enlarged
space can induce an unsharp effect on the actual input. We give
[separate bounds](#unsharp-outcomes) for those effects. The
unrestricted local rate remains open.

Two costs matter. Bob's report can change Alice's state even
when each survivor basis state gives the same outcome probabilities.
Mixing survivor columns can also make the physical state overlap
with the part of the comparison coming from impossible inputs.
We subtract both costs using a single comparison on each branch.
An [alternative proof](curvature.md) gets past the difficult rank
seven using only the first cost and a sharper entropy estimate.

## A local marginal can be subtracted

For finite-dimensional states $`\rho,\sigma`$, with $`\sigma`$
separable across the laboratories, use quantum
relative entropy in nats. We claim

```math
E_R^\infty(\rho)\le D(\rho\Vert\sigma)
                  -D(\rho_A\Vert\sigma_A) .
\quad\text{(2)}
```

Here $`D(\rho\Vert\sigma)=\mathop{\mathrm{Tr}}\nolimits\rho(\ln\rho-\ln\sigma)`$
on included support and is infinite otherwise. Take finite
joint divergence. The left side is the limit of the least divergence to
separable states on $`l`$ copies divided by $`l`$.
The limit exists by subadditivity, using tensor products of comparisons. One can equally
use the PPT reference set on **both** sides. Compare
[Plenio, Virmani and Papadopoulos, Theorem 4](https://arxiv.org/pdf/quant-ph/0002075#page=2)
for a bound on the unprocessed coherent information
and [Ogawa and Hayashi](https://arxiv.org/pdf/quant-ph/0110125)
for spectral pinching in hypothesis testing.
Here the left side pays for subsequent distillation.
We include the proof for clarity.

Pinch $`\rho_A^{\otimes l}`$ by the spectral projectors
of $`\sigma_A^{\otimes l}`$, then use the joint spectral
projectors of the pinched state and $`\sigma_A^{\otimes l}`$.
The number $`d_l`$ of nonzero projectors is polynomial
in $`l`$ at fixed dimension. Indeed both operators
commute with the permutations of the copies, as do
their joint projectors. The space of such invariant
operators is spanned by the sums of tensor products
of matrix units of each type, of dimension at most
$`(l+1)^{(\dim A)^2}`$. Distinct nonzero joint projectors
are linearly independent. Write $`𝒫`$ for
the resulting pinching at Alice, acting also on the
joint systems by leaving Bob alone.

Put $`u,v`$ for the projector probabilities under the
two marginals. Their classical divergence equals
$`D(𝒫(\rho_A^{\otimes l})\Vert\sigma_A^{\otimes l})`$
since both are scalar on every joint eigenspace.
This is at least $`lD(\rho_A\Vert\sigma_A)-\ln d_l`$,
since pinching preserves the cross-entropy term
and increases entropy by at most $`\ln d_l`$. The
latter bound follows by expressing the pinching
as an average of $`d_l`$ phase unitaries.

Pinch the two joint states by the same projectors.
Reweight the comparison blocks from $`v`$ to $`u`$,
retaining their normalized conditional states.
Ignore blocks of zero $`u`$. This is a normalized
separable comparison, since each conditioned
projection was local. For the pinched input its
cost is exactly the pinched joint divergence minus
$`D(u\Vert v)`$ by the block sum formula. The pinched
joint divergence is at most $`lD(\rho\Vert\sigma)`$
by data processing. Returning to the original
input against the new block-diagonal reference
adds at most $`\ln d_l`$. Divide by $`l`$ to prove
(2). The argument does not ask the laboratories
to perform the pinching.

In particular the regularization of the infimum
of the right side of (2) equals $`E_R^\infty`$.
Apply (2) to each tensor power for one inequality
and drop the nonnegative subtraction for the other.
This statement does not identify the one-copy
infimum with the regularized measure.

## The two states on the actual pair

For one block let $`S`$ be its triple, $`i`$ the
survivor and $`e`$ the two lost sites. Put

```math
\begin{aligned}
 V|e\rangle&=\sum_{i\notin e}|e\cup\{i\},i\rangle,\qquad P=VV^*/6,\\
 Q&=\sum_{S,i\notin S}|S,i\rangle\langle S,i|,\qquad L=P+Q/6 .
\end{aligned}
```

The normalized count-one state is $`P/28`$ by the
[physical construction](basis.md). Distinct loss sets mix
incoherently, while all six histories for one loss set add
with equal amplitudes. The loss vectors
are orthogonal with squared norm six, so $`P,Q`$ are
orthogonal projections of ranks 28 and 280. The
operator $`6L`$ is separable. Average the unnormalized
uniform product of word and survivor vectors with
opposite independent site phases, using third roots
of unity. Compatible entries group into the loss
blocks, and each incompatible input has its own
character. This is [Pirandola's phase comparison](sector.md#the-original-histories-and-the-upper-test)
at count one.

Write $`H=P\otimes P`$, $`W=L\otimes L-H`$,
$`R=64/9`$, $`d=56^2`$. Then $`0\preceq W\preceq I/6`$.
Use the normalized true state $`\rho=H/784`$ and separable
comparison $`\sigma=(H+W)/(784R)`$. Both have uniform
marginals $`I_A/d,I_B/64`$ by the site counts and orthogonality
of distinct local labels for each loss. In particular
$`D(\rho\Vert\sigma)=\ln R`$.

Let $`G`$ be an effect at Bob, $`q=\mathop{\mathrm{Tr}}\nolimits G/64`$
and $`\lambda=\|G\|_\infty`$. Ignore zero effects.
Use $`U=I_A\otimes\sqrt G`$ and set

```math
A=UHU^*,\qquad B=UWU^*.
```

Any instrument realizing that effect can be obtained
from the square-root branch by a local channel on its
support. Indeed its Kraus operators multiplied on
the right by the inverse square root there give a
complete conditional channel. The true branch is
$`A/(784q)`$ and the reference $`(A+B)/(784Rq)`$.
Hence (2) gives an upper bound on the branch's regularized
cost. From $`\ln R`$ subtract the sum

```math
\begin{aligned}
 &\frac{\mathop{\mathrm{Tr}}\nolimits A[\ln(A+B)-\ln A]}{784 q}
       + D\left(\frac{X}{dq}\,\middle\Vert\,\frac{Y}{dq}\right),\\
 X&=\frac{d}{784}\mathop{\mathrm{Tr}}\nolimits_B A,\qquad
 Y=\frac{d}{784R}\mathop{\mathrm{Tr}}\nolimits_B(A+B).
\end{aligned}
\quad\text{(3)}
```

The subscript in the partial trace denotes the lab.
$`X,Y`$ are effects on Alice. For a complete measurement
each list sums to her identity. Each deduction is
nonnegative. When averaging, multiply both terms on the
same branch by its true probability $`q`$.

## Cost of overlap

For the first term we use

```math
\mathop{\mathrm{Tr}}\nolimits A[\ln(A+B)-\ln A]
 \ \ge\ \frac{2}{3\lambda}\mathop{\mathrm{Tr}}\nolimits AB.
\quad\text{(4)}
```

Indeed $`A\preceq\lambda I`$ and $`B\preceq(\lambda/6) I`$.
In the integral formula for the logarithm put $`Z=A+sI`$.
For $`s>0`$ the difference $`Z^{-1}-(Z+B)^{-1}`$ is
$`Z^{-1}B^{1/2}(I+B^{1/2}Z^{-1}B^{1/2})^{-1}B^{1/2}Z^{-1}`$.
The middle inverse dominates $`s/(s+\lambda/6)`$
times identity. Use $`AZ^{-2}\succeq A/(s+\lambda)^2`$.
The integral from zero to infinity is bounded
below by $`\mathop{\mathrm{Tr}}\nolimits AB`$ times
$`(30-6\ln6)/(25\lambda)>2/(3\lambda)`$.
Regularization or integration on the supporting
space suffices at singularities. No commutativity
is assumed.

For one-axis matrices $`M`$ with $`\widehat M=I\otimes M`$
the two forms

```math
\begin{aligned}
  \mathop{\mathrm{Tr}}\nolimits P\widehat M^*P\widehat M
       &=\|M\|_F^2/6+(5/12)|\mathop{\mathrm{Tr}}\nolimits M|^2,\\
  \mathop{\mathrm{Tr}}\nolimits P\widehat M^*(Q/6)\widehat M
       &=(5/12)\|M_{\rm off}\|_F^2
 \end{aligned}
\quad\text{(5)}
```

follow by counting the physical labels.
For the first, a changed survivor allows six choices
of the remaining common site, each with squared
coefficient $`1/36`$. Each diagonal entry is in
21 loss sums and each distinct pair shares 15.
For the second, an off-diagonal entry from an
occupied site to a miss has 15 choices of two
other sites. Polarizing (5) gives the full
sesquilinear forms, so they tensorize on arbitrary
joint matrices by expansion in matrix units.

On one axis use the three mutually orthogonal
subspaces of matrices denoted by $`0`$ (scalars),
$`D`$ (traceless diagonal) and $`O`$ (off-diagonal).
Let $`w_{ij}`$ be the squared Frobenius norm of the
projection of $`G`$ on type $`i\otimes j`$, divided
by 64. By cyclicity $`\mathop{\mathrm{Tr}}\nolimits AB`$ is the form
$`\mathop{\mathrm{Tr}}\nolimits H (I\otimes G) W (I\otimes G)`$ with the
factors grouped by lab. Keep only $`OO`$.
The three terms of $`W`$ and (5) give

```math
\mathop{\mathrm{Tr}}\nolimits AB\ge
 64\left(2\cdot\frac16\frac5{12}+
                    \left(\frac5{12}\right)^2\right)w_{OO}
       =64\frac5{16}w_{OO}.
\quad\text{(6)}
```

No discarded entry has a negative coefficient.

## Cost of changing Alice's state

On one axis the true normalized map from a receiver
effect to an Alice effect is
$`𝒜(M)=\mathop{\mathrm{Tr}}\nolimits_B[\widehat M VV^*]/3`$.
The comparison map is
$`𝒞(M)=\mathop{\mathrm{Tr}}\nolimits_B[\widehat M(6P+Q)]/8`$.
They are positive, unital and preserve normalized
trace. On scalars they agree, on $`D`$ the second
vanishes and on $`O`$ it equals $`3/8`$ times the
first. The three images under $`𝒜`$ are
orthogonal. In matrix units the trace contracts the coefficient
of $`|i\rangle\langle j|`$ with $`M_{ji}`$, which matters for complex
effects. With squared matrix norms normalized
by their dimension, $`𝒜`$ contracts squared
norm on **both** centered spaces by
$`\gamma=5/21`$. In fact before division by three
the squared Frobenius norm is
$`15\|M\|_F^2+6|\mathop{\mathrm{Tr}}\nolimits M|^2`$.
A changed site has 15 possible disjoint loss pairs.
A diagonal entry belongs to 21 triples, two
distinct sites together to six. These counts
differ from the first line of (5).

Thus $`X=(𝒜\otimes𝒜)(G)`$,
$`Y=(𝒞\otimes𝒞)(G)`$ and

```math
\frac{\|X-Y\|_F^2}{d}=
 \sum_{ij\ne00}\gamma^{k_{ij}}(1-\theta_{ij})^2 w_{ij},
 \quad
 k_{ij}=\mathbf1_{i\ne0}+\mathbf1_{j\ne0},
```

where $`\theta_{ij}=0`$ if either type is $`D`$ and
$`(3/8)^{k_{ij}}`$ otherwise.

For a binary report use $`G,I-G`$ with their actual
probabilities in (3). The two probability-weighted Alice terms sum
to at least $`2\|X-Y\|_F^2/d`$. To see this take
eigenbases of $`X,Y`$ separately and average binary
relative entropies of their eigenvalues with
weights given by squared basis overlaps divided
by $`d`$. The normalization factors $`q,1-q`$
cancel in the logarithms. Use the scalar lower
bound $`2(x-y)^2`$ from the second derivative of
binary divergence. The squared differences averaged with
these overlaps give $`\mathop{\mathrm{Tr}}\nolimits(X^2+Y^2-2XY)/d`$. This is valid even when the
two Alice effects do not commute.

Combining (4) and (6) with both outcomes adds
at least $`2(2/3)(64/784)(5/16)w_{OO}`$. Here
$`\lambda\le1`$ on both outcomes. The decisive
inequalities are

```math
\gamma(1-3/8)^2>\gamma^2,\qquad
 \gamma^2(1-9/64)^2+\frac23\frac{64}{784}\frac5{16}>\gamma^2 .
```

Thus a binary first measurement on a fresh pair
has mean rate ceiling in nats

```math
\ln R - 2\gamma^2
                    \frac{\|G-qI\|_F^2}{64}.
\quad\text{(7)}
```

A single-outcome device followed by a public coin
has zero deduction from this formula if its effect
for the coin is a multiple of identity.

## All ranks, sharp and unsharp outcomes

For any projective measurement with at least two
nonzero outcomes first distinguish one part of
rank $`1\le j\le32`$ from its complement. Within the complement Bob can then measure the
other projectors, retaining coherence inside each one. Thus $`q=j/64`$ and the normalized
squared norm in (7) is $`q(1-q)`$. From rank six
to 32 the deduction is at least $`725/75264`$.
At ranks one to five the small outcome costs
at most $`\ln j`$ by the dimension of Bob’s projected space, with
the full ceiling $`\ln R`$ on the rest. For
example pinching that output in its $`j`$-dimensional
basis gives a separable comparison costing at
most $`\ln j`$ in relative entropy. This pinching is an average
of $`j`$ powers of a diagonal phase unitary including identity,
so the dephased state dominates the branch divided by $`j`$. The saving
$`q\ln(R/j)`$ exceeds the stated one throughout
this finite range. This proves (1).

### Unsharp outcomes

For a general first measurement with positive effects one can apply (7) to
**any** event, with $`G`$ the sum of its effects.
The other reports and the desired quantum
outputs are recoverable from the two square-root
branches by local operations. For instance
$`(I\pm h S)/2`$ with $`S`$ a traceless Hermitian
unitary cannot win at $`0.55\le |h|\le1`$, since the
deduction is at least $`\gamma^2 h^2/2`$.
A weaker measurement may still be excluded by
another bound.

One may also add the individual costs. For one
effect $`G`$ the probability-weighted marginal
term is at least $`\|X-Y\|_F^2/(2\lambda d)`$.
Use the same two eigenbases and
$`x\ln(x/y)-x+y\ge(x-y)^2/(2\lambda)`$ for
$`0\le x,y\le\lambda`$ by convexity. The added
linear terms sum to zero. Using (4) and (6), with the overlap term
weighted by $`1/\lambda`$, gives the following deduction from $`\ln R`$
for the complete measurement

```math
\frac{\gamma^2}{2}
          \sum_{G\ne0}\frac{\|G-q_G I\|_F^2}
                              {64\|G\|_\infty}.
\quad\text{(8)}
```

Here $`q_G=\mathop{\mathrm{Tr}}\nolimits G/64`$. A sum of at least $`0.303`$
before the prefactor suffices to exclude a gain over three rails. The rule allows
different bases for each effect. A sequence of
Bob decisions before receiving any informative
reply counts as a single instrument.

## Why this bounds a rate

First fix a finite bank. Write $`F`$ for overlap with a maximally
entangled target of rank $`K`$ on a normalized output branch.
The expectation below includes the probability of that branch.
The rank may depend on the public output. For a completely
PPT-preserving continuation including those flags, on input $`\omega`$,

```math
𝔼[F\ln K]\le E_R^\infty(\omega)+\ln2 .
```

To see this, repeat the bank $`l`$ times as in the
[fixed-rank test](information.md#proof-with-local-types). On any
separable comparison across the laboratories, the total output
conditioned on the ranks is PPT. For a subset of the targets
its probability of passing every test in the subset is at most
the reciprocal product of their ranks. Indeed partial transpose
gives a tensor product of swaps divided by those ranks. Expand
$`\prod_i[1+(K_i-1)\mathbf1_{\{\mathrm{pass}_i\}}]`$.
Its expectation under the comparison is at most $`2^l`$, whereas
the expected logarithm under the true law is $`l\,𝔼[F\ln K]`$.
Data processing and the classical divergence bound
$`D(p\Vert q)\ge𝔼_p f-\ln𝔼_q e^f`$
applied to that logarithm give the claim after infimizing and
dividing by $`l`$. The classical bound follows by tilting $`q`$
by $`e^f`$. Failures can be assigned zero credit.

For a finite public ensemble use the same flag law for the
comparison. In many repetitions, group identical flags and use
a product of near-minimizing comparisons on the groups. For
each flag the cost on $`n`$ occurrences is at most
$`n(E_R^\infty+\epsilon)`$ plus a constant, by the limit defining
regularization. Dividing by the number of repetitions and sending
$`\epsilon`$ to zero gives the weighted sum of the conditional
bounds. Thus (3) applies with the actual outcome probabilities,
even before collective distillation.

For a local strategy that ends with a refined public transcript,
the mean score in nats is the average of
$`[S(\omega_A)-S(\omega_{AB})]_+`$ on its final states, with
$`S`$ the von Neumann entropy. On repetitions one can reject
negative transcripts and [hash from Bob to Alice](https://arxiv.org/pdf/quant-ph/0306078)
on the rest by the Devetak–Winter inequality. Frequencies concentrate and a fixed slack in
each rate suffices. Applying the test to this single large
target removes the one-bit penalty per original bank. This
bounds the score itself.

### Choices using earlier pairs

For the mean bound, even intervening processing of earlier
pairs is possible. Each new pair must still open independently
with the specified measurement. Fix a finite protocol and
repeat it $`l`$ times. For each possible measurement prepare
independent copies of its publicly flagged output, numbering
$`\lceil l(a+\epsilon)\rceil`$ when its expected uses per protocol
are $`a`$. The adaptive protocol can take the next such state
whenever that measurement is chosen. Classical control reproduces
the original law until a supply runs out. The probability of any
shortage tends to zero by independence across repetitions, even
with dependence within each repetition. Return a product state
on shortage.

For each supply, comparison at its full length costs at most
$`l(a+\epsilon)`$ times the corresponding regularized rate plus
$`o(l)`$. Use their product in the repeated target test. The
shortage changes the mean per repetition by $`o(1)`$ for this
fixed finite protocol. The same simulation works before hashing
its repeated outputs. Divide by $`l`$ and remove $`\epsilon`$.
We obtain the bound per expected opening, with the one-bit
allowance per bank for the finite overlap test. This argument
gives no exponential estimate for general intervening processing.

Under full pairing the asymptotic number of pairs per physical
channel use is $`3v(1-v)^2/16`$ at survival $`v`$. The
[account including the other counts](strong.md#application-to-the-fresh-pairs)
gives a high-loss coefficient below $`0.528034`$ ebits per use
per unit of survival. The bank limit comes first.

A rate bound for a first measurement does not give an upper bound
for an arbitrary selected leaf. The [limits of a terminal
test](pairs.md#boundaries-of-the-test) concern that different question.

## A flat diagonal can still be costly

Take the projector onto seven orthonormal vectors on the two
survivor spaces. Use entries
$`\exp[2\pi i(ab+t(a+b))/8]/8`$ for $`0\le a,b<8`$ and
$`0\le t<7`$. Fourier orthogonality gives a flat diagonal and
scalar partial traces. The simple quadratic marginal deduction
$`2\|X-Y\|_F^2/d`$ is only $`0.008258`$ nats rounded, short of
$`\ln(64/9)-(16/9)\ln3\approx0.008570`$. A nonzero commutator
on one vector also rules out a common eigenbasis for $`X,Y`$.
The overlap term in (3) makes the uniform estimate possible.
The [curvature argument](curvature.md) is another way to
cover this case. When Alice speaks first, the
[stopping test](stopping.md) can still bound a continuation.

Run `python3 -B checks/first.py` from the repository root.
The [check](../checks/first.py) verifies the matrix forms on all
4,096 pairs of one-axis matrix units and uses rational logarithm
bounds for the constants and every rank. It recomputes both
Alice maps in strips for this example and a seeded complex
subspace, tests the commutators and probes the resolvent bound
including a rank drop. The squared-norm checks use absolute
tolerance $`2\cdot10^{-10}`$. The proof of the inequality for
arbitrary inputs is analytic.
