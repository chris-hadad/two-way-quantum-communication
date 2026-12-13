# Two-way quantum communication from one optimized probe

Can a sender generate entanglement faster by adjusting each channel input to earlier messages from the receiver?

**Our proof gives a negative answer** for finite-dimensional memoryless channels with free two-way classical communication and no initially shared entanglement. Alice can approach capacity by preparing the same optimized pair of systems each time, keeping one and sending the other. The labs may still need to distill arbitrarily many outputs together.

**13 December 2026 UTC · Internal research results.** Chris Hadad directed this work. AI systems developed the mathematics and code and performed internal reviews. We invite scrutiny. There is no outside validation, formal verification or claim of priority. [AI contributions](AI-ASSISTANCE.md) · [Provenance and corrections](PROVENANCE.md)

**[Read the proof](proof/README.md)** &nbsp; · &nbsp; **[Run a check](checks/README.md)** &nbsp; · &nbsp; **[Challenge the argument](#where-to-challenge-the-argument)**

## New results on amplitude damping

How much does it matter that the laboratories must make their
decisions locally? For a relaxing qubit we obtain the
[exact rate under two stronger rules](damping/README.md#what-additional-coordination-would-buy)
and an [exponential bound](damping/exponent.md) that applies even
with ordinary feedback. At half survival, an attempt to make
126 Bell pairs with 252 calls has overlap with the target below
**0.000599**. This is an upper limit on every such attempt, including
all failures.

[Two small blocks with one survivor each](damping/finite.md)
show the distinction. They supply one perfect Bell pair under
separable operations. Any
protocol confined to local operations and classical communication
(LOCC) has a positive error floor for this conversion. The
**LOCC capacity of this channel remains open**. [What was checked
and what changed](PROVENANCE.md#results-on-amplitude-damping)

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
* Can a receiver gain by [returning to the same pair](damping/stream.md#what-a-revisit-must-change) after Alice's response? A complete list of product projections can cross the threshold, but their order of execution matters.
* Does the [separable construction](damping/sector.md#select-distinct-words-without-overspending-any-profile) leave room to complete every impossible input? Try the [short check](checks/sectors.py) before testing larger examples.

To report a discrepancy, open a GitHub issue with the revision, chapter and equation or the command, expected result and actual output. A small example or a reference to earlier work is especially useful.

[Prior work](REFERENCES.md) · [How to cite this revision](PROVENANCE.md#citing-and-correcting-a-revision) · [Rebuild the reading copy](checks/README.md#reading-copy)
