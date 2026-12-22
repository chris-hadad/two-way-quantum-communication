# Finite bank reconstruction from the five-site flag

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

For the specified $`m=2{,}000{,}000`$ groups of two flags, the entropy gain
over $`2m B_*`$, in nats per bank, is at least

```math
\ln N > 0.00006771172308192147093686699078.
```

Keeping one bit of the row comparison below improves the lower bound to
$`0.00006771457523585613117099113607`$ with the same preparation and measurements.
The calculation uses the true log price normalizers and the prior restricted
to $`|y|\le5400`$. Digits here are rounded down from integer enclosures.

This second calculation uses the [same protocol](bank-bit.md).
Here Y denotes Alice's residue. We spell out the
physical law again since the two checks group its
histories differently. The [integer program](../checks/bank_cycle.py)
contains all numerical data.

## Which law each lab uses

Let $`n=2m`$. A saved one-count outcome of the five-site experiment has 20
ordered histories $`(x,e)`$, $`x\ne e`$. Its amplitude before normalization
is $`\sqrt{v(1-v)/10}`$. Given the unordered pair, the orientation is fair.
On the $`n`$ saved outcomes Alice can prepare a joint pair law $`p`$ with
one diagonal square root for each public permutation tuple $`g`$. Its
squared entry on $`a`$ is $`10^n p(g^{-1}a)/120^n`$. The $`12^n`$ tuples mapping
one given word to another give completeness on every input. The original
uniform pair law gives each $`g`$ probability $`120^{-n}`$. Relabel Alice and
Bob. The loss label is reindexed in the expression for the state.

For one group write $`C`$ for the two small sides, each of size two. In
the **reference** distribution $`B_s`$ for $`s=0,1,-1`$, each of the nine
neutral cut tuples has weight $`(1-w)/9`$ and each of the 36 split tuples
has weight $`w(1+s d)/36`$, where $`d`$ is the product of the marks in the
two small sides. Here $`w=16/1177`$. A zero weight excludes that tuple.
The two crossing pairs are then uniform on the $`6^2`$ possibilities, and
orientations have probability $`1/4`$. Write $`B=B_0`$, and use the same
names for pair marginals when the argument is $`a`$.

With $`f=(1,-1,0,0,0)`$, put $`V=\prod_i\sum_{j\in A_i}f(j)`$ and
$`U=\prod_i f(X_i)`$ within a group. The only pair type with a preference
between the two split mark signs contains one marked and one neutral site.
If the marked site is $`h`$, the small mark can be $`h`$ with two choices
of small neutral, or its opposite with one choice. Its conditional mean
mark among split choices is $`f(h)/3`$. A double-mark or double-neutral
pair induces no preference. On a pair word with $`V\ne0`$ the neutral and
split contributions to its mass are proportional to
$`(1-w)4/9`$ and $`w/4`$. Their split fraction is $`4/520`$.
Consequently, on every one of the 100 words,

```math
B_s(a)/B(a)=1+s t V,\qquad t=1/1170.
```

Every denominator is positive. The program also verifies this identity
by weighted enumeration of all cuts, pairs and orientations.

The **preparation** is a single law, fixed before the report,

```math
p(a)=B^m(a)\,\mathbf 1_{|y|\le5400}e^{g_y}/N,\qquad
 Y=\sum V\pmod{16384},\qquad N=\sum_{|y|\le5400}a_y e^{g_y},
 \quad a_y=B^m(Y=y).
```

Use centered residues. Bob uses $`T=\sum U\pmod{8192}`$ with the given linear
interpolation. The last knot still affects distances $`4033`$ through
$`4095`$. At distance $`4096`$ alone $`H=0`$. His two squared entries are
$`H,1-H`$. Alice uses $`s=0`$ in the rare branch and chooses a sign with
probabilities $`r_{sy}`$ in the common branch. For either report her
**announcement** has one squared entry per actual $`(s,C)`$,
$`r_{sy}\prod_i B_s(C_i\mid A_i)`$, where $`i`$ now indexes groups and
$`r_{0y}=1`$. Use fair common signs
on unused residues. Every column sums to one even on pairs inconsistent
with Bob's word. This follows from the conditional cut law on all words
and the normalized sign probabilities. Zero split weights stay zero.
No lab measures $`Y`$, $`T`$, group histories or any finer random choices.
The counters can be computed and uncomputed coherently.

The preparation fixes the pairs. The reply samples conditional cuts and
the comparison uses the full reference law. Conditional on a retained $`y`$,
before the report, the actual pair distribution is exactly $`B^m`$ given
$`y`$. For scoring a possible $`s`$ use $`B`$ for pairs, fair orientations and
$`B_s`$ for **conditional** cuts. This hybrid one-group law is the reference
$`B_s`$ divided by $`1+stV`$. The report likelihood still has to be included.

## Entropy and the unused part of the comparison

Let $`W=(s,C,E)`$ be a row, with $`s`$ determining the report. Given $`W`$, the
survivor lies in the box opposite the loss sites. Bob can communicate his
sides without refining any fixed row. Alice can then extract the opposite
sites from her pair labels, obtaining $`E`$ locally. At fixed $`W`$ a survivor
word determines a distinct basis label at each lab. Repetition yields
$`H_P(X\mid W)`$ nats by pure-state concentration, where $`P`$ is the actual
law. No measurement of the physical loss register is needed.

Write $`\ln |\mathrm{box}(W)|=nB_*+L`$ with $`B_*=\ln(6)/2`$. In a group
with $`j`$ large survivor sides, $`L_i=(j-1)\ln(3/2)`$. Let $`z_i`$ be the
product of the two lost marks if both small sides are neutral, zero
otherwise, and $`Z=\sum z_i/468`$. These are determined by $`W`$. Set
$`v_s(Z)=A_s Z^2+d_s Z`$, with
$`(A_0,d_0)=(.06432,0)`$ and $`(A_{\pm1},d_{\pm1})=(-.00351,\mp.00513)`$.
Use $`\lambda_s=\ln𝔼_{B_s^m}\exp v_s(Z)`$ and $`M_s=v_s-\lambda_s`$.

Choose $`\beta=.0485`$ and $`q_0=\beta`$, $`q_{\pm1}=(1-\beta)/2`$.
The normalized comparison $`Q`$ on full histories first uses weights $`q_s`$
and $`B_s^m`$ with fair orientations and then multiplies by $`e^{M_s}`$.
Given the cuts, a reference crossing pair and its orientation are uniform
over 12 ordered possibilities per flag. Conditioning on a loss site
therefore gives the uniform distribution on its opposite side. The price
factor is constant on that row, so $`Q(X\mid W)=1/|\mathrm{box}(W)|`$.
On the support of $`P`$ the comparison is positive.

The sign of the bound follows from an exact identity,

```math
H_P(X\mid W)=nB_*+𝔼_P\left[L+\ln\frac{Q(X,W)}{P(X,W)}\right]
                  +D(P_W\Vert Q_W).
```

Indeed $`\ln\frac{Q_W(W)}{P(X,W)}`$
differs from $`-\ln P(X\mid W)`$ by $`\ln(Q_W/P_W)`$.
The conditional cuts and orientations cancel in the full-history ratio,
leaving

```math
\ln N-g_y+\ell_s+M_s+\ln\frac{q_s}{b_s(T)r_{sy}},
 \quad \ell_s=\sum_i\ln(1+stV_i),\qquad b_0=H,\quad b_{\pm1}=1-H .
```

At a zero report weight use the expectation convention $`0\ln0=0`$.
In particular $`D_{\mathrm{Ber}}(0\Vert\beta)=-\ln(1-\beta)`$ is positive.

Use hybrid expectations given $`y`$ to form $`k_y=𝔼_y H`$,
$`D_y=𝔼_y D_{\mathrm{Ber}}(H\Vert\beta)`$ and
$`c_{sy}=𝔼_y[b_s(L+\ell_s+M_s)]`$. The report and sign log term
averages to $`-D_y-(1-k_y)D(r_y\Vert\mathrm{fair})`$. Maximizing
$`\sum_{s=\pm1} r_{sy}c_{sy}-(1-k_y)D(r_y\Vert\mathrm{fair})`$
gives $`r_{sy}\propto\exp(c_{sy}/(1-k_y))`$ by subtracting the divergence to
this normalized vector. Here $`1-k_y>0`$ since every $`H< 1`$. Define

```math
g_y=c_{0y}-D_y+(1-k_y)\ln\left[\frac12\sum_{s=\pm1}
                           \exp(c_{sy}/(1-k_y))\right].
```

The conditional mean cancels $`-g_y`$ exactly. Thus

```math
H_P(X\mid W)-nB_* = \ln N+D(P_W\Vert Q_W)
 \ \ge\ \ln N + D_{\mathrm{Ber}}(p_0\Vert\beta),\qquad
 p_0=\frac{\sum_{|y|\le5400}a_y e^{g_y}k_y}{N}.
```

The last step groups rows by Bob's report. It uses the exact normalized
prices, for which $`Q(s=0)=\beta`$. Discarding the entire nonnegative
divergence already gives the proposed bound.

## Variances and finite price normalizers

Under $`B`$ the probability of $`V^2=1`$ is
$`P_v=(1-w)4/9+w/4=520/1177`$. A marked survivor has probability $`1/3`$
per neutral flag and $`5/12`$ per split flag, giving
$`P_u=𝔼 U^2=(1-w)/9+25w/144=1186/10593`$. The signs are centered.
Conditional on $`V\ne0`$, both marked sites survive with probability $`1/4`$,
in which case $`U=V`$. Hence $`𝔼 UV=P_v/4`$.
For $`B_s`$ the mean of $`V`$ is $`stP_v`$. In the hybrid scoring distribution
the marginal of $`(V,U)`$ remains the one under $`B`$.

For the price normalizer the **reference** law gives each $`z_i=\pm1`$
probability $`q/2`$ with $`q=(1-w)/9=129/1177`$, independently between groups.
This requires two large-side losses, both marked. Therefore
$`𝔼 Z=0`$ and $`\mathop{\mathrm{Var}}\nolimits  Z=mq/468^2=5375000/5370651`$.
For the **hybrid** law, $`z_i=x\ne0`$ implies $`V=x`$, $`U=0`$ and
$`L_i=-\ln(3/2)`$. Its probability becomes $`q/[2(1+stx)]`$.
The raw mean and second moment are $`-stq/(1-s^2t^2)`$ and
$`q/(1-s^2t^2)`$ respectively. Conditioning on $`Y`$ and weighting by the
report may change these again. The calculation below does both operations.

For the reference sum $`S_z=\sum z_i`$ write $`R_j=𝔼 S_z^{2j}`$.
Differentiating $`F(x)=(1+q(\cosh x-1))^m`$ and multiplying $`F'`$ by the
base gives $`R_0=1`$ and

```math
R_j=q\sum_{i=1}^j\left[m\binom{2j-1}{2i-1}-\binom{2j-1}{2i}\right]R_{j-i}.
```

The program computes these rationals through $`j=64`$, then sums the
even coefficients of $`e^{A_s z^2}\cosh(d_s z)`$ times $`R_j/468^{2j}`$.
The odd terms vanish by reference symmetry. Coefficientwise the one-group
generating function is bounded by $`e^{x^2/10}`$ since
$`q\le (2j-1)!!/5^j`$ for $`j\ge1`$ (minimum $`3/25`$ at $`j=2,3`$). Thus
$`R_j\le(2j-1)!!(m/5)^j`$. Absolute price coefficients are bounded by those
of $`\exp[(|A_s|+d_s^2/2)z^2]`$. Using $`\binom{2j}j\le4^j`$ makes the tail
at most $`\rho^{65}/(1-\rho)`$ with
$`\rho=2(|A_s|+d_s^2/2)m/(5\cdot468^2)<.235`$.
This bound applies before taking the logarithm.

## Cyclic calculation and arithmetic checks

Set $`M=16384`$, $`J=8192`$, $`x=2\pi k/M`$, $`h=2\pi l/J`$, and
$`\chi=e^{i(xV+hU)}`$. The hybrid characteristic function is

```math
\phi=1-\frac{3P_v}4(1-\cos x)-\frac{P_v}4(1-\cos(x+h))
                     -(P_u-P_v/4)(1-\cos h).
```

For each sign define $`F_s=𝔼[\chi(L_i+\ln(1+stV)+ A_s z_i^2/468^2+d_s z_i/468)]`$ and $`G_s=𝔼[\chi z_i]`$.
The bank score transform is exactly

```math
C_s=m\phi^{m-1}F_s+
 \frac{m(m-1)A_s}{468^2}\phi^{m-2}G_s^2-\lambda_s\phi^m .
```

The square is complex multiplication, since both marked factors carry
the same Fourier phase. The factor counts ordered distinct groups.

For any even report function $`b`$ on the $`J`$ residues, use
$`\widehat b_l=J^{-1}\sum_t b(t)\cos(2\pi lt/J)`$. For $`a_y c_{sy}`$ sum
$`\widehat b_l C_s`$ over $`l`$, then invert in $`k`$ with
$`e^{-2\pi i k y/M}/M`$. For $`a_y k_y`$ and $`a_y D_y`$ replace $`C_s`$ by
$`\phi^m`$ and use the corresponding report function. For $`a_y`$ use just
$`l=0`$. The mark reversal in the enumerated law sends
$`(V,U,z_i,s)\mapsto(-V,-U,-z_i,-s)`$ preserving $`L_i`$. Thus
$`c_{-1,y}=c_{1,-y}`$ and $`g_y`$ is even. The implementation combines
conjugates and counts each $`1\le y\le5400`$ twice and zero once.
This excludes all other residues, including the centered endpoint.
It still counts all cyclic aliases of every retained residue.

Here $`0<\phi\le1`$ since $`2(3P_v/4+P_u)< 1`$. Keep $`|k|,|l|\le80`$.
For centered residues write $`d=\mathop{\mathrm{dist}}\nolimits _M(k+2l,0)`$.
We have $`2|l|\le |k|+d`$, so $`3k^2+d^2\ge3\max(k^2,l^2)`$.
The chord inequality $`1-\cos(2\pi u)\ge8u^2`$ on $`|u|\le1/2`$ gives
on every omitted mode

```math
(m-2)(1-\phi)\ge\frac{8(m-2)P_v}{4M^2}(3k^2+d^2)>129 .
```

All powers occurring in the score are consequently bounded there by
$`e^{-129}`$. After factoring this bound, absolute score coefficients sum
to at most $`m+mt/(1-t)+.00513m/468+.06432(m/468)^2+1< 4m`$.
Here $`|\lambda_s|< 1`$ is checked. The report coefficients for probabilities
are at most one, the Bernoulli divergence is bounded by
$`\ln(1/\beta)< 4`$, and there are at most $`MJ`$ terms with scale $`1/M`$.
Thus $`4mJ(10/27)^{129}< 10^{-42}`$ bounds every omitted contribution
to each unconditioned row quantity. The program adds this radius before
division by $`a_y`$, whose computed lower bound exceeds $`2.89\cdot10^{-11}`$
on the retained set.

The arithmetic uses signed integers with 176 fractional bits and outward
rounding, together with exact rational moments. The primitive root comes
from half-angle square roots by integer square root and quadrant rotations.
After factoring powers of two, logarithms use $`2\mathop{\mathrm{atanh}}\nolimits (u)`$
for $`0\le u\le1/3`$ with 60 terms and remainder at most
$`18/(8\cdot121\cdot3^{121})`$. Exponentials use division by 128, a
degree-29 Taylor polynomial for $`|x|\le1/8`$ with remainder at most
$`2/(8^{30}30!)`$, and seven squarings. Each remainder is bounded by one
unit of the working scale. No float participates in the certificate.

## Replay and implications

Run from the repository root, one process at a time.

```sh
python3 -BS checks/bank_cycle.py --pilot
python3 -BS checks/bank_cycle.py --fault
python3 -BS checks/bank_cycle.py --full
```

The pilot tests the physical histograms, exact raw moments and a full
three-group example on both cyclic groups of order four, including the
zero endpoint. A second evaluation sums products of grouped physical
histories directly for all signs. The pilot then tries five nonzero
frequencies in each direction on the large instance and makes no
numerical claim for it. The fault test first checks the intact fixture,
then reverses the ordered cross-term sign. It detects incompatible
values beginning $`.003240926460`$ and $`.003240930011`$. The [verification guide](../checks/README.md#one-bit-or-a-linear-report) gives measured costs.

| Quantity | Enclosure |
| --- | --- |
| $`\lambda_0`$ | $`[.06890982048273537238,.06890982048273537239]`$ |
| $`\lambda_{\pm1}`$ | $`[-.00348748248493419120,-.00348748248493419119]`$ |
| Retained mass before the exponential tilt | $`[.99999999081919115469,.99999999081919115470]`$ |
| $`N`$ | $`[1.00006771401557238536,1.00006771401557238537]`$ |
| $`\ln N`$ | $`[.00006771172308192147,.00006771172308192148]`$ |
| Actual rare probability | $`[.04848377615595902508,.04848377615595902509]`$ |
| Binary divergence | $`[.00000000285215393466,.00000000285215393467]`$ |
| Improved lower-bound expression | $`[.00006771457523585613,.00006771457523585614]`$ |

The improved expression divided by $`n\ln 2`$ gives more than
$`2.442287047216806\cdot10^{-11}`$ additional ebits per flag. Let $`y_*`$
be this certified formula including $`\log_2(6)/2`$, so
$`y_*>1.29248125038500096119`$. The achievable direct and split rate
bounds per qubit channel use are

```math
R_5(v)=\frac{2v(1-v)y_*+v^2\log_2 10}{5},\qquad
 R_8(v)=\frac{3v(1-v)^2}{8}\left(\frac{\log_2 3}3+\frac{2y_*}3\right).
```

The first expression credits the rank-ten pure state when both
excitations survive.
For the second, each three-excitation occupation has 30 ways to mark a
three-site part containing one excitation. Uniform squared weight $`1/30`$
makes this a complete choice. On one survivor Bob's part projection yields
a qutrit with probability $`1/3`$ or the five-site flag with probability
$`2/3`$, with unused factors separable from the relevant branch. Other
counts receive zero credit here. The corresponding slopes of these lower
bounds exceed $`.51699250015400038447`$ and $`.52124062518639476298`$.
Both expressions remain below the three-rail slope $`.5283208335737187…`$.
A lower bound of this size does not decide the exact yield of this
protocol, the best admissible preparation or the unrestricted channel rate.

A simple public encoding uses at most $`7n`$ bits for permutation tuples,
one for Bob's report, one for a possible sign, $`6m`$ for the cut tuples
(at most 45 per group), $`n`$ for sides and $`3n`$ for recovered sites.
That is 56,000,002 bits per bank before counts and concentration, with
extra part and projection messages for the split. Alphabet sizes grow
exponentially with bank length even though the communication bound is
linear. The counter and lookup kernels specify finite diagonal effects.
This calculation makes no resource-efficient implementation claim.

For fixed $`0< v< 1`$ grow the number of independent parent blocks first.
With a fixed frequency slack the probability of a shortage tends to zero
by bounded-count concentration. Discard fewer than $`n`$ leftover flags
in making banks. With $`m`$ fixed the bank labels are finite, and repeated
conditional pure states give the asserted entropy rate by Schmidt-type
concentration. Remove the slack after growing the supply. Take the
small-$`v`$ limit last. At the endpoints use the actual counts. No
central-limit approximation, bank-length limit, or large-rank credit
on failure enters the gain certificate.
