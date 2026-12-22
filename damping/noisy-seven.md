# Seven saved blocks, any finite first report

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#any-finite-report-at-seven)

For a test starting at the next length see the
[sum of RMS norms](rms.md). It excludes a bounded class of
likelihoods at any length from eight and leaves the general
eight-block case open.

Bob is allowed to describe all seven surviving sites at once. His
answer can be noisy, with as many different outcomes as he likes.
Can Alice use that information to choose seven separating cuts
and match the leading rate of three rails?

**No, in the order below.** The answer holds even if Alice can
redesign the whole input distribution. The proof uses all five
site names at a time and a numerical check in four real dimensions.
There is no enumeration of large alphabets.

[What can go wrong in one block](#where-a-false-gain-comes-from)
· [Proof](noisy-lines.md)
· [Reproduce the numbers](../checks/README.md#any-finite-report-at-seven)
· [Earlier results by length](reversals.md)

## The comparison

A qubit survives amplitude damping with probability $`v`$ when
sent in its excited state. Alice sends a coherent superposition
of the ten ways to put two excitations on five sites, keeping an
orthogonal label of the pair. Bob measures just the number that
arrived. A **saved block**, also called a flag, is one where
exactly one arrived. Its purification is

```math
 \frac{1}{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Neither laboratory has access to the lost site e. Save seven
blocks. Use the following operations.

1. At each announced preparation Alice can give the seven
   unordered pairs A an arbitrary joint law p in the squared
   amplitudes. A [public permutation filter](counted.md#what-each-lab-can-do)
   does this without rejection. Given A, the assignments of
   survivor X and loss E have equal amplitudes over all 128
   orientations.
2. Bob reports S from X with any finite stochastic rule.
   Equivalently his choice is a list of nonnegative functions
   $`b_s(x)`$ summing to one at **each of 78,125 words**.
   Include even words the preparation never uses.
3. Alice replies R from A and S. At each position she announces
   a cut separating the two occupied sites. She can split the
   five sites one against four or two against three. Her probability
   distribution on the seven cuts can be joint. It cannot depend
   separately on the orientations at fixed A and S.
4. Each actual measurement outcome uses one positive diagonal
   square root of its probability in the indicated basis.
   Bob announces which side survived at each position and Alice
   recovers and announces the opposite names. The laboratories
   may then distill collectively by local operations and free
   classical communication. They have no shared entanglement
   initially.

**Theorem.** At any such preparation, in nats per seven saved
blocks, the yield Y on repetition satisfies

```math
 \begin{gathered}
 Y=H(X\mid E,S,R), \\
 \Delta=7\ln(5/2)-Y>0.00546709.
 \end{gathered}
```

To tie either [leading coefficient](#back-to-channel-uses),
the deficit could be at most 0.005463439222 nats. The estimates
hold uniformly, including over preparations and instruments
that change with survival. See the [continuous proof](noisy-lines.md)
for the tighter numbers and all numerical assumptions.

Together with the [proof through six](reversals.md#a-letter-that-can-be-lost)
and the [four-answer theorem](reversals.md), a tie now needs
**at least eight flags and at least five possible first answers**.
Whether any number suffices is open. This result concerns two
specified uses of the measured state. The ordinary two-way
capacity of the amplitude-damping channel remains open.

## Where a false gain comes from

Try one block first. Suppose Bob's report has ten possible
values, one for each pair of sites. With weight two thirds use
the uniform distribution over pairs containing his survivor.
With weight one third use the uniform distribution on all ten.
This specifies one measurement. For example, at survivor 0
the reported pair 03 has probability 1/5, and 13 has probability
1/30. All ten outcomes are possible.

If exactly one of Alice's occupied sites is in the reported
pair, she isolates **the other occupied site**. Otherwise
she isolates either occupied site with equal probability.
She announces the isolated name. Perform the side and
opposite-name readouts as above.

| What the laboratories actually do | Ebits per saved block |
| --- | ---: |
| Measure, use and retain the report | 0.904308 |
| Measure and use it, then discard every copy | 0.477391 |
| Make no first report and use the averaged reply | 1 |

Simply pooling probabilities over the report would give
**1.50 bits** of diagonal entropy. That would appear to beat
even the ceiling of $`\log_2(5/2)`$. The calculation has
discarded the mixed-state entropy and also let Alice keep
a response that depends on the missing measurement.

Here is the entire calculation. Use noise weight $`d`$ in
place of the one third above. Let a and b be the report
probabilities according as the pair does or does not contain
the survivor,

```math
 a=(5-3d)/20,\qquad b=d/10,\qquad 4a+6b=1.
```

If Alice isolates the survivor, its name is public and there is
no gain. Suppose instead she isolates the lost name e. Given e
the survivor was originally uniform on the other four names.

* Six reported pairs avoid e. Omitting the common factor of
  one quarter, each gives the four weights $`a,a,b/2,b/2`$.
  The two entries a are on the reported pair.
* Four reported pairs contain e. In each, just the other
  reported name has positive weight, equal to $`a/2`$ in
  the same units.

Consequently the probability of isolating the loss is
$`r=(7-3d)/8`$. With the report retained only the six
first rows pay. The yield, with binary entropy h in bits, is

```math
 \frac{3(2a+b)}{2}\left[1+h\left(\frac{b}{2a+b}\right)\right].
```

Erasure leaves a mixture of the fine states. In the matching
basis of the four possible survivors, sum the outer products
of the amplitude vectors. Before division by r the diagonal is
$`r/4`$ and every off-diagonal is $`c/4`$, where

```math
 c=a+b/2+4\sqrt{ab/2}.
```

Indeed one of the six pairs contains both names, one contains
neither and four contain just one. The normalized eigenvalues are
$`(r+3c)/(4r)`$ once and $`(r-c)/(4r)`$ three times. Subtract
their entropy from two bits and multiply by r. This is exact.
The [hashing inequality](https://arxiv.org/pdf/quant-ph/0306078#page=7)
attains it on these maximally correlated states. Comparing to
their separable diagonals gives the same upper bound by relative
entropy. Dropping the entropy subtraction would give the fictitious
$`2r`$.

Finally, if Bob never measures the report, average the old reply
at a fixed occupied pair under its two fair orientations and
their respective report probabilities. By symmetry Alice isolates
each endpoint with probability one half. A single square root for
each of these two outcomes keeps a pure uniform row of four names
half the time. This gives exactly one ebit. At the original noise
level, Alice isolated the loss three quarters of the time. No
rule on her pair alone can do that.

The distinction persists on seven independent copies, since
the states factor given the retained records and the attainable
and upper scores add. Try the [one-block calculation](../checks/seven/example.py)
with just standard-library Python.

```sh
python3 -IBS checks/seven/example.py
```

## Why seven needs another argument

The [earlier proof at seven](reversals.md) allowed four first
answers. It limited how much four separate answers could cost
on the same set of words. With more answers that sum can grow.
Even a calculation on a single line of five names has two
competing requirements.

Imagine a likelihood constant on two names and zero elsewhere.
A reply that keeps those names on the same side can leave both
names equally likely and give the other side no credit at all.
An argument using the likelihoods alone has to price that case.
For four equally likely names the obstruction is different.
A single cut can keep **all four** together by isolating the
missing fifth name. In that case the missing name must belong
to the original pair, even if it would never trigger Bob's answer
as a survivor.

[The proof](noisy-lines.md#the-two-competing-profiles) exhibits
two incompatible demands on a common coefficient. We let it
vary across answers, but arrange for its weighted mean to agree
at **each physical site name**. Across different positions we
assign one further adjustment to the whole survivor word. That
lets us use the cost of predicting a loss without counting the
same evidence again on another line. Both adjustments use the
normalization of Bob's actual measurement, even at zero entries.

## Back to channel uses

Write $`y=Y/(7\ln 2)`$ for the yield in ebits per flag. The
[direct and split rates](counted.md#two-normalizations) per
channel use are

```math
 \begin{aligned}
 R_5(v)&=\frac{2v(1-v)y+v^2\log_2 10}{5},\\
 R_8(v)&=\frac{v(1-v)^2}{8}\,[\log_2 3+2y].
 \end{aligned}
```

The first keeps the rank-ten outcome when both excitations arrive.
The second uses the one-count branch of an eight-site input with
three excitations. It yields a perfect qutrit one third of the
time and the five-site flag two thirds of the time on that branch.
Hold survival fixed, pool many independent parent blocks, group
the flags into sevens and take the concentration limit with
backoff before taking the low-survival limit. The
[readout and error accounting](counted.md#what-repetition-costs)
includes shortages and failed outputs.

At seven flags the bound gives $`y < 1.320801331`$ using the
unrounded deficit in the [last step](noisy-lines.md#the-last-average).
The two coefficients of v are below **0.528320533** and
**0.528320646**, respectively. The [three-rail code](https://arxiv.org/html/2410.22295v2#S2.SS2)
gives **0.52832083357…**. A gain at a fixed survival probability
from the two-count branch would answer a different question.

[Check the proof](noisy-lines.md) · [Run the certificate](../checks/README.md#any-finite-report-at-seven)
· [History and scope](../PROVENANCE.md#seven-saved-blocks)
