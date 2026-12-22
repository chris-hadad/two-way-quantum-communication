# The fixed one-percent input

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

On this input the order is strict. Omitting the weak sign earns the
most. When the sign is compulsory, waiting to choose the cuts earns
more than choosing them early. In addition, the optimal joint laws of
the cuts and words are unique for each timing, after merging repeated
labels of the same cuts.

The table gives enclosures in **nats per triple** after multiplying
by $`10^{32}`$. Losses are relative to $`L_0=\frac32\ln 6`$.

| Quantity | Lower | Upper |
| --- | ---: | ---: |
| Early loss | 6617624854560801903413 | 6617624854560801903414 |
| Late loss | 5435493939877397885297 | 5435493939877397885298 |
| Gain from waiting | 1182130914683404018115 | 1182130914683404018116 |

The gain is about $`1.182130914683404\cdot10^{-11}`$ nats per triple.
The program brackets the two late signs separately. Both fall in the
printed late interval. This precision alone does not prove equality
of the two separate values.

The [price and support calculation](../checks/weak_timing.py)
uses integer log bounds and exact comparisons. A separate
[calculation](../checks/weak_support.py) first shows why
retaining all cuts would fail, then repairs the two signs.
A numerical fit only proposes prices.

## Physical problem

Number the five sites from zero. On one axis the probability of a pair
is respectively $`7,13,1`$ divided by 100 according as it contains zero,
one or two sites from $`\{0,1\}`$. Take the product prior $`\pi`$ on
three axes. Every pair word has eight fair orientations. Each site
has one-axis inclusion probability $`2/5`$, hence the survivor word is
uniform. Write

```math
\begin{gathered}
 f=(1,-1,0,0,0),\\
 n=(0,0,1,2,-3),\\
 b_s(x)=1+s\left(\tau\prod_i f(x_i)+
              \xi\sum_i n(x_i)\prod_{k\ne i}f(x_k)\right),
 \end{gathered}
```

where $`10^{29}\tau=4547580510346296454907596`$
and $`10^{29}\xi=759170852437784893`$.
The physical likelihood is $`b_s/2`$. Each sign has unconditional
probability one half. Each $`b_s`$ belongs to $`(0.9999,1.0001)`$.

The baseline is attained by taking a two-site small part with
probabilities $`19,1,37`$ divided by 100 in the same three classes,
then a uniform crossing pair on that cut. The checker verifies that
the product of these mixtures gives $`\pi`$. With the sign omitted,
fair orientations give at most $`L_0`$ by counting the survivor box
sizes for each cut. The mixture attains the bound.

For the early problem let the sign set $`S`$ contain both signs. For
late solve separately with $`S=\{+\}`$ and $`S=\{-\}`$, then average
the two values. A candidate consists of masses $`M_r(a)`$ on crossing
words summing over the joint separating replies $`r`$ to $`\pi(a)`$.
These are masses before multiplying by $`b_s`$. For a sign and loss
word $`e`$ the survivor probabilities $`P_r(x\mid e,s)`$ are proportional
to $`M_r(x\cup e)b_s(x)`$ in the crossing box. The objective is the
mean of $`-\ln P_r`$ with weights $`M_r(a)b_s(x)/(8|S|)`$ on oriented
words and signs. The [physical reconstruction](marked-gain.md)
shows how the diagonal filters, side announcements and loss readout
realize this entropy, including the treatment of rank and error.
When early, a known cut does not change the prescribed likelihood
on any survivor input.

## The certificate

For each balanced cut $`r`$ take the positive weights returned in the
array called a in the program, normalized within that cut to a law
$`q_r`$. Let $`Q_r`$ be the predictor obtained by replacing $`M_r`$ with
$`q_r`$ in the conditional formula. Its centered log price on word $`a`$ is

```math
C_r(a)=\frac{1}{8|S|}\sum_{s,x\text{ orients }a}
 b_s(x)\big[-\ln Q_r(x\mid e,s)-L_0\big].
```

Subtracting $`L_0`$ here is valid since the total tilted mass is one.
Write $`D`$ for the average conditional relative entropy from $`P`$ to
$`Q`$ with the actual box probabilities. For every feasible allocation,

```math
Y-L_0=\sum_{r,a} M_r(a) C_r(a)-D.
```

The checker verifies the following on the original physical cells.

* A word price $`\lambda_a`$ has $`|\lambda_a|< 0.001`$. Every balanced
  cut has $`|C_r(a)-\lambda_a+d_r|\le\epsilon`$ for all 216 crossing
  words, with $`\epsilon< 2\cdot10^{-33}`$.
* For early, all 1,000 tuples of two-site small parts have $`d_r=0`$.
  For late at sign $`s`$, the tuples having exactly one mark on each
  small side and product of the three small mark signs equal to $`s`$
  have $`d_r\ge8\cdot10^{-8}`$. There are 108 of them. The other 892
  have $`d_r=0`$. Call the zero-price-slack cuts active.
* For any tuple with a singleton side use the uniform box predictor.
  Averaging $`\ln J_e-L_0`$ over orientations, where $`J_e`$ is box size,
  gives at most $`-\frac12\ln(3/2)<-0.2`$. Its magnitude on each
  orientation is below five. Thus even after multiplication by $`b_s`$
  the price lies below $`\lambda_a-0.1`$. Such cuts are also inactive.
* Each test law on a balanced cut differs from the uniform crossing
  law by less than $`10^{-4}`$ in relative value on every word.
  The proposed unnormalized cut masses $`\widehat m_r`$ exceed
  $`9\cdot10^{-7}`$ on active cuts and vanish elsewhere.
  With $`\widehat\pi=\sum_r\widehat m_r q_r`$ the maximum relative
  error $`u=\max|\widehat\pi/\pi-1|`$ is below $`10^{-28}`$.

The maximum price error bounds were 1,006, 1,023 and 1,024 units
of $`10^{-36}`$, respectively for early, late minus and late plus.
The corresponding relative marginal errors were below 76, 209
and 109 units of $`10^{-32}`$.

Here and in the proof the same bounds hold after expanding the 220
representatives under axis permutations. More explicitly, a canonical
cut with orbit size $`w`$ gives six permuted descriptions, each assigned
$`w/6`$ of its candidate mass. This handles repeated coordinates without
assuming that integer-rounding ties respect stabilizers. All word
prices are invariant under axis permutation. For a fixed physical cut,
one may use an arbitrary description in the upper bound. For the lower
bound one may keep the descriptions as additional public labels or
merge them, since discarding those labels in conditional entropy cannot
decrease the yield. The program's mass check uses these orbit averages.

The upper bound on $`Y-L_0`$ is $`\pi\cdot\lambda+\epsilon`$. To get a
feasible lower bound, multiply every proposed mass on word $`a`$ by
$`\pi(a)/\widehat\pi(a)`$. This exactly repairs the marginal and respects
the timing constraint. The conditional ratio of the repaired law to
the test prediction differs from one by at most $`2u/(1-u)`$. Relative
entropy is bounded by the chi-square divergence, so a lower bound is

```math
\pi\cdot\lambda-\epsilon-\left(\frac{2u}{1-u}\right)^2 .
```

This also proves that every optimizer obeys

```math
\begin{gathered}
 D+8\cdot 10^{-8}\sum_{\text{inactive }r}m_r\le G,
 \\
 m_r=\sum_a M_r(a),\\
 G=5\cdot10^{-33}.
 \end{gathered}
```

An optimizer exists by compactness and continuity of homogeneous
entropy. Repeated equal cuts can be merged by concavity throughout.

## Why the exact support follows

First exclude even tiny positive inactive masses. On a positive word
of a positive cut write $`H_{ra}`$ for the average over its eight
orientations and the signs of $`b_s(1-\sqrt{Q_r/P_r})^2`$. The
inequality of squared Hellinger distance and relative entropy gives
$`\sum M_r(a)H_{ra}\le D`$. For each word, at least
$`10^{-6}-G/(8\cdot10^{-8})`$ of its mass belongs to active cuts.
Choose one of those positive locations with
$`H_{ra}\le G/(10^{-6}-G/(8\cdot10^{-8}))`$.
There are at most 16 terms in its average, each with $`b_s>0.999`$.
Thus $`|1-\sqrt{Q_r/P_r}|< 10^{-10}`$ individually.

The derivative of the centered objective at this positive location is
the same price formula with $`P_r`$ in place of $`Q_r`$, by differentiating
the homogeneous box entropy. It is larger than
$`\lambda_a-10^{-9}`$. If an inactive cut has positive mass, scale that
cut down by a small fractional amount and reassign its removed mass
on each word to the chosen location for that word. The cost of
removing a fraction is linear by homogeneity. Per unit mass it is
at most the corresponding average of $`\lambda_a-8\cdot10^{-8}+\epsilon`$
by the prediction upper bound. This feasible direction strictly
improves the objective, a contradiction.

Next show that all active cuts have positive mass. Let $`P_r^A`$ be the
conditional word law on a positive balanced cut and put
$`h(a)=\sqrt{P_r^A(a)/q_r(a)}`$. Write $`D_r`$ for the contribution to
$`D`$ divided by $`m_r`$. With $`U`$ the uniform law on crossing words,

```math
\begin{gathered}
 D_r\ \ge\ 0.99\,𝔼_o𝔼_U
     \mathop{\mathrm{Var}}\nolimits _U(h\mid e,o)
 \\
 \ \ge\ 0.49\mathop{\mathrm{Var}}\nolimits _U(h)
 \\
 \ \ge\ 0.4\mathop{\mathrm{Var}}\nolimits _{q_r}(h).
 \end{gathered}
```

For the first inequality use squared Hellinger distance in each
conditional box. After multiplication by the actual box mass this
is a sum of $`q_r(a)b_s(x)`$ times squared differences of $`h(a)`$ from
a box-dependent constant, with the orientation and sign divisors.
Zero actual boxes contribute zero with that constant set to zero.
Replacing the weights by $`0.99`$ times uniform and minimizing each
square sum over its constant proves the inequality. For the second,
a fixed orientation specifies the lost endpoint in each two-by-three
rectangle. The resulting averaging operator on one rectangle is the
mean of the projections onto functions of either single endpoint.
It has eigenvalues $`1,1/2,0`$ with only constants at one. On three
rectangles its tensor cube has the same upper bound $`1/2`$ on the
centered subspace. The last inequality follows by comparison of
the uniform and test weights.

Cauchy-Schwarz applied to $`|h-1|(h+1)`$ now gives
$`\|P_r^A-q_r\|_1\le2\sqrt{\mathop{\mathrm{Var}}\nolimits _{q_r}h} \le4\sqrt{D_r}`$. Consequently
$`\|\pi-\sum_r m_r q_r\|_1\le4\sqrt G`$.
This estimate also holds with each test law averaged over duplicate
descriptions, by applying the estimate to each choice and averaging.

The map from cut masses to word marginals for uniform balanced cuts
has an inverse with $`\ell^1`$ operator norm $`13^3`$. On one axis its
entries are one when the two-site sets intersect and minus two
otherwise, by direct multiplication. Replacing the uniform columns
by the averaged test columns perturbs the map by less than $`10^{-4}`$
in this norm. Hence the perturbed inverse has norm below 3,000.
Comparing the optimizer to the candidate gives

```math
\|m-\widehat m\|_1\le 3000(4\sqrt G+10^{-28})< 10^{-11}.
```

Every active cut therefore has mass above $`8\cdot10^{-7}`$. Its
conditional word law is within $`4\sqrt{G/(8\cdot10^{-7})}< 10^{-12}`$
in $`\ell^1`$ of its test law, so every crossing word is positive.

Finally, equality of entropy concavity for two optimizers forces
equal conditional survivor laws in every active box. All weights
are positive there. Hence the ratio of the two word profiles on a
cut must be constant in each box. Changing any one endpoint label
while keeping the opposite one fixed is possible in some box, and
these changes connect the entire product of rectangles. Thus the
normalized profiles coincide. The matrix of those profiles, completed
by uniform columns for inactive balanced cuts, remains within
$`2\cdot10^{-4}`$ of the uniform matrix in the same norm and is
invertible. Consequently the cut masses also coincide. This proves
uniqueness of the merged joint laws.

## Construction and arithmetic details

The program works on simultaneous axis-permutation orbits. First it
inverts the uniform crossing-average matrix on those orbits and tests
the inverse by multiplication. For current positive relative weights
it computes the vector of log prices on every cut. Its crossing means,
plus tentative inactive slacks, determine an updated common price by
the incidence inverse. On each rectangle product it applies the
centered inverse of the identity minus the box-averaging operator to
the remaining discrepancy. The formula uses a factor
$`1/(2^k-1)`$ in addition to the identity on the subspace of $`k`$
nonconstant single-endpoint contrasts, by the spectrum above.

The cut mass update likewise applies the incidence inverse to the
change in predicted marginals. For late, perturbing each of the 28
inactive orbit slacks gives a linearized response of the inactive
masses. The program forms this matrix at the unperturbed mixture
using the same centered inverse and solves it with rational Gaussian
elimination. The corrected update enforces the proposed zeros.
This search used five early rounds and six for each sign at late.
The certificate uses only the resulting arrays.

The independent final log calculation separates the log box size
from the near-uniform log ratio. In units of $`10^{-36}`$ it rounds
down each term of $`2\sum_{k\text{ odd}}z^k/k`$ with
$`z=(y-1)/(y+1)`$. For $`\ln(3/2)`$ it uses 32 terms at $`z=1/5`$.
For the remaining ratios it checks $`|z|\le10^{-3}`$ and takes seven
terms. Both geometric tails are below one unit. Thus the errors are
below 33 and eight units respectively. The box size difference uses a
factor at most $`3/2`$, and $`b_s< 1.0001`$. Including final integer
rounding, the 1,000-unit allowance in each log price is conservative.
All final comparisons of prices, marginal errors, gaps and scalar
support conditions use rational arithmetic.

## Finding a feasible support

There is a useful failure case behind the inactive-set
calculation. Initialize the [other price program](../checks/weak_support.py)
with every balanced tuple present. At each step take
crossing means of the price vector and apply the inverse
incidence map to set the common word prices. On each
tuple use the inverse of the centered box operator to
adjust its predictions. Solve for masses by iterating
the inverse at the unperturbed matrix. The resulting
late trial gives values between $`-5.30\cdot10^{-6}`$
and $`-5.29\cdot10^{-6}`$ at precisely 108 entries per
sign. The affected entries started at $`10^{-6}`$.
The problem is the proposed allocation, even though
the log prices look accurate.

For each sign omit those entries in the lower construction.
To find prices that also cover the inactive choices, raise
their target crossing means before inversion by

```math
\begin{gathered}
 9.03134131905368\cdot10^{-8}
 \\
 +2.675897971\cdot10^{-14}\sum_i\sigma_i n(j_i)
 \end{gathered}
```

where $`\sigma_i`$ is the small mark value and $`j_i`$ the
neutral small site. The final proposal is checked with
all omitted actions retained for the upper calculation.
For the lower calculation multiply its joint masses at
each word by the ratio of the required to obtained
marginal, as above. The relative imbalance before this
repair is below $`3.7\cdot10^{-17}`$.

The second program uses 30 odd terms for $`\ln(3/2)`$
at atanh argument $`1/5`$ and seven for the remaining
arguments of magnitude at most .001, at scale $`10^{35}`$.
Both geometric tails are below one unit. Flooring
an argument and each successive power costs at most
three units per power by contraction. Including division
the log errors are below 100 units. With the coefficient
of the log side ratio at most nine in magnitude and
likelihood below 1.001, the program allows 10,000
units per price. Its bracket at scale $`10^{-28}`$ agrees
with the finer bounds at the top of this chapter.
