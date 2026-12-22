# One preparation that defeats every joint report

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Divide the five sites into a singleton 0 and two doublets
1 and 2. Call the parts colors. On each flag choose an edge
joining colors 01, 02 or 12 with probabilities $`1/5,1/5,3/5`$,
then choose a site uniformly and independently within each
occupied color. Use independent flags.

This is the [denser sign input](sign.md). All five survivor
sites are uniform, no pair has probability above 0.15, and
the sharp sign report gets past the elementary preparation
and orientation checks. Yet **no joint report on the actual
five-valued sites** followed by any joint separating reply
on these inputs earns more than **1.320730 ebits per flag**.
This holds at every length. In particular it goes beyond
the [products of marks](products.md).

The argument gives two extensions. Site names can have
extensive dependence across the bank. Also the edge law
can change with size at an explicit information cost.
We use the [ordered experiment](experiment.md) throughout,
with neither lab given any hidden data.

## Why we need the order

The [site-label test](labels.md) by itself can fail at
this partition. Here is an exact obstruction to that proof.
Write V for the loss color. At a given row specify a cut
isolating one color and draw two survivor colors independently
from the same indicated distribution. Let i be a uniformly
chosen doublet, j the other. The following weights sum to one.

| Mass | Cut and loss | Survivor colors |
| --- | --- | --- |
| 3/40 | Isolate i, loss 0 | i with certainty |
| 3/4 | Isolate i, loss i | 0 with 1/5 and j with 4/5 |
| 1/20 | Isolate 0, loss i | 0 with certainty |
| 1/8 | Isolate 0, loss 0 | i with 4/5 and j with 1/5 |

Use independent uniform names inside the colors. The
first survivor and loss give the required fair oriented
edge law. Given the resulting pair, the second survivor
has color probabilities $`(1/5,2/5,2/5)`$. At a fixed cut
its side is determined by its color. Thus both normalization
tests can see zero deficit, including the independence of
the draws at fixed row. [The exact calculation](../checks/local_countertest.py)
checks the directed edges, within-row symmetry and all five
sites conditional on each pair. The table does not supply a first
kernel on X and a reply on $`(A,S)`$. We next use precisely the
likelihood constraints absent from this table.

## A price for changing the source

Write H for entropy in nats, $`C=\ln(5/2)`$, A for the
site pairs, $`(X,E)`$ for survivors and losses, and $`(S,R)`$ for
the two reports. Write B for the **word of color edges**
here, $`(U,V)`$ for the corresponding survivor and loss colors.
Permit any law on these edges, without pairs inside one
color. The reference edge law p above has survivor law
$`\pi=(1/5,2/5,2/5)`$ and companion matrix

```math
K=\begin{pmatrix}
 0&1/2&1/2\\
 1/4&0&3/4\\
 1/4&3/4&0
 \end{pmatrix}.
```

For each position complete the two names in A by picking
one representative of the unused color. The entire table L
of representatives can have any law conditional on A before
orientation. It includes the occupied names. It is never
read. With U and V taking values in the three colors, put

```math
\begin{aligned}
 \xi={}&𝔼_L D(P_{B\mid L}\Vert p^{\otimes n})\\
       &-𝔼_L D(P_{U\mid L}\Vert\pi^{\otimes n}),\\
 D_*={}&n\ln5-H(X)+I(A;S).
 \end{aligned}
```

Then the following holds for every completion and every
finite positive length.

```math
1.0135\,Y\le n(C+0.011528)+16\xi-D_* .
```

In particular $`\xi/n\le0.00000318`$ excludes a leading
win even dropping $`D_*`$. With independent reference
edges, **any joint table chosen independently of the
edges** gives $`\xi=0`$. For example the same random bit
could choose representatives throughout the bank. Only
the marginal law of the occupied pairs is prepared.

If Bob uses only U, the table can instead be ignored,
allowing **arbitrary** site names given the color edges.
Use constant L in the divergences and take
$`D_*=D(P_U\Vert\pi^{\otimes n})+I(B;S)`$.

For a genuinely coupled edge law, choose one hidden fair
sign for the entire bank. Given it, perturb the two
probabilities $`1/5`$ in opposite directions by $`1/2000`$
and choose edges independently with these perturbed
probabilities. Keep an independent table. The divergence
of either perturbed single-edge law from p is at most
$`10/2000^2`$ by $`\ln x\le x-1`$. Convexity gives
$`\xi/n\le0.0000025`$. The law may vary from bank to bank
within this allowance.

## What the first report can see

Choose any fixed order. Let $`P_i=X_{< i}`$ and
$`Z_i=(P_i,S)`$. For the class-only version take $`P_i=U_{< i}`$.
The finer observation before S is $`J_i=(L,U_{< i},B_{>i})`$.
First, the chain rule gives

```math
\xi=\sum_i𝔼 D(P_{V_i\mid U_i,J_i}\Vert K_{U_i}) .
```

Indeed adjoining fair orientations preserves the divergence
of the edge words. Removing U leaves the divergence of V
given $`(U,L)`$ from the product companion law. Expand V in
reverse order. Given the future edges, future orientations
are fresh fair coins, so they can be dropped.

For each current class u form the **whole** likelihood
vector $`\lambda_u`$ of S at the fixed prefix, current
representative of u and an average over fair orientations
of the future pairs. For the class version use colors
throughout. One may replace $`J_i`$ by

```math
W_i=(P_i,\lambda_0,\lambda_1,\lambda_2).
```

Indeed $`W_i`$ is a function of $`J_i`$. Calling the new sum
of conditional divergences $`\kappa`$, convexity gives
$`\kappa\le\xi`$. The proof gives the same theorem with
$`\kappa`$ instead. This can discard distinctions invisible
to the actual first report. W here denotes likelihood
information, separate from any second draw.

Given $`W_i,U_i=u`$, the report still has law $`\lambda_u`$
even with all occupied pairs specified. Thus learning S
leaves the companion law unchanged. Conditional on
$`W_i,S,B_i`$, the two orientations have weights proportional
to the corresponding entries of the likelihood vectors,
regardless of the other hidden pairs. The distribution of
Alice's reply at that edge is consequently the same under
either orientation. Her kernel uses only $`(A,S)`$.

These facts also hold with $`W_i=J_i`$. In the site version
one can compute the two occupied rows using A and the
prefix and fill the missing row arbitrarily using data
available before the current and future orientations.
The proof with that particular $`\kappa`$ is still valid.
Only the inherited completion, or minimizing over allowed
fillings, guarantees $`\kappa\le\xi`$. An unobserved side
chosen after seeing the current survivor could invalidate
the proof.

Write $`f_u=P(U_i=u\mid W_i,S)`$ and
$`K'_{uv}=P(V_i=v\mid W_i,U_i=u)`$. The conditional weights
of the two directed versions of each edge are $`f_uK'_{uv}`$
and $`f_vK'_{vu}`$. At $`Z_i`$ put $`q=P(U_i\mid Z_i)`$, so
$`𝔼[f\mid Z_i]=q`$. Use $`w_u`$ for the name distribution
in class u given $`Z_i,U_i=u`$ in the site version and uniform
within the class in the other version. Complete unused rows
uniformly. Write $`M_i=\sum_u q_u H(w_u)`$. Then
$`M_i\le(1-q_0)\ln2`$. The orientation entropy
$`T=H(X\mid A,S)`$ obeys

```math
\begin{aligned}
T&=\sum_i H(U_i\mid B_i,W_i,S), \\
nC-D_*&=\sum_i𝔼[H(q)+M_i]-T .
\end{aligned}
```

For the first line, expand T forward. Given A and the
prefix, the completion conveys no further information
about the orientation after S. With $`W_i,S`$ retained, the
edge alone suffices for its probabilities. In the color
version first use $`T=H(U\mid B,S)`$ since the names give
no further orientation information at fixed $`(B,S)`$. For
the second line use $`H(X\mid S)-T=H(X)-n\ln2-I(A;S)`$
in the site version. In the color version the total before
subtracting T is $`H(U\mid S)+\sum_i P(U_i\ne0)\ln2`$.
This accounts for nonuniform marginals as well.

## Charging every possible cut

At fixed $`Z_i`$ choose positive probabilities $`h_{vu}`$
for a survivor color u given a loss of color v, summing
to one on the two choices. Let u and j be the two colors
different from v. Write $`(a,b)`$ for the respective $`w_u,w_j`$
masses on the side opposite the loss. Predict a site
in color u on that side with mass $`w_u(x)h_{vu}^{\,b}`$
and in color j with mass $`w_j(x)h_{vj}^{\,a}`$. The sum
is at most one, even when the cut splits both doublets.
For $`h=h_{vu}`$, weighted arithmetic-geometric mean gives

```math
a h^b+b(1-h)^a\le a+b-ab\le1 .
```

In the forward chain for Y the loss, report, prefix and
cut are available to this predictor. Its mean log loss
bounds the entropy. The name term averages to $`M_i`$.
On reversing the occupied edge the third class contributes
the complementary exponent $`1-b`$. Thus, at fixed $`W_i,S`$,
the extra charge for the two orientations of edge uv is
at most the larger of

```math
f_u K'_{uv}(-\ln h_{vu}),\quad
 f_v K'_{vu}(-\ln h_{uv}).
```

The same distribution of cuts under both orientations
is essential. Mark the maximizing endpoint on every edge.
There are eight such assignments m, including arbitrary
settlements of ties. For each assignment take additional
binary predictors $`r^m_{uv}`$ of which site class survives
on edge uv. They sum to one on reversal of the edge.
These can bound the orientation entropy in T because m
was chosen from the law before using the actual orientation.

Set $`\epsilon=27/2000`$, $`a_*=0.01435`$, and define

```math
\begin{aligned}
c^m_{uv}&=-\ln r^m_{uv} \\
&\quad-(1+\epsilon)[m(uv)=u]\ln h_{vu}, \\
b^m_{uv}&=c^m_{uv}-\tfrac45 a_*([v=0]-K_{u0}), \\
D^m_u&=\max_{v} b^m_{uv}-\min_{v} b^m_{uv}, \\
\beta_u&=\max_m\left\{\sum_v K_{uv}c^m_{uv}+\frac{(D^m_u)^2}{128}\right\}.
\end{aligned}
```

All companion sums and extrema use only $`v\ne u`$.
The actual row cost is bounded using the reference mean
of b and the displayed range correction plus
$`16D(K'_u\Vert K_u)`$. Indeed if one probability changes
by d in absolute value, the change in mean is at most
d times the range. Use $`D\ge2d^2`$ and complete the square.
The shift from c to b has zero reference mean. The actual
mean subtracted, averaged also over the reports, is
$`a_*(P(U_i=0)-1/5)`$, since $`P(V_i=0)=P(U_i=0)`$ and
$`K_{u0}=[u\ne0]/4`$.

The final ingredient is the following inequality. For
each q there are predictors as above, chosen from q alone,
such that

```math
\begin{aligned}
&q\cdot\beta-H(q)+\epsilon(1-q_0)\ln2 \\
&\qquad+a_*(q_0-1/5)\le 0.011528 .
\end{aligned}
```

Multiply the beyond-name charge by $`1+\epsilon`$ and add
the orientation charge. For their shared choice m the
conditional bound uses $`f\cdot\beta`$ and the divergence
penalty. Average over $`W_i,S`$, restoring the shift.
The f weights become q at fixed $`Z_i`$. The extra name
term $`\epsilon M_i`$ is covered by the displayed inequality,
and the divergence costs sum to $`16\kappa`$. Summing
and applying the two entropy identities proves the result.

## Verifying all probabilities

[The checker](../checks/triangle_price.py) and [its table](../checks/triangle-data.txt)
start with the triangle of vertices $`(1,0,0),(0,1,0)`$ and
$`(0,1/2,1/2)`$. Swap the doublets for the other half of the
simplex. A line containing one index i names the edge
beginning at vertex i in cyclic order, indexed from zero.
With the cyclic order $`(a,b,c)`$ and midpoint M of $`(a,b)`$, the
following subtrees cover $`(a,M,c)`$ and $`(M,b,c)`$.
A leaf gives 27 integers over $`10^9`$. First predict the
lower survivor color at each loss, then the lower endpoint
of each edge 01, 02, 12 under each assignment in binary
order. Bit zero marks the lower survivor. Complements
fill the remaining probabilities.

At fixed predictions the left side is convex in q. The
three vertex tests per leaf therefore cover all mixtures.
All 1,008 leaves through depth 27 passed, including the
outer faces. Logarithms use powers of two and 18 odd terms
of the series for twice the inverse hyperbolic tangent
with argument at most $`1/3`$, rounded out in units of
$`10^{-15}`$. Both ends enclose every shifted range.
The penalty is rounded up. [A separate calculation](../checks/triangle_again.py)
uses the opposite half, a different edge order and 1,022
leaves. [Profile tests](../checks/triangle_tests.py)
check the telescopes and reject dropping a representative
whose identity changes the likelihood.

The bound can become inconclusive if the companion law
changes substantially. An edge inside a class is outside
this proof even if its probability is small. The [product
bound](products.md) can still apply to the report there.
