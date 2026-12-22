# One binary label per survivor cannot suffice

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Pick any division of the five sites into two colors at each
position. Bob may use **any** finite stochastic function of
the whole survivor color word as his first measurement.
He can combine overlapping tests, use a nonlinear rule or
report only a noisy hint. The occupied pairs can have any
joint law and Alice can use all the pairs and the actual
report to choose all her cuts. Neither party needs to read
the individual colors.

For the [five-site score](experiment.md) the yield is below
three rails to first order at every length. We also obtain
an exclusion when Bob can distinguish two individual sites
and groups the other three into one color. The smaller the
available set of labels, the more restrictive the charge
can be. In nats, sum the following **lower bounds on the
deficit** $`\Delta=n\ln(5/2)-Y`$ over positions.

| Observation class sizes | Deficit per position at least |
| --- | ---: |
| 1 and 4 | 0.006890 |
| 2 and 3 | 0.004430 |
| 1, 1 and 3 | 0.001626 |
| All five sites distinct | 0 |

For a fixed choice of classes, the first three numbers exclude
a leading gain since each exceeds 0.000780492. A constant
label can use an ignored binary choice. One may leave some
positions unrestricted and apply the sum. For instance just
18% of the positions of type 2 and 3 suffice if the rest are
unrestricted. The direct and split [rates](experiment.md#rates-and-resources)
have the same winning threshold. The [exact parity theorem](syndromes.md)
still gives the stronger independent ceiling for its own class.

## Why the number of forced bits fails

Take three independent uniform occupied pairs. Mark sites
1 and 2. Bob announces whether exactly two survivors are
marked. On yes Alice isolates the lesser occupied endpoint
at each position. On no she isolates the greater. At loss
000 and the three cuts isolating 0, the yes row has 24
equiprobable survivor words and mass $`24/8000`$. Each such
word has two marked positions forced by its pair word and
the report. Using the [affine counting charges](syndromes.md#a-probability-assignment-on-one-row)
on both requires probability mass
$`24(1/2)^2(2/9)=4/3`$ in that one row. Counting all the
apparently determined letters is invalid.

## Test a second draw instead

Use X and W, independently drawn at the same loss and
transcript, and the laws P and Q of the [divergence
comparison](experiment.md#two-comparisons-on-the-same-histories).
Fix one position. Write a for the original pair, w for the
second site, z for its color and r for Alice's cut at that
position. Choose two positive factors.

* $`l(a,z)`$ has mean one on a uniform site at each fixed a.
* $`g(a,r,w)`$ has mean one on a uniform site **within each
  color** at each fixed $`(a,r)`$. Use one on null noncrossing
  columns.

Under Q the second word is initially independent uniform.
Conditional on its color word, A and both reports it still
consists of independent uniform sites within those colors.
Thus the product of all the g factors has conditional
mean one. Now remove the reports and take the expectation
of the product of l. This gives one as well. Therefore

```math
\Delta\ge \sum_i 𝔼_P\ln(l_i g_i).
```

The first factor can depend on the **occupied pair**.
Replacing it by a test of the marginal color frequencies
loses information even when each survivor site is uniform.

We can subtract an orientation term H of mean zero. If
the two colors differ, give H opposite values on the two
orientations, depending only on the pair's colors. Its
mean vanishes before either report. If they agree, let
H depend also on the cut, still taking opposite values.
Flipping that orientation preserves both likelihoods so
its mean vanishes even at fixed A and reports. Write
H as a function of the ordered survivor and loss $`(x,e)`$ and r.

At fixed full E and reports, X and W are independent with
the same distribution. At the current loss e, both x and
w range over the side opposite e. For any probability
vector v on those sites the required check is

```math
\begin{aligned}
L_{xw}&=\ln l(\{x,e\},z(w)) \\
&\quad+\ln g(\{x,e\},r,w) \\
&\quad-H(x,e,r)-d, \\
\sum_{x,w}v_xv_w L_{xw}&\ge0 ,
\end{aligned}
```

where d is the appropriate deficit from the table. This
uses the actual conditional law, including its nonuniform
probabilities, without any independence between axes. Take
the expectation, then restore H to obtain the bound.

### Reproducing the certificate

[Integer weights](../checks/site_labels.py) define l and g. Index
colors by increasing size, beginning at zero. For l select
the row of weights indexed by the unordered endpoint colors
and divide by its mean over the five sites. For g take the
two entries indexed by the smaller side's color counts,
the endpoint colors in side order and z. Divide by the mean
within z. Missing side entries are both one. If the two
singleton colors are interchangeable, use the lexicographically
first of the two index descriptions for g. Order the cut
by its smaller side first. The orientation terms in millionths
use the mixed coefficient with positive sign on the smaller
color and zero on ties between different colors. On a
same-color edge use the fixed coefficient with positive
sign on the smaller cut side.

The program checks the mean constraints with fractions
and works on all 35 labeled partitions including the two
orders of singleton names, all 15 cuts and all five loss
letters. The quadratic check replaces log by a lower
bound. For a positive ratio z set $`t=(z-1)/(z+1)`$. Sum
$`2t^j/j`$ through odd degree 49, subtract
$`2|t|^{51}/[51(1-t^2)]`$ and round down in units of
$`10^{-16}`$. Symmetrize the matrix by adding its transpose.
Nonnegative entries suffice on any cone. If an off-diagonal
entry is negative, replace one of the two corresponding
rays by their sum in one child, and the other ray in the
other child. These children cover the nonnegative cone
according to which coefficient is larger. A negative
diagonal or an unresolved branch fails the test. Some
entries really are negative before subdivision.

There are 2,625 original rows and 52,665 terminal pieces.
[A different certificate](../checks/label_collision.py)
uses 41 classes of rows, bounds a collision of the two
singleton labels by Cauchy and minimizes one-variable
quadratics exactly. Each check covers the continuous
simplex. Fitting candidate prices has no certification role.

## Extra information inside a color

For a general channel on X keep a fixed labeling and let U be
the color word. Put $`I_1=I(X;S\mid U)`$ and
$`I_2=I(X;S\mid A,U)`$. If V is the expected sum of squares of
the same-color coefficients of H on the actual same-color
positions, then

```math
\Delta + I_1+\sqrt{2 V I_2}\ge\sum_i d_i .
```

Indeed in Q replace the channel by the actual conditional law
of S given U, completed on absent inputs. This increases the
divergence by $`I_1`$. The mixed orientation term still averages
to zero. Given $`(A,U)`$ every same-color orientation was initially
independent fair, while the others were determined. Their
total divergence after $`(S,R)`$ from that fair law averages $`I_2`$
by the order. It pays the sum of the marginal divergences by
subadditivity. Each is at least half the square of the
difference of the two probabilities, by the second derivative
of binary divergence. Cauchy over positions and histories now
gives the square root. In particular $`V\le n`$ with the listed
weights and $`I_2\le I_1`$ by the chain rule. A small number
of fine distinctions need not cost a full hidden word.

## Choosing the labels adaptively

The same bounds add **in expectation** if an algorithm for
the likelihood chooses an unqueried position and its partition
before using that site. It may use past labels and independent
randomness, then use only the chosen label at that position.
It assigns every position once. Earlier answers can be
reused. First suppose the actual report identifies the final
partition word J. It need not identify the coins, order or
all the label values. This describes a classical simulation
of probabilities. The actual measurement still uses one
root per announced outcome.

Under Q condition on A and the simulation randomness.
At each assignment the unqueried sites are independent
uniform, so the new l has conditional mean one. Iteration
gives the first normalization without conditioning on the
final partition word in advance. At fixed A and transcript,
changing sites within their final cells preserves each
contributing path and hence its likelihood. Thus the g
normalization still holds. On the actual law, conditional
on A, each selected partition is independent of its site's
orientation before inspection. The two cancellations for
H follow as before. At a fixed row the chosen partition is
now known, as required by the quadratic test.

With J hidden, apply the proof to the joint simulated
likelihood of $`(S,J)`$ and keep Alice's actual reply kernel.
The additional credit on merging is exactly
$`I(X;J\mid E,S,R)\le H(J\mid E,S,R)`$. This is an entropy
calculation only. The physical readout of finer answers
can cost that credit.

[Two-position examples](../checks/chosen_labels.py)
use site numbers 1 through 5. First distinguish 1, 2 and
the triple 345. According to this label, choose 12, 13
or 14 as the smaller class on the second axis. Reporting
both labels can distinguish all five second sites across
settings. The membership patterns are 111, 100, 010, 001,
000. To see the hidden cost, take first pair uniformly
among 14, 24, 34 and second pair fixed at 15. Report just
the second label. It always identifies that survivor once
the pairs are fixed. At first loss 4 the three possible
first survivors are equiprobable. Otherwise the first loss
identifies the first survivor. With fixed cuts separating
the indicated edges the gain from merging equals
$`\tfrac12\ln3`$, the full conditional entropy of J.

The assignment rule matters. Choosing the singleton to be
the site itself after inspecting it would make a first
factor of 4 on that site and $`1/4`$ elsewhere average to
4 instead of one. Terminal constancy alone cannot prove
this adaptive extension.

### What completeness buys

For **fixed** observation partitions one may also take
any complete list of positive diagonal product outcomes t
with squared multipliers $`\alpha_t(a)\beta_t(x)`$ summing
to one at every input $`(a,x)`$, provided each $`\beta_t`$ uses
only the indicated labels and each retained outcome specifies
separating cuts. The same log ratio proof works with F=t.
The two $`\beta_t`$ terms cancel by identical marginals, the
$`\alpha_t`$ factor cancels pointwise, and the two normalizations
and orientation symmetries persist. A rejected leaf can
be split by a on Alice's side and assigned any valid cuts.
This places no ordinary implementation on an arbitrary
list. The [higher-yield list](triple.md#the-complete-list)
has no such common low-resolution observation.

A finite alternating tree of recorded diagonal operations
also qualifies with adaptive access under the preceding
assignment rule, if its path identifies J and ends with
the cuts. Each leaf likelihood is a product and the adaptive
normalization proof can condition on A and both parties'
independent decision randomness. Earlier Alice messages
may guide an assignment. A later refinement reading the
same site in a different partition needs a new justification.

A report based on classes of sizes 1, 2, 2 in arbitrary
ways is still outside the first three rows. The
[product theorem](products.md) answers a joint class of
such messages. The [triangle price](triangle.md) restricts
the preparation instead and permits even five distinct
sites in the report.
