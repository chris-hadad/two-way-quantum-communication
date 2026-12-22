# Forecasts when some probabilities are small

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

[Four-quadrant theorem](quadrant-table.md) ·
[Prices and cases 1 through 3](quadrant-prices.md)

A single forecast must work for every crossing rectangle at
the same loss. Near a zero entry we can assign most of the
mass to one part of the survivor box. The key is to pay for
the other part even when its likelihood is tiny. Keep
$`\max b=1`$ and use zero contributions at zero likelihood.
The [rational checks](../checks/short-bank/quadrants.py)
verify the endpoint inequalities below.

## Cases 4 and 6. One class stays together

Take an axis with a balanced coloring and a cut of type 0, 1
or 2. Write its sides as U and $`P\cup V`$. Here P is a whole
class of size $`p=2`$ or 3, and the other class is $`U\cup V`$,
with one or two names in each part. For survivor y on the
opposite axis write $`a_y`$ for the likelihood on P and $`c_y`$
for that on its complement.

| Case | Opposite cut | Bound on $`a_y`$ | Upper bound $`\delta`$ on $`c_y`$ | Lower bound M on the two-endpoint mean of a |
| --- | --- | --- | --- | --- |
| 4 | Type 4 | At least one value is 1 | $`1/64`$ | $`1/2`$ |
| 6 | Any | Every value at least $`3/4`$ | $`1/32`$ | $`3/4`$ |

In case 4 the opposite edge visits both classes, giving the
claimed mean. Use the following distributions on the survivor
sides determined by the loss.

* For U take the uniform distribution there and the
  [one-site forecast](gain.md#how-strong-is-the-independent-comparison)
  for c on the opposite axis.
* For $`P\cup V`$ predict y by the one-site forecast for a.
  Given y put $`1-c_y/4`$ uniformly on P and $`c_y/4`$ uniformly
  on V.

In case 4 both opposite forecasts can be uniform since their
sides are whole classes.

**An edge from U to P.** On U use
$`\ln |U|\le\beta+\alpha|U|`$. On P the extra cost is

```math
 a_y[-\ln(1-c_y/4)]\le c_y/(4-\delta)\le\alpha c_y .
```

The line price includes $`\alpha|V|c_y`$ to pay for this.
The signed adjustment is nonnegative. Indeed this edge crosses
classes, so both coefficients vanish at mixed sizes. With two
balanced colorings, case 4 has both edges crossing. In case 6,
$`D_A=0`$ and $`D'_A\le0`$, while
$`|\lambda|\le1/4+1/32 < 1/2`$ excludes positive differences
in mode 2.

**An edge from U to V.** On V the opposite forecast gives each
name at least $`1/10`$. In case 6 the side sum is at most four
and each $`a_y\ge3/4`$, so the lower bound
$`(9/8)(2/3)^{16/3}`$ suffices. Thus the joint forecast assigns
at least $`c_y/80`$ to each V corner. Its cost including the
likelihood is at most $`\delta\ln(80/\delta)`$ by monotonicity.
On U the one-site bound gives at most
$`\delta(\ln2+4\alpha)`$.

The worst downward adjustment costs at most
$`2\cdot.048=.096`$. In both rows of the table,

```math
 \frac{\delta}{2}\big(\ln(80/\delta)+\ln2+4\alpha\big)
       +.096 < 2\beta\delta+\alpha M .
```

The right side lower bounds the line price. Keep the two
negative terms with $`\beta`$ and just the P part of the side
sum on V, worth at least $`\alpha p M/2`$ after averaging.

## Case 5. One large entry

Now both axes have balanced colorings and types 0, 1 or 2.
Use U, P, V on each axis as above. Suppose the PP entry is
one and the other three have maximum $`\varepsilon\le1/256`$.
Only modes 1 and 2 apply.

On each survivor side designate P if available, otherwise U.
Give the product of the designated sets mass
$`1-\varepsilon/4`$ uniformly. Spread the rest uniformly over
all other names in the box, returning it to the product if
there are none.

**Both edges join U to P.** The adjustment vanishes. Four
times the line price is exactly the sum over corners of b
times the log of the product of the two **class** sizes.
Indeed both edges visit both classes and
$`\ln h=\beta+\alpha h`$ for those sizes. Each corner outside
PP saves at least $`\ln(3/2)=\alpha`$ in log size on a U side.
The total saving is at least $`\alpha\varepsilon`$. It covers
the extra cost since

```math
 (1+3\varepsilon)[-\ln(1-\varepsilon/4)]
 \le\varepsilon\frac{1+3\varepsilon}{4-\varepsilon}
 \le\alpha\varepsilon .
```

**At least one edge joins U to V.** Every corner likelihood
is small. There are at most 16 names in a survivor box, so the
average cost is at most $`\varepsilon\ln(64/\varepsilon)`$.

* With one such edge, consider the corner in V on that axis
  and P on the other. The side sum along the first of these
  axes includes the large PP entry at least twice, worth
  $`2\alpha`$. After averaging, the price is at least
  $`\alpha/2`$, enough even after subtracting .096.
* With two such edges, both counts f and g are 0 or 2.
  The product $`(1-f)(1-g)`$ has the sign of $`\lambda`$ because
  PP lies in the classes opposite both edges. The two
  coefficients agree. The adjustment alone is at least
  $`.048(1-2\varepsilon)`$.

Both comparisons hold at $`1/256`$ and improve as
$`\varepsilon`$ decreases to zero.

Continue with [singleton colors](quadrant-singleton.md) or
[the remaining boxes](quadrant-checks.md).
