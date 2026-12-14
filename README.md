# Two-way quantum communication from one optimized probe

Can a sender generate entanglement faster by adjusting each channel input to earlier messages from the receiver?

**Our proof gives a negative answer** for finite-dimensional memoryless channels with free two-way classical communication and no initially shared entanglement. Alice can approach capacity by preparing the same optimized pair of systems each time, keeping one and sending the other. The labs may still need to distill arbitrarily many outputs together.

**14 December 2026 UTC · Seventh damping edition · Internal research results.** Chris Hadad directed this work. AI systems developed the mathematics and code and performed internal reviews. We invite scrutiny. There is no outside validation, formal verification or claim of priority. [AI contributions](AI-ASSISTANCE.md) · [Provenance and corrections](PROVENANCE.md)

**[Read the proof](proof/README.md)** &nbsp; · &nbsp; **[Run a check](checks/README.md)** &nbsp; · &nbsp; **[Challenge the argument](#where-to-challenge-the-argument)**

## Can the gain grow when the same signals are used twice?

**Yes, at a fixed weak measurement strength.** Suppose two
excitations travel on five sites. Bob counts survivors without
reading their locations. Save six blocks with one survivor each.
Now group the six in four ways.

| Test | Blocks used |
| --- | --- |
| First | 1, 2, 3 |
| Second | 1, 4, 5 |
| Third | 2, 4, 6 |
| Fourth | 3, 5, 6 |

At each block Bob marks two sites with opposite signs and
leaves the other three unmarked. He sends one noisy bit per
triple, with bias proportional to the product of its three
survivor marks. Alice uses the bits to
divide the five sites on each block, placing one occupied site
on each side. She can do this even though every block is in
two tests. We give a [complete protocol](damping/sharing.md)
and a [proof for arbitrarily large connected groups](damping/growth.md).

At strength 0.000008 per triple the four tests earn about
$`1.04\cdot10^{-14}`$ extra ebits per six above independent
crossing. This beats two disjoint signed tests at the same
individual strength. At its own better strength the
[disjoint example](damping/gain.md) earns about **nine
times that gain**. [Check the small differences](checks/README.md#sharing-signals).

**Can stronger versions beat three rails at high loss?**
A [bound at every strength](damping/overlap.md) rules that
out for the specified sign measurements on distinct triples
using each signal at most twice. It allows the marks to
differ between incidences, arbitrary stochastic combinations of the signs,
and collective distillation after the crossing reply. The
upper limit is below 1.32076 ebits per saved block. A win
requires more than 1.320802. The [general high-loss
question](damping/README.md#two-regimes-of-survival) remains open.

A [separable operation](damping/triple.md#the-complete-list)
can exceed the benchmark. Its complete list of product
operators does not specify an order of local decisions.

### Where the cost can hide

A preparation can look perfectly uniform on millions of
survivor coordinates and still conceal a choice that matters.
[An explicit coding argument](damping/hiding.md) shows how to
move almost the entire initial information cost to a later
stage. If the **whole** survivor word is exactly uniform,
a [sufficiently weak diagonal measurement](damping/radius.md)
by Bob followed by a crossing reply from Alice cannot improve
on independent crossing. The guaranteed range shrinks with
the number of signals.

[What changed](PROVENANCE.md#sharing-signals) · [The first
three-signal gain](damping/gain.md) · [When timing
misleads](damping/timing.md) · [What a separable operation
could do](damping/triple.md#the-complete-list)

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
* Can a more general receiver report evade both
  [orientation bounds](damping/overlap.md#the-necessary-comparison)?
  The [single sum](damping/sums.md) and a [product of
  overlapping tests](damping/growth.md) behave differently.
* Does the [uniform-survivor limit](damping/flat.md) extend to
  strong measurements? Check the full word distribution and
  the [delayed announcement](damping/hiding.md#where-the-cost-returns).

* Can the two laboratories achieve [perfect rank six](damping/ranks.md) after the first bit with local decisions alone? What if the receiver can merge labels coherently?
* Can a protocol beat three rails while meeting both the [communication cost](damping/weighted.md) and the [column overlap requirement](damping/coherence.md)? A negative contribution to the [test on impossible inputs](damping/signs.md) is necessary and can occur even in a lower-rate operation.
* Does the [separable construction](damping/sector.md#select-distinct-words-without-overspending-any-profile) leave room to complete every impossible input? Try the [short check](checks/sectors.py) before testing larger examples.

To report a discrepancy, open a GitHub issue with the revision, chapter and equation or the command, expected result and actual output. A small example or a reference to earlier work is especially useful.

[Prior work](REFERENCES.md) · [How to cite this revision](PROVENANCE.md#citing-and-correcting-a-revision) · [Rebuild the reading copy](checks/README.md#reading-copy)
