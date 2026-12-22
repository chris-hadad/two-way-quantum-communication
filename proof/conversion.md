# A common probe for a fixed adaptive protocol

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

**Update, 16 December 2026 UTC.** [Singh and Wilde, Theorem 3.1](https://arxiv.org/html/2612.25102v1#S3)
also give (17), (18) and, in Corollary 3.4, the quantum continuity
bound. See [the comparison](../REFERENCES.md#joint-and-individual-outputs).
For a stronger resource bound on this chapter’s joint criterion
see [the square-root cost](joint-simulation.md). The original
proof below stands on its own.

**The claim.** Let $`\mathrm{𝒩}`$ be a fixed finite-dimensional
memoryless channel with unlimited two-way classical communication.
Let $`\Pi`$ be a specified finite protocol, padded to $`m\ge1`$ uses on
every transcript. Keep the actual initial registers, any inert
purifying reference, and the entire normalized output $`\rho`$ of
interest, including that reference. Denote the unconditional ideal
query marginals by $`\tau_j`$, including failed and padded branches.
Set

```math
 \begin{gathered}
 \bar\tau=\frac1m\sum_{j=1}^m\tau_j, \\
 \sigma_\tau=(\mathrm{id}\otimes\mathrm{𝒩})
       (|\phi_\tau\rangle\langle\phi_\tau|),
 \end{gathered}
```

where Alice locally prepares a purification $`\phi_\tau`$ and sends
the input. For every $`0<\epsilon<1`$ the prescription below gives a
threshold $`n_0`$ such that **for every $`n\ge n_0`$** LOCC can simulate
$`n`$ repetitions from their actual initial state with

```math
 \begin{gathered}
 \|\rho_{\rm out}-\rho^{\otimes n}\|_1\le\epsilon, \\
 \#\sigma_{\bar\tau}\le\lfloor(1+\epsilon)mn\rfloor, \\
 \#\text{ extra Bell pairs}\le\lfloor\epsilon mn\rfloor .
 \end{gathered} \quad\text{(15)}
```

Only the two laboratories act. This does not manufacture an initial
state entangled with the reference. The converse for capacity uses
locally preparable initial states and takes no credit for shared
input entanglement. The program is chosen for this protocol on this
input. No universal channel simulation in diamond norm is asserted.

All analytic statements allow arbitrary fixed finite matrices. For
a computable threshold take rational accuracy or a smaller positive
rational, certified supports of the queries and restricted channel
environments, and positive rational lower bounds on their nonzero
central spectra. Dimensions and these lower bounds suffice to
overestimate the threshold. For example finite algebraic Kraus,
instrument and input data determine them by finite linear algebra.
For effective synthesis assume computable matrix entries and these
support data. A small unresolved singular value in rounded data does
not certify a null space. No oracle for distinguishing near ties
in the tensor spectra is needed.

## Route an ideal query with all its correlations

Alice will hide the queries among extra inputs, keeping the random
permutation coherent. We compare the full collection of positions
with a mixture of nearby product states, independent of the reference.
The following parameters split the error and resource allowances.

```math
 \begin{gathered}
 f=\epsilon/16,\quad \delta=\epsilon/(4m), \\
 \xi=\delta^2/4,\quad \lambda=\epsilon/2 .
 \end{gathered}
```

Work first at one marginal $`\tau`$ of support dimension $`d_A`$ and
minimum positive eigenvalue at least $`\mu`$. A one-dimensional query
is uncorrelated with its extension. Bob can prepare its known output
locally. Skip all simulated operations on that slot and discard its
allocated resources.

Otherwise put $`s=d_A^2-1`$. Choose real Hilbert–Schmidt orthonormal
Hermitian coordinates $`X_0=\sqrt\tau,X_1,\ldots,X_s`$ and put
$`H_j=\tau^{1/4}X_j\tau^{1/4}`$. Then $`H_0=\tau`$, the other matrices
are traceless, and the canonical pair density is
$`\psi_{RA}=\sum_{j=0}^s H_j^{\mathrm{𝖳}}\otimes H_j`$ by completeness.
For any full-rank density $`\nu`$ Hölder gives
$`\|Y\|_1\le\|\nu^{-1/4}Y\nu^{-1/4}\|_2`$. Thus on tensor powers of
$`\tau`$ (or its transpose) the whitened words are orthonormal.

Choose an integer $`L`$ and then a positive integer $`K`$ so that

```math
 \begin{gathered}
 \sum_{l>L}(l+1)^s e^{-fl/[2(1+f)]}<\xi/4, \\
 \sum_{l=1}^L(l+1)^s(\sqrt s L/K)^l<\xi/4 .
 \end{gathered} \quad\text{(16)}
```

For the first test sum a geometric majorant from $`L+1`$, using the
ratio at that first index once below one. Both choices terminate.
Use $`r=\sqrt{\mu}/(2\sqrt s)`$ or a smaller positive rational.
Put

```math
 \begin{gathered}
 k_2=\lceil fn\rceil,\quad
 k_1=\lceil C_1\sqrt n\rceil, \\
 C_1\ge 2K\sqrt{1+f}/r, \\
 N=n+k_1+k_2,\quad
 r_n=K\sqrt N/k_1 .
 \end{gathered}
```

Take $`C_1`$ integral. Require $`N\le(1+2f)n`$, guaranteed by
$`C_1/\sqrt n+2/n\le f`$. Thus $`r_n\le r`$. Let each $`u_j`$ be the sum
of $`L`$ independent uniforms on $`[-1/L,1/L]`$, independently across
coordinates. For correlated dummies use the mixture over $`u`$ of
$`k_1`$ copies of
$`\eta_u=\tau+r_n\sum_j u_jH_j`$.
It lies between $`\tau/2`$ and $`3\tau/2`$ since
$`\|\sum u_j X_j\|\le\sqrt s`$. Also use $`k_2`$ independent
$`\tau`$ dummies.

Purify the dummy density locally. Alice coherently permutes the $`N`$
positions uniformly, retaining the key. Trace her retained registers
to test decoupling of the $`n`$ untouched references from the positions.
In the expansion of $`\psi^{\otimes n}`$, a nonzero count vector
$`v`$ of order $`l`$ contributes a sum on the references times the
same permuted average on the positions. Write
$`b_v=l!/\prod_j v_j!`$. The reference sum has trace norm at most
$`\sqrt{\binom nl b_v}`$ by whitening. There are at most $`(l+1)^s`$
such vectors at order $`l`$.

* For $`l>L`$, first permute with the independent dummies. The
  output norm is at most $`1/\sqrt{\binom{n+k_2}l b_v}`$ by
  orthogonality. Appending the correlated dummies and averaging
  again cannot increase it. The product of bounds is at most
  $`\exp[-fl/(2(1+f))]`$.
* For $`1\le l\le L`$, first average the nonzero letters with the
  correlated dummies. At fixed $`u`$ this equals
  $`k_1!\,\partial_u^v\eta_u^{\otimes(k_1+l)} /[(k_1+l)!\,r_n^l]`$ by differentiating on distinct factors.
  Transfer derivatives to the law by distributional integration by
  parts. Each can use a separate uniform convolution factor of
  variation $`L`$ after differentiation. The remaining density powers
  have norm one everywhere on its support. After adding the other
  positions, the output norm is at most $`(L/(k_1r_n))^l`$.
  Multiplying by the reference bound gives at most
  $`(\sqrt s L/K)^l`$.

Together (16) leaves error less than $`\xi/2`$ relative to a
product with the **exact** position marginal from the zero word.

## Replace only the position marginal

At fixed $`u`$ set $`p=k_1/N`$, $`\zeta_u=\tau+p(\eta_u-\tau)`$.
The zero-word marginal is the permuted product of factors
$`\zeta_u+c_j(\eta_u-\tau)`$ with $`k_1`$ entries $`c_j=1-p`$ and the rest
$`-p`$. The linear term vanishes. At order $`l`$ the scalar coefficient
is bounded by $`(e k_1/l)^{l/2}`$ using Cauchy's estimate at radius
$`\sqrt{l/k_1}`$ on $`\prod_j(1+c_j z)`$, since
$`\sum c_j=0`$, $`\sum c_j^2\le k_1`$ and
$`|1+w|\le e^{\mathop{\mathrm{Re}}\nolimits w+|w|^2/2}`$.
Whiten by $`\zeta_u`$. The two letters are orthogonal, and the
whitened difference has Hilbert–Schmidt norm at most one by Hölder
and $`-\zeta_u\preceq\eta_u-\tau\preceq\zeta_u`$. Thus the symmetrized
word costs at most $`1/\sqrt{\binom Nl}`$. Using
$`\binom Nl\ge(N/l)^l`$, the total is at most $`ep/(1-\sqrt{ep})`$.
Make this less than $`\xi/4`$ for all larger $`n`$ using
$`p\le C_1/\sqrt n+1/n`$.

Now $`\zeta_u=\tau+(K/\sqrt N)\sum_j u_j H_j`$.
Choose a fixed finite rectangular grid on the cube, replacing each
cell by its center with the mass of the cell. For two points
$`u,v`$ the whitened difference using $`\zeta_v`$ has norm at most
$`2K\|u-v\|_2/\sqrt N`$. Indeed
$`\|\zeta_v^{-1/4}\tau^{1/4}\|\le 2^{1/4}`$ by square-root
monotonicity, and the $`X_j`$ are orthonormal.
Expanding the product difference into orthogonal whitened words
bounds its trace norm by $`\sqrt{\exp(4K^2\|u-v\|_2^2)-1}`$.
Make this less than $`\xi/4`$ throughout each cell. Rational cells
have computable masses by integrating the piecewise polynomial
density. This step changes the position marginal only.

Consequently the reference-position density is within $`\xi`$ in
full norm of $`(\tau^{\mathrm{𝖳}})^{\otimes n}\otimes\omega_N`$, where
$`\omega_N=\sum_i p_i\zeta_i^{\otimes N}`$ with a fixed finite list
of grid points. A purification is the real query with its reference
together with Alice's coherent label and canonical purifications of
the $`\zeta_i`$ on the positions. Uhlmann alignment acts only on the
query inputs and retained purification registers at Alice, after
local padding. The root fidelity is at least $`1-\xi/2`$, so the
aligned pure states are within $`2\sqrt{\xi}=\delta`$ in full norm.
The alignment commutes with applying the channel on the position
systems. Alice can thus act after the channel has already been
used to make the program. Reading the permutation and telling Bob
which outputs to retain gives exactly the ideal query channel in
the comparison dilation. Contractivity gives the claimed error.
Any other extension of the query marginal is a channel on the
purifying reference. This covers both parties' memories, records,
flags, and any inert reference without acting on them.

## Prepare every slot from a single source

For a slot as above set $`L_*=K\sqrt{s}/\sqrt{\mu}`$. Every grid
point obeys

```math
 \|\tau^{-1/2}(\zeta_i-\tau)\tau^{-1/2}\|\le L_*/\sqrt N .
```

Require $`L_*/\sqrt n\le f/2`$. Restrict the channel isometry to the
support of $`\tau`$ and use a minimal environment there. Its Kraus
operators $`K_a`$ are linearly independent, so the central environment
is strictly positive. Its Gram form on any nonzero combination
$`K=\sum_a c_a K_a`$ is $`\mathop{\mathrm{tr}}\nolimits K\tau K^\dagger>0`$,
up to basis conjugation. Use half a certified lower bound on this
spectrum for $`d`$ in [the finite lemma](finite.md). Indeed
$`\zeta_i\succeq\tau/2`$ and the complementary map preserves order.
Isometry preserves vector norm, so the Hilbert–Schmidt difference
of the physical $`Y_i`$ from $`Y_0`$ is at most
$`\|\sqrt{\zeta_i}-\sqrt\tau\|_2\le L_*/\sqrt N`$ by the
Sylvester bound and $`\|\sum u_j H_j\|_2\le\sqrt s`$.
Thus (1) holds with $`y=L_*, a=2y,c=a^2/d`$ once the slot conditions
hold. Use (14) with $`\delta,\lambda`$ above and require $`n\ge2^q`$.
The resulting state is the channel output on the coherent
purification of the exact finite-grid prior, up to error $`\delta`$.

The public sample required by that lemma comes from steering.
If $`\alpha\succeq \gamma\beta`$ with $`\alpha,\beta`$ normalized
input states, a purification of $`\alpha`$ admits a two-outcome
instrument on Alice's purifying side with success probability
$`\gamma`$ and a purification of $`\beta`$ on success. Purify the
decomposition $`\alpha=\gamma\beta+(\alpha-\gamma\beta)`$ with
orthogonal local flags, then read the flag. Purifications are
related by a local isometry on the Schmidt support. This continues
to hold after the physical transmission, by commutation.
Use the **same** $`\gamma=1-f/2`$ for every label in this slot, since
$`(1-f/2)(1+L_*/\sqrt N)\le1`$. Therefore conditioning on having
enough successes never reweights the public draw.

The following three integer counts apply simultaneously.

```math
 \begin{gathered}
 M_0=\lfloor(1+8f)mn\rfloor, \\
 B_0=\lfloor(1+4f)n\rfloor, \\
 N_j=n+k_{1,j}+k_2\le(1+2f)n .
 \end{gathered}
```

Require $`fn\ge4`$ and $`3m/(f^2 n)\le\epsilon/8`$.

1. Locally flag the decomposition of $`\bar\tau`$ into the $`m`$ ideal
   marginals on each of the $`M_0`$ copies. Each slot count has mean
   $`M_0/m\ge(1+8f)n-1/m`$, at least $`3fn`$ above $`B_0`$, and
   variance at most $`2n`$. The probability of a shortage in any
   one specified slot is at most $`1/(f^2 n)`$ by Chebyshev.
   Keep the first $`B_0`$ successes per slot in a deterministic order.
   Conditional on the flags these are product states of the required
   kinds. Forget the flags.
2. Draw a grid label independently for each nontrivial slot and
   steer its $`B_0`$ copies with probability $`\gamma`$ as above.
   The expected failures are at most $`(1+4f)nf/2\le5fn/8`$.
   There are at least $`2fn-1\ge7fn/4`$ spare positions. Variance
   is at most $`2n`$, so shortage costs at most $`2/(f^2 n)`$ per
   slot. Keep the first $`N_j`$ successes. Given success of all
   batches, discarding extraneous records leaves exactly the
   product of the required classical ensembles, by the constant
   steering probabilities.
3. On any shortage return a legal normalized failure output,
   leaving the untouched reference alone. Otherwise prepare the
   programs independently, using at most
   $`\sum_j\lfloor\lambda N_j\rfloor\le \lfloor\lambda(1+2f)mn\rfloor\le\lfloor\epsilon mn\rfloor`$
   extra ebits. All remaining work is local or classical.
   The stock $`M_0`$ is within (15). The union of shortages costs
   probability at most $`3m/(f^2 n)`$, and hence at most
   $`\epsilon/4`$ in full output norm. The variance estimates use
   independence across trials within a batch. No independence of
   different multinomial counts is needed.

## One threshold and the last-to-first argument

Choose the fixed coordinates, grid, $`K,L,C_1`$ separately for each
nontrivial slot. For $`N_*`$ in (1) one may use any integer at least
$`\max(1,4L_*^2)`$ for positivity and the stated bounds. Do the
finite-lemma choices once per slot, then increase a power of two
$`n_0`$ until every lower-bound condition on $`n`$ in this proof
holds there. Use the decreasing upper envelopes for $`p`$ and
$`N/n`$ above and strict slack in (16) and in the net. Every test
then holds at **every** larger integer. Computable conservative
rational bounds suffice throughout, including $`e<3`$ where needed.

Run the $`n`$ copies of the original protocol in parallel across
repetitions. Replace the calls **from last to first** in the
comparison. The prefix before a replacement is still ideal, so
the joint marginal entering it is $`\tau_j^{\otimes n}`$. Include
the entire rest of that prefix in its reference. The simulated
suffix is a channel, even with changed future transcripts, so it
cannot increase full trace norm. The resulting per-slot charge is
$`\delta`$ for routing, $`\delta`$ for the program and at most $`\delta`$
for other synthesis error. The latter can be zero under ideal local
operations. Together with the abort charge this is
$`3m\delta+\epsilon/4=\epsilon`$. This proves (15).
The target is the tensor power of the actual finite output. A small
single-block error to a Bell state need not stay small on tensoring.

There is no hidden effectiveness requirement at a support boundary
in the proof. For instance, with computable input data and certified
supports one can synthesize the remaining local isometries by
searching finite rational gate approximations in the appropriate
finite dimensions with a strict error margin. Even an exact
rank decision for a routing overlap or a comparison-clock
eigenvalue is unnecessary. More generally the full construction
uses finitely many instruments and outcomes at each $`n`$.
Reserve positive slack (e.g. do the construction with
$`\epsilon/2`$). Enumerate finite LOCC trees with that resource
stock, arbitrary finite local ancillas and computably dense local
unitaries followed by basis measurements. The strict full-output
test is semidecidable by certified matrix approximation. The
constructed finite tree and continuity imply termination. This
last observation concerns local synthesis only. The threshold
and resource bounds above need no such enumeration.

## Passage to the rate

Use a decreasing sequence of accuracies, such as $`1/l`$ for $`l\ge2`$,
and strictly increasing common thresholds tending to infinity.
Between thresholds keep all parameters of that accuracy fixed
except the specified block-size dependence. This gives
$`mn+o(n)`$ common probes, $`o(n)`$ extra ebits and full error $`o(1)`$
simultaneously. For a locally initialized protocol discard the
inert reference here and let $`\rho_{AB}`$ be its honest bipartite
output. Then

```math
 E_D(\rho_{AB})\le m E_D(\sigma_{\bar\tau}).
 \quad\text{(17)}
```

Indeed, concatenate with any strictly achievable distillation
rate of $`\rho_{AB}`$. If $`E_D(\sigma_{\bar\tau})>0`$, distill the
sublinear auxiliary supply from a growing $`o(n)`$ reserve of fresh
copies at a fixed positive rate. For any fixed small excess take a
deterministic larger linear input stock and discard the unused part,
then send the excess to zero. This accommodates arbitrary input
lengths. If $`E_D(\sigma_{\bar\tau})=0`$, replace the $`k_n=o(n)`$
Bell pairs by the separable shared diagonal state on $`2^{k_n}`$
symbols. It dominates $`2^{-k_n}\Phi_{2^{k_n}}`$ in positive order.
A claimed positive yield would give, for some large **finite** $`n`$,
Bell overlap at least $`2^{-k_n}(1-o(1))>1/D_n`$ on a target of
exponentially growing dimension $`D_n`$. Isotropic twirling and
common two-level projection give an entangled two-qubit state
with positive success probability. It is distillable, contradicting
zero distillability of the source. The argument also follows from
[Schmitt and Sutter, Lemma 2.2](https://arxiv.org/html/2610.35722v1).
No subadditivity of $`E_D`$ on different states is assumed.

Now take any fixed finite rate strictly below the two-way capacity,
retaining Bell registers of the indicated size $`D`$ in a sequence
of finite protocols with half-trace error $`t\to0`$. Here $`h_2`$ is binary
entropy in bits.
[Conditional entropy continuity](https://arxiv.org/abs/1507.07775)
and [hashing](https://arxiv.org/abs/quant-ph/0306078) give

```math
 \begin{gathered}
 E_D(\rho_{AB})\ge-H(A|B)_\rho
 \\
 \ge \log_2 D-2t\log_2 D-(1+t)h_2(t/(1+t)).
 \end{gathered}
```

Divide (17) by $`m`$ and pass to this sequence **after** proving (17)
for each fixed protocol. Repeating any purified probe followed by
joint distillation gives the other direction. Thus

```math
 \boxed{\displaystyle Q_2(\mathrm{𝒩})=\max_{\tau}
         E_D\big((\mathrm{id}\otimes\mathrm{𝒩})(\phi_\tau)\big).}
 \quad\text{(18)}
```

Here $`\phi_\tau`$ denotes its pure density in the displayed formula.
The supremum conclusion uses no state-continuity theorem for $`E_D`$.
The maximum follows from continuous canonical purification, compactness
and [Schmitt and Sutter, Theorem 1.2](https://arxiv.org/html/2610.35722v1).
The same theorem bounds the difference on two channels at half-diamond
distance $`t<1/16`$ by $`4\sqrt t\log_2\min\{|A|,|B|\}+4h_2(\sqrt t)`$,
uniformly in the input, hence also after maximization.
This addresses the quantum part of [Open Problem S7](https://arxiv.org/html/2612.02372v1#S14)
on these premises. It yields neither a formula for computing state
distillation by a single copy nor a general private-capacity continuity
claim.
