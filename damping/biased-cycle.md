# When a bit stops being enough

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

On two saved five-site flags, biasing a cycle changes how many
answers Bob needs. Give the two directions probabilities $`p`$ and
$`1-p`$. At equal weights a bit is optimal. At **every other interior
weight**, a third answer strictly improves on the best bit, even
when Bob and Alice can both redesign their stochastic rules.

For $`3/10\le p\le7/10`$ the gain in ebits per pair of flags is exactly

```math
 \boxed{\frac{1-h_2(p)}{12}} .
```

Here $`h_2`$ is binary entropy in bits. Adding an independent third
flag as below gives the same gain per triple. At $`p=2/3`$ it is
$`0.006808680495459207\ldots`$. The small size matters. Comparing only
with mergers of the winning measurement would suggest a gain above
a tenth of an ebit.

| Input at two to one | Best bit | Three answers or more |
| --- | ---: | ---: |
| Two flags | 2.21066136 | 2.21747004 |
| With a third flag | 3.50314261 | 3.50995129 |

These are optima on **one preparation** in the
[ordered experiment](counted.md). See [the actual rows](grid-rows.md)
for the sharp tests, erasures, costs and a site-dependent example.
The [three-answer bound](three-reports.md) addresses a different
question with the preparation free.

## The two measurements

Number the colors $`0,1,2`$ with site names $`\{0,1\},\{2,3\},\{4\}`$
respectively. Index a two-letter word by the color missing from it.

```math
 (a_0^+,a_1^+,a_2^+)=(12,20,01).
```

Write $`a_i^-`$ for its reversal. Set $`p_+=p`$ and $`p_-=1-p`$.
Use $`a_i^\sigma`$ as the word of **omitted** colors with probability
$`p_\sigma/3`$. At each position occupy the other two colors, with
independent uniform names. Alice's public permutation filter prepares
this law on 40 pair words for interior p. Both orientations of each
pair still have equal weight. No color or name is read in advance.

Bob's three-answer measurement works as follows.

* On different survivor colors he reports one of them equiprobably.
* On equal colors he reports that color with probability $`1/2`$ and
  each other color with probability $`1/4`$.

On answer s and omission $`a_i^\sigma`$, Alice isolates these colors,
one at each position, from the other two colors.

```math
 r_s(a_i^\sigma)=
 \begin{cases}
 a_i^{-\sigma} & i=s,\\
 a_s^\sigma & i\ne s .
 \end{cases}
```

For example, on answer 0 the omissions $`12,02,10`$ all give reply
$`21`$. At loss $`21`$ the corresponding survivor words are $`00,10,02`$.
Bob reports 0 with probability one half on each. At two to one the
three conditional weights are therefore $`1/2,1/4,1/4`$, leaving
one and a half bits on this color row.

**The competing bit.** Give its first outcome the probabilities
below, indexed by the first and second survivor colors.

```math
 \begin{pmatrix}
 0&0&0\\
 0&1/2&1\\
 0&1&1/2
 \end{pmatrix}
```

On this outcome use reply $`00`$ at missing index 0 and $`r_2`$
at the other two indices. On its complement use $`r_0`$ everywhere.
In both experiments use one positive square root per actual outcome
on each side. On an unsupported pair word Alice can isolate the lesser
endpoint at each position.

## What the names and the third flag add

Use $`F_m`$ for the best color yield with at most m answers. Use
$`F_*`$ when any finite alphabet is allowed. The yields here are in ebits. Logs below are base
two unless written $`\ln`$. The exact named yield is

```math
 Y_m=\frac43+F_m
```

with an additional $`\tfrac12\log 6`$ if the third pair is uniform
across $`01\mid234`$ and independent. With this pair there are 240
supported pair words for interior p.

To see this, put the third survivor first in the chain rule for
$`H(X\mid E,S,R)`$, where X is the survivor, E the loss, S Bob's
answer and R Alice's cut. Its term is at most $`H(X_3\mid E_3)`$,
the stated addend. For the other term both third endpoints and their
order are given. Hold them fixed. Bob's remaining likelihood and
Alice's remaining reply are legal on the first two flags. Forgetting
the third cut can only increase this term. The fixed crossing cut
attains the bound.

Next draw an independent table L of one uniform name per color and
position. Prepare just the pair marginal. With U and V the survivor
and loss colors on the first two flags, the
[name identity](permutations.md#why-splitting-a-color-into-individual-names-cannot-help)
gives

```math
 H(X\mid E,S,R)=H(X\mid U,E)+H(U\mid V,S,R,L)-I(L;S,R\mid E).
```

The first term is $`4/3`$ since each survivor color is marginally
uniform. At fixed L even a cut splitting a color restricts to a cut
isolating one representative. Forget any further distinctions.
This bounds the second term by $`F_m`$. Lifting color rules to unions
of colors attains the bound with zero information penalty.

These restrictions also work with a fixed color likelihood or with
cuts chosen early. Any equality conditions below apply **on each
positive slice**, fixing the table and any third orientation.
For instance, Bob can split answer 0 according to the third survivor's
side and keep Alice's rule. The third loss already specifies this side.
Each new label vanishes on one side and the yield stays unchanged.

## The optimum with any number of answers

For $`0<p<1`$, put

```math
 A_\sigma=\log\frac{p_\sigma+2p_{-\sigma}}{p_\sigma},
 \qquad B_\sigma=\log\frac{2p_\sigma+p_{-\sigma}}{2p_\sigma}.
```

Then

```math
 \boxed{F_3=F_*=\frac14\sum_{\sigma=\pm}p_\sigma
             (A_\sigma+2B_\sigma+1).}
```

**List the ambiguities.** Fix one answer. Write $`d_i,u_i^\sigma`$
for its likelihoods on $`ii,a_i^\sigma`$. For each omission
$`a_i^\sigma`$, write the four reply probabilities as follows.
Take $`i,j,k`$ distinct.

| Probability | Isolated colors |
| --- | --- |
| $`z_i^\sigma`$ | $`ii`$ |
| $`v_i^\sigma`$ | $`a_i^{-\sigma}`$ |
| $`w_{ij}^\sigma`$ | $`a_k^\sigma`$ |
| $`w_{ik}^\sigma`$ | $`a_j^\sigma`$ |

These sum to one even on unused inputs. The same four words are
the possible survivors. Given the omission and survivor the loss
is the remaining color in each coordinate.

Write $`h(x_1,\ldots,x_k)=\sum_{x_i>0} x_i\log(\sum_j x_j/x_i)`$.
Suppress the factor $`1/12`$ for index and orientation. Put
$`a=p_\sigma,\ b=p_{-\sigma}`$. For cut $`a_i^{-\sigma}`$ only
three omissions can contribute. At loss equal to the cut their
payment is

```math
 h(a d_i v_i^\sigma,\ b u_k^{-\sigma}w_{jk}^{-\sigma},
                         \ b u_j^{-\sigma}w_{kj}^{-\sigma}).
```

At loss $`a_j^\sigma`$ it is

```math
 h(a u_k^\sigma v_i^\sigma,\ b d_j w_{jk}^{-\sigma}).
```

Exchange j and k for the third loss with ambiguity. For a diagonal
cut $`ii`$ the only ambiguity is at loss $`ii`$, worth

```math
 h(p_+ u_i^- z_i^+,\ p_- u_i^+ z_i^-).
```

This exhausts the list. Across all cuts the 96 incidences give
six rows of size three, fifteen of size two and 48 singletons.

**Price each row.** Split the three-entry entropy into the first
entry versus the other two, then the uncertainty within those two.
For the first split predict proportions $`a:2b`$. For the two-entry rows
at the same cut predict $`2a:b`$. Cross entropy bounds
entropy above, charging $`A_\sigma`$ to a diagonal survivor from
sign $`\sigma`$ and $`B_\sigma`$ to an off-diagonal one.

For the internal pair and the diagonal-cut row use the
[swapped bound](permutations.md#the-last-eighth-of-a-bit)

```math
 h(fy,gx)\le 2\sqrt{fgxy}\le fx+gy .
```

For the internal pair take $`f=bw_{jk}^{-\sigma}`$,
$`g=bw_{kj}^{-\sigma}`$, $`x=u_j^{-\sigma}`$, $`y=u_k^{-\sigma}`$.
For the diagonal cut use $`f=p_+z_i^+`$, $`g=p_-z_i^-`$,
$`x=u_i^+`$, $`y=u_i^-`$.

Collecting the charges gives a budget per omission and answer of

```math
 p_\sigma\left(A_\sigma d_i+
 B_\sigma\sum_{j\ne i}u_j^\sigma+u_i^\sigma\right).
```

In fact the unused part, divided by $`p_\sigma`$ and suppressing
the sign, is exactly

```math
 A d_i z_i+u_i v_i+B\sum_{j\ne i}u_j(1-v_i-w_{ij}). \quad\text{(1)}
```

For example, the last swapped charge uses $`u_i`$ on the two w
choices and on z, leaving $`u_i v_i`$. All unused parts are
nonnegative. Sum the budgets over answers using the likelihood
column sums, then over omissions, and restore $`1/12`$.

For the three-answer rule, answer i has $`u_j^\sigma=u_k^\sigma=1/2`$,
$`u_i^\sigma=0`$, $`d_i=1/2`$ and $`d_j=d_k=1/4`$.
Both signs use $`v_i=w_{jk}=w_{kj}=1`$. All used forecasts are
exact, the internal pair is balanced and (1) vanishes. For the bit,
the complement is twice the row for answer 0. The first outcome has
$`z_0=v_2=w_{10}=1`$ on both signs. Substitution leaves just one
shortfall. At cut and loss $`00`$ the allowance is one, and the
payment is $`h_2(p)`$. This proves attainment of the claimed bit
value wherever the upper bound below applies.

## Why a biased cycle needs three answers

Equality for one answer already forces its shape. On either sign a
positive $`u_i`$ forces $`v_i=0`$ and $`v_j+w_{ji}=1`$ for each
other j by (1). Three positives are impossible. Two positives
$`u_j,u_k`$ force $`v_i=w_{jk}=w_{kj}=1`$, and the swapped bound
forces equal heights.

A lone positive $`u_i`$ forces $`z_i=1`$ since neither w has a
partner for equality. The diagonal cut now requires a positive
$`u_i^{-\sigma}z_i^{-\sigma}`$, forcing a singleton there too.
Equality in both steps of the swapped bound requires

```math
 p_+u_i^-=p_-u_i^+,\qquad p_+u_i^+=p_-u_i^- .
```

Indeed the square-root bound is strict for unequal positive masses.
Thus singletons require equal sign weights. At biased interior weights
each sign must be covered by equal-height pairs. Their total height
at each missing index must be one half, by the three column sums.
Two answers cannot do this. The finite products of probability
simplexes are compact and the objective continuous, so the gap is
strict.

More precisely, suppose j and k are positive on one sign. The two
binary forecasts at its $`v_i`$ cut require both opposite w entries
toward that cut and $`d_j,d_k`$ positive. By (1) the opposite
$`u_i`$ vanishes. If the entire opposite sign vanished, the first
three-entry forecast would force $`d_i=0`$, spoiling the reverse
forecast with two positive entries. Thus both signs have the same
pair. The two three-entry forecasts set both heights equal to $`d_i`$.
The binary forecasts give $`d_j=d_k=d_i/2`$. With both signs empty
a positive diagonal likelihood would have to pay for uncertainty
with no competing mass. Hence every nonzero optimal likelihood row
on this slice is a scalar multiple of one of the three given rows.

**Even a bit improves on silence throughout the interior.**
A single answer has all three entries positive, so it falls short
of $`F_*`$ even at symmetry. Fix an optimal silent reply and let
$`f(b)`$ be its contribution at likelihood row b. This function is
homogeneous and differentiable at the all-ones row, ignoring cells
that vanish identically. The three winning rows $`b_s`$ with their
own replies contribute values $`V_s`$ summing to $`F_*`$. Since
$`\nabla f(1)\cdot 1=f(1)`$, some $`V_s>\nabla f(1)\cdot b_s`$.
Use $`\epsilon b_s`$ with its winning reply and the complement with
the silent reply. The derivative of the gain at zero is positive.

At $`p=0,1`$ the unrestricted bound tends to $`1/4`$ color bit and
applies by continuity to every fixed policy. Silence attains it by
splitting equally between the two w choices at every supported
omission. Only the balanced internal pairs contribute.

## Why no bit does better on the central interval

At symmetry the exhibited bit already ties. Exchange the positions
if necessary so $`P=p_+=\max(p,1-p)>1/2`$. Set $`r=(1-P)/P`$.
For $`3/7\le r<1`$ use

```math
 B=\log(1+r/2),\quad L=\log(1+r),\quad \alpha=1-L,
```



```math
 J=r[\log(1+1/r)-1],\quad z_0=J/\alpha,\quad \nu=L-r .
```

Let $`T=12(F_*-F)/P`$ for a bit of color yield F. The target is

```math
 T\ge\tau=\alpha-J=(1-h_2(P))/P .
```

We use $`B>.28`$, $`\alpha<.486`$, $`z_0>.65`$,
$`0<\tau<.171`$ and $`0\le\nu<.2`$. For the first two use
$`r=3/7`$. For the third, $`J-.65\alpha`$ is concave, positive
there and zero at one. This gives $`\tau<.35\alpha`$. For the
last use the chord of L and its tangent at one half, of height
below .6 and slope $`2/(3\ln 2)`$ between .9 and one. For instance,
$`2/3<\ln 2<.7`$ follows by expanding $`2\mathop{\mathrm{arctanh}}\nolimits(1/3)`$.

### The cost on each answer

Suppose $`T\le\tau`$. Sort the plus likelihoods on one answer as
$`a\ge b\ge c`$, with $`u_i=a`$ and $`e=1-a`$. On the other
answer the sorted list is $`(1-c,1-b,e)`$. Each plus omission in
(1) costs at least $`Bc`$, by checking the four choices. Thus

```math
 3B(c+e)\le T,\qquad c+e<.21 .
```

In particular both maxima exceed .79. Keep the two internal pair
bounds involving i on this sign. For $`s=u_j/a`$ use the predictor
$`(1-2^{-s},2^{-s})`$ on their actual masses to get

```math
 h(w_{ij}u_j,w_{ji}a)\le a[1-C(s)]w_{ij}+u_jw_{ji},
```



```math
 C(s)=1+s\log(1-2^{-s}),\qquad C(0)=1 .
```

This saves $`aC(s)w_{ij}`$ from the swapped allowance.
On $`[0,1]`$, C is convex and decreasing to zero. Its second
derivative has the sign of $`2(1-2^{-s})-s\ln 2>0`$ in the
interior, and $`C'(1)=0`$. Hence $`C(s)\le1-s`$.

Put $`t=b/a,\ z=z_i^+`$. Including these two savings, each w
choice at i costs at least $`Bc+aC(t)`$. The v choice costs
$`a\ge Bc+aC(t)`$, and z costs at least $`B(b+c)`$. Keeping the
other two unused charges gives at least

```math
 3Bc+a(1-z)C(t)+Bbz . \quad\text{(2)}
```

There is a separate diagonal-cut shortfall at i. Put $`d=u_i^-`$,
$`q=rz_i^-`$. We claim

```math
 az+qd-h(zd,qa)\ge a[\alpha z-J]_+-\nu e . \quad\text{(3)}
```

For $`z\le r`$ use nonnegativity and $`J\ge r\alpha`$, equivalent
to $`(1+r)^2\ge4r`$. Otherwise raising $`d<a`$ to a cannot increase
the left side. Its derivative is $`q-z\log(1+qa/(zd))\le0`$
since $`q/z\le1`$ and $`\log(1+x)\ge x`$ on the unit interval.
Use continuity at zeros. At $`d\ge a`$ predict $`P,1-P`$ and use
$`d-a\le e`$, $`L\ge q`$. This leaves at least

```math
 a(\alpha z-qJ/r)-(L-q)e .
```

This decreases in q because $`e\le\tau/(3B)<.417\alpha<aJ/r`$.
Take $`q=r`$ and use nonnegativity to obtain (3).

### Combining the two answers

Across both answers the outside terms $`3Bc-\nu e`$ pay at least
$`.64(c+e)`$. In the rest of (2) and (3) minimize over z. Checking
zero, one and the bend $`z_0`$ gives at least $`a g(t)`$ where

```math
 g(t)=\min\{C(t),\ \tau+Bt,\ (1-z_0)C(t)+z_0Bt\}.
```

If either minimum is at least $`\tau`$, the outside terms cover
the missing $`\tau e`$ or $`\tau c`$. Otherwise at least one
minimum is C. Indeed $`t+t'\ge1`$ for the two ratios, and
$`C(1/2)<.14<B/2`$. The following bounds are rounded down from
tangents at $`.5,.28,.71`$ respectively.

```math
 C(t)\ge\max\{.39-.57t,\ .63-1.20t,\ .205-.25t\}.
```

For reproducibility the tangent at s has intercept
$`1-s^2/(2^s-1)`$ and slope $`\log(1-2^{-s})+s/(2^s-1)`$.
The [integer checks](../checks/cycle_controls.py) bracket $`2^s`$
to a millionth and check the log bounds by raising to powers.

If both minima are C, use the first tangent to obtain

```math
 T\ge .64(c+e)+.39(2-c-e)-.57\ge .21>\tau .
```

Otherwise label the answer at the bend unprimed. Since its value
is below $`\tau=(1-z_0)\alpha`$, we have $`C(t)<\alpha`$ and

```math
 g(t)-\tau\ge -.35(.486-C(t))+.182t .
```

Use the second tangent here and the third on the other answer.
With $`a=1-e`$ and $`a'=1-c`$ this gives

```math
 T-\tau\ge .64(c+e)-.171e+.0504a-.238b+.205a'-.25(1-b).
```

The right side is $`.0054+.012b+.435c+.4186e>0`$. Thus no smaller
gap is possible. At two to one equality also requires $`c=e=0`$,
since the outside payment strictly exceeds the missing amount
otherwise. One answer then pays the entire shortfall, leaving the
other exact with maximum one. The earlier equality argument fixes
this latter row and hence its complement up to colors and labels
on the slice.

[Physical rows, timing and costs](grid-rows.md) ·
[Check the histories](../checks/cycle_rows.py)
