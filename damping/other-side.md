# Both orientations on one real cut

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

Use the [five-site notation and information budget](ten-edges.md).
The original pair is $`A_i`$ and the redrawn pair is $`B_i`$.
The redraw keeps the actual loss word E and transcript F.
They determine the side word D in both histories. All
quantities below use nats.

Set $`\epsilon=.0036`$, $`\lambda=\gamma=.10`$,
$`\eta=.17`$ and $`a=.024`$. Start on **each** late position
with the right side of equation (2) in the main comparison.
Add three terms.

* $`\eta L_i`$ for the shared orientation predictor, where
  $`L_i=I(D_i;A\mid F,D_{< i})`$.
* $`\gamma\,𝔼 D_{\mathrm{KL}}(P_{B_i\mid X,S}\Vert p)`$,
  with p the ten original pair probabilities.
* The mean of $`\phi(s)({\mathbf{1}}_{B_i\in LL}-{\mathbf{1}}_{A_i\in LL})`$,
  where s is the larger probability of a side given
  $`F,D_{< i}`$ and $`\phi(s)=\max(0,a+\eta\ln s)`$ with
  $`0< a<\eta\ln 2`$. The mean vanishes at each such position by
  exchange, before selecting any particular survivor prefix.

At a fixed $`Z_i`$ put $`q=P(X_i\mid Z_i)`$. Choose a probability
forecast $`h_{e,r}`$ for the survivor on the side opposite loss e
on cut r. Use positive numbers $`a_{e,r}`$ satisfying
$`a_{e,r}+a_{w,r}\le D_{ew}`$ whenever r separates e and w.
Here $`D_{ew}`$ is a positive number, distinct from the side word.
Both survivor entropy contributions in the direct bound are at most the mean negative
log of the first forecast. For the contribution to $`T'_i`$
forecast the survivor side opposite e on redrawn edge ew with
mass $`a_{e,r}/D_{ew}`$. These are subprobabilities. Given B,F
and $`X_{< i}`$ the analyst knows the redrawn edge, the current
cut and the parameters. The realized side identifies e.

For each current survivor x allow tilts $`z_{x,b}`$ on new
edges b, all zero off LL and in $`[0,a]`$ on LL. Put

```math
N_x=\sum_b p_b\exp[(\lambda\ln D_b-z_{x,b})/\gamma].
```

The new-edge divergence pays the mean of
$`\lambda\ln D_{B_i}-z_{x,B_i}-\gamma\ln N_x`$ by exponential
tilting. In particular the $`\lambda\ln D_{B_i}`$ term cancels.

Give the analyst all later pairs as well as $`Z_i`$. The site
law is now f with conditional mean q. At the present occupied
edge xe the two weights are $`K_{xe}f_x,K_{xe}f_e`$. The earlier
hidden pairs and the reply cannot alter their ratio. The first
likelihood averages over the same later orientation coins on
every incident edge. Alice must use one cut under reversal.
Write $`t=f_x/(f_x+f_e)`$ on positive edges.

The side information $`L_i`$ is an average of binary
divergences. Given the entire A, F and the earlier sides,
we know the earlier survivors. The probability that the
current side contains x is t. Compare this with the
probability of that side given F and the earlier sides
alone, either s or $`1-s`$. This is exactly the conditional
relative entropy defining $`L_i`$. Use the cheaper of these
two assignments for an upper bound on the excess cost.
All comparisons below may be averaged before removing
the zero-mean exchange term.

For HH the remaining extra cost is zero. For HL write x for H
and take $`z_{x,b}=z< a`$ on LL for both high names. The loss is
high in the other orientation. The worst excess, net of the
side divergence times $`\eta`$, is at most

```math
(1-t)B_z,\qquad
 B_z=\eta\ln\frac{1-\exp(-a/\eta)}{1-\exp((z-a)/\eta)} .
```

Indeed for $`t\le d_0=\exp(-a/\eta)`$ use the bound $`tz`$.
For larger t the [scalar comparison](redraw.md#two-scalar-bounds)
gives the maximum of zero and $`tz-\eta k(t,d_0)`$, with k binary
divergence. The tangent to the latter at $`\exp((z-a)/\eta)`$
has endpoint values zero and $`B_z`$. It dominates the joined
concave function, which is linear to $`d_0`$. On averaging,
the extra price is bounded by $`2K_{02}(1-q(H)) B_z`$.

For an LL edge xe, take $`k_{xe}`$ bounding every $`z_{x,b}`$ with
$`b\in LL`$ containing e and every $`z_{e,b}`$ with $`b\in LL`$
containing x. Using the same scalar comparison, the excess is at
most

```math
\max\{k_{xe}, a-\eta\ln(2)\min(t,1-t)\}.
```

Indeed for a redrawn LL edge the correction cancels, otherwise
the cost is at most $`\phi(s)`$. Maximizing the logarithmic
alternative after paying for the aligned side divergence gives
$`a-\eta[2h((1+t_*)/2)-h(t_*)]`$ with $`t_*=\max(t,1-t)`$
and h binary entropy. The bracket is convex with tangent
$`(1-t_*)\ln 2`$ at one.

## From arbitrary likelihoods to five numbers

For each directed placement on an occupied edge define the cost
$`C_{xe,r}=-(1+\epsilon)\ln h_{e,r}(x)-\lambda\ln a_{e,r}`$.
For LL add one of the following pairs of costs on its two
directions, independently at each edge, and test every choice.

```math
(k_{xe},k_{xe}),\quad
 (a,a-\eta\ln 2),\quad(a-\eta\ln 2,a).
```

For every simultaneous choice of one placement per edge, find
upper prices on the entropy of its two directions so that the
sum of the resulting costs weighted by K in row x is at most
$`\beta_x`$ for every x. Use coefficient $`1-\lambda`$ on
the orientation entropy. Such prices may depend on the whole
assignment. It suffices to test all f, since the edge weights
are linear in f and the conditional mean is q.

The resulting lower bound on the adjusted late contribution is

```math
\begin{gathered}
 H(q)+\epsilon c-\sum_x q_x(\beta_x+\gamma\ln N_x)
         \\
 -2 K_{02}(1-q(H)) B_z .
 \end{gathered}
```

Use any valid collection of forecasts, tilts and upper prices
at each q, so the largest of the resulting bounds is still
valid. Each one is entropy plus an affine functional of q.
To prove a common floor, the linear bias in $`q(H)-.4`$ may be
removed in expectation.

The [finite verification](ten-check.md)
shows that with the common parameters, taking the best
of the available predictions at q suffices. The extra
information charged is bounded by (3) in the main argument
and by the divergence budget there.

## Why the order must be fixed

Try two positions with one common d in the interior and
the cut $`01\mid234`$ twice. Bob reports whether the
survivor word belongs to
$`\{(0,0),(0,3),(1,1),(1,2)\}`$. After a positive answer
Alice passes only on pair words
$`(02,02),(02,13),(12,12)`$. Everywhere else she reveals
the pairs and separates each. On joint pass the four
survivor words have equal conditional probabilities.

Given the first survivor 0 or 1, the uncertainty of the
second side at the original pair is respectively zero
or $`\ln 2`$. At the redrawn pair it is $`\ln(2)/2`$ in each
case. A choice of orientation coefficient made after
seeing the earlier survivors can thus reverse the
substitution in the main bound. The [original-history
check](../checks/ten_redraw.py) includes this example
and the complete calculations at two positions in both
orders.
