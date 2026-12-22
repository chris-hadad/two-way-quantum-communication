# What survives if the labs erase the answer?

[Research home](../README.md) · [Amplitude damping](README.md) · [Mixtures of two crossing designs](../contents.md#mixtures-of-two-crossing-designs) · [Checks](../checks/README.md#changing-the-preparation)

On the [ideal cycle](three-choices.md#attaining-the-price), Alice's
cut already identifies Bob's answer. We can erase the answer for
free. Now give every input word positive weight and make every
answer possible everywhere. The cut can leave two answers in doubt.
Erasing the answer costs about $`2.76\cdot10^{-7}`$ ebits per pair,
and the remaining yield still exceeds the [ceiling for a bit](bit-price.md).

| Experiment | Ebits per two saved blocks |
| --- | ---: |
| Ideal cycle | 2.21747003953640 |
| Trial with answers retained | 2.21746996403327 |
| Same trial with answers erased after both disclosures | 2.21746968783721 |
| One early choice with Bob's test compulsory | 1.89484958289380 |
| The same choice with Bob's test omitted | 2.02285939162328 |

These values are rounded down. The two early experiments use a
particular averaged reply. **Every** early choice, even with a
new preparation in the family, is [bounded above by 2.06290760](three-choices.md#silence-and-early-replies).
Logs here are base two.

## The trial in site coordinates

Keep the [six omissions and the three-answer rule](three-choices.md).
Use $`r_i=2/9,t_i=1/9`$, independent uniform names and a uniform
extra component of weight $`\delta=10^{-8}`$ on the 100 pair words.
Set $`\epsilon=10^{-7}`$.

* Bob's likelihood $`b_s(x)`$ is the ideal likelihood mixed with
  a uniform answer at weight $`\epsilon`$.
* On the main law Alice uses cut $`R_s`$ with weight $`1-\epsilon`$
  and $`R_{(s+1)\bmod 3}`$ with weight $`\epsilon`$.
* On the extra law for answers 0 and 1 she isolates the lesser site
  of each pair. For answer 2 she takes the lexicographically first
  separating two-site side other than 12 or 34 in each position.
  These digits are site names.

Let $`\pi(A)`$ be the total probability of a pair word. Its main
contribution is $`1-\delta`$ times the omission probability divided
by the product of the four occupied color sizes on a supported word,
zero elsewhere. Add $`\delta/100`$. Weight the two reply rules by
these same contributions and divide by $`\pi(A)`$ for a single
kernel $`q_s(R\mid A)`$. On a null word in the ideal experiment
use the lesser singletons. Take a single positive diagonal root
for each actual outcome.

For completeness Alice's preparation root for public permutations
g has squared entry $`\pi(g^{-1}A)/144`$. Twelve permutations per
position map one pair to a given pair. Thus the effects sum to
identity, and each g occurs with probability $`120^{-2}`$. Adopt
the public coordinates, reindexing the inaccessible loss in the sum.
The following counts suppress g.

At fixed loss e and cut R each compatible x specifies a unique A by
pairing x with e. Its mass for answer s is

```math
 w_s(x)=\pi(A)b_s(x)q_s(R\mid A)/4 .
```

Use zero on incompatible words. After the [side and loss disclosures](counted.md#what-each-lab-can-do)
the normalized masses within one s,R,e are Schmidt probabilities.
The trial has 2,160 positive entries in 804 such rows. The largest
rank is 16. Each row of mass M contributes
$`\sum_{x:w_s(x)>0}w_s(x)\log(M/w_s(x))`$.

For the two early experiments use one averaged reply with its own root,

```math
 \bar q(R\mid A)=\sum_s q_s(R\mid A)
 \frac14\sum_{x\in A_1\times A_2} b_s(x).
```

In the compulsory test keep Bob's measurement unchanged. For the
other experiment omit his measurement entirely. The latter preserves
the joint law of A,R and uses fresh fair orientations given A,R.

## Discarding a measured answer

Instead run the late trial through both disclosures. Align the two
local bases by x for every s at fixed R,e, then discard every copy
of s. Put $`V_{xs}=\sqrt{w_s(x)}`$ and $`M=\sum_{x,s}w_s(x)`$.
The state in this row is maximally correlated,

```math
 \rho=M^{-1}\sum_{x,y}(VV^*)_{xy}|xx\rangle\langle yy| .
```

Its nonzero spectrum is that of $`V^*V/M`$. A main cut with missing
color k can come from answer k or its predecessor. Each main cut uses at
least one whole two-site color. The other component uses two
singletons or two sides outside the color list. Thus at most two
columns occur. For two columns with squared norms a,b and inner
product c the eigenvalues are

```math
 \frac12\left(1\pm\frac{\sqrt{(a-b)^2+4c^2}}{a+b}\right).
```

The columns are proportional exactly when their normalized masses
agree. There are 374 rank-one states and 100 rank-two states.
The mean diagonal entropy is $`2.21746998827530\ldots`$ bits.
The mean spectral entropy is $`0.00000030043809\ldots`$ bits.
[One-way hashing](grid-rows.md#erased-labels) attains their
difference on repetition. Deleting the off-diagonal entries gives
a separable comparator at exactly that relative entropy, so the
[overlap bound](counted.md#what-repetition-costs) gives the converse
even collectively. Keep R,e as common labels throughout. The diagonal
entropy rises slightly upon erasure, explaining why the net loss is
smaller than the spectral entropy.

## Returning to channel uses

Let Y be the yield in bits for **two** saved flags, $`L=\log 3`$
and $`T=\log 10`$. The [five-site and eight-site constructions](counted.md#two-normalizations)
then give rates per channel use at survival probability v of

```math
 \begin{aligned}
 R_5(v)&=v[Y+(T-Y)v]/5,\\
 R_8(v)&=v(1-v)^2(L+Y)/8 .
 \end{aligned}
```

The first includes a rank-ten state at two survivors. The split
uses a perfect qutrit or a saved flag on its one-survivor branch.
At half survival the retained trial gives about .276970 and .059413
respectively. Both slopes at zero fall below the three-rail
coefficient $`L/3`$ since $`Y<5L/3`$. The split loses for every
positive v. The direct rate beats $`vL/3`$ exactly above

```math
 v_*=(5L/3-Y)/(T-Y).
```

This is $`.38402017422546\ldots`$ with answers retained and
$`.38402032826585\ldots`$ after erasure. These thresholds compare
specific achievable rates. They leave the unrestricted two-way
capacity open.

Allow 14 public bits for g, two for the answer, eight for the cuts,
two for the sides and five for e. Erasing still pays for the answer.
Count records and any split messages are additional. Use the
[repetition conventions](counted.md#what-repetition-costs) with N
independent parents at fixed interior v. Reserve the two useful
frequencies with positive slack $`\eta`$, rounded down and clipped
at zero. Shortage probability is at most $`2e^{-2N\eta^2}`$.
Discard at most one leftover saved flag. Concentrate pure rows by
Schmidt types or hash the erased states with the common labels.
Back off the rate, use a product fallback on failure and count its
error. Grow the supply before removing the slack and taking a
small-v limit. Use actual counts at the endpoints.

## Checking the numbers

From the repository root run these [price](../checks/preparation/choices.py)
and [site](../checks/preparation/trial.py) checks in sequence.

```sh
python3 -IBS checks/preparation/choices.py
python3 -IBS checks/preparation/trial.py
```

Both use rational masses and outward rounding on a grid of
$`10^{-42}`$. Reduce each logarithm by a power of two to
$`1\le z\le2`$. Sum twice the odd series in $`(z-1)/(z+1)`$
through degree 101. The remainder is at most $`9/(4\cdot3^{103})`$.
Bound $`\ln 2`$ the same way before division. For erasure use integer
square roots to bracket each radical and monotonicity of binary
entropy on $`[0,1/2]`$ for the smaller eigenvalue. Exact rational
comparisons decide proportionality. Neither check needs a numerical
optimizer or a probability cutoff.
