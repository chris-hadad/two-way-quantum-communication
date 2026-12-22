# One bit can help but cannot beat three rails

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

A [nonlinear yes-or-no measurement](threshold.md) can beat
optimal silence. So can a [shorter bit](sign-words.md) or a
[fully noisy report](quartic.md). Could the same freedom also
beat three rails in the high-loss limit? **No at any length**, even
with an arbitrary joint preparation and stochastic reports in the
[five-site experiment](counted.md).

For n saved one-survivor flags let $`X`$ be the survivor word, $`E`$ the
lost word, $`S`$ Bob's bit and $`R`$ Alice's separating reply. All
logarithms are natural unless a base is marked. With any correlations
between the pairs and either size of cut, we obtain

```math
\boxed{\quad Y=H(X\mid E,S,R)< n\bigl(\ln(5/2)-1/1250\bigr).\quad}
```

This is **less than 1.32077394 ebits per flag**. A tie at first
order needs at least $`5\log_2(3)/6=1.32080208\ldots`$ in these units.
Sending a noisy bit or increasing the length of the bank
cannot close the gap. The [four-answer proof](four-answers.md)
shows that a leading tie would require at least five possible first
answers. The [finite-alphabet bounds through six](reversals.md)
and [the proof at seven](noisy-seven.md) show that it would also
require at least eight flags.
Neither number is known to suffice.

[The finite comparisons](mask-prices.md) · [Exact checker](../checks/one_bit.py)

## Where the order enters

Work at one announced preparation. Draw the pair word $`A`$ from p.
Given it, orient each pair by a fresh fair coin. The true squared
amplitudes on compatible histories are
$`p(a)2^{-n} b_s(x)q_s(r\mid a)`$.
There is **one** likelihood $`b_0`$ on all $`5^n`$ words and
$`b_1=1-b_0`$. The two kernels of separating replies use the pair
word and the answer. Neither sees the orientation at fixed
pair word and answer. An extra label attached to a cut can be
dropped for an entropy upper bound. Each actual filter uses one
positive square root. Reversible local phases can be undone.

Write $`D=(5/2)^n`$, $`d=2^n`$, $`\Delta=\ln D-Y`$.
For each possible s, even a never-used answer, draw a *hypothetical*
reply from $`q_s`$ on the same p **before** applying the likelihood.
Its law is $`\mu_s(r)=\sum_a p(a)q_s(r\mid a)`$. Each law has total
mass one. Given r, each side word of the survivor has probability
$`1/d`$ since all pairs cross. Call the product of its sides a
box. Its size V is a product of integers from one through four.

At fixed s,r and side word, let h be the distribution of X in
that hypothetical box, $`t=\sum_x h_x b_s(x)`$ and
$`u_x=h_x b_s(x)/t`$ for $`t>0`$. The true mass of the cell is
$`\mu_s(r)t/d`$. Null cells contribute zero. Since the loss and
cuts determine the sides, dropping the rest of the loss gives

```math
Y\le\sum_{s,r}\frac{\mu_s(r)}d
                    \sum_{\text{side words}} t H(u).
```

For each s,r all boxes are projections of the **same** hypothetical
pair law. In particular the marginal of a single survivor depends
only on its own side once s,r are fixed. Conditional on any side
word the pair distribution is unchanged, and the side specifies
which endpoint survives. This consistency will decide some of the
smallest cases.

An arbitrary complete list of product effects need not have
these normalizations. For example, [a three-flag separable
instrument](triple.md#the-complete-list)
has ranks 16 and 15 with probabilities $`5/8`$ and $`3/8`$. Its yield
beats the leading benchmark, since $`15^3 2^{20}>3^{20}`$.
Completeness even on incompatible laboratory inputs is insufficient
to turn that list into the ordered exchange here.

## Lengths 3 through 25

Couple the two hypothetical reply laws independently. Assign
each pair of cuts the number

```math
1+\frac1d\sum_{s,\text{side words}}t(\ln D-1-H(u)).
```

Its mean is at most $`\Delta`$ because the true cell masses
sum to one. The sum of the masses at a *particular* pair
need not be one. We are taking an average of two lists of
contributions. Giving Alice's unused reply on the actual input
as extra information could reduce the entropy and is unjustified.

[The common-price proof](mask-prices.md) bounds this number
below by $`n/1250`$ strictly on every pair. The idea is to
price each possible survivor word once. A word lying in
small boxes at both replies is relatively cheap. A price
change has to be paid for if either answer can leave that
word in a large box. We compare the two box sizes on the
same word and handle the remaining cases by keeping one
endpoint distribution fixed across several boxes.
No discretization of p or either probability kernel is used.

## Lengths 1 and 2, and a support budget at all lengths

Put $`K(u)=(\sum_x\sqrt{u_x})^2`$. Cauchy gives
$`t K(u)\le\sum_{x\ \text{in box}} b_s(x)`$, even with zeros.
Sum over boxes, which partition the entire alphabet at each r,
then average with $`\mu_s`$ at each s. The likelihoods sum to one
at every input. Thus $`𝔼 K\le D`$ in the actual cells.
This part works for any finite first alphabet.

For $`\lambda\ge0`$,

```math
H(u)-\lambda K(u)\le
 \max_{1\le k\le V,\ k\ \mathrm{integer}}(\ln k-\lambda k).
```

Indeed, fix all but two entries of combined mass a. With
$`z=2\sqrt{u_i u_j}/a`$ and $`v=\sqrt{1-z^2}`$, the varying part
of the entropy has second derivative
$`a(\mathop{\mathrm{atanh}}\nolimits(v)-v)/v^3>0`$ as a function of z
in the interior, by differentiating binary entropy. The cost K
is $`(L+\sqrt{a(1+z)})^2`$, concave in z, with L the other square
roots summed. At a maximum there cannot be two unequal positive
entries. A uniform law on its support gives the stated bound.

Take $`\lambda=\ln(1+1/k)`$ at $`k=\lfloor D\rfloor`$ and drop
the volume restriction. This interpolates consecutive logarithms
at D. At one and two flags we obtain respectively $`\ln(6)/2`$
and $`(3\ln6+\ln7)/4`$ nats per bank, both strictly below the
claimed ceilings. At three flags this interpolation would allow
the winning complete list. The [earlier ordered bound](three-reports.md#why-three-flags-were-already-covered)
excludes a tie there for every finite alphabet. The short binary
calculation above also covers this length independently.

## Lengths 26 through 109

Define a measure of the number of first answers that can be used
on the orientations of a common input,

```math
M=\sum_a p(a)\sum_s \max_{x\in N(a)} b_s(x),
```

where $`N(a)`$ is the set of $`d`$ orientations. It is at most
the alphabet size. A report can have arbitrarily many labels
yet small M. For a binary measurement it equals one plus
the mean range of $`b_0`$ on a pair word.

The bound here and at all larger lengths holds even for
**$`M\le2.006`$**. Use $`\lambda=L/D`$, $`L=431/500`$, and
$`T=509/500`$. Write $`z=\min(V/D,1/L)`$ and
$`f(V)=[T+\ln z-Lz]_+`$ with $`[x]_+=\max(0,x)`$.
Relaxing the integer maximum to positive real k gives
$`H(u)\le\lambda K(u)+\ln D-T+f(V)`$.
For the nonnegative f, replace each likelihood at a by
its maximum on $`N(a)`$ and average over all orientations
before the bit. For j cuts of sizes one and four this gives

```math
\Delta\ge T-L-M\max_{0\le j\le n}
 \frac1d\sum_{i=0}^{n-j}\sum_{k=0}^j
 \binom{n-j}{i}\binom jk f(2^{n-j-i+2k}3^i).
```

Here i and k count survivors on sides of size three and
four respectively. This prices all shapes with exactly the
same constants. The [checker](../checks/one_bit.py) verifies the 84
lengths, with minimum deficit per flag above .00080078.
Terms with $`V/D< 1/2`$ vanish by monotonicity up to $`1/L`$.
Round positive rewards upwards in units of $`10^{-12}`$.

## All larger lengths

For each $`a,s`$ let $`p_s(a)`$ be the mean likelihood under
the fair orientation. Use the comparison law with these answer
probabilities, the actual conditional reply probabilities and
fair orientations. The true density there is $`b_s(X)/p_s(A)`$.
Skip zero denominators, since both laws then give zero.
The mean squared deviation from one is

```math
\chi=\sum_a p(a)\sum_{s:p_s(a)>0}
       \frac{\mathop{\mathrm{Var}}\nolimits_{X\mid a} b_s(X)}{p_s(a)}
 \le M-1.
```

The inequality uses $`b_s^2\le b_s\max_{N(a)} b_s`$.
Let $`B=\ln(6)/2`$, $`\alpha=\ln(3/2)/2`$, $`\beta=\ln2`$.
At fixed a,s,r the comparison log volume has mean $`nB-j\alpha`$
and variance $`n\alpha^2+j(\beta^2-\alpha^2)`$. Both laws
have the same a,s,r marginal. Centering the log volume
conditionally and applying Cauchy yields, with $`J=𝔼 j`$,

```math
Y\le nB-\alpha J+\sqrt{\chi[n\alpha^2+(\beta^2-\alpha^2)J]} .
```

Write $`g=\ln(5/2)-1/1250-B`$. Reaching the claimed ceiling
would require
$`\chi\ge(ng+\alpha J)^2/[n\alpha^2+(\beta^2-\alpha^2)J] \ge n(g/\alpha)^2`$
since $`2\alpha^3>(\beta^2-\alpha^2)g`$. The last quantity
exceeds 1.006 for $`n\ge110`$, a contradiction.

## What this requires of a larger report

The [frequency comparison](three-answers.md) gives additional
bounds using a maximum over all survivor words. It prices
three answers from 21 flags, four from 42 and five from 89.
The [geometric argument](three-reports.md) closes the shorter
lengths for three answers. The [four-answer proof](four-answers.md)
covers every length, including [seven through twelve](reversals.md).
The two-answer statement here gives a larger uniform gap.

For lengths 3 through 25 take any two answer labels and put
$`\epsilon=5^{-n}\sum_w\sum_{s\ \mathrm{outside\ the\ two}} b_s(w)`$.
The uniform average here is over *all* possible words. With the
same proof $`\Delta>n/1250-\epsilon`$. Indeed, use unit prices
for every omitted label separately, at which the box subtraction
in the [common-price formula](mask-prices.md) is zero. For the
chosen two, the refund is reduced by at most $`\epsilon`$ because
all word prices are positive. Equivalently, relative to the binary
calculation each omitted word mass costs one minus that word's
price. Take the same hypothetical reply law for each label as
before. Thus a tie with three rails requires more than
$`.000019 n`$ uniform mass outside *every* two labels. Use
$`\ln(5/2)-5\ln(3)/6<.000781`$.
For $`n\ge26`$ the separate necessary condition is $`M>2.006`$,
with the growing variance requirement above.
These are necessary conditions, not constructions.

## Physical limits

The leading direct and split coefficients are at most
.52830958 and .52831380 respectively. Three rails gives
$`\log_2(3)/3>.52832083`$. Use the actual count frequencies,
all reply probabilities and the [rank and error test](counted.md#what-repetition-costs).
For the entropy upper bound one may complete zero-credit
failures by valid cuts. The gap is uniform and survives averages
over publicly prepared banks of different positive lengths,
weighted by actual numbers of flags. A necessary condition
for the average need not hold on every outcome. Repeating
banks with one answer per bank preserves their per-flag
bound. A single bit over a growing bank has an even stronger
limit of B by the variance estimate. At fixed positive survival
the rank-ten term can reverse a comparison of leading slopes.

The proof leaves general coherent receivers, other orders
of messages and unrestricted two-way distillation open.
