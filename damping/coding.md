# What survives after Alice answers?

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

This chapter starts with a prescribed fine word that Alice must
recover. If reproducing the empirical frequencies of the decisions
is enough, a [different coding calculation](report-cost.md)
controls both the first alphabet and the likelihoods.

Bob has a noisy hint about the survivor. Alice has the occupied
pair, so sending part of the hint can suffice for her to recover
all of it. If the missing part remains uncertain even with the
losses and public transcript, it can preserve real entanglement.
**The exact saving is a classical equivocation rate.** There is a
second price for how Alice uses the hint. We derive both and
give a test where the saving is strictly positive.

Use bits throughout. The losses below are mathematical labels
of a pure decomposition. Neither laboratory gets those labels.

## Input, order and score

The channel on each qubit has Kraus operators
$`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice keeps orthonormal labels in the coherent equal sum of the
ten ways to excite two of five sites. Bob measures only the
total that survive. The probabilities of 0, 1 and 2 are
$`(1-v)^2,2v(1-v),v^2`$. The vacuum earns nothing and two survivors
give a maximally entangled state of rank ten. Each one-count
history before normalization has amplitude $`\sqrt{v(1-v)/10}`$.
Conditional on that count the joint state is

```math
\frac1{\sqrt{20}}\sum_{x\ne e}
     |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Pool successes in public arrival order at fixed $`0< v<1`$.
Write A, X and E for the words of pairs, survivors and opposite
endpoints on k successes.

On any actual public preparation the initial law is $`p(a)/2^k`$
on the orientations of each a. We can obtain any p by taking
independent site permutations in all k positions as the
outcome g of one positive diagonal instrument. Give it
likelihood $`10^k p(g^{-1}a)/120^k`$ on the original a. Each
pair maps to each target 12 times per axis, so the operators
are complete and all outcomes equiprobable. Use the announced
coordinates, reindexing E in the proof only. There is no
postselection on a good prior.

For an actual Bob message S with kernel b and Alice cut word R
with kernel q, each posterior is given by the relevant prefix
of the following weights, normalized on its support.

```math
\begin{aligned}
&2^{-k}p(a)b(s|x)q(r|a,s),\\
&x_i\in a_i,\quad e_i=a_i\setminus\{x_i\}.
\end{aligned}
```

Identify a singleton with its element. Each cut straddles the
two endpoints. Use positive square roots of the actual conditional
probabilities on the local labels. Kernels sum to one on every
column, even on null arguments, with any valid crossing choice
for unused entries. Thus each local identity, and the joint
identity on all $`50^k`$ label pairs, holds also on impossible
inputs. Off-diagonal entries of the effects vanish. Known
diagonal phases are locally reversible. No relative phase
correction is required by these constructions.

Bob announces the side string T of X. It is determined already
by R and E in every pure component. Alice now computes the
opposite endpoints from A, R, T and can read and share them
without distinguishing terms within a component. At fixed
E, S, R the distinct x label orthogonal states at both labs.
The Schmidt weights are the conditional probabilities. Rank
is the number of positive x in that row. The exact yield on
repetitions is therefore

```math
Y=H(X|E, S, R). \quad\text{(1)}
```

A declared failure earns zero. Assigning it a legal cut and
forgetting a failure tag can only help for an upper estimate.
After the side readout the signed reverse hashing rate also
equals (1) in the mean, since A labels both X and E there.
Ambiguous replies without the crossing property need a separate
analysis. See [the physical comparison](rates.md) for the
resource and error limits and the distinction from general
distillation.

## The theorem for decoded hints

Fix a finite stochastic auxiliary $`U`$ from X and a stochastic
reply R from A, U on a k-flag group. Set $`Z=(E, R)`$, including
the entire prescribed public reply. Use N independent groups
and any stochastic code from the fine word $`U^N`$ to S. Alice
must recover the whole fine word from $`A^N, S`$ with probability
of error tending to zero. Use the prescribed local kernel
at the estimates with independent coins, always crossing even
on failure. For these rules the **optimal limiting yield per
group** is

```math
\begin{aligned}
&H(X|Z,U)+\max_{V-U-(A,X,E,R)}\\
&\qquad[I(U;A|V)-I(U;Z|V)].
\end{aligned} \quad\text{(2)}
```

Here V is another classical channel from U. The first term
is the yield if U is announced. The maximum is nonnegative
by $`V=U`$. At fixed V the entire expression equals

```math
H(X|E, R, V)-I(U;X, R|A, V). \quad\text{(3)}
```

Indeed expand the difference as $`H(U|Z, V)-H(U|A, V)`$ and
use the equivalence of $`(X, E)`$ and $`(A, X)`$. The subtracted term
in (3) includes $`I(U;R|A, X, V)`$, which a charge for orientation
alone can miss. The [integer bound](levels.md) applies after
conversion of units. In particular **no choice** at k = 1 beats
independent crossing. At k = 2 even optimal coding cannot beat
three rails to first order. At k = 3 this upper test no longer
suffices.

The extremum in (2) is the upper concave envelope at the law
of U of $`I(U;A)-I(U;Z)`$ as its prior varies with the conditional
channels held fixed. A public splitting gives a mixture of priors,
and Bayes' rule realizes every such mixture on the support.
Compactness gives attainment with at most $`|\mathop{\mathrm{supp}}\nolimits U|`$
points. Indeed a linear dependence of the priors lets one change
weights without changing their mean, in the direction that does
not decrease the objective, until one weight vanishes. Start
from a finite convex representation in the compact hull of
the graph. Thus disclosure loses strictly precisely when the
difference is positive at **some** prior on the support. A small
multiple of it fits inside the actual prior, with point masses
for the remainder.

The equivocation expression has a direct antecedent in
[secure source coding with side information, Corollary 1](https://arxiv.org/pdf/1009.3891#page=5).
In that notation the source here is U, the decoder has A,
and the comparison observer has the pair Z. The reply enters
that pair, although it is sent **after** Bob. This needs the
following physical argument.

### The summed instrument

For each public code output s, Bob's diagonal amplitude at
$`x^N`$ is

```math
\sqrt{\sum_{u^N} P(u^N|x^N)P(s|u^N)} .
```

It sums to one **in squared moduli**. A reversible computation
of the amplitude and uncomputation of private work registers
suffice. Alice similarly uses the actual summed kernel given
$`a^N,s`$, including her decoding rule and any local coins.
In particular she need not measure a pair or a decoded symbol.
A measurement that retains the fine result and then drops it
can remove off-diagonal terms. Giving a classical fine record
to both parties upper bounds simply discarding that record.

In the analysis one can couple the squared probabilities to
the law using the true hidden word, by using the same reply
coins on correct decoding. With error probability e, the change
in (1) is at most $`h_2(e)+eNk\log_2 5`$. Condition on the error
indicator, use the common success distribution, and allow the
entire survivor alphabet on error. The cost of conditioning
lies between zero and the binary entropy on either law.
This is an entropy comparison, with no assertion of universal
quantum channel simulation.

### Upper bound and code

In the ideal law the chain rule gives

```math
\begin{aligned}
H(X^N|Z^N,S)
 &= N H(X|Z,U)\\
 &\quad+H(U^N|Z^N,S)\\
 &\quad-H(U^N|X^N,Z^N,S).
\end{aligned}
```

Both the last term and $`H(U^N|A^N, S)`$ are between zero and
$`h_2(e)+eN\log_2|𝒰|`$ by the decoder-error indicator.
The first is no larger than the second, since X and E give A.
Replace the last term by the second at this cost. Replacing
the side observations $`Z_i`$ by $`A_i`$ in succession telescopes
the remaining difference to

```math
\begin{aligned}
&\sum_i[I(U_i;A_i|V_i)-I(U_i;Z_i|V_i)],\\
&V_i=(S,A_{< i},Z_{>i}).
\end{aligned}
```

The other letters and the report are independent of the current
source and reply given its U. Each summand thus satisfies the
constraint in (2). This covers even deliberately irregular bins.

Conversely generate V independently per U in the likelihood.
Report the V word and a bin of the fine word, with
$`\lceil 2^{N(H(U|A, V)+2\delta)}\rceil`$ possible bins. Given
the pairs and V, keep candidate words with conditional surprise
at most $`N(H(U|A, V)+\delta)`$. There are at most two raised to
that threshold. Under independent uniform bin assignments the
expected collision probability for the true word is at most
$`2^{-N\delta}`$. The chance of exceeding the threshold tends to
zero by bounded independent concentration on positive support.
Use a fixed assignment meeting their sum and a deterministic
fallback where needed. The bin costs at most its log size in
$`H(U^N|Z^N, V^N)`$. Substitution proves achievability as the slack
vanishes. This proof of the required [Slepian–Wolf step](https://web.mit.edu/6.454/www/www_fall_2001/kusuma/slepwolf.pdf)
does not require a random key, an efficient decoder or a later
message from Bob. The code may need exponential resources locally.

## How much a ranking saves

Use uniform pairs. Bob's fine alphabet comprises the 120 rankings
of the sites. If the survivor has rank i from best to worst,
give this ranking weight $`w_i/(24\sum_j w_j)`$, initially with
weights $`(5,4,3,2,1)`$. Alice chooses among the six balanced
crossings. Put the better of her two endpoints on the large
side with probability $`(1+t)/2`$, choosing uniformly among the
three eligible cuts in either case.

Here are the two rates, first with full disclosure and then
with one bin code and constant V. The last column gives
lower bounds rounded down to eight decimals. The other
entries are rounded to nearest. Keep the disclosure option
if that is higher.

| Bias t | Fine yield | Bin expression |
| ---: | ---: | ---: |
| 0 | 1.16442473 | 1.18194625 |
| 1/8 | 1.16869123 | 1.18408508 |
| 1/4 | 1.16622309 | 1.16576887 |
| 1/2 | 1.13905198 | 1.06210250 |
| −1/8 | 1.15354929 | 1.15971164 |

Alice always needs $`H(U|A)=6.84475289`$ bits per hint in the
simple bin code, up to rounding and vanishing slack. Compare
this with what remains unknown given the loss and the reply.

| Bias t | $`H(U\mid E,R)`$ | Difference |
| ---: | ---: | ---: |
| 0 | 6.86227441 | 0.01752152 |
| 1/8 | 6.86014675 | 0.01539386 |
| 1/4 | 6.84429867 | −0.00045422 |
| 1/2 | 6.76780342 | −0.07694947 |
| −1/8 | 6.85091525 | 0.00616236 |

At $`t=1/2`$, ignoring the report cost would suggest
**1.34123** from $`H(X|E,R)`$, already above the target.
The charged answer cannot exceed 1.292482. Changing the
source to $`(8,1,1,0,0)`$ at that same bias saves over 0.208
bits by the simple code, but this only guarantees 0.63906.

**A repair that changes the sign.** At $`t=1/4`$ the uniform
ranking mixture gives a negative difference. Pair each ranking
with the ranking that fixes first place and reverses the
remaining four. Send the unordered orbit V and bin only the
remaining choice. All 60 orbits have equal mass. Given V the
decoder needs 0.96730914 bits and the loss word with the public
reply leaves 0.97167505 before the bin. This saves over
**0.0043659** bits per success relative to disclosure, giving
1.17058900. At $`t=1/8`$, pairing with the **complete** reverse
instead gives 0.93786229 and 0.95370949 bits respectively,
for a rate of **1.18453842** rounded down. In the latter case
the weights of each ranking and its reverse sum to six at
every site, so V is independent of X. The residual bin still
has a cost. These are achievable splittings, without a claim
of optimizing all V.

At $`t=1/8`$ use $`\delta=0.001`$ bit and $`N=10^{10}`$.
The conditional probability of a ranking given a pair lies
between $`1/240`$ and $`1/80`$, by averaging the two likelihoods.
The conditional surprise is in $`[0,8]`$. Thus the error is
at most $`\exp(-312.5)+2^{-10^7}`$ by the bounded-sum inequality.
This already certifies over 1.18208 bits per flag, counting
rounding, mistakes and all bins. The coherent message saves
information over disclosure. It is still below what is possible
by omitting this test altogether.

[The checker](../checks/ranking.py) computes the masses on each of the
20 orientations, every ranking and all straddling balanced cuts,
with integer logarithm bounds. It also tests an intentionally
short code. Mark sites 0 and 1. On two independent flags use
the parity of the two survivor membership bits. Given the
pairs and parity choose the most frequent compatible bit
string, breaking ties lexicographically. Put a matching endpoint
on the large side if possible, preferring the larger index
on a tie. The small side consists of the other endpoint and
the least unused site. The decoder errs on 72 of 400 histories,
and 16 of the 200 pair and message inputs are impossible.
Every fallback is complete. In bits per two, the actual
1.30710531 differs from the ideal 1.20755048. Reversing both
guesses gives 328 errors and 0.71044516 bits. Reporting just
the first bit gives 120 errors and 1.45097750 bits. With one
constant bin there are 204 errors and 1.75097750 bits.
Incorrect decoding can improve a different objective. None of
these finite comparisons proves a reliable decoding rate.

[The joint-reply test](posterior.md)
drops the fixed response under its own hypotheses.
