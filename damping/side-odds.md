# A prediction after hiding the current pair

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Here is a test on the **actual protocol**, valid for any
prepared law, including correlations across positions.
It can work when the orientation of every pair is
certain to Alice. Choose any fixed order. Take $`D_i`$
to mean the **loss** side on this page. Using the
survivor side throughout would just complement the bits.

Given both reports, the later pairs and the earlier loss
sides, predict the side on position i. If both answers
always have probability at least .38, the yield per flag
is below **1.320733 ebits**. More generally, let e be the
mean fraction of contexts with either probability below
.38. A leading gain is excluded for $`e\le.000748`$.
These frequencies use original probabilities including
all outcomes of a stochastic report. This differs from
the [earlier test](bias.md) on the fine probabilities,
which gives the analyst all the pairs and earlier survivors.

Use [the physical score](counted.md) in nats.
Write $`B=\ln(6)/2`$, $`C=\ln(5/2)`$, $`g=.62\ln3+.38\ln2`$.
Our estimate is

```math
22.075Y\le n[B+21C+.075g+1.42 e].
```

## Comparing the two orders of the entropy chain

Let $`F=(S,R)`$ and put $`G=I(X;E\mid F,D)`$,
$`L=I(A;D\mid F)`$. These are paid together by
$`\Delta=nC-Y`$. Indeed expand $`H(X\mid F)`$ by D,
use $`H(D\mid A,F)=H(X\mid A,S)`$ and the
[deficit identity](five-names.md#two-possible-histories-of-one-experiment).

At position i take $`Z=X_{< i}`$,
$`C_i=(F,A_{>i},D_{< i})`$. Evaluate the following at
a fixed value of $`C_i`$, averaging over $`D_i`$ if present.

```math
\begin{aligned}
 I_i &= I(A_i;Z\mid C_i),\\
 J_i &= I(E_i;Z,X_i\mid C_i,D_i),\\
 K_i &= I(D_i;Z,A_i\mid C_i),\\
 H_i &= H(X_i\mid C_i,D_i).
 \end{aligned}
```

Set $`a_i=I(A_i;D_{< i}\mid F,A_{>i})`$ already averaged.
The two orders give

```math
\begin{aligned}
 Y&\le nB+\sum_i(a_i+𝔼 I_i)-G,\\
 Y&\le\sum_i𝔼 H_i,\\
 \sum_i(a_i+𝔼 J_i)&\le G+L,\qquad
 \sum_i𝔼 K_i\le L .
 \end{aligned}
```

For the first, expand $`Y=H(X\mid F)-H(D\mid F)-G`$
forward. Adding later pairs to the conditioning for X
costs $`\sum_i I(X_i;A_{>i}\mid F,Z)`$, equal to
$`\sum_i I(A_i;Z\mid F,A_{>i})`$ by expanding the double
sum, hence to the displayed correction. Given Z and F
the earlier sides are known. Bounding the side entropy
from below by conditioning also on Z and later pairs
leaves the single-position term below. For the second
inequality expand Y backwards. The loss word and later
survivors already determine $`C_i,D_i`$.

For $`J_i`$ add later sides to the information argument
and expose them first. This costs at most
$`I(A_i;D_{>i}\mid F,A_{>i},D_{\le i})`$ since given the
current side the loss is an endpoint of the current pair.
With all sides known the later pairs are equivalent to
the later X and E together. The remaining cost is at most
$`I(E_i;X\mid F,D,E_{>i})`$. Sum these two reverse chains,
including $`a_i`$ in the first. Finally the first entropy
in $`K_i`$ is at most the one given F and earlier sides,
and its second is at least the one also given all A,
which then recovers Z. The forward chain of D pays it.

## The single-position bound

In expectation $`H(X_i\mid D_i,C_i,Z)\le B`$.
Given earlier survivors and later pairs, the likelihood
of S at each possible current site averages over fair
later orientations. At fixed current pair the earlier
hidden pairs cannot see those orientations. Averaging
Alice's reply over those pairs gives **one** kernel for
both directions on the current edge. This holds before
restricting to any of the reported outcomes.

For any probability vector p,

```math
H(p)\le 3\ln2-2\ln3+\ln(3/2)(\sum_j\sqrt{p_j})^2 .
```

At a maximum of the difference, vary two distinct
positive entries $`x< y`$ at fixed sum. With
$`t=\ln(y/x)/2`$ and w the other square roots summed,
the derivative divided by $`2\sinh t`$ is
$`t/\sinh t-\ln(3/2)(1+w/(\sqrt x+\sqrt y))`$.
This increases strictly as x moves toward equality.
No unequal interior pair can maximize. Among uniform
supports the maximum is at two and three.

At s,r normalize the current pair law multiplied by
the reply probability, before multiplying by the first
likelihood. Let v be the sum before normalization.
On one side write $`\mu`$ for its endpoint law and
$`l_x`$ for the first likelihood. Put $`z=\sum\mu_x l_x`$.
The survivor law on that side is $`p_x=\mu_x l_x/z`$
with branch probability $`vz/2`$. Zero branches can be
ignored. Cauchy gives $`z(\sum\sqrt p)^2\le\sum l_x`$
over that side. Sum both sides, then r, then s, using
$`\sum_r v=1`$ at each s and $`\sum_s l_x=1`$ at each x.
This bounds the mean square by $`5/2`$, proving B.
The argument uses the likelihood on every input.

## Using the two endpoint distributions

At fixed $`C_i`$ denote the endpoints on the two sides by
$`V_0,V_1`$. For side j put
$`\alpha=P(D_i=j\mid C_i)`$, $`O=(Z,V_{1-j})`$,
$`u_x=P(V_j=x\mid O,C_i)`$, $`m_x=𝔼 u_x`$.
The chain rule gives
$`I_i\le\sum_{j,x}𝔼 u_x\ln(u_x/m_x)`$.

Let $`w=P(D_i=j\mid Z,A_i,C_i)`$, $`t=𝔼[w\mid O,C_i]`$
and $`r_x=P(E_i=x\mid C_i,D_i=j)`$. Put
$`k=4.5`$, $`b=16.5`$, $`\rho=1-k/b=8/11`$.
Then $`kJ_i+bK_i`$ is the sum over j of the expectations of

```math
bw\ln(w/\alpha)+kw\ln(u_{V_j}/r_{V_j})+kw\ln(w/t).
```

Indeed given O and $`D_i=j`$ the observed endpoint has
weights $`u_xw(x)/t`$. The last term is nonnegative in
expectation by convexity. Combine the first two logs,
apply $`x\ln(x/y)\ge x-y`$, and average within O. This gives
a lower bound

```math
\begin{aligned}
&b\sum_j\alpha\left(1-\sum_x r_x^{1-\rho}𝔼 u_x^\rho\right) \\
&\ge 12\sum_{j,x}\alpha \\
&\qquad\cdot [m_x-(𝔼 u_x^\rho)^{1/\rho}] .
\end{aligned}
```

Use Hölder and the tangent at one for the last step.
Quantities indexed by a side use its own values of
$`\alpha,u,m,r`$. Zero weights are handled by limits.

For any random $`u\in[0,1]`$ of mean m and $`\alpha\in[.38,.62]`$
the [scalar check](power-mean.md) proves

```math
\begin{aligned}
 𝔼 u\ln(u/m)
 &-12\alpha[m-(𝔼 u^\rho)^{1/\rho}]\\
 &\le .075\,f(m,(1-\alpha)/3).
 \end{aligned}
```

Here $`f(m,c)=m\ln(m/c)-m+c`$ for $`m< c`$, zero otherwise.

At a side with d letters let $`p_x=P(V_j=x,D_i\ne j\mid C_i)`$,
so $`p_x\le m_x`$ and $`\sum p_x=y=1-\alpha`$.
For $`d\le3`$ monotonicity bounds the sum of
$`f(m_x,y/3)`$ by the full divergence of $`p_x`$ from
$`y/d`$ on that side. This is
$`y[\ln d-H(X_i\mid C_i,D_i\ne j)]`$. For $`d=4`$
use $`y/3`$ in the full divergence, adding
$`y[1/3-\ln(4/3)]`$ to that last expression.
The singleton side contributes zero. Since
$`.62[\ln4+1/3-\ln(4/3)]< g`$, both cut shapes give

```math
I_i+.075H_i\le4.5J_i+16.5K_i+.075g .
```

In an exceptional context, separating the side,
loss and survivor in the information gives
$`I_i\le K_i+J_i+H_i`$. Hence the extra cost is below
$`1.075\ln4-.075g< 1.42`$. Add the first global inequality
to .075 times the second and use the two budgets. This
pays at most $`21\Delta`$ for the information terms,
proving the result.

## Testing the floor

Take any joint law of the mixed versus LL indicators
on the [missing-edge support](five-names.md), with uniform
independent names given the types. Bob reports the H
versus L word and a noisy residue of the sum of all
surviving site numbers modulo five. Use probability .24
at the true residue and .19 at each other value, with
one root per joint output. No exact residue is recorded.

Alice uses the product of the following reply kernels,
with independent choices across positions.
On $`0j`$ with j low, Alice chooses part $`0k`$ uniformly
over the two lows k other than j. On $`1j`$ she uses $`0j`$.
On LL use $`0k`$ for either occupied k with equal probability.
Complete 01 on null inputs with a separating cut. Given
a mixed type, a reported part $`0k`$ and either color,
the two ways of placing the high site have equal total
weight. The low-low orientations are fair too.
Before the residue the coarse side is therefore fair,
even given the full type sequence. The residue changes
the odds by a factor between $`19/24`$ and $`24/19`$, leaving
both probabilities at least $`19/43`$. But on every mixed
edge the fine odds are certain. Such edges can occupy
the entire bank.

Independence matters in this example. Take two mixed
pairs and use one shared fair bit to choose the lesser
or greater eligible low whenever the high site is 0.
A later pair 02 with reported part 03 reveals the
lesser choice. An earlier reported part 04 then forces
that pair to be 14. The color report determines its
side, so the stated coarse floor can fail if one
changes the coupling of the choices.

On the very same mixed pairs, have Alice instead separate
H from L. One coarse probability then vanishes there.
The [original tests](../checks/side_trials.py)
use two orders on independent, purely mixed, correlated
and adverse inputs. The [checksums](limits.md)
also have determined sides. A general proof cannot just
assume this floor.
