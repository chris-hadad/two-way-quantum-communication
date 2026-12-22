# What a backward walk forgets

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

Imagine reversing the survivor choices one at a time in random
order. What changes if we leave the last choice alone?

For one arrangement of four answers at **each length from 7 to
22**, the comparison that orders all the positions admits a
payment more than **.000040 nats below** the target. It fails
even with exact information about each individual box. At 20,
21 and 22, holding one bit fixed before starting the walk
guarantees a payment **above** the target for the same centers.

The low prices come from a relaxation. The examples violate a
necessary condition on physical states. They give no protocol
for improving the channel rate. The [proofs at seven through
twelve](reversals.md) use further restrictions from the actual
pair laws.

## The deficit to be proved

In the [five-site experiment](./counted.md), Alice holds a word
of unordered pairs. Independent fair coins given the pairs choose
the survivors X and the opposite endpoints E. Bob sends one of
four answers S using X. Alice replies from the pairs and S with
cuts R separating the two endpoints at each site. Each actual
outcome uses one positive square root. The yield on repetition
is $`H(X\mid E,S,R)`$ in nats. Put

```math
 D=(5/2)^n,\qquad
 \Delta=\ln D-H(X\mid E,S,R),\qquad
 \tau_n=n\left(\ln(5/2)-\tfrac56\ln3\right).
```

A leading tie with three rails requires $`\Delta\le\tau_n`$.
The [comparison on common orientations](./competing-answers.md)
lower-bounds the deficit by averaging a payment. At a fixed pair
word, draw one hypothetical reply for each possible answer.
Only the actual reply is announced. For the resulting tuple the
payment is

```math
 P(f,\lambda)=𝔼_o\min\{f,\min_s d_{\lambda,s}(o)\},
 \qquad d_{\lambda,s}=1-\lambda+\ln\lambda-\ln K_s .
```

Here o is the common fair coin word, f is a clipping fee and
$`\lambda>0`$ is common to the whole average. Use infinite price
at $`K_s=0`$. Equivalently, subtract the largest refund
$`[f-d_{\lambda,s}]_+`$ from f and average. We ask whether this
payment must exceed $`\tau_n`$ at the tuple.

Take only balanced cuts, with three names on the high side and
two on the low side. A candidate's center is the word selecting
its low endpoint everywhere. Use the four centers obtained from
zero by flipping the last bit, all the other bits, both or neither.
Write $`m=n-1`$. Relative to a center let t count the ordinary
high bits, j indicate the last high bit and $`k=t+j`$. The box
of possible survivors has size $`b=3^k2^{n-k}`$.

## Three rules for the relaxed comparison

For one answer and reply, the true pair law Q before weighting
by Bob's likelihood is common to all orientations. Regard
$`\sqrt Q`$ as a unit vector on both endpoint registers at
each site. Project its survivor registers onto the uniform
unit vector of the box and let $`\xi`$ be the squared norm.
We keep only the following restrictions.

1. Start at all high. At each step remove a uniformly chosen
   high position, even conditional on the entire backward history
   including the current state. Allow a random $`\xi\in[0,1]`$
   with $`k\,𝔼[(\xi_{\rm next}-\xi)_+\mid\text{history}]\le1-\xi`$
   when $`k>0`$. Use one such process per candidate.
2. At a coin word use each process's marginal conditional on
   visiting its indicated high set. Couple the four marginals
   arbitrarily there. This coupling can change from word to word.
3. At each resulting cell allow any law on crossing pairs having
   the specified projection. Different boxes can use separate
   laws. This grants the comparison the exact feasible values
   of the affinity sum K for each individual box.

True projection profiles obey the first rule. Split each endpoint
register into its constant direction and its orthogonal complement.
The resulting components have total squared mass one. A component
failing the survivor projection at one word can pass at most one
neighbor, since the flip must remove every offending survivor
register. Hence the sum of positive increases of $`\xi`$ over
**any** subset of neighbors is at most $`1-\xi`$. Apply this to
the k removals. The relaxation keeps this consequence along the
walk and loses the requirement of a single field on the cube.
In the relaxed payment we average over the coupled states as
well as the fair word.

## A coupling with exactly one selected answer

The [data](../checks/drift.json) describe one mixture of policies
at each n. Use the same mixture at all four centers. Normalize
the positive integer weights by their sum. Draw a policy once
at the start of the walk.

The first three entries of a row are $`t+nj`$, the numerator i
of $`\xi=i/96`$, and a selection bit. For each present removal
type, ordinary then last, the next four entries $`a,b',u,v`$
give the child numerator a except with probability $`u/v`$
when it is $`b'`$. A zero second numerator means that there is
only one choice. The [checker](../checks/drift.py) follows
every positive transition and verifies

```math
 t\,𝔼_{\rm ordinary}(i_{\rm next}-i)_+
 + j\,𝔼_{\rm last}(i_{\rm next}-i)_+
 \le 96-i .
```

Omit absent terms. This is the conditional requirement even
with the policy known. Every k-set is equally likely at rank k.
The probability of visiting type $`(t,j)`$ is therefore
$`\binom mt/\binom nk`$. By symmetry among the ordinary bits,
dividing the visiting mass of selected rows by this probability
gives the selection chance at each particular set of that type.

At any coin word, the four types are

```math
 (t,j),\quad(t,1-j),\quad(m-t,j),\quad(m-t,1-j).
```

Count repeats. The sum H of their selection chances satisfies
$`|H-1|<10^{-8}`$ everywhere. To make the sum exactly one, mix
in a constant process $`\xi=1/96`$ with probability
$`\epsilon=10^{-7}`$ at each center. Select that process at
this word with conditional probability

```math
 \frac{1-(1-\epsilon)H}{4\epsilon}.
```

This lies in $`[0,1]`$. Draw one winning label with the four
adjusted selection probabilities. For that label draw a state
conditional on selection, and for the others draw states conditional
on nonselection. This preserves all four marginals. The minimum
price is at most the winner's price. The selection is a device
for bounding an expectation and gives Bob no extra information.

## One example for all positive prices

Each selected row has a probe $`(k,i,M,T)`$. Put
$`p=M/b\le\xi`$, $`r=T/10^{10}`$ and $`V=b/D`$. Give M words
square-root density $`y_+`$ relative to the uniform law on the
box and the others density $`y_-`$, where

```math
 y_+=\sqrt{\xi}+\sqrt{(1-\xi)(1-p)/p},\qquad
 y_-=\sqrt{\xi}-\sqrt{(1-\xi)p/(1-p)} .
```

For $`p=1`$ use the constant one. Both values are nonnegative,
their mean is $`\sqrt{\xi}`$ and their second moment is one.
Thus each word has probability $`y_\pm^2/b`$. Choose the loss
independently and uniformly on the opposite box. This gives
a law on crossing pairs with exactly the claimed projection.
Every remaining state can use $`M=1`$ because $`b\ge128`$ and
$`\xi\ge1/96`$.

To see the price of this law, let $`q_x`$ be the survivor
probability before applying Bob's likelihood. In the affinity sum
each positive $`q_x`$ contributes
$`(\lambda/D)w_x^2\exp(1-\lambda/(Dq_x))`$. Here $`w_x`$ is the
inner product of the square roots of the loss laws given x and
on the actual branch. Weighting the survivors leaves the independent
loss unchanged, so $`w_x=1`$. Use the same loss reference on null
branches. We get

```math
 K=\lambda V e\left[
      p\exp(-\lambda V/y_+^2)
     +(1-p)\exp(-\lambda V/y_-^2)\right].
```

A zero density contributes zero. Apply concavity of the logarithm
after dividing each summand by its weight, r or $`1-r`$.
Omit zero-weight terms. Every positive weight has positive support.
We obtain

```math
 \begin{aligned}
 d_\lambda &\le A+\lambda L,\\
 A &=r\ln\frac r{pV}+(1-r)\ln\frac{1-r}{(1-p)V},\\
 L &=V\left(\frac r{y_+^2}+\frac{1-r}{y_-^2}\right)-1 .
 \end{aligned}
```

The probes and coupling are fixed before choosing $`\lambda`$.
For one center, multiply the mass visiting each selected row
by $`\binom nk/2^n`$ to pass from the walk to fair coins.
Average over policies, multiply by $`4(1-\epsilon)`$ and include
the remaining selection mass at its exact fair weight. For
that mass use $`M=1,r=1`$. The checker verifies $`A<21`$ and
$`L<-.99`$ for this choice at every rank.

At every length the resulting mean slope is below $`-10^{-8}`$
and the mean intercept is below $`\tau_n-.000040`$. The smallest
certified gap is at 22, with intercept at most .017130191 nats
and gap at least .000040618. This proves failure for every
common positive price, even without clipping. Finer grids and
sharper bounds on individual boxes cannot change that conclusion
under these three rules.

## Where a real law does better

There is a short test for the missing consistency. Write
$`\mu(t,j)`$ for the mean projection at a uniform ordinary
t-set with last bit j. Apply the true neighbor inequality to
ordinary **additions**, drop positive parts and average. This
gives

```math
 (m-t)\bigl[\mu(t+1,j)-\mu(t,j)\bigr]\le1-\mu(t,j).
```

At $`t=\lfloor n/2\rfloor-1`$ and $`j=1`$ the left side exceeds
the right by more than .884 at every length in the data, including
the constant mixture. Thus even the mean profiles rule out a
physical realization. A [different seven-flag example](./six-projections.md)
retains genuine projection profiles and tests the separate-box
assumption.

For a positive bound, **fix the last bit first**. Run a uniform
backward walk on the m ordinary bits for each j. A true field
has the same value at a given word regardless of how the walk
arrived there. Under the relaxed rules a visit with the last
bit low can instead mix histories removing it at different times.
The restricted walk now requires the marginals within that slice
to work together. Its drift multiplier is t, while the box size
still uses $`k=t+j`$.

The four ordinary ranks are t or $`m-t`$, so a symmetric cutoff
$`W_t=W_{m-t}`$ has the same value for every label. Write
$`R_s=[f-d_{\lambda,s}]_+`$. At each word

```math
 \max_s R_s\le W_t+\sum_s[R_s-W_t]_+ .
```

Let $`M_j`$ bound the fair mean of one residual on slice j.
Pay the cutoff once. Each label sees both slices equally often,
so the conditional payment satisfies

```math
 P(f,\lambda)\ge f-2^{-m}\sum_t\binom mt W_t-2(M_0+M_1).
```

The [slice calculation](../checks/one_bit_slice.py) uses the
three rows of cutoffs in millionths indexed by $`\min(t,m-t)`$.
Use the projection bounds from the [common comparison](./competing-answers.md)
on 4096 bins. At ordinary rank t add $`\binom mt`$ times the
residual bound in each bin after subtracting the cutoff and
clipping at zero. To continue from current bin i to predecessor
bin l, the conditional mean of $`(l-i-1)_+`$ is at most
$`(4096-i)/t`$ for positive t. Take running maxima of earlier
scores and their upper concave envelope starting at $`i+1`$.
Jensen bounds the continuation by its value at
$`i+1+(4096-i)/t`$, capping indices at the last bin. The maximum
final score divided by $`2^m`$ bounds $`M_j`$.

With $`f=.15`$ this gives the following lower margins in nats.

| Flags | $`\lambda`$ | Lower bound on $`P(f,\lambda)-.000781n`$ |
| --- | --- | --- |
| 20 | .965 | .000035333 |
| 21 | .945 | .000232500 |
| 22 | .965 | .000969253 |

These bounds cover the specified four centers. A bound on the
physical deficit still requires averaging over the pair words
and candidate tuples of the experiment.

## Reproduce the calculation

Run from the repository root with assertions enabled.

```sh
python3 -IBS checks/drift.py
python3 -IBS checks/one_bit_slice.py
```

The first check uses 81 policies, 3,679 states and 405 probes.
Transition probabilities and selection weights are rational.
Integer square roots bound the radicals in the squared
densities in units of $`10^{-16}`$. After binary range reduction to
$`1\le x\le2`$, the logarithm uses twice the odd series in
$`(x-1)/(x+1)`$ through degree 39 with a geometric tail.
The checker bounds the intercept and slope upward and the
target downward. No optimization is needed for replay.
The first three lines of the second check give the four-center
margins in billionths of a nat.
