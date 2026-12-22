# How long a list must the first answer leave?

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#first-measurements)

At eight saved blocks there are 390,625 possible survivor words.
If Bob narrows them to 2,000 with error at most **one in 4,000**,
can Alice exploit that much information to match three rails at
high loss?

**No.** Even if they optimize the preparation and Alice's reply
together, the deficit from the information ceiling exceeds .00699
nats. A tie would need less than .006244. For exact lists a tie
requires **more than 2,081 possible words per answer on average**.
The average uses the true answer probabilities. The lists may
overlap. No assumption of deterministic reporting is needed.

For comparison, the [ordinary fixed-list entropy bound](../REFERENCES.md#first-measurements)
with length 2,000 and error 1/4,000 has right side about 7.60454 nats,
above the target of 7.32408. Counting possible words misses a
restriction. A pair of occupied names may include **two** names
that are common after an answer. A survivor drawn again at the
same loss then needs room for both possibilities.

[Measurement order](first-tests.md) · [Numerical checks](../checks/detectors/lists.py)
· [A different test for noisy answers](detector-noise.md)

## A bound at every length from eight

Use the [original law and redraw](first-tests.md#a-second-survivor-at-the-same-loss).
There are $`N=5^n`$ words and $`M=2^n`$ orientations per pair word.
Set $`D=N/M`$, $`Y=H(X\mid E,S,R)`$, $`\Delta=\ln D-Y`$.
Let $`K_s`$ count the support of X given answer s and let
$`\bar K=\sum_s P(s)K_s`$. Omit null answers. Then

```math
 (1+10.296/n)\Delta+\ln(.9+.1\bar K/D)\ge .0500662 .
 \quad\text{(1)}
```

At eight this requires $`\bar K>2076`$ at deficit .0064 or
smaller and $`\bar K>2081`$ at .006248 or smaller. Counting
all positive likelihoods, even at unused words, gives a valid
weaker test. The same formula applies to public mixtures at
fixed n with the averages of the deficits and support counts,
by concavity of the logarithm.

## The local comparison

For each positive redrawn pair word B and first answer s let

```math
 z=\frac{P(s\mid B)}{P(s)},\quad
 r_w=P(W=w\mid B,s)=\frac{b_s(w)}{M P(s\mid B)},\quad
 i(B,s)=D_{\mathrm{KL}}(P_{X\mid B,s}\Vert P_{X\mid s}).
```

Here $`r_w`$ is an orientation probability. Alice's reply is
still denoted by R. Let $`v_w=1/(NP_X(w))`$ at positive words.
By summing over the true probabilities,

```math
 \mathrm E v_W\le1,\qquad
 \mathrm E\frac{v_W}{z r_W}=\bar K/D,\qquad
 \mathrm E(1/z)\le1.
```

For the middle identity use $`z r_w=b_s(w)/(MP(s))`$ and
$`P(W=w,S=s)=P_X(w)b_s(w)`$. Only positive cells count.
In the last estimate cancel the conditional likelihood, keeping
the possible loss of mass at zeros.

Write $`D_X`$ for the divergence of X from uniform. The
[redraw identity](first-tests.md#a-second-survivor-at-the-same-loss)
gives $`\Delta\ge D_X+\mathrm E[\ln z+i(B,S)]`$. Apply Jensen
to $`v_W(.9+.1/(z r_W))`$. Its first log contributes $`-D_X`$.
For any $`\alpha\ge0`$ we obtain

```math
\begin{aligned}
 &\Delta+\ln(.9+.1\bar K/D)\\
 &\quad\ge\mathrm E\left[
 \alpha(1/z-1)+\sum_{w:r_w>0}r_w\ln(.9z+.1/r_w)+i(B,S)\right].
\end{aligned}
\quad\text{(2)}
```

Take any eight positions. On each i let $`p_i(j)=P(X_i=j\mid s)`$.
Use the position maximizing the less frequent endpoint's probability,

```math
             p=\max_i\min_{j\in B_i}p_i(j).
```

Group the orientation probabilities according to that letter of W.
Let x be the smaller group probability. The chance that X equals
this group's endpoint on that axis is at most x at $`B,s`$. If
X is one of the endpoints it must agree with W because the other
endpoint is the loss. The same endpoint has probability at least p
at s alone. Thus $`i(B,s)`$ pays at least the binary divergence
$`d(x\Vert p)`$ if $`x\le p`$, and zero otherwise.

Here are two choices for (2). Use the second for (1) and the
first for [the combined comparison](detector-noise.md#different-tests-for-different-answers).
Define g by linear interpolation of the last five columns
and constant continuation.

| α | Allowance δ | g(0) | g(.06) | g(.10) | g(.15) | g(.195) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| .90 | 0 | 0 | .055 | .070 | .079 | .0837 |
| .87 | .00047 | 0 | .056 | .0715 | .0809 | .0858 |

The bracket in (2) is at least $`g(p)-\delta`$.
Grouping can only decrease the log sum, since the log factor
decreases with its mass. The resulting sum increases with x
through 1/2 by concavity and symmetry. When $`x>p`$, it therefore
suffices to check $`x=p`$. For $`x\le p`$ put $`y=1/z`$
and $`H(u)=u\ln(.9u+.1)`$. With the divergence included
the lower expression is

```math
 \alpha(y-1)+y[H(x/y)+H((1-x)/y)]
       -x\ln p-(1-x)\ln(1-p).
```

For a tangent at u to the convex H write
$`J(u)=uH'(u)-H(u)=.9u^2/(.9u+.1)`$.
Take two tangents at a,b with $`J(a)+J(b)\le\alpha`$.
Discard the nonnegative coefficient of y. A lower bound is

```math
       \min\{H'(a)-\ln p,H'(b)-\ln(1-p)\}-\alpha .
```

For $`p\le.03`$ use $`a=0`$ and b equal to 1 or .96968838
respectively. The second term pays at least $`p-\delta`$
using $`-\ln(1-p)\ge p`$. Use the first at .03 and take limits
at zero. The [checker](../checks/detectors/lists.py) verifies
rational tangents on 1,650 closed intervals up to .195, comparing
the left endpoint of p with the right endpoint of g. This works
because before minimizing over x the binary penalty with the
zero extension is nondecreasing in p. The same monotonicity
proves the plateau.

## Counting the positions with two frequent names

At fixed s reorient B using fresh fair coins and retain just
the eight selected positions, giving Z. Let $`D_s`$ be the
divergence of this law from uniform. Write
$`p_{i1}\ge\cdots\ge p_{i5}`$ in decreasing order on each position
and set

```math
 v_i=\max(.4,(p_{i1}+p_{i2})/2),\qquad d_i=d(v_i\Vert .4).
```

The Z mass of the top two is at least half their X mass because
W is an endpoint. Replace uniform by the product V assigning
total $`v_i`$ to the top two, uniform within those two and the
other three. Expanding the log density gives
$`D_{\mathrm{KL}}(P_{Z\mid s}\Vert V)\le D_s-\sum_i d_i`$.
When $`v_i=.4`$ the log density at that site vanishes.

At level $`0<t\le.195`$ choose the top four names if their
fourth probability reaches t. Otherwise choose the top three
if their third reaches t. Skip the position if neither holds.
Break ties by name. Let k count the chosen sets and h count
the sets of four. Let J now count hits of Z in these sets.
On $`p<t`$ each corresponding pair has at most one selected
member. Given B, J is then stochastically bounded above by a
binomial with k trials of success probability 1/2.

For k positive take $`b_k`$ from the following list, in order.

~~~text
1   1   1   1.3   1.7   2.1   2.4   2.87
~~~

Use the increasing score

```math
 F(j)=1-\frac{(b_k-j)_+}{\mathrm E_{V_0}(b_k-V_0)_+},
 \qquad V_0\sim\mathrm{Bin}(k,1/2).
```

It is at most one and has mean zero at that binomial. Thus
$`\Pr(p\ge t\mid s)\ge\mathrm E[F(J)\mid s]`$.
Under uniform letters J instead sums independent binomials
with parameters $`(k-h,.6),(h,.8)`$. For all 44 choices the
[calculation](../checks/detectors/lists.py) verifies

```math
 \mathrm E\exp((l-F(J))/15)<1,\qquad
 l=[.589(k-h)+.94h]/8 .
```

The same bound holds under V since each selected set contains
the top two. Tilt V by the displayed exponential. Nonnegative
relative entropy gives $`\Pr(p\ge t\mid s)\ge l-15(D_s-\sum_i d_i)`$.
This last inequality also holds for no selected set.
No independence of the actual pairs was assumed.

Write $`G=g(.195)`$. Integrate against the increments of g.

```math
 \mathrm E[g(p)\mid s]+15G D_s
 \ge\frac18\sum_i[.589g(p_{i3})+.351g(p_{i4})+120G d_i].
 \quad\text{(3)}
```

Each bracket is at least $`.589G`$. To see this let
$`r=\min(.2,1-p_{i1}-p_{i2})`$. Pinsker gives
$`d_i\ge(.2-r)^2/2`$. Reduce the smaller three entries to
total r proportionally if needed. By concavity the minimum
of the g terms on the enlarged ordered simplex occurs with
j equal positive entries and the others zero, or at the
all-zero list. It suffices to minimize

```math
            a_jg(r/j)+60G(.2-r)^2,\qquad
        (a_1,a_2,a_3)=(.589,.94,.94).
```

The checker minimizes these quadratics on every segment.

Reorienting the whole word before selecting eight positions
gives the original survivor marginal, with information about
S at most $`I(A;S)`$ by data processing through B.
The mean divergence to uniform is then at most $`\Delta`$.
For longer banks average over the eight positions uniformly.
The chain rule bounds the mean divergence by $`8/n`$ times
the full divergence, since conditioning on all earlier letters
can only decrease entropy. Together (2) and (3) now give (1).
The first row instead gives coefficients 10.044 and .0492993.

## If the list can miss

Take any lists of size at most K with total miss probability
$`\epsilon`$. In the Jensen step giving (2), only keep the
.1 term inside the logarithm on a list hit. This replaces
$`\bar K`$ by an upper bound K. The discarded contribution is
at most

```math
        \epsilon\ln\left(1+\frac{.1M}{.9\epsilon}\right).
```

Indeed on a miss the extra log has argument
$`1+.1M P(S)/(.9 b_S(X))`$. The expectation of the miss indicator
times $`M P(S)/b_S(X)`$ is at most M by cancellation. Apply
concavity of the log on misses and take zero at zero error.
Add this cost to the left of (1). Even the first row gives
the stated .00699 exclusion at 2,000 and 1/4,000.
For example, take independent uniform occupied pairs, so every
survivor word has positive probability. Partition the words into
lists of size at most 2,000. Report the correct list with probability
.99975 and choose uniformly among all lists otherwise. Take the
positive root of the summed likelihood. Every answer then leaves
all 390,625 words possible. The exact support test misses this case.
