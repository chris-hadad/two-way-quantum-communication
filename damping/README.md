# What reaches the receiver after amplitude damping?

[Research home](../README.md) · [Results by question](../results.md) · [Chapters by subject](../contents.md) · [Check a result](../checks/README.md) · [Open questions](../questions.md#amplitude-damping)

Which question brings you here? [Half survival](#two-regimes-of-survival) · [High-loss limit](#why-a-quantum-high-loss-coefficient-exists) · [Saved blocks](#choose-the-experiment) · [Other operations](#what-additional-coordination-would-buy)

The excited state of a qubit may relax to its ground state on
the way to Bob. Write $`v`$ for the probability it survives. In
the basis $`|0\rangle,|1\rangle`$ the two Kraus operators are

```math
 K_0=\mathop{\mathrm{diag}}\nolimits(1,\sqrt v),\qquad
 K_1=\sqrt{1-v}|0\rangle\langle1|.
```

Alice and Bob may exchange classical messages in both directions.
The rate counts ebits per use of this channel, averaging over
every branch. There is no shared entanglement initially.

## Two regimes of survival

**When half the excitations survive**, a [coherent parity protocol](parity.md) gives more than **0.3063014185 ebits per use**.
The [upper comparison](https://arxiv.org/html/2611.29650v1)
is $`\log_2(5/4)=0.32192809\ldots`$. Our lower bound is a direct
construction. Its proof uses a finite menu of choices and asymptotic
distillation of repeated outcomes. It works independently of the
general capacity proof.

**When almost nothing survives**, the question concerns the
coefficient of $`v`$ as $`v`$ approaches zero. The three-rail protocol
gives $`\log_2(3)/3=0.528320833573\ldots`$. The upper comparison gives
$`1/(e\ln2)=0.5307378454\ldots`$. We prove that three rails are
sharp for [a class of filters that can keep different survivor counts coherent](vacuum.md). The unrestricted coefficient and
the exact rate at one half both remain open.

See [the half-survival comparison](half-survival.md) for Pirandola's later report of about **0.307 qubits per use** at 480 sites, our reconstruction of the separate 180-site example and the difference between a stated rate and a verified policy. The 252-site result above uses [its own integer certificate](../checks/README.md#damping-at-half-survival).

<a name="new-tests-of-the-first-measurement"></a>
<a name="what-the-small-reductions-miss"></a>
<a name="first-messages-with-more-than-two-answers"></a>
<a name="two-different-targets-for-the-receiver"></a>
<a name="a-whole-segment-of-five-site-preparations"></a>

## Choose the experiment

Many comparisons start **after** Bob counts the survivors. A rate per saved block and a rate per channel use answer different questions. A [five-site flag](experiment.md#the-experiment) is a block with two occupied sites and one survivor. In the ordered tests Bob reports first, Alice separates the two sites of each pair, and the labs distill. “Silence” skips only Bob's first report.

| Start here | What the result compares |
| --- | --- |
| [Two five-site flags](first-tests.md) | Optimized silence gives log₂ 6 ebits **per pair**. For [any mixture of two uniform balanced crossing designs](mixed-inputs.md), silence attains that ceiling and no finite stochastic report beats it. More general preparations remain open. |
| [One bit or many](three-choices.md) | With a different restricted family and both preparations optimized, three answers beat every bit. Both fall short of unrestricted silence. [A gain on the same input](extracting-a-bit.md) is a third question. |
| [Three flags](gain.md) | A weak measurement can beat optimized silence **per flag**. [Three rails](experiment.md) set a higher target for the leading channel rate. |
| [Through seven flags](noisy-seven.md) | Any finite first report falls short of three rails in this order. [Four answers](reversals.md) fall short at any length. |
| [Eight flags](eight-tests.md) | A tie requires a detectable signal while leaving over 2,330 effective survivor words. [New exclusions](hidden-parity.md) cover specified dependent laws. An arbitrary preparation with five or more answers remains open. |
| [After a particular bit](decoding.md#how-much-can-the-labs-keep) | These tests use a **different input**. [Strict rank gaps on every finite bank](seven.md) do not imply different asymptotic rates. |

For more detail, use [the guide to preparations and reports](reports.md) or [the guide to high loss and decoding](decoding.md). To compare full channel rates, see [why the high-loss coefficient exists](#why-a-quantum-high-loss-coefficient-exists) and its [finite test](#how-narrow-is-that-finite-test).

## All counts, with one direction of messages afterward

On uniform labels for every subset of a fixed size, Bob's
count leaves a pure state of **three** registers. Complement
Alice's original label and the three sets partition the
sites. If the receiving lab holds at least as many sites
as the environment, a coherent split of its set can simulate
the environment's marginal including its correlations with
the sender. If it holds fewer, the roles reverse.
[This gives the exact one-way rates](direction.md#every-count-on-a-uniform-input).

The [all-integer comparison](interval.md) identifies the
four winners through half survival. At low survival the
single-excitation three-site code remains optimal here all
the way to $`2\ln(6/5)/\ln(12/5)`$. The two-excitation
six-site code catches it there. At half survival four
excitations on thirteen sites give the best rate in this
family. The [two-way protocol](parity.md) beats every
member by more than $`0.03191`$ ebits per use. These are
operational statements about a specified choice of input
and measurement, followed by arbitrarily large distillation
in the allowed direction.


## What additional coordination would buy

Three rules for the same physical channel give a useful comparison.

* **LOCC** lets Alice and Bob make local quantum operations and
  exchange classical messages, including feedback. This is the
  original problem.
* **Separable operations (SEP)** specify an entire list of product
  Kraus operators with effects summing to the identity. Finding
  such a list can be easier than implementing it through a sequence
  of decisions by the two labs.
* **PPT operations** here are channels that stay completely positive
  when conjugated by the partial transpose on Bob's input and output.
  They include all separable operations.

Define $`F`$ as the expectation of the projector on the target
maximally entangled state, including failed branches. At survival
$`0< v< 1`$ our arguments give the following results.

| Question | What follows |
| --- | --- |
| How much can the larger classes extract? | Both have entanglement generation capacity $`\log_2(1+v(1-v)^{(1-v)/v})`$ ebits per call. [The count states](sector.md) · [Full rate](exponent.md#matching-the-exponent-with-sep) |
| How quickly must $`F`$ fall above that rate? | We give a [finite bound and the exact exponent](exponent.md) for SEP and PPT. The bound applies to LOCC. [An alternative proof](strip.md) shows where LOCC attains that exponent. |
| Must SEP and LOCC agree on a finite target? | [Two specific one-survivor blocks](finite.md) give $`F=1`$ under SEP and $`F\le1-1/220500`$ under LOCC for a Bell pair. The proof is uniform over the number of local rounds. |

The upper curve is [Pirandola's](https://arxiv.org/html/2611.29650v1).
The constructions here realize it under the two enlarged
operation sets. [Version 2 and the two sampling rules](complementary.md)
explain the overlap with the revised preprint. Their limit at high loss has coefficient $`1/(e\ln2)`$.
A finite separation at one rank does not show that the asymptotic
LOCC capacity is smaller. These results and the following
restrictions do not depend on the optimized-probe proof.

<a name="where-can-a-high-loss-improvement-still-hide"></a>
<a name="the-first-measurement-and-a-choice-after-feedback"></a>
<a name="three-successes-on-five-sites"></a>
<a name="when-triples-share-signals"></a>
<a name="how-much-does-alice-have-to-decode"></a>
<a name="reports-on-all-five-names"></a>
<a name="sharp-reports-at-any-length"></a>
<a name="testing-one-actual-conversation"></a>
<a name="preparing-the-pairs-before-bob-speaks"></a>
<a name="earlier-bounds-on-the-triple"></a>
<a name="what-can-one-public-bit-change"></a>
<a name="how-much-can-the-labs-keep"></a>

## Further decoding results

Follow [the high-loss tests](decoding.md#where-can-a-high-loss-improvement-still-hide), [the shared-signal examples](decoding.md#when-triples-share-signals) or [the one-bit decoder](decoding.md#what-can-one-public-bit-change). The particular 12-site split below gives a small example of a different idea, preserving coherence between counts.

## An example with twelve sites

Suppose the sender put four excitations among twelve sites and
the receiver found three survivors. The environment knows which
site lost an excitation. If Bob reports the exact number of survivors in half of the
block, the new public record may distinguish the original
allocations, even for the same lost position.
The resulting loss of coherence can cost real entanglement.

Alice instead chooses a division with two possibilities. Either
both sides started with two excitations or one side started with
all four. She records and reports the division, keeping the
allocation coherent. Bob reports only the parity of his count.
The side with an odd count contains the loss. A second division
there locates the loss within a triple, still keeping both original
allocations possible. Nothing about this procedure asks the
environment where the loss was.

With the [specified amplitudes](parity.md#four-excitations),
each transcript leaves 144 equally likely sender labels and three
equally likely lost positions. Reverse hashing gives
$`\log_2(144/3)=\log_2 48`$ bits. The best ordinary recursive
count cut on this same sector gives $`\log_2 45`$. This difference
is conditional. The [integer calculation](../checks/parity.py)
prices every use in a 252-site code that can encounter this and
other sectors on its way down a binary tree.

## Why a quantum high-loss coefficient exists

This section uses [the general optimized-probe result](../proof/conversion.md#passage-to-the-rate).
[Pirandola's revised paper](complementary.md#what-the-probe-argument-needs)
also gives the needed input reduction for this channel.
The direct lower bounds and the restrictions on particular
instruments do not require it. For a single input with population
$`x`$ define

```math
 \begin{gathered}
 \rho_{x,v}=|\psi\rangle\langle\psi|+x(1-v)|10\rangle\langle10|,
  \\
 |\psi\rangle=\sqrt{1-x}|00\rangle+\sqrt{xv}|11\rangle .
 \end{gathered}
```

These are the outputs from purifying diagonal inputs.
A general input at population $`x`$ and its conjugate by the
Pauli $`Z`$ average to the diagonal input. Alice can steer its
purification into that equiprobable ensemble and announce which
alternative she obtained. The channel commutes with $`Z`$ conjugation,
so local corrections recover the same probe output in either case.
Hence the supremum in the capacity argument can be restricted
to these $`\rho_{x,v}`$.

Let $`0<u<v<1`$. Set

```math
 \begin{gathered}
 d=(1-x)(1-u)+x(1-v), \\
 y=\frac{x(1-v)}{d},\qquad
 \lambda=\frac{u(1-v)}{v(1-u)} .
 \end{gathered}
```

Bob's successful filter $`\mathop{\mathrm{diag}}\nolimits(\sqrt\lambda,1)`$
on $`\rho_{y,u}`$ gives exactly
$`[u(1-v)/(v d)]\rho_{x,v}`$ before normalization, including the
off-diagonal term. The complementary Kraus operator is
$`\mathop{\mathrm{diag}}\nolimits(\sqrt{1-\lambda},0)`$. The success probability
is at least $`\lambda`$. On repeated independent trials keep a
fraction just below that probability to make any shortage unlikely.
It follows that $`(1-v)Q_2(\mathrm{𝒜}_v)/v`$ is nonincreasing.
Its supremum equals the high-loss coefficient

```math
 \lim_{v\downarrow0}\frac{Q_2(\mathrm{𝒜}_v)}{v}
 \ \in\ \left[\frac{\log_2 3}{3},\frac1{e\ln2}\right].
```

Here $`\mathrm{𝒜}_v`$ denotes the survival channel. The upper
endpoint uses [Pirandola's bound](https://arxiv.org/html/2611.29650v1)
$`\log_2[1+v(1-v)^{(1-v)/v}]`$. The leading coefficient would
improve if a probe yield $`D`$ at some fixed $`x,v`$ satisfied

```math
                 \frac{(1-v)D}{v(1-xv)}>\frac{\log_2 3}{3}.
```

This sufficient test follows by keeping the exact success
probability as $`u`$ tends to zero. It does not require exchanging
a limit and a maximum.

## How narrow is that finite test?

The published fixed-population bound gives
$`D\le h_2(xv)-x h_2(v)`$, with $`h_2`$ binary entropy in bits.
Write $`\theta=x(1-v)/(1-xv)`$. Substituting
$`x=\theta/(1-v+v\theta)`$ into the test, the upper bound on
its left side in nats becomes

```math
 -\theta\ln\theta-\sum_{j\ge1}
 \frac{v^j[(1-\theta)-(1-\theta)^{j+1}]}{j(j+1)} .
```

Expand $`(1-z)\ln(1-z)=-z+\sum_{k\ge2}z^k/[k(k-1)]`$
for $`0\le z<1`$. Every correction is nonpositive.
The leading term already requires $`1/3<\theta<0.404`$.
Then $`\theta(1-\theta)>2/9`$ and the first correction requires
$`v<9(1/e-\ln(3)/3)<0.015079`$.
[An integer check](../checks/ceiling.py) verifies the signs.
This confines a particular finite certificate. It does not
exclude other ways to determine the coefficient.

[Count cuts](partitions.md) · [Parity and the rate certificate](parity.md) · [High-loss proof](vacuum.md) · [Prior work](../REFERENCES.md#amplitude-damping)
