# A test before the receiver measures

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

The first preparation changes what can be distilled, even
if the receiver is free to change the rest of the experiment.
On the five-site flags, average the mass of the most probable
occupied pair at each position. If the result is **at least
one quarter**, even completely PPT-preserving distillation
cannot beat the three-rail coefficient. The input pairs may
be correlated across the whole bank. There is no restriction
on the number of rounds or the bases for the subsequent
measurements.

PPT means positive partial transpose. The operations used
for this upper comparison remain completely positive on
conjugating input and output by Bob's partial transpose,
with public flags retained. They include ordinary local
protocols and separable operations. See [Rains, Theorem 3.1](https://arxiv.org/pdf/quant-ph/0008047#page=5)
for the PPT fidelity formulation. We give the comparison
operator and the error argument here. The [diagonal
test](resampling.md) rules out a wider set of preparations
at a more restrictive scoring stage.

## Adding weight only on misses

Use nats. On n one-count successes let p be any prepared
law of the occupied pairs. With orthogonal labels the
purification is

```math
\sum_{a,x:\ x_i\in a_i}\sqrt{p(a)/2^n}
     |a\rangle |x\rangle |a\setminus x\rangle .
```

Identify a singleton with its site throughout. The last
register is inaccessible. Write $`\rho`$ for the state of
the two labs. Let $`P`$ multiply each Alice word by
$`\sqrt{p(a)}`$, with identity on Bob. On each position keep
the pairs d with positive marginal probability. In that
basis use the unnormalized operator

```math
V=\tfrac12\sum_e |v_e\rangle\langle v_e|,
 \qquad
 |v_e\rangle=\sum_{d\ni e}|d,d\setminus e\rangle .
```

Then $`\rho=P(\bigotimes_i V_i)P`$. Each matrix element keeps
precisely the orientations sharing the same loss word.

In the partial transpose of V the incident basis pairs
$`(d,x)`$ with $`x\in d`$ have diagonal $`1/2`$. Everything else
splits into triples of distinct sites. In fact a term
connecting the survivors x, y at loss e becomes

```math
\tfrac12|\{e,x\},y\rangle\langle\{e,y\},x|.
```

For each triple, index its block by the active edges d
inside it. Every off-diagonal entry is $`1/2`$ and every
diagonal entry is zero. Add $`z_{d,w}/2`$ to V on the
diagonal of each miss $`(d,w)`$, $`w\notin d`$. Require the
matrix with those z values on the diagonal and ones off
the diagonal to be positive semidefinite on each triple.
The resulting $`\Gamma`$ is PPT and dominates V. For instance
all ones work. A family improving on that choice uses

```math
(t,2/t-1,2/t-1),\qquad 0< t\le1 .
```

The Schur complement of t has diagonal $`1/t-1`$ and its
negative off the diagonal. One can restrict to active
principal submatrices.

## The bound for any bank

Choose any positive site weights $`b_i`$ for Bob. Locally,
for $`d=\{u,v\}`$ put

```math
\begin{aligned}
 2L(d)&=b(u)+b(v)+\sum_{w\notin d} b(w)z_{d,w},\\
 G(d)&=L(d)/\sqrt{b(u)b(v)}.
 \end{aligned}
```

**Claim.** An upper bound on distillation in nats for the
whole prepared input is

```math
B=\sum_i\sum_d p_i(d)\ln G_i(d),
```

where $`p_i`$ is the original one-position pair marginal.
The logarithm is inside the average. In general the trace
of a filtered tensor product is not the product of the
marginal traces.

Here is a normalized PPT comparison state. Let F be the
product of the two local diagonal maps with entries

```math
\begin{aligned}
F_A(a)&=\prod_i L_i(a_i)^{-1/2},\\
F_B(x)&=\prod_i b_i(x_i)^{1/2}.
\end{aligned}
```

Then

```math
\sigma=FP\left(\bigotimes_i\Gamma_i\right)PF
 \ \succeq\ F\rho F .
```

Local congruences preserve PPT. Summing each diagonal row
over Bob's letters gives exactly $`p(a)`$ by the definition
of L. This is a proof device. No filtering success
probability is claimed for F.

Take m replicas of the **entire** bank. On the comparison
state keep only blocks of equal local histograms, separately
at each position across replicas. There are at most
$`N=(m+1)^{15n}`$ product projectors $`\Pi_t`$, ten possible
pairs and five possible sites per position. This pinching
preserves PPT. On each block $`F^{\otimes m}`$ is a scalar
$`\sqrt{c_t}`$. With $`\rho_m=\rho^{\otimes m}`$, its pinching
$`\bar\rho_m`$ and the pinched comparison $`\bar\sigma_m`$,

```math
\begin{aligned}
 \bar\sigma_m&\succeq\sum_t c_t\Pi_t\rho_m\Pi_t,\\
 \rho_m&\preceq N\bar\rho_m.
 \end{aligned}
```

The second line is Cauchy applied to the sum of
$`\sqrt{\rho_m}\Pi_t`$ acting on any vector. Operator
monotonicity of the logarithm, with a positive regularization
and then a limit on the support, gives

```math
\begin{aligned}
 D(\rho_m\Vert\bar\sigma_m)
 &\le \ln N-\sum_t\mathop{\mathrm{Tr}}\nolimits (\rho_m\Pi_t)\ln c_t\\
 &=\ln N+m B .
 \end{aligned}
```

Indeed the log of the block scalar squared sums the log
ratios of the Bob weights to the Alice normalizers. The
original diagonal law orients every pair fairly. Joint zeros
are harmless. The input on the left remains unmeasured.

## What the error bound counts

Take any PPT instrument on the original bank. At public
outcome j with probability $`r_j`$ let $`f_j`$ be its actual
overlap with the desired maximally entangled state of rank
$`K_j`$. Give aborts rank one. Then

```math
\sum_j r_j[f_j\ln K_j-h(f_j)]\le B,
```

where h is binary entropy in nats.

To prove this, repeat the instrument on the m replicas. On
the comparison output at each fixed flag vector, simultaneous
passes of any subset of the target tests have probability
at most the product of their inverse ranks. The partial
transpose of a target projector is the swap divided by
the rank. The other positions carry identities. Write
$`Y_l`$ for the zero-one tests and choose any nonnegative
$`s_j`$. Expanding the product of $`1+(e^{s_{j_l}}-1)Y_l`$
bounds the conditional exponential moment by the product
of $`1+(e^{s_{j_l}}-1)/K_{j_l}`$. This uses no independence
of the comparison outputs.

By data processing, discard the nonnegative divergence
of the flag laws, then use the classical entropy inequality
for that exponential moment. Dividing by m gives the lower
bound on the divergence per replica

```math
\sum_j r_j\left[s_j f_j-
 \ln(1+(e^{s_j}-1)/K_j)\right].
```

Optimizing gives binary divergence from $`1/K_j`$ for
$`f_j>1/K_j`$, zero otherwise, each at least
$`f_j\ln K_j-h(f_j)`$. Now $`\ln N/m`$ vanishes for each
fixed bank. Apply the resulting inequality separately
at every growing size. It also applies when several
independent banks are processed jointly, by treating
them as one input.

Vanishing mean error suffices at fixed rate with
$`\ln K_j=O(n)`$ uniformly. More generally control the
mean of $`(1-f_j)\ln K_j`$ to be $`o(n)`$. Nominal ranks on
rare bad flags cannot be credited from average fidelity
alone. Condition on actual preparation outcomes when they
are public, and weight by the number of flags and probability
of each case.

## Two choices of weights

Designate one pair H per position, the other three sites
forming a set L. Give Bob weight b on H and one on L.
On each triple containing the whole of H, give the
special diagonal t to the pair H. On each triple with
one H site, give the special diagonal s to the LL pair.
Use ones on the remaining triple. Thus in the order
HH, mixed and LL, the three G values are

```math
\begin{aligned}
 G_H&=1+3t/(2b),\\
 G_M&=(2b/t+4/s-1)/(2\sqrt b),\\
 G_L&=(3+2bs)/2 .
 \end{aligned}
```

1. Set $`b=(41/40)^2`$, $`t=67240/71321`$, $`s=1`$.
   This makes $`G_H=167321/71321`$ and
   $`G_M=G_L=4081/1600`$. At mean H mass at least
   $`1/4`$, $`B/n`$ is at most
   $`\ln(G_H)/4+3\ln(G_L)/4`$. This is below
   $`5\ln(3)/6`$ since $`G_H^3G_L^9< 3^{10}`$.
   It gives less than **1.320694 ebits per flag**.
   Take the most probable pair separately at each position.
2. At the [13/40 preparation](resampling.md#a-frequent-pair)
   use $`b=7/16`$, $`t=7/64`$, $`s=4/7`$. This gives
   $`(11/8,4\sqrt7,7/4)`$. With class masses
   $`(13,6,21)/40`$ the bound is below **1.083729 ebits**
   per flag. Both choices are complete even with joint
   preparations and arbitrary interactions afterward.

### Why the square roots matter

With unit Bob weights, a general formula follows. In one
triple let the three square roots of edge masses be
$`a\ge b\ge c`$. If $`a\le b+c`$, take z equal to one.
Otherwise for positive masses take

```math
\begin{aligned}
z_a&=(b+c)/a,\\
z_b&=(a-c)/b,\\
z_c&=(a-b)/c .
\end{aligned}
```

The three order-two principal minors are nonnegative and
the block kills $`(a,-b,-c)`$. For just two positive roots
use $`b/a,a/b`$ on the two active edges. For one use zero.
Compared with unit diagonals, this saves exactly
$`(a-b-c)^2`$ in the weighted diagonal sum when $`a>b+c`$.
Applying Jensen to B therefore gives the upper bound

```math
\sum_i\ln\left[
 \tfrac52-\tfrac12\sum_{\text{triples at }i}
 (a-b-c)_+^2\right] .
```

Each pair occurs in three triples. Unit weights need not
give the strongest bound. On the original uniform pairs
there is no saving, consistent with the
[assisted optimum](sector.md).

The same upper comparisons permit arbitrary unit vectors
for Alice in place of the orthogonal labels, with fixed
squared weights. For each word replace its normalized
label by the desired vector times independent random site
signs multiplied over all occupied sites, dividing amplitudes
by the square root of the number of sign choices. Distinct
words have orthogonal sign characters so the instrument
is complete. Announce the signs. Bob cancels the signs at
his survivors, leaving phases depending only on E. They
vanish on tracing E. This is the
[local reduction](information.md#coherent-inputs-and-the-first-alice-outcome)
before any receiver operation. It gives no reduction of a
general adaptive channel protocol to this preparation.

[Original-coordinate checks](../checks/transpose.py) cover the
off-support entries, nontrivial weights, tilted states and
type projection. The numerical constants are sufficient
comparisons, with no optimality claim for the chosen weights.
