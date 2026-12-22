# What these tests mean per channel use

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md)

Throughout, a flag means **one survivor from two excitations
on five sites**. Alice keeps orthogonal labels in the equal
coherent sum over the ten pairs. The amplitude damping
operators are $`\mathop{\mathrm{diag}}\nolimits (1,\sqrt v)`$ and
$`\sqrt{1-v}|0\rangle\langle1|`$, with v the probability
of survival. Bob measures only the count. The probabilities
for zero, one and two are $`(1-v)^2,2v(1-v),v^2`$.
Each one-survivor history has amplitude
$`\sqrt{v(1-v)/10}`$ before normalization. The vacuum earns
nothing. With two survivors the labs share a maximally
entangled state of rank ten.

Write y for the rate in ebits per flag. The direct rate
per channel use, counting the two survivors separately, is

```math
R_5(v)=[2v(1-v)y+v^2\log_2 10]/5 .
```

There is a second use of the same flags. Begin with the
uniform three-excitation input on eight sites. At one
survivor, Alice announces three sites containing exactly
one of her excitations. There are 30 choices per word,
each with squared multiplier $`1/30`$. Bob projects onto
these sites or their complement. Conditioned on each part,
the unused labels factor out. The three-site outcome gives
a maximally entangled qutrit with probability $`1/3`$, and
the other gives the original five-site flag with probability
$`2/3`$. Credit the qutrits separately and discard the other
counts in this scheme. The [split](groups.md#the-split-that-survives)
then gives

```math
R_8(v)=\frac{3v(1-v)^2}{8}
      \left(\frac{\log_2 3}{3}+\frac{2y}{3}\right).
```

There is no additional supply of qutrits to implement
the receiver measurement.

## Which rates can win?

The two slopes are $`2y/5`$ and $`(\log_2 3)/8+y/4`$.
Beating [three rails](https://arxiv.org/html/2410.22295v2#S2.SS2)
in the **linear coefficient as survival tends to zero** requires
$`y>5\log_2(3)/6=1.32080208393\ldots`$
in either construction. Here are **upper bounds**, rounded
outward. The direct and split columns are coefficients of v.

| Restriction | Ebits per flag |
| --- | ---: |
| [Mean maximum pair mass](resampling.md#a-frequent-pair) at least 0.18 | 1.320729 |
| Same, at least 0.171 with uniform endpoints | 1.320785 |
| [The 13/40 law](resampling.md#a-frequent-pair) | 1.001362 |
| [Cycle word](cycles.md) at most 0.54 bits per flag | 1.320779 |
| [One prescribed parity](cycles.md#fixed-and-imperfect-parities) per three | 1.269119 |
| One prescribed parity per eight | 1.320408 |
| [PPT, mean maximum](transpose.md) at least 0.25 | 1.320694 |
| PPT, the 13/40 law | 1.083729 |

In the same order, the two physical coefficients satisfy
these upper bounds. Each row is labeled by its limit on y.

| y | Direct | Split |
| ---: | ---: | ---: |
| 1.320729 | 0.528292 | 0.528303 |
| 1.320785 | 0.528315 | 0.528317 |
| 1.001362 | 0.400545 | 0.448461 |
| 1.320779 | 0.528312 | 0.528316 |
| 1.269119 | 0.507648 | 0.515401 |
| 1.320408 | 0.528164 | 0.528223 |
| 1.320694 | 0.528278 | 0.528294 |
| 1.083729 | 0.433492 | 0.469053 |

The first six rows allow any joint diagonal message and
any joint crossing response after preparation, followed
by collective distillation. They also constrain the
[specified product-list credit](resampling.md#a-broader-version-and-its-boundary).
The final two rows allow all subsequent quantum operations
in the larger PPT class. They do not require either message.

On the [two-flag experiment](answer.md), the best earlier cuts
earn 0.5955998644… and the simple reply earns 0.6960143980….
The latter slopes are 0.2784057592… and 0.3721239121….
The gains in slope at **this same input** exceed 0.0401658
and 0.0251036, respectively. In contrast, the unconstrained
early choice of input gives $`\log_2(6)/2`$ per flag.
[The earlier tuned gain](gain.md) over that stronger
benchmark is about $`1.59\cdot10^{-14}`$ per flag. The new
reply cannot match that absolute rate.

A second check of the gap uses the full transcript. With
T now denoting just Bob's final side string, the [five
charges](rates.md#the-actual-transcript) in bits per
two flags are approximately

| Charge | Simple reply | Reverse the rule |
| --- | ---: | ---: |
| Survivor divergence from uniform | 0.44905338 | 0.44905338 |
| Information S gives about A | 0.30984030 | 0.30984030 |
| Information R gives about X after S | 0.05876677 | 0.06593295 |
| Information T gives about A after S, R | 0.14996945 | 0.14982683 |
| Remaining X, E information after all three | 0.28419748 | 0.84145835 |

Subtract the sum from $`2\log_2(5/2)`$ before rounding.
A bit already known given E can still reveal a great deal
about A. [Both calculations](../checks/free_reply.py) use the actual
probabilities. The reversal changes the cut choice on
mixed words at both reports.

## Why the limit matters

At positive survival, the rank-ten branch can reverse a
comparison of slopes. Take a fixed two-versus-three cut,
preparing an edge across it by independently choosing one
endpoint with probabilities 0.54 and 0.46 and the other
uniformly from the three sites. The largest edge mass is
exactly 0.18. Keep this cut with a constant first message.
The two orientations have equal probabilities, giving

```math
\begin{aligned}
y&=\tfrac12[h_2(0.54)+\log_2 3]\\
&=1.29017046\ldots
\end{aligned}
```

in bits. The direct slope is only 0.51606818…, below
0.52832083… for three rails. But at $`v=0.09`$ the direct
rate of **0.04764750…** ebits per use exceeds the three-rail
rate of **0.04754887…**. The bounds on y hold at all
survivals where the flag occurs. Their implications for
the winning channel scheme concern the leading term.

## Fixed survival and vanishing error

Pool one-count flags in public arrival order at fixed
$`0< v< 1`$. Form complete groups, dropping less than one
group, before counting any repeated words. Take frequencies
with strict slack below the true ones, including the
two-count states or qutrits when applicable. A shortage
by a fraction $`\epsilon`$ in M independent input blocks
has probability at most $`\exp(-2M\epsilon^2)`$ per count
category by the bounded-sum inequality. For each fixed
finite experiment, concentrate the independent pure flags
at rates below their mean entropy, as in the
[bank argument](rates.md#full-bank-accounting).
Remove slack and vary the group size before taking the
small-v comparison. At the endpoints use the actual
count probabilities.

For example take **100,000 collected two-flag words**
using the simple reply, without added noise. The 445 pure rows
have ranks 2, 3, 4 and 9, with minimum positive probability $`18/211>1/16`$.
A draw of a Schmidt index has surprise in $`[0,4]`$ bits
and mean above 1.3920287961 per word. The [finite
check](../checks/prepared.py) gives an expected mass below
$`e^{-105}`$ on product coefficients larger than
$`2^{-130001}`$. Indeed apply the bounded-sum lower tail
with range four to the sum of the independent surprises,
including the random flags.

At the realized flags abort if the excess mass is over
one half. Otherwise project onto its complement and abort
on the removed part. The abort probability is at most
twice the expected excess mass. The renormalized probabilities
on success are at most $`2^{-130000}`$. This suffices for
exact conversion to 130,000 Bell pairs by
[majorization](https://arxiv.org/pdf/quant-ph/9811053#page=1).
A product fallback gives trace-norm error at most
$`4e^{-105}`$ after collection. This is a sufficient size,
with no practical precision or circuit-efficiency claim.
Upper bounds on the flagged ensembles allow variable ranks
with the actual overlap and error accounting of the
[simultaneous target test](transpose.md#what-the-error-bound-counts).
For the pure-state ensemble one may use its diagonal
Schmidt comparison on each label and the same target test.

Counts, filter and reply choices, sides, opposite labels
and the concentration protocol need only finite classical
messages for each finite bank. In the two-flag experiment
seven bits index the 100 preparations, one the parity, eight
the 225 possible cuts, two the sides and five the 25 losses.
These are sufficient upper counts per group before
concentration. Local reversible work and classical randomness
are allowed. No side quantum channel, initial entanglement,
shared secret or environment record is supplied.

## Separating the questions

The [complete product list](triple.md#the-complete-list)
on unfiltered triples still passes all eight mismatch
conditions, and its square passes all 64. It earns
$`(3\log_2 15+20)/4`$ bits per six flags, above $`5\log_2 3`$
since $`15^3 2^{20}>3^{20}`$. A lottery choosing a projector
pair in advance would succeed only with probability
$`1/512^2`$ before crediting failures. This does not give
the ordered protocol. The unfiltered marginals also evade
the heavy-edge and cycle exclusions here.

These tests leave open other prepared laws, coherent
receiver operations in general and the ordinary high-loss
optimum. They use neither the general optimized-probe
argument nor a claim about the previously measured
eight-site pair. The half-survival codes address a separate
rate comparison.
