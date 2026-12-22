# Dependence, support and mixing

[Research home](../README.md) · [Amplitude damping](README.md) · [Balanced preparations and all ten edges](../contents.md#balanced-preparations-and-all-ten-edges) · [Checks](../checks/README.md)

The [two bounds](ten-edges.md) hold separately for changing
independent axes in each of their ranges, with a different
pair of high names allowed at every position. Here are
additional cases with arbitrary first messages, and the
extra information needed in a bank spanning both ranges.

## Perturbing the small-weight proof

Use any reference $`\pi=\bigotimes_i p_i`$ from $`0\le d_i\le.016`$,
with independent fair orientations. The physical law P on
ordered **lists of unordered pairs** can be arbitrary on its
support. Require $`P\ll\pi`$. Orient the true pairs by fresh
fair coins too. Put

```math
\begin{aligned}
 \Omega&=D(P_A\Vert\pi),\qquad r=D(P_X\Vert{\mathrm{Unif}}(5^n)),\\
 \xi&=\Omega-r,\qquad
 w=n^{-1}\sum_i|P(X_i\in H_i)-.4|.
\end{aligned}
```

Use $`m_i`$ for the reference gap at position i, namely

```math
m_i=\frac{\ell+\rho_i(1.17e_i-\ell)-1.27\kappa}{1.2736}.
```

With all entropies in nats, a sufficient estimate is

```math
\boxed{\begin{gathered}

 1.2736\left(\frac Yn-c+\frac1n\sum_i m_i\right)
 \\
 \ \le\
 1.27\,\frac{\xi}{n}+35\sqrt{\frac{\xi}{n}}+.02w .
 \end{gathered}} \quad\text{(1)}
```

We also give a [tighter estimate](#smaller-cost) of
$`15\sqrt{\xi/n}`$ for the entire right side.

In particular $`\Omega=o(n)`$ suffices for the asymptotic
exclusion since $`0\le\xi\le\Omega`$ and $`w\le\sqrt{r/(2n)}`$.
One can have strong dependence given all the remaining pairs.
The ratio of two *reference* edge masses can diverge as the
rare edge goes to zero. The constants above are uniform even
in that limit. If a new edge is possible at a position where
the reference lacks it, use a positive reference there or
the separate argument with arbitrary positions below.

### Which rows change

Fix any order. The reverse chain rule gives the exact formula

```math
\xi=\sum_i 𝔼
 D(P_{E_i\mid X_i,X_{< i},A_{>i},S}\Vert K_{i,X_i}).
 \quad\text{(2)}
```

Indeed orienting the pairs preserves divergence. Subtracting
the X divergence leaves the conditional divergence of E given
X from the reference companion channels. The later orientations
are independent coins given the later pairs, so we can omit
their values from each conditional law. Adding S leaves this
law unchanged because its likelihood averages over precisely
those later coins for a fixed prefix and current survivor.

Thus at a fine observation $`S,X_{< i},A_{>i}`$ the weights become
$`f_x K'_{xe}`$ on the actual directed edges. Given the occupied
edge and later pairs, the likelihood of the first report for
a given direction is unchanged on revealing the earlier pairs.
Given the earlier survivors, any restrictions from those hidden
pairs use the unordered current pair in exactly the same way
on reversal. The two directed weights still use one cut. An
adversarial maximizing cut can be chosen for the actual
weights, and we can test **that same assignment** under the
reference weights with the actual f. At zero probability use
any valid completion. This also applies to the paired linear
alternatives on LL.

### A logarithmic estimate without a minimum edge mass

Two changes of conditional law need an entropy bound. Let
$`Q'\ll Q`$ be the new and old probability laws and
$`\delta=D(Q'\Vert Q)`$. For $`0< t\le1/2`$, relative entropy
against the exponential tilt gives

```math
\begin{gathered}
 𝔼_{Q'}Z-𝔼_Q Z
 \\
 \le\delta/t+\frac t2𝔼_Q[Z^2\max(1,\exp(t Z))].
 \end{gathered} \quad\text{(3)}
```

This follows by bounding the Taylor remainder above and
using $`\ln u\le u-1`$.

First take Q to be the reference directed law $`f_x K_{xe}`$
and Z the surprise of the orientation given the unordered edge
under Q. Conditional on that edge each of the two possible terms
in the expectation on the right is at most
$`\sup_{z\ge0}z^2e^{-z/2}=16/e^2< 9/4`$.
Prediction by the reference orientation bounds the increase
of the binary conditional entropy by the left side of (3).
Consequently the increase is at most $`3\sqrt\delta`$, using
$`t=2\sqrt\delta/3`$ when $`\delta\le9/16`$ and the trivial
$`\ln 2`$ bound otherwise. Use continuity at zero.

Second, if $`Q\le(5/2)p`$ entrywise, use $`Z=\ln(p/Q)`$
on the support of Q. Now

```math
D(Q\Vert p)-D(Q'\Vert p)
 =𝔼_{Q'}Z-𝔼_Q Z-\delta .
```

For positive Z the second moment in (3) costs at most
$`(16/e^2)\sum p`$. For negative Z its cost is at most
$`(\ln(5/2))^2\sum Q`$. Their sum is below $`9/2`$, so the
same $`3\sqrt\delta`$ bound applies. The trivial bound here
is $`\ln(5/2)`$. There is no $`\ln(1/d)`$ penalty.

### Forecast and erasure costs

In the late calculation keep the reference tilt,
normalizer and forecasts for the actual coarse q.
The three LL choices are paired across the orientations.
On HL include $`B_z`$ in the cost of the low survivor
direction. For a given assignment all the resulting
directed costs apart from orientation entropy lie in
$`[-1,31]`$. Indeed the normalized h is at least
$`1/(4\cdot10^{10})`$, and the heights lie between
$`10^{-10}`$ and 2. The tilt gap $`a-z`$ is at least
$`10^{-10}`$. From $`1-e^{-u}\ge u/2`$ on $`[0,1]`$ and
$`1-e^{-u}\le u`$ we have $`B_z\le.17\ln(4.8\cdot10^8)`$.
The linear increment lies between $`-.17\ln 2`$ and .024.
The normalized early log costs also lie in $`[-1,31]`$.
The [relative weights](../checks/ten_join.py) lie between
.67 and 1.08. Each side has at most four sites, so each
forecast probability exceeds $`1/8`$. This gives the
upper bound $`(2934/2925)\ln 8< 3`$.
At a fine history the comparison with reference directed
weights therefore costs at most $`32\sqrt{\delta/2}`$ in
addition to the preceding orientation bound, by Pinsker.
This reasoning also covers the early estimate, since the
sorting shortcut proves the reference maximum for every f
and hence bounds each assignment separately. In raw early
units multiply by 1.17.

For the early erasure comparison, condition on S and monitor
divergence of the displayed symbols from the product reference,
also conditioning on the independent selection coins already
used. The starting divergence is $`I(A;S)+\Omega`$. At replacement
i let v be the survivor law given the other displayed outputs
and S, y the actual pair law there. Compared with the reference
erasure calculation the extra cost is

```math
D(ℳ_i v\Vert p_i)-D(y\Vert p_i).
```

Here $`ℳ_i v`$ assigns $`K_{xe}(v_x+v_e)`$ to pair xe,
at most $`5p_{xe}/2`$. The law y is its actual counterpart.
Restoring omitted earlier survivors gives the finer
conditioning in (2) **in the replacement order**.
By convexity and projection the sum of the expected
$`D(y\Vertℳ_i v)`$ is at most $`\xi`$. Thus the second
use of (3) costs at most $`3\sqrt{n\xi}`$ in sum. Conditional
Jensen for the convex compensation remains valid. At each
selected position the fine observation in the final order
also contains the skipped earlier pairs and the other
outputs in the erasure comparison. The selection coin is
independent of the physical data.

Equation (2) applies separately in the final order for
the local costs. Combining both uses and Cauchy gives a
coefficient at most $`1.17(32/\sqrt2+6)< 35`$ on
$`\sqrt{n\xi}`$. The largest absolute linear bias after
rescaling early contributions is below .02, costing at
most $`.02nw`$ on average.

Finally $`I(A;S)+J=\Delta-r`$. The discounted side charge
fits this same bound as in the product proof. The divergence
of the redrawn pairs from the product reference conditional
on $`X,S`$ is at most $`\Delta-r+\Omega`$, by exchange and
the chain rule. This also bounds the sum of the marginal
divergences. Adding the $`1.17\Omega`$ starting allowance
and the $`.10\Omega`$ allowance here, we get
$`1.27(\Delta+\xi)`$ in place of $`1.27\Delta`$.
Equation (1) follows. The [scalar checker](../checks/ten_join.py)
verifies the numerical bounds.

## Smaller cost

The right side of (1) can be replaced by
$`15\sqrt{\xi/n}`$. Here are the details of the improvement.
Write $`x=\sqrt{\xi/n}`$. If $`0< x\le.001`$, use (3)
with t equal to x for both entropy changes. On the
positive half-line $`z^2e^{-.999z}<.55`$. The orientation
second moment in (3) is at most 1.10, the other at
most $`.55+\ln^2(5/2)< 1.40`$. Thus these two changes
cost at most $`1.17(1.55+1.70)nx`$ in all.

Choose at each q a row supplied by the posterior cover.
Let U be the late directed cost excluding the orientation
entropy. It lies in $`[-.2,31]`$. At the given q, averaging
the reference cost over the **actual finer posteriors**
gives at most

```math
\begin{gathered}
 q\cdot\beta+2K_{02}(1-q(H))B_z
 \\
 \le \ln 5+.0036c+.10+.0048< 1.72.
 \end{gathered}
```

The first bound drops the nonnegative orientation entropy.
The second uses the actual covering inequality and
$`N_x-1\ge-1`$ in its notation. Thus the mean square is
at most $`30.8(1.72)+6.2< 59.2`$ by the chord of the square.
The raw early costs are at most 2.34 by the four weight
tables. At $`t=x/6`$ in (3) the second moments after
tilting are below 60 on average. All linear costs
therefore change by at most $`(6+60/12)nx`$.

Finally if the actual survivor H mass is s, the actual
loss H mass is also s. The reference companion channel
on that survivor distribution gives H mass
$`.4+(25d/6-2/3)(s-.4)`$. The discrepancy is at least
$`1.6|s-.4|`$. Project (2) and apply Pinsker to get
$`w\le x/(1.6\sqrt2)`$. The total of the two changes,
the linear costs, $`.02nw`$ and $`1.27nx^2`$ is below $`15nx`$.
At zero all the errors vanish. For $`x>.001`$ the bound
$`Y/n\le C`$ and the displayed knot credits suffice.

The [arithmetic and adverse examples](../checks/ten_change.py)
include changing the edge weight slightly and reporting
whether the survivor is high. The orientation entropy
and the erasure correction can each incur a change of
order $`\sqrt{\xi}`$ at one position. The signs of those
two changes differ in this example.

## A parity constraint of total cost one bit

Use the one-percent reference on $`n=2k`$ positions, $`k\ge2`$.
Take a fair bit of two consecutive unordered pairs as follows.
List each edge type in increasing lexicographic order.
Mark the first 25 HL-HL words, the first eight HL-LL
words, the first two HH-HL words and all three HH-LL
words. The marked probability is

```math
(25\cdot169+8\cdot91+2\cdot13+3\cdot7)/10000=1/2.
```

Condition the original law on even parity of these k bits.
Alice prepares the resulting law directly. This deletes half
the reference probability. Each block of two, and every
proper subcollection of blocks, retains its original joint
law. Thus $`w=0`$ and $`\xi\le\Omega=\ln 2`$. At $`n=10^{12}`$
the conservative estimate (1) still gives $`Y/n< c-.000010`$.
This is a sufficient length in an all-size inequality.

Yet conditioning on every **other** pair is expensive.
The remaining block bit is known from the other blocks.
For either member of a block the mean conditional
divergence from its original marginal is exactly the
entropy of that bit given the other member. This follows
by conditional independence of the remaining blocks once
the bit is given and by the unchanged two-pair marginal.
The two costs exceed .668279 and .176442 nats. Hence a
small mean **all-other-pairs** cost is a different
hypothesis. See [the numerical checks](../checks/ten_change.py)
and [a four-flag enumeration](../checks/ten_histories.py).

## An arbitrary remainder, or two different proofs

Let N consist of the small-weight positions, independent
of the **entire** remaining pair block O, which may be
arbitrary and correlated within itself. Let $`m=|N|`$.
For arbitrary joint S and R use N first and put
$`\Delta_N=I(A_N;S)+I(X_N;B,R\mid S)`$. The [subset accounting](join.md)
uses only this amount. The early erasure comparison on N
uses the marginal report from $`X_N`$. Include $`A_O`$ in the
fine likelihood, conditioning on all those pairs before
averaging their independent orientations. This retains
common cuts even if Alice acts jointly. The side comparison
needs only the earlier sides in N. For the tilts condition
on $`X_N,S`$ and use independence of the marginal redrawn
pairs **in N**. None of these steps needs independence
within O. The identity for $`\Delta_N`$ in the same proof
continues to hold with
$`Y_N^*=H(X_N\mid E_N,F)`$, since $`X_N`$ is uniform.
Thus

```math
\Delta\ge\Delta_N\ge m\kappa+\sum_{i\in N}m_i .
```

For instance the arbitrary remainder can occupy 4.064%
of all axes when N is at one percent, or .186% using the
uniform small-weight margin. This permits joint messages
across the split without restriction.

When O instead uses the independent larger-weight priors,
use the [full overlap inequality](join.md).
The projected lower bound on O and the small-weight lower
bound on N then add with a possible loss at most

```math
\frac{1.27}{1.2736}I(X_N;A_O\mid A_N,S).
```

There are additional nonnegative credits in that argument.
In particular the loss vanishes when the two survivor
blocks remain independent given S. The reply can be
joint even then. The [actual checksum tests](../checks/mixed_cost.py)
show why one cannot assume a simple sign on either of
two proposed corrections. The same argument exhibits
strictly positive overlap within the available margin.

## Mixing before the measurement

For a mixture with hidden label J and the same kernels
independent of J once their arguments are known, the loss
of yield on supplying the label is exactly

```math
I(X;J\mid E,F)\le I(X,E,F;J)=I(A;J)\le H(J).
```

Conversely we can first bound the conditional protocols
and then pay this amount in the upper bound on the
hidden protocol. This is an identity for the original
kernel probabilities. Reading the mixing choices and
later forgetting them does not restore coherent square
roots.

Mix zero and .1 with weights .9 and .1. Independently
redrawing the label at each site gives exactly the
one-percent product law. The possible charge $`I(A_i;J_i)`$
lies between .02743083557 and .02743083558 nats.
A constant first report and a uniform choice among
the eight separating cuts of the actual pair lose
between .02246800135 and .02246800136 nats **per flag**
on revealing the label. Thus the small margins cannot
be obtained simply by disclosing how each pair was made.

Use instead **one label for the whole bank**. The resulting
preparation has the same one-axis marginals and can have
strong dependence. Because the two conditional bounds
have gaps above .0000029322 and .000299508 respectively,
a single charge at most $`h(.1)<.325083`$ suffices for a
strict exclusion already for $`n\ge10000`$. These cases and
the separate support change above use actual physical
pair laws, including zeros.
