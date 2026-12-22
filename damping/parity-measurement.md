# Two bounds from one measurement

[Hidden parity](hidden-parity.md) · [Amplitude damping](README.md) ·
[Reproduction](../checks/README.md#feedback)

The key distinction is between a **physical survivor** and a
**uniform test word**. They need not even have the same support.
The likelihood of Bob's report is defined on both.

## The physical histories

In a [saved five-site block](experiment.md#the-experiment) Alice
keeps the label of the occupied edge. Bob has seen one count.
With E inaccessible, the state including the loss is

```math
 \frac1{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A|x\rangle_B|e\rangle_E .
```

After collecting eight blocks, Alice can use the permutation
filter in that construction to prepare any law $`\pi`$ on A in
announced coordinates. Set $`M=256,\ N=5^8,\ D=N/M`$. At each
of the M fair orientations $`x\in a`$ with opposite word e, the
squared amplitude for reports s and r is

```math
 \pi(a)b_s(x)q_s(r\mid a)/M .
```

For each x Bob's likelihoods sum to one. For each a,s Alice's
reply probabilities sum to one and must work on every orientation
of a. Each reply specifies eight cuts of sizes one and four or
two and three separating the occupied pairs. Complete even
unused inputs, and continue a zero-credit rejection by any legal
reply for an upper bound. Each announced label uses one positive
diagonal square root, with all contributions to its probability
summed first. No hidden mixture index is read.

At fixed E,S,R the sides of X are determined. Bob can announce
them and Alice can then announce the opposite endpoints of A.
These equal E without reading the environment. Distinct survivors
now give distinct labels in both labs, with the row probabilities
as squared Schmidt coefficients. Hence the remaining yield on
repetition is $`Y=H(X\mid E,S,R)`$.

Use [concentration and the separable comparison](experiment.md#rates-and-resources)
on the whole bank. At fixed survival collect with positive frequency
slack, discard incomplete groups, concentrate by Schmidt types and
take the large-sample limit before removing slack. For the converse
dephase in the Schmidt basis at each pure label. The resulting
separable comparison has relative entropy cost Y. A target of rank
k and overlap f costs at least $`f\ln k-h(f)`$ on average over
public outputs, with binary entropy h and rank one on abort.
Require vanishing mean infidelity and sublinear total
infidelity-weighted log rank. This permits collective processing
after the stated measurements with free classical communication
and no initial shared entanglement.

## What the first report costs

Draw W independently from the conditional law of X at the
**same entire** E,S,R and put $`B_i=\{W_i,E_i\}`$. This is an
analytical draw. Compare the resulting law P on X,B,S,R with

```math
 Q(x,b,s,r)=N^{-1} b_s(x)\pi(b)q_s(r\mid b).
```

The sides of X pick W out of B and recover E. Also W,B,S,R
have the law of X,A,S,R. On a positive atom the likelihood
ratio is $`D\,P(X\mid E,S,R)b_S(W)/b_S(X)`$. Indeed one can
generate W,B first on the physical histories and then draw X
at the resulting E,S,R. The last two log likelihoods cancel in
expectation, so $`D_{\mathrm{KL}}(P\Vert Q)=\ln D-Y=\Delta`$.

Omit identically zero likelihoods and write

```math
\begin{aligned}
 \lambda_s&=N^{-1}\sum_x b_s(x),&
 \nu_s(x)&=\frac{b_s(x)}{N\lambda_s},\\
 z_s(a)&=\frac1{M\lambda_s}\sum_{x\in a}b_s(x),&
 \sum_s\lambda_s z_s(a)&=1 .
\end{aligned}
```

Project to B,S. Under P these have the law of A,S, under Q
the product $`\pi\lambda`$. Hence

```math
 \Delta\ge\mathrm E_\pi L(A),\qquad
 L(a)=\sum_s\lambda_s(z_s\ln z_s-z_s+1)\ge0 .
```

At every a, including those with zero mass, the inequality
$`z\ln z-z+1\ge zh+1-e^h`$ and an upper bound
$`e^h\le1+h+\beta h^2`$ give

```math
 L(a)\ge F(a)=\sum_s\lambda_s
 \left[(z_s(a)-1)h_s(a)-\beta h_s(a)^2\right].
```

We will choose $`h_s`$ by averaging over allowed cuts **before**
using the exponential. This reduces the quadratic term.

## What each cut costs

At fixed s draw a fresh edge word B from $`\pi`$, then a reply
r from $`q_s(\cdot\mid B)`$, before applying Bob's likelihood.
Write $`\mu_s(r)`$ for this reply probability and $`Q_r`$ for
the law of B given r at positive weight. Each pattern of survivor
sides selects a box of m words, one corner W of each B and an
opposite corner E. Use the [box charge](eight-signal.md#from-a-physical-reply-to-a-box)

```math
\begin{aligned}
 u&=D^{-1}\sum_{w\text{ in box}} b_s(w),&
 v&=\mathrm E_{Q_r}b_s(W),\\
 P_*&=Q_r b_s(W)/v,&
 C&=u-v+v(\ln D-H_{P_*}(W\mid E)).
\end{aligned}
```

At $`v=0`$ use $`C=u`$ without forming the posterior. The boxes
partition the test words. At fixed r the loss identifies the box,
so the conditional entropies count the original histories. Both u
and v total M when summed over boxes and s with reply weights
$`\mu_s(r)`$. Therefore

```math
 \Delta=\sum_{s,r}\frac{\mu_s(r)}M\sum_{\mathrm{boxes}} C,
 \qquad \frac u{M\lambda_s}=\nu_s(\mathrm{box}).
```

Each C is nonnegative. The [orientation proof](parity-prices.md)
assigns r zero, one or two auxiliary marks, with **one distribution
for every box of that reply**. Denote the reply with marks by t,
called a template. For words w in the box it proves
$`C\ge u\,\mathrm E_{\mathrm{marks}}c_t(w)`$. Thus

```math
 \Delta\ge\sum_s\lambda_s\mathrm E_t
                       \mathrm E_{w\sim\nu_s} c_t(w).
```

For the first bound take $`h_s(a)=\mathrm E_t h_t(a)`$ with
the same template law at s, independent of the edge a tested.
For any edge law p its linear term satisfies

```math
\begin{aligned}
 \mathrm E_p[z_s(A)h_s(A)]
   &=\mathrm E_t\mathrm E_{w\sim\nu_s} (T_p h_t)(w),\\
 (T_p h)(w)&=D\sum_{a\ni w}p(a)h(a).
\end{aligned}
```

This follows by interchanging sums. The transfer of one is
$`N P_X(w)`$ under p. Even on an absent word the transfer is
defined and vanishes.

## Which law chooses the cuts?

For parity with $`\pi\ge\gamma\tau`$, the first bound pays
$`\gamma\mathrm E_\tau L`$ by nonnegativity. In the second
bound the actual reply weights dominate $`\gamma`$ times the
reply weights obtained by drawing B from $`\tau`$. Restrict
these weights **before** substituting the prices, some of which
are signed. Keep the original $`Q_r`$, charges, choice of row
and mark distribution. Use the resulting templates from
$`\tau q_s`$ throughout both bounds on $`\Delta/\gamma`$.

For the shortfall comparison keep the original templates from
$`\pi q_s`$ throughout. Only the first bound will use the
reference law $`\rho`$, by restricting L to the common mass.
The [variance calculation](parity-variance.md) accounts for
this difference between the two laws.
