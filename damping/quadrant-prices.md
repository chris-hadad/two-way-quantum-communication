# Why the adjustments cancel

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

For one answer in the [four-quadrant theorem](quadrant-table.md)
call its four probabilities a likelihood column. Write
$`b=(b_{00},b_{01},b_{10},b_{11})`$ for this column, $`b(x)`$ for the extension to 25 cells and
$`Y_b`$ for its contribution to the yield, including its mass.

The **line price** uses the sum $`k_A`$ over the four corners of
A and the sum $`m_A`$ over its two full rows and two full columns,
counting each corner twice in the latter. Set

```math
   \alpha=\ln(3/2),\qquad \beta=\ln(8/9),\qquad
   L_A(b)=\frac{2\beta k_A+\alpha m_A}{4}.
```

## One difference and three bounds

On each axis let class 0 be the smaller color class. Order
the axes so its sizes satisfy $`d\le e`$. Let f and g count
the class 1 endpoints in $`A_1`$ and $`A_2`$ respectively. Define
a signed difference $`\lambda`$ and a threshold $`\tau`$.

| Sizes | Difference | Threshold |
| --- | --- | --- |
| 2, 2 | $`b_{00}-b_{01}-b_{10}+b_{11}`$ | $`1/2`$ |
| 1, 1 | $`b_{00}-b_{01}-b_{10}+b_{11}`$ | $`13/16`$ |
| 1, 2 | $`b_{00}-b_{01}`$ | $`1/2`$ |

For two balanced colorings use

```math
 D_A=.048(1-f)(1-g),\qquad
 D'_A=D_A-.018\,\mathbf 1_{f+g=3}.
```

For the other sizes use the following arrays, with rows
indexed by f and columns by g, starting at the least possible
count. A singleton color forces that count to be at least one.

```math
\begin{array}{c|cc}
(d,e)&1000D &1000D'\\ \hline
(1,1)&\begin{pmatrix}25&-22\\-22&25\end{pmatrix}
 &\begin{pmatrix}34&-49\\-49&21\end{pmatrix}\\[3pt]
(1,2)&\begin{pmatrix}10&0&-8\\-4&0&20\end{pmatrix}
 &\begin{pmatrix}0&0&-48\\-8&0&20\end{pmatrix}
\end{array}
```

The rest of the proof verifies three bounds of the form

```math
       Y_b-\mathrm E_\pi L_A(b)\le\lambda\,\mathrm E_\pi H_A .
```

Each applies throughout its stated domain, with $`B=\max b`$.

| Mode | Adjustment coefficient $`H_A`$ | Domain |
| --- | --- | --- |
| 0 | 0 | $`\lvert\lambda\rvert\le \tau B`$ |
| 1 | $`D_A`$ | $`\lambda\ge0`$ or $`\lambda\le-\tau B`$ |
| 2 | $`D'_A`$ | $`\lambda\le0`$ or $`\lambda\ge\tau B`$ |

Why these domains? The likelihoods sum to one at each cell,
so $`\sum_s\lambda_s=0`$. Pair the positive differences with
the negative ones by matching equal amounts of their absolute
values, splitting them as needed. Every match admits a
common mode.

* Use mode 1 if the negative difference has magnitude at least
  $`\tau B`$.
* Otherwise use mode 2 if the positive difference reaches its
  own threshold.
* Otherwise use mode 0.

In each match divide each bound by its own $`|\lambda|`$, add
and multiply by the matched amount. The right sides cancel because both use the
same preparation $`\pi`$. Sum over matches, using mode 0 at zero
difference. Each answer keeps its actual reply law throughout.
This arithmetic never reveals a hidden choice. At every A
the line prices sum to $`2\beta+5\alpha=\ln6`$, as required.

A useful special case allows **different colorings for every
answer** if all answers qualify for mode 0 with their own splits.
With arbitrary changes of coloring, the signed differences
need no longer sum to zero.

## One reply at a time

Drop identically zero columns and normalize to $`B=1`$ by
homogeneity. For the chosen answer s and reply r put
$`w_A=\pi(A)q_s(r\mid A)`$. The goal on this reply is to
bound the conditional entropy contribution of the masses
$`w_A b(x)/4`$ by

```math
                   \sum_A w_A(L_A+\lambda H_A).
```

Summing in r proves the desired bound. For each loss z choose
**one** probability forecast $`Q_z`$ on the box opposite z under
r. By the cross entropy bound it suffices that every rectangle
crossing r satisfy

```math
 \sum_{x\in C(A)} b(x)\ln\frac1{Q_{e_A(x)}(x)}
                   \le 4(L_A+\lambda H_A).
```

The same $`w_A`$ multiplies all four corners. Zero likelihoods
contribute zero. Near a constant and in the interpolation step
we bound the entropy contribution directly.

For each corner x the line price assigns, on each axis, the
amount $`\beta b(x)+\alpha\sum_y b(y)`$ where y varies that
coordinate over the survivor side. Sum both axis amounts and
average over corners to recover $`L_A`$. Indeed the two orientations
use opposite sides, so the side sums average to half the whole
line. Each axis amount is nonnegative since $`\alpha+\beta>0`$.

## The first three cases

The case numbers match `special` in the
[integer checker](../checks/short-bank/quadrants.cpp).
A cut has type 0 through 4 according to its counts of classes
0 and 1 on the smaller side, in order

```math
                 (0,1),\ (0,2),\ (1,0),\ (1,1),\ (2,0).
```

Omit type 4 for a singleton color. The checker works on boxes
of likelihoods. **Case 1** skips a box only if it lies wholly
in the open complement of the mode's domain. In all cases
below we need only cover the part in the domain.

**Case 2. A cut follows a balanced coloring.** For type 4 the
survivor side is a whole class. Predict uniformly there. Its
size h satisfies $`\ln h=\beta+\alpha h`$. For that class use
the [one-site forecast](gain.md#how-strong-is-the-independent-comparison)
on the opposite axis. For likelihoods $`c_y`$ on a side with
sum T one can assign each positive site at least the mass
$`F_y`$ below. This ensures the indicated cost bound.

```math
  F_y=(9/8)\exp(-\alpha T/c_y),\qquad
  c_y\ln(1/Q_y)\le\beta c_y+\alpha T .
```

This proves the bound whenever $`\lambda H_A\ge0`$. The type 4
edge crosses classes, so both adjustments vanish for mixed
sizes, as they do with two type 4 cuts. With two balanced
colorings and just one type 4 cut, $`D_A=0`$ and $`D'_A\le0`$.
A positive difference in mode 2 needs a separate test.

**Case 3. Near a constant.** If $`\min b\ge11/12`$, divide the
column by $`23/24`$, giving entries within $`1/23`$ of one and
$`|\lambda|\le4/23`$ in this scale. Only the nonnegative sign in
mode 1 and the nonpositive sign in mode 2 can apply. Normalize
the weights w to a probability P, ignoring zero total mass.

By the [near-constant estimate](weak-inputs.md#keeping-some-of-the-cost)
the excess over the line price per unit of w on any reply with
a singleton cut is below $`-.625(2/23)`$. This suffices since
$`|H_A|\le.049`$. For two balanced cuts the excess is at most
$`-D_{\rm KL}(P\Vert U)/23`$ with U uniform on the 36 crossings.
Type 4 is already covered. For class sizes $`(2,2),(1,1),(1,2)`$
there remain 81, 100 and 90 balanced cut pairs respectively.
On every one of these the
[rational checks](../checks/short-bank/quadrants.py) give

```math
   \mathrm E_U e^{-4D_A} < .9993,\qquad
   \mathrm E_U e^{4D'_A} < .9993 .
```

By convexity $`\mathrm E_U e^{-23\lambda H_A}\le1`$ throughout
the required intervals. Relative entropy against this tilt
after normalization gives
$`-D_{\rm KL}(P\Vert U)/23\le\lambda\mathrm E_P H_A`$.

Continue with [small probabilities](quadrant-small.md),
[singleton colors](quadrant-singleton.md) and
[the remaining boxes](quadrant-checks.md).
