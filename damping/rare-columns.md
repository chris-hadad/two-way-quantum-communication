# A report can be useful and almost invisible to a uniform test

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

At a fixed length an arbitrarily small diameter buys arbitrarily
little. When the length grows, there is another possibility.
Bob can make his likelihoods nearly constant on words that
dominate the uniform average, while changing them very little
on the words that Alice's input usually produces.

We give a finite example. The numbers of saved blocks are huge
and the improvements over silence are small. The gain **per
block** survives as the length grows. This is the strict
inequality needed for the [two orders of limits](report-limits.md#a-hard-subexponential-cap).

## One triple

Use the second [two-mark experiment](weak-lines.md#lower-comparison)
on three flags. Denote the survivor law by P and the uniform
law on the 125 words by J. Write $`R=P/J`$. Here R is a density
ratio. Mark the names 0 and 1 with values +1 and −1 and set
all others to zero. Let U be the product of the three values.
Bob's two likelihoods on a triple are
$`(1+s\tau U)/2`$ for $`s=\pm1`$, with
$`\tau=4547580510346296454907596/10^{29}`$.

The [integer check](../checks/reports/triple.py) uses the same
second columns as [the original tables](../checks/weak_lines.py).
It sums both answer-dependent allocations on every pair word
and verifies that they give one prior. Both signs have the
same probability. The pure labels are the sign, the cuts and
the actual losses. There are 7,290 of rank 8, 14,580 of rank
12, 9,720 of rank 18 and 2,160 of rank 27. Using their true
Schmidt probabilities gives a gain between
$`4.78098828995126`$ and $`4.78098828995127`$ times
$`10^{-14}`$ ebits per triple over the best silent preparation.
Reversing Bob's sign without changing Alice's replies loses
over $`2.21\cdot10^{-10}`$ ebits. Giving both answers a
constant likelihood one half also loses.

The ratio R depends only on how many of the three survivors are
marked. Its four values in order of increasing count are about
1.371244, 1.028758, .771917 and .579310. In natural units,

```math
.02832044401325 < D=𝔼_P\ln R < .02832044401326,
 \qquad .03707585647828 < p=P(|U|=1) < .03707585647829 .
```

## A single measurement on k triples

Use the product of the same preparations and the product of
the prescribed replies. Change the first measurement. On a
word of k triples, take

```math
\begin{aligned}
 T&=\{x:\textstyle\sum_j\ln R(x_j)\ge a k\},\\
 L_s(x)&=\prod_j(1+s_j\tau U(x_j)),\\
 b_s(x)&=2^{-k}(\mathbf{1}_{T^c}+\mathbf{1}_T L_s(x)).
\end{aligned}
```

Here $`a=.024`$ and s ranges over sign vectors. Each entry
of the instrument uses the positive square root of **this
entire probability**. Do not measure the event T, the marks
or any finer index. The likelihoods sum to one on every input.
At fixed loss and cuts the Schmidt probabilities use the
actual $`b_s`$. On T they agree in unnormalized weights with
the old experiment. A row that meets both regions need not
retain its old normalizer.

Exchanging the marks at any position preserves both P and J
and preserves T. Thus every sign has mean $`2^{-k}`$ under
both laws, even conditional on the per-triple mark counts.
For $`k\ge4`$ all columns are distinct. One all-marked
triple among otherwise unmarked triples lies in T since
$`(k-1).315-.546>.024 k`$. This distinguishes the sign at
any designated position. At k equal to one or two the
columns are identical, since one all-marked triple would
already make the log sum negative.

Given the mark counts under $`J^k`$, let m be the number of
all-marked triples and h the number of those where two sign
vectors differ. Each squared norm of L is $`(1+\tau^2)^m`$
and the inner product is
$`(1+\tau^2)^{m-h}(1-\tau^2)^h`$. Thus the largest difference
is attained by opposite vectors. The squared diameter is

```math
W_2^2=2𝔼_{J^k}\mathbf{1}_T
       \big[(1+\tau^2)^m-(1-\tau^2)^m\big]
   \le 2e^{-(a-p\tau^2)k} .
```

For the inequality change measure to $`P^k`$ on T and use
$`𝔼_{P^k}(1+\tau^2)^m=(1+p\tau^2)^k`$.
Here $`p\tau^2 < 8\cdot10^{-11}`$. Without the restriction to T
the difference of the two exponential moments grows. The
maximum over words also grows in the modified measurement.
Take a quarter of the triples all marked, rounding down, and
all others unmarked. Align their signs. This lies in T, with
normalized height $`(1+\tau)^{\lfloor k/4\rfloor}`$.
The [bound on every individual word](weak-length.md) is a
different weak regime.

## How much yield did this cost?

Write $`\epsilon=P^k(T^c)`$.
The conditional entropy of the indicator of T given the other
public labels is between zero and $`h_2(\epsilon)`$ bits.
The laws agree on T. Off T the survivor entropy is between zero
and $`3k\log_2 3`$ bits since all cuts are balanced. The
change in the actual conditional entropy per bank is therefore
bounded by

```math
h_2(\epsilon)+3k\epsilon\log_2 3 .
```

The integer check gives
$`𝔼_P e^{(a-\ln R)/12}\le1-.000168`$, so Markov's
inequality gives $`\epsilon\le e^{-.000168 k}`$. The check uses
the expansion through the cubic term plus $`|x|^4/20`$
for an upper bound at $`|x| < .1`$. At $`k\ge300000`$
the omission probability is below $`e^{-50}`$, so the cost
per flag is below $`10^{-21}`$ bits. The gain over silence
per flag still exceeds $`1.5936626\cdot10^{-14}`$ ebits.
With threshold .028, divisor 192 and exponent .00000092 the
same calculation works for $`k\ge56000000`$.

A tempting alternative is to send a separate rejection outside T.
But then the accepted likelihoods must each be normalized by an
extra factor $`J^k(T)\le e^{-ak}`$. Take $`a=.024`$. Require the
first triple to be all marked and the log sum to lie between
$`.024k`$ and $`.030k`$. Its true probability exceeds .03 at
$`k\ge300000`$, using the first tail above and
$`P^k(\sum\ln R>.030k)\le e^{-.000025 k}`$, checked with the
opposite tilt. Its uniform probability is therefore at least
$`.03 e^{-.030 k}`$. On this event the conditional squared
difference of opposite profiles before the extra normalization
is at least $`4\tau^2`$. The new squared diameter is at least
$`.12\tau^2 e^{(2a-.030)k}`$. That small change to what Bob
announces reverses the conclusion.

## The communication comparison

The first measurement above has k bits of output. For [empirical
coordination](report-cost.md) of the original independent triples,
one can do much better. Let r be the probability that every
pair of a triple has exactly one mark, about .296108. With
$`\varphi(z)=\sum_\pm(1\pm z)\ln(1\pm z)/2`$, the information
per triple needed in the coding theorem is

```math
\beta=p\varphi(\tau)-r\varphi(\tau/8).
```

The fair mean of U on a given pair word is the product of its
endpoint sums divided by eight. It is zero unless each pair
has one mark. This gives the subtracted term. In bits the
cost is between $`4.8407085006`$ and $`4.8407085007`$ times
$`10^{-11}`$ per triple. The optimal natural exponent of
**squared** diameter there is $`\beta-D < -.02832044397`$.
The [coding proof](report-cost.md) preserves at least the
original yield in the limit. This coordination task allows
a new first experiment.

At each fixed k use independent banks, the [same public
preparation and final readouts](counted.md#what-each-lab-can-do)
and the [same concentration and counting limits](counted.md#what-repetition-costs).
For example the explicit gated measurement needs k first bits,
a cut index among $`135^k`$ possibilities given the sign, $`3k`$
side bits and a loss index among $`125^k`$ possibilities.
All conditional ranks are at most $`27^k`$. Use fixed-length
messages rounded up. These resources accompany the count,
permutation and concentration communication. No count or
threshold failure is postselected away. A tie with three rails
is excluded by the [moment bound](rms.md) even at the smaller
of the two stated large lengths.
