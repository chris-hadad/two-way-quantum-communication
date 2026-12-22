# Four answers fall short at every length

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

A fourth answer really can help. On one [four-block input](error-directions.md)
it adds exactly one eighth of an ebit to the best result with
three answers. Could it be enough to match the leading rate of
sending a qutrit over three rails, if we could redesign the
input and use as many blocks as we wanted?

**No, in this measurement order.** In each saved five-site block
one of two excitations has survived. Alice retains the occupied
pair, Bob the survivor and the environment the loss. Bob reports
once on the entire word of survivors. Alice then announces cuts
separating the occupied pairs. Allow arbitrary joint preparation,
overlapping probabilities for the answers, either cut shape at
each site and a joint stochastic reply to each answer. Each
announcement uses a single positive diagonal square root in the
specified basis. After [the local readouts](counted.md) the labs
may distill jointly. The [proof](../paper/record.pdf) is
computer-assisted.

## The cost per saved block

At one announced preparation let A denote the pairs, X the survivors,
E the losses, S the first answer and R the reply. Orient each pair
independently with a fair coin given A. Write $`b_s(x)`$ for the
first likelihoods, summing to one at every word, even an impossible
word. With natural logarithms the yield Y and deficit satisfy

```math
 \begin{gathered}
 Y=H(X\mid E,S,R), \\
 \Delta=n\ln(5/2)-Y>.000781n.
 \end{gathered}
```

The inequality holds for at most four first answers and every
positive length n. The extended record proves it through **six**
with *any finite first alphabet*.

| Saved blocks | Restriction sufficient for the inequality | Proof in the extended record |
| --- | --- | --- |
| 1–6 | Any finite alphabet | The loss test in Appendix R, using the line masses from M |
| 7 | Four first labels | The four columns in R |
| 8, 10, 12 | Sum of likelihood maxima at most four | Two copies in S and a common size in T |
| 9, 11 | Four first labels | S, U and V, including the common prior |
| 13–21 | Four first labels | [Shared projections](shared-edges.md) in N and O |
| 22 onward | Four first labels | [Competition on one word](competing-answers.md) in K |

The sum is $`J=\sum_s\max_x b_s(x)`$ over the full word alphabet.
At 29 and from 31 onward $`J\le4.0001`$ suffices. For example, an
independent uniform report on a thousand labels has J equal to
one. The proofs in the record at seven, nine and eleven count
actual labels. Bounds on J alone there have [different thresholds](four-answers.md#which-lengths-are-covered).

In ebits per saved flag the bound is
$`y=Y/(n\ln 2)<1.320801351`$. A leading tie needs
$`5\log_2(3)/6>1.32080208`$. In the [two channel
constructions](experiment.md) the respective coefficients of
survival are bounded by

```math
 \begin{gathered}
 \frac{2y}{5}<.528320541, \\
 \frac{\log_2 3}{8}+\frac{y}{4}<.528320651.
 \end{gathered}
```

Three rails give $`\log_2(3)/3=.52832083357\ldots`$. Pool outcomes
at fixed survival before taking the small-survival limit. The
margin is uniform in the bank size, so it also applies to public
mixtures weighted by the number of flags used. At fixed positive
survival other counts can matter. The ordinary two-way capacity,
additional rounds and other measurements remain separate questions.

The [later seven-flag proof](noisy-seven.md) rules out a leading
tie in both constructions for any finite first alphabet. A tie
in this order would require at least eight saved blocks and at
least five first answers.

## One law under every reversal

For a possible first answer s, imagine drawing Alice's reply
using just the input pairs, before seeing which endpoints survived.
If her kernel is q and the pair law is p, this gives the
hypothetical reply probabilities and laws

```math
 \begin{gathered}
 \mu_s(r)Q_{s,r}(a)=p(a)q_s(r\mid a), \\
 \sum_r\mu_s(r)Q_{s,r}(a)=p(a).
 \end{gathered}
```

Keep a reply of positive hypothetical mass. On its support each
pair has one end on each side of the cut. Write i for a choice
of surviving side at every position. Before Bob's report all
$`2^n`$ choices are equally likely and the same Q applies to
every choice. Now weight by Bob's likelihood. The actual
probability of this cell is $`2^{-n}\mu_s(r)t_i`$ with
$`t_i=𝔼_Q b_s(X)`$ at this orientation. Its joint
posterior is proportional to $`Q(a)b_s(x)`$ if the weight is
positive. This is the law that determines the entropy. The
other orientations still start from the original Q.

### A letter that can be lost

At six flags, hold five letters of Bob's word fixed. Choose a
least likely letter for one answer along the remaining line.
Suppose it is site 4. At every survivor on the opposite side
of the cut we can test whether 4 was lost. In the entire box
before applying the likelihood, the probability of this loss
is exactly the probability that the corresponding pair contains
4. The conditional probability after seeing the survivor can
differ. Predicting the loss well has an information cost.

Appendix R charges the Bernoulli divergence of that test to
the dependence of X and E after the report and the price of
changing Q by the likelihood. The cost of making a letter
rare comes from another part of the deficit. Summing with
the reply weights brings us back to p at every answer. The
13,502 terminal regions of [the six-flag calculation](../checks/reversals/short/revsix.cpp)
cover a whole ordered simplex of five likelihoods, including
zeros. There is no need to count answer labels. For $`n\le6`$,

```math
 \Delta\ge\frac{1-e^{-.0062}}
 {1+1.05\cdot .0634/(.067n)}.
```

Dividing by n, the bound is smallest at six. Even there it
exceeds .000883 nats per flag. Earlier separate checks use
the small-length interpolation, [three flags](triple.md),
[four cuts](four-axis.md) and the [five-letter comparison](line-simplex.md).
For the whole collection it gives more than .005302707 nats
at six and more than .00515 at five. A useful check on the length limit is
$`(5/2)^6=244.140625<6\cdot40.7`$. At seven the analogous
line budget fails. We keep the excess where it can be positive
and price four columns of likelihoods together. The
[seven-flag bound](../checks/reversals/short/revcolumns.cpp)
is $`1.39\Delta>1.39\cdot .005467+.000006`$.

### Same names, different losses

At eight through twelve, take the vector of square roots of Q.
For each orientation write that vector as a matrix M with one
row per survivor and one column per loss. Let z be the square
root of the **actual** posterior distribution of the loss.
A large projection $`\Vert Mz\Vert^2`$ says the loss is nearly
independent of the survivor in a precise sense. We must allow
z to change as pairs reverse.

The proof uses two mathematical copies of the vector. Swap the
copies on any subset of endpoint registers. The swaps commute,
so there is one distribution of signs for all orientations.
For a chosen set of surviving registers the probability of an
odd number of negative signs there is half of one minus the
purity of their reduction. In particular a sufficiently impure
split rules out a large projection for *every* z. These copies
are a device for the proof. The protocol acquires no extra input.

At a position multiply its two endpoint signs. The resulting
whole-position swap is negative exactly when the signs differ.
Let U be the set of these positions and P the probability that
U is nonempty. A [consequence of linear entropy inequalities](../REFERENCES.md#how-large-can-a-single-pattern-be)
shows that any particular nonempty U with probability greater
than P/3 has size two. Both endpoint signs can be negative at
a position outside U.

Appendix S also keeps the parity on one set of endpoints.
A single joint choice of nonempty U and parity can leave half
the orientations untouched. The proof treats two positions
together in the difficult case. When both
sign tests are small, we compare the input with a product. Each
end gets one integer size, even when its probabilities are unequal
or some names are missing. Its size and the error in using it
have to work on every reversal. At twelve, one bound on the
sum of possible gains is 17.020 and another is 17.0248. They
apply to different replies. **Use the larger one.**

## A calculation that fails even on a product

Take independent pairs, each uniform across a fixed two-against-three
cut. Use the same cuts in every reply. Compute the parity of the
first two surviving sides and that of the next two. Report this
pair of bits with probability $`1-3/65536`$ and each other pair
with probability $`1/65536`$. All answers occur at every orientation.
Once the losses are known, so are the two parities. Nothing has
been gained. The true yield is $`n\ln(6)/2`$.

Try to prove the deficit by bounding each answer separately.
For j survivors on the larger sides and $`D=(5/2)^n`$, put

```math
 \begin{gathered}
 v_j=\frac{3^j2^{n-j}}{D},\quad \phi(v)=v e^{1-v}, \\
 c_j=4(1-3/65536)2^{-n}\binom nj.
 \end{gathered}
```

Use a common multiplier $`\lambda>0`$ and fee
$`h+\ln\lambda`$ as in Appendix U. Bounding every $`t_i`$
on the refund side by its answer's maximum gives only the
following lower estimate of the deficit.

```math
 h+1-\lambda+\ln\lambda-
 \sum_j c_j [h+\ln\phi(\lambda v_j)]_+.
```

Pick weights $`0\le w_j\le c_j`$ with
$`\sum_j w_j=\sum_j w_j v_j=1`$. In the term being subtracted
replace c by w and drop the positive part. The resulting
**upper** bound on the estimate is $`-\sum_j w_j\ln v_j`$.
Both parameters cancel. At nine put all the weight on ranks
4 and 5. The weight on 4 is $`37531/663552`$. At eleven put
$`w_6=c_6`$ and solve the two equations on ranks 5 and 7.

| Length | Ceiling on that estimate | Required strict bound |
| --- | ---: | ---: |
| 9 | below .00390 | .007029 |
| 11 | below .00828 | .008591 |

The failed test used the exact probabilities and loss projections.
In this example the four values of $`t_i`$ add to one at each
orientation. With different cuts we cannot assume that. What
still adds to one is the set of likelihoods on the **same word**.

## Paying once for each word

For the two odd lengths we use both the initial preparation
and the final word. A balanced cut has three names on its
large side. Under a uniform word a letter lies there with
probability 3/5. At a reply using that cut, a fresh orientation
of a crossing pair puts the survivor there with probability
1/2. If too many replies at one answer use the same cuts,
their mixture departs detectably from the uniform word law.
But the deficit already pays for this departure.

For example, at nine flags one vector of nine balanced cuts
cannot have hypothetical mass .488 or more at one answer
if $`\Delta\le .007029`$. The [count comparison](../checks/reversals/words/verify.py)
would charge more than .0070379 nats in the prior alone.
This limits how often the most costly sets of words can
appear. Appendices U and V also retain negative charges on
some of the other words. A mixture used to price one reply
is fixed for that whole reply.

At nine we can share an extra saving across pairs of adjacent
orientations. A weight used on one pair draws on **both**
ends. The sum of these weights at each orientation must be
at most one. [The edge check](../checks/reversals/scales/edge.py)
tests the scalar inequality. The [complete count](../checks/reversals/odd/verify.py)
checks the use of that inequality in 218 parts of the proof.

The final estimate has the form $`\Delta\ge H-T/2^n`$ when
the prior alone has not already excluded a tie. Here H is the
fee and T includes all four labels with their reply weights.

| Length | H | Upper bound on T | Must be below |
| --- | ---: | ---: | ---: |
| 9 | .035 | 14.319740194675 | 14.321152 |
| 11 | .036 | 56.128129974835 | 56.133632 |

## Reproduce or challenge the calculation

Start with a short group, then use the complete comparison.

```sh
python3 -IBS checks/reversals.py controls
python3 -IBS checks/reversals.py words
python3 -IBS checks/reversals.py
```

The [program guide](../checks/README.md#six-flags-and-the-last-four-answer-cases)
identifies inputs and partial runs. This checks the new finite
comparisons. The [extended run](../paper/record.md#reproduce-the-extended-record)
also covers the earlier lengths. The state-to-entropy argument,
the inequalities between the numerical tests and the physical
protocol, and the infinite tail all require reading the proofs.

A useful challenge is to keep one pair law but let the posterior
loss direction change on an entire square of orientations.
Can any step in passing from the four actual directions to the
common choices of sizes charge the same error twice? Can a
**fifth** answer or a larger alphabet reach the leading target
at eight flags or beyond?
