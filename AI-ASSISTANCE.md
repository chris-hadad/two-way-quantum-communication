# How this research was made

**Updated 13 December 2026 UTC.** Chris Hadad directs this
project. AI systems developed most of the mathematical arguments
and wrote the verification software and exposition. That contribution
includes posing intermediate questions, finding constructions,
trying counterexamples, checking calculations, reviewing proofs
and making corrections. The [contribution map](PROVENANCE.md)
identifies what happened for each result.

## Human direction

Chris commissioned a comparison of research questions and chose
the audit of the optimized-input claim as the first priority.
He selected amplitude damping as the physical test, asked for a
sustained attempt at the hard proof with independent checks, and
set the standards for a reproducible public record. He decided
which research environments to use, which resources to make
available and what may be shared.

These are research direction and editorial decisions. We have
no record of independent human verification of the proofs.
Maintaining the repository does not by itself certify its claims.

## AI research and review

The work was developed in Codex. The main research sessions that
produced the qualitative argument, finite construction and physical
tests used GPT-6.3 Astra. Other Codex contexts tackled mathematical
subproblems, tested adverse cases and reviewed proposed results.
Fresh GPT-6.3 Astra contexts reconstructed key claims from the
problem and physical inputs. GPT-6.2 Sol also helped prepare the
public verification programs. The recorded model names identify
the systems used. They do not imply endorsement by their developer.

Separate contexts do different jobs.

* A **reconstruction** gets the problem and the allowed operations.
  We withhold the existing solution and programs and keep the new
  answer fixed before comparing it. For a specific protocol the
  physical measurements themselves must be given. That checks what
  those measurements achieve. It does not independently discover
  the same protocol.
* A **review** gets the proposed proof, code and relevant evidence.
  It can challenge a hidden assumption or a missing cost. It is
  already exposed to the proposed solution.
* A **replay** executes actual programs. The integer certificates
  and numerical experiments have different limits, described in
  [the checks](checks/README.md). A replay can reproduce a shared
  mistake in the model.

The independent readings were separate attempts within the same
model family. They shared background training, the stated physical
model and some mathematical tools. Different derivations can still
share a mistaken assumption. These are internal checks. No outside
specialist review, independent experimental realization, proof
assistant certification or literature priority certification is
claimed.

## The amplitude-damping update

The [new calculations](PROVENANCE.md#results-on-amplitude-damping)
were developed in Codex using GPT-6.3 Astra. Separate contexts
investigated constructions and bounds. Six fresh mathematical
attempts addressed the paired states, general separable distillation,
the strong converse, the small Bell pair, receiver partitions
and nonuniform weights. They received physical rules and questions,
without the proposed answers or programs. The resulting derivations
were then compared. Some suggested new problems for the main
investigator. Several bounds differ in their constants.
The public chapters give the selected proofs and reproducible
checks, including two routes to the exponent.

A different Astra context reviewed the integrated science.
A separate reader examined the public edition. These are all
internal AI checks. The original question of what ordinary
separated laboratories can achieve remains open for this channel.

## Returning to a pair

In the next [feedback study](PROVENANCE.md#returning-to-the-same-signals),
the main Codex investigation and two separate GPT-6.3 Astra
researchers developed and tested local constructions and bounds.
Eight fresh contexts in that model family received physical
inputs and questions. They worked without the proposed solutions
or checkers. Some recovered exact rates and matrices, others
reached narrower conclusions. In particular the fresh attempt at
the unrestricted sequence of flat receiver decisions stopped
at a weaker bound. The numerical certificate for that theorem
uses two programs by the same investigator.

The integrated science and this edition have separate internal
reviews. No human referee or laboratory implementation is
claimed. The distinction between local operations, a complete
list of product operators and a channel subject to a partial
transpose condition is central to interpreting these results.

## Counts, messages and coherent decoding

For the [next study](PROVENANCE.md#counts-messages-and-coherent-decoders)
Chris continued the physical investigation and the practice
of publishing reproducible work for scrutiny. Codex on GPT-6.3
Astra developed the mathematics, tests and explanatory material.
The main investigation included two parallel attempts, one at
a local decoder and the other at a bound on all product maps.

Fourteen additional Astra contexts were given physical questions,
specific experiments or self-contained mathematical statements
without the proposed answers or scripts. Their contributions
include a second construction, a second proof of the first
three-rail crossover, the polynomial argument for many copies,
the coherent extension to a second receiver, a sharp binary
inequality and a stronger estimate for compressed memories.
Several final results combine ideas from those attempts with
the main derivation. They share the same model family. We
distinguish those contributions from the subsequent internal
review of the integrated arguments and the separate review
of this edition.


## Unequal weights on two successes

The [fourth damping edition](PROVENANCE.md#unequal-weights-and-interference)
addresses a question posed in the previous revision. Chris
selected the objective and the standard for releasing work
in progress. Codex developed the weighted comparison,
counterexamples, proofs and computational checks. The
mathematical work ran on GPT-6.3 Astra. GPT-6.2 Sol
assisted with preparing and comparing check programs.

Nine fresh Astra contexts addressed the original channel
question or specific subproblems without the corresponding
solutions or checkers. The two original-input investigations
found important controls but did not resolve the whole
weighted question. For the decisive graph comparison a
separate researcher received the inequality and its numeric
parameters. That researcher found a sharper constant and
the equality case. A further implementation check had the
first proof text, without the program. These distinctions
matter when judging how independent the evidence is.

A fresh Astra context reviewed the integrated science
after the reconstructions. The full public repository has
a separate internal reader. The mathematical claims remain
open to challenge. None has been formally certified here
or reviewed by an external referee.

## What changed under scrutiny

The initial routing argument needed a tighter error budget when
passing from a marginal to a purification. A direct singular-value
cutoff then gave a false impression of success when judged by a
single observable. A finite clock and a separate short circuit
addressed different parts of that problem. A later review found a
sign error in a Pauli observable. The [dated record](PROVENANCE.md#corrections-and-rejected-claims)
explains what those changes affected and how to test them.

The public files contain the mathematical statements, arguments,
inputs and executable checks selected for inspection. They omit
internal working conversations, trial prompts, model session
records, unused search branches and machine-specific logs. No
outside researcher is represented as an author, reviewer or
endorser of these results. The [references](REFERENCES.md)
describe contributions from the literature.
