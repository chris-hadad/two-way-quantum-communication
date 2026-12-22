# When three rare successes beat independent processing

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

A [new comparison](weak-lines.md) improves the numerical gain slightly. See also [the optimal weak length](weak-length.md) and [the value of retaining all five names](marked-gain.md).

The first differing digit is in the fourteenth decimal place.
The construction below earns **more** than the best separate
crossing strategy, even if both strategies distill their outputs
jointly. The gain is between $`4.78098`$ and $`4.78099`$ times
$`10^{-14}`$ ebits per triple. That is a tiny fraction of the
$`0.0849625\ldots`$ ebits needed to beat three rails.

Why bother with so small a difference? An attractive proposed
bound says the bias toward keeping a larger side always costs
at least as much as it earns. This is false. We can also explain
[why the first positive term involves three signals](variation.md)
and [why turning up this particular measurement cannot give
a large gain](binary.md). The example is a statement about
ideal operations and asymptotic rates. Practical performance remains untested.

For a quick reproduction run the following from the repository root.

```sh
python3 -BS checks/gain.py
```

The improvement comes from a nearly fair binary
report. Follow the setup below, or [go straight to the signed
calculation](#checking-the-difference).

[A later experiment](sharing.md) uses four overlapping
triples. It improves on disjoint tests of the same small
individual strength. At the strength used here the disjoint
example remains better than that construction.

## What is a crossing?

Alice keeps a coherent label of two excited sites among five
and sends the sites to Bob. Use the uniform superposition over
the ten pairs. Each channel has Kraus operators
$`\mathrm{diag}(1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Bob measures just the number of surviving excitations. The
probabilities of zero, one and two are $`(1-v)^2,2v(1-v),v^2`$.
In the middle case each oriented pair has amplitude
$`\sqrt{v(1-v)/10}`$ before normalization. Keeping the inaccessible
loss register gives the conditional state

```math
\frac{1}{\sqrt{20}}\sum_{x\ne e}
 |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

Write $`A,X,E`$ for the occupied pairs, survivors and losses on
$`n`$ successes. In the squared amplitudes each word $`A`$ has
$`2^n`$ equally likely orientations. Only Alice has the occupied
pair labels. Only Bob has the survivor labels. Neither reads
the environment.

For example, take the pair 13 and a cut with small side 34,
using digits for site labels. Alice can announce the cut while
preserving every pair straddling it. If Bob reports the large
side, his site must be 1 on this word. At a fixed loss 3 he
could instead hold 0 or 2 on other compatible words. All three
possibilities can still interfere.

Here is the experiment. Alice may first choose a public prior
on the words, as implemented below. In the announced coordinates
let that prior be $`p`$. Bob makes a joint report $`s`$. Alice then
chooses a tuple of cuts $`r`$, one bipartition of the five sites
on each axis, with one endpoint in each part on every retained
word. Both may use stochastic rules. The physical mass at a
particular orientation, conditional on the preparation, is

```math
2^{-n} p(a) b(s|x) q(r|a,s),\qquad e=a\setminus x .
```

Each local filter uses positive square roots of the indicated
probabilities. There is no measurement of an individual site
hidden in these rules. An early choice has $`q`$ independent of
$`s`$. When testing a fixed Bob instrument, require its likelihood
on every input even if the earlier cut is known.

**The exact yield left at Alice's reply is $`H(X|E,s,r)`$**, in
bits averaged over the public reports. Bob announces which
side contains his survivor at each position. At fixed loss
and cut these sides were already determined, so this measurement
preserves each pure component. Alice can now read the opposite
endpoints of her own pairs. Those equal the losses, and she can
announce them without distinguishing the survivors. At fixed
loss the survivor uniquely specifies Alice's word. The Schmidt
weights are exactly the conditional probabilities in this entropy.
Pure-state concentration attains their mean entropy on repetitions.
Equivalently each side report has nonnegative reverse coherent
information $`H(A)-H(E)=H(X|E)`$ with those flags fixed. Clipping
has no effect. The [pure decomposition upper bound](information.md)
gives the same ceiling even for joint PPT distillation on
repetitions. Discarded words can be assigned any crossing cuts
for an upper comparison, since the extra yields are nonnegative.

### How strong is the independent comparison?

If Alice chooses the cuts before Bob's report, each orientation
is fair given the word and cuts before that report. Discarding
the report in the entropy upper bound can only help. For a cut
with side sizes $`d,5-d`$, the mean log size is
$`\frac12\log_2(d(5-d))\le\frac12\log_2 6`$.
This holds even for correlated words and correlated early cuts.
Equality is attained on the fresh input by choosing uniformly
among the six crossed two-site parts for each pair and using
no informative first Bob report. The ranks are two and three
with equal probability.

Even with feedback on a single success the same ceiling holds.
Here is a short proof in nats. Write $`\alpha=\ln(3/2)`$ and
$`\beta=\ln(8/9)`$. For a Bob outcome let $`b_i`$ denote its
likelihood at site $`i`$. Within either side $`D`$ choose a
distribution $`Q`$ satisfying

```math
b_i\ln(1/Q_i)\le \beta b_i+\alpha\sum_{j\in D} b_j .
```

Zero likelihoods need no mass. For positive side sum put
$`u_i=b_i/\sum_{j\in D}b_j`$. The required minimum masses
are $`(9/8)e^{-\alpha/u_i}`$. Their sum is at most one.
Indeed at a maximum of the sum of $`f(u)=e^{-\alpha/u}`$,
extended by zero, the positive entries have equal derivatives.
For unequal such entries $`x< y`$ put $`t=y/x`$. Then
$`\alpha/x=2t\ln(t)/(t-1)`$. Substitution gives
$`f''(x)+f''(y)>0`$ because
$`(t^2+1)\ln t>t^2-1`$, by differentiation. Moving mass
between them contradicts maximality. Uniform positive support
of size $`k`$ gives $`k(2/3)^k\le8/9`$ before the factor $`9/8`$.

Use $`Q`$ to predict the survivor from the loss, cut and report.
Cross entropy is an upper bound. On an occupied pair $`i,j`$
the two orientations use opposite sides, so their average
cost is at most

```math
\frac{\beta}{2}(b_i+b_j)+\frac{\alpha}{2}\sum_{\ell=0}^4 b_\ell .
```

This is independent of the cut. Sum Alice's probabilities first
and then Bob's. The result on every word is
$`\beta+5\alpha/2=\frac12\ln6`$. The [group argument](timing.md#growth)
also covers independent one-signal reports with a joint Alice
reply. None of this identifies the unrestricted distillable
entanglement of a single mixed input.

## A weak test of three survivors

Number the sites 0 through 4. Mark sites 0 and 1 with opposite
signs, setting $`f=(1,-1,0,0,0)`$. Define

```math
\begin{aligned}
 U(x)&=\prod_i f(x_i),\\
 V(a)&=\prod_i\sum_{j\in a_i} f(j),\\
 t&=91/2000000.
\end{aligned}
```

Bob's likelihood is $`(1+s t U(x))/2`$ for $`s=\pm1`$.
Except when all three survivors are marked, this is a fair
coin. Even there its bias from one half is only $`0.00002275`$.
The outcome likelihoods sum to one on all 125 inputs. Measuring
the three marks individually and retaining their product could
destroy the coherence used here.

We specify two tables of masses on words before applying Bob's
likelihood. Each has one designated cut on each axis, and zero
weight off its $`6^3=216`$ crossing words. Divide the following
weights by 216 to obtain laws $`P_0,P_1`$.

* **Main table.** Take 34 as the small side on all axes. Give
  each crossing word weight $`1+(121/320)t V(a)`$.
* **Other table.** Take 04 as the small side on all axes. On
  each occupied pair write $`j`$ for its small endpoint and
  $`\ell`$ for its large one. Set $`b_0=1/12`$,
  $`b_2=f(j)-1/2`$ and $`b_3=f(\ell)+1/3`$ on that axis.
  Give the word weight $`1-t H(a)`$. Sum over nonzero vectors
  $`d\in\{0,2,3\}^3`$ in the expression below.

```math
H(a)=\sum_{d\ne 0}
 \frac{(4054651/10^7)\sum_i d_i-1}
      {2^{|\{i:d_i\ne0\}|}-1}
 \prod_i b_{d_i}(a_i).
```

The second table approximates the [optimal quadratic response](variation.md#diagonalizing-the-comparison)
on that cut with the opposite sign. The constant approximating
$`\ln(3/2)`$ here specifies a rational experiment. No limiting
expansion determines the sign of its gain. Both tables sum to
one because the centered terms have zero uniform mean. The
smallest raw weight exceeds 0.99998 in each.

Put $`m=𝔼_{P_0}V`$, $`z=𝔼_{P_1}V`$ and
$`w=z/(m+z)`$. Direct summation gives

```math
\begin{aligned}
 m&=\frac{11011}{2160000000},\\
 z&=\frac{1727434927659661}{373248000000000000},\\
 w&=\frac{157039538878151}{157212511678151}.
\end{aligned}
```

The two weights $`w_0=w`$, $`w_1=1-w`$ are the masses **before**
multiplication by the likelihood. The other table has weight
about 0.00110025. Its contribution is essential.

## How Alice can choose without knowing the future

On each axis independently permute the marked sites and permute
the other three. For a tuple $`g`$ of these permutations write
$`\chi(g)`$ for the product of its marked swap signs. Each sign
occurs 864 times. For a given $`s`$ assign Alice masses

```math
\begin{aligned}
 M_s(a,i,g)&=\frac{w_i}{864}P_i(g^{-1}a),\\
 \chi(g)&=(-1)^i s .
\end{aligned}
```

Use the corresponding relabeled cuts. The key requirement is
that $`\sum_{i,g} M_s(a,i,g)`$ give **the same prior** $`p(a)`$
at both signs for every word.

To see this, classify each pair by the number of marked sites
in it. If a pair has zero or two, swapping the marks can change
the permutation sign without changing that pair. Thus the
average within such a class is uniform and independent of $`s`$.
In the remaining class each pair has one mark. There the
specified sign sends $`V`$ to $`\chi(g)V`$, uniformly within
each final sign class. The difference of the two class masses
is proportional to $`s[wm-(1-w)z]=0`$. The second table meets
every class. The check finds $`p>0`$ on all 1,000 words.

In physical order, Alice first uses every independent permutation
tuple $`h`$ of the five sites, now unrestricted. On original
word $`a`$ the probability of reporting $`h`$ is
$`1000p(h^{-1}a)/120^3`$. Transitivity gives a complete instrument.
Every report is equiprobable and prepares $`p`$ in its announced
coordinates. Bob and Alice can use those coordinates in the
rest of the protocol. Relabeling the loss in a sum only renames
a basis index.

Bob now reports $`s`$. Alice replies with $`i,g`$ using probability
$`M_s(a,i,g)/p(a)`$ on the relabeled word. The denominator is the
common prior, even though Bob's sign changes the posterior.
The cut alone suffices. For a main cut $`V(g^{-1}a)=s V(a)`$.
For the other cut the images of its two marks are specified by
the cut, and its neutral labels are interchangeable. Duplicate
descriptions give identical filters up to a scalar. All effects
are diagonal. The column sums give the identity even on the
125,000 pairs of local labels, including impossible inputs.
At every one-against-two division each lab has a nonzero
two-by-two minor on the marked choices, as tested in the
[program](../checks/gain.py). The plus and minus rules actually differ.
Reversing the sign in Bob's filter without changing her replies
loses about $`2.21\cdot10^{-10}`$ bits per triple relative to
independent processing. Using a fair coin loses about
$`5.53\cdot10^{-11}`$.

## Checking the difference

Sum in each template's original coordinates. Since
$`U(gx)=\chi(g)U(x)`$, the two signs and the 864 copies at each
sign cancel the corresponding denominators. Use the cell masses

```math
\begin{aligned}
 c_i(x,e)&=w_i P_i(x\cup e)
 \frac{1+(-1)^i t U(x)}{8},\\
 D_i(e)&=\sum_x c_i(x,e).
\end{aligned}
```

The mass of table $`i`$ is $`w_i[1+(-1)^i t\,𝔼_{P_i}V/8]`$.
Only their sum is one. The final yield is
$`\sum_{i,x,e} c_i(x,e)\log_2(D_i(e)/c_i(x,e))`$ on positive cells.

| Ebits per three one-count flags | Value |
| --- | ---: |
| Independent | 3.87744375108173427218 |
| Joint | 3.87744375108178208200 |
| Difference | $`4.78098168888564\cdot10^{-14}`$ |

See the [independent check](../checks/second_gain.py) for the cancellation.
The mean log size of the available survivor box rises by
$`1.05712935123205\cdot10^{-10}`$ nats. Nonuniform probabilities
within those boxes cost $`1.05679795883426\cdot10^{-10}`$ nats.
The net increase is about one part in 3,190 of the first number.
Counting only the increased size gives a misleading estimate.

Run [gain.py](../checks/gain.py) with assertions. It checks the two priors,
coefficients, raw sums and controls by integer or rational tests.
For each integer mass it removes powers of two, then on $`1\le y\le2`$
bounds $`\ln y`$ by 60 terms of the series for
$`2\,\mathrm{atanh}((y-1)/(y+1))`$. Rounding each term down at
$`10^{-52}`$ costs less than 60 units of that size, and the tail
costs less than one. The signed combination uses opposing endpoints.
The [second program](../checks/second_gain.py)
enumerates all the permutations and bounds log ratios directly.

## From an ideal rate to a physical comparison

At fixed $`0< v<1`$ pool the one-counts in arrival order and take
triples, leaving at most two unused. Keep the two-count rank-ten
pairs separately. For $`Y`$ ebits per triple the rate per channel
use is

```math
R(v)=\frac{2v(1-v)Y/3+v^2\log_2 10}{5}.
```

Thus the rate increase is $`2v(1-v)/15`$ times the table difference.
It is positive for every interior survival and vanishes at both
endpoints. At the [three-plus-five split](groups.md#the-split-that-survives)
the qutrits used separately give
$`(\log_2 3)/3+2Y/9`$ per parent one-count. Multiply this by
$`3v(1-v)^2/8`$ for the contribution per use. Both preparations
require $`Y>5\log_2(3)/2`$ to improve the **linear coefficient**
over three rails. The new value is still far below this threshold.
In fact the preliminary report alone leaves at most
$`H(X)-3<3.924927`$ bits by the [local types bound](information.md).
Here the survivor law is computed by summing $`p(a)/8`$ over
incident words. This earlier cost already excludes the threshold
even with joint PPT continuation. It is not deducted a second time.

The limiting claim uses free classical communication, no quantum
side link and no initial shared entanglement. On repeated groups
sort the finitely many pure-state labels and choose counts a
positive slack below their frequencies. A deficit of $`\epsilon`$
over $`M`$ independent groups costs at most $`e^{-2M\epsilon^2}`$
per event. For each pure state measure the type of the Schmidt
string locally. Conditional on a type the rank is its multinomial
coefficient and the state is exactly flat. Log rank divided by
the count converges in probability to the Schmidt entropy by
the law of large numbers and the polynomial type factor. Convert
the product to any smaller fixed target rank by
[majorization](https://arxiv.org/pdf/quant-ph/9811053).
On shortage use a product fallback. The trace norm error is
bounded by twice the total failure probability. For the upper
test use the [overlap-weighted log ranks](groups.md#several-pairs-and-the-test-without-an-actual-first-bit),
with at most one bit of allowance per whole bank. Nominal ranks
on failed outputs earn no automatic credit. Take large banks
and remove slack at fixed survival before comparing slopes.
No estimate here asserts feasible laboratory precision or
rapid convergence.

### A sufficient bank size

Here is a deliberately conservative finite estimate for the
distillation step. It gives a sufficient size, with no claim
of necessity. Take $`N=10^{30}`$ independent **triples already
collected** and set the target to $`k`$ Bell pairs, where

```math
k=\left\lfloor N\left(\tfrac32\log_2 6+
 2.5\cdot 10^{-14}\right)\right\rfloor .
```

At every pure flag all positive Schmidt probabilities exceed
$`1/32`$, verified by [the checker](../checks/gain.py). Draw a Schmidt
index in the proof. Its negative log probability in bits lies
in $`[0,5]`$ with unconditional mean $`Y`$. On the product, the
expected weight of probabilities larger than $`2^{-k-1}`$ is
at most $`e^{-32}`$ by Hoeffding, since $`k+1`$ lies at least
$`2\cdot10^{-14}N`$ below the mean. The expectation includes
the random flags.

If that weight exceeds half at the realized flags, abort.
Otherwise project locally onto the complementary Schmidt
list, aborting on the omitted part. Total abort probability
is at most twice the expected omitted weight. On success the
renormalized probabilities are at most $`2^{-k}`$, enough for
exact conversion to rank $`2^k`$. The product fallback gives
trace norm error at most $`4e^{-32}`$. Collecting enough
one-counts from a fixed number of channel uses has its own
shortage cost as above. This estimate establishes neither
an advantage over every finite-error competitor nor robustness
to imprecise gates.
