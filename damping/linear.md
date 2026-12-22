# Linear parities cannot improve on revealing the orientations

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

After the [same public bit](readout.md#inputs-and-observable),
one can compare many orientation bits at once. Good error
correcting codes let the labs learn the disagreement pattern
using substantially fewer than one parity per five-hit pair.
Could the remaining coherent alternatives then raise the yield?

**Result.** For a fixed binary linear syndrome procedure
recovering the pattern with vanishing error, the optimum
after unrestricted joint PPT decoding is **$`8/3`$ ebits per
measured pair**, including the four-hit outcomes. Ordinary
local operations attain it. This statement allows arbitrary
sequences of binary matrices, including those with dependent
checks and those achieving the limit of reliable compression.
It requires that the two labs first project the specified
local syndromes. An adaptive choice of the next check, a
different measurement of the joint parity, and a decoder
that does not learn the pattern are separate cases.

The proof has two parts. We first compute a quantum value
for a binary code, including all off-support input labels.
We then bound that value by the uncertainty left by a
classical syndrome. All logarithms are binary.

## What the labs actually do

On $`n`$ five-hit pairs let $`X`$ be the vector of Alice's
majority halves, $`Y`$ that of Bob's survivor halves after the
public relabeling. The squared history law is uniform $`X`$
and $`Y=X+D`$ over the binary field, with $`D`$ an independent
string of bits equal to one with probability $`1/5`$. In the
state $`D`$ is a mixture index. At zeroes of $`D`$ the two
orientations are coherent.

Fix a binary matrix $`H`$ and project the local registers onto
the values of $`HX`$ and $`HY`$, reporting both publicly. A lab
can add the indicated bits into local zero ancillas and read
only those ancillas. The orthogonal projectors cover **all**
labels and require no initial entanglement. The result tells
the labs $`HD`$, and $`HX`$ is independent of $`D`$. This is the
bilateral parity idea used in
[Bennett et al.](https://arxiv.org/pdf/quant-ph/9604024)
and [Vollbrecht and Verstraete](https://arxiv.org/pdf/quant-ph/0404111)
in a different setting. Neither individual orientation nor
the inaccessible loss is used as a public control here.

## Exact conditional overlap

First condition in the proof on $`D=d`$, with $`k`$ ones and
$`m=n-k`$ zeroes, as well as the two reports. On the ones
the orientation is already recorded by the loss. We may
give it to the decoder for an upper bound. Once $`d`$ is
known the lab can read it on those positions without any
additional disturbance. The majority rectangles there can
also be read by Alice, leaving rank $`16^k`$.

Let $`C=\ker H`$ and let $`C_d`$ consist of the words of $`C`$
vanishing on the ones of $`d`$, restricted to the remaining
$`m`$ positions. The orientations there range uniformly
over a translate $`A`$ of $`C_d`$. A syndrome picks a translate,
without selecting a particular member. Define

```math
W_B(z)=\sum_{u\in B} z^{|u|},\qquad
 R_d=16^k 4^m W_{C_d}(9/16).
```

The best conditional PPT overlap at rank $`K`$ with the stated
information is exactly $`\min(1,R_d/K)`$. This includes
$`C_d=\{0\}`$ and the empty string.

To see the upper bound, on a mixed position use $`V/(4L)`$
as in [the readout proof](readout.md#two-prices-on-the-same-space).
It dominates the mixed state. On $`m`$ positions project the
tensor comparison onto the orientations in $`A`$ on both
sides and divide by the true probability $`|A|/2^m`$.
After transposition a term from orientations $`x,x'`$ goes
from $`(x',x)`$ to $`(x,x')`$. Distinct ordered pairs of
orientations have orthogonal domain spaces and orthogonal
range spaces, so their trace norms add. For one fixed
diagonal orientation the norm is $`8L/(4L)=2`$. For one
fixed off-diagonal orientation it is $`(9L/2)/(4L)=9/8`$.
These are the equal-sum blocks in (2) of that proof. The
ratio is $`9/16`$. Thus the norm after conditioning is

```math
\frac{4^m}{|A|}\sum_{x,x'\in A}(9/16)^{|x+x'|}
              = 4^m W_{C_d}(9/16).
```

Multiply by $`16^k`$ and apply the swap bound. In particular
this argument does not form a classical mixture of the
orientations on the mixed positions.

For attainment use [the positive mixed test](ppt.md#two-positive-tests-for-the-lower-estimate)
$`T_M`$ on each of the $`m`$ positions. Compress its tensor
product to $`A`$ at both labs. This is a local real projection,
so the transposed norm is still at most one. Within a fixed
loss and orientation the single-coordinate row sum is four.
To the opposite orientation the row sum is $`9/4`$.
Thus every physical row has the same sum
$`4^m W_{C_d}(9/16)`$. There are no entries on the other
rows. The matrix is positive and entrywise nonnegative,
so the row sum is its norm, attained on the uniform
loss vectors. Tensor with $`16^k`$ times the rank-$`16^k`$
maximally entangled projector on the other positions.
Divide the resulting test by $`\max(K,R_d)`$. It is a positive
contraction of transposed norm at most $`1/K`$. By
[Rains, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047#page=6)
it supplies the asserted overlap. On incompatible input
flags or zero-probability local sectors, complete by ordinary
local failure. A guessed $`d`$ may be wrong. Apply the
corresponding complete procedure and charge the entire
probability of incorrect guesses as a possible loss.
No exact readout of $`d`$ is assumed in the actual protocol.

## The coding inequality

For $`J`$ a random subset of coordinates write $`C[J]`$ for the
subcode supported on $`J`$. The key finite inequalities are

```math
\log_2 W_C(9/16)
 \le \mathrm{𝔼}_{J}\dim C[J]
 \le H(D\mid HD),\qquad
             \Pr(i\in J)=h_2(1/5)
```

with independent inclusions. Here $`h_2`$ is binary entropy.
They apply to **every** binary linear code. The first
inequality is [Abawonse, Hązła and O'Donnell, Theorem 4](https://arxiv.org/pdf/2508.06940#page=5)
in the binary case followed by monotonicity in the erasure
probability. For earlier bounds see
[Samorodnitsky and Sberlo](https://arxiv.org/abs/2008.07236).
The second uses the more-capable order for the equal-capacity
erasure and symmetric channels, discussed by
[Erez, Ordentlich and Shamai](https://arxiv.org/abs/2401.14710).
Here is a direct proof for the parameters needed.

**Weighted words.** Give each coordinate its own argument
in $`[0,1]`$, so $`W=\sum_{u\in C}\prod_{i:u_i=1} z_i`$.
With the other arguments fixed, $`W=A+z_i B`$ with $`0\le B\le A`$.
Indeed the difference $`A-B`$ is the sum on $`C`$ of the weight
on the other coordinates times $`(-1)^{u_i}`$. Expand each
factor on coordinate $`j\ne i`$ as
$`(1+z_j)/2+[(1-z_j)/2](-1)^{u_j}`$. All coefficients are
nonnegative, and any character sums on $`C`$ to either zero
or $`|C|`$. The zero word ensures $`A\ge1`$.

For $`0\le z,t\le1`$,

```math
\log_2(1+zt)
         \le \log_2(1+z)\log_2(1+t).
```

Indeed $`s\mapsto \log_2(1-z+z2^s)`$ is convex on $`[0,1]`$
and lies below its endpoint chord. Use $`s=\log_2(1+t)`$.
With $`t=B/A`$ the logarithm of $`W`$ can therefore only
increase on average if we round $`z_i`$ to one with probability
$`\log_2(1+z_i)`$ and to zero otherwise. Do this independently
in every coordinate. At the end the logarithm equals
$`\dim C[J]`$. For $`z_i=9/16`$ the inclusion probability
$`\log_2(25/16)`$ is less than $`h_2(1/5)`$, since
$`(25/16)^5<5^5/4^4`$. Enlarging $`J`$ proves the first inequality.

**Erasure versus bit flip.** For a single binary input of
bias $`q`$, a flip with probability $`p=1/5`$ transmits
$`h_2(p+(1-2p)q)-h_2(p)`$ bits of mutual information,
at most $`(1-h_2(p)) h_2(q)`$. To prove this put
$`g(z)=1-h_2((1-z)/2)`$. Then $`g(z)`$ is an average of
$`z^{2i}`$, $`i\ge1`$, with weights
$`1/[\ln(2)\,2i(2i-1)]`$ by expansion and continuity.
For $`a,b\in[0,1]`$ the two powers decrease together in $`i`$,
so $`g(ab)\ge g(a)g(b)`$. Take $`a=1-2p`$ and $`b=|1-2q|`$.
The right side of the information inequality is exactly
the information transmitted by erasure with probability
$`h_2(p)`$. Replace bit channels one by one, conditioning on
the other outputs. The single-bit inequality applies to the
conditional input law by memorylessness. Thus mutual
information about any input word cannot decrease.

Take the input uniform on $`C`$. Its residual entropy under
erasures is $`\mathrm{𝔼}\dim C[J]`$ because each posterior is
uniform on a translate of that subcode. For flips the
output syndrome equals $`HD`$. Given this syndrome the
output is uniform on the corresponding translate and gives
no additional information about $`D`$. The residual entropy
of the input is exactly $`H(D\mid HD)`$. This proves the claim.

## Physical consequence

The uncertainty bound
$`H(D\mid HD)\le 1+n\Pr\{\widehat D\ne D\}=o(n)`$ holds
when the reports permit reliable block recovery. It suffices
even to have residual entropy $`o(n)`$. Since
$`W_{C_d}\le W_C`$ at the chosen argument, the extra logarithm
in the exact conditional overlap is uniformly $`o(n)`$.
By concentration $`k/n\to1/5`$. The upper rate on five hits
is therefore $`12/5`$ with a strong converse at any larger
fixed rate. A decoder with access to the four-hit states
adds at most three bits apiece by the separable comparison
in [the list argument](readout.md#lists-and-rates).
This gives $`(12+5(12/5))/9=8/3`$.

Both labs can always disclose their individual orientation
strings **after** the linear projections. The projectors
are diagonal, and no further information inside a fixed
orientation was measured. The [local pure response](halves.md)
then yields ranks four on $`M`$, sixteen on $`D`$ and eight
on four hits. Its mean reaches the upper bound. The full
[pooling formula](halves.md#transcript-and-rate)
has leading coefficient $`1/2`$, below three rails. The
statement concerns asymptotic yield. A single retained
codeword can still change a finite overlap.

## Other reports and the boundary

Different fixed matrices $`H_A,H_B`$ on the two sides leave
orientations in translates of $`\ker H_A\cap\ker H_B`$
once $`d`$ and the singleton orientations are fixed. If the
two reports suffice, the stacked syndrome also suffices.
With it and an independent uniform $`X`$ one can simulate both
reports with their correct law given $`D`$. The same conclusion
holds if only Alice sends $`H_AX`$ and Bob can decode from
that message and $`Y`$, since $`Y`$ is uniform independent of
$`D`$ and $`H_AX=H_AY+H_AD`$. For that upper bound grant the
full $`d`$ directly without requiring Bob to measure his $`Y`$.
The conditional orientation constraint is still a translate
of the appropriate subcode. A fixed set of check rows in
any order has the same projectors. A row choice depending
on previous results can correlate the remaining code with
the error pattern. It is outside this proof.

For example with no checks $`W_{C_d}(9/16)=(25/16)^m`$.
The conditional formula then gives the mixed value $`25/4`$
per mixed position and sixteen per singleton, if the pattern
is supplied from outside. The uncertainty is linear in
$`n`$. One cannot insert a correct guess for free.
