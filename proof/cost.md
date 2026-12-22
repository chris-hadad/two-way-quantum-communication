# A sharp square-root cost at fixed accuracy

[Research home](../README.md) · [Capacity proof](README.md) · [Checks](../checks/README.md)

For each fixed finite smooth family in [the finite lemma](finite.md)
and fixed positive error tolerance the extra initial Bell-pair cost
is $`O(\sqrt N)`$. For **one fixed family of two labels**, satisfying
the induced tie and noncommutation tests, even error $`1/20`$ needs
$`\Omega(\sqrt N)`$ extra Bell pairs. Thus the exponent is sharp in
general. Constants depend on the family and tolerance. The lower
bound concerns conversion of a given sampled block. It puts no
such lower bound on preparing a program by some other means or on
the capacity protocol.

The upper proof refines the rotation method from the
[separate reconstruction](reconstruction.md). The two lower examples
were posed [separately](cost-input.md). Both proofs include complete physical
outputs and worst-branch initial stock.

## Weak products without the logarithms

Consider the implementation question in [the inputs](cost-input.md).
Increase the bounds $`G,C`$ to positive integers. Write $`d=d_B`$.
Define

```math
 \begin{gathered}
 A=Gd^2 C,\quad L=A\sqrt N, \\
 r=G(d^2 C)^2 N, \\
 M=4d^2rGN,\qquad \theta=\frac{C}{4r\sqrt N}.
 \end{gathered}
```

In particular $`M\theta=L`$ **independently of the product-formula
refinement**. The entire circuit can be implemented on arbitrary
referenced inputs with at most

```math
 \begin{gathered}
 47L+13\text{ initial Bell pairs}, \\
 \frac2N+2\cdot 2^{-L/8}+2\cdot\frac{e^{-L/6}}{1-e^{-L/6}}
  \\
 \text{full trace error}.
 \end{gathered} \quad\text{(22)}
```

Use the trivial bound two if smaller. Count the maximum initial
stock over all branches. This statement
allows unbounded local processing and classical communication.

### Elementary rotations

At one site include the whole signal at Alice in her system.
The generator of the controlled unitary has norm at most $`C`$ by
direct sum. Products over sites commute within the layer before
approximation. Expand the generator into $`d^2`$ Hermitian terms on
Bob's side using diagonal matrix units and the real and imaginary
Hermitian off-diagonal pairs. The associated Alice operators have
norm at most $`C`$, by taking block entries and their Hermitian and
skew-Hermitian parts. Scale them by $`1/C`$.

For any Hermitian contraction $`H`$, use the two local reflections

```math
 R_\pm(H)=\begin{pmatrix}H&\pm\sqrt{I-H^2}\\
                         \pm\sqrt{I-H^2}&-H\end{pmatrix}.
```

Their average is $`\mathop{\mathrm{diag}}\nolimits(H,-H)`$. Apply this to both
laboratories. The enlarged generator is a sum of $`4d^2`$ products
$`P\otimes Q`$ of reflections with coefficient $`C/4`$. The exact
evolution preserves the zero auxiliary bits and restricts there to
the original gate. For time $`1/\sqrt N`$ split the sum by the
first-order product formula into $`r`$ repetitions. The error per
site is at most $`(d^2C)^2/(rN)`$ in operator norm. Indeed a two-term
split for time $`t`$ costs at most $`t^2\|[H_1,H_2]\|/2`$ by integrating
the conjugation derivative twice and using unitarity. Sum over pairs
and steps. The whole error after at most $`GN`$ sites is at most $`1/N`$
in operator norm, including work bits. This gives the first term
of (22). Pad inactive slots by canceling terms or use these counts
as upper bounds.

A partially entangled pair $`\cos x|00\rangle+i\sin x|11\rangle`$
with controlled local $`P,Q`$ and two local $`X`$ measurements gives
the four Kraus operators $`\frac12 e^{\pm ixP\otimes Q}`$, with
sign set by parity. Thus the signs are fair even conditional on
all preceding history and any reference. Start at $`x=\theta`$,
doubling after each minus. After $`j`$ minuses the cumulative angle
is $`-(2^j-1)\theta`$. A plus at $`2^j\theta`$ gives exactly $`\theta`$.
At $`J=\lceil\log_2(1/\theta)\rceil`$ minuses implement the final
correction deterministically. Alice coherently records the $`P`$ sign
in a qubit, teleports it to Bob for the corresponding controlled
rotation of $`Q`$, receives it by teleportation and erases the sign
on her side. This uses two Bell pairs even with arbitrarily many
Alice control states. There is no measurement of $`P`$.

### Initial stock and normalized error

First imagine unlimited independent pairs. The demand at level $`j`$
is dominated by a binomial with mean $`\mu_j=M2^{-j}`$. One can
preassign independent fair signs to each slot and depth because
the conditional probabilities are constant. Stock
$`m_j=\lceil2\mu_j\rceil`$ partial pairs at each $`j<J`$ and $`2m_J`$
whole Bell pairs at the correction level. Abort to a valid output
on overflow. Since $`2^J<2/\theta`$, $`\mu_J>L/2`$. The binomial
upper tail at twice its mean is at most $`e^{-\mu_j/3}`$ (apply
Markov to $`2^X`$ and use $`2\ln2-1>1/3`$). Thus the total overflow
probability is bounded by
$`\sum_{k\ge0}e^{-2^k L/6}\le e^{-L/6}/(1-e^{-L/6})`$.
Averaging all branches costs at most twice this in full trace norm.

Now charge actual preparation. The partial stock is a product pure
state. Its Schmidt probabilities have Rényi entropy of order $`3/4`$
in bits at most

```math
 \begin{aligned}
 H_{3/4}
 &\le6\sum_{j < J} m_j(2^j\theta)^{3/2}\\
 &\le 12 M\theta^{3/2}\frac{2^{J/2}}{\sqrt2-1}
       \\
 &{}+6\theta^{3/2}\frac{2^{3J/2}}{2^{3/2}-1}
 \\
 &\le42 L+10 .
 \end{aligned}
```

Indeed $`4\log_2(|\cos x|^{3/2}+|\sin x|^{3/2})\le6|x|^{3/2}`$
by $`\ln(1+v)\le v`$ and $`4/\ln 2<6`$.
Keep coefficients with probability $`p\ge2^{-(43L+10)}`$.
Their count is at most $`2^{43L+10}`$. The omitted mass is at most
$`2^{-(43L+10)/4}\sum p^{3/4}\le2^{-L/4}`$. Normalize.
Alice can prepare the truncated vector and teleport Bob's compressed
Schmidt register with $`\lceil43L+10\rceil`$ Bell pairs, then Bob
decompresses. The second term of (22) is the resulting pure-state
trace norm allowance. This comparison is made on the stock **before**
the capped protocol, which is a channel. The truncated pairs need
not yield independent signs. Adding $`2m_J\le4L+2`$ gives (22).
No label, sign record, stop or local failure is omitted.

For [the finite proof](finite.md), keep (13)'s first three terms
in vector distance. Replace its last term in **full** norm by (22)
with $`C\ge2\kappa`$ and $`G=2+4(T-1)`$. The physical approximation
bounds telescope on arbitrary inputs. Increase $`N`$ until (22)'s
full error is below $`\delta/4`$ and $`47 A\sqrt N+13\le\lambda N`$.
The decreasing envelopes work at every larger integer. The same
replacement applies to [the two-sided search](limit.md). This gives
the claimed fixed-accuracy order. In particular the [four-rotation
certificate](tangent.md) can instead use $`A=1728`$, so $`N\ge2^{42}`$
already gives at most $`N/20`$ Bell pairs and error below 0.016.
These sufficient thresholds do not assert a practical crossover.

## Why a square root can be necessary

Use the two [physical families](cost-input.md). The channel has
three independent Kraus matrices $`I_D\otimes\langle f|`$, hence
minimal environment $`F`$. The induced coefficient matrix is the
transpose of the $`F`$ marginal. It has the exact central spectrum
$`2/3,1/6,1/6`$. All states are positive on the full input support
for the stipulated $`N\ge1024`$, as also checked below. In the second
family the two derivatives are $`H_1^{\mathrm{𝖳}}/2,H_3^{\mathrm{𝖳}}/2`$.
Their difference has a nonscalar bottom block and a nonzero
top-to-bottom entry. Entry $`(0,1)`$ of the commutator is $`-t/64`$
to first order, while the entire quadratic term has norm at most
$`9t^2/512`$. It cannot cancel. The two perturbed labels of the first
family satisfy the same conclusions with both derivatives doubled.

Put $`q_\mp=1/4\mp4/\sqrt N`$. The first two labels have Bob qubit
marginal $`\mathop{\mathrm{diag}}\nolimits(1-q_\mp,q_\mp)`$, respectively, in
both families. Define

```math
 \begin{gathered}
 |\phi_q\rangle=\sqrt{1-q}|00\rangle+\sqrt q|11\rangle, \\
 |\chi\rangle=\frac{|1\rangle|\phi_{q_-}\rangle^{\otimes N}
                   +|2\rangle|\phi_{q_+}\rangle^{\otimes N}}{\sqrt2}.
 \end{gathered}
```

Here the first data qubit is Alice's purifying copy of $`D`$ and
the second is Bob's $`B`$. Test the projector on $`\chi`$ after
discarding Alice's qutrit registers. The test need not itself be
LOCC. It witnesses distance on the **requested output**.

### What any simulation can achieve

Let $`m=\lfloor N/4\rfloor`$, $`l=\lfloor2\sqrt N\rfloor`$ and
$`R_k=\sum_{j=0}^k\binom Nj`$. Consider the low-population sample.
Its Bob marginal has probability at most $`1/16`$ on words of weight
greater than $`m-l`$, by mean $`N/4-4\sqrt N`$, variance at most
$`N/4`$ and Chebyshev. Indeed the first excluded integer is at least
$`2\sqrt N`$ above the mean. Project **for comparison only** and
normalize. A purification changes by at most $`1/4`$ in half trace
norm. The projected state's Schmidt number is at most $`R_{m-l}`$
since Bob's support has that dimension. This holds for mixed
states too, or give a purifying system to Alice for the bound.

For every $`1\le j\le m`$ the binomial ratio
$`\binom Nj/\binom N{j-1}\ge3`$. Therefore
$`R_m\ge3^l R_{m-l}`$. If the initial supply is $`k\le l\log_2 3`$
Bell pairs, every LOCC output from the projected state has Schmidt
number at most $`2^kR_{m-l}\le R_m`$. This follows on each refined
branch by local matrix multiplication and survives mixtures,
discarding and limits. Any squared overlap with $`\chi`$ is bounded
by the sum of its largest $`R_m`$ Schmidt probabilities. For a pure
competitor project $`\chi`$ onto its Bob support and use the maximum
trace on a subspace of that rank. Extend by convexity.

Bob's marginal of $`\chi`$ is the equal mixture of the two Bernoulli
products. The largest $`R_m`$ probabilities correspond to weights
through $`m`$ since $`q_\pm<1/2`$. The $`q_+`$ part gives mass at most
$`1/64`$ there by Chebyshev at distance $`4\sqrt N`$. The $`q_-`$
part gives at most one. Restoring the original low sample costs
at most $`1/4`$ in this effect. Thus the low sample contributes
conditional test probability at most

```math
 \tfrac12+\tfrac1{128}+\tfrac14=\tfrac{97}{128}.
```

For every other sample allow probability one, including all
ancillary outputs and aborted executions. There is no obligation
to retain the original draw.

### The target passes more often

For the first family the target passes with probability $`31/32`$
since the first two labels factor off exactly the same qutrit
purification. The actual probability is at most
$`1-(31/64)(31/128)`$ under the stated stock. Full error is at
least twice the difference, $`705/4096`$.

For the second family the *same two labels* carry the noncommutation.
Compare their input densities $`\zeta_i`$ with the products
$`\zeta_i^0`$ obtained by dropping just the $`H`$ perturbations.
Each product is at least $`I/48`$ and the additional term has
norm at most $`(1/64)(3/4)(3/16)`$, so both densities are at
least $`I/64`$. The Sylvester bound gives

```math
 \begin{gathered}
 \|\sqrt{\zeta_i}-\sqrt{\zeta_i^0}\|_2^2
 \\
 \le16\,\frac{t^2}4 \mathop{\mathrm{tr}}\nolimits(\tau_D^2)
                         \max_j\mathop{\mathrm{tr}}\nolimits(H_j^2)
 \\
 =\frac{15}{256N}.
 \end{gathered}
```

The two one-site purification overlaps are real and at least
$`1-15/(512N)`$. The coherent product overlap is thus at least
$`1-15/512`$. The product comparison passes the physical test
certainly, so the coupled target passes with probability at least
$`(1-15/512)^2\ge241/256`$. The actual probability is at most
$`(1+97/128)/2=225/256`$. This is a physical **full trace error
of at least $`1/8`$**. In particular error $`1/20`$ requires

```math
                  k>\lfloor2\sqrt N\rfloor\log_2 3 .
```

This is a lower bound for a general LOCC implementation of the
specified sampled-state task, independent of the polar or clock
ansatz. Its mechanism is the difference of the ordered Schmidt
masses of the data. Noncommutation is present but is not claimed
to cause the lower bound. Since a square root is sublinear, this
result is compatible with the capacity equality. It does not lower
bound the cost of conversion from freely chosen banks of probes.
