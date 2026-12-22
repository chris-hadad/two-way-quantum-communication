# What the whole conversation earns

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

One flag is a block with one survivor out of two excitations on
five sites. For any prior and any number of flags, a
[restriction on the strength of the first report](bias.md)
and a [bound for exact parity reports](syndromes.md)
rule out improving the **leading three-rail coefficient** in
two channel constructions. Neither settles the best possible
exchange. This chapter defines exactly which operations and
which rate the comparisons use.

[Further results](experiment.md) use the same experiment.
They extend the tests to arbitrary reporting on binary
site labels and additional sharply biased measurements.

## From physical amplitudes to probabilities

At survival v each qubit has Kraus operators
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice keeps orthogonal labels in the equal coherent sum of
two excitations among five sites. Bob counts survivors.
The probabilities for zero, one and two are $`(1-v)^2`$,
$`2v(1-v)`$ and $`v^2`$. The vacuum earns zero. Two survivors
give a maximally entangled pair of rank ten. Each one-count
history has amplitude $`\sqrt{v(1-v)/10}`$ before normalization.
The normalized purification at that count is

```math
20^{-1/2}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Pool n flags in public order. Alice can prepare any law p of
the pair word A on an actual public outcome. For every tuple
g of site permutations use the positive diagonal root with
squared entries $`10^n p(g^{-1}a)/120^n`$. Exactly 12 permutations
per site send a given pair to a given target pair. This verifies
all columns and all outcomes have equal probability. Relabel
the local systems, merely changing the summation index on E.
The resulting amplitudes on histories $`x_i\in a_i`$ are
$`\sqrt{p(a)/2^n}`$ with $`e_i`$ the other endpoint. Thus the
orientations are independent fair choices **given A**.

Bob uses any finite joint message S with kernel b from X.
Alice answers with a joint record R from A, S, specifying a
bipartition of the five sites on each axis separating the
occupied endpoints. Denote her kernel by q. Each actual
outcome has one positive diagonal square root, with known
local phases reversible. A finer physical readout followed
by forgetting its result can destroy coherence. No flags
for hypothetical random choices are supplied. The joint mass
at an allowed history is

```math
2^{-n} p(a)b(s\mid x)q(r\mid a,s).
```

Use the appropriate prefix of these weights and normalize
to obtain each posterior. Complete both kernels also at
unreachable inputs. The squared products sum to the identity
on all $`50^n`$ pairs of lab labels, including impossible
inputs. Every effect is diagonal. A zero-credit rejection
can be given any valid crossing continuation for an upper
bound, retaining or then merging the rejection tag.

Now Bob announces the side word of X. It is determined already
by E and R so no pure component at a fixed E is disturbed.
Given the sides and R, Alice can identify the opposite endpoints
in A and announce them without reading X. Each x then labels
a different basis state at both labs. Conditional on $`e,s,r`$
the Schmidt probabilities are exactly the row probabilities of
X. The rank is the number of positive entries. Concentration
on repetitions gives the mean

```math
Y=H(X\mid E,S,R).
```

Giving the labels of this pure ensemble also yields the matching
converse, including joint distillation after the reply. There
is no measurement of the environment. A nonseparating reply
or an operation mixing the sites before the cuts is outside
the claim.

## One budget

Use bits here. Draw W from the law of X given the **actual**
$`E,S,R`$, independently of the first draw given those three.
Put $`F=(S,R)`$ and let D denote the loss side string. The
[conditional-draw identity](resampling.md) gives

```math
\begin{aligned}
\Delta&=n\log_2(5/2)-Y \\
&=D(P_{A,W}\Vert p\otimes U) \\
&\quad+I(A;S\mid W)+I(W;R\mid A,S) \\
&=n\log_2 5-H(X) \\
&\quad+I(A;S)+I(W;A,R\mid S),
\end{aligned}
```

where U is uniform on all survivor words. Indeed W has the
same joint law with S as X. Since A, F, W determine E by the
opposite side, $`H(W\mid A,F)=H(X\mid A,S)+Y`$.
This gives the last line using Bob's kernel and the fair
initial orientations. Expanding the same price as in the
[posterior test](bias.md#where-the-order-enters) gives

```math
\begin{aligned}
I(W;A,R\mid S)&=I(X;R\mid S) \\
&\quad+I(A;D\mid F) \\
&\quad+I(X;E\mid F,D).
\end{aligned}
```

These are two evaluations of one cost. In particular do
not add the two results. The price for Bob's report given
the losses, $`I(X;S\mid E)`$, is yet another comparison,
the drop in $`H(X\mid E)`$ at that first report.
Classical bits of communication themselves are free.

Here are the three terms in the second-draw calculation,
in order, in bits **per triple**. The first residual can
be positive even at uniform single-site marginals.

| Decision | Divergence | Residuals in order |
| --- | ---: | ---: |
| [Majority](majority.md) | 1.52512744 | 0, 0.14817559 |
| Also disclose equality | 1.91639242 | 0, 0.09024395 |
| Disclose all three types | 2.11202491 | 0, 0.06127812 |
| [Missing edge](missing.md), stated thousandths | 0.06148374 | 0.02577017, 0.13797202 |

For comparison, the five charges in the other evaluation
are as follows, in the same units.

| Charge | Majority | Missing edge |
| --- | ---: | ---: |
| Survivor divergence | 0.50337803 | 0 |
| Pairs and first report | 0 | 0.01736066 |
| Survivors and reply | 0.66992500 | 0.07030862 |
| Pairs and sides | 0.5 | 0.12835541 |
| Remaining endpoint information | 0 | 0.00920123 |

[Direct enumeration](../checks/ordered_tables.py) forms the joint law of
A, W, S and checks both totals before display rounding.
The second-draw sum alone would miss the cost of the
actual choice of cuts if its last term were dropped.

## Two rates per channel use

Write y for ebits **per flag**, dividing Y by n in bits.
The direct construction and the split of an eight-site
block respectively give

```math
\begin{aligned}
 R_5(v)&=[2v(1-v)y+v^2\log_2 10]/5,\\
 R_8(v)&=\frac{3v(1-v)^2}{8}
     \left(\frac{\log_2 3}{3}+\frac{2y}{3}\right).
 \end{aligned}
```

For the latter start with three excitations on eight sites,
with equal coherent labels. At one count Alice announces
a three-site part holding exactly one excitation. For
each input there are $`3\binom52=30`$ choices, each with
squared entry $`1/30`$. Bob projects onto the part or its
complement. In the first case the other occupations factor
out and leave a maximally entangled qutrit. In the second
the unused excitation factors out and we get the original
five-site flag. Their probabilities are $`1/3,2/3`$.
Credit the qutrits separately and discard other counts
in the split scheme. There are no spare qutrits for
implementing the report.

Both slopes exceed [three rails](https://arxiv.org/html/2410.22295v2#S2.SS2)
only for $`y>5\log_2(3)/6`$. The reference coefficient is
$`\log_2(3)/3=0.52832083357\ldots`$.
The first table gives upper bounds rounded outward.

| Restriction | Direct | Split |
| --- | ---: | ---: |
| 0.16 posterior floor | 0.528319 | 0.528320 |
| 4/21 posterior floor | 0.528236 | 0.528268 |
| Exact binary parity reports | 0.516993 | 0.521241 |
| [One Boolean rule](predicates.md) on one fixed binary site label per survivor, product reports on disjoint triples or quadruples | 0.528000 | 0.528121 |

In the two new experiments the achieved coefficients, rounded
to nine decimal places, are as follows.

| Decision | Direct | Split |
| --- | ---: | ---: |
| Early, on the three-role input | 0.238997500 | 0.347493750 |
| Majority, respond | 0.305664167 | 0.389160417 |
| Equality, respond | 0.261219722 | 0.361382639 |
| Missing edge, omit | 0.516992500 | 0.521240625 |
| Missing edge, compulsory early optimum | 0.495783418 | 0.507984949 |
| Missing edge, respond in thousandths | 0.498741115 | 0.509833509 |

The [tuned triple](gain.md) still gains about
$`1.59\cdot10^{-14}`$ ebits per flag over the independent
$`\log_2(6)/2`$ rate. Neither new experiment improves it.
The comparison is a slope test. At $`v=0.09`$ the direct
scheme with y equal to the independent rate earns about
0.04772321 ebits per use, more than 0.04754888 for three
rails, because the rank-ten term survives. Use the actual
count probabilities at the two endpoints.

## Producing a reliable target

Use complete groups at fixed $`0< v< 1`$ before taking either
slope. Discard fewer than one group of leftovers. For each
count category use a strict frequency backoff. Falling short
by a fraction $`\epsilon`$ in N independent channel blocks
has probability at most $`\exp(-2N\epsilon^2)`$ per category.
For the finite protocols sort by the public labels and
use the [concentration argument](rates.md#full-bank-accounting)
on repeated pure states. Then remove slack and vary the
finite group size before sending v to zero.

For example take 100,000 triples **after collection**. For
the majority all Schmidt probabilities are at least 1/12.
For the noisy modular rule in thousandths the minimum is
$`125/29589>1/256`$. Sample Schmidt indices in the proof.
The surprises in bits lie in $`[0,4]`$ and $`[0,8]`$
respectively. For targets of 224,000 and 354,000 Bell
pairs, the [arithmetic check](../checks/conditional_rates.py) bounds
the expected mass of coefficients larger than $`2^{-k-1}`$
by $`e^{-34}`$ and $`e^{-120}`$ respectively, where k is the
target. Apply the bounded-sum inequality to the independent
surprises including the random pure labels. Abort if the
excluded mass exceeds a half, otherwise project away that
mass and abort on its branch. Total abort probability is
at most twice the expected mass. Renormalized coefficients
on success are at most $`2^{-k}`$, sufficient for exact
conversion by [majorization](https://arxiv.org/abs/quant-ph/9811053).
A product fallback gives trace-norm error at most four
times the respective exponential bound in addition to twice
the collection failure probability. The sizes are sufficient,
with no claim of feasible laboratory precision.

For the converse use the [variable-rank target test](transpose.md#what-the-error-bound-counts).
At every pure label the dephased Schmidt state is separable
with relative entropy cost equal to that label's entropy.
The flagged mixture gives a comparator of mean cost Y.
For output probabilities $`p_j`$, ranks $`K_j`$ and actual
target overlaps $`f_j`$, the test gives

```math
\sum_j p_j[f_j\log_2 K_j-h_2(f_j)]\le Y .
```

Use rank one for aborts. Mean error tending to zero suffices
for log ranks uniformly linear in the bank size. Otherwise
control the mean of $`(1-f_j)\log_2 K_j`$ explicitly.
All bounds here are applied to the whole bank at its
actual length.

For both three-flag experiments ten bits suffice to report
the preparation, one or two bits the stated coarse report,
twelve bits the three cuts, three the sides and seven the
loss word, before concentration. Reading all three types
takes three bits. These are sufficient storage counts for
the separate classical fields. Include the count records
and, in the split, the part and projection outcomes.
No initial shared entanglement, secret, borrowed qubit,
extra quantum channel or loss access is supplied.
