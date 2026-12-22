# Which way must the labs talk?

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

A one-way distillation problem starts **after** the specified
preparation and public measurements. A count reported by Bob
is part of the preparation even when later messages go from
Alice to Bob. In the notation below an arrow names the allowed
direction of those later messages. Each lab may process its
entire bank coherently.

There are two consequences.

* On the measured pair, after the uniform split, XOR and
  announcement of four or five hits, neither direction by
  itself can reach $`8/3`$ ebits per pair. A [local exchange](local.md)
  exceeds that figure. A [separate compression argument](weighted.md)
  charges some of the communication even if a stronger decoder
  is available later.
* Before the split, for every uniform fixed-weight input and
  every survivor count we can compute both one-way rates
  exactly. The [all-size comparison](interval.md) uses that
  result to give the full optimum through half survival in
  one specified class of channel protocols.

## One-way comparisons

For messages from a sender $`U`$ to a receiver $`V`$, write $`E`$
for the purifying environment. A state is degradable in
this direction if a channel on $`V`$ can reproduce the $`UE`$
marginal, retaining $`U`$ as a reference. If instead a
channel on $`E`$ can reproduce $`UV`$, the state is antidegradable.
We use the one-way distillation results of
[Leditzky, Datta and Smith, Propositions 2.4 and 2.6 and Theorem 2.8](https://arxiv.org/pdf/1701.03081#page=7).
A degradable state has one-way rate $`S(V)-S(E)`$ and an
antidegradable state has rate zero. The upper bounds add on
products of the two kinds and average on their mixtures.
Here is the argument we need.

Consider a finite protocol with no messages back. Collect
all the sender's actions first, conditioned on its own
outcomes. Refine the sender's map into one Kraus operator
per outcome $`j`$, giving the extra information to the receiver.
Conditional on $`j`$ the output at the sender, the receiver's
original system and the environment are pure together.
The coherent information from sender to receiver is at most
the average of $`S(V)_j-S(E)_j`$ at this step, since further
receiver processing cannot increase it and negative conditional
entropy is convex. On a degradable input this average is
bounded by $`S(V)-S(E)`$, since the degrading channel also
works after the sender's map, so $`I(j;V)\ge I(j;E)`$.

For an antidegradable factor the joint state has an extension
with two equal receiver marginals. It can be enlarged at the
receiving end to a degradable state with zero coherent
information. To see this, purify the extension, assigning
the purifying register to the first receiver and a blank to
the second in an orthogonal extra dimension. Superpose this
vector with the one exchanging the two enlarged receivers,
with coefficients $`1/\sqrt2`$. Either enlarged receiver has
the same joint state with the sender as the other. Tracing
the extra registers restores the original marginal because
the two blank patterns are orthogonal. This proves the zero
upper bound, also alongside any degradable factors, by taking
products of the enlarged inputs. One can grant a mixture
index for an upper bound, or apply convexity of coherent
information to the output of the same protocol on every
component. No access to a purifying register is used by
an achievable protocol.

For completeness, at target rank $`K`$ and overlap $`F`$, a
local isotropic twirl after the protocol leaves coherent
information at least
$`(2F-1)\log_2 K-1`$. Each twirled component has the same
coherent information as the output before averaging over
the public random unitary. This proves the vanishing-error
converse also for changing input sizes and arbitrary joint
processing in the chosen direction. For attainment use
[Devetak and Winter, Theorem 10](https://arxiv.org/pdf/quant-ph/0306078#page=7)
on repeated identical states and discard nonpositive yields.

## Every count on a uniform input

Take a uniform coherent $`k`$-subset on $`n`$ sites with its
orthonormal copy at Alice. Bob measures the number $`q`$ of
survivors. Given any allowed count, the amplitude before
conditioning on the count is
$`v^{q/2}(1-v)^{(k-q)/2}/\sqrt{\binom nk}`$ on each history,
where $`v`$ is survival. Complement Alice's occupied subset
locally. The conditional purification is exactly the uniform
positive superposition over ordered partitions of the sites
into three labeled sets,

```math
(A,B,E),\qquad
    |A|=n-k,\quad |B|=q,\quad |E|=k-q .
```

Every marginal is uniform on sets of its size, since the
other two determine the set and every set occurs equally
often. For the two directions the exact rates are

```math
\begin{aligned}
 D_{A\to B}&=\left[\log_2\frac{\binom n q}{\binom n{k-q}}\right]_+,\\
 D_{B\to A}&=\left[\log_2\frac{\binom n k}{\binom n{k-q}}\right]_+ .
 \end{aligned}
\quad\text{(1)}
```

Indeed let the receiver's set have size $`b`$ and the
environment's size $`c`$. For $`b\ge c`$ use the local isometry

```math
|V\rangle\longmapsto
       \binom bc^{-1/2}\!
       \sum_{\substack{J\subseteq V\\ |J|=c}}
                   |J\rangle|V\setminus J\rangle .
```

Distinct input labels have orthogonal images since the union
of the two output labels recovers the input. In the joint purification this gives the
uniform superposition on **four** labeled sets, invariant
under exchanging $`J`$ and the old environment. Thus the map
with the remainder traced out is a degrading channel on
the complete state, including all coherences with the sender.
When $`b< c`$ do the same splitting on the environment in the
proof. This is antidegradation. Equal sizes give zero.
For $`b\ge c`$ the binomial coefficient at $`b`$ is at least
that at $`c`$ since $`b+c\le n`$. The entropy formulas give (1),
including zero and full sets.

In particular each original eight-site, weight-three,
one-survivor state gives one bit in the reverse direction
and zero forward. A pair gives two bits in reverse. That
statement precedes the split and does not allow a further
message from Alice. The same hypotheses do not apply to
an arbitrary nonuniform input or a postselected mixed
alphabet.

## After the measured bit

Use the [true public and hidden components](tight.md#public-flags-and-hidden-losses).
Call the one-axis factor on the four majority sites with
two occupied and one surviving $`C`$. It is the uniform
$`(4,2,1)`$ instance of (1). Its rates are zero forward
and $`\log_2(3/2)`$ reverse. A pure singleton of four
choices supplies two bits either way. Fixed local or
independently mixed spectator labels can be discarded
and prepared again locally.

**Four hits.** Resolve the surviving quadrant and the
order of the two kinds of axes for an upper bound. These
are already mixture indices. One factor is $`C`$, the other
a rank-four pure pair. This costs at most two bits forward
and $`\log_2 6`$ reverse. For forward processing Alice's majority
halves alone do not identify which singleton survived.
We claim attainment here only in reverse. Bob reports
his quadrant. Each
Alice word had two hits in each quadrant. Within either
report Alice's entropy is $`\log_2 1152`$ and there are
192 equiprobable losses. Reverse hashing gives $`\log_2 6`$.

**Five hits with mixed losses.** Their weight among
all pairs is $`4/9`$. The two orientations are coherent.
In the reverse direction the state is degradable. In a
purification at either orientation, Alice has the two
majority edges and two passive singleton labels. Bob has
the two active survivors. The losses contain the other
two active sites and copies of the passive labels. For
the joint Bob-environment marginal the two orientations
already have no cross terms, since Alice's orientation
labels are orthogonal. To degrade Alice to that marginal
measure her orientation, copy the passive labels into the
appropriate loss slots and use the $`(4,2,1)`$ reverse
degrading channel on each active edge. The two possible
orientations put these outputs into opposite slots. This
preserves the complete Bob reference. Alice's entropy
is $`\log_2 1152`$ and the 256 losses are equiprobable.
Thus the exact reverse rate of this component, considered
separately, is $`\log_2(9/2)`$.

For the forward upper bound, dephasing Bob's orientation
removes at most one bit of coherent information per mixed
factor. In detail, this dephasing can commute through
Alice's refined actions and is an average of two phase
unitaries. In any conditioned state it increases receiver
entropy by at least zero and joint entropy by at most one.
Apply to all such factors before receiver decoding.
The dephased state splits into two $`C`$ factors plus
spectators at known orientation, allowing the zero bound
in this direction. Thus charge one bit per mixed factor
to the original coherent protocol.

**Five hits with same-half losses.** Their weight among
all pairs is $`1/9`$. Once this component is fixed its
orientation and two majority edges are local flags
independent of the rank-sixteen singleton state. Charge
four bits. None of these component calculations supplies
a physical free report of whether losses are mixed.

These first comparisons give $`16/9`$ forward and
$`(12\log_2 3+4)/9`$ reverse. The
second construction below
makes the forward bound much sharper. Here is the improvement.

## A second receiver on the measured state

For four hits, fix Alice's majority halves. In each block
take the normalized uniform vector with terms

```math
|\{i,j\},z\rangle_A\,|i\rangle_{B_M}\,
                            |z\rangle_{B_D}\,|j\rangle_F ,
        \qquad i\ne j,\quad i,j,z\in\{0,1,2,3\}.
```

Give one Bob the registers in the low halves and another
the high halves, so each gets one majority and one singleton
register. Attach the quadrant labels and symmetrize by a
common fair exchange of receivers across the two axes.
Tracing either receiver and $`F`$ leaves exactly the required
state. Indeed the traced singleton records a passive label
on a majority hit, and the traced majority site together
with $`F`$ records the occupied edge on a singleton hit.
Average over the two majority patterns. The actual
four-hit state is receiver-extendible, so its forward rate
is **zero**. Giving the pattern of singleton hits to Alice
in the earlier upper bound lost two bits here.

For five hits put $`R=\rho_M`$, $`N=\rho_D`$. The mixture
$`C_*=(2R+N)/3`$ also has a second receiver. Use cells
$`i,j,k,l`$ with two within-half coordinates each and let
$`i\sim j`$ mean they differ at both sites. Write
$`A_t[i,j;k]`$ for the Alice word with majority $`t`$,
the two unordered pairs from $`i,j`$, and singletons $`k`$.
For each bit $`a`$ and cell $`k`$ form the symmetric vector

```math
\begin{aligned}
 v_{a,k}={}&
   \sum_{i\sim j}|A_a[i,j;k]\rangle|a,i\rangle|a,j\rangle\\
  &+\sum_{l\sim k,\,j}|A_{1-a}[l,k;j]\rangle
     \big(|1-a,l\rangle|a,j\rangle+
                   |a,j\rangle|1-a,l\rangle\big).
 \end{aligned}
```

Both $`i`$ and $`j`$ vary in the first sum. The squared norm
is $`432`$. Mix the normalized projectors uniformly over
the 32 choices of $`a,k`$. With the second receiver fixed at
$`(a,j)`$ the remaining terms are the two coherent orientations
of the mixed loss $`(j,k)`$. With it fixed at $`(1-a,l)`$
they give the singleton vector at the two lost pairs made
by $`l,k`$. Each mixed loss occurs twice and each singleton
loss four times. Thus the marginal weights are
$`2\cdot4608`$ and $`4\cdot1152`$ before normalization, as
claimed. The actual five-hit state is
$`(3/5)C_*+(2/5)R`$. Only the latter fraction needs the
one-bit dephasing estimate. These extensions can be
purified symmetrically as above.

The resulting upper rates per measured pair, including arbitrary
collective one-way continuation, are

```math
Y_{A\to B}\le\frac29,\qquad
   Y_{B\to A}\le\frac{12\log_2 3+4}{9}
                    =2.5577277787\ldots .
```

Use the product argument on each true string of components
and average. In particular the [local two-way response](local.md)
demonstrates a strict improvement over either fixed
one-way continuation. The [rate per original call](halves.md#transcript-and-rate)
uses the factor $`3/16`$ in the leading term. This comparison
concerns subsequent direction. A public count, two relabelings
and the first bit have already been used.
## A forward protocol at positive rate

The same calculation
also gives a useful lower control. Apply it only on the
five-hit inputs. Within each half label the four sites
$`0,1,2,3`$ and set $`T=\{0,1,2\}`$. For one axis choose
permutations $`\pi_0,\pi_1`$ of the four sites and independent
real signs $`\lambda_h(i)`$ on $`T`$ in each half. Write
$`U_h|i\rangle=\lambda_h(i)|\pi_h(i)\rangle`$ with the
fourth sign one. Given a majority bit $`h`$ let

```math
|\chi_h\rangle=
 \frac1{\sqrt3}\sum_{z\in T}
 \left(\prod_{i\in T\setminus\{z\}}\lambda_h(i)\right)
 \lambda_{1-h}(z)
 |\pi_h(T\setminus\{z\}),\pi_{1-h}(z)\rangle .
```

The uniform average of this projector over the choices
is $`I_{24}/24`$. The singleton signs remove the off-diagonal
terms and permutations give a uniform diagonal.
Use independent choices on the two axes. For each joint
choice $`r`$, out of $`N`$ equally weighted ones, Alice uses
the single operator

```math
\frac{24}{\sqrt N}\sum_{h=0}^1 |h\rangle
     \big(\langle h|\otimes\langle\chi_h^{(1)}|
                         \otimes\langle\chi_h^{(2)}|\big) .
```

Her two majority bits are encoded as one on this class.
The projector average gives completeness, with an extra
local failure map off the class. She sends $`r`$. Bob uses
the inverse signed permutation on each site, coherently
controlled by its survivor half, and keeps that half bit.

On a mixed input each axis now has a common coherent
superposition of ordered distinct triples from $`T`$,
with the labels corresponding to Bob's site and the two
lost sites. Indeed a term chooses one singleton and
orders the other two sites. The signs on the surviving
site cancel. The remaining signed permutations refer
only to the two losses, independently of the orientation.
The two bits therefore share a Bell pair. On a singleton
input the bits are opposite and dephased. Within each
component Alice's marginal is the same, so the weights
are unchanged. After discarding the site labels, the two
bits have state

```math
\tfrac45\Phi_2+
       \tfrac1{10}(|01\rangle\langle01|+|10\rangle\langle10|).
```

Forward hashing gives $`4/5-h_2(1/5)>0`$ bits per five hits.
Here $`h_2`$ is binary entropy in bits. Reverse hashing of
the original five-hit state without this protocol gives
$`(4/5)\log_2(9/2)+4/5-h_2(1/5)`$ from the two sets of
orthogonal loss vectors. These controls leave gaps to the
one-way upper bounds. The [physical check](../checks/direction.py)
tests both receiver extensions, the complex matrix-unit
identities of the subset maps and the signed permutations.
