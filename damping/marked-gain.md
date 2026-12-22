# All five site names matter for the same replies

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

The best **five-name** protocol below gains
$`4.780987040172147545457\ldots\cdot10^{-14}`$ bits per triple over
omission. That is about $`5.35\cdot10^{-20}`$ bits beyond
[the earlier witness](gain.md). Keeping these particular
Alice filters, **every binary report tying two names on any
axis does strictly worse**, even after retuning all its
probabilities. Revealing a natural finer choice also loses.

There is a stronger control. With different Alice filters a
[retuned two-mark product](weak-lines.md) gains
$`4.780988289951267346446655\ldots\cdot10^{-14}`$ bits. Even
with the prior and replies reoptimized, the fitted five-name
reports fall short of that value. The [interval proof](weak-lines.md)
explains this reversal. The binary gain remains inside
[the earlier upper bound](binary.md) on that product family.
The gains are far below the threshold for improving on
three rails at high loss.

## Physical order and benchmark

Use amplitude damping with Kraus operators
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice coherently labels the ten equiprobable two-excitation
occupations on five sites. Bob's count has probabilities
$`(1-v)^2,2v(1-v),v^2`$ in ascending order. At one survivor
the normalized state is

```math
20^{-1/2}\sum_{x\ne e}|\{x,e\}\rangle_A|x\rangle_B|e\rangle_E .
```

Group three such flags. Conditional on Alice's public preparation,
the word $`a`$ of unordered pairs has law $`p`$ and each of the eight
orientations is fair. Write $`x`$ for the survivors and $`e`$ for the
losses. Bob announces a sign $`s`$ based only on $`x`$, then Alice a
cut tuple $`c`$ based on $`a,s`$. Her cut separates the occupied sites
in each position. All filters below apply one positive square
root per actual report. No site value is read by the filters.

Bob may now send his cut sides, already determined on each fixed
$`e`$ component. Alice can announce the opposite endpoints on her
own words. These equal $`e`$. At fixed $`e,s,c`$ the remaining labels
are in Schmidt correspondence, so concentration gives the mean
entropy $`Y=H(X\mid E,s,c)`$. This is also a ceiling after these
cuts. For example, revealing all the pure labels for free gives
products of pure states on repetitions. Truncating their Schmidt
lists to the typical set gives ranks at most $`2^{m(Y+\delta)}`$
on $`m`$ repetitions, with vanishing error for any $`\delta>0`$
when $`Y`$ is in bits. Local processing cannot increase Schmidt
number, which bounds overlap with a maximally entangled state of
rank $`D`$ by the truncated rank divided by $`D`$.

Early cuts leave both orientations equally likely before Bob
reports. Omitting his report in the upper bound yields mean
log box size at most $`3\log_2(6)/2`$, attained by omitting it
on a uniform crossing law. This covers arbitrary prepared words
and joint early choices. It also applies if one requires the
specified report but places the cuts first. For either fitted
test, even with arbitrary prior and late replies, the absolute
yield is at most $`(1.001)3\log_2(6)/2`$. Indeed each physical
weight is below $`1.001`$ times its weight with a fair sign.
Compare to the nonnegative log box sizes in that fair experiment.
The [fixed-input analysis](marked-pairs.md) improves this below omission
on the independent one-percent law, allowing every crossing reply.

## Exact construction

Number sites 0 through 4. Put

```math
\begin{gathered}
 f=(1,-1,0,0,0),\\
 n=(0,0,1,2,-3),\\
 U(x)=\prod_i f(x_i),\\
 Z(x)=\sum_i n(x_i)\prod_{r\ne i} f(x_r).
 \end{gathered}
```

Bob uses $`(1+s\beta_x)/2`$ with $`\beta_x=\tau U(x)+\xi Z(x)`$.
The index $`a_0=0,1`$ selects the original or adjusted auxiliary
weights in the table below. Use the same index for the fit.

| $`a_0`$ | $`10^{29}\tau`$ | $`10^{29}\xi`$ |
| --- | ---: | ---: |
| 0 | 4547581670012854131191578 | 759170852041891107 |
| 1 | 4547580510346296454907596 | 759170852437784893 |

Use $`T=454758/10^{10}`$, $`K=378128/10^6`$, $`\eta=10^{-11}`$.
The small side identifies the cut. On a crossing word let $`j_i`$
be the small endpoint and $`\ell_i`$ the large one. Define

```math
\begin{gathered}
 V(a)=\prod_i(f(j_i)+f(\ell_i)),\\
 D(a,c)=\sum_{i:\ell_i\ge2}
 (n(\ell_i)-n(j_i))\prod_{r\ne i} f(\ell_r).
 \end{gathered}
```

* **Main cuts.** Both small sites on each axis are neutral
  (sites 2 through 4). On each of the 27 tuples the raw
  weight is $`1+s(TKV+5\eta D)`$.
* **Auxiliary cuts.** Each small side has one mark, with
  value $`\sigma_i=f(\text{small mark})`$, and require
  $`\prod_i \sigma_i=-s`$. There are 108 such tuples per sign.
  Use local marks $`f_i=\sigma_i f`$. Put
  $`b_{i,0}=1/12`$, $`b_{i,2}=f_i(j_i)-1/2`$ and
  $`b_{i,3}=f_i(\ell_i)+1/3`$. Use

```math
\begin{split}
 H&=\sum_{d\in\{0,2,3\}^3\setminus\{0\}}
 \frac{.4054651\sum_i d_i-1}{2^{\#\{i:d_i\ne0\}}-1}
       \prod_i b_{i,d_i},\\
 V'&=\prod_i (f_i(j_i)+f_i(\ell_i)),\\
 \text{raw weight}&=1-TH+a_0 T\frac{3}{10000}(V'-1/216).
 \end{split}
```

All weights vanish off the crossing words. Divide each table
by 216. Each has total one. In particular $`V'`$ has mean
$`(1/2-1/3)^3`$ under the uniform auxiliary law. Put
$`m=TK\,8/27`$ and $`z`$ equal to the mean of $`V'`$ in the weighted
auxiliary table. Multiply each main table by $`z/(27(m+z))`$
and each auxiliary table by $`m/(108(m+z))`$. These are the
**pre-likelihood** masses $`M_s(a,c)`$.

For the two binary controls set $`D=0`$, $`\tau=T`$ and $`\xi=0`$,
keeping the other formulas including the choice of $`a_0`$.

### One prior

At fixed $`a`$, the $`D`$ terms sum to zero over compatible main
cuts. On each nonzero summand the occupied neutral pair can
place either endpoint on the large side and the two contributions
cancel. With this term removed, swapping the marks on any axis
reflects the sign. Averaging permutations of neutral labels
and swaps of even parity leaves exactly the number of marks on
each pair and the product $`V`$ as orbit data. If a pair has zero
or two marks, a mark swap can change parity while fixing that
pair. In the remaining orbit the difference between positive and
negative $`V`$ masses vanishes because the two components have
means $`sm`$ and $`-sz`$ and the stated mixing weights. Consequently
$`\sum_c M_s(a,c)=p(a)`$ is independent of $`s`$. The checker
also verifies this directly on all 1,000 words.

For a tuple $`g`$ of arbitrary five-site permutations Alice first
reports $`g`$ on original word $`a`$ with probability
$`1000p(g^{-1}a)/120^3`$. There are twelve permutations mapping
each edge to a specified edge on one axis. Thus every column
sums to one and each report prepares $`p`$ in the announced
coordinates. Use Bob's likelihood there and then Alice's
$`M_s(a,c)/p(a)`$. Every word has positive prior and the
corresponding reply probabilities sum to one. The amplitude
multipliers have complete columns even on incompatible labels,
since each lab's filter is complete on every local input.
All outcomes are kept. Neither the orientation nor an
auxiliary label enters either earlier decision.

### Why move mass on two neutral endpoints?

An alternative was to use many different centered tensors on
the three large sides. The [forced mass calculation](auxiliary-mass.md)
shows why that alone cannot reduce the leading uniform
correction at fixed quadratic benefit.

At a main cut use a uniform reference on crossing words and fair
orientations. For a weak pair of sign-dependent perturbations
$`s\epsilon D`$ and $`s\epsilon Z`$ the mixed term in the second
order excess, using the [curvature identity](variation.md),
is $`\alpha𝔼 D GZ-𝔼\mathop{\mathrm{Cov}}\nolimits (D,Z\mid E)`$.
Here $`G`$ sums the deviations of $`Z`$ from resampling one survivor
within its side, weighted by side sizes, and $`\alpha=\ln(3/2)`$.
Each summand of $`Z`$ has two centered mark factors, so its
within-box mean vanishes. The orientation average of $`Z`$ at a
word is independent of the cut. The resampling terms in $`G`$
also average independently of the cut by summing both sides.
Their contributions cancel against $`D`$ over cuts.

For a nonzero $`D`$ term, only the orientation choosing both
other marks contributes to $`Z`$. The part of the orientation
average of the side-size sum times $`Z`$ that changes sign under
swapping the two neutral endpoints is exactly $`D/16`$.
The mixed term is therefore $`\alpha𝔼 D^2/16>0`$
after averaging the main cuts. This motivates the direction.
The finite score below includes its cost and all auxiliary
branches. For the fit we used the [response at the reference](variation.md),
retuned the two marked weights and tried an auxiliary
correction. We fitted the 35 coordinate-permutation classes
of Bob's probabilities with the replies fixed, then kept
the two terms above. Verification uses the displayed rationals.

## Scores and strict use of the five names

The [integer checker](../checks/marked_gain.py) evaluates every sign, cut,
word and orientation with masses

```math
\begin{gathered}
 w_{s,c,x,e}=M_s(x\cup e,c)(1+s\beta_x)/16,\\
 Y=\sum w_{s,c,x,e}\log_2\frac{\sum_{x'}w_{s,c,x',e}}{w_{s,c,x,e}} .
 \end{gathered}
```

The entries below are gains over $`3\log_2(6)/2`$, in units of
$`10^{-14}`$ bits per triple. They are rounded here.

| Protocol | Original auxiliary | Adjusted auxiliary |
| --- | ---: | ---: |
| Five names | 4.780985093299 | 4.780987040172 |
| Keep replies, suppress $`\xi`$ | 4.780985088986 | 4.780987035859 |
| Keep replies, reverse $`\xi`$ | 4.780985076048 | 4.780987022921 |
| Retune binary and remove $`D`$ | 4.780986057319 | 4.780988004869 |
| [Further retune the tables](weak-lines.md) | 4.780988289949 | 4.780988289951 |

With either five-name reply a fair sign loses about
$`5.53\cdot10^{-11}`$ bits and the reversed whole sign loses
about $`2.21\cdot10^{-10}`$. The extra distinction earns over
$`4\cdot10^{-23}`$ bits at the same replies against suppressing
that term. Removing the associated reply change as well
reverses the comparison.

### Arbitrary binary retuning with the replies fixed

Use nats here. At the specified $`\beta`$ the $`\ell_1`$ norm of
the gradient in the **125 independent** bias coordinates is
below $`6\cdot10^{-28}`$ for either table. Indeed in a loss row
write $`a_x=M_s(x\cup e,c)/16`$ and $`w_x=a_x(1+s\beta_x)`$.
The contribution to gradient coordinate $`x`$ is
$`s a_x\ln(\sum_y w_y/w_x)`$. The checker sums over coordinate
permutation classes. At the displayed symmetric point the
individual derivatives in a class are equal by permuting the
entire experiment. Thus taking absolute values of the class
sums gives the full norm.

For any other biases $`b`$ the new yield equals the old yield
plus the gradient dotted with $`b-\beta`$ minus the sum, over
all rows, of the new mass times the relative entropy from the
new conditional distribution to the old. This is the exact
cross-entropy identity, with zero contribution from a null
new row. The linear increase is at most $`1.2\cdot10^{-27}`$.

Suppose $`b`$ ties two names on the first axis. Use the two
words $`x=(i,0,0),y=(j,0,0)`$ at those names. Their original
biases differ by more than $`7\cdot10^{-12}`$. Choose a sign
with $`1+s b_x=1+s b_y\ge1`$. There are at least 72 common
main rows at this sign. One can put $`i,j`$ on the same side
in at least one first cut, take any of the nine other cut
choices and at least eight opposite loss choices. Each of
$`a_x,a_y`$ exceeds $`10^{-5}`$ and their ratio is between
$`999/1001`$ and its reciprocal. On the two cells the new
conditional fraction $`a_x/(a_x+a_y)`$ differs from the old
one by at least $`|\beta_x-\beta_y|/5`$, by the fraction formula
and $`|\beta|<.001`$. The conditional relative entropy on those
two cells is at least twice the squared difference. This
binary bound follows by the second derivative $`1/(p(1-p))\ge4`$.
Grouping the two cells against the rest of the row and then
conditioning on the group yields the lower cost

```math
72\cdot 2\cdot10^{-5}\cdot2(7\cdot10^{-12}/5)^2.
```

It beats the possible linear gain by more than
$`4\cdot10^{-27}`$ nats. The proof applies on each axis by
symmetry. Thus retaining all distinctions is necessary even
against arbitrary binary retuning at these replies. For the
chosen likelihood the five biases at the displayed words are
$`\tau,-\tau,\xi,2\xi,-3\xi`$. The probabilities also have
a nonzero two-by-two minor across every one-against-two split
by restricting to the two original marks.

### Revealing the components

The same sign probabilities can be formed from a fair coin
and seven signed products of strength $`10^{-4}`$. Assign
$`10000\tau`$ to $`U`$. On each axis replace that factor by
$`1_{2}-1_4`$ with weight $`10000\xi`$ and by $`1_3-1_4`$ with
weight $`20000\xi`$, leaving the other two factors alone.
Use the remaining probability for the fair coin. Here $`1_i`$
is the indicator of site $`i`$. These nonnegative weights sum
to one on every input.

If the component is read, every informative component loses
over $`1.8\cdot10^{-13}`$ nats per triple to omission by the
[separate finite bound](marked-pairs.md#a-stronger-component-if-the-label-is-read),
even allowing a different prior and replies on each component.
The coin cannot win. The actual filter takes the square root
of the entire likelihood. Measuring a finer label and then
ignoring it classically need not preserve those amplitudes.

## Precision, repetition and inference

Use [the exact scores](../checks/marked_gain.py),
[the fixed mixture comparison](../checks/weak_prices.py)
and [the simultaneous upper prices](../checks/weak_lines.py).

The score checker counts 466,560 positive oriented histories.
It groups identical terms after building the actual columns.
For each positive integer whose logarithm is needed, remove a
power of two to put its ratio in $`[1,2]`$. Sum 72 odd terms of
$`2\mathop{\mathrm{atanh}}\nolimits ((r-1)/(r+1))`$ at scale $`10^{62}`$.
Flooring each power costs at most $`9/8`$ units cumulatively on
that power by contraction by at most $`1/9`$. Division by the
odd index costs at most one more. The geometric tail costs
less than one unit. The error is below 400 before restoring
the binary shifts and below $`10^6`$ after them. The total mass
of the cells and the rows is one each, giving the score and
gradient enclosures used in the script.

All positive normalized Schmidt probabilities exceed $`1/32`$
by the raw weight bounds and the maximum row length of 27.
For example collect $`M=10^{44}`$ independent triples and target
$`k=\lfloor M(3\log_2(6)/2+4.780983\cdot10^{-14})\rfloor`$
Bell pairs. This backoff still beats the earlier asymptotic
witness value. A sampled Schmidt surprise lies in $`[0,5]`$
bits and has mean at least $`(k+1)/M+10^{-20}`$. The expected
mass of product probabilities above $`2^{-k-1}`$ is at most
$`e^{-800}`$ by Hoeffding, including the randomness of the
pure labels. Abort if the excluded mass exceeds half, else
project it out and abort on the excluded outcome. On success
all normalized probabilities are at most $`2^{-k}`$, enough
for exact conversion by majorization. The product fallback
has trace norm error at most $`4e^{-800}`$, plus twice the
collection failure probability. At fixed interior survival
collecting with positive frequency slack makes that latter
probability tend to zero. This is a sufficient estimate for
ideal operations, with no claim of practical precision.

With $`Y`$ in bits per triple the direct and split rates are
$`[2v(1-v)Y/3+v^2\log_2(10)]/5`$ and
$`[3v(1-v)^2/8][\log_2(3)/3+2Y/9]`$, respectively, counting
the direct rank-ten branch and only the split one-count
branch as in [the rate calculation](counted.md). Neither meets
$`Y>5\log_2(3)/2`$ needed for a leading win. This is an
absolute improvement within the ordered construction. It
leaves the unrestricted channel question open.
