# What can a reply change?

[Research home](README.md) · [The five-step proof](proof/README.md#the-proof-in-five-steps) · [All chapters](contents.md)

Imagine two laboratories, Alice's and Bob's, connected by a noisy quantum channel. Alice can send a quantum system to Bob. Either lab can also send ordinary messages for free. They start with no shared entanglement.

## What are they counting?

A **Bell pair** is a pair of qubits in a particular entangled state, one qubit in each lab. The labs can spend a Bell pair and two ordinary bits to teleport a qubit. Sharing more reliable Bell pairs means being able to send more quantum information.

Count the Bell pairs the labs can share per use of the channel over a long run. The error on the **whole batch** has to go to zero. Every use counts, including failures. The best rate they can approach is called the two-way quantum capacity.

## Why bother choosing the input?

Suppose Alice has four levels available. The channel transmits levels 0 and 1 perfectly, including a quantum superposition of the two. Levels 2 and 3 are lost. Bob sees a flag when that happens.

* Probe all four levels equally, keeping a matching system in Alice's lab. On average the labs get **half a Bell pair per use**. Half the time they get an intact pair. The other half contributes nothing.
* Use just the two good levels to send half of a Bell pair. They get **one pair every time**.

This is [an example from Das, Bäuml and Horodecki](proof/reconstruction.md#why-optimizing-matters). Our example of a good choice is easy because the reliable levels are known. What if Bob's messages could guide the next choice?

## Two uses of feedback

**Before the next input.** A lab might want to adapt every transmission. For a fixed channel that acts independently on each use, the [capacity proof](proof/README.md) says the labs can approach the same rate by repeating one carefully chosen probe. Alice keeps one part of each probe and sends the other.

**When processing the outputs.** The labs still get to compare notes and act on many saved systems together. This is called distillation. Discovering which transmissions succeeded can help. Measuring exactly what came through can also destroy entanglement they wanted to keep. The capacity formula leaves the difficulty of finding the best distillation procedure.

## Choose a question

* **Why does the proof work?** Start with [five steps](proof/README.md#the-proof-in-five-steps). In step three a tempting operation across the two labs could spend all the pairs they hope to produce.
* **Why worry about a whole batch?** [One example](proof/joint-simulation.md#lower-bound-and-an-exact-answer) makes every pair look good in isolation even when the joint state has a large error. [Check it with Python](checks/README.md#joint-error-at-exact-probe-supply).
* **What happens in a real noise model?** An excitation can decay on its way to Bob. [Amplitude damping](damping/README.md) shows how close lower and upper estimates can come without settling the answer.
* **Can measuring less help?** In [a particular sequence of measurements](damping/first-tests.md), Bob chooses what to reveal about the surviving sites. Those experiments have extra rules. Their limits need not hold for every protocol.

These arguments have had [internal, AI-assisted checks](AI-ASSISTANCE.md). A [specific objection](questions.md) is welcome.
