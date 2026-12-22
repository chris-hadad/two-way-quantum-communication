# A hidden parity can rule out a survivor word

[Amplitude damping](README.md) · [The experiment](first-tests.md) ·
[Reproduction](../checks/README.md#feedback)

Can a dependence that vanishes on **every seven of eight blocks**
help a measurement on all eight? Here is a case where it changes
even which signals can arrive. We show that neither of two
channel codes reaches the leading rate of three rails on the
preparations below, however many finite answers Bob can give.

Each saved block has five sites and two occupied sites, an
unordered pair called an edge. One endpoint survives, chosen
fairly. For an example, label the sites 0 through 4. Give a
plus sign to the four edges touching 0 and the edge 12, and a
minus sign to the other five. Prepare uniformly on the 50 million
edge words with an **odd** number of minus signs. Every seven
edges are independent and uniform. Yet the survivor word of eight
zeros is impossible. All edges that could produce it have plus signs.

The signs specify a single distribution of squared amplitudes.
Neither party gets a list of signs. The result also allows different
splits into five and five at different positions, either parity,
and hidden mixtures of these preparations.

## The comparison

In the [ordered measurement](first-tests.md#which-measurement-is-being-tested)
let A be the eight edges with joint law $`\pi`$, X the survivors
and E the opposite endpoints lost to the environment. Bob gives
a finite stochastic report S on X. Alice gives a finite stochastic
reply R on A and S choosing a cut separating the endpoints of
every edge. Both measurements can act jointly across positions.
Use the entropy and deficit in nats per bank of eight,

```math
 Y=H(X\mid E,S,R),\qquad \Delta=8\ln(5/2)-Y .
```

A tie in either construction requires

```math
 \Delta\le \frac86\ln\frac{15625}{15552} < .006243930540 .
```

The following are **strict lower bounds** on the deficit. Each
column is a separate calculation using the same coefficients.
The last column retains more information about the signs and
bounds the quadratic cost more closely.

| Preparation | Conservative | Sharper |
| --- | ---: | ---: |
| Hidden parity mixtures | .00637090486 | .00642811625 |
| Shortfall at most $`.00010+.0114(\alpha-.77)`$ | .00625851088 | .00634175422 |
| Shortfall at most $`.00008+.0066(\alpha-.77)`$ | .00626558817 | .00634872111 |

**Hidden parity.** Write $`P_0`$ for independent uniform edges.
Use any convex mixture of laws of density

```math
 1+\theta\prod_{i=1}^8 f_i(A_i)
```

relative to $`P_0`$, where $`|\theta|\le1`$ and each function
has uniform edge mean zero and values in $`[-1,1]`$. In fact
these are precisely mixtures of the five-plus, five-minus
examples with either parity. The extreme points of the mean-zero
slice of the ten-dimensional box have five of each sign. Two
interior entries allow opposite adjustments, and a single
interior entry cannot cancel nine signs. Expand the eight
convex combinations separately and mix the two parities to
give the desired $`\theta`$.

It suffices that a law $`\tau`$ agree with **one such mixture**
in each mixed distribution

```math
 (A_I,X_{-I}),\qquad |I|=4 ,
```

where the other four letters of X are sampled by fair independent
orientations. If the actual input satisfies $`\pi\ge\gamma\tau`$
pointwise, $`0 < \gamma\le1`$, multiply both bounds in the first
row by $`\gamma`$. Thus even 1.9 percent arbitrary replacement
still excludes the tie. Without replacement take $`\pi=\tau`$.

**Shortfall from a reference law.** Here assume a law $`\rho`$
makes each of the four-edge mixed distributions above jointly
uniform on $`10^4 5^4`$ values. For some $`.77\le\alpha\le1`$
use the shortfall

```math
 \epsilon=\sum_a(\alpha\rho(a)-\pi(a))_+ .
```

At $`\alpha=.77`$ the wider allowance is .00010, even though
23 percent of the preparation can already be arbitrary. At
$`\alpha=1`$ it allows total variation up to .002722.
For example, start at $`P_0`$, delete all edge words capable
of producing any of four specified survivor words, then
renormalize. The deleted mass is at most
$`4(2/5)^8=.00262144`$. Even deleting just one such set rules
out domination of a positive multiple of **any** law with
uniform survivors.

## Rates per use

With survival probability v and $`y=Y/(8\ln2)`$ ebits per
saved block, the [two rates](experiment.md#rates-and-resources)
are

```math
\begin{aligned}
 R_5(v)&=\frac{2v(1-v)y+v^2\log_2 10}{5},\\
 R_8(v)&=\frac{3v(1-v)^2}{8}
 \left(\frac{\log_2 3}{3}+\frac{2y}{3}\right).
\end{aligned}
```

The first counts vacuum at zero and two survivors at rank ten.
The second splits a one-count event on eight sites between
a perfect qutrit and the five-site block, with probabilities
one third and two thirds. Other counts earn zero there. The
slopes $`2y/5`$ and $`\log_2(3)/8+y/4`$ can match
$`\log_2(3)/3`$ only at $`y\ge5\log_2(3)/6`$, giving the
deficit test above. Use the actual branch weights, conditioning
on public preparation settings. Collect complete banks at fixed
interior v before taking the high-loss limit.

The bounds leave open arbitrary eight-edge preparations in this
order. The argument does not cover every joint law with
uniform independent edges on each seven positions. No conclusion
about optimality at fixed v or unrestricted two-way capacity
follows.

## How the proof handles a missing word

The first report costs information about A. The cuts also
constrain where that information can go. The proof averages
two bounds on the same deficit. It evaluates the first one on
**every** test word by summing incident edges, so a missing
word contributes zero to that sum. Dividing by its physical
probability would fail.

1. [The two bounds](parity-measurement.md) keep the actual
   measurement, including unused columns and rejected outcomes.
2. [Orientation prices](parity-prices.md) use one pair law
   through all 256 orientations of a reply.
3. [Averaging the cuts](parity-variance.md) bounds the quadratic
   cost, including a term coupling complementary groups of four.
4. [The signed sum and the shortfall](parity-checks.md) give
   the final inequalities and the finite arithmetic behind the table.
