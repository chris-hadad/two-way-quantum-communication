# How many first answers need to be considered?

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

For two [saved blocks](first-tests.md), allowing an arbitrary
finite first report has the same optimum as allowing at most
**25 answers**. For comparison, even **one bit** can always
[witness a gain at a given input](extracting-a-bit.md). The best
bit can still fall short of the best larger report.

## Twenty-five equations

For two positions let $`p_x=\Pr(X=x)`$ before either measurement.
Keep every one of the 25 survivor coordinates, even at zeros.
Normalize each nonzero likelihood column to have sum one on
this set and denote it by $`v_s`$. Fix the preparation, shapes
and actual replies. The scale vector u obeys

```math
 u_s\ge0,\qquad \sum_s u_s v_s(x)=1\quad\text{for every }x .
```

Each entry of a resulting likelihood is automatically at most
one. The scales sum to 25. The objective in nats
$`\sum_s u_sY(v_s,q_s)`$ is linear. Here Y includes the column mass, as in
[the extraction formula](extracting-a-bit.md#a-quantitative-reduction).
From a maximizing point
with dependent positive columns, move in a dependence in either
direction. The objective must stay constant, since both
directions are feasible for a small move. Stop when a scale
vanishes and repeat. The result has at most the column rank
in active answers, hence at most **25**. A nonoptimal point
can first choose the nondecreasing direction. This is a
physical replacement of the instrument, retaining each chosen
reply with its own positive root. No finer choice is measured.

Consequently an optimal finite channel exists even with the
preparation free. Merge redundant reply labels at the same
cuts by conditioning on less information. Pad to 25 first
labels and take the maximum on the resulting compact product
of simplices. Conditional entropy is continuous including
zero entries. At fixed preparation one can use just the
$`|\mathop{\mathrm{supp}}\nolimits p|`$ occupied coordinates in the argument
after dropping null outcomes, then fill all dormant rows by
any valid distributions. Neither bound forces an optimal bit
or a small number of distinct **input laws**. At n blocks
replace 25 by $`5^n`$.

## A posterior form with one fixed preparation

There is an alternative exact optimization at fixed $`\pi`$.
For any posterior w on the occupied survivor words, take the
same $`P(E\mid X=x)`$ as in the prepared law and maximize
$`H(X\mid E,R)`$ over separating replies from $`A=A(X,E)`$,
with X now drawn from w. Call the result $`V(w)`$. The
conditional probabilities of the orientations given A can
change under w. The reply still cannot depend separately on
the orientation.

The arbitrary finite optimum is the upper concave envelope
of V at p. Indeed form any finite list $`w_s`$ with mixture
weights $`m_s`$ and mean p. Implement
$`b_s(x)=m_s w_s(x)/p_x`$ on the occupied words and complete
the others arbitrarily. This leaves the conditional law of E
at each x unchanged. One may choose the respective replies
independently. Conversely every experiment gives exactly such
a decomposition before the reply. The maximum number of
components required follows from the preceding scale argument.
Equivalently the optimum is

```math
 \min_\ell\{\ell\cdot p:\ \ell\cdot w\ge V(w)\text{ for all }w\}.
```

The continuous V has compact graph. The upper hull has a
supporting affine majorant at the relative interior point p,
and a constant can be absorbed into $`\ell`$. A silent optimizer
touches this hull exactly when its [row charge](extracting-a-bit.md#a-quantitative-reduction) works on all w. More precisely, take the expected
surprise of the silent prediction conditional on each occupied x
for the coordinates of the price vector. Reweighting X to w
preserves the conditional loss and reply laws at that x.

For the **uniform prior on pair words**, the value reduces
further to $`\max_w V(w)`$. The $`5^n`$ independent cyclic
name shifts take any maximizing w to posteriors averaging to
uniform p, and preserve the conditional loss law and all
admissible replies. Uniformity of p alone would not imply
this symmetry. At two positions $`E\mid X=x`$ in this test
is uniform on the 16 words different in both coordinates.

## Opposite strengths and controls

For a nonconstant bit p let $`m=(\max p+\min p)/2`$,
$`d=(\max p-\min p)/2,\ f=(p-m)/d,\ t=d/m,\ u=d/(1-m)`$.
Thus $`d=tu/(t+u),\ m=u/(t+u)`$. Denote the excess of one
column over its expected four-line price by B, retaining its
own reply. Homogeneity and completeness give exactly

```math
 Y-\ln6=d\left(\frac{B(1+tf)}t+\frac{B(1-uf)}u\right).
```

A positive first term alone is insufficient. Use the
[off-diagonal example](two-noisy.md#an-actual-channel-where-the-two-signs-matter)
with the 24 occupied words, fixed small sides 34 and a bit
indicating C except for probability half at 01. Then
$`\Pr(S=1,X=01)=1/48`$ and $`\Pr(S=1,X=10)=1/24`$.
Transposition exchanges the probabilities but leaves the
actual 1.4448327749 nats unchanged. The two excesses after
scaling back are about .08742 and −.43435. The checker moves
the middle to within $`10^{-12}`$ of each endpoint, tests
unequal errors, two tiny biases and a genuinely rare answer.
Its first column still exceeds its price at maximum
likelihood $`10^{-12}`$, while the total loses.

Finally take uniform pair words and use $`b_0=(i+1)/12`$,
$`b_1=(j+1)/12`$, $`b_2=1-b_0-b_1`$ on survivor ij. Their
rank is three by taking the differences at 40 and 04 from
00 and the row at 00. All 25 rows are different and no two
centered nonconstant columns point in opposite directions.
Use columns $`(1-t)b_0,(1-t)b_1,b_2,t(b_0+b_1)`$. Number
pair words k and the 64 legal cuts at a word in lexicographic
order, singleton choices before two-name cuts, starting at
zero. The first three labels use cut $`13k+7s\bmod64`$.
The fourth uses the uniform reply. The endpoint yields are
.0123293272 and .8280964345 nats. At $`t=2/5`$ the yield is
their affine interpolation. The better endpoint here has
two active reports and still nine distinct input laws.

The [column checker](../checks/short-bank/columns.py) is part of the
[short-bank checks](../checks/README.md#short-bank).
Every original history with positive weight is charged, with
legal kernels on every omitted word. The script uses rationals
and reduces log arguments by powers of two. The 48 odd terms
through degree 95 each lose less than one unit at $`10^{-42}`$
and the remaining tail is below one unit. At most 128 such
series errors enter one log. Row and cell weights each sum
to at most two and the two price coefficients have total
absolute multiplier at most 14. Thus each unscaled entropy
or price error is below $`10^{-35}`$. Even the rare tests use
the common factor d before checking the result. Printed
decimals are diagnostic.
