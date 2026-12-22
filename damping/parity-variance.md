# Averaging the cuts before taking the square

[Hidden parity](hidden-parity.md) · [Amplitude damping](README.md) ·
[Reproduction](../checks/README.md#feedback)

At each report s use the templates t from
[the two bounds](parity-measurement.md#which-law-chooses-the-cuts).
A template is a reply with the [marks](parity-prices.md). Its
cut at position i has smaller side $`T_i`$ of size one or two.
For any such side T of size k put

```math
 v_T=\mathbf1_T-(k/5)\mathbf1,\qquad
 L_T(ab)=v_T(a)+v_T(b).
```

Use a polynomial of degree at most four and its mean,

```math
 h_t(A)=\sum_{1\le |I|\le4}w_{t,I}\prod_{i\in I}L_{T_i}(A_i),
 \qquad h_s(A)=\mathrm E_t h_t(A).
```

The [integer coefficients](../checks/feedback/parity.json)
are in units of $`10^{-9}`$. In each of the fifteen rows take
the counts in I of unmarked singleton, two-site and marked
singleton small sides in that order. List all feasible triples
of total one through four in ascending lexicographic order.
Each coefficient applies to **every** subset with those counts.
For example, in the first parity row all cuts have two-site
small sides. Every single position gets weight $`-.032036292`$
and every pair $`-.038152942`$.

## The exponential bound

The possible local L values are $`-.4,.6`$ for k one and
$`-.8,.2,1.2`$ for k two. Enumerating their counts within the
three groups gives 798 patterns across the rows of each table.
The verified maxima also bound the average $`h_s`$.

| Table | Maximum | Conservative $`\beta`$ | Sharper $`\beta`$ |
| --- | ---: | ---: | ---: |
| `parity` | .240000023344 | .55 | .54252 |
| `holes` for the shortfall | .2500001652 | .55 | .544407 |

The ratio $`(e^h-1-h)/h^2=\int_0^1(1-u)e^{uh}\,du`$ is
increasing, with the integral giving its value at zero. Testing
the maximum gives $`e^h\le1+h+\beta h^2`$ throughout each range.
It remains to find a cost $`V_t`$ per template such that

```math
 \beta\,\mathrm E_p h_s(A)^2\le\mathrm E_t V_t
```

for $`p=\tau`$ in the parity case and $`p=\rho`$ in the
shortfall case. Each has uniform four-edge marginals and
therefore $`\mathrm E_p h_s=0`$.

## The part from uniform edges

All moments needed here are fixed by the mixed distributions
$`(A_I,X_{-I})`$ at size four. Smaller tests follow by
orienting extra edges. In a product indexed by I and J keep
the edges on the intersection. At every position used just
once replace L by twice the centered indicator of its survivor.
This preserves the expectation by the independent orientation
coins. Thus $`\rho`$ gives exactly the same second moment as
independent uniform edges. At $`\tau`$ we can compute using
the specified parity mixture.

Under independent uniform edges distinct subsets are orthogonal.
On the same edge, sampling two distinct names gives
$`\mathrm E L_T L_{T'}=(3/10)v_T\cdot v_{T'}`$. Write

```math
 U_T=\sqrt{3/10}\,v_T,\quad
 b_k=\|U_T\|^2,\quad (b_1,b_2)=(.24,.36).
```

The contribution from I before multiplying by $`\beta`$ is

```math
 \left\|\mathrm E_t w_{t,I}\bigotimes_{i\in I}U_{T_i}\right\|^2 .
```

For each I charge the template
$`\beta w_{t,I}^2\prod_{i\in I}b_{k_i}`$ times a multiplier.
Put $`c_1=5/8,\ c_2=9/10,\ C_I=\prod_{i\in I}c_{k_i}`$.
The basic multiplier is $`C_I`$ for parity and
$`\alpha C_I+1-\alpha+\epsilon`$ for the shortfall.

To prove this, expand the square with two independent templates.
Normalize each U and absorb its length into the coefficient a.
With u singleton cuts on I, use a prime for the second template
and $`\eta=4/\sqrt6`$. Apply

```math
 2|aa'|\le a^2\eta^{u'-u}+(a')^2\eta^{u-u'} .
```

By symmetry it suffices to bound the mean product of absolute
normalized inner products times $`\eta^{u'-u}`$ at the first
template fixed. The second cut must separate its own fresh
edge. Maximize independently on each edge using
$`v_T\cdot v_{T'}=|T\cap T'|-kk'/5`$. Including the weight
ratio, the maxima and their means are

| First k | Edge meets T | Edge misses T | Uniform mean |
| ---: | ---: | ---: | ---: |
| 1 | 1 | $`3/8`$ | $`5/8`$ |
| 2 | 1 | $`2/3`$ | $`9/10`$ |

The template edges on I are independent uniform for parity.
For the shortfall their law comes from $`\pi`$. Bound this by
$`\alpha\rho+(\pi-\alpha\rho)_+`$. The last measure has mass
$`1-\alpha+\epsilon`$, and the product never exceeds one.
This proves both multipliers.

## A tighter bound on a single position

All one-position coefficients are nonpositive. Use the following
replacement multipliers $`(f_1,f_2)`$ when indicated.

| Case | Conservative | Sharper |
| --- | --- | --- |
| Parity | $`(326/555,435/555)`$ | $`(.59181,.770)`$ |
| Shortfall | basic multiplier | $`(.68723,.855)`$ |

Take the norm by testing the negative of the mean vector on
centered unit vectors z. Replace negative dot products with
zero and use weighted Cauchy. The required second factor is

```math
 \mathrm E_{B_i}\max_{T\text{ separating }B_i}
 \frac{(z\cdot v_T)_+^2}{\|v_T\|^2 f_k}\le1 .
```

Sort z decreasingly. At edge $`i < j`$ the largest unsquared
dot product at each size takes i, adding the first name outside
the edge for size two. The ten edges now form five groups
of sizes 1, 3, 3, 2 and 1. In the shortfall case take
$`\alpha`$ times the uniform average plus $`1-\alpha+\epsilon`$
times the global maximum. Its choices, the first name or the
first two, already occur in one group.

For each of the 32 choices of size across groups, drop the
positive part **after** selecting the maximizing size, increasing
the expression. Each resulting form is a weighted sum of
projectors $`v_T v_T^\top/\|v_T\|^2`$ divided by $`f_k`$.
The checker verifies positive pivots of identity minus each
form by rational elimination. For either shortfall allowance
insert its upper bound on $`\epsilon`$. The matrices are affine
in $`\alpha`$, so the two endpoints suffice.

## Complementary groups of four

For a parity component take density $`1+\prod_i\sigma_i(A_i)`$
with five signs of each kind at every position. Only products
covering all eight positions can change the second moment.
They must be complementary quartics. Put

```math
 a_I=\mathrm E_t w_{t,I}
      \prod_{i\in I}\mathrm E_{\mathrm{edge}}\sigma_i L_{T_i}.
```

The extra term is $`\sum_{|I|=4}a_I a_{I^c}\le\sum_{|I|=4}a_I^2`$,
counting ordered complements. At a single position let
$`D_x=\deg_+(x)-2`$, using the graph of positive edges. Then
$`\mathrm E_{\mathrm{edge}}\sigma L_T=\sum_{x\in T} D_x/5`$.
In U coordinates this functional has squared norm
$`(2/15)\sum_x D_x^2\le4/5`$. Thus each square costs at most
$`(4/5)^4`$ times its ordinary squared norm.

For the sharper estimate apply weighted Cauchy directly to
$`a_I`$. The first factor in the bound for its square is
$`\mathrm E_t w_{t,I}^2 C_I\prod_{i\in I} b_{k_i}`$.
The second is bounded by a product of four independent
uniform edge averages, each at most

```math
 \mathrm E_{\mathrm{edge}}\max_{T\text{ separating the edge}}
 \frac{(\sum_{x\in T}D_x)^2}{25 b_k c_k}\le\frac{1418}{2025}.
```

The checker enumerates the 252 graphs for both inequalities.
Thus multiply the ordinary parity cost on quartics by
$`1+(4/5)^4`$ or $`1+(1418/2025)^4`$, respectively. Sum all
charges to obtain $`V_t`$. These bounds hold component by
component with the same template law. We now
[keep the signed contribution in the linear term](parity-checks.md).
