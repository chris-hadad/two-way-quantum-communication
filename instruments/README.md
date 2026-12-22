# Projective simulation of qubit instruments

[Research home](../README.md) · [Paper and citations](../paper/README.md#qubit-instruments) · [Run the checks](../checks/README.md#the-qubit-draft) · [Challenges](../questions.md#qubit-instruments)

A qubit instrument returns two things, a classical label and a quantum system. Can a simulator using a randomly chosen projective measurement of the input reproduce both? This question about measurement devices is separate from the channel capacity proof. It grew out of asking what must be preserved when simulating [the measurement of three survivors](../damping/weak-simulation.md).

Start with [the paper's example](../paper/qubit-instruments.md#try-the-example) or the [definition of the simulator](shared-choice.md#the-simulation-model). For the full argument follow the [replacement condition](shared-choice.md#a-replacement-for-the-missing-condition), [sharp bounds](sharp-bounds.md) and [equality cases](equality.md).

## Can a bit and a qubit hide a four-outcome measurement?

**Preprint · Draft 2 · [Projective simulation of qubit instruments and the limits of classical readout](../paper/qubit-instruments.pdf)**

Store the second bit in one of two pure qubit states. How far
apart can they be before a classical simulation fails?

* **One record for all questions.** Up to trace distance 1/2,
  one classical record can answer every later finite readout
  request. The exact cutoff for a single record remains open.
* **A new simulator for each question.** The sharp cutoff for
  matching every finite readout is about 0.712216. Above it, a
  binary measurement at one label and a three-outcome measurement
  at the other can expose the failure. See the
  [threshold proof](../paper/qubit-instruments.md#what-the-draft-adds).

Returning the qubit itself is harder. Even for arbitrarily close
distinct states in this family, simulation requires more than
16% input depolarization. The maximum visibility jumps to one
when the states coincide.

[Try the example](../paper/qubit-instruments.md) · [Editable source](../paper/qubit-instruments.typ)
· [Checks](../checks/README.md#the-qubit-draft) · [AI contributions](../AI-ASSISTANCE.md#the-qubit-draft)

### A test with two bits

Encode two tetrahedron vertices under each classical
label. A binary reading of the output qubit recovers a measurement
that no random projective measurement on the input can simulate.
[The example](shared-choice.md) passes every stated
rank condition in [Khandelwal and Tavakoli, Theorem 1](https://journals.aps.org/prl/pdf/10.1103/bhr5-g71p#page=3).
It gives a counterexample to the sufficiency direction of their
Theorem 2 under [their simulation rule](shared-choice.md#the-simulation-model).
The [preprint version](https://arxiv.org/html/2503.00956v2#S3)
also states the theorem. We give a [replacement condition](shared-choice.md#a-replacement-for-the-missing-condition)
and [sharp error bounds](sharp-bounds.md).

* [Try the four-label example at visibility 3/4](white-noise.md)
  · [Why the authors' Pauli thresholds survive](pauli.md)
  · [Run the checks](../checks/README.md#qubit-instruments)
