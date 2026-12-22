# What Alice gains by waiting

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

Compare the two timings on the **same input**, keeping Bob's
actual measurement compulsory. Then allow changes of preparation
and compare with omission. The [original amplitudes](counted.md)
give three saved flags with eight equiprobable orientations on
each of 1,000 pair words before the sign. Write $`s=\pm1`$.
For likelihood $`(1+s g(x))/2`$ and reply probabilities
$`q_s(r\mid a)`$ the joint mass is

```math
\frac{p(a)}{16}(1+s g(x))q_s(r\mid a).
```

One positive square root is used for each announced outcome.
Both signs share p. In the early comparison both use the same
reply kernel as well. At fixed loss and transcript the positive
weights, normalized within that row, are the Schmidt probabilities.
Use true probabilities of all labels. The log rank on its own
would overstate a nonuniform row.

## Sharp contrast

On each of three axes use the three lists
$`(1,-1,0,0,0)`$, $`(1,1,-1,-1,0)`$ and $`(1,1,-1,0,-1)`$.
Form the products $`W,U,V`$ over axes. Take
$`g=(W+U+V)/3`$. All five likelihood rows on each axis are
different, and some sign probabilities vanish. The
[physical construction and prices](three-marks.md)
check every separating cut, including those outside the
numerical support. These are bits per triple, rounded here.

| Preparation | Compulsory early | Compulsory late | Omit |
| --- | ---: | ---: | ---: |
| Independent one percent | 3.77691081772 | 3.78112844220 | 3.87744375108 |
| Free joint law | 3.83064024650 | 3.83064024650 | 3.87744375108 |

On the first law waiting gains between .0042176244852 and
.0042176244854 bits. Using the opposite sign's reply yields
only 3.76693474812… bits. The [earlier two products](combined.md)
gave 3.65854062325… late here. With the prior free, equality
of the two optimal compulsory timings in the second row is
exact. The only maximizing preparation has 216 positive
crossing words and forces $`01\mid234`$ on all three axes.
The high and low endpoint words are independent of one
another. The high word is uniform within each parity class
and has odd probability p determined by
$`27(1-p)^{21}=4p^{20}(3-p)`$, between .5036 and .5037.
Thus its correlation disappears from every two-position
marginal. The proof prices unused cuts at the actual
unknown optimizer by first controlling its distance from
a rational interior trial.

The [binary-label calculation](sixteen.md)
needs exactly **16 settings** for an input-independent
mixture of deterministic binary labelings on each axis
and stochastic sign tables on the three bits. This concerns
simulating probabilities. The physical operation keeps
the single coarse sign. At one percent, even redesigning
the replies after disclosing such a setting gives at most
3.57411069 bits. Reading which of the three products was
used with a fair tie at zero gives at most 3.71766682.
Revealing their sum or all three values before the reply
caps the yield at 3.51471110 or 2.86956843, respectively.
Reading a refinement and erasing it classically does not
implement the same square root.

## A weak measurement that uses all five labels

Take the second fitted pair of the [weak construction](marked-gain.md).
On each axis the marks are $`f=(1,-1,0,0,0)`$ and
$`u=(0,0,1,2,-3)`$. Use

```math
g(x)=\tau\prod_i f(x_i)+
      \xi\sum_i u(x_i)\prod_{j\ne i} f(x_j),
```

where $`10^{29}\tau=4547580510346296454907596`$ and
$`10^{29}\xi=759170852437784893`$.

At the **one-percent input**, the best early rule loses
$`6.61762485456080190341\ldots\cdot10^{-11}`$ **nats per
triple** to omission. The best late rule loses
$`5.43549393987739788529\ldots\cdot10^{-11}`$.
Waiting gains $`1.18213091468340401811\ldots\cdot10^{-11}`$
nats. Both optima here are over all replies at the fixed
input and actual first likelihood. The inverse fitted
under full support gives [108 negative masses](weak-timing.md#finding-a-feasible-support)
per late sign. The repair prices the omitted actions while
normalizing every column of the remaining solution. The
[optimizer proof](weak-timing.md)
certifies the support and uniqueness after duplicate cut
labels merge. Early uses all 1,000 balanced tuples. Late
uses 892 at each sign. It omits exactly those with a
single mark on each small side and the product of these
mark signs equal to the observed sign. Each retained tuple
uses all 216 compatible words. Singleton tuples are
strictly excluded. Thus applying a local positive-mass
expansion at this actual strength would be unsafe.

With **changed preparation** the same five-name measurement
and [specified replies](marked-gain.md#exact-construction)
beat the absolute omission ceiling. The following gains
are in $`10^{-14}`$ **bits** per triple over
$`3\log_2(6)/2`$. The ceiling also holds for **any**
compulsory early strategy with any prior.

| Experiment | Gain in those units |
| --- | ---: |
| [Earlier two marks](gain.md) | 4.780981688886 |
| [Five names](merged-labels.md) | 4.780987040172 |
| [Retuned two marks](weak-lines.md) | 4.780988289951 |
| [Latin square](latin.md) at $`1/80000`$ | .926670732143 |

These are feasible lower witnesses. The ranking uses
integer log enclosures, with no subtraction of rounded
yields. At the five-name rule's fixed reply, even **one**
pair of tied names on any axis costs over
$`5.13\cdot10^{-25}`$ bits after arbitrary binary retuning.
For a decomposition into a coin and seven marked products,
[disclosing the component](marked-pairs.md)
removes the gain. Yet with Alice's preparation and rule
free, at either of two specified main coefficients $`\tau`$
and every $`|\xi|\le.001`$, the
[simultaneous bound](weak-lines.md)
in nats is

```math
Y\le Y_*(\tau)+3\cdot10^{-46}-.1755029\,\xi^2 .
```

Here $`Y_*`$ is the attainable two-mark reference at zero.
Thus optimizing the preparation and the reply reverses
the comparison at the two fitted nonzero perturbations.

Any maximizer on either line must have
$`|\xi|< 4.14\cdot10^{-23}`$. Exact optimality at zero
and optimality among other directions remain open.
The [mass constraint](auxiliary-mass.md) explains
why minimizing the first required auxiliary mass and
maximizing the [quadratic gain](weak-length.md) favor different
directions.

## Actual histories and the affine comparison

The [history check](../checks/cost_triples.py) uses the pinned rational
sharp policies. Give the fine observer the pair word,
sign and earlier survivors. For the coarse observer use
both reports, the later pairs and earlier loss sides.
Weight every outcome and average the coordinates in each
of the six orders. The following figures are truncated.

| Sharp late history | One percent | Free trial |
| --- | ---: | ---: |
| Fine probability zero on one side | .007600 | .014923 |
| Fine minority below .16 | .011644 | .022882 |
| Coarse probability zero on one side | 0 | 0 |
| Coarse minority below .38 | .121127 | .289611 |
| $`H(X\mid A,S)`$ in bits | 2.865505 | 2.828886 |
| $`3\log_2(5/2)-Y`$ in bits | .184655 | .135144 |

The four terms of the deficit are listed and checked
[on the original probabilities](three-marks.md#actual-costs).
Only the one-percent trial starts within the available
deficit after the first information payment. The fine
and coarse floors and the [small remaining uncertainty
test](sharp.md) leave both trials undecided.
For the weak five-name test and the retuned product,
the likelihood multiplier lies between $`1-.000046`$
and $`1+.000046`$. Reversal therefore keeps both posterior
probabilities within .000023 of a half at the fine
observation. The coarse observation averages these
probabilities after labeling by the actual cut side,
so neither tail occurs. The same comparison works
for the finite Latin witness. In particular the
[earlier posterior bound](bias.md) already excludes
a leading win at these small strengths.

For the [affine estimate](syndromes.md#how-much-mismatch-is-allowed)
try the full H-versus-L word as the hypothetical syndrome.
Its mean rank on the sharp one-percent experiment is
2.34. The divergence K from uniform orientations within
the fibers is .0092377735… bits. The residual syndrome
entropy at the actual loss and record is .8695136821…
bits early and .8665930707… late. The sharp free trial
has rank three and both costs zero.

Even optimizing the fixed binary colors and sign-dependent
matrices cannot make that estimate settle the one-percent
sharp example. Given the pairs, disclose **all** colors
in the divergence calculation. The remaining conditional
divergence from the original fair-on-fiber reference gives

```math
\begin{gathered}
 K\ge I(X;S\mid A,\text{colors})
 \\
 \ge \frac1{18}𝔼\mathop{\mathrm{Var}}\nolimits (W+U+V\mid A,\text{colors})
 \end{gathered}
```

in nats. Use the curvature of binary entropy and the
factor $`1/6`$ in the positive sign probability. The program
computes the second moments of each pair of marks before
and after this disclosure. Independence gives their
products over axes. Over all $`15^3`$ choices of nonconstant
binary colors the right side is at least
$`1006651/192000000`$ nats. Constant colors only coarsen
the observation. At least .22 of each marginal lies on
same-color pairs, so there are at least .66 nonpivots
in expectation. Even the correction with $`\ln 3`$ exceeds
$`3(5\ln 3/6-\ln6/2)`$. For the weak witnesses
take the empty syndrome. Its residual is zero and
$`K=I(X;S\mid A)`$ is at most $`(.000046)^2/[2(1-(.000046)^2)]`$
by comparison with a fair sign. The correction is below
.000088 nats. It need not see the gain over omission.

## Costs and repetition

The [direct program](../checks/cost_triples.py) counts sharp ranks from
4 to 27, retaining every positive cell. The full late
one-percent law has 1,193,988 cells on 87,625 labels.
Early has 1,264,108 on 92,750. The rational free trial
has 3,348 on 250. Every positive conditional Schmidt
probability exceeds $`2^{-8}`$. On the weak full balanced
tuples the four ranks are 8, 12, 18, 27. For the fitted
witnesses all positive conditional probabilities exceed
$`1/32`$. This also holds for the fixed-input weak
construction since the relative masses are within
.001 of one inside each table before the tiny column
repair and the likelihood factor. The implemented record
can use 21 preparation bits, one sign, twelve cut bits,
three side bits and seven loss bits per triple, besides
counts and concentration. The split also has a part
and projection outcome. The filters are complete on
each laboratory's entire basis. Known diagonal phases
can be undone. No free measurement of the other system,
hidden common seed or pre-existing entanglement is used.

For 300,000 collected sharp triples the target
1,100,000 Bell pairs gives trace norm error at most
$`4e^{-112}`$ plus twice the collection failure probability
on both timings at one percent and the rational free
trial. Indeed the surprise lies in $`[0,8]`$ bits with
mean above 3.776. For the record and the five-name
gain, $`10^{44}`$ collected triples allow target
$`\lfloor10^{44}(3\log_2(6)/2+4.780983\cdot10^{-14})\rfloor`$
with corresponding term $`4e^{-800}`$. These are sufficient
counts under exact operations. The calculation bounds
by Hoeffding the expected mass of probabilities above
$`2^{-k-1}`$ for target k bits. Abort if more than half the
mass is excluded, otherwise project that part out. The
failure probability is at most twice the excluded mass.
After success every normalized probability is at most
$`2^{-k}`$, which suffices by majorization.

For each fixed v and group size, back off the flag
frequencies and grow the number of parent blocks before
taking off the slack. Less than one group of unused
flags per category is harmless. For a repeated sign
measurement keep the **entire vector** of actual results.
The conditional score is bounded by the sum of the
marginal scores by subadditivity. Given one triple's
pairs and sign, the other signs and joint replies cannot
identify its orientations any further. The marginal
reply is therefore legal even with an arbitrary joint
prior. A single hidden garbling can change this argument.

For y bits per flag the rates are
$`[2v(1-v)y+v^2\log_2(10)]/5`$ and
$`3v(1-v)^2[\log_2(3)/3+2y/3]/8`$. Vacuum earns zero.
The direct two-count rank ten matters at finite v.
At $`v=1/2`$ the sharp one-percent late trial exceeds
three rails after it is included. The upper bounds on
the **leading** slopes are different.

| Trial | Direct | Split |
| --- | ---: | ---: |
| Sharp early at one percent | .50358811 | .51286289 |
| Sharp late at one percent | .50415046 | .51321435 |
| Sharp with free input | .51075204 | .51734034 |
| Listed weak gains | .51699251 | .52124063 |

For the upper comparison at growing length, the
[conditional-pure-state argument](counted.md#what-repetition-costs)
keeps the whole output. Dephase each pure component in
its Schmidt basis as a separable comparison. With the
pure labels available to both labs this costs Y nats.
Data processing and the maximally entangled target
test give $`\sum_j p_j[f_j\ln K_j-h(f_j)]\le Y`$ for
public outcomes, overlaps and ranks. Count rank one
on abort. Require vanishing mean infidelity and
$`\sum p_j(1-f_j)\ln K_j=o(n)`$, automatic at uniformly
linear log rank. A rare failed branch with unbounded
claimed rank cannot be used to increase the reported
rate. First take the coding limit, then the survival
limit. Neither permission to use a different measurement
order nor a uniform laboratory precision claim follows.
