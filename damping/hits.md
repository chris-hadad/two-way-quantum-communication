# A single-hit inequality suffices

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

The comparison works after summing over the original losses. At
one fixed loss a price reduction used below can fail. Keep both
the diagonal products and the subtracted positive parts in
[the crossed charge](unequal.md#a-price-that-depends-on-order) until the summation.

## Statement

Use unnormalized nonnegative local weights on the original pair
of successes and natural logarithms. Write $`S=(S_1,S_2)`$ for
Alice's grid, $`x=(i,j)`$ for Bob's cell, $`I_1,I_2`$ for the
incidences and $`x\in S`$ for both. Set

```math
s_S=\sum_{x\in S}\beta_x,\qquad
 p=\sum_S\alpha_S s_S,\qquad
 F=\sum_{S,x}\alpha_S\beta_x(I_1+I_2).
```

Use the price

```math
P=a\|\alpha\|_1\|\beta\|_1+bp+cF+\sum_l L_l G_l ,
```

where each $`G_l`$ has either orientation of (3) in the weighted proof, its
own $`k_l\ge1`$ and $`L_l\ge0`$. Assume

```math
a+\sum_l L_l\ge0,\qquad
 a+c-\sum_l L_l(k_l-1)\ge0. \quad\text{(1)}
```

For the [weighted proof](unequal.md) these numbers
are $`0.1519`$ and $`0.03628`$ respectively. The reduction
also allows either orientation alone.

Fix a loss $`e`$ and an arbitrary subset of its free cells,
those outside both lost sets. Support Alice on $`e\cup x`$
and Bob on $`x`$ for those cells, with arbitrary nonnegative
weights. The only possible matches are equal cells. Suppose
for every such single-hit graph

```math
P\ \ge\ p H\big((\alpha_{e\cup x}\beta_x/p)_x\big). \quad\text{(2)}
```

At zero mass take the right side to be zero. Then for
**all** original weights, on the law proportional to
$`\alpha_S\beta_x`$ on the incidences with $`E=S\setminus x`$,

```math
P\ \ge\ p[H(X\mid E)-H(X\mid S)]_+. \quad\text{(3)}
```

The constants are unchanged. The converse follows by restriction.
This is conditional on (2). It does not assert that any particular
choice of constants passes (2). It suffices to check (2) with
both weights positive throughout the chosen graph. Approximate
zeros by positive weights and use continuity, including at $`p=0`$
by the bound $`p\,\ln\,36`$.

## Random subsets at each loss

For each $`e`$ and each free $`x`$ let $`S=e\cup x`$, $`t_x=\beta_x`$.
Independently keep the cell with probability $`t_x/s_S`$, taken
as zero if $`s_S=0`$. On this random graph put weights

```math
\alpha'_{S}=\alpha_S B_x,\qquad
 \beta'_x=s_S B_x,\qquad B_x=\mathbf{1}_{\{x\text{ kept}\}},
```

and use zero elsewhere. These are auxiliary laws in the proof.
No laboratory receives the loss or performs this randomization.
Write $`\mathrm{𝔼}_e`$ for expectation over the graph at $`e`$.

Put $`m_x=\alpha_S t_x`$, $`m'_x=\alpha_S s_S B_x`$ and
$`p_e=\sum_x m_x`$, $`p'=\sum_x m'_x`$. The means are $`m_x,p_e`$.
By convexity of $`u\,\ln\,u`$,

```math
\mathrm{𝔼}_e[p'H(m'/p')]
 \ \ge\ p_e H(m/p_e)+\sum_x m_x\,\ln(t_x/s_S). \quad\text{(4)}
```

Indeed the first term before taking expectation is $`p'\ln\,p'`$,
and $`\mathrm{𝔼}_e[m'_x\,\ln\,m'_x]=m_x\,\ln(\alpha_S s_S)`$ on
positive histories. Use zero for null contributions. Summing
the right side gives precisely the original signed score times
$`p`$. The left side is also nonnegative.

## Paying for the random graphs

For the orientation indexed by a first-axis triple $`T`$ and
second-axis site $`j`$, write $`A=\alpha(S_1=T)`$,
$`Q=\alpha(S_1=T,j\in S_2)`$, $`C=\beta(X_2=j)`$ and
$`V=\beta(X_1\in T,X_2=j)`$. For this threshold put $`K=k-1`$.
Then

```math
G_k=\sum_{S,y}\alpha_S\beta_y(1-kI_1)(1-kI_2)-R_k,
 \qquad R_k=\sum_{T,j}(kQ-A)_+(kV-C)_+ . \quad\text{(5)}
```

An individual pair in the bilinear part of $`P`$ has the
coefficients in (1) for zero and one incidence respectively.
On a match its coefficient is $`a+b+2c+\sum_l L_l(k_l-1)^2`$.

For each fixed pair $`(S,y)`$ with $`y\in S`$, only the loss
$`S\setminus y`$ makes $`y`$ free while representing $`S`$. The mean
of its random product is exactly $`\alpha_S\beta_y`$. For
$`y\notin S`$ the representing cell $`x`$ differs from $`y`$.
If $`y`$ is free, independence gives mean
$`\alpha_S(\beta_x/s_S)\beta_y`$. Otherwise the random product
is zero. Summing over $`x\in S`$ gives at most
$`\alpha_S\beta_y`$. Thus the summed expected bilinear part is
at most the original one, by (1).

The essential remaining inequality runs in the other direction,

```math
\sum_e\mathrm{𝔼}_e R_k(\alpha',\beta')\ \ge\
 R_k(\alpha,\beta). \quad\text{(6)}
```

Prove this for each $`(T,j)`$. The case $`V=0`$ is immediate.
For every $`S=(T,U)`$ with $`j\in U`$ and every $`i\in T`$, put
$`x=(i,j)`$ and take $`e=S\setminus x`$. These losses are distinct
for fixed $`T,j`$, since their two missing labels recover $`i,U`$.
Write $`v_i=\beta_{ij}`$, $`D=C-V`$ and

```math
O_{S,i}=\sum_{m\notin U}
 \alpha_{T,(U\setminus j)\cup m}
 \frac{\beta_{im}}{s_{T,(U\setminus j)\cup m}},
```

with a zero fraction at zero denominator. At this loss $`Q'`$
and $`V'`$ can involve only $`x`$. Conditional on retaining $`x`$,
they equal $`\alpha_S,s_S`$. The random quantities $`A'-Q'`$
and $`C'-V'`$ use other cells of its row and other cells of
its column, respectively. Those sets are disjoint, so the
quantities are independent of each other and of $`B_x`$.
Their means are $`O_{S,i}`$ and $`D`$. In particular **all**
rows outside $`T`$ remain free at column $`j`$.

By convexity of each positive part, this loss therefore
contributes in expectation at least

```math
\frac{v_i}{s_S}(K\alpha_S-O_{S,i})_+(K s_S-D)_+
 \ \ge\
 \frac{v_i}{V}(K\alpha_S-O_{S,i})_+(K V-D)_+. \quad\text{(7)}
```

The inequality uses $`s_S\ge V>0`$ and $`D\ge0`$. At $`v_i=0`$
use the zero lower bound without conditioning. For the other
factor observe that

```math
\sum_{S=(T,U):j\in U}\sum_{i\in T}
       \frac{v_i}{V} O_{S,i}
 \ \le\ \sum_{S=(T,U):j\in U}\sum_{i\in T}O_{S,i}
 \ \le\ A-Q .
```

Indeed each summand on the right before the last inequality
comes from a grid $`(T,U')`$ with $`j\notin U'`$ and a hit
$`(i,m)`$ on it. This choice recovers $`U=(U'\setminus m)\cup j`$.
The fractions over all its hits sum to one or zero.
Since $`\sum_i v_i/V=1`$, summing (7) and using
$`\sum u_+\ge(\sum u)_+`$ yields at least
$`(KQ-(A-Q))_+(K V-D)_+`$. This proves (6), also after
interchanging axes.

Combining the bilinear comparison and (6) gives
$`P\ge\sum_e\mathrm{𝔼}_e P(\alpha',\beta')`$. Apply (2) on
each graph and then (4), retaining the nonnegative lower bound
as well. This proves (3).

The same argument permits different thresholds on the two
factors in (5). Use the corresponding $`K`$ separately in each
positive part and require the bilinear price of each of the two
one-incidence patterns to be nonnegative. An ordered root bound
additionally needs the chosen root crossed charge to be
nonpositive, as in the [order test](unequal.md#a-price-that-depends-on-order). The lifting statement itself uses
neither the root distribution nor an order assumption.

## A stronger comparison fails

For this adverse check only, use $`a=0.132,b=0.9397,c=0.014,L=0.0187`$ and $`k=6.5,6.8,7`$.
Take loss $`67`$ on both axes, unit weights on the eight free
cells of $`\{0,1\}\times\{0,1,2,3\}`$ at Bob and on their
corresponding grids at Alice. Give Bob one further unit at
$`(6,6)`$. All other weights vanish. At this loss the usual
proportional allocation gives Alice $`z_x=1/2`$. The crossed
charges on $`z,\beta`$ vanish for both orientations at all three
thresholds. Every present intersection has both threshold
factors nonpositive, and the remaining intersections have
a zero factor or satisfy the same sign condition.

In the random graph at this loss, each edge is kept with
probability $`1/2`$ with unit Alice weight and Bob weight two.
Each missing cell contributes its row and column product in
the first orientation. Conditional on deletion their means
are $`3/2`$ and one and the quantities are independent. Thus
the expected crossed charge is $`8(1/2)(3/2)=6`$. The other
orientation gives the same number. The bilinear prices agree
in total. In both calculations the total product mass is 36,
the matched mass is 8 and the sum of single incidences is 32.
For the word formed by adding $`(0,0)`$, the proportional
allocation gives $`1/2`$ each at $`(0,0)`$ and $`(6,6)`$.
The random subset at this loss gives expected products
one and zero there. Entrywise preservation of matches
uses the sum over losses. The random graph therefore
costs $`6L=561/5000`$ **more** than the proportional allocation
at this loss. This refutes a loss-by-loss price comparison
for these random graphs. It leaves the actual entropy inequality
undecided at this loss alone. The proof uses all nine losses.

The sign condition for a single incidence matters separately.
At $`k=9`$ the same coefficients give $`a+c-8L< 0`$. With only
one local pair meeting exactly one incidence, the positive-part
target is zero and the full price is negative.

Run the [loss comparison](../checks/hits.py). It checks
2,296 possible subsets on 52 losses using rational arithmetic,
including a light corner, extra hits and unequal thin graphs
in both orientations. It checks the subtracted products
separately and computes the entropy charge directly from
the word and loss spectra. Continue with the [support
cut](unequal.md#first-contact-and-deletion).
