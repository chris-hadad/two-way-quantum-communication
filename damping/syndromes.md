# Exact parity reports, including singleton labels

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Give the five sites in each position two colors. One color can be a
single site. Bob can ask any sequence of parity questions about
the colors of his survivors, choosing the next question or stopping
after each answer. He announces the answers. Alice uses all the
answers and all her occupied pairs to choose how to separate them.
Even with **overlapping questions and arbitrary correlated
preparations**, this cannot improve the best independent crossing
rate of $`\tfrac12\log_2 6`$ ebits per success.

It matters which parities are actually announced. We give a
quantitative version for an imperfect match to this model. In
particular, keeping a hidden record of individual tests could
change the answer. No linearity in the five-valued site names
is required.

## The assertion

Use the [ordered experiment](ordered-rate.md) with n positions, and nats.
Fix a binary coloring on each site alphabet before the report.
Constant colors may be replaced by a nonconstant coloring with
an unused coordinate and an adjusted right hand side. Write
$`b(X)`$ for the word of color bits. Suppose each actual first
outcome s has likelihood

```math
c_s\,\mathbf{1}\{M_s b(X)=d_s\},\qquad c_s\ge0 .
```

All matrices and equations here are over the binary field.
The likelihoods must sum to one at every X. A transcript of
successive parity checks has this form. The matrices may depend
on s, and the supports may overlap. The colorings are common
to the outcomes at the given preparation.

Then $`Y=H(X\mid E,S,R)\le n B`$ where $`B=\tfrac12\ln6`$.
This is sharp. Use uniform independent pairs across known
two-versus-three cuts, use those same colors and keep the
cuts. Every survivor color follows from the loss, so even
announcing every parity costs no yield. This optimizes over
inputs. At one fixed preparation learning the answers can
change the best choice, as in [the three-position example](majority.md). There the H count is
one or two on every supported orientation, so its parity
specifies the majority. On unused columns one may choose
the parity rule on the whole input alphabet.

## A probability assignment on one row

Here is the counting argument that also handles noisy reports.
Allow **any** actual channel from X and choose any matrix $`M_s`$
for each outcome as a test. In the analysis only put
$`D=M_S b(X)`$. At each fixed $`A=a,S=s`$, let C be the positions
where the occupied sites have different colors. Take a basis
of the columns of $`M_s`$ in C. Fix the selection before looking
at the orientations, for example by increasing position.
Let k be its rank, the number of selected positions. Given a
and $`s,D`$, the remaining $`n-k`$ orientation bits determine all
the others by substitution. They need not be fair in the
general version.

Fix $`e,s,r,D`$. Count all possible survivor words in this row.
At i let t be the size of the side opposite the loss. Let a
lowercase j denote the total number of sites of color opposite
the lost one, and u the number of those j on the available
side. Use these denominators.

| Size | Ordinary g | Selected h |
| ---: | ---: | ---: |
| 1 | 4/3 | 3/2 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 9/2 | 4 |

For a candidate x, recover its pair word from e, x and thus
its selected positions. Assign mass equal to the product of
the **reciprocals** of the indicated denominators. In particular
the selection need not be visible given the row.

**Claim.** The sum of these masses is at most one. For a set
C of changes the equation on the row is

```math
M_s\mathbf{1}_C=D+M_s b(e).
```

The selected positions depend only on C, s. Put
$`q=1-(t-u)/g(t)`$ separately at each position. The sum for
unchanged letters there is $`1-q`$. The sum for changed letters
is $`u/g(t)\le q`$ on unselected positions and
$`u/h(j)\le\min(1,2q)`$ on selected positions. The latter follows
from $`u\le j\le h(j)`$ and $`g(t)\ge t`$. For $`t\le3`$ use
$`h(j)\ge 3/2`$ and $`q\ge u/t`$. For $`t=4`$ we have $`u=j`$ and
$`2q=(2+4j)/9`$.

Sum the products of these upper weights over the solutions C.
Holding other variables fixed, the sum is affine on either
half of each q interval. It suffices to check $`q=0,1/2,1`$
in all positions. At a corner, zeroes force no change and
ones force a change. Suppose l positions remain at a half
and their columns have rank d. There are at most $`2^{l-d}`$
solutions. In any one of them the selected half-columns are
independent, hence number at most d. Its product bound is at
most $`2^{d-l}`$. This proves the claim including empty rows,
dependent equations and zero columns. It works for any
independent selection from C. The largest possible selection
is useful in the next step.

## Averaging in the physical order

Negative log mass bounds the row entropy in expectation.
At fixed $`A,S,D,R`$ the exact affine channel gives a uniform
distribution on the compatible orientations. Indeed the
original orientations were fair and Alice's reply cannot
distinguish them at fixed $`A,S`$. The nonbasis bits are
therefore independent and fair. Each gets mean log cost B
since $`g(t)g(5-t)=6`$. A selected coordinate has opposite
colors and uses h of the actual survivor color size.
Its assignment may be highly biased. To average correctly,
start with a reference cost of B for each same-color pair,
and log h of the survivor color size on every mixed pair.
This reference has mean nB **before the messages**, since
$`h(j)h(5-j)=6`$. On selected positions we have charged
exactly the reference. On all others the actual charge
and the reference both have conditional mean B by fairness.
This proves the assertion. Dropping cuts that never occur
can only reduce the row sums.

The distinction between selected and merely sensitive
coordinates fixes an earlier [normalization failure](limits.md#one-check-on-three-mixed-pairs).
Treating every changed bit as determined on a parity fiber
would count too many alternatives.

## How much mismatch is allowed?

For general likelihoods, define

```math
K= 𝔼[n-k]\ln2-H(X\mid A,S,D).
```

This is the mean divergence from uniform on the full orientation
fiber at the actual pair word. It can be evaluated without
Alice's reply. Then

```math
\begin{aligned}
Y&\le nB+H(D\mid E,S,R) \\
&\quad+\ln4\,\sqrt{2\,𝔼[n-k]\,K}.
\end{aligned}
```

First disclose D in the entropy, paying its remaining entropy
given the losses and the **actual** record. At fixed $`a,s,D,r`$
the orientation distribution is unchanged by r. On each
unselected bit the difference of log charge and reference
takes opposite values of magnitude at most $`\ln4`$.
For example the largest ratio between g and h in either
direction is three with this table. The absolute bias
$`d_i=|2\Pr(\text{first orientation})-1|`$ costs at least
$`d_i^2/2`$ in divergence from a fair bit. Summing these
divergences costs at most the whole fiber divergence by
conditional subadditivity and the bijection on the remaining
bits. Cauchy applied over histories and unselected positions
gives the bound. With the displayed denominators one can
even use $`\ln3`$ in place of $`\ln4`$, since the ordinary charge
compared to B on an unmixed bit also meets that bound.

If the likelihood at s is any function of $`M_s b(X)`$,
then $`K=0`$. Thus arbitrary stochastic postprocessing of
fixed parity checks is excluded from a leading win when
the hidden answers cost at most
$`5\ln(3)/6-B=0.0196305\ldots`$ nats per success after
conditioning. As one example, even one completely hidden
binary answer per 36 successes is within the allowance.
For larger costs use the inequality itself. The theorem
does not discard the cost of a concealed measurement or
claim a ceiling for every nonlinear report.

[Counting and adversarial checks](../checks/syndromes.py) ·
[A second set of weights](../checks/binary_trial.py) ·
[Rate conversion](ordered-rate.md)
