# An exponential bound with public flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

The [first measurement bound](first.md) controls reliable rates.
Here we bound the total overlap carried by **all** output branches
above a chosen length. The exponent is independent of the local
dimensions. The [application to the fresh pairs](#application-to-the-fresh-pairs)
counts the actual channel uses.

## The conditional product assumption

Consider $`m`$ steps. At each step $`i`$ a public flag is drawn
according to a specified law given the preceding flags $`h_{< i}`$.
The prefix through this flag determines normalized states
$`\rho_i,\sigma_i`$ on Alice and Bob. Given the full history
$`h`$ the actual input to distillation is $`X_h=\bigotimes_i\rho_i`$.
Use $`Y_h=\bigotimes_i\sigma_i`$ as comparison. Dimensions are
finite but may vary, and the choices may depend on $`m`$.

Each comparison is PPT and $`\rho_i\preceq C\sigma_i`$ for one
finite $`C\ge1`$. Use natural logs, with
$`D(x\Vert y)=\mathop{\mathrm{Tr}}\nolimits x(\ln x-\ln y)`$ on included
support and $`+\infty`$ otherwise. At each prefix of positive
probability require

```math
𝔼[\Delta_i\mid h_{< i}]\le L,\qquad
 \Delta_i=D(\rho_i\Vert\sigma_i)-D(\rho_{i,A}\Vert\sigma_{i,A}).
```

Both divergences are finite by domination. We may also replace
$`mL`$ below by a deterministic upper bound on the sum of
history-dependent allowances, each fixed before the next flag
is drawn.

The final instrument can use the whole history and act jointly
on all the states. Its recorded branches must take PPT inputs to
subnormalized PPT outputs, with the sum of output traces at most
the input trace. This holds for a completely PPT-preserving
channel including the public flags. Selecting an unreported
term of a channel decomposition need not have this property.

On each branch let $`K`$ be the declared rank of the maximally
entangled target, $`\ell=\ln K`$, and $`F`$ its overlap on the
normalized output. Count actual probabilities of histories
and outputs, giving failures zero credit. For every real
$`r`$, $`0< s\le1/2`$ and $`\eta=s/(2+s)`$,

```math
\boxed{\displaystyle
 𝔼[F\,\mathbf1_{\ell\ge r}]
 \le 4\exp\!\left[-\eta\big(r-mL-4Cms\big)\right].}
\quad\text{(1)}
```

No uniform lower bound on nonzero probabilities or eigenvalues
is required.
At $`r=m(L+\delta)+x`$ with $`\delta>0`$ and $`x\ge0`$, take
$`s=\min\{1/2,\delta/(8C)\}`$. The bound becomes at most
$`4e^{-\eta(m\delta/2+x)}`$. In particular even a single fixed
target above the rate by $`\delta`$ has exponentially small overlap.

## Two spectral estimates

For normalized $`x\preceq c y`$ take orthonormal eigenpairs
$`(p_i,u_i)`$ of $`x`$ and $`(q_j,v_j)`$ of $`y`$. Use the
[Nussbaum–Szkoła distributions](https://arxiv.org/abs/quant-ph/0607216).
Under the first law the log likelihood ratio is

```math
Z=\ln(p_i/q_j),\qquad
 \Pr(i,j)=p_i|\langle v_j,u_i\rangle|^2 .
```

Evaluate $`Z`$ only on strictly positive mass. There both
$`p_i`$ and $`q_j`$ are positive by support inclusion. Its
mean is $`D(x\Vert y)`$. Writing $`y^+`$ for the inverse on
support, zero on the kernel, and $`\Pi_x`$ for the support
projection of $`x`$, we have

```math
𝔼 e^Z=\mathop{\mathrm{Tr}}\nolimits x y^{+} x\le c,\qquad
 𝔼 e^{-Z}=\mathop{\mathrm{Tr}}\nolimits(\Pi_x y)\le1 .
\quad\text{(2)}
```

Indeed $`\|(y^+)^{1/2}x^{1/2}\|_\infty^2\le c`$ by domination,
so $`xy^+x\preceq c x`$. The estimates persist on tracing out a
lab. Product eigenbases give independent sums of these variables
for products. The scalar laws require no quantum measurement
of two noncommuting states.

**A local test.** For any real $`a`$ there is an orthogonal
projector $`P`$ with

```math
\mathop{\mathrm{Tr}}\nolimits Py\le e^{-a},\qquad
 1-\mathop{\mathrm{Tr}}\nolimits Px\le\Pr(Z< a)\le e^{sa}𝔼 e^{-sZ}.
\quad\text{(3)}
```

Following [Li's ordered projection argument](https://arxiv.org/pdf/1208.1400#page=9),
order the positive $`p_i`$ increasingly. Put
$`Q_i=\mathbf1_{[0,p_i e^{-a}]}(y)`$ and project onto the span
of the vectors $`Q_i u_i`$. The squared distance of $`u_i`$ to
the span is at most $`\|(I-Q_i)u_i\|^2`$. Average to obtain
the probability bound and then use Markov's inequality.
Orthogonalize in this same order, skipping zero residuals.
The $`Q_i`$ have nested ranges, so each new unit vector still
belongs to its associated range. Its expectation under $`y`$
is at most $`p_i e^{-a}`$. Summing proves the trace bound.

**An arbitrary effect.** For $`0\preceq G\preceq I`$ write
$`f=\mathop{\mathrm{Tr}}\nolimits Gx`$ and $`b=\mathop{\mathrm{Tr}}\nolimits Gy`$. For
$`0< s<1`$ we have

```math
f^{1+s}\le (𝔼 e^{sZ}) b^s .
\quad\text{(4)}
```

Expand in the two eigenbases. Terms with $`q_j=0`$ vanish by
support. Cauchy–Schwarz gives

```math
\begin{aligned}
 f&=\sum_{ij}p_i\langle u_i,v_j\rangle\langle v_j,G u_i\rangle,\\
 f^2&\le(𝔼 e^{sZ})
 \sum_{ij}p_i^{1-s} q_j^s|\langle v_j,G u_i\rangle|^2 .
\end{aligned}
```

By scalar Hölder the sum is at most
$`(\mathop{\mathrm{Tr}}\nolimits xG^2)^{1-s}(\mathop{\mathrm{Tr}}\nolimits yG^2)^s\le f^{1-s}b^s`$.
Divide if $`f>0`$.

## Combine the tests on each history

Fix $`h`$ and abbreviate $`X=X_h`$, $`Y=Y_h`$. Pull back the target
projectors for branches with $`\ell\ge r`$ through the instrument
and sum. The resulting effect $`M`$ has expectation under $`X`$
equal to the desired conditional overlap mass. For every
positive PPT input $`T`$,

```math
\mathop{\mathrm{Tr}}\nolimits MT\le e^{-r}\mathop{\mathrm{Tr}}\nolimits T.
\quad\text{(5)}
```

Indeed the partial transpose of each target projector is a
swap divided by $`K`$ on the target subspace, up to local
isometries. Its overlap on a PPT output is at most that
branch's trace divided by $`K`$. The total trace bound for
the instrument avoids a factor counting possible lengths.

Let $`Z_J,Z_A`$ have the scalar laws of $`(X,Y)`$ and $`(X_A,Y_A)`$.
Put $`A=𝔼 e^{sZ_J}`$ and $`B=𝔼 e^{-sZ_A}`$.
Apply (3) to Alice's marginal at threshold $`a`$ and set
$`H=P\otimes I_B`$. Then $`HYH`$ remains PPT by locality.
For $`G=HMH`$ we get

```math
\begin{aligned}
 \epsilon&=1-\mathop{\mathrm{Tr}}\nolimits HX\le e^{sa}B,\\
 b&=\mathop{\mathrm{Tr}}\nolimits GY=\mathop{\mathrm{Tr}}\nolimits M HYH\le e^{-r-a},\\
 f&=\mathop{\mathrm{Tr}}\nolimits GX\le (A e^{-s(r+a)})^{1/(1+s)} .
 \end{aligned}
```

The last two bounds use (5) and (4). In Hilbert–Schmidt norm
split $`\sqrt M\sqrt X=\sqrt M H\sqrt X+\sqrt M(I-H)\sqrt X`$.
The triangle inequality gives
$`\sqrt{\mathop{\mathrm{Tr}}\nolimits MX}\le\sqrt f+\sqrt\epsilon`$.
Choose

```math
z=\frac{\ln A+\ln B-sr}{2+s},\qquad a=\frac{z-\ln B}s .
```

Both $`f`$ and $`\epsilon`$ are at most $`e^z`$, so
$`\mathop{\mathrm{Tr}}\nolimits MX\le4e^z`$. This local test can depend on
the full history and on the length threshold. The laboratories
need never perform it.

## Average over the flags

Given the prefix through flag $`i`$, sample independent scalar
variables for the joint and marginal laws of that step.
Let $`W_i=Z_{J,i}-Z_{A,i}`$ and
$`T_i=𝔼[e^{sW_i}\mid h_{\le i}]`$. Independence here
is a choice for the auxiliary variables. The conditional
product assumption gives $`AB=\prod_i T_i`$. By (2) the two
moments at $`+1,-1`$ of $`W_i`$ are each at most $`C`$, even
after averaging over the next flag. Its conditional mean
given the preceding flags is at most $`L`$.

For real $`w`$ and $`0< s\le1/2`$,

```math
e^{sw}\le 1+sw+\tfrac12s^2 w^2 e^{|w|/2}
 \le 1+sw+2s^2 e^{|w|}.
```

The last step uses $`\sup_{u\ge0}u^2e^{-u/2}=16/e^2<4`$.
Thus

```math
𝔼[T_i\mid h_{< i}]
 \le 1+sL+4Cs^2\le e^{sL+4Cs^2}.
```

Iteration gives $`𝔼_h[AB]\le e^{m(sL+4Cs^2)}`$.
For varying allowances divide each $`T_i`$ by its predictable
upper bound on the conditional mean before iterating.
Concavity of the power $`1/(2+s)`$ now gives (1) by averaging
$`4e^z`$. We used no independence between the public flags.

## Variable lengths

For $`r_0=m(L+\delta)`$ and the earlier choice of $`s`$, integrate
(1) to get

```math
𝔼[F(\ell/m)\mathbf1_{\ell\ge r_0}]
 \le4e^{-\eta m\delta/2}\left(L+\delta+\frac1{m\eta}\right).
```

For the whole distribution use the trivial bound one up to excess
$`4Cms`$, then integrate (1). Taking $`s=1/(2\sqrt{Cm})`$ gives

```math
𝔼[F(\ell-mL)_+]\le4Cms+4/\eta=18\sqrt{Cm}+4 .
```

Thus $`𝔼[F\ell]/(m\,𝔼 F)\le L+o(1)`$ whenever
the total overlap stays bounded away from zero. For root
fidelity Cauchy–Schwarz bounds the tail mass by the square
root of (1).

If the number of inputs is an almost surely finite stopping
time $`N`$ based on the public flags, the same exponential
estimate holds for overlap on $`N\ge m`$ and
$`\ell\ge N(L+\delta)+x`$, under the same conditional product
assumption on stopped histories. Indeed

```math
R_n=\left(\prod_{i\le n}T_i\right)e^{-n(sL+4Cs^2)}
```

is a nonnegative supermartingale starting at one. Stop at
$`N\wedge k`$ and use Fatou to obtain $`𝔼 R_N\le1`$.
For each history with $`N\ge m`$ the conditional bound at this
threshold is at most
$`4R_N^{1/(2+s)}e^{-\eta(N\delta/2+x)}`$. By concavity its
average on the event, including its probability, is at most
$`4e^{-\eta(m\delta/2+x)}`$.

Conditional fidelity on rare successes alone can give a very
different answer. A public flag supplying a Bell pair with
probability $`p\in(0,1)`$ and a product state otherwise has
$`L=p\ln 2`$, using the equal Schmidt mixture for the Bell
comparison. One can have a perfect rate $`\ln 2`$ conditioned
on all flags giving Bell pairs, an event of probability $`p^m`$.
Unweighted declarations also allow arbitrary padding on poor
outputs. All these bounds count actual overlap.

## Application to the fresh pairs

For the [projective measurement](first.md), set

```math
C=\frac{64}{9},\qquad L=\ln C-\frac{725}{75264}.
```

Measure each fresh pair before collective processing. Choices may
use the counts, earlier public projection labels and independent
coins. Record the actual public outcomes. On a binary split the two
normalized projected comparisons dominate the true states
divided by $`C`$. The mean of the differences $`\Delta_i`$ is
bounded by the calculation in (3)–(7) of that proof. For
the class of rank $`j\le5`$ replace its comparison by dephasing
Bob's projected state in a basis there. The phase average
dominates the true state divided by $`j`$, so the joint
divergence alone is at most $`\ln j`$. This class is one
whole original outcome.

The complement can be refined with the actual projectors
on both states. Their refined probabilities agree because
the original receiver marginals are uniform. By data processing the joint divergence including the flag
cannot increase. For the
marginal, forgetting the refinement gives back the unrefined
Alice states, so the refined mean marginal divergence can
only increase. This proves the required mean bound even when
later choices use refined flags. Any further local output
maps with these same labels may be deferred. The same
reasoning applies to the [unsharp bounds](first.md#unsharp-outcomes)
when the corresponding mean deduction holds at each prefix.
The first-measurement choices can vary with the bank size.

For $`n`$ independent eight-use blocks at fixed survival
$`0< v<1`$, condition initially on all counts. Write $`n_k`$
for the number of blocks with $`k`$ survivors. Use
$`m=\lfloor n_1/2\rfloor`$ pairs. The unused one-survivor
block, if present, and the two- and three-survivor blocks
cost in total at most

```math
b_0=\ln8+n_2\ln28+n_3\ln56 .
```

Indeed pinching their receiver spaces gives a product of
separable references dominating their joint state divided
by $`e^{b_0}`$. Zero-count blocks are separable. Pull the
final test back to the paired inputs with these extra
states supplied. On positive PPT inputs to the pairs,
domination and (5) on the full bank give (5) with $`r`$
replaced by $`r-b_0`$. Thus the upper rate per physical
call in ebits is

```math
\frac{3v(1-v)^2 L/2+3v^2(1-v)\ln28+v^3\ln56}{8\ln2}.
\quad\text{(6)}
```

Indeed the counts have [binomial probabilities](sector.md#the-original-histories-and-the-upper-test)
and each frequency has exponentially small tails outside
any fixed tolerance by the bounded-variable Chernoff bound.
For a fixed positive excess choose that tolerance small enough
to preserve half the gap above $`(mL+b_0)/(8n\ln2)`$.
On the remaining histories $`m`$ is linear in $`n`$, and (1)
with shifted threshold gives exponential decay. To bound
the mean overlap-weighted length as well, integrate this
estimate up to $`8n`$ bits. Above that point, pinching all
original Bob registers gives the bound $`2^{8n-t}`$ at $`t`$
bits by the swap test, adding at most $`1/\ln2`$ bits.

Take the bank limit before taking $`v`$ small. The resulting
coefficient $`3L/(16\ln2)`$ is below $`0.528034`$. We claim no
common exponent as $`v`$ tends to zero. The
[mean argument with intervening processing](first.md#choices-using-earlier-pairs)
has different hypotheses. General quantum feedback can destroy
the conditional product structure.

## Why a local substitution can fail

A tempting shortcut is to set
$`T=\rho_A^{1/2}\sigma_A^{-1/2}\otimes I`$ for invertible
$`\sigma_A`$. The comparison $`T\sigma T^*`$ then has the desired
Alice marginal. Its divergence from the true input can still
exceed $`D(\rho\Vert\sigma)-D(\rho_A\Vert\sigma_A)`$.

Run `python3 -B checks/strong.py`. The [matrix check](../checks/strong.py)
uses a separable mixture of three nonorthogonal complex product
directions with a small maximally mixed component. It finds
$`D(\rho\Vert T\sigma T^*)\approx0.26394307`$, against a
subtracted divergence of $`0.13661743`$. It then adds a singular
pair, verifies the scalar moments, tests the ordered projection
and pulls a Bell test through a coherent local phase coupling
the two systems. At threshold $`a=0.25`$ it gives
$`f\approx0.11165793`$ and $`b\approx0.07212450`$, below the
PPT limit $`0.11786278`$. The diagnostic omits eigenvalues at
most $`10^{-13}`$ in the scalar laws. Product moment tolerance
is $`10^{-6}`$ and the effect inequality uses $`10^{-10}`$.
The analytic proof uses no numerical cutoff.
