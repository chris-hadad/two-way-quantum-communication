# A single joint receiver message cannot win

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

Start with [the paired experiment](pool.md). On a pair of the $`(8,3,1)`$ successes, allow Alice any initial
joint filter and report. Bob makes **one** diagonal instrument on
the whole survivor pair and reports its outcome. His weights may
be nonuniform, overlap arbitrarily, and depend on Alice's report.
Alice may respond with another joint filter. Credit the positive
part of the reverse coherent information $`S(A)-S(AB)`$ on
every final transcript,
including the option to discard. The mean yield in nats satisfies

```math
             Y\le \ln(64/9)-0.009 < \frac{16}{9}\ln 3 . \quad\text{(1)}
```

This bound permits arbitrary quantum operations by Alice.
On each refined outcome Bob's measurement effect is diagonal
in the original survivor basis. If some outcomes are discarded
immediately, the complement of the other effects is itself
diagonal and can be used as the failure outcome.
Later classical responses do not give Bob another filter.
The [partition continuation](continuation.md) proves something
different about unrestricted distillation after a projective
announcement. Neither proof covers all rounds of LOCC.

We use natural logarithms throughout this proof. The important
scale is a loss of only $`\ln(64/9)-(16/9)\ln3=0.00856999\ldots`$
nats. The [checker](../checks/soft.py) encloses every numerical comparison.
Here $`H`$ is Shannon entropy, $`I`$ is mutual information and $`D`$
is relative entropy. The bound tracks how public messages change
the distribution and which information is lost at the end.

## The classical experiment giving an upper bound

Work after any one initial Alice outcome, with prior $`\alpha`$
on occupied grids $`S`$, each a pair of triples. The cell $`X`$
is uniform on $`S`$, with nine choices. Write $`E=S\setminus X`$
for the pair of losses, $`M`$ for Bob's outcome and $`J`$ for
Alice's response. Thus $`M`$ depends only on $`X`$ and $`J`$ depends
only on $`S,M`$. We may analyze

```math
        \max\{H(S)-H(E),0\}
```

on each leaf, with conditional entropies for its posterior.
For diagonal filters this is exact. For general Alice operations
refine to Kraus paths, using convexity of negative conditional
entropy and its positive part on mixed paths. The input to
Bob's step at fixed $`S`$ has an Alice vector of squared norm
$`\alpha(S)`$ after normalizing. The response weights are the
squared norm ratios on these same vectors. Bob's output vectors
are orthogonal by the diagonal effect and can be restored
isometrically. At a pure path including the loss register the
reverse information is $`S(B|E)`$. Averaging joint site signs
on $`B,E`$ dephases different $`S`$ and can only increase this
conditional entropy by concavity and local unitary invariance.
The resulting $`BE`$ state has orthogonal pure blocks by $`S`$
and a diagonal loss marginal. This proves the claimed bound.
No signs or losses need be accessed in the protocol.

Let $`p`$ be the law of $`X`$ before Bob's message, $`U`$ uniform
on the 64 cells and $`\delta=D(p\Vert U)`$. Then
$`I(S;X)=\ln(64/9)-\delta`$. At a leaf the signed score is
$`I(S;X)-I(E;X)`$ under its conditional law, since $`S`$ and $`E`$
specify one another given $`X`$. Call the leaf retained if this
is positive. Define a proof variable $`Z`$ to be $`E`$ on retained
leaves and $`S`$ on the rest. For each $`m`$ put

```math
 \begin{aligned}
 \mu_m&=P_{S|m},\quad q_m=P_{X|m},\quad d_m=D(\mu_m\Vert\alpha),\\
 L_m&=\mathrm{𝔼}_{J,Z|m}D(P_{X|m,J,Z}\Vert q_m).
 \end{aligned}
```

By the chain rule the mean clipped classical score equals

```math
                \ln(64/9)-\delta-\mathrm{𝔼}_m(d_m+L_m). \quad\text{(2)}
```

Indeed Bob's message consumes $`I(S;M)`$, Alice's consumes
$`I(X;J|M)`$, and each leaf costs $`I(X;Z)`$ at that leaf.
On discarded leaves the whole remaining mutual information is
charged. Clipping a negative hash does not evade (2).

Assume $`\delta< 0.009`$, or (1) follows already. Choose the axis
whose marginal divergence from the uniform law on eight sites
is smaller, at most $`\delta/2`$ by subadditivity. On this axis
write $`a_i=\Pr_\alpha(i\in S)`$, suppressing the projection of
sets to the chosen axis. The marginal survivor law is $`a_i/3`$.
By testing one cell, one rail or two rails with binary relative
entropy, respectively,

```math
 \max_x p(x)< 0.035,\qquad 0.28< a_i< 0.48,\qquad
                       a_i+a_j< 0.88\quad(i\ne j). \quad\text{(3)}
```

Fix a positive-probability message $`m`$ and suppress $`m`$.
Set $`u_i=\Pr_\mu(i\in S)`$, $`r_i=\Pr_q(X_1=i)`$ on the chosen
axis. Relabel that axis first. On each original history let
$`z_S=\mu(S)/\alpha(S)`$ and $`f(z)=z\ln z-z+1`$.
Then $`d=\mathrm{𝔼}_\alpha f(z_S)`$.
By the support of $`X`$ given $`Z,J`$ the divergence in $`L`$ is at
least minus the log of the $`q`$-mass allowed by this support.
On a retained leaf this is at least
$`\sum_{i\in E_1}r_i`$ because the two lost positions are forbidden.
On a discarded leaf it is at least

```math
              [-\ln(0.315 z_S)]_+ . \quad\text{(4)}
```

In fact $`q(S)=\sum_{x\in S}p(x)\Pr(m|x)/\Pr(m) \le9\max_x p(x)\,z_S`$ by the original conditional uniformity.
The inequality is for cells in the full grid. It is essential
that the same Bob response law works on every grid.

We will prove for each $`m`$, with $`\lambda=0.03`$ and
$`\ell_i=\lambda/a_i`$, that

```math
             \delta+d+L+\sum_i r_i\ell_i\ \ge\ 0.089. \quad\text{(5)}
```

The last term averages to $`8\lambda/3=0.08`$, so this gives
exactly (1). The next two cases use different information from
the same observer. All charges are mathematical upper bounds
on the yield, not extra classical transmission costs.

## Three sites of substantial posterior weight

Suppose three sites have $`r_i\ge1/8`$. Choose any three as $`A`$.
For a grid put $`k=|S_1\cap A|`$ and $`h=\sum_{i\in S_1\cap A}\ell_i`$.
By (3),

```math
             l=1/16\le\ell_i\le u=3/28,\quad
             \mathrm{𝔼}_\alpha h=3\lambda=0.09.
```

On a retained history the sum of the site charge $`\ell_{X_1}`$
and the loss in $`L`$ is bounded below in the support estimate by

```math
 T=\begin{cases}
      l & k=0,\\
      h+(k-1)(1/8-u) & k\ge1 .
    \end{cases}
```

If the survivor lies in $`A`$, each of the other $`k-1`$ sites
contributes at least $`1/8`$ instead of its $`\ell_i`$. If it
lies outside, all $`k`$ contribute at least $`1/8`$ and its own
charge is nonnegative. At $`t=0.089`$ we have

```math
                    \exp(t-T)\le 1+0.09-h . \quad\text{(6)}
```

For $`k=0`$ this is immediate. For $`k=1,2,3`$ the left side is
convex in $`h`$, so checking $`kl,ku`$ suffices.

Now $`f(z)+z(T-t)\ge1-\exp(t-T)`$ by minimization in $`z`$.
On a discarded history (4) gives the replacement inequality

```math
         f(z)+z(l-\ln(0.315 z)-t)
             =1+z(l-1-\ln(0.315)-t)\ge1 .
```

At $`z=0`$ use the limiting value one. These bounds can be
averaged over the histories given $`S,m`$ with $`f(z)`$ included
once, then integrated under $`\alpha`$. In both cases the lower
bound is at least $`h-0.09`$ by (6). Its mean is zero.
This proves (5) without using the positive term $`\delta`$.

## Fewer than three such sites

Order the sites by decreasing $`r_i`$. Let $`A`$ now consist of
the first two, $`b=1-r_1-r_2`$, $`w=\sqrt{d/2}`$ and
$`\theta=\min(b,1/4)/0.47`$. All sites outside $`A`$ have
$`r_i< 1/8`$. At most two can be lost. The sum of the $`r_i`$
over lost sites outside $`A`$ is at most $`\min(b,1/4)`$.
On a discarded history its cost can be paid by (4) and
$`\theta f(z)/z`$. Indeed, for $`z>0`$,

```math
 \theta f(z)/z+[-\ln(0.315z)]_+
   \ \ge\ \theta[-\ln(0.315)-1+0.315]\ >\ 0.47\theta
```

when $`\theta>0`$. Both pieces reach their minimum at the join because
$`0\le\theta\le1`$. At $`\theta=0`$ the non-strict version suffices.
On retained histories the support bound pays it directly.
Averaging and using that a site is occupied or lost according
to $`\Pr(i\in E_1)=u_i-r_i`$ gives

```math
             d+L\ge (1-\theta)2w^2+
                      \sum_{i\notin A}r_i(u_i-r_i). \quad\text{(7)}
```

For $`w\ge0.12`$, already $`d+\sum r_i\ell_i\ge2w^2+1/16>0.089`$.
Otherwise Pinsker's inequality gives $`|u_i-a_i|\le w`$.
The event of hitting $`A`$ has posterior probability at least
$`1-b`$ and prior probability at most $`a_1+a_2`$.
The chosen-axis prior divergence is at most $`\delta/2`$, so
Pinsker on that marginal gives $`a_1+a_2\le3/4+3\sqrt\delta/2`$.
Consequently

```math
                   \delta\ge\frac49(1/4-b-w)_+^2 .
```

For sites outside $`A`$,
$`u_i-r_i+\ell_i\ge0.28+\lambda/0.28-w-\min(b,1/8)`$
since $`a+\lambda/a`$ increases here. For the top two use
$`r_1\le u_1\le0.48+w`$ and $`r_2\ge(0.52-b-w)_+`$.
By (3),

```math
   \ell_1+\ell_2-2l\ge4\lambda/0.88-2l>0.011 .
```

Since $`\ell_i\ge l`$, their weighted sum is at least
$`l(1-b)+0.011(0.52-b-w)_+`$.
Putting these estimates into (7) bounds the left side of (5)
from below by

```math
 \begin{aligned}
 l&+(0.324-\min(b,1/8)-w)b+2(1-\theta)w^2\\
  &+\tfrac49(1/4-b-w)_+^2+0.011(0.52-b-w)_+.
 \end{aligned} \quad\text{(8)}
```

* For $`b\ge0.2`$ drop the last two terms, use
  $`\theta\le0.25/0.47`$ and replace $`b`$ in the linear term by
  $`0.2`$ since its coefficient is positive. The quadratic minimum
  in $`w`$ exceeds 0.0916.
* For $`1/8\le b\le0.2`$ the derivative in $`b`$ is at least
  $`0.188-w-2w^2/0.47-(8/9)(1/8-w)`$. This decreases on
  $`[0,0.12]`$ and stays positive.
* For $`0\le b\le1/8`$, (8) is concave in $`b`$ at fixed $`w`$.
  Both positive parts are active. The two endpoint quadratics
  in $`w`$ have minima above 0.0904 and 0.0906 respectively.

This proves (5) and the claimed obstruction. The calculation uses the actual posterior, with no extra labels given to either laboratory. The [stream version](stream.md) allows many groups and feedback when choosing the next one.
