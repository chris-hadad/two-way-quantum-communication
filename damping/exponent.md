# An exponential limit on adaptive transmission

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

How quickly does success become unlikely above the upper curve?
We bound the overlap with the desired entangled state for every
block length. Our bound implies an exponential strong converse
for generating entanglement through independent amplitude damping.
It applies to the original two labs with arbitrary feedback. Its
exponent is sharp under separable (SEP) operations and under
completely PPT-preserving operations. Whether
LOCC alone attains this exponent throughout, or even attains the
capacity of those larger classes, is open here.

The [December revision](complementary.md) of Pirandola’s paper also gives the exact enlarged capacities and a fixed-population statement. We keep the finite overlap bound and matching exponent separate from that agreement.

## Result

Use the [operational conventions and sectors](sector.md).
Let $`N`$ be the number of physical calls, $`K`$ the Schmidt rank
of the maximally entangled target, $`r=N^{-1}\log_2 K`$, and
$`F`$ its overlap with the actual unconditional output. Count all
failure outcomes. At survival $`0< v< 1`$ put

```math
 \begin{aligned}
 I(x,y)&=h(y)-x h(y/x),\\
 A_v(x,y)&=x D_2(y/x\Vert v),\\
 E_v(r)&=\min_{0\le y\le x\le1}
        \{A_v(x,y)+[r-I(x,y)]_+\}.
 \end{aligned} \quad\text{(1)}
```

Here $`h`$ is binary entropy and $`D_2`$ is Bernoulli relative entropy
in bits. At $`x=0`$ the perspective terms vanish. In the classical binary Z-channel, $`x`$ is the fraction of ones
at the input and $`y`$ the fraction at the output. A zero always
stays zero. A one survives with probability
$`v`$. The expression is the specialization of the classical
[Dueck–Körner exponent](https://arxiv.org/pdf/1701.06545).
The proof below does not assume a classical representation of an
adaptive quantum protocol.

**For every such protocol, even with PPT assistance,**

```math
                       F\le 2^{-N E_v(r)}. \quad\text{(2)}
```

For any sequence of target ranks with $`r\to r_0< \infty`$ the
optimal values $`F_N^*`$ for SEP and PPT assistance both satisfy

```math
                   \lim_{N\to\infty}-N^{-1}\log_2 F_N^*
                     =E_v(r_0). \quad\text{(3)}
```

The entanglement generation capacity in these two models is

```math
 C_v=\max_{0\le x\le1}\{h(xv)-x h(v)\}
    =\log_2\!\left(1+v(1-v)^{(1-v)/v}\right). \quad\text{(4)}
```

In particular the slope of (4) at zero is $`1/(e\ln2)`$ and
$`C_{1/2}=\log_2(5/4)`$. For ordinary LOCC these are upper bounds.
A separate direct construction attains $`\log_2(3)/3`$ to first
order under LOCC. At $`v=0`$ the best overlap is $`1/K`$ and at
$`v=1`$ it is $`\min(1,2^N/K)`$, already by LOCC. The constant ground-state channel
cannot create a non-PPT state from a PPT input. For the identity,
teleporting every call with a Bell pair simulates the experiment.
The rank-$`2^N`$ maximally entangled resource is dominated by $`2^N`$
times its dephased separable version. Apply the same target test
as in the sector proof. Direct transmission attains these values.

[Pirandola's sector curve, simulation and replicated
converse](https://arxiv.org/html/2611.29650v1#A4) supply the
starting point. That work obtains (4) as an upper bound for the
ordinary two-way problem. The argument here tracks the probability
of each full count history and applies two bounds **to the same
history**. It does not need an optimized-probe reduction or an
assumption that regularized relative entropy is distillable by LOCC.

## Preserve the reference through each counted channel

For an $`s`$-site input sector of weight $`k`$ the channel is exactly
simulable by LOCC using the output on the maximally entangled
weight-$`k`$ probe. Here is the construction, following
[Pirandola, Appendix B](https://arxiv.org/html/2611.29650v1#A2).
Independent signs and permutations on the $`s`$ sites give a finite
group of unitaries $`U_g`$ on that input sector. Averaging conjugation
dephases the strings, then makes the diagonal uniform. Each
unitary passes through the physical channel with the corresponding
output correction, since signs and site permutations are symmetries.

For input-sector dimension $`d`$, let $`\Phi_d`$ denote the normalized
maximally entangled projector. Use effects
$`d^2 (U_g^\dagger\otimes I)\Phi_d(U_g\otimes I)/|G|`$ on the
input and Alice's share of the resource. Their sum is the identity
by the twirl. Before applying the channel to Bob's half of an
ideal pair, the unnormalized teleported matrix for effect $`g`$ is
$`U_g\rho U_g^\dagger/|G|`$ by contraction in the string basis.
The physical channel on the other half commutes with Alice's
measurement. Bob undoes the output unitary. This is an identity
of channels, including on an input entangled with arbitrary
memories. The resource is the mixture over $`q`$ with probabilities
$`p(q|k)=\binom{k}{q}v^q(1-v)^{k-q}`$ of the normalized states
$`\tau_{s,k,q}`$ in [the sector proof](sector.md). Thus one can
expand the simulation linearly into trace-preserving channels
using each normalized resource, with those same scalar weights.
No hypothetical loss measurement on the original output is needed.

## Pay for a whole history

Fix a complete adaptive $`N`$-call protocol. Run $`s`$ independent
replicas. In step $`i`$ apply the $`s`$ copies of that step in parallel.
Only replicas are independent. All classical histories and local
environments within one run may be retained in the two memories.
The test on all outputs has probability $`F^s`$ and its projector,
after local reordering, has rank-one maximally entangled target
of Schmidt rank $`K^s`$.

At each step upper bound the current input by $`s+1`$ times its
pinching on total input weight of the $`s`$ transmitted qubits.
Indeed for a positive matrix and $`s+1`$ orthogonal projections
summing to the identity this follows by Cauchy–Schwarz on its
square root. All later maps and the final test preserve the order.
Doing this successively costs at most $`(s+1)^N`$ on the overlap.
After pinching, record the weight $`k_i`$, simulate that sector,
and expand its resource over the surviving weight $`q_i`$. These
extra records are for the mathematical expansion. The original
adaptive operations still get their original registers.

Fix a particular sequence $`(k_i,q_i)_{i=1}^N`$ and factor out
$`P=\prod_i p(q_i|k_i)`$. The remaining maps are trace
nonincreasing. Each specified input weight is one outcome of
a local projection and each simulation with the given normalized
resource is a channel. So this term contributes at most $`P`$.
Independently, replace each such resource by its separable
comparison. On every introduction the original positive input is
dominated after the replacement at cost
$`R_i=\binom{s}{q_i}/\binom{k_i}{q_i}`$. In the replaced path
all interleaving maps preserve PPT, including their tensor powers
and the selected local projections. The output is subnormalized
PPT. Its overlap is at most $`1/K^s`$. Thus

```math
 F^s\le (s+1)^N
 \sum_{(k_i,q_i)} P\min\!\left(1,K^{-s}\prod_i R_i\right). \quad\text{(5)}
```

No conditioning on the probability of a projection after the
replacement occurs. Such a conditioning would change the subsequent
memory law. Arbitrary reference systems on the labs' own sides are
permitted. The PPT maps here are completely PPT-preserving, so the
replicated interleavings have exactly the property used in (5).

Let $`x_i=k_i/s`$ and $`y_i=q_i/s`$. The binomial bounds
$`2^{b h(a/b)}/(b+1)\le\binom b a\le2^{b h(a/b)}`$
follow by evaluating the binomial distribution at a mode with
parameter $`a/b`$, including endpoints by continuity. They give

```math
 p(q_i|k_i)\le2^{-s A_v(x_i,y_i)},\qquad
 R_i\le(s+1)2^{s I(x_i,y_i)}.
```

There are at most $`(s+1)^{2N}`$ sequences. For any such sequence
write bars for means across the $`N`$ calls. Its exponential cost is

```math
 \overline{A_v}+[r-\overline I]_+
     =\max\{\overline{A_v}, r+\overline{A_v-I}\}
     \ge E_v(r).
```

Indeed both $`A_v`$ and
$`A_v-I=-h(y)-y\log_2 v-(x-y)\log_2(1-v)`$
are convex on the triangle, so evaluate at $`(\bar x,\bar y)`$.
This step does not assume that $`I`$ is concave in both arguments.
Consequently (5) is at most $`(s+1)^{4N}2^{-s N E_v(r)}`$.
Take the root of order $`s`$ on both sides and let $`s`$ grow **at fixed protocol and $`N`$**.
This proves (2) with no polynomial penalty. The replicas are a
proof device. No entangled seed or extra channel uses are being
supplied to the protocol.

## Matching the exponent with SEP

Use one labeled weight-$`k`$ input over all $`N`$ calls. Bob measures
$`q`$. At every $`q`$ the separable construction gives overlap at
least $`\tfrac12\min(1,\binom Nq/(\binom kq K))`$. Averaging already
credits all outcomes. Keeping just one term in this **lower**
bound and reversing the binomial estimates gives

```math
 F_N^*\ge\frac{2^{-N\{A_v(x,y)+[r-I(x,y)]_+\}}}{2(N+1)^2},
 \qquad x=k/N,\quad y=q/N . \quad\text{(6)}
```

Choose integer approximations to a minimizing point at $`r_0`$.
Continuity on the closed triangle and the Lipschitz dependence on
$`r`$ give (3). At the endpoints in $`v`$ use the direct formulas.
If the initial resource is the fixed-count probe, the exact
PPT optimum before reading $`q`$ is the full weighted sum of
$`\min(1,R_i/K)`$ for that block. Linearity bounds the average by the weighted optima.
Reading the flag is local.

When $`r_0< C_v`$, choose $`k/N`$ tending to a maximizing $`x`$.
The probability of $`q/N`$ near $`vx`$ tends to one. There the
guaranteed rank exceeds $`K`$ for large $`N`$, so the unconditional
overlap tends to one. This direct argument is needed because an
exponent of zero alone does not imply reliability. Conversely
$`A_v=0`$ requires $`y=xv`$, so compactness makes (1) strictly
positive for $`r>C_v`$. Differentiating the strictly concave
function in (4) gives $`xv=1/(1+2^{h(v)/v})`$, proving its formula.
The protocol uses a separable operation that we have not implemented by LOCC.

The same proof of (5) applies to an LOCC experiment with any
terminal test $`0\le T\le I`$ for which every separable state
passes $`T^{\otimes s}`$ with probability at most $`K^{-s}`$ for
all $`s`$. The replaced path is separable in this case.
In particular, a private-state test has this property. For a pure
product with local key components $`a_i,b_i`$ and shields, the
untwisted projected norm is at most
$`K^{-1/2}\sum_i\|a_i\|\|b_i\|\le K^{-1/2}`$, since each matched
shield operation is unitary. Tensor powers have the same form.
Use separability of the replaced path here. No such test is
assumed for a general PPT state or for an already measured
classical key register.

[A second proof](strip.md) works directly on two Kraus matrices.
It locates the high-rate interval where LOCC achieves this exponent
and gives an [explicit finite bound](../checks/exponent.py).
