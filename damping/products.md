# Comparing products without revealing them

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Give the five sites marks $`+1,+1,-1,-1,0`$ in any order
at each position. Split the bank into disjoint groups of
at least three positions each. The product of the survivors'
marks in each group is a **trit**, with values plus, minus
and zero. Bob uses **one arbitrary stochastic function of
the entire vector of trits**. He need never announce or
separately measure a single product.

Every prepared law of the pairs and every joint separating
reply in the [five-site experiment](experiment.md) satisfy

```math
Y\le n[\ln(5/2)-0.000788].
```

That is less than 1.320792 ebits per flag. It excludes a
leading gain over three rails. In particular this covers
unknown noise levels, arbitrary combinations across groups
and a report that tells Alice only where products agree.
Group assignments and signs are fixed at the public
preparation. This bound does not treat all reports on
the individual three-valued marks or overlapping groups.

## A joint reading that matters

Use two independent triples from the [denser input](sign.md)
with the early cuts described there. Consider **the same cuts**
in all three experiments.

| Information announced | Ebits per six flags |
| --- | ---: |
| Omit the measurement | 7.7128517834 |
| Announce only whether the two products agree | 6.9060826512 |
| Read and announce both products | 6.0894274290 |

The equality measurement preserves over 0.8166 more ebits
than announcing the two products and then comparing them.
It is a single diagonal projector for each answer. Merging
the classical results after reading both leaves the finer
measurement's dephasing. The table makes no claim of
optimality among replies to equality.

To calculate it, fix the cuts and losses of one triple.
Where the loss lies in the isolated signed class, the
surviving names have probabilities .3, .3, .4, the last
being neutral. Elsewhere the two available sites are
equiprobable and have the same sign. Let j count positions
of the first kind. It is binomial with three trials of
probability one half. The product is either zero or one
possible sign, with probability $`p=(3/5)^j`$ of the latter.
The possible sign is fair over the records given j by
swapping the sign classes in one position. For two
triples let the corresponding probabilities be p and q.
The probability of equality at the two records is
$`(1-p)(1-q)+b p q`$, with b the indicator of matching
possible signs. Subtract the mean binary entropy of this
probability from omission. For both trits subtract the
mean sum of their binary entropies. [The calculation](../checks/sharp_rates.py)
also checks the two ranks. For original row sizes r and s
the equality row has $`(r-8)(s-8)+64b`$ terms.

## Local tests for a joint channel

Use the [second draw and reference law](experiment.md#two-comparisons-on-the-same-histories).
Let $`t`$ be the true trit of X in a group and $`u`$ the
trit of W. At a fixed pair word a and cut r the
$`2^k`$ orientations o at length k index boxes of sites.
Each box consists of the sides containing its chosen
endpoints. On the true law the box containing W is
the one selected by X. Write $`t(o)`$ for the product
of the selected endpoints and $`M_{ou}`$ for the number
of words in the box having trit u. Put $`\rho=(4/5)^k`$
and let $`r_0=1-\rho`$, $`r_+=r_-=\rho/2`$ be the reference
trit probabilities. Let m count pairs containing the
neutral site. Before the messages the trit is nonzero
with probability $`\pi=2^{-m}`$ given a.

Find positive multipliers $`G_o`$ at each $`(a,r)`$. Use a
positive $`\lambda`$ fixed for the length, budgets $`F_u`$
summing to one and log targets $`D_t`$. The budgets and
targets may depend on a but **must be common to all
cuts at that a**. For $`\eta=0.000788`$ require

```math
\begin{aligned}
 5^{-k}\lambda^{[u\ne0]}\sum_o M_{ou}G_o &\le F_u,\\
 𝔼_{\text{fair}}[\ln G_o\mid a,t(o)=t]&\ge D_t,\\
 𝔼_{\text{fair}}[D_{t(o)}\mid a]+\pi\ln\lambda&\ge k\eta .
 \end{aligned}
```

In the second line use only nonempty sets of orientations
and hold the cut fixed. The subscript denotes the uniform
orientation word before either report.

Multiply $`G_o\lambda^{[u\ne0]}`$ over groups, always selecting
o by the sides of W. Under Q, conditional on A, both reports
and all trits of W, the groups of W are independent uniform
within their respective trits. The first inequalities
therefore bound the conditional mean of the product by
the product of $`F_u/r_u`$. Remove the reports. At fixed A
the reference trits are independent with laws $`r_u`$.
Hence the full mean is at most one.

Under P keep X in the calculation. At fixed A, trits of X
and both reports, the orientations are uniform in their
respective trit classes because neither kernel can inspect
the remaining distinctions. Apply the second inequality.
For the $`\lambda`$ factor use that W and X have the same
**unconditional** trit distribution. Only after averaging
over A can we replace its expectation by the average of
$`\pi\ln\lambda`$. Inserting the true pair word and replacing
the law of W by that of X conditionally would be unjustified.
The last inequality gives a mean log test of at least
$`n\eta`$. The divergence bound proves the claim.

This calculation still works with fixed groups in a complete
list of positive diagonal product effects using only the
trit vector on Bob's side and separating cuts. It uses
completeness on the whole Cartesian input as in the
[site-label proof](labels.md#what-completeness-buys).
The [higher-yield list](triple.md#the-complete-list)
lacks this restriction.

## Short groups

Use the [integer certificate](../checks/product_signs.py) for lengths
3 through 5 and for length 6 with at least four neutral
pairs. Let $`r=1.0007884`$ in the following formulas only.
Set $`Z=1-2p(1-\lambda)`$,

```math
\begin{aligned}
 F_\pm&=p\lambda/Z,\quad F_0=(1-2p)/Z,\\
 D_t&= k\ln r-\pi\ln(\lambda b)+[t\ne0]\ln b .
 \end{aligned}
```

In the short cases use these exact values. An opposite
pair contains the two signs.

| Case | p, $`\lambda`$ and b |
| --- | --- |
| Three, one neutral pair and two opposite pairs | .2572874, .9975, 1.00538 |
| Three, two or three neutral pairs | .256445, .9975, 1.000025 |
| All other triples | .25694, .9975, 1 |
| Longer groups checked here | $`1.008\rho/2`$, 1, 1 |

The factor on the redrawn trit transfers a small amount
of log cost between different pair words. The last
inequality follows from $`\ln r>0.000788`$. For the first,
compare the three integer-weighted column sums divided
by $`5^k`$ with $`(p,1-2p,p)/Z`$ in the order minus, zero,
plus. For the second take the product of the positive
multipliers in each nonempty orientation class. Raise to
$`2^m`$ to clear the fractional exponent. All input values,
weighted sums and final products are checked with integers
or fractions. Floating point proposes multipliers in units
of $`10^{-11}`$. It cannot certify a list by convergence.

For the proposal, choose positive weights $`y_u`$ and set
$`v_o=\sum_u M_{ou}y_u`$. Within each trit class divide the
geometric mean of v by $`v_o`$ and multiply by the desired
geometric mean with a small safety margin. Increase the
weights at the columns with high ratios to budget and
repeat until the exact test can be tried. Failure to
produce a passing proposal would leave an unresolved case.

At each coordinate reverse signs if necessary. The pairs
reduce to two like signs, one neutral and one sign, or
opposite signs. A sign reversal merely interchanges the
two nonzero trits, which have the same budgets and targets.
Record for each orientation the sign, the size of the
selected side, its number of signed sites and the sum of
their signs. For the last three quantities multiply over
positions to obtain $`(V,N,L)`$. The three counts in the selected
box are $`(N-L)/2,V-N,(N+L)/2`$. The two orientations of
each of the ten pairs and its eight straddling cuts reduce
to 3, 6 and 8 distinct local records in the indicated
pair classes. Permuting coordinates preserves the tests.
Grouping equal rows with their full multiplicities gives

| Length | Multisets checked | Distinct tables within pair types |
| ---: | ---: | ---: |
| 3 | 969 | 526 |
| 4 | 4,845 | 1,798 |
| 5 | 20,349 | 5,142 |
| 6, at least four neutral pairs | 11,550 | 2,732 |

An [independent implementation](../checks/trit_joint.py)
keeps every multiset separately and uses different budget
numbers. Both checks require every column and every nonempty
class. Neither requires the prior or replies to be symmetric.

## Longer groups

For each pair word choose a strict subset of j positions,
without using the report, cut or orientations. Let M count
how many chosen endpoints are on the smaller side of the cut
there. Take $`\lambda=1`$, $`\tau=23/20`$ and

```math
\begin{aligned}
 a&=53/50,\quad b=43/40,\quad c=83/80,\\
 K&=a^j+\rho(b^j-c^j),\quad G_o=\tau^{M(o)}/K,\\
 F_\pm&=\rho b^j/(2K),\qquad F_0=(a^j-\rho c^j)/K .
 \end{aligned}
```

Under a uniform word enlarge any tested singleton side to
two sites for the upper bound. The resulting moment of
$`\tau^M`$ is $`a^j`$. Given no neutral site it is between
$`c^j`$ and $`b^j`$, since the enlarged side contains one or
two signed sites. At least one position is untested, so
the sign of a nonzero product is still fair. This gives
all three reference inequalities.

At a given true trit t let $`e_{it}`$ be the absolute
difference of the probability of one orientation from
one half at tested position i, under the uniform law
restricted to that trit. Use

```math
D_t=(j/2-\sum_i e_{it})\ln\tau-\ln K .
```

This holds for either placement of each smaller side.
A pair with equal signs stays fair. So does each opposite
pair when there is another such pair. A unique opposite
pair has mean deviation at most $`\pi/2`$, since its
orientation matters only on nonzero products. Each neutral
pair has mean deviation at most $`\pi`$, balancing the
nonzero outcomes against the zero outcome. Thus, writing
e for the sum of the tested mean deviations, it suffices
to bound $`(j/2-e)\ln\tau-\ln K`$.

* For six positions with at most three neutral pairs, or
  seven with at most four, test two fair positions.
* For seven with at least five neutral pairs, omit one
  neutral pair and test the other six positions. Then
  $`e\le(m-1+1/2)2^{-m}\le9/64`$.

In each case the bound exceeds $`k\ln(1.0007884)`$ by
[integer powers](../checks/product_signs.py). For $`k\ge8`$ use
$`j=\lfloor k/3\rfloor`$. If $`m< k-j`$ there are j fair
positions. Otherwise each tested deviation averages at most
$`2^{-m}\le1/64`$. Use $`\ln(1+x)\le x`$ and the difference
of powers to lower-bound the log contribution per tested
position by

```math
\tfrac12\ln\tau-\ln a
 -\rho\frac{b-c}{a}(b/a)^{j-1}
 -\frac{\ln\tau}{64}.
```

The first two terms together exceed 0.0116. The next cost
is at most 0.0061 since it is largest at eight and
$`4b/(5a)< 1`$. Finally $`\ln\tau< 0.14`$ and $`j\ge k/4`$.
This proves the comparison at every length. No independence
of the **reported** messages across groups entered the proof.
