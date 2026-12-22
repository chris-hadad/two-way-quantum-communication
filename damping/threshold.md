# One explicit yes-or-no question beats omission

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Bob can gain with a **deterministic partition**. He does not need
an outcome with a finely adjusted likelihood on each word. He
needs to preserve coherence among the words on the same side
of his decision. The example here puts 93,600,000,000 saved flags
in a single bank, and the yes probability is about one in a
trillion. This is a mathematical distinction. We do not propose
running the experiment at this scale.

In the [ordered experiment](counted.md) with a freely
chosen preparation let $`B=\ln(6)/2`$ and use nats. Every
strategy with cuts chosen before the survivor report has
yield at most $`nB`$, even at a different preparation and with
no compulsory measurement. Our reply waits for the bit. We
obtain

```math
n=93\,600\,000\,000,\qquad
 1.01310939\cdot10^{-12}< p_{\mathrm{yes}}< 1.01310940\cdot10^{-12},
 \qquad Y-nB>1.08\cdot10^{-13}.
```

This counts both yes and no. The [rank theorem](density.md)
also rules out the same gain using any exact linear report
over the five-element field in any fixed site numberings.
Alice's reply can be stochastic in both comparisons.

For comparison, a [stochastic bit](bank-bit.md)
gives a much bigger gain per flag. Neither example
crosses the three-rail threshold. The [fixed decisions
argument](fixed-maps.md) concerns a different question,
whether both laboratories can dispense with stochastic
reports when repeating a prepared block.

## The preparation

Use 13 independent groups of $`m=2\,400\,000\,000`$ triples.
For clarity only this section and the next use a **single**
group. Mark sites by $`f=(1,-1,0,0,0)`$. A cut is named by its
two-site side. For each triple use one of three laws on the
cuts, crossing pairs and orientations.

* C draws three independent cuts uniformly from the pairs
  of neutral sites 2, 3 and 4.
* $`C_+`$ and $`C_-`$ choose cuts with one mark and one neutral
  name each, uniformly subject to the product of the three
  small-side marks being +1 and −1, respectively.

In all three cases, on each cut independently draw the
unordered pair uniformly among the six crossing choices
and orient it by a fair coin. Set

```math
t=1/12000,\quad w=64/12037,\quad
 B_0=(1-w)C+w(C_++C_-)/2,\qquad B_\pm=(1-w)C+wC_\pm.
```

Write $`U`$ for the product of f at the three surviving sites
and $`V`$ for the product of the three sums of f over a pair.
On pairs alone $`B_\pm/B_0=1\pm tV`$. To see this, the only informative
pair at a site has one mark and one neutral name.
Of the three ways to split the marks and cross this
pair, two put its mark on the small side and one puts
the other mark there. The conditional mean small-side
mark is thus a third of the pair sum. On a triple with
$`V\ne0`$ the neutral and split contributions are proportional
to $`(1-w)(2/3)^3`$ and $`w/8`$. The split fraction times
$`1/27`$ equals t. For $`V=0`$ one of the three sites
has zero preference. [The program](../checks/threshold.py)
checks the identity on all 1,000 words. If a word has
no neutral realization, the split choices still give
strictly positive pair mass.

The same ratios hold on adding fair orientations. They
do not hold on adjoining cuts.

Let P be the equal mixture of the two **product** laws
$`B_\pm^m`$. For group pair words the ratio to $`B_0^m`$ is

```math
F=(F_++F_-)/2,\qquad
 F_\pm=\prod_{i=1}^m (1\pm tV_i).
```

Alice prepares the product of the 13 group **pair marginals**
of P once, using the announced permutation filter. She
does not observe a sign. As in [the original law](counted.md)
the input amplitudes after relabeling are the positive square
roots of pair probability times $`2^{-n}`$, with the loss label
retained. In this description probabilities, mixtures and
conditional laws specify Kraus entries. They do not specify
a sequence of finer measurements.

## The bit and the reply

Within each group put

```math
S=\sum_{i=1}^m U_i,\qquad j=\left\lfloor\frac{|S|+250}{500}\right\rfloor .
```

On the whole bank Bob announces **yes iff each j is at most
180 and their sum is at least 676**. This is one binary
orthogonal projection with its complement. No individual j,
triple product, magnitude or sum is announced. Alice uses
the conditional distribution of the cuts given the pairs
from $`B_0^m`$ on yes and from P on no, independently in each
group. The two rules are complete, including on cells not
used by the selected branch. Use one positive square root
for each reply tuple and uncompute any work records. In a
basis history the mass is exactly the prepared pair mass
times $`2^{-n}`$ times the bit indicator times the conditional
reply probability. The cut always separates the pair.
Reporting the survivor sides and recovering the losses leaves
the Schmidt probabilities given by the normalized cell
weights at each fixed loss and transcript.

Omitting Bob and using P as the reference reply yields $`nB`$.
Indeed given the cuts and losses the survivors are uniform
over the box of opposite sides. At fixed pairs and cuts
the orientations are fair, giving the mean log box $`nB`$.
This also gives an upper bound for any prior and any early
reply by the maximum side-size product six. A compulsory
report with the same early cuts can only reduce the yield.
The common prior above attains omission exactly.

## A score that can be added before deciding

Let $`L`$ be the log of the opposite box size within a group.
Use $`𝔼_0`$ for $`B_0^m`$, $`𝔼_+`$ for $`B_+^m`$.
Write $`A_j`$ for the event of score j within the group,
$`p_j=𝔼_+1_{A_j}=𝔼_0 F1_{A_j}`$.
The last equality uses evenness under flipping the marks
on one axis of every triple, which interchanges the two
signs and negates S. This is why we sum over both tails.
For a function $`\phi`$ of the losses and cuts in this group
write $`N=𝔼_0 e^\phi`$. Define

```math
W_j=𝔼_0[1_{A_j}F(L-\ln F+\phi-\ln N)]
             -𝔼_+[1_{A_j} L].
```

For the first expectation with $`\phi`$ we use only a
sign-invariant function below. Let $`𝒞`$ denote
the qualifying vectors of 13 scores. If $`p`$ denotes the
true yes probability, then

```math
\begin{aligned}
 p&=\sum_{\mathbf j\in𝒞}\prod_i p_{j_i},\\
 Y-nB&\ge
 13\sum_{\mathbf j\in𝒞}W_{j_1}\prod_{i=2}^{13}p_{j_i}
       -h_2(p).
\end{aligned}
```

Here $`h_2`$ is binary entropy in nats. For a direct proof,
compare the true row law to a reference. Give yes mass p,
with its group rows independently drawn from $`B_0^m`$ tilted
by $`e^\phi/N`$. Give no the remaining mass with rows from
the product of P. Replacing actual row probabilities by
these in the conditional surprisal loses a nonnegative
divergence. On yes each actual cell has relative density
$`\prod_i F_i`$ against the untilted reference cells, and
on no its density is one against the omission cells.
The box term on no cancels the corresponding part of
the original mean log size. Evenness allows the remaining
subtraction on yes to use the plus law. These steps give
the display, including the full cost of the bit. They require
no independence of different groups **after** the decision.

## Bounding a group score

On a main triple with three neutral cuts put $`Z_i=U(E_i)`$.
On every split triple put $`Z_i=0`$, regardless of the three
losses. Here $`U(E_i)`$ is the product of f on the lost sites.
A nonzero $`Z_i`$ requires all survivors on the small sides,
and then $`Z_i=V_i`$. In particular $`U_iZ_i=0`$.
Write $`z=(1-w)/27`$,

```math
y=.19\frac{(\sum_i Z_i)^2}{mz},\qquad
 \phi=y-y^{81}/81! .
```

This is a row price. No player is given E. Both y and
$`\phi`$ are invariant under the sign flip.

**Mixture.** For $`\lambda=F_+/(F_++F_-)`$ the slack of
the log-mixture identity is $`Fh_2(\lambda)`$. Use
$`h_2(u)\le2\ln 2\sqrt{u(1-u)}`$. Indeed by symmetry put
$`u=(1+\tanh x)/2`$ with $`x\ge0`$. Then
$`\cosh x\,h_2(u)`$ has derivative
$`\sinh x\ln(2\cosh x)-x\cosh x\le0`$ since
$`x\coth x-\ln(2\cosh x)`$ decreases to zero
by $`\tanh x\le x`$. Use continuity at the endpoints.

After integrating over $`A_j`$, the resulting lower bound
for $`-𝔼_0 1_{A_j}F\ln F`$ is

```math
-𝔼_0[1_{A_j}F_+\ln F_+]+p_j\ln 2
 -(\ln 2)𝔼_0\left[1_{A_j}\prod_i(1-t^2 V_i^2/2)\right].
```

The last step is $`\sqrt{1-r}\le1-r/2`$. In particular the
two signs give only the indicated credit. The saving is
an average. For example, take every pair to be 01.
Then both likelihoods are one, even on orientations with
sum 26,000 in each group. The thirteen scores of 52 meet
the threshold, with no saving from mixing on that history.

**Normalizer and high power.** With $`P_{80}`$ the exponential
series through degree 80, integration of
$`1-(\ln P_{80})'=y^{80}/(80!P_{80}(y))`$ from zero gives
$`e^\phi\le P_{80}(y)`$. Under $`B_0`$ the step $`Z_i`$ has mass
$`z/2`$ at each sign. Bound the moment generating polynomial
coefficients of the sum by those of
$`\exp(\lceil mz\rceil(\cosh u-1))`$, using $`1+a\preceq e^a`$
for a series with nonnegative coefficients and zero constant.
This gives the upper bound on N.

Under the $`F_+`$ tilt on the actual **reference cuts**, condition
on the vector of survivor products U. On a nonzero U the
corresponding Z is zero. At each zero it is independently
$`\pm1`$ with probabilities $`z(1\pm t)/(2a_0)`$, where
$`a_0=\Pr_+(U=0)`$ on a triple. Thus even given all U, use
the same coefficient argument with

```math
\exp\big[\lceil mz/a_0\rceil(\cosh u-1)
       +\lceil mzt/a_0\rceil\sinh u\big]
```

for the 162nd moment. Its coefficients also cover fewer
than m eligible steps. Differentiate this exponential
to get the positive recursion in the checker. It bounds
the conditional mean of $`y^{81}/81!`$ by $`10^{-15}`$.
In particular there is no multiplication of a standalone
tail probability by an uncontrolled log likelihood.

**Walking on the integer sum.** Let $`a_v=\Pr_+(U=v)`$,
$`P_l(s)=[x^s](a_{-1}/x+a_0+a_1x)^l`$. Compute also a
subprobability step by weighting $`B_0`$ by $`1-t^2V^2/2`$.
Its mth power gives the overlap term above. On a single
triple with log size $`L_1`$ define signed coefficients

```math
c_v=𝔼_{B_0}[1_{U=v}(1+tV)(L_1-\ln(1+tV))]
                    -𝔼_{B_+}[1_{U=v} L_1].
```

The constant $`3\ln 2`$ in $`L_1`$ cancels at each v by the
pair-marginal identity. The remaining component equals
$`\ln(3/2)`$ times the number of large survivor sides.
For each sum s the log size and the plus log likelihood
therefore contribute $`m\sum_v c_v P_{m-1}(s-v)`$.
For the positive y term the exact contribution is

```math
.19\,[P_{m-1}(s)+(m-1)zt^2P_{m-2}(s)] .
```

Expand the square into diagonal and off-diagonal terms
and use $`UZ=0`$. Only after summing s in each bin do
these formulas replace the sign mixture by the plus law.

## Finite verification

Run **python3 -BS checks/threshold.py** from the repository root. It uses integer and
rational arithmetic. There is no fit or sampled decision.
The cut counts use all 1,000 words. The one-step scores
use three templates with 1,728 histories each. Relabeling
neutral sites and flipping an even number of marks are
transitive within each orbit and preserve the scores.
All log intervals use binary reduction and the positive
odd expansion of twice inverse hyperbolic tangent.

For coefficients $`p_j=[x^j](a/x+b+cx)^l`$ the positive
ratio $`r_j=p_j/p_{j-1}`$ satisfies

```math
r_j=(l-j+1)c/[jb+(l+j+1)a r_{j+1}].
```

Differentiate the power. Bound the ratio at 190,000 by
dropping the last term, starting with lower bound zero.
Recurse downward and multiply intervals outward, also
with left and right exchanged. For normalization use
all ratios through 168,000. On either side even the
normalized tail is below $`10^{-46}`$ in total by the
two exponential moment checks at $`1001/1000`$ and its
reciprocal, using $`\ln(1+u)\ge u-u^2/2`$ at $`u=.001`$.
For the overlap power restore the subprobability mass
to the mth power by upward squaring. The grid denominator
is $`10^{52}`$. The last score bin ends at 90,249. Mass
beyond that range goes to no in the **actual experiment**.

For the sum across groups fold every index at or above 676
into 676, since the remaining scores are nonnegative.
The checker first bounds probabilities on the other twelve
groups. Add $`6p_j`$ to each single-group score to make its
lower bound nonnegative before convolution. Remove $`13\cdot6p`$
using the upper bound for p. Finally replace $`-h_2(p)`$
by $`p\ln p-p`$ at that same upper bound, using monotonicity.
The integer output is 10,818,141 in units of $`10^{-20}`$
nats as a lower bound. None of the many zeros in the common
or rare support are credited as successful events.

## Physical costs and limits

The parent probabilities remain $`(1-v)^2,2v(1-v),v^2`$
with survival v. The rank on a row counts the compatible
survivors with the required decision and a positive cut
probability. At yes these are exactly the words in the box
meeting the threshold. At no the group must admit the cuts
under at least one consistent sign, which is testable from
the cuts alone. Under that condition count exactly the
complementary words in the box. Their weights are uniform
on no. On yes use the full $`\prod F_i`$ weights. Log rank
alone would be inadequate there. The rank never exceeds
$`3^n`$. Use one bit, at most $`\lceil n\log_2 10\rceil`$
reply bits, n survivor-side bits and $`\lceil n\log_2 5\rceil`$
loss bits, besides the permutation message of at most
$`\lceil n\log_2 120\rceil`$ bits, public counts and concentration.
All local tables are finite. The sign choices are summed
in the likelihood, with no additional measurement.
There is no shared seed, free ebit, or call to a loss oracle.

Reversing the two response kernels reverses the mean
log-box change since either fixed rule has mean log box
$`nB`$ before the report. The positive lower bound proves
that the reversed rule loses to omission. An upper bound
on the gain of the actual rule is $`np\ln(3/2)`$ by the
possible log-box difference on yes. Also
$`I(X;\text{bit}\mid A)\le h_2(p)< 3\cdot10^{-11}`$ nats.
Hence at least $`n\ln 2-3\cdot10^{-11}`$ nats of orientation
ambiguity remain. In either chain order the expected fraction
with fine or coarsened minority probability below $`u< 1/2`$
is at most $`3\cdot10^{-11}/(2n(.5-u)^2)`$ by the KL
chain, coarsening and Pinsker. This verifies both tail
tests at .16 and .38. See the [two orientation tests](bank-bit.md#what-a-refinement-costs).

Writing $`y=Y/(n\ln 2)`$, both slopes $`2y/5`$ and
$`(\log_2 3)/8+y/4`$ miss three rails even at this upper
bound. Repeated **fixed** banks give an extensive gain
over omission in this ordered experiment. The upper bound
on that gain per flag is below $`5.93\cdot10^{-13}`$ ebits.
The larger target used for the noisy bit would be impossible
here even in the absence of laboratory error.

## A separate concentration target for the deterministic bit

On yes the largest to smallest nonzero weight ratio in
any loss row is at most $`[(1+t)/(1-t)]^{n/3}`$ by the
product formula for F. On no it is one. Each conditional
rank is at most $`3^n`$, so every positive probability
is greater than $`2^{-2n}`$, since $`27(1+t)< 64(1-t)`$.
Take $`k=10^{52}`$ independent collected banks. In Bell
pairs set

```math
L=\left\lfloor k(nB+5\cdot10^{-14})/\ln 2\right\rfloor .
```

This is an explicit sufficient count for an ideal test.
The gap between the expected total Schmidt surprise
in bits and $`L+1`$ exceeds $`8\cdot10^{-14}k`$ using
the proved gain. The independent surprises, with
the labels also drawn, lie in $`[0,2n]`$ per bank.
Hoeffding bounds the expected mass of probabilities
above $`2^{-L-1}`$ by

```math
\exp[-2k(8\cdot10^{-14})^2/(2n)^2]< e^{-1000}.
```

Use [the usual projection and conversion](counted.md#what-repetition-costs).
If the mass to remove in a conditional row exceeds
one half, abort. Otherwise remove that mass by
projection, aborting on the removed part. All remaining
normalized entries are at most $`2^{-L}`$, enough for
exact conversion. A product fallback gives full trace
norm error at most $`4e^{-1000}`$ plus twice the supply
failure probability. For a vanishing error sequence,
increase k at fixed n and a fixed positive rate backoff,
then let the backoff tend to zero. Grow the supply at
fixed positive survival and take the survival limit last.
No observed precision or practical cost follows from
these ideal estimates.
