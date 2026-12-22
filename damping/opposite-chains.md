# Why opposite orders work for 7 through 24 flags

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

Imagine that all nine cuts split the five sites into two and three.
Write **high** when the survivor is on the three-site side. Suppose
one orientation uses the first five positions high and another uses
the last five. What can happen if we extend the first set to seven?

The new positions, 6 and 7, were already high in the other orientation.
The two original orientations and the extended one have to use the
same distribution on the occupied pairs. We will show that if the
two originals earn positive refunds of 0.40 and 0.35 in the units
below, the extended orientation can earn at most 0.25. Applying
this observation at every later position turns a question about
exponentially many orientations into a calculation along a path.

This is the middle range of the [three-answer bound](three-reports.md).
The neighboring arguments cover [four through six flags](flag-counts.md)
and [25 or more](long-flags.md). Appendix G of the
[record](../paper/record.pdf) gives the proof in full, with
[editable source](../paper/record.typ) and an
[exact checker](../checks/opposite_chains.py).

## What to bound on one reply

Fix Bob's possible answer and one of Alice's hypothetical replies.
Write $`Q`$ for the conditional pair law before weighting by Bob's
likelihood. Each occupied pair crosses its cut. An orientation picks
which side supplies the survivor at each position. All orientations
have the same $`Q`$, even with correlated preparations and stochastic
replies. The high side of a singleton cut has four sites.

Use the [refund and projection estimates](three-reports.md) with

```math
 D=(5/2)^n,\qquad d=2^n,\qquad \lambda=1,\qquad f=P=0.0375.
```

Measure the refund on orientation $`i`$ in units of its maximum,

```math
 x_i=\frac{𝓡_i}{P}=\left[1+\frac{\ln K_i}{P}\right]_+,
 \qquad 0\le x_i\le 1 .
```

Call a positive term active. If the mean of the $`d`$ terms is at
most $`\mu_n`$ for every reply, the deficit in nats satisfies

```math
 \Delta=n\ln(5/2)-H(X\mid E,S,R)\ge P(1-J\mu_n),
 \qquad J=\sum_s\max_x b_s(x).
```

The maximum is over all survivor words. For three answers
$`J\le3`$. The final calculation allows $`J\le3.0007`$.

## How a third orientation limits two others

Write $`D V_i`$ for the volume of the whole survivor box. The
projection estimate uses a subset $`C_i`$ of size $`m_i=D A_i`$.
Let $`v=\sqrt Q`$ and let $`\Pi_i`$ project onto vectors uniform
on $`C_i`$ in the survivor variable, times an arbitrary function
of the actual loss. For an active cell we have

```math
 0.75 < A_i < 1.30,\qquad
 P x_i\le U(A_i)-B_i\eta_i,\qquad
 U(A)=P+1+\ln A-A,\quad \eta_i=1-\|\Pi_i v\|^2 .
```

The positive coefficients $`B_i`$ are certified on 550 intervals of
width 0.001 by `intervals` in the checker. In particular a box
with $`V_i\le0.75`$ earns zero. Below $`V_i=1`$ the increasing
part of $`U`$ gives the cap $`[U(V_i)/P]_+`$.

Take two active orientations $`i,j`$ agreeing except on $`k`$
balanced cuts where $`i`$ is high and $`j`$ is low. For a tuple
$`y`$ of high endpoints there, let $`Q_y`$ be its probability and
$`c_y`$ its multiplicity in $`C_i`$. With $`g=B_i,h=B_j`$ the
weighted projection losses satisfy

```math
 g\eta_i+h\eta_j\ge \sum_y Q_y L(g,h,Z_y),\qquad
 Z_y=\min\left(1,\frac{2^k c_y}{m_j}\right),
```

where $`L(g,h,Z)=(g+h-\sqrt{(g-h)^2+4ghZ})/2`$.

To see this, enlarge the range of $`\Pi_i`$ to all vectors supported
on $`C_i`$ in the survivor variable. This can only decrease its loss.
Both the enlarged projection and $`\Pi_j`$ preserve each subspace
of fixed $`y`$, since that tuple belongs to the loss in orientation
$`j`$. A loss column of $`\Pi_j`$ has $`m_j`$ entries of equal
magnitude. At most $`2^k c_y`$ are in the enlarged support, from
$`c_y`$ possible common survivors and $`2^k`$ possible low tuples.
Distinct columns have disjoint supports. Thus $`Z_y`$ bounds the
squared cross norm there. Use the Gram estimate on each subspace
with its squared mass $`Q_y`$ and add.

**One change.** Let $`q`$ be the smallest of the three high
endpoint probabilities on a balanced cut. For $`k=1`$, replace
each mass by $`q`$ and use convexity and monotonic decrease of
$`L`$ in its last argument. The lower bound becomes
$`3q L(g,h,\min(1,2A_i/(3A_j)))`$. The interval comparisons
in `edge` give

```math
 x_i+x_j\le 1 \quad(q\ge0.20),\qquad
 x_i+x_j\le 1.09 \quad(q\ge0.16).
```

For example, subtract the desired cap times $`P`$ from the two
upper $`U`$ values added together. Divide any positive excess by
three times the threshold on $`q`$, giving $`t`$. It suffices to
check $`2t\le g+h`$ and $`t(g+h-t)\le gh(1-2A_i/(3A_j))`$
at the largest possible ratio. The two tests require 237,465 and
216,067 positive-excess comparisons respectively. If one term is
zero the individual bound suffices.

**Several changes.** Suppose a third active orientation $`l`$ is
high on every changed cut. Anywhere else it can be arbitrary.
Put $`a=gh/(g+h)`$. Rationalizing $`L`$ gives a lower bound of
$`a(1-Z_y)`$ in each subspace. Write $`W`$ for multiplication by
$`1-Z_y`$ there. Thus the two losses pay at least $`a v^*Wv`$.

Every unit vector in the range of $`\Pi_l`$ has squared mass at
most $`V_l/(3^k A_l)`$ on a given tuple. Indeed, at most
$`D V_l/3^k`$ of its box words have that tuple. Since
$`\sum_y Z_y\le 2^k m_i/m_j`$, the expectation of $`1-W`$
in any such vector is at most

```math
 Z=\min\left(1,v_0\frac{A_i}{A_j A_l}\right),
 \qquad v_0=V_l(2/3)^k.
```

Under the isometry $`u\mapsto(\sqrt W u,\sqrt{1-W}u)`$,
$`v^*Wv`$ is the loss to the second summand. Projection onto that
summand from the transported range of $`\Pi_l`$ has squared norm
at most $`Z`$. A second Gram comparison gives

```math
 P(x_i+x_j+x_l)
 \le U(A_i)+U(A_j)+U(A_l)-L(a,B_l,Z).
```

The third term can coincide with $`i`$, in which case its refund
and loss are each counted twice.

The checker turns this inequality into a bound $`T(v_0)`$ on
the sum of the three **active** terms. Index the following
thresholds from zero, reading across the rows.

    341310  374752  405007  435372  466544  498445
    531177  564729  599587  640247  691262  765642

At the first index $`r`$ with threshold at least $`10^6 v_0`$
take $`T=r/4`$. Beyond the table take $`T=3`$. To reproduce
it, `thresholds` groups the 550 intervals ten at a time. For
each ordered triple of groups it tests the largest upper refunds
and smallest coefficients. If the excess of the three upper
$`U`$ values over $`rP/4`$ is $`e>0`$, check $`2e\le a+B_l`$
and take the lower bound on the right of

```math
 v_0\le\frac{A_j A_l}{A_i}
       \left(1-\frac{e(a+B_l-e)}{a B_l}\right).
```

The minimum over the triples requiring a test, rounded down
in millionths, is the threshold.

## Why read the cuts in opposite orders?

Call a balanced cut **strong** if $`q\ge0.20`$ and **weak**
otherwise. Let there be $`j`$ singleton cuts, $`h`$ strong
cuts and $`w=n-j-h`$ weak cuts.

Fix a pattern on the singleton and weak cuts, with $`a`$
singleton highs and $`b`$ weak highs. Choose a uniformly random
order of the strong cuts. At level $`s`$ from zero to $`h`$
form two orientations.

* On the first chain keep the fixed pattern and take the first
  $`s`$ strong cuts high.
* On the second chain reverse the fixed pattern on every
  singleton and weak cut, and take the last $`s`$ strong cuts high.

The respective volumes divided by $`D`$ are

```math
 V_s=\frac{4^a3^{b+s}2^{n-j-b-s}}D,\qquad
 V'_s=\frac{4^{j-a}3^{w-b+s}2^{h+b-s}}D.
```

Each level is uniform among $`\binom hs`$ possibilities. Its
refund times that multiplicity recovers the whole level sum
in expectation. Bounding this weighted sum for every order
therefore suffices. The random ordering is just for counting.

Write $`x_s,x'_s`$ for the two terms. Suppose both chains
have a positive term, with the first ones at $`a_0,b_0`$.
Their volumes obey

```math
 V_{a_0} V'_{b_0}
 =0.64^j 0.96^{n-j}(3/2)^{a_0+b_0-h}.
```

If $`a_0+b_0 < h`$ the product is at most
$`0.96^7(2/3) < 0.75^2`$, impossible for two active cells.
So **every position added after the first positive level on
one chain is already high at the first positive level on the
other**. This is the reason for the reversal.

Put $`z=x_{a_0}+x'_{b_0}`$. Apply the three-term bound using
the two first positive terms and any later positive term.

```math
 x_{a_0+k}\le [T(V'_{b_0}(2/3)^k)-z]_+,
 \qquad 1\le k\le h-a_0 .
```

The positive part also admits an inactive later term. Exchange
the two chains for the other bound.

**The nine-flag example.** With all nine cuts strong and
$`a_0=b_0=5`$, the two first high sets are positions 1–5 and
5–9. Extending the first set to 1–7 changes two cuts. The
second set contains both. Here

```math
 V'_5(2/3)^2
 =\frac{3^5 2^4}{(5/2)^9}\frac49
 =0.452984832 .
```

The first threshold reached is 466544 at index 4, giving
$`T=1`$. Thus $`z=0.40+0.35`$ leaves at most $`0.25`$ for
level 7. These example refunds illustrate the constraint.
Their simultaneous attainability is unnecessary.

## The individual caps for weak positions

Mark one least probable high site on each of the $`b`$ weak
cuts taken high. If $`N(x)`$ counts marks in the survivor word,
its mean under $`Q`$ is at most $`0.20b`$. In a box of volume
$`D V`$ the number of words with exactly $`r`$ marks is
$`D V\binom br 2^{b-r}/3^b`$. The count includes zero-mass
words. Correlations in the pair law are unrestricted.

Let $`\phi(t)=t e^{1-t}`$. Dropping the squared affinities
in $`K_i`$ bounds it by the mean of $`\phi(1/r_x)`$ under
$`Q_X`$, where $`r_x=D Q_X(x)`$. For $`0\le u\le1`$ the
tangent at $`u`$ is a global upper bound on the nonnegative
axis, since the curve is concave through two and then
decreases.

```math
 \phi(t)\le u^2 e^{1-u}+(1-u)e^{1-u}t .
```

For $`c,e\ge0`$ choose a tangent for count $`r`$ with intercept
at most $`c+er`$ and upper slope $`s_r`$. Above intercept one
the constant one works too. Averaging the intercepts uses
the mean count. In the slope term the factor $`Q_X(x)`$
cancels, leaving just word counts. Thus

```math
 K_i\le c+0.20 b e+
  \frac V{3^b}\sum_{r=0}^b\binom br 2^{b-r}s_r .
```

The routines `slope`, `lines` and `weak_cap` try $`c,e`$ on
twentieths with $`c+e\le1`$, searching for the tangent points
on a grid of width $`10^{-8}`$. They round slopes and line
coefficients up. Denote the resulting upper bound on $`x_i`$
by $`C(V,b)`$.

## A finite calculation on a path

Apply the individual caps $`C(V_s,b)`$ and $`C(V'_s,w-b)`$,
also using the volume cap on each. Round them up to twentieths.
Adjacent terms on either chain have sum at most one.

Enumerate both first positive levels. Cover their possible sum
$`z`$ by successive quarter-unit intervals starting at zero.
The lower endpoint gives the later caps on both chains.
The upper endpoint bounds the sum of their first positive terms.
Delete the earlier zeros and join those two first vertices by an
edge with that sum bound. What remains is a single path with
upper bounds on vertices and on sums at neighboring vertices.

After multiplying by 20, all bounds are integers. An integer
optimum exists. For a single uniform $`u`$ on the unit interval,
round values $`y`$ at alternating vertices to
$`\lfloor y+u\rfloor`$ and $`\lfloor y+1-u\rfloor`$.
The mean of each value is unchanged. On an edge, the shifted
values sum to the old sum plus one. Their floors could exceed
an integer bound only at original equality with both shifted
values integral, an event of probability zero. Some integer
assignment therefore does at least as well on the relaxed path.

The routine `path` starts at the far end of each chain. Given
weight $`p=\binom hs`$, vertex cap $`c`$, additional allowance
$`t`$ and the successor's optimum $`H`$, take the integer maximum

```math
 \max_{0\le i\le\min(c,t)}\{p i+H(20-i)\}.
```

Use zero beyond the end. In `paired`, try all splits of the
joining edge's bound between the two halves. Also try either
chain alone in case the other has no positive term.

With $`h>0`$, sum the maxima with weights
$`\binom ja\binom wb`$ and divide by $`20\cdot2^{n+1}`$.
The extra factor two accounts for counting each pattern
once on each chain. If $`h=0`$, sum $`C(V_0,b)`$ with
the same multiplicities and divide by $`2^n`$, omitting the
rounding to twentieths. Six cases benefit from a sharper
direct count.

## Six direct counts

Suppose all but mass at most $`a`$ lies in at most $`D V`$
words. Use $`B(V,a)=1`$ if $`V\ge1-a`$. Otherwise use

```math
 x_i\le B(V,a)=
 \left[1+\frac{\ln(a+V e^{1-V/(1-a)})}{P}\right]_+ .
```

Indeed an omitted mass $`b\le a`$ adds at most $`b`$ to
the upper bound on $`K_i`$ since $`\phi\le1`$. On the retained
words use the tangent at $`V/(1-b)`$, adding at most
$`V e^{1-V/(1-b)}`$. Their sum increases with $`b`$ because
$`u^2 e^{1-u}\le1`$ on the unit interval. Write
$`B(V)=B(V,0)`$.

**One singleton cut at lengths 7, 8 and 9.** If a balanced cut
has $`q\ge0.16`$, pair orientations along that cut. For high volume
$`D V`$ the pair contributes at most
$`\min(1.09,B(V)+B(2V/3))`$. Otherwise in a cell with $`b`$
balanced highs choose $`t`$ of them and omit the least probable
high site at each. The union bound gives omitted mass at most
$`0.16t`$. Minimize $`B(V(2/3)^t,0.16t)`$ over integers
$`0\le t\le b`$, using the bound one at 7 and 8.

**Four singleton cuts at lengths 7 and 8, or six at length 7.**
Pair along one singleton cut. Let $`\theta`$ be the largest of
the four high endpoint probabilities. With $`i`$ high and $`j`$
low, the projection calculation now has $`Z_y=\min(1,c_y/m_j)`$,
since the low side has just one site. If $`\theta\le2/3`$ then

```math
 \sum_y Q_y Z_y \le \theta m_i/m_j\le 2A_i/(3A_j).
```

Use Jensen with the actual masses. The loss bound has the same
argument of $`L`$ as in the first balanced test, with multiplier
one where that test required only $`3\cdot0.20`$. This gives
the pair cap $`\min(1,B(V)+B(V/4))`$. If $`\theta>2/3`$,
retaining the most probable high site leaves a quarter of the
high box and omits mass at most $`1/3`$. Use the pair cap
$`B(V/4,1/3)+B(V/4)`$.

In each case `exception` counts the remaining high and low
choices with binomial multiplicities. It takes the larger
of the two alternative sums before dividing by $`2^n`$.

## Reproducing the comparison

Run `python3 -BS checks/opposite_chains.py` from the repository
root with assertions enabled. The [program](../checks/opposite_chains.py)
uses rational bounds throughout. It tests the path recurrence
against direct enumeration on short paths, checks each threshold
and the next millionth, and checks the two orders of a pair.

For each length, `envelope` accounts for every pattern of the
singleton and weak cuts. Then `maximum` takes the largest bound
among $`(n+1)(n+2)/2`$ possible pairs of singleton and strong
counts. The table gives the resulting upper means $`\mu_n`$,
rounded up in millionths.

| Flags | Mean | Flags | Mean | Flags | Mean |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 282561 | 13 | 209473 | 19 | 176198 |
| 8 | 272576 | 14 | 218962 | 20 | 183656 |
| 9 | 268503 | 15 | 203473 | 21 | 169050 |
| 10 | 250948 | 16 | 197007 | 22 | 175056 |
| 11 | 246957 | 17 | 190951 | 23 | 167048 |
| 12 | 233649 | 18 | 191006 | 24 | 165296 |

For example, at 24 flags take $`\mu_{24}=0.165296`$.
Even at $`J=3.0007`$ this gives

```math
 \frac{\Delta}{24}\ge
 \frac{0.0375(1-3.0007\cdot0.165296)}{24}
 =0.0007874942075 .
```

This is the smallest certified deficit per flag from the
rounded table. It exceeds 0.000781, enough to exclude a tie
with the leading triple-rail rate in the stated measurement order.
