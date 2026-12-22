# The value of waiting for a message

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md)

The two timing questions ask different laboratories to wait.
On a pair Alice benefits from hearing Bob's compulsory test
before choosing her cuts. Skipping that test altogether gives
a higher rate. The [strict gain on three successes](gain.md)
beats even the earlier strategy with no compulsory test.

In the second experiment Bob benefits from hearing Alice's
prescribed cuts before he acts. Here he is already allowed to
do nothing. The one-bit difference depends on scoring the
entire bank together.

## Should Alice wait for Bob?

Take two [five-site one-count flags](gain.md#what-is-a-crossing).
Bob must report a binary signal. The plus probability is $`3/4`$
if both survivors are site zero and $`1/4`$ otherwise. Use the
positive square roots of these probabilities and their complements.
Keep this likelihood fixed at each input, in the coordinates of
the announced preparation, even if Alice has already committed
to her cuts.

Alice announces one cut per axis separating the two endpoints
of each occupied pair. Compare committing to these cuts before
the signal with choosing after it. All joint distributions over
compatible cuts are allowed, including singletons against four.
Both arms can distill jointly after the exchange.

| Prior on the two pairs | Best early | Best late |
| --- | ---: | ---: |
| Fresh uniform | 2.55965151536 | 2.56196917470 |
| Optimized separately | 2.56703003586 | 2.56704419791 |

Each entry is within $`10^{-9}`$ ebits per pair of its optimum.
Optimizing the prior on only the early side would reverse the
comparison. Even the highest value falls short of the
$`\log_2 6=2.5849625\ldots`$ ebits available by omitting the
test and processing the two successes independently.

### A check on every word

Use $`A`$ for the word of occupied pairs, $`X`$ for the two
survivors and $`E`$ for the losses. For each signal $`s`$, cut
tuple $`r`$ and loss $`e`$ choose a strictly positive forecast
$`Q`$ on the product of the sides opposite $`e`$. With $`b`$
denoting Bob's probabilities put

```math
g(a,s,r)=\frac14\sum_{x\in a} b(s|x)
 \log_2 \frac{1}{Q(x|a\setminus x,s,r)} .
```

Cross entropy bounds the exact yield $`H(X|E,s,r)`$.
For each word compare the upper prices

```math
\max_r\sum_s g(a,s,r),\qquad
 \sum_s\max_r g(a,s,r).
```

The first pays for every early rule and the second for every
late rule. Average over the 100 words in the fresh case.
For an optimized prior use the largest word price, keeping
one prior for both signs.

The [program](../checks/reply.py) uses forecasts proportional
to the report likelihood times a positive integer indexed by
the sign, the sizes of the sides containing zero and the two
bits recording which pairs contain zero. It proposes weights
by exponentiating excess costs at representatives, then checks
all 100 words, all 64 compatible cut tuples per word, both
signs and all four orientations. Every one of the 11,250
normalizing sums is positive. The upper proof requires no
optimality assumption about symmetric strategies.

For the lower bounds the program specifies full integer
tables. The columns give the sizes 22, 23, 32, 33 of the
sides containing zero. Normalize each row, distributing its
entries equally over the eligible cuts of those sizes. Use
the row for the number of edges containing zero and transpose
the two mixed columns when only the first edge contains zero.
For an optimized prior use the four indicated type masses,
uniform within each type, with the same full permutation
completion as in [the triple](gain.md#how-alice-can-choose-without-knowing-the-future),
now on two axes. In that comparison always use size 33
except at a late minus report, where 22 gets the recorded
probability in trillionths. Each likelihood sums correctly
over its outcomes on every local label.

Both laboratories use joint filters. The minus effect has a
nonzero determinant on Bob's two-by-two array on sites 0 and 1.
At Alice the minus reply with named sides 012 on each axis has
a nonzero minor using edges 13 and 03 on each axis. The code
checks the terminal spectra against the conditional entropy at
her reply, using the actual nonuniform histograms.

A simpler control on the fresh input starts with the six
crossing two-site choices equally likely on each axis. It
earns 2.559491302876 ebits. Whenever both pairs contain zero,
make the side containing zero large with probability $`11/20`$
after plus and $`9/20`$ after minus, independently on each axis
given that condition. Keep the rest unchanged. This already
earns 2.560239994227 ebits and beats the optimized early rule
on this input.

Try a prior change invisible even in the full survivor law.
Give edges 01 and 23 sign $`+1`$, edges 12 and 03 sign $`-1`$
and other edges zero. Weight each word by one plus half the
product of signs, then normalize and complete. The vertex
sums vanish. All 25 survivor probabilities remain $`1/25`$.
The same two rules now fall to 2.531043659827 and
2.531776771478 ebits. Survivor marginals alone can hide a
material change in yield.

### Growth

For a product of these fixed report channels on separate pairs,
a jointly chosen prior and a joint reply cannot improve the
optimized per-pair bounds. Given a pair's word and its own
sign, the other words and signs give no further information
about its orientation. The marginal reply is a legal local
kernel. A jointly committed early rule stays independent of
the local sign given the word. Subadditivity and dropping
conditioning bound the full conditional entropy by the sum
of the corresponding per-pair quantities. With no preparation
filter use the fresh row. Concatenation gives the matching
lower comparisons.

## Should Bob wait for Alice?

This time fix Alice's operation. On $`n`$ fresh flags she chooses
the six crossing two-site parts independently and uniformly,
given her pairs. Let $`C`$ be her cuts. Bob gets one joint
diagonal instrument, with all outcomes $`M`$ public. Compare
acting before he hears $`C`$ with acting afterward. Alice may
then filter arbitrarily. Score the positive part of reverse
coherent information **once on the whole bank** per public
outcome. Set $`h=\frac12\log_2 6`$.

In the late case Bob's side readout attains $`nh`$, the full
conditional entropy ceiling. In the early case the optimum
divided by $`n`$ tends to $`h-1`$. Here are both the argument
and a reason to be careful about interpreting it.

Refine to single Kraus paths, retaining local purifications.
On any terminal Alice outcome the signed score is at most
$`H(X|E)-H(X|A)`$ on that path. Indeed average independent site
signs on Bob and the loss in the proof. They dephase distinct
occupied words while leaving each orientation superposition
intact. Conditional entropy $`S(B|E)`$ can only increase under
this average of local unitaries. The resulting joint entropy
is $`H(A)`$ and the loss entropy is $`H(E)`$. Two labels determine
the third. This proves the stated bound even for nonorthogonal
final Alice columns. Refinement for this upper bound uses
convexity of the clipped negative conditional entropy.

Let $`W`$ be the event of positive credit, and $`d_i`$ the size
of the side containing $`X_i`$. Put $`D=\sum_i\log_2(d_i/2)`$.
The event depends stochastically on $`A,C,M`$ and gives no
further information on the orientation given these variables.
At fixed $`C,M`$ pool the positive Alice branches. Dropping
the extra conditioning can only increase the first entropy.
Given the survivors and disclosed variables, independently
draw a new partner uniformly among the other $`d_i-1`$ sites
on the survivor side. Call the resulting unordered pairs $`T`$.
Revealing them in the proof at fixed loss, cuts and report
costs at most the conditional mean of $`D`$ even on selected
paths. Indeed each axis permits at most $`\binom{d_i}{2}`$
pairs and contributes noise entropy $`\log_2(d_i-1)`$.

For either pair string $`Z=A,T`$, put
$`i(Z)=-\log_2 P(X|Z,M)`$ at the actual sample, using the law
before selection. Bound the residual entropy after revealing
$`T`$ by cross entropy against this unselected posterior.
The subtracted orientation term is exactly the selected
mean of $`i(A)`$. Thus the mean score is at most

```math
𝔼[\mathbf 1_W(D+i(T)-i(A))] .
```

Given $`X,M`$, both pair strings have the same product law of
uniform partner choices. For $`T`$ this follows by permutation
symmetry of the original losses and cuts given $`X`$. The two
draws need not be independent. By Bayes, $`i(T)-i(A)`$ is
the difference of $`\log_2 P(Z|M)`$ evaluated on these two draws.

The expected conditional variance of that log probability
given $`X,M`$ is at most $`nb`$ with $`b=40/(e\ln 2)^2`$, where
$`e`$ is Euler's number. For the conditional product law,
variance is at most the sum of the variances on each coordinate
holding the others fixed. To see this, reveal the coordinates
in order, sum the orthogonal increment variances and use Jensen
over the unrevealed variables. On coordinate $`i`$ center instead
at $`\log_2 P(Z_{\ne i}|M)`$. After averaging, the mean square
is bounded by the second moment of surprise on ten symbols,
using $`p\log_2^2 p\le4/(e\ln 2)^2`$ per symbol. The difference
therefore has mean zero and second moment at most $`4nb`$.
Cauchy–Schwarz with the centered indicator bounds its selected
contribution by $`\sqrt{nb}`$. Since $`D`$ is nonnegative with
mean $`n(h-1)`$, this proves the upper limit. The identity
instrument attains $`n(h-1)`$ before any clipping by using the
six uniform edges and the two fair orientations on each cut.

**Changing the score changes the answer.** Bob could instead
announce a pair containing his survivor at each position, using
its projector with amplitude $`1/2`$ for each of the ten pairs.
Each site belongs to four pairs. If Bob's pair is on one side
of Alice's cut, the parties have a rank-two entangled factor.
Averaging $`1/4`$ and $`2/4`$ gives this event probability $`3/8`$.
Scoring successful positions separately therefore gives at
least 0.375 per success, already above $`h-1`$. The one-bit
timing difference is a statement about the specified score
and order. It gives no bound on unrestricted distillation.
