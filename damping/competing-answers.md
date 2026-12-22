# Four answers share one word

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

Can four-answer protocols match the leading high-loss rate of three
rails? Under the two measurements described below, they fall short
**at every length**. Alice may correlate the inputs across the entire
collection. Both laboratories may use stochastic rules. The
[short-length proofs](reversals.md) include the exclusion at six
flags with any finite first alphabet.

At 30 flags a calculation that lets each answer use the same
favorable events four times gives too weak an estimate. At 22
the hardest four alternatives are easy to describe. Flip one
bit, all the other bits, both, or neither. To handle this case,
keep one bit fixed while comparing the other 21. At
[13 through 21 flags](shared-edges.md) we transfer charges
between different orders on the same state. The [joint price
of two answers](shared-edges.md#at-thirteen-keep-the-two-refunds-together)
matters at thirteen. Another [test at 7 through 12](partial-words.md)
prices a first report that can be predicted on part of the word space.
The [survivor test](large-boxes.md) applies even if the winner
is different on every word. Other companion tests use
[dependence among the endpoints](rounded-masks.md) and
[the information in the first report](first-information.md).

[Read the theorem](../paper/record.pdf) · [Check the longer-length arithmetic](../checks/README.md#four-answers-on-one-word) · [Try to defeat the method](backward-prices.md)

## The result

One [saved flag](counted.md) is a five-site block where exactly one
of two excitations survives. After the public preparation let A be
the word of unordered occupied pairs, with any joint law. Given A,
independent fair orientations select the survivor X and loss E.
These describe probabilities in the original quantum state.

Bob announces S, with likelihoods $`b_s(x)`$ summing to one on every
word. Alice announces R, a joint choice of cuts separating every
pair. At each position she may split the five sites one against
four or two against three. Her conditional probabilities depend
on A and S and stay the same under every reversal of the pairs.
Both instruments use one positive diagonal square root per actual
outcome. All columns, even unused ones, must be complete.

The [physical credit](four-answers.md#count-everything-the-two-laboratories-learn)
on repetition is $`Y=H(X\mid E,S,R)`$ nats for a bank of n flags.
This counts every loss and allows collective distillation afterward.
Neither laboratory observes a copy of the environment.

**Theorem 6 of the [record](../paper/record.md).** With at most
four possible values of S and any positive length n,

```math
 \Delta=n\ln(5/2)-Y>0.000781n.
```

Put $`y=Y/(n\ln 2)`$ in ebits per flag. The two leading coefficients
in the [channel constructions](counted.md#two-normalizations) satisfy

```math
 \frac{2y}{5}<0.528320541,\qquad
 \frac{\log_2 3}{8}+\frac{y}{4}<0.528320651.
```

Both are below $`\log_2(3)/3>0.5283208335`$. Count the number of
flags used when mixing covered lengths. Through six flags the
bound holds with any finite first alphabet. At eight, ten and twelve
it suffices to require $`J=\sum_s\max_x b_s(x)\le4`$.
At 29 and from 31 onward the sufficient threshold on J is 4.0001.
The proofs in the record at seven, nine and eleven count actual
labels. The [separate seven-flag proof](noisy-seven.md) rules out
a leading tie there for any finite first alphabet.
A leading tie in this order would require at least five actual
first answers and at least eight flags. Neither number is known
to suffice. The ordinary two-way capacity of the channel remains open.

## Two constraints from the same experiment

First keep a possible answer s and a separating reply r. Before
applying Bob's likelihood, the reply has mass and conditional law

```math
 \mu_s(r)=\sum_a p(a)q_s(r\mid a),\qquad
 Q(a)=\frac{p(a)q_s(r\mid a)}{\mu_s(r)}
```

whenever the mass is positive. Every orientation uses this
**same law Q**. A pattern i of survivor sides has probability
$`2^{-n}`$ at this stage. Its box contains all words of sites
on the selected sides. The opposite sides hold the lost names.

Take the square root of Q as a unit vector on the two lists
of endpoints. Each list has one endpoint per position, from
the larger or the smaller side. On the registers selected by i
project onto the uniform vectors. Write $`\xi_i`$ for the
squared norm after projection. All these tests commute. Each
register decomposes into its uniform direction and the
orthogonal complement.

Consider one component in the resulting orthogonal decomposition.
If a selected register points in a perpendicular direction,
the component fails the test. **At most one single reversal
can repair it.** All offending registers would have to be
removed at once. Thus the total possible increase over the
neighbors of i satisfies

```math
 \sum_{j\sim i}(\xi_j-\xi_i)_+\le 1-\xi_i .
```

This estimate concerns the actual vector on all endpoints,
including correlations across positions.

There is a second constraint, this time across answers.
At a fixed A draw one candidate reply for each answer,
using Alice's conditional rules. Use the same fair choices
of surviving endpoints for all four candidates. They specify
one word x. If $`R_s`$ is any nonnegative reward assigned to
the corresponding pattern at candidate s, then

```math
                  \sum_s b_s(x)R_s\le\max_s R_s.
```

This inequality can save much more than the margin needed for
a strict bound. It requires neither identical cuts nor a product
input. The fictitious replies are used only to estimate a cost.
They are never supplied to a laboratory.

## Which reward measures the loss?

Here is the link between the two observations. Put
$`D=(5/2)^n`$, choose $`\lambda>0`$ and write $`N=D/\lambda`$.
Within a box let $`t=𝔼_Q b_s(X)`$. At positive t put
$`P=Qb_s/t`$. Given a survivor x, let $`w_x`$ be the affinity
between the conditional loss law under Q and the actual
loss marginal under P. That is the inner product of their
entrywise square roots. Use normalized references on null cells.
Define

```math
 \begin{aligned}
 F(y)&=\exp(1-1/y^2),\qquad F(0)=0,\\
 K^*&=\frac1N\sum_x w_x^2 F\big(\sqrt{NQ_X(x)}\big),\\
 R&=[f+\lambda-1-\ln\lambda+\ln K^*]_+ .
 \end{aligned}
```

Use zero reward at zero $`K^*`$. The sum is over the box.
Appendices D and K give, after averaging the actual branches,

```math
            \Delta\ge f-𝔼\max_s R_s.
```

Two normalizations matter. The likelihoods sum to one at every
survivor word, so the uniform word charges in Appendix D add to one.
For each s, mixing the hypothetical laws over r gives back the same
pair prior p. This permits the common orientation comparison with
the factor t still present in the expectation. The inequality
with a fixed f is displayed above. At fixed $`\lambda`$ one may
choose f separately for an entire tuple before drawing the coins.
Then average $`f-\max_s R_s`$ together.

For a box of size B put $`A_*=B/N`$. A scalar upper bound
$`F(y)\le u y^2+c y+d`$ on the nonnegative axis, with
$`u,d\ge0`$, gives

```math
             K^*\le u+c\sqrt{A_*\xi_i}+d A_* .
```

For nonnegative c, keep the affinities and test the projected
vector against the square root of the true loss marginal.
For negative c, drop the affinities first and apply the triangle
inequality to the projected vector. The [scalar program](../checks/projections.py)
implements both signs. The [six-projection example](six-projections.md)
shows what can still be lost by looking at each box separately.

## How to check a length

In the longer-length arguments represent each answer by the coin
word that picks the smaller side everywhere. The distance from this
center counts the survivors on larger sides. Call a candidate balanced
when every cut has sizes two and three. The shorter lengths use the
arguments linked in the first rows.

| Flags | How the proof uses the constraints |
| --- | --- |
| 1–4 | Use the [integer support and table arguments](four-answers.md#which-lengths-are-covered). |
| 5, 6 | At five use the [first arbitrary-alphabet result](line-simplex.md). The [missing-letter prices](reversals.md) improve the bound at five and extend it to six. The [four-answer line prices](line-prices.md) give an earlier check at both lengths. |
| 7 | Use [four likelihood columns and count clipped boxes](reversals.md). |
| 8, 10, 12 | Use [reversals and a common size for each end of a pair](reversals.md). A bound of four on J suffices. |
| 9, 11 | Use [prices shared across replies and answers](reversals.md). Count words that are charged by competing labels. |
| 13–21 | [Use the shared projection field](shared-edges.md). Match all ordinary and marked directions, including the singleton cases. |
| 22 | Keep a bit fixed for one exceptional quartet and one triangle. For the triangle the fourth answer has a singleton cut. All 128 relative placements and signs enter the [shared payment](../checks/one_bit_slice.py). |
| 23 | Keep a common price over each interval of squared projections. Optimizing at the two endpoints separately can fail. The [controls](../checks/chord_tests.py) exhibit this already at three steps. |
| 24–26 | Use all six distances among the four centers. Where distances do not fix the counts of coordinate types, enumerate the remaining possibilities. |
| 27, 28, 30 | Use the shared orientations of two or three candidates. At 30 a [separate charge per answer](../checks/drift_controls.py) can grant incompatible uses of the same events. |
| 29 and 31 onward | One candidate at a time is enough. The [tail](../checks/drift_tail.py) ends in an elementary bound from 300 onward. |

As a concrete check on the last comparison at 22, take the first
three centers at distances 1, 21 and 22. The two nearby centers
agree on 21 ordinary positions. If t of those positions select
their larger side and the exceptional bit is j, the three ranks
are $`t+j,t+1-j,21-t+j`$. A useful cutoff can depend on
both t and j. Pay it once, then charge the positive part of
each reward above it. The same cutoff reduces the fourth
candidate's cost. With $`f=.077`$ and $`\lambda=.965`$ the
first three costs plus the cutoff total less than .0464835 nats.
The fourth costs less than .0133145, for a total below
$`f-22\cdot.000781=.059818`$.

The [backward calculation](backward-prices.md) shows why we needed
to change the order at 22. For a physical countertest try the
[seven- and 32-flag protocols](hidden-shift.md). At 32 a mean
log rank above the target coexists with an actual yield far below it.
