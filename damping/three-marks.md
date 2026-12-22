# The three-product sign distinguishes all five names

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

There are three contrasts. Give them equal weight.

The full likelihood has five distinct rows in each coordinate. Waiting helps on the
one-percent law. But when the prior is free, the **same cut is
forced before or after the sign** and the best yield falls short
of omission. One exact feature of the optimal prior is a pure
three-way parity bias in the high names.

Here are enclosing intervals in bits per saved triple. Omission
attains $`3\log_2(6)/2`$ on both input classes.

| Input | Compulsory early | Late |
| --- | --- | --- |
| One percent | [3.77691081771, 3.77691081772] | [3.78112844220, 3.78112844221] |
| Any joint law | [3.83064024650181, 3.83064024650182] | Same |

On the one-percent law, using the late kernel for the **opposite**
sign gives [3.76693474812, 3.76693474813]. The public sign matters
even with a common preparation and unrestricted joint replies.
The previous [two-product control](combined.md)
scored about 3.658541 late here and 3.796581 with free preparation.
The new test improves those absolute scores but still trails
omission at 3.87744375108… and the [weak W control](gain.md)
at coefficient $`91/2000000`$, which beats omission by more than
$`4.78098\cdot10^{-14}`$ per triple. The [weak experiments](marked-gain.md) address
another class of first measurements.

## From the original amplitudes

For the qubit channel with Kraus operators
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$,
send the equal coherent sum of all ten two-site occupations
with orthogonal retained labels. Bob measures count alone.
Every one-count orientation has amplitude $`\sqrt{v(1-v)/10}`$
with the complementary site stored in the environment. On the
one-count event of probability $`2v(1-v)`$ all twenty orientations
therefore have equal weight.

On three saved events Alice can prepare any prior p on the
1,000 unordered-pair words a. For each tuple g of site
permutations give the corresponding public filter squared
diagonal $`10^3p(g^{-1}a)/120^3`$. The column sums are one by
transitivity, with public probabilities $`120^{-3}`$. Relabel the
labs consistently. The loss coordinates are merely reindexed.
The one-percent law uses independent edges with masses .01
on 01, .13 on each cross edge from 01 to 234, and .07 on
each remaining edge.

On survivor triples x form products W, U, V of the lists
$`(1,-1,0,0,0)`$, $`(1,1,-1,-1,0)`$, $`(1,1,-1,0,-1)`$ respectively.
Use $`b_s(x)=(3+s(W+U+V))/6`$ for $`s=\pm1`$. Alice announces
three separating bipartitions r from her a and the public s.
The two local diagonal amplitudes are $`\sqrt{b_s(x)}`$ and
$`\sqrt{K_s(r\mid a)}`$. With loss word e given by the opposite
endpoints,

```math
\begin{gathered}
 P(a,x,e,s,r)= p_a h^s_{ae} K_s(r\mid a)/48,
  \\
 h^s_{ae}=3+s(W(x)+U(x)+V(x)).
 \end{gathered}
```

Use zero for incompatible orientations. Early commitment
requires $`K_+=K_-`$ and Bob still uses this exact likelihood.
Complete every null column by separating the smaller endpoint
on each axis. The operators are complete separately on the
entire local bases. In particular the prior cannot be chosen
anew for each sign.

Plus numerators 1 through 6 occur 13, 38, 24, 40, 6, 4 times.
The checker compares all 25 settings of the other two letters
for each row and verifies five distinct rows. By symmetry
this holds in all positions. Only the coarse sign is measured.
A deterministic sufficient statistic must determine its
numerator. [Reading a hidden binary setting](sixteen.md)
also has a cost even with redesigned replies.

At fixed e,s,r each survivor word specifies a distinct Schmidt
label a. Bob can reveal the survivor sides, already determined
by e,r, and Alice can then recover e from her own pairs and
announce it. The conditional pure spectra achieve
$`Y=H(X\mid E,S,R)=H(A\mid E,S,R)`$ on repetitions. Conversely
giving both labs these pure labels and dephasing each pure
state in its Schmidt basis gives a separable comparator of
relative entropy Y. Data processing and the target maximally
entangled projection bound distillation at vanishing error
as in [the bank argument](counted.md#what-repetition-costs).

For omission, the two orientations at any position given a,r
are fair. The product of side sizes is at most six, giving
the upper bound by log rank. On the one-percent input choose
a two-site side c with probability $`.4-3p_c`$ per edge c at
each position, then a uniform crossing edge. Each edge ij
crosses with probability $`6p_{ij}`$. Bayes reversal realizes
the joint law on the specified prior and attains the bound.

## Upper prices and rational replies

Write $`n^s_a=\sum_e h^s_{ae}`$. Both signs have positive
probability on every pair word. At each r,s forecast the
posterior of a at e proportionally to $`z_a h^s_{ae}`$ over
**all** compatible a, taking $`z_a>0`$. Its log cost on a,
conditional on the sign, is

```math
g_{sr}(a)=\frac1{n^s_a}\sum_{e:h^s_{ae}>0}
 h^s_{ae}\log_2\frac{\sum_j z_j h^s_{je}}{z_a h^s_{ae}} .
```

Cross entropy bounds Y by the p-average of
$`\sum_s(n^s_a/48)\max_r g_{sr}(a)`$. For early timing move
the maximum outside the sign sum. In that case one forecast
vector z per cut suffices for both signs. No restriction to
symmetric competitors enters either inequality.

[The checker](../checks/marks.py) uses 48 relabelings. Permute axes,
exchange 0 and 1 on **an even number** of axes and exchange
3 and 4 simultaneously on all axes or none. It checks the
whole likelihood and fixed law, transports each cut to its
least representative and retains every compatible input there.
The 181 representative cuts have 26,912 cells (cut, input)
among them, accounting for all 512,000 labeled cells per sign.
The 56 edge orbits group identical price comparisons.

For each timing or sign, [the seeds](../checks/mark-inputs.json) give trial
prices in nats scaled by $`10^{14}`$ per edge orbit and positive
trial masses for a list of cut orbits. All IDs are zero-based
lexicographic triple indices, using increasing pairs and the
five singletons before the ten pairs for cuts. The forecast
routine updates positive within-cut distributions by multiplying
by $`\exp(1.5(g-\text{price}))`$ in natural units and normalizing.
Divide the resulting weights by the input sign numerators
summed over orientations, using 48 for early. Round to
positive integers. This step proposes forecasts only.

For the actual witness coarsen these forecast weights to a
$`10^{-11}`$ grid. Multiply by the given cut masses and normalize
the resulting cells within each edge orbit. Round down to
shares in units of $`2^{-64}`$ and add the remainder to a
largest share. Average at each cut over its stabilizer.
Multiply by the whole prior mass of that edge orbit. Spread
this joint law uniformly over the 48 relabelings. The
stabilizer average makes each transport to a particular cut
identical. The code checks the marginal at every labeled
input and pins the integer tables by SHA-256. Divide by
the given prior to obtain the stochastic kernel, with one
table for early and two for late. This is a formula for the
actual kernel, without a public random relabeling choice
inside the reply.

The lower calculation uses the true posterior in each
positive row. The upper uses the uncoarsened positive
forecasts also on all unused actions. Late positive and
negative sign contributions are in [1.89460947460, 1.89460947461]
and [1.88651896760, 1.88651896761]. Early uses 27 cut
orbits, late 25 and 24 respectively. No uniqueness is
claimed on the one-percent prior.

## Why optimizing the input forces one cut

Let $`r_*`$ use the part 01 everywhere. First restrict to this
cut, and write M for the exact optimum on the 216 crossing
words. The twelve free seed integers normalized over these
words give a rational q. The key is the parity of the high
word, the number of 2s in the low word and the smaller of
its 3 and 4 counts. Using q as its own forecast, let L
lower-bound its score and U upper-bound the largest combined
price. The checker proves the stated free interval and

```math
\min q_a>1/250,\qquad
 56\cdot250\sqrt{2(U-L)}< 10^{-6}.
```

Take any optimizer P on this simplex. Relative to q the
mean posterior divergence at the records $`y=(e,s)`$ is at
most $`U-L`$ bits by the cross entropy comparison. Put
$`r_a=P_a/q_a`$ and $`r_y=P_y/q_y`$. By Pinsker on each
positive trial incidence,

```math
\begin{gathered}
 q_a P(y\mid a)|r_a-r_y|
 \\
 \le P_y\|P_{A\mid y}-q_{A\mid y}\|_1
 \\
 \le \sqrt{2(U-L)}.
 \end{gathered}
```

A zero actual row has zero ratios on all its incidences.
Hold the high endpoints fixed, use them as losses with minus
sign and vary the low word. The transition probability is
at least $`3/48=1/16`$. With the low endpoints fixed as losses
and plus sign every high word gives at least $`4/48=1/12`$.
These two shared records connect any pair of inputs.
Since $`2(16+12)=56`$, all ratios differ by less than $`10^{-6}`$
and average to one. In particular P is interior.

The combined log costs at P are derivatives of the
homogeneous entropy in the prior, since differentiating the
logarithms adds terms that cancel within each row. At this
interior optimum they all equal M. Any second optimum has
zero posterior divergence from P, so the same shared records
force identical ratios and uniqueness.

Now price a realized sign at a crossing word by its actual
$`g_{sr_*}(a)`$ at P. Price each sign at any outside word by M.
The average over signs is exactly M on **every** input. Relative
to the q forecasts the crossing prices change by at most
$`\log_2((1+10^{-6})/(1-10^{-6}))< 10^{-5}`$. Before this
correction the checker bounds every unused cut's forecast
cost below the q prices on crossing words and L outside,
with margins above .01608188 and .03568378 bits for plus
and minus. Thus even for arbitrary priors with zeros and
arbitrary stochastic replies,

```math
Y\le M-.016\,\Pr(R\ne r_*).
```

Equality at M forces this cut and the unique restricted law.
The full upper proof covers both timings.

## An exact parity law

Write H and L for the high and low endpoint triples at
$`r_*`$. Independently draw the uniform subset J of positions
with a high survivor. The losses are $`H_{J^c},L_J`$.
For every proper subset J, the sign depends only on the surviving
low names. At fixed J the entropy contribution is at most

```math
H(H_J\mid H_{J^c})+
 H(L_{J^c}\mid L_J,S).
```

For J full use $`H(H\mid S)`$ since the sign depends only
on H there. These bounds follow by dropping conditioning
and all are attained simultaneously by the product between
the two endpoint words with the given marginals. Equality
for J full requires independence of H and L given the sign
there. Plus has strictly positive likelihood depending only
on H, so undoing this tilt gives independence already before
the sign.

Uniqueness and the even exchanges imply uniformity of H
within each parity class. Write t for the odd probability
and h for binary entropy in bits. All proper marginals of H
are uniform. On J full the minus probability is zero at
even parity and 1/3 at odd parity. Averaging the high terms
over the eight J therefore gives

```math
[5+7h(t)+t h(1/3)-h(t/3)]/8 .
```

Differentiation shows that the unique maximizing t solves

```math
27(1-t)^{21}=4t^{20}(3-t).
```

The left side decreases and the right side increases on
the unit interval. The root lies between .5036 and .5037.
The high names have a genuine three-way dependence invisible
in every two-position marginal.

## Actual costs

[The history enumeration](../checks/cost_triples.py) uses the pinned
late policy and the rational free trial. The following
numbers are truncated to six decimal places with bits per
triple for entropies. D denotes the loss sides.

| Quantity | One percent | Free trial |
| --- | ---: | ---: |
| $`3\log_2 5-H(X)+I(A;S)`$ | .001685 | .089765 |
| $`I(X;R\mid S)`$ | .084210 | 0 |
| $`I(A;D\mid S,R)`$ | .095048 | .045307 |
| $`I(X;E\mid S,R,D)`$ | .003712 | .000071 |
| $`H(X\mid A,S)`$ | 2.865505 | 2.828886 |
| $`H(X\mid E,S)`$ | 5.407685 | 3.830640 |
| Fine zero probability fraction | .007600 | .014923 |
| Fine below .16 | .011644 | .022882 |
| Coarse zero probability fraction | 0 | 0 |
| Coarse below .38 | .121127 | .289611 |

The first four entries sum to $`3\log_2(5/2)-Y`$ by expansion
using $`H(D\mid A,S,R)=H(X\mid A,S)`$. Only the one-percent
first entry fits the leading allowance .0033780328… bits.
The [fine test](bias.md) conditions on A,S and the
earlier survivors. The [coarse test](side-odds.md)
conditions on S,R, later pairs and earlier loss sides.
Compute the fraction of contexts by actual mass, averaging
coordinates and all six orders. The lifted policies are
permutation invariant, so every order gives the same results.
Neither floor suffices. The [small residual entropy
test](sharp.md) also leaves these policies open.

Exposing $`W+U+V`$ first leaves at most 3.51471110 bits on
the one-percent input and 2.80585770 on the free trial.
Exposing all three products leaves at most 2.86956843 and
2.23858397 respectively. These bounds use the entropy of X
given E and the disclosed value before any reply. They apply
to these two fixed priors even after redesigning that reply.

## Repetition and channel accounting

Repeat the sign measurement independently on each triple
and keep its whole vector. Even for a joint prior and joint
cut replies, conditional subadditivity bounds the yield by
the sum of marginal triple yields. Given that triple's
pairs and sign, other groups give no further orientation
information there, so the marginal kernel is legal. For
early commitment the marginal kernel depends only on that
triple's pairs. Product repetition attains the bounds.
This statement requires a product first channel with the
actual sign vector. It does not address an arbitrary joint
first measurement or coherent garbling of the vector.

For triple yield Y set $`y=Y/3`$. The direct five-site rate is
$`[2v(1-v)y+v^2\log_2 10]/5`$, counting both survivors as
rank ten. In the [eight-site split](counted.md#two-normalizations)
the one-count rate is
$`3v(1-v)^2[\log_2(3)/3+2y/3]/8`$ with no extra credit.
Both leading slopes must beat $`\log_2(3)/3`$, requiring
$`y>5\log_2(3)/6`$. The following are outward ceilings.

| Input | Ebits per flag | Direct slope | Split slope |
| --- | ---: | ---: | ---: |
| One percent, late | 1.260377 | .504151 | .513215 |
| Free | 1.276881 | .510753 | .517341 |

Besides count records, a triple can use 21 public bits for
preparation, one sign, twelve for the cuts, three for sides
and seven for recovered losses before concentration.
The split also reports the part and projection. There is no
initial shared entanglement, side channel or secret selector.

For a concrete repetition bound take 300,000 collected triples
and target 1,100,000 Bell pairs. Each positive conditional
Schmidt probability exceeds $`1/256`$ in the rational early,
late and free constructions. The checks cover respectively
1,264,108, 1,193,988 and 3,348 positive histories. The
independent surprises in bits lie in $`[0,8]`$ with mean above
3.776. The expected mass above probability $`2^{-1100001}`$
is below $`\exp(-112)`$ by the bounded-sum inequality. Abort
if that mass on the realized labels exceeds half, otherwise
project it out and abort on the excluded outcome. The conditional
failure probability is at most twice the mass in either case.
On success all normalized probabilities are at most
$`2^{-1100000}`$, sufficient for exact conversion by majorization.
Using a product fallback gives trace norm error below
$`4\exp(-112)`$ plus twice the probability of collecting too
few flags. At fixed interior v the latter goes to zero with
collection slack. These sufficient counts do not estimate
laboratory precision.

## Integer verification

Use [the joint history check](../checks/cost_triples.py), which
uses [the orbit prices](../checks/marks.py), and the separate
[setting calculation](../checks/binary_marks.py).

All decisions after constructing integer candidates use
integer ratios. For a log ratio at least one take out its
power of two, round the mantissa down to a multiple of
$`1/1024`$ and evaluate the remaining log as a second term.
Use the positive odd series for $`2\mathop{\mathrm{atanh}}\nolimits  r`$
where $`r=(x-1)/(x+1)`$ for each ratio x. At scale $`2^{84}`$
floor 30 terms on the grid and four on the remainder.
The tails are less than one scaled unit each by the geometric
bounds at $`r\le1/3`$ and $`r\le1/2048`$. Hence 31 units for
the log of two and 36 for the whole residual natural log
suffice. Divide outwards. A separate check compared 2,048
seeded fractions and 100 powers of two to high-precision
or exact references. Perturbations of a free numerator and
a late cut mass were both rejected. Expanding the rational
policies to every labeled cut and recalculating in floating
point reproduced each of the three fixed-input contributions
within $`10^{-12}`$ bit. The interval proof uses the integer
comparison at the representatives.
