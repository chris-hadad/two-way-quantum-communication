# The price of getting the whole output right

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md#joint-error-at-exact-probe-supply)

Each individual pair can approach the right state even as the
**joint** state stays far from the target. What extra
initial entanglement buys a guarantee on the whole state?

## Sharp order for a fixed experiment

Use the [fixed experiment of (15)](conversion.md). Fix a
finite protocol on a specified input with a finite-dimensional
memoryless channel and free two-way classical communication. Pad
to $`m\ge1`$ calls on every history. The unconditional ideal inputs
are $`\tau_1,\ldots,\tau_m`$, including every flag and failure in
the averaging. Let $`\bar\tau=m^{-1}\sum_j\tau_j`$. A common probe
output $`\sigma_{\bar\tau}`$ is shared by preparing a purification
locally and sending one half with marginal $`\bar\tau`$ through the
channel. Supply the actual initial registers, including any inert
reference and any initial entanglement of the experiment.

**Theorem.** For each $`0<\epsilon<1`$ and every sufficiently large
$`n`$, local operations and classical communication (LOCC) can
produce the specified output, including the untouched reference,
within $`\epsilon`$ in **full trace norm** of $`\rho^{\otimes n}`$
using exactly $`mn`$ available independent common probe outputs
and at most $`C_{\Pi,\epsilon}\sqrt n`$ extra initial Bell pairs.
The charge is the maximum initial stock, including failure paths.
For some fixed single-call experiment, every such tolerance
requires $`\Omega_\epsilon(\sqrt n)`$ extra pairs. For error
tending to zero, **any** budget $`b_n/\sqrt n\to\infty`$ suffices
for each fixed experiment. This growth is necessary in general.

The constant can depend on the channel, protocol, input, supports
and tolerance. No usable crossover size is claimed. If the probe
output has positive distillable entanglement, one may instead
use $`mn+O_{\Pi,\epsilon}(\sqrt n)`$ copies and no extra Bell
pairs. Distill the reserve at a fixed strictly achievable
positive rate with growing block length and leave error slack.
The same substitution works with a super-square-root reserve
for vanishing error. It need not apply at zero distillability.
The initial state is supplied in every case. This is a
state-dependent simulation. It gives no diamond-norm bound.
The extra entanglement is charged at the outset.

[Singh and Wilde, Theorem 3.2](https://arxiv.org/html/2612.25102v1#S3.SS1)
give a **marginal** guarantee without extra entanglement.
Their [Appendix B](https://arxiv.org/html/2612.25102v1#A2)
gives the qutrit obstruction and the limiting joint error at
exact supply. The lower bound here solves the finite conversion
for a family containing that example. The upper bound uses their
[one-correlation telescope](https://arxiv.org/html/2612.25102v1#S5)
with the continuous auxiliary states of [the common-probe
proof](conversion.md#route-an-ideal-query-with-all-its-correlations).
It removes the independent linear padding and brings the cost
of the **whole simulation** down to the scale of [the earlier
coherent-program bound](cost.md). Their
[Appendix E](https://arxiv.org/html/2612.25102v1#A5) concerns
a different resource and restricts the receiver to selecting
and reordering ports. Its threshold does not price this LOCC
conversion from independent channel outputs.

## Lower bound and an exact answer

Take the channel that deletes coherences between orthogonal
blocks of dimensions $`d_j\ge 1`$ and is the identity within each.
Use input $`\bigoplus_j p_j I_{d_j}/d_j`$ with its canonical
purification, dropping zero weights. Supply $`n`$ fresh inputs
entangled with untouched references. The desired output is $`n`$
copies of $`\bigoplus_j p_j\Phi_{d_j}`$ with matched flags at
the reference and Bob. Here $`\Phi_D`$ projects on the normalized
maximally entangled vector $`\phi_D`$. The parties also share
$`n+r`$ independent probe outputs and $`b`$ Bell pairs, for
nonnegative integers $`r,b`$. For independent
strings $`X\sim p^{\otimes n}`$ and $`Y\sim p^{\otimes(n+r)}`$ write

```math
 D_x=\prod_i d_{x_i},\qquad K_y=2^b\prod_i d_{y_i}.
```

For every finite $`n,r,b`$ the minimum **half** trace distance is

```math
 e_{n,r,b}=\mathrm{𝔼}(1-K_Y/D_X)_+ .
```

Test the projector $`\sum_x\Phi_{D_x}`$ on the matched sectors.
The target passes surely. The reference flags can be resolved
mathematically at the start because they commute with the test
and all operations. The supplied state is already mixed over
$`y`$. In each such branch the initial Schmidt rank across
(reference and Alice) versus Bob is $`K_y`$. Product Kraus
operators cannot increase it. Local discards preserve a
decomposition with that bound, and the test inequality survives
mixtures and limits. A vector of rank at most $`K_y`$ has squared
overlap at most $`\min(1,K_y/D_x)`$ with $`\phi_{D_x}`$ by projecting
the latter onto the former's reference support. This establishes
the lower bound even if the parties never read a flag.

For equality, Alice reads $`x`$ on her inputs and both parties
can read $`y`$ locally. They have a maximally entangled resource
of rank $`K=K_y`$ and want to transmit half of one of rank $`D=D_x`$.
In dimension $`M`$ use the $`M`$ cyclic coordinate windows of
length $`k\le M`$. Their projections $`Q_s`$ satisfy
$`\sum_s Q_s=kI`$. The Kraus operators $`Q_s/\sqrt k`$ on one half
give a uniform window on a maximally entangled input.

* If $`K\ge D`$, measure the resource with $`(M,k)=(K,D)`$.
  Reindex and teleport the input in dimension $`D`$.
* If $`K<D`$, measure the input with $`(M,k)=(D,K)`$, teleport
  in dimension $`K`$, and embed in Bob's matching window.
  After averaging, $`\phi_D`$ is an eigenvector of the output
  with eigenvalue $`K/D`$, since each coordinate is covered $`K`$
  times and each window vector has overlap $`\sqrt{K/D}`$.

Thus the defect on the ideal line has the same sign for all
$`y`$, and all remaining mass is orthogonal to that line. The
$`x`$ sectors are orthogonal. This gives equality in trace
distance using only forward messages for the string, window
and teleportation corrections. No divisibility is required.

Let $`\mu,\sigma`$ be the mean and standard deviation of
$`\log_2 d_J`$ under $`p`$. If $`\sigma=0`$ the error is zero.
Otherwise, writing $`\Phi_{\rm G}`$ for the normal distribution
function,

```math
 e_{n,r,b}=\Phi_{\rm G}\!\left(-\frac{\mu r+b}{\sigma\sqrt{2n+r}}\right)
             +O((2n+r)^{-1/2}).
```

Indeed apply Berry–Esseen to the independent signed centered
summands of $`Z=\log_2(D_X/K_Y)`$. The same uniform bound and
the bounded Gaussian density give mass $`O((2n+r)^{-1/2})`$
in any unit interval. Sum over positive intervals with weights
$`2^{-k}`$ to control the difference between $`\Pr(Z>0)`$ and the
actual error. The implicit constants depend on the fixed law and dimensions.

For the qutrit $`d=(2,1)`$, $`p=(2/3,1/3)`$, if
$`r/\sqrt n\to a`$ and $`b/\sqrt n\to c`$ are finite, the half
distance tends to $`\Phi_{\rm G}(-a-3c/2)`$. At $`r=0`$ and fixed
full tolerance $`\epsilon\in(0,1)`$, the least integer $`b`$ is

```math
 \frac{2}{3}\Phi_{\rm G}^{-1}(1-\epsilon/2)\sqrt n+O_\epsilon(1).
```

Use monotonicity and the positive density at the quantile.
With $`r=0`$, a bounded subsequence of $`b/\sqrt n`$ prevents
the joint error from tending to zero.
The one-use example fits the theorem with $`m=1`$ precisely
because it retains the inert reference.

For a check on the distinction, let $`X',Y'`$ count the qubit
blocks in the two strings. Teleport the available qubits and
measure and reprepare the excess in the computational basis.
Choose the shortfall uniformly among the demanded qubits.
The dephased product still has the ideal vector as an eigenvector
of eigenvalue $`2^{-(X'-Y'-b)_+}`$, attaining the joint optimum.
Each individual half distance is $`\mathrm{𝔼}(X'-Y'-b)_+/(2n)`$,
at most $`1/(6\sqrt n)`$ by deleting the extras and using symmetry
and the variance. At $`n=1,2`$ and no extras the joint errors are
$`1/9,13/81`$. At $`n=1600`$ a half distance at most $`1/100`$ needs
exactly 61 extra Bell pairs or, separately, 93 extra probes.
These [integer checks](../checks/joint_flags.py) count
joint and individual errors separately. Neither the individual
errors nor the joint limit contradict the marginal simulation.

## Upper bound, one ideal query

Put $`\delta=\epsilon/(4m)`$ and $`\xi=\delta^2/4`$. For one
unconditional query $`\tau`$ work on its support of dimension
$`d`$ with minimum eigenvalue at least $`\nu>0`$. For $`d=1`$
discard the query and let Bob prepare the known output. For
$`d>1`$ put $`h=d^2-1`$. Choose a real orthonormal basis of
Hermitian matrices in Hilbert–Schmidt inner product with
$`X_0=\sqrt\tau`$. Write $`H_i=\tau^{1/4}X_i\tau^{1/4}`$. Then
$`H_0=\tau`$ and the rest are traceless. Completeness gives
the canonical pair density

```math
 \psi_{RP}=\tau^{\mathrm T}\otimes\tau+
          \sum_{i=1}^h H_i^{\mathrm T}\otimes H_i .
```

Whitening by a positive density $`\alpha`$, i.e. taking
$`\alpha^{-1/4}Z\alpha^{-1/4}`$, bounds the original trace
norm by the new Hilbert–Schmidt norm by Hölder.

Choose $`0<t\le\sqrt{\nu}/(2\sqrt h)`$ and take independent
uniform $`u_i\in[-1,1]`$. Put

```math
 \eta_u=\tau+t\sum_{i=1}^h u_i H_i,\quad
 k=\lceil C\sqrt n\rceil,\quad N=n+k,\qquad
 \chi_k=\mathrm{𝔼}_u\eta_u^{\otimes k}.
```

The order bounds $`\tau/2\preceq\eta_u\preceq3\tau/2`$ follow
by conjugating with $`\tau^{-1/2}`$ and using
$`\|\sum_i u_iX_i\|\le\sqrt h`$. This is one shared value
of $`u`$ inside the power. The integral specifies a single
finite matrix, obtainable from polynomial moments.

In a comparison before transmission, Alice purifies $`\chi_k`$,
appends its $`k`$ positions to the $`n`$ ideal pairs, and uniformly
shuffles the $`N`$ positions coherently, retaining the key. Trace
out the key and her other retained auxiliaries to test the state
on the references and positions. It is invariant under a further
independent reference shuffle, since any such permutation can be
absorbed at the paired positions. No physical action on a
reference is needed.

Replace one pair at a time by the product of its marginals
inside these two shuffles. At replacement $`j`$, each of the
$`h`$ difference terms can first be averaged on two disjoint sets.

1. Average $`H_i^{\mathrm T}`$ over the first $`j`$ references,
   the others there already decorrelated. The norm is at most
   $`1/\sqrt j`$. The $`j`$ whitened words are orthonormal.
2. Average $`H_i`$ over its position and the $`k`$ auxiliary
   positions. For fixed $`u`$ this is
   $`\partial_{u_i}\eta_u^{\otimes(k+1)}/[t(k+1)]`$.
   Integrating $`u_i`$ gives half a difference of endpoint
   densities divided by $`t(k+1)`$. Its norm is at most
   $`1/[t(k+1)]`$.

The remaining factors have norm one, including the still
correlated pairs. The full shuffles absorb both averages and
are contractive. The exact position marginal stays the same.
Thus the full distance to its product with the references is
at most

```math
 \frac{h}{t(k+1)}\sum_{j=1}^n j^{-1/2}
       \le \frac{2h\sqrt n}{t(k+1)} .
```

Choose a common integer $`C`$ for all nontrivial slots to make
this at most $`\xi/3`$. This is where a single derivative suffices
at all orders. Independent padding has a real obstruction.
For a fair maximally entangled qubit, measuring in the paired
basis gives reference count $`X`$ and position count $`X+U`$.
With $`k=o(n)`$ independent fair pads, their centered counts
divided by $`\sqrt n`$ have the same nondegenerate Gaussian
limit on the diagonal. Under the product of marginals they
have independent limits. Testing a shrinking relative
neighborhood of that diagonal separates them with probability
tending to one, for example with width $`(k/n+1/n)^{1/4}`$ in
the scaled variables by Chebyshev and the continuous limit.

## The marginal that can be prepared

Write $`p=k/N`$, $`\Delta_u=\eta_u-\tau`$ and
$`\zeta_u=\tau+p\Delta_u`$. This step concerns just the
position marginal. The [marginal replacement estimate](conversion.md#replace-only-the-position-marginal)
applies with $`k`$ auxiliary positions and no other padding.
For clarity, at fixed $`u`$ the factors are $`\zeta_u+c_j\Delta_u`$
with $`k`$ coefficients $`1-p`$ and $`n`$ coefficients $`-p`$.
The linear term cancels. At order $`l`$ Cauchy's estimate on
$`\prod_j(1+c_jz)`$ at radius $`\sqrt{l/k}`$ gives coefficient
at most $`(ek/l)^{l/2}`$ in modulus, since $`\sum c_j^2\le k`$
and $`|1+w|\le\exp(\mathop{\mathrm{Re}}\nolimits w+|w|^2/2)`$.
The whitened letters at $`\zeta_u`$ are orthogonal. The
difference has whitened norm at most one since
$`-\zeta_u\preceq\Delta_u\preceq\zeta_u`$ and by Hölder.
The symmetrized word therefore has trace norm at most
$`\binom Nl^{-1/2}`$. The total full error in replacing the
permuted product by $`\zeta_u^{\otimes N}`$ is at most
$`ep/(1-\sqrt{ep})`$ for $`ep<1`$, using
$`\binom Nl\ge(N/l)^l`$. Take $`n`$ large enough for error at most
$`\xi/3`$.

Now $`p\sqrt N\le C+1`$. Use a fixed finite grid of cell centers
$`v`$ in the cube with their exact uniform cell masses. Whiten
the difference $`\zeta_u-\zeta_v`$ at $`\zeta_v`$ to bound its
Hilbert–Schmidt norm by $`2t(C+1)\|u-v\|_2/\sqrt N`$,
using $`\zeta_v\succeq\tau/2`$ and square-root monotonicity.
The product expansion in orthogonal words bounds the trace
distance in full norm by
$`\sqrt{\exp(4t^2(C+1)^2\|u-v\|_2^2)-1}`$.
Make this at most $`\xi/3`$ in each cell. Thus the reduced state
is within $`\xi`$ of

```math
 (\tau^{\mathrm T})^{\otimes n}\otimes\omega_N,\qquad
 \omega_N=\sum_v p_v\zeta_v^{\otimes N}.
```

Purify this product by the original queries and a **coherent**
grid label with the canonical purifications of its position
states. By Uhlmann's theorem an isometry at Alice on the
queries and her retained registers, after local padding, aligns
the purifications within $`2\sqrt\xi=\delta`$ in full norm.
It commutes with the channel on the positions. It can therefore
act after transmission, on the program and actual queries.
Read the comparison key and have Bob retain the indicated
outputs in order. The comparison gives the true query channel.
Contractivity gives the error bound, including arbitrary
extensions of the ideal query marginal by applying a channel
on the purifying reference in the proof.

## Pay for the program

A public sample alone would lack the off-diagonal label blocks.
Use [the finite coherence proof](finite.md) through (11)
with the [weak rotations of (22)](cost.md#weak-products-without-the-logarithms).
Here is the verification of its hypotheses and price.

Restrict to the support of $`\tau`$ and choose a minimal channel
environment there. Its central density is strictly positive
by linear independence of the Kraus operators and strict
positivity of $`\tau`$ on that support. Each grid state dominates
$`\tau/2`$, so its environment has the same positive lower bound
up to a factor two. Put $`d_0`$ equal to half the central lower
bound. In the physical coefficient notation (1), use

```math
 y=t(C+1)\sqrt{h/\nu},\qquad a=2y,\qquad c=a^2/d_0 .
```

Indeed the isometry preserves vector distance, and
$`\|\sqrt{\zeta_v}-\sqrt\tau\|_2\le \|\zeta_v-\tau\|_2/\sqrt\nu\le y/\sqrt N`$
by the Sylvester equation. This verifies (1), including at
a central spectral tie. Choose the width, phase length $`T`$
and mesh from (13)–(14) at accuracy $`\delta`$. The first
three terms of (13) cost at most $`3\delta/16`$ in vector
norm. With $`G=2+4(T-1)`$ and integer $`C_0\ge2\kappa`$ for
that proof's $`\kappa`$, (22) implements all the required
products with at most

```math
 47G(\dim B)^2 C_0\sqrt N+13
```

initial Bell pairs and full implementation error at most
$`\delta/4`$ for all sufficiently large $`N`$. The total program
error is below $`\delta`$. The clock and gates may be large.
The [small matrix tests](../checks/joint_simulation.py) include
noncommuting supports, a change of environment rank between
slots and a failed replacement of the ordered product of
exponentials by a single exponential of a log difference.
No laboratory controls the environment. In particular a
controlled shuffle of Bob's already transmitted outputs
alone would not enact a coherent shuffle before the channel.

Here is how to obtain the required public samples at exact
supply. Draw a grid label independently per nontrivial slot.
For trivial slots take $`\zeta_j=\tau_j`$. With
$`\alpha=1/(1+p/2)`$, for every such list we have

```math
 \bar\tau\succeq\sum_j(\alpha/m)\zeta_j .
```

Alice steers each common output independently to these $`m`$
kinds with probabilities $`\alpha/m`$, plus a residual outcome.
Purify the decomposition with orthogonal flags at Alice.
The purifications differ from the original by a local isometry,
and the instrument commutes with transmission. Conditional on
the flags the selected outputs are the required product states.

On the $`mn`$ inputs each slot count has mean $`n\alpha`$ and
variance at most $`n`$. With probability at least $`1-m/L^2`$
each count is at least $`n\alpha-L\sqrt n`$. Discard surpluses.
Each deficit against $`N`$ is then at most
$`k+n(1-\alpha)+L\sqrt n\le 3k/2+L\sqrt n`$.
Alice can prepare missing labeled outputs locally and teleport
Bob's shares for at most $`\lceil\log_2\dim B\rceil`$ ebits each.
Cap at the indicated integer ceiling per slot. On overflow
produce a normalized failure output, leaving the reference
alone. Flags and the overflow event have label-independent
probabilities. Conditional on success, forgetting excess
records gives exactly the required classical samples. Choose
$`L`$ so $`2m/L^2\le\epsilon/4`$. No independence between
different slot counts was assumed.

Replace calls from last to first over the $`n`$ repetitions.
At each comparison the prefix is still ideal, so the query
marginal is $`\tau_j^{\otimes n}`$ even with all earlier
classical memories included in its extension. The simulated
suffix is a channel. Per slot allow $`\delta`$ for routing,
$`\delta`$ for the program and $`\delta`$ for local synthesis.
Including overflow gives $`3m\delta+\epsilon/4=\epsilon`$.
This proves the worst-branch bound. The all-trivial case
needs none of the construction.

## Accuracy and the order of limits

For each fixed accuracy all lower bounds on $`n`$ can be met
simultaneously and thereafter. The effectiveness conventions
of [(15)](conversion.md) apply, including certified
supports and lower bounds on the positive spectra. For a
budget with $`b_n/\sqrt n\to\infty`$, take decreasing tolerances
at increasing thresholds past which the appropriate stock
always fits. This proves sufficiency without assuming a rate
of convergence of the budget.

One coarse explicit envelope follows from the displayed
choices. At fixed experiment take $`C=O(\epsilon^{-2})`$.
Then $`c=O(\epsilon^{-4})`$ and the clock width can be
$`O(\epsilon^{-6})`$. The rounded choices for $`T`$, inverse
mesh, $`G`$ and $`C_0`$ in the finite proof are at most
$`\exp(O_\Pi(\epsilon^{-6}))`$. The product bound (22) is
used directly in place of the last term and linear stock
test of (13)–(14). All size tests hold for
$`n\ge A_\Pi\epsilon^{-8}`$ with $`A_\Pi`$ large enough.
Indeed $`p=O(\epsilon^{-2}/\sqrt n)`$ must be at most a small
multiple of $`\epsilon^2`$, the alignment condition needs
$`N\ge16 b_{\rm align}^2`$ with $`b_{\rm align}=O(\epsilon^{-2})`$,
and (22)'s error is $`O(1/N)`$ uniformly for its positive
integer constants. Thus one can take a stock at most
$`\sqrt n\exp(O_\Pi(\epsilon^{-6}))`$. For example a budget
$`\sqrt n\,f(n)`$ with $`f(n)\to\infty`$ and $`f(n)\le\sqrt n`$
allows full error $`O_\Pi((\ln f(n))^{-1/6})`$. The qutrit
calculation does **not** establish that dependence on
accuracy. Even with the sharp exponent in block length,
the optimal accuracy cost for general channels remains open.
