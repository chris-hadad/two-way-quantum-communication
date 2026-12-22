# How the first message pays for a random prefix

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Use the [class and site notation](five-names.md). We first prove
an inequality on four classes. This is enough even if the
two names in H have arbitrary correlations across time,
provided the representative table is independent of the
class edges. The within-class entropy and original name likelihoods enter the proof separately.

## Replacing a pair by an occasional survivor

First take a sampling fraction of .095. Later we will
increase it to .16 with a correction depending on the first
likelihood. Use the original constants until that change.

Give the survivor class any law f. Draw a companion from
K and forget the orientation. Call the resulting edge law
$`ℳ f`$. We use

```math
D(ℳ f\Vert p)\ge .095\, D(f\Vert\pi).
```

Here D is relative entropy in nats. Let $`s=f_0`$, let Q
be the conditional law on the three L sites and let U
be uniform on them. At $`s=1`$ use arbitrary Q. The total
probability of a mixed edge is $`m=(2+s)/3`$. Given that
edge type, its low name has law
$`U+[2(1-s)/(3m)]\,(Q-U)`$. At LL, the missing L name has
law $`U-(Q-U)/2`$. These two descriptions retain the entire
class edge.

For a likelihood ratio bounded above by $`b>1`$, divergence
lies between $`a_b\chi^2`$ and $`\chi^2`$ where
$`a_b=(b\ln b-b+1)/(b-1)^2`$. Indeed
$`(x\ln x-x+1)/(x-1)^2`$ is decreasing. It is the integral
of $`(1-t)/(1+t(x-1))`$ from zero to one. The ratios of
the two laws just found relative to U are at most 3 and
$`3/2`$, respectively. Hence, writing k for binary divergence,

```math
\begin{aligned}
&D(ℳ f\Vert p) \\
&\quad\ge k(m,4/5)+(1-s)b(s)D(Q\Vert U), \\
&b(s)=\frac{4(1-s)a_3}{3(2+s)}+\frac{a_{3/2}}{12}.
\end{aligned}
```

Put $`\rho=.095`$ and $`g(s)=k(m,4/5)-\rho k(s,2/5)`$.
This has a stationary zero at $`2/5`$ and

```math
g''(s)=\frac{s/(2+s)-\rho}{s(1-s)} .
```

It is concave up to $`2\rho/(1-\rho)`$ and convex after
that. Since $`g(0)>0`$, it is nonnegative throughout and
increases from $`2/5`$ to one. The function b decreases.
The [rational tests](../checks/sample_edges.py) check

```math
\begin{aligned}
 b(.63)&>\rho,\\
 g(.63)&>.37(\rho-b(.75))_+\ln3,\\
 g(.75)&>.25\rho\ln3.
 \end{aligned}
```

The three successive intervals therefore cover the required
cost $`(1-s)(\rho-b(s))_+D(Q\Vert U)`$. This proves the
inequality, including the boundary. The posterior concentrated
uniformly on the L sites has ratio just under .09539.
Increasing the sampling probability substantially needs
more information.

For independent reference class edges, condition on the
whole representative table N. The class survivors U are
still independent with law $`\pi`$. Given them the original
class pairs B are independent outputs of $`ℳ`$,
and S is a report on the survivor word with the names
supplied by N. Replace each pair output in turn by an
independent erasure observation revealing its survivor
with probability $`\rho`$. Conditional on N and all the
other outputs of this hybrid, the current survivor is
still nominal before S. Apply the inequality to its law
given also S and average. Each replacement can only
decrease the mutual information with S given N.

After all replacements the selected positions are an
independent random subset. Generate it by taking a uniform
order and an independent binomial prefix length as in
[the comparison](five-names.md#how-the-two-estimates-combine).
Given N, expanding in this order gives the divergence
sum for class predictions from $`S,N,U_{< i}`$. Forgetting
everything except $`Z=(S,X_{< i})`$ can only lower it by
convexity. Finally

```math
\begin{aligned}
\sum_{\mathrm{early}}𝔼 D(q\Vert\pi)&\le I(B;S\mid N) \\
&\le I(A,N;S) \\
&=I(A;S).
\end{aligned}
```

The last equality uses conditional independence of the
completion and the report given A. No shared randomness
or side information for either laboratory was introduced.

## Eighty linear tests

For a candidate subset of low classes use uniform
prediction. For H and j lows give H probability $`\theta_j`$
and distribute the rest uniformly, with

```math
\theta_0=1,\quad\theta_1=.66870361,\quad
 \theta_2=.50806140 .
```

Sort the low classes by decreasing f. This sorting is
only for the proof. The prediction is symmetric in
those three names. The [common-cut formula](five-names.md#predicting-the-survivor-on-a-cut)
bounds the cost beyond the names by the sum of six maxima.

* On mixed edge $`0i`$, choose j of the two other lows
  to join H. The charge is
  $`-(f_0/3)\ln\theta_j+(2f_i/3)\ln(3-j)`$.
  The best j can be taken nondecreasing in i since
  its slope in $`f_i`$ decreases with j. This gives ten
  triples of choices, allowing ties.
* On a low edge $`ij`$, $`i< j`$, give the larger cost to
  the larger mass. With the two remaining classes together
  the charge is $`f_i\ln(2/(1-\theta_2))/6`$. Apart it
  is $`[-f_i\ln(1-\theta_1)+f_j\ln 2]/6`$. This uses
  $`\theta_1\ge1/2`$. There are eight triples of choices.

For each of the 80 linear forms B so obtained,
[the verifier](../checks/sample_edges.py) proves for
all f, with $`b_0=.00989468`$,

```math
\begin{aligned}
 T(f)&+(1+\epsilon)B(f)+\sum_u f_u\ln\pi_u\\
 &+\epsilon f_0\ln2+b_0(f_0-2/5)\\
 &\le\epsilon c-.0021488 .
 \end{aligned}
```

Here $`T(f)`$ sums the six weighted binary entropies.
To check this, take a positive integer vector w. Predict
the two orientations on edge uv proportionally to
$`w_u K_{uv},w_v K_{vu}`$. Cross entropy gives a linear
upper bound on $`T(f)`$. The four coefficient tests use
rational intervals from the odd series for the logarithm.
A floating fit only suggests w.

Average f at Z. Use $`M\le q_0\ln2`$ and
$`H(q)+D(q\Vert\pi)=-\sum q_u\ln\pi_u`$.
Thus the forward cost $`D_i^*`$ is at most

```math
\epsilon c-.0021488-b_0(q_0-2/5)+D(q\Vert\pi).
```

The linear term averages to zero on each early position
and the random prefix is paid by the first report. This
proves the early estimate. The [companion matrix and name law](five-names.md#the-observers)
matter at both steps.

## Raising the sampling fraction to .16

There is more room in those 80 tests exactly where the
erasure comparison is most expensive. Define the convex
function $`P(s)=\max (a-bs)`$ over these seven lines.

| a | b |
| ---: | ---: |
| .208 | 1 |
| .08 | .3 |
| .03 | .1 |
| .01575 | .05 |
| .00674 | .02 |
| .00366 | .01 |
| 0 | 0 |

[Checking the tests](../checks/prefix_slack.py)
by these seven choices shows that the early upper bound
on $`D_i^*`$ still holds after adding the conditional mean of
$`P(f_0)`$ to its left side. Add $`a-bf_0`$ **before** taking
the entropy tangent. This is an improvement at observations
with very little high mass. It is free to take the maximum
afterwards because each of the 560 inequalities holds on
the full simplex.

Set $`\rho=.16`$ for the rest of the proof. For any class
survivor law v we need only

```math
D(ℳ v\Vert p)/\rho
 \ge D(v\Vert\pi)-P(v_0).
```

Here is a reduction to one variable. Keep the mixed edge
mass m, high mass s and conditional low law Q from before.
Write $`z=2(1-s)/(2+s)`$ and $`\chi^2=\chi^2(Q\Vert U)`$.
In the mixed edge the low marginal has likelihood ratio
at most $`1+2z`$. Therefore

```math
\begin{aligned}
 D(ℳ v\Vert p)&\ge k(m,4/5)
       +(1-s)B(s)\chi^2,\\
 B(s)&=\tfrac23 z a_{1+2z}+a_{3/2}/12.
 \end{aligned}
```

B decreases in s. Indeed $`z a_{1+2z}`$ is increasing in z
by the secant slopes of $`x\ln x-x+1`$ at one.
For any $`b\ge0`$ on three letters,

```math
\begin{aligned}
&D(Q\Vert U)-b\chi^2\\ &\le\max\{0,\ln(3/2)-b/2,\ln3-2b\}.
\end{aligned}
```

To prove this minimize $`H(Q)+3b\sum Q_j^2`$. For two distinct
positive entries $`x< y`$ vary x at fixed sum. The derivative
divided by $`y-x`$ is $`\ln(y/x)/(y-x)-6b`$. It strictly
decreases toward equality by the series for the inverse
hyperbolic tangent with argument $`(y-x)/(y+x)`$.
An unequal stationary pair cannot be a minimum. The three
uniform supports give exactly the displayed options.

For $`s\le.5`$ we have $`B(s)/\rho>5/6`$, so this maximum
is zero. It remains to bound

```math
g_\rho(s)=k((2+s)/3,4/5)/\rho-k(s,2/5)
```

below by $`-P(s)`$. Its second derivative changes sign
from negative to positive at $`2\rho/(1-\rho)`$, after
the last breakpoint and before .4. On the convex part
its stationary value at .4 is zero. On the concave part
check zero and the six breakpoints. Between them use
concavity on each segment. For $`s\ge.5`$ the gap increases.
On each interval $`[u,v]`$ of width .002 from .5 to 1,
take $`g_\rho(u)`$ and bound the required payment above
by $`1-u`$ times the three-way maximum with $`b=B(v)/\rho`$.
The [arithmetic](../checks/site_rates.py) checks these inequalities with
rational enclosures. The [other check](../checks/prefix_slack.py)
uses three affine bounds on the divergence instead.

### Matching the two orders

Start with a uniform order and select each position
independently with probability .16. In that first order
replace the pair channels one by one. At i the other
observations are the selected earlier survivors and all
later pairs, plus N and S. Let v be the posterior
survivor class law there. The excess of the new divergence
increment over the old one is at most $`\rho P(v_0)`$.
The current selection coin is still independent of these
data. Thus this excess in expectation is covered by
charging $`P(v_0)`$ on **selected** positions.

Now put the selected positions first, preserving the order
inside each part, and run the entropy chains in that order.
At a selected i the fine observation defining f adds the
skipped earlier pairs and retains all observations used
for v. Hence v is the conditional mean of f and
$`P(v_0)`$ costs at most the conditional mean of $`P(f_0)`$.
The 560 tests pay it. The early contribution still costs
at most $`a_0+\rho n(\epsilon c-.0021488)`$ in expectation.
This does not assert an erasure comparison at .16 without
the compensating price. The all-low posterior already
contradicts that assertion.
