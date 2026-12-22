# One choice of marks for 256 orientations

[Hidden parity](hidden-parity.md) · [Amplitude damping](README.md) ·
[Reproduction](../checks/README.md#feedback)

At the [same reply](parity-measurement.md#what-each-cut-costs)
the distribution $`Q_r`$ of crossing edge words is common to all
boxes. This lets one box constrain what can happen in another.
We give a price $`c_t`$ constant on each box such that
$`C\ge u\,\mathrm E_{\mathrm{marks}} c_t`$. The marks are
random choices in the proof. Only their **average** has to work.

## The ordinary price

Let j count singleton cuts. Let x count the singleton sides
selected by the survivor and y the selected two-site sides.
Thus $`m=4^{j-x}2^y3^{8-j-y}`$ and put $`q=D/m`$. For positive v
write $`b=v/u`$ and $`R_*=U_{\mathrm{box}}\otimes P_{*,E}`$
on corner pairs W,E. Such pairs identify the edge word. Then

```math
\begin{aligned}
 C/u&\ge1-b+b[\ln b+D_{\mathrm{KL}}(P_*\Vert Q_r)],\\
 C/u&=1-b+b[\ln q+D_{\mathrm{KL}}(P_*\Vert R_*)].
\end{aligned}
```

The first line forecasts W at each E proportionally to Bob's
likelihood on the box. The second expands conditional entropy
against the uniform word. Drop both divergences and minimize
the larger expression over b. For $`1 < q < e`$ the second
decreases up to the crossing $`b=q`$ and the first increases
thereafter. The resulting ordinary price is

```math
 g(q)=\begin{cases}
 0 & q\le1,\\
 1-q+q\ln q & 1 < q < e,\\
 1 & q\ge e.
 \end{cases}
```

In particular $`C\ge0`$. When v vanishes, $`C=u`$ already
covers all prices below. When u vanishes so does v.

## The fifteen rows

For $`j=0,\ldots,5`$ use one row each with no marks and the
ordinary price everywhere. For larger j let V record the
endpoints on all j four-site sides under $`Q_r`$. Put

```math
 z_l=\sqrt{Q_r(V=l)},\qquad H=1-\left(2^{-j}\sum_l z_l\right)^2 .
```

Here H measures departure from the constant direction. Use the
first applicable row. Only the indicated boxes at x zero or
two change price. Row numbers start at zero.

| Row | j | H through | Marks p | Price at x zero | Split in b |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 6 | .41 | 0 | .0265 | .7785 |
| 7 | 6 | .48 | 1 | .010 | .83 |
| 8 | 6 | 1 | 1 | ordinary | |
| 9 | 7 | .76 | 0 | .026 | .78 |
| 10 | 7 | .83 | 1 | .009 | .85 |
| 11 | 7 | $`6/7`$ | 1 | .00475 | .9 |
| 12 | 7 | 1 | 2 | ordinary | |
| 13 | 8 | .91 | 0 | .015 | .8 |
| 14 | 8 | 1 | 2 | ordinary | |

## When no singleton side is selected

W now contains all of V. On positive cells put
$`a_w=1/(D Q_r(W=w))`$, $`\phi(a)=ae^{1-a}`$ and
$`K=\mathrm E_{Q_r}\phi(a_W)`$. We have
$`v\mathrm E_{P_*}a_W\le u`$. Using
$`H_{P_*}(W\mid E)\le H_{P_*}(W)`$ and that the likelihood
ratio depends only on W gives

```math
\begin{aligned}
 C/v &\ge D_{\mathrm{KL}}(P_*\Vert Q_r)
       +\mathrm E_{P_*}(a_W-1-\ln a_W)\\
 &\ge-\ln K\ge1-K .
\end{aligned}
```

The middle step compares with $`Q_r`$ tilted by $`\phi(a_W)`$.
Take $`t=2^j z_l`$ under uniform l and $`k=4^j/D`$. The first
two moments of t are $`\sqrt{1-H},1`$. At l we have
$`a_w\ge k/t^2`$, since W determines V. Hence

```math
 1-K\ge \mathrm E\left[t^2
 \left(1-\phi(\max(1,k/t^2))\right)\right]
 \ge\left(\sqrt{1-H}-1/\sqrt k\right)_+^2.
```

Use zero at $`t=0`$. For the last step,
$`e^{(a-1)/2}\ge(1+a)/2`$ gives
$`1-\phi(a)\ge((a-1)/(a+1))^2\ge(1-1/\sqrt a)^2`$ for
$`a\ge1`$. Apply Jensen to the squared positive part of
$`t-t^2/\sqrt k`$.

Row 6 needs a stronger estimate. Its integrand dominates
$`-.3t^2+.5t-.05`$, which is negative above $`13/8`$.
Below this point $`k/t^2>1`$, and using the quadratic Taylor
lower bound for $`e^{k/t^2-1}`$ gives an integrand at least

```math
 \frac{t^2(k-t^2)^2}{k^2+t^4}.
```

Subtract the proposed quadratic and clear the denominator.
The [checker](../checks/feedback/parity.py) substitutes
$`t=(i+s)/1024`$ for $`i=0,\ldots,1663`$ and $`0\le s\le1`$.
The constant coefficient plus all negative higher coefficients
is positive on each interval. Thus $`1-K\ge.5\sqrt{1-H}-.35`$.

Above each listed split in b, use $`C/u\ge b(1-K)`$ at the
row's upper H endpoint. Below it use $`1-b+b\ln b`$, decreasing
up to one. Both at the split exceed the stated price.

## Assigning one or two marks

Expand z in an orthonormal product basis with a constant first
vector on each of the j axes. The squared coefficients outside
the constant sum to H. Assign each to one of its nonconstant
axes, allowing splitting. For one mark draw an axis with
probability equal to its assigned weight divided by H.

Two marks must be distinct. We can cap each assigned weight
at $`H/2`$. Indeed projection onto functions of a single axis
has squared norm at most $`4(1-H)`$. Its four slice sums are
nonnegative, so the sum of their squares is at most the square
of their sum, and the projection divides by $`4^{j-1}`$.
Removing constants leaves at most $`3(1-H)\le H/2`$ in these
rows. Place these one-axis terms first. Every remaining term
has at least two eligible axes, of combined initial capacity
at least H. Even after subtracting all weight placed so far,
there is room. The assigned fractions now form a probability
vector bounded by one half. Its extreme points are uniform on
pairs by the two-entry perturbation argument. Draw a pair
according to such a convex decomposition.

## When two singleton sides are selected

Let I be the selected singleton axes, d the number of marks
in I, p the number of marks and h the lower H endpoint of the
row. Projection $`\Pi_I`$ onto functions of I removes every
term assigned outside I. For either mark rule,

```math
 \xi=1-\|\Pi_I z\|^2\ge h(1-\mathrm E d/p).
```

Under $`R_*`$, V outside I comes from the uniform W and is
independent of V on I, which comes from E. Its projected square
root therefore depends only on I. Marginalizing to V can only
increase the affinity $`\sum\sqrt{Q_r R_*}`$ by Cauchy, and
the result is at most $`\|\Pi_I z\|`$. Comparing $`P_*`$ with
the normalized geometric mean gives a lower bound
$`-\ln(1-\xi)`$ on the sum of the two divergences.

Give the first and second charge estimates relative weights
one and a, with $`0 < a < 1`$. Retain the sum of divergences
at the smaller weight and minimize over b. Differentiation
gives $`b=\exp(a(1-\ln q))(1-\xi)^a`$ and

```math
 C/u\ge G(\xi)=1-\frac{\exp(a(1-\ln q))}{1+a}(1-\xi)^a .
```

In the following cases at x two use the tangent to G at z₀
evaluated at $`h(1-d/p)`$. Keep negative values. Since G is
increasing and convex, the mean tangent price is at most
$`G(\xi)`$. The same mark distribution serves every box and
the [quadratic bound](parity-variance.md).

| j | Marks p | y | z₀ | a |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 1 | 0 | .37 | .05 |
| 6 | 1 | 1 | .16 | .20 |
| 7 | 1 | 1 | .30 | .09 |
| 7 | 2 | 1 | .28 | .14 |
| 8 | 2 | 0 | .64 | .04 |
