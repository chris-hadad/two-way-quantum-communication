# Changing the preparation

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

The [reference law](five-names.md) has nine site edges. Bits
selecting the twin names can be correlated throughout
the bank for free under the independence condition below.
Changing **which edge is absent** is a different operation.
Here we price dependence, secret choices of the missing edge,
and actual occurrences of that edge.

The [whole segment comparison](ten-edges.md) handles every fixed weight up to the uniform law. See also [the new dependence comparison](variable.md). The examples here retain the role of the twin names at the endpoint.

## A table, a word of edges and two costs

Allow any law on the six class edges at every coordinate
with arbitrary dependence across coordinates. There is
still no edge inside H. Use the actual high name when H
is occupied. Fill in the unused names by any random rule
given the whole pair word A before orientation, obtaining
the representative table N. All kernels still use only
their own laboratory data. Write $`(U,V)`$ for the survivor and
loss class words, B for the class edges, and use nats. Set

```math
\begin{aligned}
\Omega&=𝔼_N D(P_{B\mid N}\Vert p^{\otimes n}), \\
\xi&=\Omega-𝔼_N D(P_{U\mid N}\Vert\pi^{\otimes n}), \\
\alpha&=\sqrt{\xi/(2n)}, \\
w&=\frac1n\sum_i |P(U_i=0)-2/5|.
\end{aligned}
```

Here p and $`\pi`$ are the reference distributions on
class edges and endpoint classes. The bound holds for
each completion. With $`r=\min(\alpha,1/2)`$ let

```math
\begin{aligned}
 B_{\mathrm{err}}={}&1.085\,\Omega/n+.01 w\\
 &+h(r)+(\ln 20+480)\alpha .
 \end{aligned}
```

The following version is deliberately conservative.
For $`c=5\ln(3)/6`$ the per-flag score obeys

```math
1.2886\,(Y/n-c)\le
 B_{\mathrm{err}}-0.00009267665 .
```

A sharper version replaces $`480\alpha`$ by a measured
average of the actual changes in the companion laws,
described below. Thus the result applies to laws varying
with the bank. In particular $`\Omega=o(n)`$ suffices for
an asymptotic exclusion. Indeed $`0\le\xi\le\Omega`$ and
$`w\le\sqrt{\Omega/(2n)}`$ by the marginal divergence bound
and averaging. If the class edges are independent draws
from p and N is independent of B, even **one common bit**
selecting high names throughout the bank has zero cost in
this estimate. Alice only prepares the marginal law on A.

## Conditional companions

Adjoin fair orientation bits to the class edges. In the
reference and actual laws the same operation preserves
divergence. Subtracting the U contribution shows that
$`\xi`$ is the divergence of V conditional on $`(U,N)`$ from
the product of the reference rows $`K_{U_i}`$. The reverse
chain rule gives

```math
\xi=\sum_i𝔼
 D(P_{V_i\mid U_i,N,U_{< i},B_{>i}}\Vert K_{U_i}).
```

Indeed the future orientations are fresh before S given
their pairs. Conditional on the data in this display
the report uses a fixed prefix, fixed present site and
an average over those future orientations. Giving S
therefore preserves each companion law. Write $`K'_u`$
for the actual row in this conditioning with $`U_i=u`$.
At the fine observation of [the proof](five-names.md#the-observers)
the directed weights are now $`f_u K'_{uv}`$.
The likelihood for an occupied endpoint is the same
whether or not the earlier pairs are given. The edge and
report give the two orientation probabilities, again
unchanged on adding the remaining pairs and the reply.

In either set of local estimates, for a given assignment
of the competing classes, we used a sum of directed
costs. These costs consist of the binary log prices plus
$`\tau=1.0036`$ times the negative log forecast for the
survivor class. For a late position this already includes
the upper bound on the orientation and redraw adjustment.
For an early position the simple binary cross entropy
suffices. Choose the assignment maximizing the prediction
cost with the **actual** weights. Its price is certified
with the reference weights for that same assignment and
for every f. In particular the early sorting shortcut is
only used for the reference maximum.

For clarity about the early bound, the 80 binary predictors
for the sorted reference comparison need not simultaneously
price every candidate placement. Bound the difference in
orientation entropy separately. At each actual edge, for
the reference orientation of probability t, use its binary
forecast smoothed to $`[(1-\delta)t+\delta/2]`$ and its
complement. This costs at most $`-\ln(1-\delta)`$ extra
under the reference, by the pointwise ratio. The resulting
log prices are bounded by $`\ln(2/\delta)`$. Take
$`\delta=10^{-12}`$. The class prediction costs there
are at most $`\tau\ln 5`$. Thus the early error from
changing a row is bounded by 480 times its total variation,
plus $`2\cdot10^{-12}`$ per position. This also covers
absent reference orientations by any completion when
the reference edge has zero conditional mass.

In the late check each directed cost is nonnegative.
Its reference weight within a row is at least $`1/6`$.
The four bounds $`\beta_u\le80`$ therefore put each cost
below or equal to 480. This uses the actual price certificate
for each placement and does not require smoothness of the
optimizer. In both cases the row error is bounded on
average by $`480\alpha`$, using the divergence chain above,
Pinsker and Jensen. One may use the actual weighted sum
of total variations in place of $`\alpha`$ here. A further
alternative on late positions is to use, for each u,

```math
\beta_u \max_{v\ne u}(K'_{uv}/K_{uv}-1)_+ .
```

This uses nonnegativity of the same directed costs. Weight
by $`f_u`$ and average over the actual observations and
positions with normalization by n, using the early bound
on early positions. These are sufficient costs.

## Replacing the other observations

To check the early argument without independence, keep N
and work conditionally on $`(S,N)`$. Replace the class pair
output on one coordinate at a time by an erasure revealing
its survivor class with probability $`\rho=.16`$. At each
stage take the divergence of all displayed symbols from
the product of the appropriate reference laws, conditioning
also on the chosen output types. Initially it is

```math
I(B;S\mid N)+\Omega\le a_0+\Omega.
```

The change in divergence on replacing position i is the
average of $`\rho D(v\Vert\pi)-D(y\Vert p)`$, where v is
the current survivor class law given the other observations,
$`(S,N)`$, and y is the pair law there. By the [compensated comparison](sample.md#raising-the-sampling-fraction-to-16)
this is at most

```math
\rho P(v_0)+D(ℳ v\Vert p)-D(y\Vert p).
```

The mean of the first term is covered on selected positions
by exactly the same conditional Jensen argument as for
independent pairs. This step only needs the inclusion
of the two observations and independence of the selection
coins. The reference-only 560 tests use the actual f,
so their compensation term remains available when
changing the companion law.

The observations on other positions consist of later
pairs and a subset of earlier survivor classes. Their
erasure coins are independent. Restoring the erased
earlier classes before conditioning gives the finer rows
in the companion calculation. Hence the mean sum of
$`D(y\Vertℳ v)`$ is at most $`\xi`$ by convexity
and projection. The average distance t in total variation
is at most $`\alpha`$. At a distance t, the change of entropy
on six outcomes is at most $`h(t)+t\ln5`$. Couple the two
variables on their common mass and reveal the mismatch
indicator. Given one symbol, a mismatch leaves at most
five alternatives for the other. The range
of the reference log weights is $`\ln4`$, since
$`p_{0j}=4/15`$ and $`p_{jk}=1/15`$ for distinct lows.
Consequently the total additional allowance divided by n
is at most $`h(r)+\alpha\ln20`$.

After the replacements the subset divergence bounds the
desired sum on a random prefix, since forgetting N while
retaining the actual earlier names can only decrease it.
The late comparison for $`B'`$ conditioned on $`(X,S)`$ costs
at most $`\Delta+\Omega`$ before multiplication by $`\gamma`$,
since $`D(P_B\Vert p^{\otimes n})\le\Omega`$. The mean
shift from either linear term in $`q_0`$ costs at most
$`.01w`$. Summing the estimates and keeping the unused
site divergence nonnegative proves the claimed bound.
The [unrounded comparison](../checks/site_rates.py) leaves over
.000092676657 nats before allowing the early smoothing
error, so the displayed rounding absorbs it.

## Different positions in the same message

Take g positions with independent reference class edges.
The other $`r=n-g`$ positions have **any** joint pair law.
Require the g class edges to be independent of the joint
variable consisting of their table and the r other pairs.
This allows the table itself to depend on the latter pairs.
Use the whole bank for both reports. A shared message
need not decompose over the two parts.

Run the two comparisons on the g positions ordered first,
including all remaining pairs alongside N when computing
the first likelihood and the erasure comparison. The
divergence of the g redrawn class edges is paid by
projection from the full redraw. No conditional independence
of the other flags after the report is used.

At each position put $`H_i=H(q)+M`$ on the first g positions
and use the actual site entropy at Z elsewhere. Then
$`g_i=H_i-Y_i-T_i`$ is nonnegative. Indeed give R when
bounding $`H_i`$ below, split off the side, and condition
the side further on A. The side contribution is now
$`T_i`$. Giving the losses in the remaining entropy leaves
$`Y_i`$. Thus the partial sum of mean $`g_i`$ is at most J.

The suffix contribution to Y is at most $`rC`$. Conditional
on the original survivors and losses in the first part,
their pairs and orientations are fixed. The suffix still
has fair orientations at a given pair word, with a
possibly different prior. The actual first and reply
kernels with the prefix arguments fixed make a legal
smaller experiment. Use its nonnegative deficit.

Combining these facts gives

```math
\begin{aligned}
\epsilon(Y-nc)&\le 1.285\Delta-.001095608\,g \\
&\quad+\epsilon r(C-c).
\end{aligned}
```

A fraction $`r/n\le .08437`$ therefore still rules out
a leading win. This includes taking the pair law on
eight percent of the positions uniform over **all ten
edges**. It also allows any relabelings fixed by position.
The argument does not grant eight percent contamination
independently at every site.

For a changing law on the g ordinary positions, include
the other r pairs alongside their representative table
in the definitions of $`\Omega,\xi`$. Use g in place of n
in the error formula there. The same calculations add
$`g(B_{\mathrm{err}}+2\cdot10^{-12})`$ to the right of the last inequality,
including the early smoothing allowance before rounding.
In obtaining that combined estimate it is important that
the two refinements in the replacement calculation do
different things. Restore skipped earlier pairs to pay
the seven-line term. Restore skipped earlier survivor
classes to compare the companion distributions.

A [direct countertest](../checks/defect_tests.py)
checks why independence from each of the remaining pairs
and the table separately would be insufficient.

## Changing the support

One may also choose an unobserved label J from A before
orienting, or equivalently prepare a mixture by its marginal.
For any actual kernels,

```math
Y\le𝔼_J Y_J+I(X;J\mid E,F),
```

with equality when $`Y_J`$ uses those very kernels. The last
cost is at most $`H(J\mid E)`$ and at most $`H(J)`$.
Conditional on J we may relabel each position differently
and apply the preceding estimates to the resulting laws.
The reveal is an entropy calculation only.

For example, use one of ten choices of missing edge across
the entire word, equiprobably. The one-position law is
uniform on all ten pairs by symmetry. The preparation is
highly dependent. This costs at most $`\ln10`$ per bank,
and the limiting conclusion is unchanged. One may even
use independent choices of missing edge in groups of
33,000 positions. Correlations within each group persist.
The entropy charge divided by length tends to at most
$`\ln(10)/33000`$ as the number of full groups grows.

For an actual HH edge reveal the pattern of such defects
in the proof. At a defect the loss identifies the survivor,
so the flag contributes zero to the conditional score once
the pattern is given. Fix also the losses on the defects.
They are already in the entropy conditioning. On the
remaining bank the first kernel simply has some arguments
fixed, its columns still sum to one, and Alice may keep
the entire reply. Dropping any unnecessary reply labels
can only raise this upper bound. Apply the comparison
on the remaining positions with their actual conditional
law. No divergence from a zero reference probability
is used. For a mean defect fraction r the pattern costs
at most $`nh(r)`$ by subadditivity and concavity.

Thus one may introduce the missing edge with independent
probability $`5\cdot10^{-6}`$ at each position, retaining the original
nine-edge law otherwise. Every pair word now has positive
probability. The pattern costs less than .00006604 nats
per position. The number of defects can diverge. The same
comparison permits varying and dependent patterns under
this mean bound when conditional ordinary positions have
the reference class law and independent table. Larger
changes require the actual costs. For example the
[one-percent law](combined.md) has an extensive pattern
cost under that shortcut. It requires a different argument
or a direct test of the instrument.

One can save more by paying only $`H(J\mid E)`$. In the
nominal nondefect case, a high loss at position i has
probability $`v_i=.4+.6r_i`$ for defect probability $`r_i`$.
A low loss rules out a defect there. Conditional
subadditivity and concavity of the entropy perspective
bound the mean pattern cost by $`v h(r/v)`$ with
$`v=.4+.6r`$. Thus a mean defect fraction of .0000064 still
passes. [The directed check](../checks/prefix_slack.py)
allows for zero yield on those flags as well as the
uncertain defect locations.

## Positive support and exactly uniform survivors

A more demanding perturbation keeps both site marginals
uniform. Use independent edges with respective **individual**
probabilities

```math
d,\quad (.4-d)/3,\quad (.2+d)/3
```

on HH, HL and LL. At $`d=.000003`$, every edge is positive,
and every ordered report still falls short of c by more than
.00000499 nats per flag. This is the same family as the
one-percent [opposing test](combined.md), at a much smaller
positive value of d.

Reveal the HH pattern in the proof and apply the argument
to the remaining ordinary positions. There the H row is
unchanged. The low-to-high entries of K have factor
$`1-2.5d`$ and the low-to-low entries factor $`1+5d`$.
For $`t=d/(1-d)`$ the high survivor mass changes in absolute
value by $`.6t`$ and the ordinary edge divergence per position
is at most $`9t^2`$ by chi-square, comparing the two mixed
edge masses $`(.8-2d)/(1-d)`$ and .8. Keep the independent
uniform table. Use the following sharper estimates in
place of the total variation bounds.

* The early class cost plus orientation entropy increases
  by at most $`5d`$ times its reference upper bound. Indeed
  the weighted binary entropy on an edge is homogeneous
  and nondecreasing in its two weights, and all the
  prediction costs are nonnegative. The early estimate
  before restoring names bounds the reference expression
  by $`\ln5+\epsilon c+.004< 1.62`$, even retaining the
  seven-line compensation in its original role. For
  the late estimate all directed costs are nonnegative.
  The certificate gives
  $`q\cdot\beta\le\ln4+\epsilon c+.0315+.0034< 1.62`$.
  Thus either comparison costs at most $`5d(1.62)`$ extra.
* At an erasure replacement put $`x=ℳ v`$ for
  the pair law from the reference rows. Independence
  gives $`(1-2.5d)x\le y\le(1+5d)x`$ for the actual law.
  Each ratio $`x_j/p_j`$ is at most $`5/2`$ by the two
  endpoint weights. Subtract the divergences and drop
  $`D(y\Vert x)`$ to get

```math
D(x\Vert p)-D(y\Vert p)
   \le\sum_j(x_j-y_j)\ln(x_j/p_j).
```

  Positive logarithms cost at most $`2.5d\ln(5/2)`$.
  Negative ones cost at most $`5d/\exp(1)`$ by maximizing
  $`-u\ln u`$ and averaging with weights p. Terms with
  zero x have zero y.

Consequently in the ordinary bank take

```math
\begin{aligned}
 B_*={}&1.085(9t^2)+.006t\\
 &+d[8.1+2.5\ln(5/2)+5/2.7].
 \end{aligned}
```

Including the pattern costs at most $`h(d)`$ per original
position. The [rational calculation](../checks/site_rates.py) checks

```math
\begin{aligned}
&(1-d)\frac{.00009267665-B_*}{1.2886} \\
&\quad+dc-h(d)>.00000499 .
\end{aligned}
```

This is a direct test across a change of support. It
does not extrapolate to the entire segment of balanced
laws.

## Why five individual classes still require a new comparison

For the ten uniform pairs take a real report of whether
the survivor is site 0. On a pair containing 0, isolate
0. On any other pair take a uniform straddling division
of the four nonzero sites into two and two, putting 0 in
the larger part. The exact test is in [the same program](../checks/site_rates.py).
Given a negative report q is uniform on four sites.
With probability $`1/4`$ the loss is 0, leaving four choices.
Otherwise two remain. The orientation entropy given the
pair is $`3\ln2/4`$. Hence $`H(q)-Y_i-T_i=0`$ on this
observation and $`Y_i=5\ln2/4`$. At the other observation
both entropies vanish. Uniformly permute the singled-out
site before measurement to remove any fixed linear site bias
on average at the negative observation. Then even
$`\epsilon(c-5\ln2/4)<.000178`$ cannot supply the late
price .000895 there by itself.

The actual average score is only $`\ln2`$. The first-report
information is $`h(1/5)-.4\ln2>.22`$ nats. This checks the
failure of extending the local entropy test without an
additional charge. Earlier [uniform-input results](fresh.md)
still apply to the whole protocol. The [general comparison](site-gap.md)
works without fixing this graph but gives a smaller gap.
