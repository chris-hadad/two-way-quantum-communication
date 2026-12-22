# Allowing an ambiguous reply

[Research home](../README.md) · [Amplitude damping](README.md) · [Which first report to use](../contents.md#which-first-report-to-use) · [Checks](../checks/README.md)

What if an occupied pair can have both sites in the same part?
For a **fixed prior and first instrument**, admitting such pairs
can beat every crossing reply, even a joint reply on arbitrarily
many repetitions. Here is a complete example and a way for
Bob to recover the advantage by changing the first report.
Both rates remain below independent balanced processing.

## What the rate measures

Use base-two entropy. Write $`A`$ for Alice's pair word, $`X`$ for the survivor
word, $`E`$ for the loss word, and $`B=(S,R,T)`$ for Bob's first report, Alice's
reply and Bob's survivor sides. The classical distribution is the squared
amplitude distribution. Any two of $`A,X,E`$ determine the third, so each
single-system marginal is diagonal after the public positive diagonal
filters at a fixed transcript. The ordinary reverse hashing rate for a leaf is

```math
v_b=H(A|b)-H(E|b)=H(X|E,b)-H(X|A,b).
```

Give the leaf its positive part and average to obtain $`V=\sum_b p_b[v_b]_+`$. This is an achievable rate, with no claim
that hashing is optimal for an ambiguous leaf. The crossing comparison uses
the [exact yield](gain.md#what-is-a-crossing) $`H(X|E,b)`$ on fully crossing replies. If a reply
mixes crossing and internal edges, Alice can refine it by the axis mask
and the occupied internal sides. They are functions both of $`A,R`$ and
of $`E,R,T`$. Hence their revelation leaves the signed average unchanged
and can only help after clipping. In the formulas below the mask may be
included in $`R`$.

## Two complete one-copy protocols

Number sites 1 through 5 in this example. Let $`L=\{1,2\}`$, $`D=\{3,4\}`$. Call sites in $`L`$ low and sites in $`D`$ high. Put prior weights $`r`$ on edge $`12`$,
one each on $`13,14,23,24`$, and $`k`$ each on $`35,45`$. Divide by
$`Z=r+4+2k`$ to form $`p`$, and give each orientation probability one half.
From the uniform ten-edge input, Alice uses all 120 permutation outcomes,
with effect $`p(\pi a)/12`$ on edge $`a`$ for outcome $`\pi`$. Each edge image
occurs 12 times. The effects sum to one, each outcome has probability
$`1/120`$, and public relabeling gives the same experiment in every case.
Relabeling $`E`$ is only a change of notation for the inaccessible basis.
Every instrument here uses positive square roots of its effects.

Bob's effect for $`S=1`$ on labels $`1,\ldots,5`$ is
$`(\epsilon,\epsilon,1,1,0)`$. The other effect is its complement.

* On $`S=1`$ Alice announces the cut $`\{5\}`$ versus the other sites.
  Bob always reports the other side. The $`35,45`$ edges cross and
  all other surviving edges are internal. Keep this leaf for hashing.
* On $`S=0`$ Alice separates edge $`12`$ as a reply with cut $`\{1\}`$
  versus the rest. Both possible side outcomes give zero yield. The remaining
  reply uses $`D`$ versus its complement. All survivors in this reply lie
  outside $`D`$ and all losses in $`D`$. Keep it for crossing distillation.

These replies cover every nonzero event. On any zero-probability inputs
the cut instruments can be completed arbitrarily, for instance by an
extra reply declaring the actual edge and separating its endpoints.

For $`S=1`$ let

```math
(a,b,c,d)=Z^{-1}(r\epsilon,\;2,\;2\epsilon,\;k),\qquad p_0=a/(a+b).
```

These are total event masses for the low pair, $`E\in L,X\in D`$,
$`E\in D,X\in L`$, and $`E=5`$, respectively. With $`h`$ binary entropy,
the mass-weighted $`H(X|E)`$ and orientation charge $`H(X|A)`$ are

```math
J=(a+b)h(p_0)+b+c+d,\qquad
 K=a+(b+c)h\!\left(\frac{\epsilon}{1+\epsilon}\right).
```

For $`S=0`$, the low pair contributes zero and $`X|E\in D`$ has weights
$`(1-\epsilon,1-\epsilon,k)`$. Its mass-weighted value is

```math
F=2(1-\epsilon)/Z+u h(d/u),\qquad u=(2(1-\epsilon)+k)/Z.
```

The total attainable rate is $`F+[J-K]_+`$, per original one-count input.
In particular we neither multiply a favorable conditional score by one
nor discard the unsuccessful preparations from the denominator.

## A fixed-filter crossing upper bound

Fix this prior and Bob instrument. Permit any stochastic crossing reply
after $`S`$. At $`S=0`$, $`F`$ is the entire mass-weighted $`H(X|E,S=0)`$,
so no crossing refinement can do better there. At $`S=1`$, losses in $`D`$
or at 5 admit at most two survivors each, giving at most $`c+d`$.

For a reply with $`E\in L`$, let $`p'`$ be the conditional low-pair fraction.
That pair has equally likely orientations, since Alice's reply depends
only on the edge and first report. If the low vertices are together,
$`p'=0`$ and the entropy is at most one. Otherwise the two high vertices
either split or are both opposite one low vertex. In the split case there
is at most one high choice for each low loss, so the conditional entropy
is at most $`h(p')`$. In the other case the loss on the side with both
high vertices has only the opposite low survivor. Its mass within this
conditional law is $`p'/2`$. For the other loss there are up to two high
survivors with total mass $`1-p'`$. Thus a common bound is

```math
f(p')=(1-p'/2)h\!\left(\frac{p'}{2-p'}\right)+1-p'
       =1+h(p')-h(p'/2).
```

Indeed $`f\ge h`$ and $`f(0)=1`$. It is concave, since
$`(\ln 2) f''(p)=-1/[p(1-p)]+1/[p(2-p)]<0`$.
Jensen therefore gives the following upper bound on crossing protocols

```math
C_{\mathrm{fixed}} \le F+(a+b)f(p_0)+c+d.
```

The argument tensorizes for the same product prior and unrefined product
first instrument. A joint Alice reply can depend on all pairs and first
reports. Conditional on $`A_i,S_i`$, that reply still cannot change the
orientation probabilities at position $`i`$. Apply
$`H(X^N|E^N,S^N,R)\le\sum_i H(X_i|E_i,S_i,R)`$ and the same one-position
argument. Survivor sides add no entropy cost for crossing cuts because
the loss and cut determine them. This comparison does not restrict a new
Bob instrument or a different prior.

## Checked values

Case A uses $`(\epsilon,r,k)=(1/65536,65537/2,1/65536)`$.
Case B uses $`(1/256,24,255/256)`$. The upper bounds are
rounded up and other entries to the nearest shown digit.

| Quantity | A | B |
| --- | ---: | ---: |
| First report is 1 | 0.0000762851 | 0.1032821047 |
| Conditional score there | 1.3217092812 | 1.0939390766 |
| Total achieved | 0.0001618612 | 0.2709025789 |
| Crossing upper bound | 0.0001566143 | 0.2688187570 |

The first conditional score exceeds $`5\log_2(3)/6`$. Its full price
shows why the conditional comparison is misleading. Case B
separates the complete protocols by more than 0.00208 ebits per input.
Both totals fall well below $`\log_2(6)/2`$. If a cut crosses the low pair, at least
one low loss loses the option of a high survivor. Ambiguity permits both high choices in both contexts.

## A same-order crossing repair

The following applies to finite $`n`$-axis protocols and their independent
repetitions. For each first report take a deterministic symbol
$`U=f_S(X)`$. Call $`b`$ good if $`v_b>0`$. Require that, for every
occupied $`(a,s,r,u)`$, all compatible good candidates $`x`$, even across
different $`t`$, agree on the internal survivor coordinates of that reply.
Taking $`U=X`$ always works. If there is no good candidate use a fixed
orientation of the internal pairs. If the reply includes the mask,
keep it as part of the public record.

Bob can include a [bin](../REFERENCES.md#crossing-replies-and-endpoint-information) of $`U^N`$ in his first public report. The enlarged
effect is the product first effect times the deterministic bin indicator,
so the effects still sum to identity. Random binning at rate
$`H(U|A,S)+\delta`$ lets Alice decode from her pair word and public
information with error tending to zero. Specifically, she looks for a
unique candidate in the bin of conditional self-information at most
$`N(H(U|A,S)+\delta/2)`$. The conditional candidate count is at most
$`2^{N(H(U|A,S)+\delta/2)}`$. The law of large numbers and a collision
bound prove existence of a fixed good code. Alice implements the original
reply probabilities ignoring the bin, then keeps the original crossing
cuts and adds singleton loss cuts for the decoded internal orientations.
She can compute these announcements as one diagonal instrument. Even
on a decoding failure she always separates the actual pair by choosing
one of its endpoints. Bob reports the new survivor sides.

Here is the entropy accounting. Let $`M`$ be the bin and $`C^N`$ the
additional cuts. Condition on $`E^N,B^N`$ and the actual bad-leaf survivor
words, retaining only the good survivor coordinates for a lower bound.
Here the original side outcome is used as conditioning in the proof.
The new sides are determined by loss and new cuts. The retained conditional
entropy before $`M,C^N`$ is $`N\sum_{\mathrm{good}} p_b H(X|E,b)`$ by
independence. On correct decoding the good extra cuts are determined
by the loss, and the bad extra cuts by the conditioned bad words together
with the old transcript and loss. Hence the entire extra cut uncertainty
is at most $`1+P_{\mathrm{err}}N\log_2|𝒞|`$, with a finite extra cut
alphabet per block. The bin costs at most $`N(H(U|A,S)+\delta)+1`$.
No communication was deferred until after the original side outcome.

Since $`R`$ is conditionally independent of $`X`$ given $`A,S`$,
$`H(U|A,S)=H(U|A,S,R)`$. At fixed good $`b`$, the crossing survivors
are determined by $`A,b`$, and the internal survivors by $`A,b,U`$.
It follows that $`H(U|A,b)=H(X|A,b)`$ there. Taking limits gives

```math
C_{\mathrm{joint\ crossing}}\ \ge\
 V-I(U;T|A,S,R)-\sum_{\mathrm{bad}} p_b H(U|A,b).
```

This is a repair bound, with a possible loss when the bin has to reveal
side information or describe discarded leaves. It is not a universal
equivalence. If one allows an additional Bob report after the old sides,
binning just the good survivors at their conditional orientation entropy
removes both penalties by the same argument. That version changes the
communication order.

For the two witnesses take $`U=X`$ on $`S=1`$, constant elsewhere.
The old sides are constant at $`S=1`$, while the discarded cases at
$`S=0`$ use no bin. Both penalties vanish. Consequently their ambiguous
yield is attainable in the asymptotic closure of fully crossing protocols
with a joint first report. In particular a proof for all such crossing
protocols would cover these witnesses despite the fixed-filter separation.

For a finite existence estimate on the second witness, use
$`N=10^{14}`$, $`\delta=1/2000`$. One-position conditional self-information
is bounded by 9 bits. Chebyshev plus the collision bound gives
$`P_{\mathrm{err}}\le 4\cdot9^2/(N\delta^2)+2^{-N\delta/2}`$.
There are at most five possible extra cuts per position. The loss above
the orientation charge is at most $`\delta+2/N+3P_{\mathrm{err}}<0.00054`$.
Even that finite block's crossing yield exceeds the fixed instrument's
upper bound by over 0.0015 per input. This is an analytic existence bound.
No large code or giant bank was instantiated.

## Reliability

Use [hashing](../REFERENCES.md#the-capacity-question) with
slack on the positive outcomes separately. Take the number of
independent blocks to infinity at fixed block size, using the
same frequency and shortage rules as [for the crossing
example](gain.md#from-an-ideal-rate-to-a-physical-comparison).
Then increase the block size in the repair. No initial
entanglement or extra quantum link is supplied.

The [probability and entropy check](../checks/ambiguity.py)
enumerates the 120 initial effects and the oriented events,
uses rational logarithm enclosures, and verifies the two
strict comparisons and the finite binning estimate. The
coding step is an existence proof.
