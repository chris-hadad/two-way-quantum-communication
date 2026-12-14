# Two-way quantum communication from one optimized probe

Can a sender generate entanglement faster by adjusting each channel input to earlier messages from the receiver?

**Our proof gives a negative answer** for finite-dimensional memoryless channels with free two-way classical communication and no initially shared entanglement. Alice can approach capacity by preparing the same optimized pair of systems each time, keeping one and sending the other. The labs may still need to distill arbitrarily many outputs together.

**14 December 2026 UTC · Sixth damping edition · Internal research results.** Chris Hadad directed this work. AI systems developed the mathematics and code and performed internal reviews. We invite scrutiny. There is no outside validation, formal verification or claim of priority. [AI contributions](AI-ASSISTANCE.md) · [Provenance and corrections](PROVENANCE.md)

**[Read the proof](proof/README.md)** &nbsp; · &nbsp; **[Run a check](checks/README.md)** &nbsp; · &nbsp; **[Challenge the argument](#where-to-challenge-the-argument)**

## Can three successes be worth more than three times one?

**Yes, for a particular way of processing amplitude-damping
outputs.** The first 13 digits after the decimal point agree.
The distinction is small enough to disappear when the results
are rounded, yet it rules out an exact upper bound.

Alice sends two excitations among five sites. She keeps a
quantum label for the pair. Bob counts how many survive
without reading their positions. Save the blocks with one
survivor. Alice can divide the sites into two parts with one
of her excitations on each side. Bob can announce the side
of his survivor while keeping its position coherent.

On three saved blocks Alice first reports the outcome of a
filter that changes the weights of the occupied pairs. Bob
assigns site marks +1, −1, 0, 0, 0 in the announced coordinates.
He sends a nearly random bit whose bias is proportional to the
product of the three survivor marks. Alice uses that bit when
choosing her divisions. [Here is the complete protocol](damping/gain.md),
including what both labs do on the other outcomes.

| On three one-survivor blocks | Ebits |
| --- | ---: |
| Best separate crossing strategy | 3.87744375108173427218 |
| Joint strategy with feedback | 3.87744375108178208200 |
| Difference | $`4.78098169\cdot10^{-14}`$ |

[Check the sign](checks/README.md#a-small-positive-difference)
with integer arithmetic. The improvement is far too small to
beat the usual [three-rail benchmark](damping/README.md#two-regimes-of-survival)
at high loss. The physical lesson is that a reply can preserve
more entanglement than any early choice of these divisions,
even allowing a joint distillation step in both cases.

* [Why three?](damping/variation.md) In a quadratic expansion
  at a balanced cut, only one kind of three-way interaction
  can give a positive term. The answer changes if Alice
  skips the initial preparation.
* [Can a stronger test do better?](damping/binary.md) Varying
  only the strength of Bob's signed product test, we bound the
  best possible gain below
  $`4.7813\cdot10^{-14}`$ ebits per triple, allowing any initial
  weights and every crossing reply.
* [Can timing mislead?](damping/timing.md) On two successes,
  skipping a costly test beats waiting for its answer.
  [Ambiguous replies](damping/ambiguity.md) show what a
  fixed prior and receiver measurement can miss.

[What changed in this revision](PROVENANCE.md#a-gain-from-three-successes)
· [The remaining high-loss question](damping/README.md#three-successes-on-five-sites)

## What the earlier bounds allow

Both experiments use ordinary local operations and classical
communication (LOCC). If survival is $`v`$, the direct five-site
method needs more than $`5\log_2(3)/2=3.96240625\ldots`$ ebits
per triple to improve the coefficient of $`v`$ at zero.
The [ordered upper bound](damping/triple.md) is 3.961821
rounded up for positive reverse coherent information with
orthogonal accumulated receiver columns. The crossing
readout realizes its rate by that score.
[A separable instrument](damping/triple.md#the-complete-list)
without a local ordering requirement reaches 3.965084 rounded.
That list alone supplies no LOCC implementation.
[The general two-way rate](damping/README.md) remains open.

## Other results on amplitude damping

* Through half survival, [four block sizes](damping/interval.md)
  give the optimum for uniform fixed-weight inputs with
  an announced count and one direction of messages per group.
  At half survival the best such rate is about 0.274391
  ebits per use. A [two-way code](damping/parity.md)
  exceeds 0.306301.
* After [one particular bit](damping/halves.md), a [local
  decoder](damping/local.md) improves the yield on those
  measured states. For a [range of target ranks](damping/seven.md)
  two larger operation classes have different optima on
  every finite bank. The result does not separate their
  asymptotic rates.
* On the full channel we find the [exact rate with two
  stronger forms of assistance](damping/README.md#what-additional-coordination-would-buy)
  and an [exponential upper bound](damping/exponent.md)
  valid even with ordinary feedback. At half survival any
  attempt to make 126 Bell pairs with 252 calls has target
  overlap below 0.000599.

### Can unequal weights beat three rails?

[Unequal filters on the original eight-site pair](damping/unequal.md)
cannot beat three rails with positive reverse information
and diagonal accumulated receiver effects. A [coherent
comparison](damping/merge.md) exposes a limit of that proof.

## Why the answer is surprising

An adaptive protocol can use earlier successes and failures to decide what to send next. In our construction for reproducing the rate with a fixed input, the two laboratories restore a coherent quantum label from an ordinary random sample. The obvious matrix solution acts on both labs at once. It could use as much entanglement as the protocol creates.

[The key cancellation](proof/finite.md#the-absolute-rotations-cancel) lets the labs implement only small relative rotations. [The conversion](proof/conversion.md) accounts for every failure and the additional Bell pairs. It preserves the correlations with a reference for the specified experiment. This still leaves a hard optimization over two-way state distillation.

For one continuous reading copy, open [reading.html](reading.html), choose **Download raw file** on GitHub, and open the saved file in a current browser. The equations work offline. The [Markdown chapters](proof/README.md#reading-order-and-dependencies) can be read directly here.

## Try to catch a mistake

From the repository root, with Python, NumPy and the standard `lzma` module available, run

```sh
python3 -B checks/replay.py
```

In the [three-site example](proof/experiment.md#a-small-rejection-with-no-floating-point-premise), cutting off small singular values changes one observable by about **0.028**. With a tolerance of 0.05 it looks fine. The full state changes by **0.074** in trace norm and fails. The replay includes both that failure and checks of the repair.

## What else is in this edition?

| Result | Evidence and limit |
| --- | --- |
| [Four rotations](proof/tangent.md) | A computer-assisted bound below 0.016 full trace error at every block length for a specified qutrit example. The general proof has a separate vanishing-error argument. |
| [Entanglement cost](proof/cost.md) | Square-root growth can be necessary at fixed accuracy when the sampled block is supplied. [Two examples](proof/coefficient.md) also have an exact leading coefficient at vanishing error. |
| [Amplitude damping at half survival](damping/parity.md) | A direct code gives more than **0.3063014185 ebits per use** by preserving a hidden count. The replay checks a full 252-use policy. |
| [When almost nothing survives](damping/vacuum.md) | A sharp bound for a class of receiver measurements followed by reverse hashing. Whether any two-way protocol beats three rails to first order remains open. |
| [Pooling rare successes](damping/pool.md) | On two eight-site successes a single joint diagonal receiver message cannot beat three rails to first order with the stated hashing rule. The result includes soft weights and a reply. |
| [After a partition](damping/continuation.md) | For those same pairs, if Bob projects the 64 survivor pairs into at least nine nonempty groups after Alice’s message, even unrestricted joint distillation afterward cannot reach the threshold. |

## Where to challenge the argument

* Can a shared clock frequency leave a residual correlation after the [common rotations cancel](proof/finite.md#the-absolute-rotations-cancel)? Check the returned auxiliary registers as well as the signal.
* Does [replacing calls from last to first](proof/conversion.md#one-threshold-and-the-last-to-first-argument) preserve the ideal reference and the promised input on every replacement?
* Can a receiver with measurements spanning many surviving excitations beat the [high-loss bound for small blocks](damping/vacuum.md)? The [finite test](damping/README.md#how-narrow-is-that-finite-test) has a very narrow useful range.
* Can an ordered protocol retain enough of the [three-signal
  advantage](damping/triple.md#the-complete-list) with both
  laboratories merging labels? A [complete counterexample](damping/coherent.md)
  defeats one proposed correction. A different cut detects it.
* Can an intermediate Alice reply save more information about
  the [lost sites](damping/rotation.md#ordered-probabilities-and-clipping)
  than it reveals about Bob’s surviving state?
* Can a local protocol keep enough [interference](damping/phase.md) without paying too much on the other outcomes? Check [what a different threshold rules out](damping/cancellation.md).
* A [cycle on three successes](damping/gain.md) now improves
  on independent processing. Can a different joint report
  give a substantially larger gain? Test it against the
  [weak-measurement comparison](damping/variation.md) and
  [the acyclic bound](damping/acyclic.md).
* Can the two laboratories achieve [perfect rank six](damping/ranks.md) after the first bit with local decisions alone? What if the receiver can merge labels coherently?
* Can a protocol beat three rails while meeting both the [communication cost](damping/weighted.md) and the [column overlap requirement](damping/coherence.md)? A negative contribution to the [test on impossible inputs](damping/signs.md) is necessary and can occur even in a lower-rate operation.
* Does the [separable construction](damping/sector.md#select-distinct-words-without-overspending-any-profile) leave room to complete every impossible input? Try the [short check](checks/sectors.py) before testing larger examples.

To report a discrepancy, open a GitHub issue with the revision, chapter and equation or the command, expected result and actual output. A small example or a reference to earlier work is especially useful.

[Prior work](REFERENCES.md) · [How to cite this revision](PROVENANCE.md#citing-and-correcting-a-revision) · [Rebuild the reading copy](checks/README.md#reading-copy)
