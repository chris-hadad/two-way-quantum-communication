# Why a common loss law costs something

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Here is the local inequality for the [posterior test](posterior.md).
The term involving a single loss distribution for the whole
mixture is important. Giving each hidden case its own loss
distribution invalidates the comparison. We use only five-site
probability tables. All logs are natural.

Let p be an unordered pair prior and $`\pi`$ its endpoint law
under fair orientation. Thus $`\pi_i=\frac12\sum_{j\ne i}p_{ij}`$.
Let M take an endpoint to its pair by that law, with any
completion on absent sites. Suppose the prior satisfies

```math
\begin{aligned}
&H(X|E)\ge C-\delta,\\
&C=\ln(5/2),\quad\delta=0.00130 .
\end{aligned}
```

Fix one bipartition of the sites with smaller side of size k.
Consider any mixture over u. For each u take a reference survivor
law $`a^u`$ and an actual law $`P^u`$ of the survivor and loss,
supported on ordered pairs that cross the chosen cut. Let
$`d=𝔼_u P^u_E`$, $`m=𝔼_u a^u`$, and let z be a
further pair law.

Set

```math
\begin{aligned}
 I &=D(z\Vert p)+D(z\Vert M m),\\
 g_u&=D(P^u\Vert a^u\otimes d)-H_{P^u}(X|A),\\
 B_u&=𝔼_{A\sim P^u}D(P^u_{X|A}\Vert Q^u_{X|A}).
 \end{aligned}
```

Here A is the unordered pair and $`Q^u`$ uses $`a^u`$ followed by M.
On a pair with positive reference weight the reference
orientation is proportional to $`a_i^u/\pi_i`$ at the two sites.
Use this same ratio on any omitted pair when the ratios are
defined. We need only cases where positive actual pair masses
have positive reference masses. A positive term against a zero
reference gives infinite divergence.

**Claim.** For every such mixture,

```math
\begin{aligned}
&D(\pi\Vert\mathrm{uniform})+I\\
&\qquad+𝔼_u(g_u+B_u)>\delta .
\end{aligned} \quad\text{(1)}
```

The last two terms measure the actual fit to a common loss law and the difference between two orientation laws. The terms involving z test whether the mixture of reference probabilities could have come from the original pairs.

## Two orientations of one pair

Suppress u. On an edge $`i\in+,j\in-`$ put

```math
r=\sqrt{a_i d_j},\quad s=\sqrt{a_j d_i},\quad
 \theta_*=\frac r{r+s}.
```

Let $`\theta`$ and $`\theta_0`$ be the actual and the reference
probabilities of survivor i on this edge. At edge mass w,
the contribution to $`g_u+B_u`$ is

```math
\begin{aligned}
&w\ln\frac{w}{(r+s)^2}\\
&\quad+w[2D_{\mathrm{Ber}}(\theta\Vert\theta_*)\\
&\qquad\qquad+D_{\mathrm{Ber}}(\theta\Vert\theta_0)] .
\end{aligned}
```

The bracket is at least minus twice the log of the affinity
of the two reference Bernoulli laws, by comparison to their
normalized geometric mean. Its negative exponential is thus
at most $`1-(\theta_*-\theta_0)^2`$ by Cauchy on the sum and
difference of the square roots. Log-sum over the edges and
$`-\ln x\ge1-x`$ give

```math
\begin{aligned}
g_u+B_u&\ge G_0(a,d)+G_1,\\
 G_0(a,d)&=1-\sum_{i\in+,j\in-}(r+s)^2,\\
 G_1&=\sum_{i\in+,j\in-}
    (r+s)^2(\theta_*-\theta_0)^2 .
\end{aligned} \quad\text{(2)}
```

If $`r+s=0`$, the edge contributes zero to both sums.
On an unused edge with $`r+s>0`$ any extension of $`\theta_0`$
works. The log-sum bound may include these edges, which
only increases its reference sum.

Put $`\alpha=a(+)`$, $`t=d(+)`$, $`f_\pm=\sum_{i\in\pm}\sqrt{a_i d_i}`$.
Then $`G_0=\alpha t+(1-\alpha)(1-t)-2f_+f_-`$ is convex in a
since each product term is a positive multiple of a geometric
mean. Cauchy gives

```math
\begin{aligned}
G_0&\ge(f_+-f_-)^2,\\
 G_0&\ge(\alpha+t-1)^2 .
\end{aligned}
```

For the second bound use the squared difference of
$`\sqrt{\alpha t}`$ and $`\sqrt{(1-\alpha)(1-t)}`$, whose sum is
at most one. In particular (2) is nonnegative.

## A quadratic test on five sites

Suppose (1) fails. Write $`D_0=D(\pi\Vert\mathrm{uniform})`$ and
$`h=\sqrt{D_0/2}\le0.026`$. Every subset mass differs from its
uniform value by at most h by Pinsker. For every real vector b,

```math
\sum_{i< j}p_{ij}\left(\frac{b_i+b_j}{2}\right)^2
       \ge 0.012\max_i |b_i|^2. \quad\text{(3)}
```

To see this, take disjoint sets L, J with union of size
$`l=1,\ldots,5`$. In that order the following are lower bounds
on $`\pi(L\cup J)-p(L, J)`$, where $`p(L, J)`$ counts edges across.

```math
\begin{aligned}
&(c_1,c_2,c_3,c_4,c_5)\\
 &\quad=(0.174,0.065,0.148,0.174,0.148).
\end{aligned}
```

For different sizes use $`|\pi(L)-\pi(J)|`$, and for one site
use its actual mass. For two sites in each part, edges to the
fifth have mass twice its endpoint mass, giving at least that
endpoint mass in the difference. For one in each part, write
q for the difference. The event of exactly one endpoint in
the union has probability $`2q`$. If $`q\le0.065`$, revealing
that event first gives

```math
\begin{aligned}
&H(X|E)\\
 &\quad\le h_{\mathrm{nat}}(2q)+q\ln3+0.626\ln2\\
 &\quad < 0.892 < C-\delta .
\end{aligned}
```

Indeed from inside the union there is one possible other
site inside and three outside. From outside there are at
most two in either case. This proves the five bounds.

Sort the absolute values of b in descending order. Expand b
as the sum of the five successive gaps times the signed
indicators of the corresponding prefixes, with a final zero
appended. At an edge the signed sums of the two entries in
these prefix vectors never have opposite nonzero signs.
Drop the nonnegative cross terms. At prefix length l the
mean squared sum of the two signs is at least the mean
absolute sum since they are integers. That mean is
$`2(\pi(L\cup J)-p(L, J))`$ for its positive and negative
sets. Cauchy on the gaps now gives the coefficient
$`1/(2\sum_l 1/c_l)>0.012`$ in (3). This test permits missing
edges and tilted endpoint laws.

Apply it to $`b_i=m_i/\pi_i-1`$, and put $`B=\max_i|b_i|`$.
The density of $`M m`$ relative to p is $`1+(b_i+b_j)/2`$
on a positive edge. By the geometric-mean argument,

```math
\begin{aligned}
I&\ge\|\sqrt{M m}-\sqrt p\|^2\\
 &\ge 0.012 B^2/(1+\sqrt{1+B})^2 .
\end{aligned}
```

Thus $`B\le\beta=2\sqrt{I/0.012}+I/0.012`$.

## A cut cannot have the required balance

Take G an upper bound on $`𝔼(g_u+B_u)`$.
Our proof allows $`D_0+I+G\le\delta`$,
with outward bounds on small cells. Convexity and (2) give
$`G_0(m,d)\le G`$. Thus the smaller of the two d-masses is
at least

```math
d_0=(k/5-h)(1-\beta)-\sqrt G .
```

For $`0< t<1`$ let the unit vector y be $`\sqrt d`$ multiplied by
$`\sqrt{(1-t)/t}`$ on the plus side and by $`\sqrt{t/(1-t)}`$
on the minus side. For any probability vector a,

```math
G_0(a,d)\ge\min(t,1-t)(1-\langle\sqrt a,y\rangle^2).
```

Indeed on the two normalized restrictions of $`\sqrt d`$ the
matrix of $`1-G_0`$ in square-root coordinates is the projection
onto y. Its other eigenvalues belong to $`\{t,1-t\}`$.

Choose one u with $`g_u+B_u\le G`$. Both $`\sqrt{a^u}`$ and
$`\sqrt m`$ have distance at most $`\epsilon=\sqrt{G/(d_0-G)}`$
from y, using $`2(1-\sqrt{1-z})\le z/(1-z)`$. Positivity of
the denominators and lower bounds below is checked over the
whole budget. Write $`a=a^u`$, $`\ell_i=a_i/\pi_i`$,
$`v_i=\sqrt{a_i d_i}/\pi_i`$. We have

```math
\begin{aligned}
l_- &=\sqrt{1-\beta}-2\epsilon/\sqrt{0.2-h},\\
 l_+ &=\sqrt{1+\beta}+2\epsilon/\sqrt{0.2-h},\\
 l_- &\le\sqrt{\ell_i}\le l_+,\\
 f_++f_- &\ge 2\sqrt{d_0(1-d_0)}-\epsilon=f_0 .
\end{aligned}
```

So the selected posterior has all sites positive, even though
others may have zeros. Set $`\rho=(l_+/l_-)^2`$.
In (2) the nominal orientation gives

```math
\begin{aligned}
&(r+s)^2(\theta_*-\theta_0)^2\\
&\quad=\pi_i\pi_j\frac{\ell_i\ell_j}{(\ell_i+\ell_j)^2}
       (v_i-v_j)^2 .
\end{aligned}
```

With $`P=\pi(+)`$, summing $`\pi_i\pi_j(v_i-v_j)`$ across the cut
gives $`(1-P)f_+-P f_-`$. Its absolute value is at most
$`\sqrt{(2+\rho+1/\rho)G_1}/2`$ by Cauchy and $`P(1-P)\le1/4`$.
Subtract $`(f_+-f_-)/2`$ and use (2) once more to get

```math
\begin{aligned}
&1/2-k/5-h\\
 &\quad\le|1/2-P|\\
 &\quad\le\sqrt{G(3+\rho+1/\rho)/4}/f_0 .
\end{aligned} \quad\text{(4)}
```

This is impossible. [The rational verification](../checks/energy.py)
bisects the two intervals for $`D_0,I`$ starting at $`[0,\delta]^2`$.
Skip cells with lower corner outside the budget. Use upper
endpoints for h and $`\beta`$, and $`\delta`$ minus the two lower
endpoints for G. All substitutions weaken (4) in the indicated
direction, since $`0< d_0<1/2`$ and $`\rho\ge1`$. The 35 retained
cells at k = 1 and 27 at k = 2 verify positive $`d_0-G,l_-,f_0`$
and strict contradiction by integer square-root enclosures.
This proves (1). The number of intervals is a check on this
certificate, with no asserted optimality for the constant.
