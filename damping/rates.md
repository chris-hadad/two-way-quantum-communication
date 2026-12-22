# From the public conversation to a rate per qubit sent

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md)

## The actual transcript

Condition on the actual initial report. With A the occupied word,
X an independent fair orientation given A, E the complementary
word and T the vector of survivor sides after the crossing, let
S be the **actual** receiver message and R the whole reply.
Use bits here, multiplying by $`\ln2`$ to apply the natural-log
bounds. In the [physical model](coding.md#input-order-and-score)
on n successes there is an identity

```math
\begin{aligned}
&n\log_2(5/2)-Y\\
 &\quad=D(P_X\Vert\mathrm{uniform})+I(A;S)\\
 &\qquad +I(X;R|S)+I(A;T|S,R)\\
 &\qquad +I(X;E|T,S,R).
\end{aligned}
```

Indeed

```math
\begin{aligned}
 Y &= H(X|E,S,R)\\
   &= H(X|S,R)-H(T|S,R)\\
   &\qquad-I(X;E|T,S,R).
 \end{aligned}
```
Both endpoint words determine T with R. Given A, R it labels
the orientation bijectively. The local order gives
$`H(T|A, S, R)=H(X|A, S)=n-I(X;S|A)`$, and
$`I(X;S)=I(A;S)+I(X;S|A)`$. This proves the claim including
correlated words and arbitrary bins. A second copy of the same
deterministic report adds no cost. The total allowable loss
for a strict leading win is under 0.000780492 nats per flag.

For a diagonal path before the final concentration, the
[regularized information bounds](information.md) on
even a collective PPT continuation are $`I(A;X)`$ and $`H(X|E)`$
evaluated at that path. For the latter, use the diagonal
separable comparator at each fixed E in the proof. The former
uses local types before averaging. The upper test on a flagged
product charges expected log rank times target overlap with
at most one extra bit per whole bank, by
[the simultaneous target test](groups.md#several-pairs-and-the-test-without-an-actual-first-bit).
These are alternative stopping tests. Do not add one of these
penalties to the identity or sum a persistent marginal difference
every time a message is repeated. [The stopping calculation](stopping.md)
shows the danger of doing so.

The public record S, R appears in (1) of [the coding proof](coding.md).
Adding T there costs zero because E and R already determine T.
An outcome with an actual tie is charged through its full probability
and the prescribed choice, not the best true member of the tie.
At an ambiguous terminal leaf without a crossing, the reverse
hashing score may instead be $`H(A)-H(E)`$ with clipping, a lower
bound with different conditions. The earlier [ambiguous examples](ambiguity.md)
and [the separate timing comparison](timing.md) do not prove
a converse for unrestricted operations.

## Full bank accounting

Write y for ebits per success. In the direct five-site scheme
the rate per channel use is

```math
R_5(v)=[2v(1-v)y+v^2\log_2 10]/5 .
```

The [three-plus-five split](groups.md#the-split-that-survives)
starts with a uniform three-excitation word on eight sites,
conditioning on one survivor. Alice reports a three-site part
containing exactly one occupied site. For every original word
there are $`3\binom52=30`$ choices, each with squared multiplier
$`1/30`$. Bob projects onto the announced part and its complement.
The unused occupancies and their losses factor out. With
probability $`1/3`$ this gives a maximally entangled qutrit.
With probability $`2/3`$ it gives precisely the same coherent
five-site flag. Use the qutrits separately and discard the
higher counts in this scheme, obtaining

```math
R_8(v)=3v(1-v)^2[(\log_2 3)/3+2y/3]/8.
```

There is no free supply of qutrits to pay for a different
measurement. At the endpoints use the actual count probabilities.

Pool the public successes at fixed $`0< v<1`$ and process complete
groups in order. Discard fewer than a full group. Use strict
frequency slack for all the outputs credited, including
two-count flags or qutrits when applicable. At slack $`\epsilon`$
the probability of a shortage after M independent input blocks
is at most $`\exp(-2M\epsilon^2)`$ per category by the bounded
Bernoulli tail. For clarity, the moment bound follows by noting
that the second derivative of the log moment generating function
of an interval-valued variable is its variance under the tilt,
at most the squared interval length divided by four. Integrate
twice and optimize the tail exponent.

Repeat each fixed finite protocol on independent groups and
share its terminal pure flags as in the coding proof.
[Schmidt projection](https://arxiv.org/abs/quant-ph/9511030)
on each repeated pure label gives log rank per copy converging
to the entropy by the polynomial type bound and the law of
large numbers. Alternatively truncate to small Schmidt
probabilities as below. A probability vector with maximum at
most $`1/K`$ is a convex combination of uniform vectors on sets
of K labels by the vertices of that capped simplex. Alice can
implement this mixture by a diagonal filter with squared entries
equal to the weighted subset probabilities divided by the
input probabilities, and both parties relabel on the announced
subset. This is the needed case of
[majorization](https://arxiv.org/pdf/quant-ph/9811053#page=1).
Take fixed targets with strict backoff and use a product
fallback on failure. The trace-norm cost is at most twice
the total probability of failure. Take the large-bank limit
first, then remove slack and vary the coded length before
comparing the small-v coefficients.

If reliability of a **single growing word** is required,
proceed as follows.
From M collected flags form
$`J=\lfloor M/k\rfloor`$ complete groups of k flags and discard
the fewer than k remaining flags. Each group supplies one
fine symbol. For $`J>0`$ use $`b=\lfloor\sqrt J\rfloor`$ blocks
of length $`N=\lfloor J/b\rfloor`$ at fixed positive slack.
Send the remaining $`J-bN < b`$ fine symbols directly, keeping
their prescribed replies and assigning no distillation
credit to those groups. The coding
error is exponentially small per block at fixed slack on
positive support, hence still vanishes for the full word.
For any length-N conditional Schmidt distribution on
at most $`5^{Nk}`$ labels, the surprise above
$`Nk\log_2 5+t`$ has probability at most $`2^{-t}`$.
Its second moment is $`O(N^2)`$ at fixed k. Thus Chebyshev
on the independent block surprises gives concentration at
the stated mean rate even as code length grows. No efficient
large decoder is assumed.

For a concrete finite estimate on the [independent preparations](separate.md),
use $`M=10^{58}`$ already collected triples. Target the floor of
$`M(3\log_2(6)/2+4\cdot10^{-28})`$ Bell pairs, say m.
All positive Schmidt probabilities exceed $`1/32`$ per triple.
The surprise in each trial lies in $`[0,5]`$. Even allowing one
extra bit, the [verified margin](../checks/separate.py) gives an expected
mass of coefficients above $`2^{-m-1}`$ less than $`\exp(-80)`$
by the bounded-sum estimate. At realized flags abort if that
mass exceeds one half. Otherwise project onto the complementary
Schmidt list, aborting on the removed part. Abort probability
in both cases is at most twice the expected removed mass.
On success the normalized probabilities meet the maximum for
conversion to rank $`2^m`$. Thus conditional on collection the
trace norm error is below $`4\exp(-80)`$. This sufficient size
is not a proposed experiment or a claim about practical precision.

Local classical descriptions, reversible scratch and randomness
are allowed, with no shared key, extra quantum link or initial
entanglement. In a group of n flags the preparation labels need
at most $`\lceil n\log_2 120\rceil`$ bits, the crossing labels
$`\lceil n\log_2 15\rceil`$ bits, the sides n bits and the
terminal opposite endpoints $`\lceil n\log_2 5\rceil`$ bits.
The parity uses one receiver bit per triple. A length-N
coded message from (2) in the coding proof adds the V word
and the bin number, at most
$`\lceil N\log_2|V|\rceil+\lceil N(H(U|A, V)+2\delta)\rceil`$
bits, using powers of two for the bin count if needed.
Counts, grouping, concentration and failures also have finite
classical descriptions. An exhaustive lookup, coherent filtering
and uncomputation may be exponentially expensive. The calculations
here verify the inequalities, without building huge tables.

## Comparisons

Both leading coefficients, $`2y/5`$ and $`(\log_2 3)/8+y/4`$,
require $`y>5\log_2(3)/6`$ for a strict gain over three rails.
The [three-rail reference](https://arxiv.org/html/2410.22295v2#S2.SS2)
has coefficient about 0.528320834. These are asymptotic
comparisons after pooling. Inequalities are rounded outward.

| Test | Ebits per success |
| --- | ---: |
| Independent crossing | 1.29248125036… |
| [Coded ranking](coding.md#how-much-a-ranking-saves), reverse pairs at bias 1/8 | >1.18453842 |
| [Full decoding](posterior.md), product fine channels and independent pairs, joint reply | <1.320053 |
| [Uniform pairs](fresh.md), all messages and replies | <1.320685 |
| [Earlier full-strength exclusion](overlap.md) | <1.32076 |
| Strict threshold | 1.32080208393… |

Each entry below is a coefficient per physical use. The
split column accounts for the separate qutrits.

| Test | Direct | Split |
| --- | ---: | ---: |
| Independent | 0.5169925… | 0.5212406… |
| Ranking | >0.47381536 | >0.49425 |
| Full decoding | <0.528022 | <0.528134 |
| Uniform | <0.528274 | <0.528292 |
| Sign family | <0.528304 | <0.528311 |
| Threshold | 0.5283208… | 0.5283208… |

The [new parity](separate.md) adds about $`9.7900\cdot10^{-29}`$
to the first independent coefficient and $`6.1187\cdot10^{-29}`$
to the second. At their stated strengths [the tuned disjoint gain](gain.md)
and [four connected signs](sharing.md) add about
$`1.59\cdot10^{-14}`$ and $`1.74\cdot10^{-15}`$ ebits respectively
per success. Multiply by $`2/5`$ and $`1/4`$ for their respective
linear improvements in the two setups. Their gains are bigger
but they also miss the leading target. No measured eight-site
state, half-survival claim or channel-conversion step is needed.

For comparison only, the [complete separable list](triple.md#the-complete-list)
uses the three rank-16 shapes with weights $`93,6,5`$ over 104
and removes a uniform word with probability $`3/8`$. Each
relabeled shape of rank m and probability p has squared multiplier
$`8000p/(m|G|)`$ for the relabeling group G.
All eight exact mismatch classes have
the required diagonal sums. Doubling gives $`20^{6-j}30^j`$
for each of the 64 masks of size j. The reward on six is
$`(3\log_2 15+20)/4`$, strictly above $`5\log_2 3`$ since
$`15^3 2^{20}>3^{20}`$. It therefore clears both leading tests
in that larger model. Publicly sampling two shapes and trying
the projectors locally has joint success probability
$`1/512^2`$ before counting failures. The full list is not an
ordered LOCC implementation. [The all-size result for SEP
and PPT](sector.md) remains separate.

[Check the count probabilities, slopes and margins](../checks/limits.py)
