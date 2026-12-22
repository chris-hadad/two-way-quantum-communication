# A reply can matter even when the final decoder is fixed in power

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

Consider the [same public input](readout.md#inputs-and-observable).
The two labs want to determine the string of disagreements
between their orientations before proceeding. On the five-hit
bank the sender of the first message can choose **any**
diagonal instrument on that lab's orientation string alone.
This allows stochastic messages, arbitrary nonlinear codes,
long strings, phases and local controlled memories. Keep all
the physical labels. Suppose the message and the other lab's
own orientation string suffice for vanishing block error on
the disagreements. That lab need not read its string.

**The best possible rate is exactly $`8/3`$ ebits per measured
pair**, even with arbitrary joint PPT processing after the
message. The same holds for simultaneous messages of this kind
that together solve the decoding problem. Local disclosure
of both orientations attains the bound. The [adaptive
construction](adaptive.md) can exceed it with the same
permission for the final decoder. It still falls short of
three rails. The distinction is between which local projections
are chosen before proceeding. It is not an assertion about
feedback in the choice of channel inputs.

The [linear argument](linear.md) was the initial case. Here
we replace its code symmetry with a comparison between a
Hamming kernel and ordinary relative entropy. This section
uses only the original binary flip probabilities and the
[transposed physical blocks](readout.md#two-prices-on-the-same-space).
The conclusion is independent of the code-weight theorem.

## A binary inequality

For an $`n`$-bit word $`x`$, let $`W_x`$ be the output distribution
of independent bit flips with probability $`1/5`$ on input $`x`$.
For any input law $`p`$ write $`q=\sum_x p_x W_x`$ and put

```math
f_x=p_x\,2^{D(W_x\Vert q)/2},\qquad
       K_{xx'}=(9/16)^{|x+x'|}.
```

Here $`D`$ is ordinary relative entropy in bits and $`+`$ denotes
binary addition. Then

```math
f^\top K f\le1.
\quad\text{(1)}
```

The input distribution may have zero entries and arbitrary
correlations.

To prove it write the single-bit matrix as $`L L^\top`$ with
nonnegative unit rows in the first quadrant and mutual angle
$`\phi=\arccos(9/16)`$. Take the first row $`(1,0)`$. For a
nonnegative vector $`v`$ on the channel outputs let

```math
M_x(v)=\prod_y
       \left(v_y/\sqrt{W_x(y)}\right)^{W_x(y)} .
```

This is increasing, homogeneous and concave by the weighted
geometric mean inequality. For a unit vector $`v`$ it equals
$`2^{-D(W_x\Vert v^2)/2}`$ with $`v^2`$ the entrywise square.
The claim needed is that for any nonnegative vector $`u`$ on
the columns of $`L^{\otimes n}`$ there exists $`v\ge0`$ with
$`\|v\|_2=\|u\|_2`$ and

```math
(L^{\otimes n}u)_x\le M_x(v)
                           \quad\text{for every }x .
\quad\text{(2)}
```

First take one bit and a unit vector $`u`$ at angle $`s`$.
We may clamp $`s`$ to $`[0,\phi]`$, since replacing a larger
angle by $`\phi`$ increases both row products. Let
$`\beta=\arcsin\sqrt{1/5}`$ and
$`\theta=\pi/2-2\beta=\arccos(4/5)`$. Use the unit vector
$`v`$ at angle $`t=\beta+\theta s/\phi`$ after clamping.

For the first channel row, in natural logarithms,

```math
D_{\rm nat}({\rm Ber}(1/5)\Vert{\rm Ber}(\sin^2 t))
                  \le -4\ln\cos(t-\beta).
```

Both sides vanish at $`\beta`$. The derivative on the left
is $`2\sin(t-\beta)\sin(t+\beta)/(\sin t\cos t)`$.
It is at most $`4\tan(t-\beta)`$ since
$`\sin(2\beta)\le\sin(2t)`$ throughout this interval.
Thus $`M_0(v)\ge\cos^2(t-\beta)`$. For
$`0\le a\le\theta`$, we have
$`\cos^2 a\ge\cos(3a/2)`$. Indeed, putting $`z=\cos(a/2)`$
the difference is
$`(z-1)(4z^3-4z-1)`$, which is nonnegative on $`[0,1]`$.
Also

```math
\cos(3\theta/2)=\tfrac35\sqrt{9/10}>9/16 .
```

Hence $`3\theta/2<\phi`$ and $`M_0(v)\ge\cos s`$.
Reflection about angle $`\pi/4`$ gives
$`M_1(v)\ge\cos(\phi-s)`$. Homogeneity handles other lengths,
including zero.

For the induction write the input to (2) as $`u_{ij}`$ with
$`i`$ one bit. For each $`j`$ choose a first-bit vector
$`v_{\cdot j}`$ dominating $`Lu_{\cdot j}`$ as in (2).
For each first output $`y`$ apply the induction hypothesis
to $`v_{y\cdot}`$ on the other coordinates, producing
$`w_{y\cdot}`$. The total squared norm is unchanged.
For input $`(a,b)`$, the remaining-coordinate geometric
means are at least $`(L^{\otimes(n-1)}v_{y\cdot})_b`$.
Apply $`M_a`$ over $`y`$. By monotonicity and superadditivity
of this homogeneous concave function the result is at least

```math
\sum_j (L^{\otimes(n-1)})_{bj} M_a(v_{\cdot j})
                 \ \ge\ (L^{\otimes n}u)_{ab}.
```

The nested geometric means equal the product-law mean because
the exponents factor. This proves (2).

For $`f\ge0`$ the norm of $`(L^{\otimes n})^\top f`$ is attained
against a nonnegative unit vector. For the corresponding
$`v`$ put $`r=v^2`$. By (2) this norm is at most

```math
\begin{aligned}
 \sum_x p_x 2^{[D(W_x\Vert q)-D(W_x\Vert r)]/2}
   &\le \sum_x p_x \sqrt{\sum_y W_x(y)r_y/q_y}\\
   &\le \sqrt{\sum_y r_y}=1 .
 \end{aligned}
```

The first step is geometric versus arithmetic mean and the
second is concavity of the square root. All entries of $`q`$
are positive. Zero entries of $`r`$ are included by continuity.
Squaring proves (1).

## Applying it to a real message

Suppose Alice sends a message $`t`$ using only $`X`$. Conditional
on this message the squared law of her orientations is some
$`p`$, while $`Y`$ is still $`W_X`$. The label basis was retained,
so the action on each surviving label is multiplication by
the square root of its weight, up to local phases and
controlled isometries. One can purify the local memory and
give it to Alice for the upper bound. Dependence on $`t`$ in
the next definitions is implicit. Put

```math
g_x=-\log_2 p_x-D(W_x\Vert q)\quad (p_x>0).
```

This is nonnegative since $`q\ge p_xW_x`$. Its conditional
mean is $`H(X\mid Y,t)`$. If $`X+Y`$ is recovered with
vanishing error from $`Y,t`$, the unconditional mean is
$`o(n)`$ by Fano's inequality. This weaker entropy assumption
is sufficient.

First restrict Alice's orientation labels in the proof to
$`S=\{x:g_x\le n\epsilon\}`$ on the support of $`p`$. These
are projectors for analysis. The discarded mass averaged
over messages is $`o(1)`$ for fixed $`\epsilon>0`$. The
restriction changes the unconditional overlap by $`o(1)`$
including all cross terms. In detail, for an effect bounded
by the identity the square root of the success weight on a
state is at most the sum of the corresponding square roots
on its two diagonal compressions. Apply the Hilbert-Schmidt
triangle inequality to the effect and state square roots with
the two complementary projections inserted. The same
inequality holds after averaging, by Cauchy-Schwarz.

Condition on a disagreement string $`d`$ and write $`k=|d|`$.
It is independent of Alice's first message. We can grant
$`d`$ in the upper bound. At its ones the orientation is
already dephased. On its zeroes use the [positive mixed
comparison](linear.md#exact-conditional-overlap), including
the impossible rows, with the actual orientation amplitudes.
The diagonal orientation norm is four, the crossed norm
$`9/4`$. Each singleton contributes sixteen. More explicitly,
replace each mixed state by $`V/(4L)`$ and keep the actual
singleton state. Apply the same diagonal weights to Alice's
orientation labels and restrict to $`S`$. The resulting
operator dominates the retained input. Its transposed trace
norm is at most

```math
4^{n-k}16^k
 \sum_{\substack{x,x'\in S\\x_d=x'_d}}
       \sqrt{p_xp_{x'}}(9/16)^{|x+x'|}.
```

Here $`x_d`$ denotes the substring at the ones. In the
unconditioned orientation expansion every matrix block had
coefficient $`2^{-n}`$, now replaced by $`\sqrt{p_x p_{x'}}`$.
This calculation sums over the actual mixture of singleton
orientations. There is no extra factor for their number.
Drop the equality restriction and use
$`\sqrt{p_x}\le 2^{n\epsilon/2} f_x`$ on $`S`$. The sum
is at most $`2^{n\epsilon}`$ by (1), on every message.

On typical strings $`k/n`$ approaches $`1/5`$, so the swap
bound rules out any fixed rate greater than $`12/5`$ on five
hits, even with vanishing overlap replaced by overlap
bounded away from zero. Take $`\epsilon`$ down to zero.
The same proof works if Bob sends the first message by
symmetry of the two **bit laws**. In the quantum estimate
place the diagonal filter on Bob's side, taking its transpose
in the conjugated comparison. The two orientation strings
agree on the mixed positions. If both labs independently
generate messages at once and the joint transcript predicts
the pattern, the recipient of the first message could
simulate the other message from its own string and local
coins. For an upper bound include that second operation
within the unrestricted continuation. Public randomness
is conditioned on throughout.

As in [the list bound](readout.md#lists-and-rates), account
for the four-hit bank by its separable comparison before
the swap estimate. Those inputs can be used in the
continuation. The first one-way experiment here acts only
on the orientation string and local ancillas, with no
spent entanglement. The other count classes add at most
order $`v^2`$ per use in the small-survival comparison.
Revealing both orientations attains $`8/3`$ bits per pair
after either a classical diagonal filter or the equivalent
coherent implementation, using the same pure response as
in [the linear case](linear.md#physical-consequence).
Thus the coefficient is $`1/2`$ in this task.

The argument does **not** replace the orientation law by a
fresh binary flip after an arbitrary two-way conversation.
In particular, conditioning on the outcome of a comparison
between two local parities can substantially change the
error probability. The next calculation uses this change.
## Sharp constant of the binary inequality

The second proof below
in fact gives the largest possible base in (1) in place
of $`9/16`$. For a flip of probability $`1/5`$ it is

```math
r=2^{h_2(1/5)}-1=0.6493848884\ldots .
```

A fair input at length one gives $`(1+r)2^{-h_2(1/5)}`$
at this base, so it cannot be increased. Here is a
one-coordinate proof for (2), using the same induction
and last averaging step as before. For this calculation
write $`h=(\ln2)h_2(1/5)`$ and $`\delta=3/5`$.

Use two positive real unit rows of inner product $`r`$,
for example $`(u,v)`$ and $`(v,u)`$ with $`u>v>0`$ and
$`2uv=r`$. For a nonnegative unit input vector let their
two inner products be $`A_0,A_1`$. Put
$`t=\ln(A_0/A_1)`$ and $`T=\delta\ln 2`$. Inverting their
Gram matrix gives

```math
A_0 A_1=\frac{1-r^2}{2(\cosh t-r)} .
```

If $`t\ge T`$, use the first channel row as the probability
distribution of the squared witness coordinates. The two
geometric means in (2) then equal $`1`$ and $`\exp(-T)`$
and both inequalities hold. For $`t\le-T`$ exchange rows.

For $`|t|\le T`$ use squared coordinates
$`(\exp(t/\delta),\exp(-t/\delta))/(2\cosh(t/\delta))`$.
The squared geometric means are
$`\exp(h\pm t)/(2\cosh(t/\delta))`$. Both comparisons
therefore reduce to

```math
\cosh t-1\ge(1-r)(\cosh(t/\delta)-1).
```

For $`t>0`$ the ratio of the two hyperbolic cosine
differences decreases. It is the square of
$`\sinh(t/2)/\sinh(t/(2\delta))`$, and $`x\coth x`$
increases because $`\sinh x\cosh x>x`$ for $`x>0`$.
At $`T`$ the inequality holds since

```math
2(\cosh T-r)-(1-r^2)\exp T
             =(\exp(-T/2)-r\exp(T/2))^2\ge0 ,
```

using $`\exp h/(2\cosh(T/\delta))=\exp(-T)`$.
Evenness and the value at zero complete the proof.
This proves (1) at the sharp base. At $`9/16`$ the bound
is strict for every distribution with at least two
positive entries. [The numerical checks](../checks/noise.py)
include a violation at $`0.65`$, biased and sparse inputs,
and a separate tensor witness computation.
