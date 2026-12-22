# Sharing signals at a fixed positive strength

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

The [one-sign ceiling](sums.md) limits an entire sum of
triple products to constant total gain. A **string** of reports
on the same triples behaves differently. The protocol below
has a gain proportional to the number of triples, even on a
connected network of arbitrarily many signals. The proof keeps
a fixed strength as the number of signals grows. It does not
infer that conclusion from a Taylor series at each size.

Use the [five-site input, order and score](sharing.md#physical-order-and-exact-score).
Let $`H`$ be a collection of $`m`$ distinct triples on $`n`$ axes. Each
axis occurs in at most two triples, and two distinct triples
meet in at most one axis. Use natural logarithms in the proof.
If there are no triples the rate is exactly the independent
one. Strict improvement assumes at least one triple.

**Claim.** For any $`0 < t\le 1/125000`$, the complete four-sign
experiment of [the six-axis example](sharing.md#two-measurements),
extended below to $`m`$ signs, has yield

```math
Y\ge \frac n2\ln 6 + 0.000027\,m t^2 . \quad\text{(1)}
```

For a connected cubic simple graph take one axis per graph
edge and one triple per vertex, consisting of its incident
edges. The complete graph on four vertices gives the six-axis
example. Cycles of length at least three in two rows with
corresponding vertices joined give arbitrarily large connected
examples. Here $`3m=2n`$, and at the same individual coefficient
cap $`t`$ the upper gain for disjoint signed triples is
$`0.00004812(n/3)t^2`$ nats. Thus the lower gain in (1) exceeds
that ceiling by a factor above 1.12. The shared experiment
has twice as many terms. At the largest indicated $`t`$, (1) gives
over $`1.66\cdot10^{-15}`$ ebits per success. Throughout the
stated range the gain of this construction is less than
$`7.89\cdot10^{-15}`$ ebits per success. The better tuned
[disjoint construction](gain.md) guarantees about
$`1.59\cdot10^{-14}`$ per success. The present preparation
cannot beat three rails.

## Preparation and completion

Let $`f=(1,-1,0,0,0)`$, $`c=121/320`$, $`\mu=64ct`$, and use
$`U_j,V_j,Q,D`$ from [the six-axis protocol](sharing.md#the-same-preparation-and-reply-for-both).
The first two symbols are respectively the triple product
of survivor marks and the product of occupied mark sums.
Each axis has the same marks across the triples that use it.
For activities $`u_j`$ let $`M_H(u)`$ be the sum over all matchings
$`K`$ in $`H`$ of $`\prod_{j\in K}u_j`$, including one for the empty
matching. A matching is a set of pairwise disjoint triples.
A scalar argument denotes the same activity on every triple.
Write $`H-K`$ for the triples **avoiding the vertices** of all
members of $`K`$, and $`H-j`$ analogously. Deleting a single triple
without its neighbors will be specified explicitly.

Alice prepares the mixture with weights $`\mu^{|K|}/M_H(\mu)`$
using $`D`$ on covered axes and $`Q`$ on the others. Bob reports all
signs $`b_j=\pm1`$ by the probability

```math
2^{-m}\prod_{j\in H}(1+t b_j U_j(X)).
```

The signs are independent conditional on $`X`$. Their marginal law
can have correlations.
For Alice's reply, take the same mixture, condition the $`D`$ choices
on each $`j\in K`$ on small mark parity $`-b_j`$ and multiply the
remaining word weight on $`J=H-K`$ by

```math
A=M_J((ct b_j V_j)_{j\in J}).
```

Report the individual cuts. Their split axes need not identify $`K`$
uniquely. Include $`K`$ in the report for all estimates. Divide by
the prior on each word. Use any crossing tuple on zero columns.

To verify completeness, in the original mixture expand each
$`\mu D^j`$ into the conditioned term plus $`ct b_j V_j Q^j`$.
This is the [one-triple identity](sharing.md#the-same-preparation-and-reply-for-both).
After fixing the conditioned terms $`K`$, the corrections range
over exactly the matchings on $`J`$. This proves the wordwise sum
before any use of Bob's probabilities. It also explains why
independent attempts to repair the signs could give conflicting
assignments on one axis.

All the matching sums used for amplitudes are positive. For
$`|u_j|\le ct`$, put $`r=0.38t`$. The ratio of a matching sum to
the sum deleting a single triple $`j`$ but keeping its neighbors is
between $`1-r`$ and $`1+r`$. Indeed the ratio is one plus $`u_j`$
times the factor for deleting at most three more triples, the
neighbors of $`j`$. By induction on the number of triples the latter
factor is at most $`(1-r)^{-3}`$, and $`ct/(1-r)^3\le r`$.
This works for all subfamilies and hostile signs, including
the conditional activities below.

## A reference experiment for calculating entropy

Use the reference law $`P_0`$ with the original matching weights,
the independent cut choices and uniform ordered crossing pairs
on each cut. For covered triples the report signs are fixed by
the small marks. All remaining signs are independent fair coins.
This reverses the order in a sum only. Conditional on fixed cuts
and $`K`$, the endpoints and orientations under $`P_0`$ are independent
of those free signs. The **actual** law $`P`$ has density

```math
W=A B,\qquad B=\prod_{j\in H}(1+t b_j U_j).
```

Indeed fixing $`|K|`$ signs in $`P_0`$ removes the same number of fair
factors that Alice's conditioning multiplies by two. Write $`R`$
for $`K`$ and all cuts, and $`Z=(R,E,b)`$. With $`\overline W`$ the
$`P_0`$ conditional mean of $`W`$ given $`Z`$, the exact score is

```math
\begin{aligned}
 Y={}&nh+\delta\,𝔼_P\sum_i \sigma_i\\
     &-𝔼_P\ln B-𝔼_P\ln A\\
     &+𝔼_P\ln\overline W .
\end{aligned} \quad\text{(2)}
```

Here $`h=\ln(6)/2`$, $`\delta=\ln(3/2)/2`$, and $`\sigma_i`$ is plus
one for a large-side survivor, minus one otherwise. Under $`P_0`$ the
survivor box given $`Z`$ is uniform. Its log size is
$`nh+\delta\sum\sigma_i`$. The density within that box changes
by $`W/\overline W`$. This gives (2), including the actual mass
of every leaf.

### Summing signs exactly

Put $`\lambda=ct^2`$, $`q=\lambda/27`$, $`a=1-t/1728`$.
Conditional on $`R`$ integrate the free signs in $`W`$. In the matching
sum this replaces $`ct b_j V_j`$ by $`\lambda U_j V_j`$.
On $`J`$ the marks are on the large sides, so $`U_j V_j`$ is the
indicator that all three survivors are marked. Its $`P_0`$ mean is
$`1/27`$. On a covered triple the three factors at the small marks
give $`𝔼_0 b_j U_j=-1/1728`$, since the mean of $`f`$ at a
survivor is the small mark sign divided by 12. Integrating
the ordered pairs therefore gives

```math
𝔼_0[W|R]=a^{|K|} M_J(q).
```

The calculation uses independence on disjoint triples in each
monomial. As a normalization check, $`\mu a+q=\mu`$.

Given $`R`$ under $`P`$, the free axes now have a useful mixture law.
Choose an additional matching on $`J`$ with weight $`q`$ per selected
triple, and on its triples condition all survivors to be marked.
All other free axes are unchanged. Covered triples, independent
of these choices, have the density $`(1+t b_j U_j)/a`$ on their
own three axes. For $`j\in J`$ put

```math
\begin{aligned}
 \rho_j&=M_{J-j}(q)/M_J(q),\\
 F_*&=𝔼_P\sum_{j\in J}\rho_j,\\
 m_*&=𝔼_P |J|.
\end{aligned}
```

Each possible member of a positive matching mixture has
probability at most its activity, by removing it. Thus
$`1-4q\le\rho_j\le1`$, since at most four triples touch $`j`$
including itself. The exact relation

```math
𝔼_P|K|=\mu a F_*
```

follows by adding $`j`$ to $`K`$, with ratio $`\mu a\rho_j`$, and
counting every member of the enlarged matching once.
In particular $`m_*\ge m(1-4\mu)`$.

### Gain in log size

Each additional selected triple contributes three to the mean
sign sum, with selection probability $`q\rho_j`$. On each covered
axis the $`P_0`$ mean of $`\sigma_i f(X_i)`$ is minus five times the
mean of $`f(X_i)`$, by the side sizes. Hence each covered triple
contributes $`15t/(1728a)`$. The total gain in log size is exactly

```math
\delta\left(3q F_*+\frac{15t}{1728a}𝔼_P|K|\right)
       =\delta\,\frac{18c}{27}t^2 F_* . \quad\text{(3)}
```

### The price of Bob's entire report

Use the actual forward order. Conditional on $`X`$ each nonzero
product costs $`\psi(t)=[(1+t)\ln(1+t)+(1-t)\ln(1-t)]/2`$
in $`𝔼_P\ln B`$. Its second derivative gives
$`\psi(t)\le t^2/[2(1-t^2)]`$. Compute $`X`$ from the original prior
mixture over matchings, **before** the reply. A $`Q`$ axis gives a
mark with probability $`1/3`$ and a $`D`$ axis with $`5/12`$.
Covering an axis multiplies the probability by $`5/4`$.

For a given triple $`j`$, its own prior selection has probability
at most $`\mu`$. Otherwise up to three distinct neighbors can
each cover one position. The probability of containing any
specified $`k`$ neighbors is at most $`\mu^k`$, zero when incompatible.
Expand the product of the three factors $`1+\mathbf{1}_{\mathrm{covered}}/4`$.
Since $`j`$ itself excludes all its neighbors, the bound is

```math
\begin{aligned}
 𝔼_P\ln B &\le m t^2 B_*,\\
 B_*&=\frac{\mu[(5/4)^3-1]+(1+\mu/4)^3}{54(1-t^2)} .
\end{aligned} \quad\text{(4)}
```

### The price of Alice's joint tilt

Fix $`R`$ and the ordered pairs $`(X,E)`$. Without the matching
multiplier $`A`$ the free signs
would be independent with means $`tU_j`$. Denote this sign law
by $`P_1`$. Multiplying by $`A`$ and normalizing gives their actual
conditional law. The conditional mean of $`\ln A`$ is therefore
$`\ln M_J(\lambda U V)`$ plus the relative entropy to $`P_1`$.
The first term is at most $`\lambda\sum_{j\in J}U_j V_j`$ by
including even intersecting products, all nonnegative.

For the divergence use the chain rule in any fixed order on $`J`$.
At the next sign $`j`$ the $`P_1`$ law is tilted by $`1+z b_j`$. In the
matching sum the already fixed signs use their actual values.
The future signs enter by their means, since the polynomial is
multilinear. Split into matchings omitting and including $`j`$.
The factor $`z`$ is $`ct V_j`$ times the ratio for deleting its
neighbors after omitting $`j`$. Thus $`|z|\le ct|V_j|/(1-r)^3\le r`$.
This binary tilt has exponential parameter $`\mathop{\mathrm{atanh}}\nolimits z`$.
Its divergence is bounded by half the squared parameter since
the second derivative of the log normalizer is a variance at
most one. Use $`|\mathop{\mathrm{atanh}}\nolimits z|\le |z|/(1-r^2)`$.

Under the free-axis mixture a given $`j`$ is touched with probability
at most $`4q`$. Otherwise the means of $`U_j V_j`$ and $`V_j^2`$ are
$`1/27`$ and $`8/27`$ respectively. Both are bounded by one. Hence

```math
\begin{aligned}
 𝔼_P\ln A &\le m_*t^2 A_*,\\
 A_*&=c(1/27+4q)\\
 &\quad+\frac{c^2(8/27+4q)}{2(1-r)^6(1-r^2)^2}.
\end{aligned} \quad\text{(5)}
```

### The entropy already visible in a row

The last term in (2) is $`D(P_Z\Vert P_{0,Z})`$. Drop the
nonnegative divergence on $`R`$,$`E`$, then use the sum of the
single-sign marginal divergences as a lower bound against
independent fair signs. Keep only $`j\in J`$ with all three
**losses** marked. This event has probability $`\rho_j/27`$
given $`R`$ by the free-axis mixture. On this event the survivors
at $`j`$ are necessarily neutral. Every product touching $`j`$
vanishes on the survivor side. Averaging all other free signs
in $`W`$ therefore leaves the $`j`$ sign tilted exactly by
$`1+ct b_j V_j`$, with $`V_j=\pm1`$ determined by $`E`$. Averaging
further over survivors does not change that bias. Since
$`\psi(ct)\ge c^2t^2/2`$,

```math
𝔼_P\ln\overline W\ge \frac{c^2}{54}t^2 F_* . \quad\text{(6)}
```

This is a calculation in the original squared-amplitude law.
No loss label becomes available to Bob or Alice for making
either decision. Omitting (6) would lose the small sign.

### Putting the estimates together

Equations (2)–(6) give a lower coefficient of $`mt^2`$ equal to

```math
\begin{aligned}
 &(1-4\mu)[(1-4q)D_*-A_*]-B_*,\\
 &D_*=\delta\,18c/27+c^2/54 .
\end{aligned}
```

The bracket is positive. Replacing $`t`$ by its upper endpoint in
each unfavorable term and using $`\ln(3/2)>0.40546510`$ yields
more than 0.00002722. [The rational checks](../checks/growth.py)
also verify the elementary one-triple moments and the two
matching laws on the six-axis and prism examples. At zero
the coefficient of this lower estimate tends to
$`[2(9\ln(3/2)-1)c-7c^2-1]/54`$, about 0.000048098.
No optimality of this bound or of these filters is assumed.

## Comparing against freely tuned disjoint triples

A second calculation gives a complementary estimate.
Use the same $`R`$, $`Z`$ and $`W`$ as in (2). Set $`F_j=\prod_{i\in j} f(E_i)`$.
For each $`j\in J`$ write

```math
d_j=U_j+c(V_j-F_j).
```

This vanishes if all its survivor sides are small. Otherwise
assign $`j`$ to the last of its large survivor sides in the axis
order. Its value is bounded by 1.4 and is proportional to
the centered $`f`$ on that last side. Thus, given $`Z`$, the product

```math
T=\prod_i\left(1+t\sum_{j\ \mathrm{assigned\ to}\ i} b_j d_j\right)
```

is positive and has mean one under the uniform survivor box,
by integrating in reverse order. Hence the entropy cost
$`𝔼_P\ln(W/\overline W)`$ is at least $`𝔼_P\ln T`$.

Given $`R`$, $`X`$, $`E`$ and all other signs, the conditional mean of
$`b_j`$ on $`j\in J`$ is

```math
\frac{t(U_j+cV_j u)}{1+ct^2U_j V_j u},
```

where $`u`$ is the matching ratio for removing j's neighbors
after omitting $`j`$. Thus its magnitude is at most $`1.4t`$ and
its distance from $`t(U_j+cV_j)`$ is at most $`0.48t^2`$.
Here $`|u-1|\le1.25t`$ by the insertion bounds. If $`d_j`$
is nonzero then $`F_j=0`$. Consequently the linear term of
the log expansion has expectation at least
$`t^2𝔼_P\sum_{j\in J}d_j^2-1.4(0.48)mt^3`$.
The diagonal quadratic term removes half the first quantity.
For a pair assigned together, condition on all but the first
sign. Its mean bounds the absolute cross term by $`1.4^3 t^3`$
times the probability of sharing that assignment. At most
$`m/2`$ pairs occur since each axis has degree at most two.
The remaining tails total at most
$`mt^3 2.8^3/[3(1-2.8t)]`$. The three error coefficients
sum to less than ten.

Keep only the free triples untouched by the additional
matching. Their total expected number is $`F_*`$ and the
mean square there is $`(1+2c+7c^2)/27`$, using the same
three moments as before and $`V_j F_j=F_j^2`$.
Subtracting the cost from (3), with $`\alpha=\ln(3/2)`$, gives

```math
\begin{aligned}
 Y-nh&\le \gamma\,t^2 F_*+10mt^3,\\
 \gamma&=\frac{2(9\alpha-1)c-7c^2-1}{54}.
\end{aligned}
```

Use $`F_*\le m\le 2n/3`$ to get the stated upper comparison.
It applies to this particular preparation, reply and strength
range. The [all-strength limitation](overlap.md) uses other
information and permits arbitrary preparation.

## What is coupled, and what is still lost

For an all-mark survivor string the log likelihood has a
nonzero Walsh coefficient $`b_j\mathop{\mathrm{atanh}}\nolimits t`$ on each
triple. Thus it cannot factor across any division crossed by
a triple. Alice's main tilt also has a nonzero mixed difference
of its logarithm across any such division. Use one-mark words
with fixed small neutral endpoints. The prior there is constant.
With variables $`v_i=\pm1`$ giving their mark signs, the log
of the matching polynomial has the triple coefficient
$`ct b_j+O(t^2)`$ uniformly as follows. Flipping any incident
axis affects at most two terms containing it. Omit both
triples, then restore either one. The resulting multiplier
is one plus the sum of their activities times ratios for
deleting at most three remaining neighbors each. Those
ratios are in $`[(1+r)^{-3},(1-r)^{-3}]`$, independent of the
flipped mark. Their deviations from one are below $`2t`$.
The log differs from the sum of the incident activities
by less than $`4t^2`$ using $`|\ln(1+u)-u|\le u^2/(2(1-|u|))`$.
The omitted logarithm has zero $`j`$ coefficient, and distinct
triple characters are orthogonal. Thus the coefficient
cannot vanish. These are whole instruments, not a lottery
of disconnected ones.

The entire initial survivor law is the original matching
mixture of the two [five-site marginals](sharing.md#prior-ranks-and-reconstruction).
Each axis is covered with probability at most $`2\mu`$, so
its mark probability is at most $`1/3+2\mu/12`$. By marginal
subadditivity and the binary divergence from $`2/5`$, the
initial cost is above $`0.00945n`$ nats. The two-way yield per
success after this preparation is below 1.3083 bits, even
with PPT continuation. The actual orientation information
about the word in the cuts is at most $`mt^2`$ nats by data
processing through the sign report and comparison to fair
coins. These are separate necessary tests.

Use the [bank argument](sharing.md#physical-rates) for each
finite $`n`$. Every actual Schmidt rank is the product of the
appropriate side sizes, between $`2^n`$ and $`3^n`$. All likelihood
factors on the supported cuts are positive. The matching ratio
test gives a worst-case ratio of unnormalized cell weights
within a fixed loss row at most
$`[(1+r)(1+t)/((1-r)(1-t))]^m`$. Thus the self-information
in bits is bounded by $`n\log_2 3`$ plus the binary log of this
ratio. At per-axis backoff $`b`$ bits the same truncation proof
works uniformly with enough independent groups, since $`m\le2n/3`$.
There is no paid seed. The report has $`m`$ bits and the number
of matchings, cut tuples and orbit labels may be exponential.
The proof claims no efficient general implementation.
Linear gain on these connected networks is a statement about
growth at a specified strength, not optimality or a leading
gain over three rails.
