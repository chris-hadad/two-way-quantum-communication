# Mixed positions in a single joint protocol

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

Two different lower bounds on the same deficit need not
add. This page uses the [balanced pair preparation](ten-edges.md)
with all positions independent. The [small-weight proof](other-side.md)
controls one block N and the [projection](projection.md)
controls another O. Here are the exact overlap cost,
a case where both bounds apply with a joint reply, and
two protocols that defeat simpler arguments. The
additional bound in this chapter need not be used when
all positions fall in a single proved interval.

## Allocation

Fix a position split $`O,N`$ independently of the experiment. Take $`d_i\in[0,.016]`$ in N and $`d_i\in[.01573,.1]`$ in O unless specified otherwise. Write $`m=|N|`$, $`C=\ln(5/2)`$, $`c=5\ln(3)/6`$, $`\kappa=C-c`$. Use independent axis priors, with the fair independent orientations and arbitrary report kernels of the physical experiment. Let $`F=(S,R)`$. Resample $`W`$ independently of $`X`$ at the full $`E,F`$, let $`B_i=\{W_i,E_i\}`$ and keep the common side word $`D`$. The exact identity is

```math
\begin{gathered}
 \Delta=nC-H(X\mid E,F)\\
 =I(A;S)+I(X;B,R\mid S).
 \end{gathered}
```

Independently of all other choices given $`X_O`$, draw $`V`$ from the product of the true fresh pair kernels on $`X_O`$. Then $`(V,B,F)`$ has the same law as a fresh projection of $`W_O`$ together with $`A,F`$. Consequently, by the per-axis inequalities in [the projection calculation](projection.md),

```math
I(V;B,F)\ge \sum_{i\in O} I(V_i;B,F) \ge G_O:=\sum_{i\in O}g(d_i).
```

The first comparison uses independence of the marginal $`V_i`$. The individual inequalities still condition on all the original pairs, including those in $`N`$. This use of a subset of the projection requires no separate protocol.

Put the $`N`$ positions first in the forward order. Define

```math
\begin{aligned}
a_N&=I(A_N;S),\\ J_N&=I(X_N;B,R\mid S),\\ \Delta_N&=a_N+J_N,\\
P&=I(X_N;A_O\mid A_N,S),\\
Z&=I(V;X_N\mid B,F)\\ &\quad+I(X_O;B,R\mid S,V,X_N),\\
Q&=I(X_N;B\mid E_N,F),\\ Y_N^*&=H(X_N\mid E_N,F).
\end{aligned}
```

The two exact identities are

```math
\boxed{\begin{gathered}
 \Delta=\Delta_N+I(V;B,F)-P+Z,\\
 \Delta_N=m C-Y_N^*+P+Q.
 \end{gathered}} \quad\text{(1)}
```

For the first identity, the difference $`\Delta-\Delta_N`$ is
$`I(A_O;S\mid A_N)+I(X_O;B,R\mid S,X_N)`$.
On the other hand,

```math
\begin{gathered}
 I(V;B,F)+Z\\
 =I(V;S,X_N)+I(X_O;B,R\mid S,X_N).
 \end{gathered}
```

Here $`V`$ is generated from $`X_O`$ alone. The law of $`(V,S,X_N,A_N)`$ equals that of $`(A_O,S,X_N,A_N)`$, by the ordering of the first report. Now $`I(V;S,X_N)=I(A_O;S\mid A_N)+P`$, since $`A_O,A_N`$ are independent and $`A_N`$ adds no information about $`A_O`$ given $`S,X_N`$.

For the second identity, $`a_N+H(X_N\mid S)=m C+H(X_N\mid A_N,S)`$. Given $`B,F`$ the side word $`D_N`$ and $`E_N`$ determine one another, and $`D_N`$ is also determined by $`X_N,F`$. Hence

```math
\begin{gathered}
 H(X_N\mid B,F)\\
 =H(D_N\mid A,F)+H(X_N\mid B,E_N,F)
\\
 =H(X_N\mid A,S)+Y_N^*-Q.
 \end{gathered}
```

Subtract. This also shows exactly where $`P`$ enters upon changing the conditioning.

## The low-position information budget

Use the local hypotheses in [the direct prefix proof](selection.md), with $`\eta\le\alpha`$, and [the late scores](ten-check.md) $`\ell_i=.000712`$. With $`M=1+\alpha+\gamma`$, define

```math
\begin{gathered}
 K_N=\sum_{i\in N}[\rho_i(1+\alpha)e_i+(1-\rho_i)\ell_i],
\\
 G_N=\frac{K_N+\epsilon m\kappa}{M+\epsilon}.
 \end{gathered}
```

Then

```math
M\Delta_N+\epsilon(mc-Y_N^*)\ge K_N. \quad\text{(2)}
```

The conditioning details are essential.

* The history $`Z_i=(S,X_{< i})`$ runs over the $`N`$ order alone. It contains neither $`V`$ nor an $`O`$ survivor. In $`T_i=H(X_i\mid A,Z_i)`$ retain the **whole** original pair word. For the local likelihood calculation include $`A_O`$ with the later $`N`$ pairs. The reversal ratio uses one common first likelihood, averaging over the same independent orientation coins of all these pairs. Alice sees one pair word on reversal. Dropping $`A_O`$ here would permit the effective reply to depend on the orientation. Its entropy effect is exactly $`P`$ summed over the order.
* $`J_i=I(X_i;B,R\mid Z_i)`$ sums to $`J_N`$. The [orientation comparison](ten-edges.md) holds because $`B,F,D_{< i}`$ and $`A,F,D_{< i}`$ have the same law. Use $`Y_i^*=H(X_i\mid E_N,F,X_{< i})`$ in the $`\epsilon`$ term. Both this entropy and $`Y'_i=H(X_i\mid B,F,X_{< i},D_i)`$ are bounded above by the same allowed forecast cost, since the latter conditioning reveals $`E_i`$. No further ordering of $`Y_i^*,Y'_i`$ is required.
* The erasure proof of the early compensation needs $`a_N`$ only. Marginalizing $`X_O`$ gives a legitimate kernel from independent $`X_N`$ to $`S`$. Run the erasure argument on $`N`$. The actual fine likelihood also sees $`A_O`$, so conditional Jensen for the convex compensation is in the required direction.
* With $`L_i=I(D_i;A\mid F,D_{< i})`$, $`\sum_{i\in N} L_i=I(D_N;B\mid F)\le I(X_N;B\mid F)`$. The early $`U_i`$ is at most $`I(X_i;R\mid Z_i)+L_i`$, by the same side recovery. Thus $`\sum_{\mathrm{early}}U_i+\sum_{\mathrm{late}} L_i\le J_N`$. Shared side prices must use the exchange-invariant $`F,D_{< i}`$.
* For the redrawn-pair charge condition on **only** $`X_N,S`$. All local tilts and normalizers in this order are measurable there. Independence of the marginal $`B_i`$ gives

```math
\begin{gathered}
 \sum_{i\in N}𝔼 D_{\mathrm{KL}}(P_{B_i\mid X_N,S}\Vert p_i)
\le I(B_N;X_N,S)
\\
 \le I(A_N;S)+I(X_N;B,R\mid S).
 \end{gathered}
```

Adding $`X_O`$ to this conditioning would not justify the last bound. Use an order and selection independent of realizations as in [the full comparison](ten-edges.md).

Combining (1) and (2) gives the repaired hybrid estimate

```math
\boxed{\displaystyle
\Delta\ge G_O+G_N+Z-\frac{M}{M+\epsilon}P
                          +\frac{\epsilon}{M+\epsilon}Q .} \quad\text{(3)}
```

In particular the conversion from $`Y_N^*`$ recovers the fraction $`\epsilon/(M+\epsilon)`$ of the overlap. It does not automatically recover all of it. The exact slack $`I(V;B,F)-G_O`$ can be retained as well.

For $`d_i\in[0,.016]`$ in N the [verified
margins](ten-edges.md) give
$`G_N\ge m(\kappa+.00000145522)`$. The examples
below usually spend only the surplus on O.

## Quantitative regimes

From the first-report ordering,

```math
\begin{gathered}
 P=I(A_O;X_N\mid S)-I(A_O;A_N\mid S)\\
 \le I(X_O;X_N\mid S).
 \end{gathered}
```

Thus an arbitrary joint reply costs no overlap if the first posterior factors across the split. More generally suppose the first posterior has a mixture representation making $`X_O,X_N`$ independent given $`S,U`$. Extend the joint law by drawing the latent $`U`$ from $`X,S`$, independently of the other variables given those. The original pair channels are consequently unchanged given $`X,S,U`$. Data processing gives $`P\le I(U;X_N\mid A_N,S)\le H(U\mid S)`$ for a discrete mediator. One may use this price without conditioning the reply or the redraw on the mediator.

Suppose Bob first makes arbitrary local reports on the two blocks, independently given their own survivor blocks. He then adds $`k`$ joint bits. If each bit conditional on all survivors and previous reports has probability in $`[(1-\theta)/2,(1+\theta)/2]`$, the additional cost satisfies

```math
\begin{gathered}
 P\le I(X_O;X_N\mid S)\le k\Psi(\theta),\\
 \Psi(z)=\frac12[(1+z)\ln(1+z)\\
 +(1-z)\ln(1-z)].
 \end{gathered}
```

Indeed the blocks are independent given the local reports. The increase in conditional mutual information is at most the information carried about the joint survivors by the new bits, bounded by their entropy minus their conditional entropy. Since $`\Psi''(z)=1/(1-z^2)`$, $`\Psi(.02)\le .02^2/[2(1-.02^2)]<.000200081`$. For each $`d_i=.1`$ high position the verified surplus is more than $`.001080-.000780492=.000299508`$. Thus one such bit per high position fits even when the low scores supply only $`G_N\ge m\kappa`$. This example allows arbitrary strength in the local first messages. Even outside the low range, the separate estimate $`\Delta\ge I(V;B,F)\ge G_O`$ follows directly from the full information identity and data processing.

### Positive overlap where the sharper price matters

Take one $`O`$ position at $`d=.1`$ and one $`N`$ position at $`d=0`$. Let $`g=(-1,-1,0,1,1)`$ on the five sites. Send $`s=\pm1`$ with probability $`(1+s\theta g(X_O)g(X_N))/2`$, $`\theta=.05`$. Write $`m(a)`$ for the average of the two site scores on edge $`a`$. The centered scores make the bit independent of each survivor block separately. Bayes' rule gives exactly

```math
P=𝔼\Psi(\theta m(A_O)g(X_N))
   -𝔼\Psi(\theta m(A_O)m(A_N)),
```

with expectations in the original product law. The physical weights give $`𝔼 m(A_O)^2=3/10`$ and $`𝔼\mathop{\mathrm{Var}}\nolimits (g(X_N)\mid A_N)=19/30`$. The Jensen gap bounded by the minimum and maximum curvature of $`\Psi`$ on $`[-\theta,\theta]`$ gives

```math
19/80000\le P\le19/79800<.000238096.
```

The broader price $`I(X_O;X_N\mid S)=𝔼\Psi(\theta g(X_O)g(X_N))`$ is at least .0008. The sharper price fits the high surplus with more than .00006141 nats left per two-position block using just $`G_N\ge m\kappa`$. Repeat independently across blocks, still allowing an arbitrary joint reply, since this first-stage overlap adds across independent blocks.

There is an unconditional cross-check in this particular example. Given all pairs and reports the orientation probabilities at every position are between .475 and .525. This follows from the ratio of the two bit likelihoods and the reply order. Hence $`H(X\mid E,F)\le H(X\mid D,F)`$ is at most the sum of the expected log sizes of the survivor sides. Each term is at most the larger of $`(21\ln 3+19\ln 2)/40`$ and $`21\ln4/40`$, both below $`c`$. This independent check uses only the orientation bounds.

## Why the two shortcuts fail

Use the same two priors and label sites modulo five. Report $`s=X_N-X_O\pmod5`$. Align the second pair by subtracting $`s`$. If the two aligned pairs differ, their common endpoint is the survivor. Alice uses the same cut in aligned coordinates with the two noncommon endpoints forming its smaller side. If identical, choose uniformly from the six separating 2/3 cuts and use the same cut on both axes. Undo the shift on the second axis. All choices are available from the pairs and first report alone.

[The exact witness](../checks/mixed_cost.py) enumerates 8,040 positive histories, including the redraw and independent fresh projection. It certifies

```math
\begin{aligned}
.04332169878&< H(D_N\mid A,F,V)<.04332169879,\\
.09377604947&< H(D_N\mid B,F,V)<.09377604949.
\end{aligned}
```

Thus putting $`V`$ into both orientation histories reverses the desired comparison. The extra term $`I(X_O;B,R\mid S,V,X_N)`$ is exactly zero since the first survivor is determined by the shift and the second. The $`O`$-first alternative also fails a simple payment. In this example

```math
\begin{gathered}
 -.19146160665\\
 < I(X_O;B,R\mid S,V)-I(X_O;A_N\mid S,A_O)\\
 <-.19146160663 .
 \end{gathered}
```

For comparison, $`Y=H(X\mid E,F)`$ is about .91245 nats in **total**. This protocol is well below the benchmark.

On this example $`Z>P`$, but the sign is not universal. Retain the shift report and instead encode each pair by a distinct separating cut. Shift both endpoints by one on a pentagon edge and by two on a diagonal, using the shifted pair as the small side. This map is injective and separates every edge. Then $`F`$ reveals $`A`$, so $`W=X`$, $`B=A`$. Given the shift and the second pair, the first survivor has two equally likely choices. The channel to $`V`$ distinguishes them with probability $`3/4`$, so $`P=(3/4)\ln 2`$. Given both pairs this ambiguity remains only when the aligned pairs coincide, of probability $`1/4`$. Hence $`Z=(3/16)\ln 2< P`$. This disproves dropping the overlap from the exact information allocation by a sign argument. It does not determine whether unused slack in the two local bounds could pay it in every protocol.

The [mixed example](../checks/mixed_cost.py) uses exact rational probabilities, combines the histories by integer counts, and evaluates every required entropy using outward log bounds. After reduction by powers of two to $`[1,2]`$, the odd series for the log through degree 29 has tail at most $`18/(31\cdot8\cdot3^{31})< 10^{-15}`$. All interval decisions and the positive-overlap moment bounds use integers or rationals.
