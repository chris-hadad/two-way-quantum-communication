# Changing all 60 weights

[Damping](README.md) · [Mixed inputs](mixed-inputs.md)
· [Checks](../checks/README.md#feedback) · [Equality](mixed-equality.md)

The upper bound $`\ln6`$ survives perturbations in every direction
on the 60 words around an interior mixture. The permissible change
can depend on which physical names represent a color.

## Two sufficient tests

Take any probability law $`\pi`$ supported on the union.
At each of the [eight tables](mixed-prices.md#eight-representative-tables)
choose $`x_0,x_1\ge0`$ and put $`\mu=\min(x_0,x_1)`$. Suppose

```math
 36\pi(T_a)=\sum_{s:a\in I_s}x_s+e_a
```

with at least one of the following bounds at that table.

```math
     \max_a |e_a|\le\mu/10000
     \qquad\text{or}\qquad
     \sum_a m_a |e_a|\le\mu/500.
```

The coefficients need not sum to one. They and the choice of bound
may vary across tables. If either coefficient vanishes, every error
on that table must vanish too. The support restriction is essential
to the statement. The tests alone say nothing about other words.

For examples on the boundaries, use both coefficients equal to
$`1/2`$ and errors constant within each color word. Give the first
six words in [data order](mixed-prices.md#the-14-words) error
$`1/20000`$ and the remaining eight error $`-1/20000`$. Their
multiplicities total 30 on each side, so the law stays normalized.
Alternatively give D and E errors $`1/4000`$ and $`-1/4000`$ and
the others zero. D and E each have multiplicity two. Each example
meets just the indicated test at these coefficients.

## Choosing the price at the actual weights

Use the [same notation and prices](mixed-prices.md#using-the-other-16-tables).
If all errors vanish, the argument for a mixture already works with
unnormalized coefficients. Otherwise $`\mu>0`$. For each auxiliary
table j and relabeling $`\tau`$ put $`h=\tau(j\bmod 2)`$ and define

```math
 \begin{aligned}
 \Delta^{j,\tau}_a&=P^{j,\tau}_a-P_a,\\
 \widehat d_j^\tau&=d_j^\tau+
           \frac{1}{x_h}\sum_a m_a e_a\Delta^{j,\tau}_a .
 \end{aligned}
```

The reference P stays **unreflected** even when the auxiliary
table is reflected. Summing with the actual word masses shows that
the excess of this auxiliary over the reference is exactly
$`x_h\widehat d_j^\tau\cdot L/144`$. Use the auxiliary on every
reply if the excess is nonpositive. Otherwise, when all tests are
positive, replace both d vectors in each reply correction by the
corresponding corrected vectors. Each adjusted price still costs at
most the reference when paired with L.

## Checking the worst change in an entry

Only the eight adjusted replies need a new row test. Fix one
adjusted word and survivor entry i with multipliers u,v and
group g. For each error word a put

```math
 A_a=u\Delta^{2g,\tau}_{a,i},\qquad
 B_a=v\Delta^{2g+1,\tau}_{a,i},\qquad
 W_a=\lambda_0 A_a+\lambda_1 B_a .
```

At $`\lambda_s=\mu/x_{\tau(s)}`$ the decrement from the mixture
price for that entry is $`\sum_a m_a (e_a/\mu)W_a`$.
Thus subtract from the mixture price the maximum over the unit
square of the corresponding expression below.

| Assumption | Expression to maximize |
| --- | --- |
| Maximum error | $`\sum_a m_a \lvert W_a\rvert/10000`$ |
| Weighted sum of errors | $`\max_a \lvert W_a\rvert/500`$ |

Both functions are convex, so the four corners suffice.
The [calculation](../checks/feedback/mixed.py) checks positivity
and 264 nonsingleton support occurrences for each resulting lower
table. Every test is strict, with least tangent margin above
0.000111. Increasing entries preserves the [quadratic inequality](mixed-rows.md)
on nonnegative vectors. All other replies retain their original tests.

For either assumption we have proved the same reference bound
on each answer, now at the actual $`p_a=m_a\pi(T_a)`$. Restoring
the name cost gives

```math
 Y_b\le \tfrac14 𝔼_T\sum_a p_a
 \left(P_a\cdot L+\sum_{i\in a}L_i\ln m_i\right).
```

Summing answers replaces L by ones. On each word take any preparing
pair it crosses. By [exactness](mixed-prices.md#when-a-price-is-exact)
the four boxes give log costs of 4, 6, 6 and 9 after restoring the
names. Thus the bound is $`\ln6`$ per unit of table mass. The mass
averages to one since each physical word appears with frequency
$`1/m_a`$. The [equality argument](mixed-equality.md) shows that
every law in this range outside the mixture segment falls short.

## How far the tests go

If we increase the error ratios to $`1/5000`$ or $`1/200`$,
respectively, the lower tables fail on the five-cell rows of
replies 0/3 and 1/3. In word order use vectors with numerators
$`(505,494,370,330,506)`$ and $`(505,506,494,370,330)`$ over
1,000. In all four checks the quadratic form falls short of the
entropy of the squared entries by more than 0.000218. Different
entries can take their worst values at different laws. These
failures leave the largest valid perturbation range open.
