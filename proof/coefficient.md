# Exact leading cost when the error must vanish

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

Take either of the [two explicitly specified state families](cost-input.md)
with the public draw already supplied. Let $`b_N`$ be the maximum
initial extra Bell stock of a protocol. On these examples the
best leading coefficient for **vanishing** full trace error is

```math
                        \boxed{8\log_2 3} .
```

More precisely every such sequence has
$`\liminf b_N/\sqrt N\ge8\log_2 3`$, and there is one attaining
this limit. This refinement followed the [fixed-error bounds](cost.md),
which use a different error criterion.
It does not compute the optimum at error $`1/20`$, assert optimality
for all families or limit adaptive rates.

## What survives when the qutrit is discarded

Write $`s=\sqrt N`$, $`q_0=1/4`$, $`q_l=q_0-4/s`$, $`q_h=q_0+4/s`$,
and $`\phi_q=\sqrt{1-q}|00\rangle+\sqrt q|11\rangle`$.
The low and high labels are 1 and 2. The other labels, when
present, have $`q=q_0`$. Bob's marginal at each label is the
corresponding Bernoulli product on all $`N`$ qubits.

In the first family discarding Alice's qutrits gives exactly
$`\phi_q^{\otimes N}`$. In the second family the conditional qutrit
matrices at the two data indices $`a=0,1`$ are

```math
 \begin{gathered}
 \sigma_a=\tau_F+r_a H_j, \\
 r_a=\frac{\tau_D(a)}{2s\,q(a)}, \\
 q(1)=q,\quad q(0)=1-q .
 \end{gathered}
```

Here $`r_a\le1/s`$, $`\sigma_a\succeq I/8`$ and
$`|r_0-r_1|=2/(Nq(0)q(1))`$. Directly taking the canonical square
root of the two diagonal blocks shows that discarding the qutrits
multiplies just the qubit coherence by
$`\mathop{\mathrm{tr}}\nolimits(\sqrt{\sigma_0}\sqrt{\sigma_1})`$.
Using the Sylvester bound, the full norm difference from the
pure qubit pair is at most

```math
 \begin{gathered}
 2\sqrt{q(0)q(1)}\frac{6}{256}\,|r_0-r_1|^2
 \\
 =\frac3{16}[q(0)q(1)]^{-3/2}N^{-2}.
 \end{gathered}
```

Since $`q(0)q(1)\ge7/64`$, telescoping gives $`O(1/N)`$ block error.
This applies also on the target **after** selecting the high label.
It does not say the coherent target can be replaced by a sample.

## Upper bound by coherently translating the weight

For each public label, first pass to the pure data comparison just
proved. In the Schmidt basis of $`\phi_q^{\otimes N}`$ the weight
$`k`$ has binomial law and the state within it is maximally entangled
of rank $`\binom Nk`$. Alice projects only onto the window
$`|k-Nq|\le N^{5/8}`$ versus its complement. Failure probability
vanishes by Chebyshev. Use a fixed normalized output there.
Do **not** read $`k`$ inside the window.

Let $`d_q`$ be a nearest integer to $`N(q_h-q)`$. Choose the initial
stock as the smallest nonnegative integer $`b_N`$ satisfying the
following inequality for every label and every weight in its window.

```math
 2^{b_N}\binom Nk\ \ge\ \binom N{k+d_q}. \quad\text{(23)}
```

All shifted indices are in range for large $`N`$. Earlier sizes may
use direct preparation by teleportation. The log ratio is a sum of
$`d_q`$ values $`\log_2[(N-j+1)/j]`$. Uniformly through the windows
these are $`\log_2 3+O(N^{-3/8})`$. Thus (23) costs
$`8s\log_2 3+O(N^{1/8}+1)`$.

Here is an exact coherent use of (23). Set
$`R_k=2^{b_N}\binom Nk`$ and $`S_k=\binom N{k+d_q}`$.
For each tuple of one cyclic start in every input block, Alice's
Kraus operator on block $`k`$ is the projector onto that cyclic
window of $`S_k`$ Schmidt coordinates, multiplied by
$`\sqrt{R_k/(M S_k)}`$, where $`M=\prod_k R_k`$. Each coordinate
occurs in $`M S_k/R_k`$ tuples so this is complete on the input
space. Every tuple has probability $`1/M`$ in every block.
Given the tuple, both labs map the retained coordinates bijectively
into the weight-$`k+d_q`$ block. Since these output blocks are
disjoint, this is a local isometry on the selected subspace.
All tuples yield the same pure superposition with weights translated
and amplitudes otherwise unchanged. No copy of the old weight
remains. Large finite classical messages are allowed.

The shifted conditional binomial law approaches
$`\mathop{\mathrm{Bin}}\nolimits(N,q_h)`$ in total variation. For clarity, at
$`k=Nq+x s`$, $`|x|\le B`$ fixed, Stirling's formula gives the mass
times $`s`$ as

```math
 \begin{gathered}
 \frac{\exp[-x^2/(2v)]}{\sqrt{2\pi v}}+O_B(N^{-1/2}),
 \\
 v=3/16 .
 \end{gathered}
```

Indeed the log probability contains $`-N D(k/N\Vert q)`$ in
natural units, with uniform quadratic expansion since $`q`$
stays away from the endpoints. The shifted coordinate for $`q_h`$
differs by at most $`1/(2s)`$ on this scale. Sum the errors over
$`O_B(s)`$ indices, then let $`B`$ grow using the two Chebyshev
tails. The window conditioning itself changes vanishing mass.
The square-root amplitudes converge in Euclidean norm since
$`(\sqrt a-\sqrt b)^2\le|a-b|`$. This proves convergence to the
pure high state with its **whole coherence** intact.

Finally prepare the requested pure target with the environment
temporarily at Alice. Its Bob marginal is the indicated mixture of
Bernoulli products. Its sorted spectrum majorizes the high product.
Through each complete weight block this follows by stochastic ordering of
binomials, and between boundaries all partial sums are linear in
the number of strings. All populations are below half, so the order
is common. [Nielsen's theorem](https://arxiv.org/pdf/quant-ph/9811053)
converts the pure high state to this target by deterministic LOCC.
Discard the auxiliary environment locally. Contractivity transmits
all earlier errors. This constructs the target density without
using the actual channel environment.

## Converse from a high-label tail

Suppose the complete outputs converge in trace norm. First discard
the purifying qutrit registers on both target and output. The target
passes the [equal two-label test](cost.md#what-any-simulation-can-achieve)
with probability at least $`241/256`$ in both families. Write
$`u_h=|2\rangle\phi_{q_h}^{\otimes N}`$ and likewise $`u_l`$ with
label 1. Conditional on the low public sample, let $`z`$ be the
probability of $`u_h`$ in the actual output. Its probability of
$`(u_l+u_h)/\sqrt2`$ is at most $`1/2+\sqrt z`$ by positivity
on this two-plane. If $`z\le1/16`$, the overall pass probability is
at most $`1-(31/64)/4<0.9`$. Thus for all sufficiently large $`N`$
the low draw yields the high **label** with probability at least
$`1/16`$.

Furthermore the target probability of that label *outside* $`u_h`$
tends to zero by the first section. The same holds on the output,
and conditionally on the low draw because it has probability at
least $`31/64`$ and the unwanted mass is nonnegative. Measuring the
label at Alice and reporting 2 therefore produces, from the low
sample, a state approaching the high pure data with probability
at least $`1/16`$. The rank-one test is a distance witness. Only
the local label measurement is required of the protocol.

Suppose along a subsequence $`b_N\le(8a-\gamma)s`$ with
$`a=\log_2 3`$ and $`\gamma>0`$. Pick $`0<\Delta<\min(1,\gamma/(2a))`$.
For fixed $`x>0`$ use

```math
 \begin{gathered}
 r=\lfloor Nq_l+(x+\Delta)s\rfloor, \\
 w=\lceil Nq_h+x s\rceil .
 \end{gathered}
```

Let $`P_N`$ be low-input probability above $`r`$ and $`T_N`$ the high
probability at or above $`w`$. These converge to $`T(x+\Delta)`$
and $`T(x)`$, respectively, for the upper tail $`T`$ of a centered
normal of variance $`3/16`$, by the same binomial calculation.

Test label 2 and the unit vector obtained by restricting
$`\phi_{q_h}^{\otimes N}`$ to weights at least $`w`$ and normalizing.
On the low draw its actual probability is at least
$`T_N/16-o(1)`$. On the input restricted to weights through $`r`$,
the Schmidt number after adding the stock is at most
$`2^{b_N}(N+1)\binom Nr`$. Every Schmidt probability in the test
vector is at most $`1/[T_N\binom Nw]`$ by monotonicity of the
individual string probabilities. The squared overlap is bounded
by the product of these two bounds under all LOCC branches.
It tends to zero, since

```math
 \begin{gathered}
 \log_2\left(\binom Nw/\binom Nr\right)
       \\
 =(8-\Delta)a s+O_x(1).
 \end{gathered}
```

This estimate uses the same successive binomial ratios as (23)
on a fixed multiple of the central width. The polynomial factor
does not absorb the strict $`\sqrt N`$ deficit.

Restore the unprojected input in a purification of the entire
process. Its excluded piece has norm $`\sqrt{P_N}`$. Propagate
through an isometric dilation and the test contraction. The
square root of actual success is at most $`\sqrt{P_N}+o(1)`$.
In particular one must have $`T(x)/16\le T(x+\Delta)`$ for every
fixed $`x>0`$. But shifting the normal integral gives
$`T(x+\Delta)/T(x)\le \exp[-(2x\Delta+\Delta^2)/(2v)]`$,
which tends to zero. This contradiction proves the converse.
Choosing a large **fixed** $`x`$ before the block limit is essential.
An unknown error tending to zero need not be smaller than a tail
chosen to shrink with $`N`$.
