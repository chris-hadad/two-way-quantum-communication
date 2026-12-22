# Forecasts for a rare singleton color

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

[Four-quadrant theorem](quadrant-table.md) ·
[Prices and cut types](quadrant-prices.md) ·
[Cases 4 through 6](quadrant-small.md)

On an axis where class 0 consists of one name Z, take a type 1
cut. Its sides are U and $`V\cup\{Z\}`$, with U and V each
containing two class 1 names. Call this the first axis,
interchanging axes if needed when both colorings have a
singleton. For opposite survivor y let $`a_y=b_{1j}`$ and
$`c_y=b_{0j}`$ where j is its class. We also use subscripts
for entire classes since the values are constant there.

## Case 7. The other color has high likelihood

Assume $`a_y\ge15/16`$ and $`c_y\le\delta=1/32`$. With
$`\max b=1`$ this gives $`|\lambda|\le3/32`$. Mode 1 needs only
$`\lambda\ge0`$ and mode 2 only $`\lambda\le0`$.

Predict y by the [one-site forecast](gain.md#how-strong-is-the-independent-comparison)
for a, with one adjustment below. Given y predict uniformly on
U for that survivor side. On the other side give $`c_y/4`$ to Z
and the rest uniformly to V.

**First edge from U to V.** On U the first-axis cost matches
its line price. On V the unused part is at least

```math
      \alpha c_y-a_y[-\ln(1-c_y/4)]\ge .14c_y .
```

For mixed sizes this suffices. Here $`\lambda=c_0-c_1`$ and the
adjustment vanishes on a crossing opposite edge. On an edge
entirely in class 0 a negative adjustment requires
$`\lambda>0`$ and costs at most $`.004c_0`$. The mode 2 entry
$`1000D'_{2,0}=-8`$ gives a nonnegative adjustment for
$`\lambda\le0`$. In class 1 a negative adjustment requires
$`\lambda < 0`$ and costs at most $`.020c_1`$. Both costs are
covered by the V saving averaged over the two orientations.

For two singleton colors let $`\eta=.049(3/32)`$ bound
$`|\lambda H_A|`$. If the opposite cut isolates one name,
the certain forecast on that side leaves at least
$`(\beta+\alpha)15/32>\eta`$ unused on average.

For a balanced opposite cut one side consists entirely of
class 1 names. Keep the ordinary forecast there. On the side
containing the singleton and one or two other names put

```math
 T=\sum_y a_y,\qquad F_y=(9/8)e^{-\alpha T/a_y},\qquad
 Q_y\ge F_y\exp(-2\lambda H_{2,g(y)}/a_y).
```

Here $`H_{f,g}`$ denotes the coefficient at endpoint counts f,g.
The count $`g(y)`$ equals 1 for the singleton and 2 otherwise,
since the opposite endpoint belongs to class 1. The cost on
this side is at most its ordinary price plus
$`2\lambda H_{2,g(y)}`$. The factor two gives exactly the needed
adjustment after averaging the opposite orientations.

**Why the probabilities fit.** The one-site bound gives
$`\sum_y F_y\le1`$. With T fixed, the derivative of
$`\ln(F_y/a_y)`$ with respect to $`\ln a_y`$ has magnitude
$`|-1+\alpha T/a_y| < .31`$. Thus the ratio between any two
such weights $`F_y/a_y`$ is at most $`e^{.31/15}`$, using
$`\ln(16/15)\le1/15`$. By the mean value theorem the change
in the required sum is

```math
 -2\sum_y\lambda H_{2,g(y)}(F_y/a_y)e^{\xi_y},
 \qquad |\xi_y|\le 2\eta(16/15) < .011 .
```

The new weights have ratios below $`e^{.31/15+.022} < 1.05`$.
Before weighting, the positive terms of $`\lambda H`$ outweigh
the negative magnitudes by a factor at least $`25/22`$ in mode 1
or $`49/42`$ in mode 2 at nonzero difference. Thus the required
sum does not increase. Distribute any remaining mass freely.

**First edge from U to Z.** Keep the very same forecasts.
The extra cost on U is at most $`2\eta`$. Even after adjustment
each opposite forecast mass is at least .1, since $`T/a_y\le5`$
and $`(9/8)(2/3)^5(1-.011)>.1`$. On Z the cost is at most
$`\delta\ln(40/\delta)`$ while its line price includes at least
$`2\alpha(15/16)`$ from V alone. Before averaging the two
orientations, the comparison

```math
        \delta\ln(40/\delta)+4\eta < 2\alpha(15/16)
```

pays for the U adjustment and the full required allowance
even at the unfavorable sign.

## Case 8. One large entry with mixed sizes

On the second axis use the [unsplit class](quadrant-small.md)
notation with sides W and $`P\cup J`$, where P is the whole
class. Suppose $`a_P=1`$ and the largest other entry is
$`\varepsilon\le1/64`$. Then $`|\lambda|=|c_0-c_1|\le\varepsilon`$.

On the first survivor side designate U or V, on the second W
or P. Give their product mass $`1-\varepsilon/8`$ uniformly.
Split the remainder uniformly among other names in the box,
returning it to the product if necessary.

**Second edge from W to J.** All corner likelihoods are small.
The mean cost is at most $`\varepsilon\ln(128/\varepsilon)`$.
The corner using U and J receives at least $`2\alpha`$ from P
in the line price. Thus the average price is at least
$`\alpha/2`$, sufficient after subtracting $`.048\varepsilon`$.

**Second edge from W to P.** The signed adjustment vanishes.
If the first edge joins U to V, all corners use the designated
sets. Before averaging, the saving over their log sizes is at
least

```math
  2a_W\ln\frac{|W|+|J|}{|W|}+\alpha(c_0+c_1)
         \ge\alpha\varepsilon .
```

The first term uses the balanced class sizes on the second
axis and the second uses the extra singleton on the mixed
first side. This covers $`(2+2\varepsilon)[-\ln(1-\varepsilon/8)]`$.

If the first edge joins U to Z there is one large corner. The
unaveraged line price covers its log size $`\ln(2|P|)`$ and
includes at least $`2\alpha`$ more from V at the Z and P corner.
The extra cost is at most

```math
 -\ln(1-\varepsilon/8)+3\varepsilon\ln(128/\varepsilon)
 < 2\alpha .
```

These comparisons hold up to $`1/64`$ and at zero by continuity.
The [rational checks](../checks/short-bank/quadrants.py) bound
the logarithmic overhead using $`-\ln(1-t)\le t/(1-t)`$.
This completes the analytic cases. The [integer calculation](quadrant-checks.md)
covers the remaining boxes.
