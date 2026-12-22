# Arbitrary reports on the original flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Here is a converse that does **not** ask what Alice decodes.
Before an informative preparation, even an unrestricted stochastic
diagonal message from Bob on the whole bank, followed by arbitrary
joint crossing cuts, misses three rails. The bound also tolerates
some genuinely correlated pair laws. It is the distribution of pairs
that matters in this test. A tiny entropy cost for the survivor
distribution alone would not suffice.

Use nats. Set $`C=\ln(5/2)`$ and
$`\Delta=n C-H(X|E, S, R)`$ for n flags in the [actual order](coding.md#input-order-and-score).
The physical target needs $`\Delta/n<0.000780492`$. The following
bounds hold for every n.

* With independent uniform pairs, $`\Delta/n\ge0.000861951297636`$.
  The conclusion still holds with the right side multiplied by
  $`g/n`$ if g of the flags have this law and are independent of the
  rest, even when the kernels use the entire bank. Thus a block
  of 91 percent fresh flags suffices for this exclusion.
* With independent pairs of possibly different distributions,
  **every pair having probability at least 0.096** on its axis
  suffices for $`\Delta/n>0.000781`$. No assumption of uniform
  endpoints is needed.
* With any prior, including correlated pairs, put
  $`\eta=\ln4-H(A|X)/n`$. Then
  $`\Delta/n\ge0.0008214-146\eta`$.
  In particular $`\eta\le 2.8\cdot10^{-7}`$ suffices.
  A second version below allows nonuniform marginal laws and
  charges only the dependence that is lost on orienting the pairs.

[Check the constants and dependence examples](../checks/fresh.py) · [Test the prefix calculation](../checks/bank_cases.py) · [Reproduction guide](../checks/README.md#how-much-to-decode)

## Chain rule on a random prefix

In [the five losses](rates.md#the-actual-transcript) keep
$`D_X=D(P_X\Vert\mathrm{Unif})`$, $`a=I(A;S)`$, $`b=I(X;R|S)`$
and $`c=I(A;T|S, R)`$, where T is the actual survivor side word.
Each is nonnegative. Consider the axes in any order, with J
the earlier axes and K the later ones at i. Define

```math
\begin{aligned}
q&=P(X_i\mid S,X_J),\\
 P&=P(X_i,A_i\mid S,X_J,A_K).
\end{aligned}
```

The symbols denote random posterior laws. Put
$`D_j(w)=\ln j-H(w)`$ on j letters. The sum of the ith chain
terms of b and c plus the mean of $`D_5(q)`$ equals

```math
\begin{aligned}
&\ln5-H(X_i|S,R,X_J)\\
&\quad+H(T_i|S,R,T_J)-H(T_i|A,S,R,T_J).
\end{aligned}
```

Condition the positive entropy further on $`X_J`$. Given R this
already determines $`T_J`$, and given A, R the two prefixes
determine each other. The expression is at least

```math
\begin{aligned}
&\ln5-H(X_i|S,R,X_J,T_i)\\
&\quad-H(T_i|A,S,R,X_J).
\end{aligned}
```

The first subtracted entropy is at most the expected log size
of the survivor side. The second is the mean orientation entropy
given the observed pair in P. Indeed at fixed A, S the cuts
do not further change the orientation law. At fixed $`X_J, A_i,A_K`$
the remaining orientations before S are independent fair coins,
so $`A_J`$ can be dropped in this last posterior. This holds
even on a correlated prior.

For a directed-pair law P write

```math
\begin{aligned}
G(P)&=\sum_{e=\{j,l\}} P_A(e)
      \min_{d\in\{1,2,3,4\}}\\
 &\qquad D_{\mathrm{Ber}}\big(P(X_i=j|A_i=e)\Vert d/5\big).
\end{aligned}
```

Omit zero masses. This grants the best size separately for
each edge. Subtracting the two quantities from $`\ln5`$ gives
at least $`𝔼 G(P)`$ by the definition of binary divergence.

Assign each axis an independent priority uniform on $`[0,1/r_i]`$,
where $`0< r_i\le1`$. Keep chain terms only for priorities $`z\le1`$.
At priority z on axis i, each other axis j is in J independently
with probability $`r_j z`$. Thus

```math
\begin{aligned}
&b+c\\
 &\quad\ge\sum_i\int_0^1 r_i\,𝔼[G(P)-D_5(q)]\,dz .
\end{aligned} \quad\text{(1)}
```

The discarded terms were nonnegative *before* the estimate.
The proof never sums one cost conditioned on every other
orientation as if these were disjoint contributions.

## Paying for the revealed endpoints

For now allow every axis its own strictly positive pair
reference $`g_i`$, with induced endpoint law $`p_i`$. The reference
across axes is their product. We will take either all references
uniform or the actual individual marginals. At parameter z
independently show the pair on axis j with probability $`1-z`$,
the endpoint with probability $`r_j z`$, and nothing otherwise.
These observations occur only in the proof. Let F be the expected
divergence of the shown letters given S and the selected types
from the independent references of the indicated types. Include
the types in every conditioning.

At zero F is $`a+D(P_A\Vert\prod g_i)`$. At one, the chain rule
in priority order gives the integral of $`r_i D(q\Vert p_i)`$
summed over axes. Couple the shown endpoints at i's derivative
to exactly J in (1). Give the coarser observation the indicated
random fraction of $`A_K`$. Let v and h be the posteriors of
$`X_i`$ and $`A_i`$ given this coarser observation and S. They are
conditional averages of the marginals of P. Differentiating
the finite multilinear average over types one axis at a time gives

```math
\begin{aligned}
&F(0)-F(1)\\
 &\quad=\sum_i\int_0^1𝔼[D(h\Vert g_i)-r_iD(v\Vert p_i)]\,dz .
\end{aligned}
```

Indeed the divergence increment of one shown letter is its
conditional divergence from its reference.

Write $`d_i=0`$ for uniform references and $`d_i=D_5(p_i)`$
for the marginal reference choice. In expectation
$`D_5(q)=D(q\Vert p_i)+d_i`$. Combining with (1) gives

```math
\begin{aligned}
\Delta&\ge\sum_i (1-r_i)d_i-n\xi\\
 &\quad+\sum_i\int_0^1𝔼\big[r_i G(P)\\
 &\qquad+D(h\Vert g_i)-r_iD(v\Vert p_i)\big]\,dz .
\end{aligned} \quad\text{(2)}
```

Here $`n\xi=D(P_A\Vert\prod g_i)-D(P_X\Vert\prod p_i)`$.
For uniform references $`\xi=\eta`$. For the marginal choice
$`n\xi=\mathop{\mathrm{TC}}\nolimits (A)-\mathop{\mathrm{TC}}\nolimits (X)`$, with total
correlation the sum of the individual entropies minus the joint
entropy. Both are nonnegative.

Let $`M_i`$ draw a pair containing the endpoint from the reference
conditional law. With $`w=P_{X_i}`$ in the fine posterior, form
$`Q=w M_i`$ as a joint law, meaning the mass of x times the
reference transition from x. Put $`e_i=D(P\Vert Q)`$.
Two useful facts are

```math
\begin{aligned}
\sum_i\int_0^1 r_i\,𝔼 e_i\,dz&\le n\xi,\\
 𝔼 D(h\Vert M_i v)&\le𝔼 e_i.
\end{aligned} \quad\text{(3)}
```

In $`M_i v`$ we mean the induced pair marginal. At fixed
$`X_i,X_J, A_K`$, the remaining orientations on K are fair,
independent of $`A_i`$. Neither they nor S changes this conditional
law of $`A_i`$. Thus the expectation in the first inequality uses
$`P(A_i|X, A_K)`$. Summing over the **full** priority order gives
exactly $`n\xi`$ by the reverse chain rule. The prefix uses at
most this. The second follows by conditional averaging and
dropping $`X_i`$ from the two laws.

The second error can also be integrated **without** the priority
weights $`r_i`$. In the derivative observation write L for the
other indices with pairs shown. By keeping $`X_i`$, then conditioning
on the full X, the expectation of $`D(h\Vert M_i v)`$ is at most
the mean divergence of $`P(A_i|X, A_L)`$ from the reference transition
at $`X_i`$. S drops out given X. At z the set L includes each
other coordinate independently with probability $`1-z`$, whatever
the endpoint priorities. Integrating this last charge over z
and summing i gives exactly $`n\xi`$. This is the conditional
chain rule with a new uniform order, using L as its preceding
indices. Hence

```math
\begin{aligned}
&\sum_i\int_0^1 𝔼 e'_i\,dz\le n\xi,\\
 &e'_i=D(h\Vert M_i v).
\end{aligned}
```

These arguments are needed even if every short marginal happens
to be uniform.

## A five-site comparison

Write $`M v`$ for the ten masses $`(v_j+v_l)/4`$ on $`j< l`$, and
$`G_0(w)`$ for G applied to a w endpoint and a uniform companion.
Use

```math
\begin{aligned}
\rho&=0.29172,\quad\kappa=0.22,\\
\gamma&=0.0029547213 .
\end{aligned}
```

For a convex nonnegative B the following hold on the whole simplex.

```math
\begin{aligned}
G_0(w)&\ge\gamma+B(w),\\
 D_5(w)&\le D_{10}(Mw)/\rho+B(w),\\
 \kappa D_5(w)&\le D_{10}(Mw).
\end{aligned} \quad\text{(4)}
```

We give the argument, with a [finite certificate](../checks/cut_masks.py).
For $`f=D_5-D_{10}M/\rho`$,
the maximum at fixed minimum p occurs with k equal minima and
the other entries equal. In a two-entry perturbation $`a\pm t`$
above p, the derivative divided by $`\ln((a+t)/(a-t))`$ is

```math
1-\frac1{4\rho}\sum_z
 \frac{\mathop{\mathrm{atanh}}\nolimits (t/(a+z))}{\mathop{\mathrm{atanh}}\nolimits (t/a)}
```

with z the other three entries. The ratios decrease with t
by the power series, strictly if $`z>0`$. If all three vanish
the displayed value is negative. No uneven interior maximum
is possible. On the k-minimum law write $`f_k(p)`$ for the value
and $`u=p(5-k)/(1-kp)`$. The derivative in p is

```math
\begin{aligned}
&\frac{k}{4\rho}\big[(4\rho-k+1)\ln u\\
 &\qquad-(5-2k)\ln((1+u)/2)\big] .
\end{aligned}
```

The second derivative has the sign of
$`(4\rho-k+1)+(4\rho-4+k)u`$, negative at one.
The first derivative ends at zero. Maxima on intervals are
therefore at endpoints. For $`k\ge2`$ the zero endpoint is
negative. For $`k=1`$ the positive part vanishes by $`p=0.06`$
and is convex nonincreasing. Take $`B(w)=\max(0,f_1(\min w))`$.
Repeating the maximum argument with $`\kappa`$ in place of
$`\rho`$ gives the last inequality in (4), since now every
zero endpoint is negative.

For the first inequality, sort w and choose the smaller site's
size numerator 1 or 2 on each edge. The minimizing choice is
monotone in the endpoint ratio. There are 42 patterns. At
fixed fractions $`q_{jl}`$ and positive trial ray z the slope
at site j is

```math
c_j=\frac14\ln\prod_{l\ne j}
          \frac{z_j}{q_{jl}(z_j+z_l)} .
```

The fixed-pattern cost is at least $`\sum_j w_j c_j`$ by the
remaining Bernoulli divergences. An integer ray for each pattern
suffices for the constant bound. On $`0\le\min w\le0.06`$ use
a subdivision and compare the affine lower bound at the
smallest weight with $`\gamma+f_1`$ at both ends of each cell.
Convexity covers the interior. The check accepts 140 cells,
with rational log intervals. [Testing all 1,024 patterns](../checks/all_masks.py)
also works without monotone pruning. Zero endpoints follow by
continuity. This verification uses no floating acceptance test.

On independent uniform inputs, $`e_i=\xi=0`$, $`h=Mv`$ and
$`G(P)=G_0(w)`$. Set $`r_i=\rho`$. The two B terms cancel in
expectation by conditional Jensen. This proves the first
constant. For a subset independent of the remaining arbitrary
block put its indices first. Keep all remaining pairs in the
fine posterior in (1) and omit them in the coarser observation.
Interpolate just the subset, using $`I(A;S)\ge I(A_\mathrm{subset};S)`$.
Its uniform companion laws are unchanged. The resulting
penalty is the same per retained axis.

## Paying for correlation linearly

Use the following elementary comparison. For probability laws
P, Q and an auxiliary probability law L, with $`Q/L\le b`$ and
$`P\ll Q`$, fix $`\lambda>1`$. The variational inequality gives

```math
\begin{aligned}
&𝔼_P \ln(Q/L)+\lambda D(P\Vert Q)\\
 &\quad\ge -\lambda\ln 𝔼_Q (Q/L)^{-1/\lambda}\\
 &\quad\ge k(\lambda,b)D(Q\Vert L),
\end{aligned}
```

where

```math
\begin{aligned}
&k(\lambda,b)=
 \frac{\lambda(b-b^{1-1/\lambda})-(b-1)}{b\ln b-b+1},\\
 &b>1 .
\end{aligned}
```

For the second step use $`-\ln z\ge1-z`$. Average the numerator
function of the ratio $`x=Q/L`$ against L, with continuous value
at zero. Its second derivative divided by that of the denominator
function is $`(1-1/\lambda)x^{-1/\lambda}`$, decreasing. Both
functions and their first derivatives vanish at one, so two
weighted integrations give the lower ratio at b throughout
$`[0,b]`$. Null cells are harmless by continuity.

For $`G(P)`$ choose a minimizing mask for P. Use the reference Q
of (3) and let L use its pair marginal and the chosen orientation
fractions. Then $`Q/L\le5`$ and $`G(P)\ge𝔼_P\ln(Q/L)`$
by dropping a conditional divergence. For the coarser
$`D(h\Vert g_i)`$ apply the same comparison with Q replaced by
$`M_i v`$ and L by $`g_i`$. With uniform references $`Q/L\le5/2`$
in this second application. Thus

```math
\begin{aligned}
 G(P)+80e_i &\ge 0.98\,G_0(w),\\
 D(h\Vert g_i)+65e'_i&\ge0.979\,D_{10}(Mv).
 \end{aligned}
```

Set $`r_i=0.2837`$. The checked inequality

```math
0.979/r_i \ge 0.98/\rho+(1-0.98)/\kappa
```

allows (4) to cancel the B terms again. Equation (2) now
gives $`0.98r_i\gamma-(1+80+65)\eta`$ per flag as a lower
bound on the loss. This exceeds the stated linear estimate.

## Nonuniform marginals

Take the marginal references and assume $`g_i\ge a/10`$ on
every edge with $`0< a\le1`$. Put $`\beta_i=5\max p_i`$.
For an endpoint posterior v let $`\mu_v=\sum_x v_x/(5p_i(x))`$
and $`v'_x=v_x/(5p_i(x)\mu_v)`$. The posterior pair density
relative to $`g_i`$ equals the mean of $`v_x/p_i(x)`$ on its two
sites, and the conditional orientation uses their ratio.
Consequently

```math
\begin{aligned}
 G(w M_i)&\ge a\mu_w G_0(w'),\\
 D(M_i v\Vert g_i)&\ge a\mu_v D_{10}(Mv'),\\
 D(v\Vert p_i)&\le\beta_i\mu_v D_5(v').
 \end{aligned}
```

For the entropy comparisons use the infimum over $`c>0`$ of
the mean of $`x\ln(x/c)-x+c`$ on the corresponding densities.
The integrand is nonnegative and its mean is minimized at
the density mean. This proves the comparisons by replacing
the reference weights with uniform weights. Also
$`𝔼\mu_w=1`$ and $`\mu_v B(v')`$ is convex by its
perspective form.

Write $`l,j`$ for the retained orientation and pair factors.
Use $`l=j=1`$ for independent pairs with no perturbation cost.
With correlations and $`a\ge0.99`$, use $`l=0.98`$, $`j=0.979`$,
since $`Q/L\le 5/(2a)`$ in the second comparison. Use

```math
r_i=\frac{aj}{al/\rho+(\beta_i-al)/\kappa}.
```

As before, (4) cancels the B terms in (2). The remaining loss
is bounded below by

```math
\sum_i [r_i al\gamma+(1-r_i)D_5(p_i)]-nK\xi ,
```

where K is one for the independent calculation and
$`1+80+65`$ otherwise. In the latter case
$`\xi`$ measures the difference of total correlations.
In particular $`a=0.99`$ and $`\xi\le1.25\cdot10^{-7}`$ suffice
for a strict exclusion.

To check the constants, write $`x=\beta_i-1`$. The residual
edge mixture gives $`0\le x\le1.5(1-a)`$. At $`a\ge0.96`$,
group the most probable site against the rest. The binary
divergence from $`1/5`$ has second derivative in x at least
$`1/(4\cdot1.06)`$ throughout. Hence $`D_5(p_i)\ge x^2/8.48`$.
With $`r_0`$ the formula at $`\beta_i=1`$, use
$`r_i\ge r_0(1-x r_0/(aj\kappa))`$ and $`r_i\le r_0`$.
Minimize this resulting quadratic. The [rational checks](../checks/fresh.py)
use $`a=0.96`$ in the independent comparison and $`a=0.99`$ with
the indicated correlation cost. This bound uses individual
edge floors and the dependence loss. It does not assume
conditional floors given other pairs.

As a hostile case use uniform pairs conditioned on an even
number of edges from a fixed five-cycle. This eliminates half
the word space. At any survivor, two of the four possible
companions give a cycle edge. Thus $`X`$ is exactly uniform
jointly and $`\eta=(\ln2)/n`$. The linear test applies from
2.5 million flags. Given the survivors and all other pairs,
every single coordinate would instead appear to lose a bit.
Summing those losses overcounts by a factor of n. The
[finite control](../checks/fresh.py) checks all three-coordinate words.
The [hidden translation construction](hiding.md) controls
the law of X, without supplying the companion entropy required
here.
