# One bit beats both ordered decisions and recovering every mark

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

The [decoding calculation](coding.md) leaves a physical alternative.
Give Bob three independently prepared successes and ask only for
a **noisy parity**, without trying to recover his local symbols.
The cuts depend jointly on all three pairs. The protocol achieves
strictly more than **every** ordered one-pair decision on
independent preparations, with any joint first message. The
preparations here are fully independent even conditional on every
initial public outcome. This distinguishes the result from the
[earlier better tuned example](gain.md), whose initial law
correlates the three pairs. This is a new use of the same binary
receiver family. The difference is tiny even compared to that
example. See [the ordered bound](decisions.md) for the precise access allowed to Alice.

Use bits. At the same preparation, **any** receiver message
enabling reliable recovery of the three separate ternary marks
on repetitions earns less than 1.2 bits per success, even with
arbitrary joint crossing replies. The parity instead earns
$`\frac12\log_2 6`$ per success plus about $`2.4475\cdot10^{-28}`$.
The physical target is above 1.320802. The size of this gap
matters for interpreting both conclusions.

## The preparation and the response

Use [the original channel and order](coding.md#input-order-and-score).
Number the sites from 0. Mark the first two with opposite signs
and leave three neutral, $`f=(1,-1,0,0,0)`$. For a pair or small
side a put $`g(a)=\sum_{j\in a}f(j)`$. Let

```math
\begin{aligned}
&u=3/5000,\quad c=121/320,\\
&t=u^3/(64c).
\end{aligned}
```

A Q choice takes the small side uniformly from pairs of neutrals.
A D choice takes one mark and one neutral uniformly. In both cases
choose an occupied pair uniformly from the six straddling pairs.
With odds u of D to Q, the **marginal** law p on individual pairs
has entries

```math
36(1+u)p(a)=
 \begin{cases}
 6u&\text{two marks},\\
 4+3u&\text{one mark},\\
 4+4u&\text{no marks}.
 \end{cases}
```

Use the independent permutation instruments to prepare this law
three times, with no readout of the cuts or the Q and D choices.
All 1,000 words have positive probability. Bob reports
$`s=\pm1`$ with probabilities

```math
\tfrac12(1+s\, t f(x_1)f(x_2)f(x_3)).
```

In particular this only uses the fine marks $`U_i=f(X_i)`$
through their product. The marks are the coarsest deterministic
site-by-site input sufficient to compute the stated likelihood
on the entire domain. Fix both other sites at 0 and the three
likelihoods on this axis differ. No record of the marks is made.
The same likelihood results from retaining the parity of three
noisy signs with conditional means $`t^{1/3} f(X_i)`$ in a sum
of probabilities.

To obtain the joint response at each s, start with the product
of the three cut and word tables used to define p. Change it
only in the following two cases.

* For all Q multiply by $`1+sct\prod_i g(a_i)`$.
* For all D condition the small mark signs on their product
  being $`-s`$. This doubles the compatible weights and zeros the
  rest.

Keep all six mixed types unchanged. If $`M_s(a,r)`$ denotes the
resulting masses, Alice reports the cut tuple r using
$`M_s(a,r)/\prod_i p(a_i)`$ in the announced coordinates. The
denominator is the pre-report law. The current joint posterior
of $`(a,x,e)`$ at s is proportional to $`\prod_i p(a_i)`$ times
the sign likelihood. Bob's answer never changes Alice's
earlier choice of p.

To check this, use units of $`1/[36(1+u)]`$ on one coordinate.
Each suitable Q cut contributes two units and each D cut u.
The Q total times $`g(a)`$ equals $`4g(a)`$. The sum of the
small mark signs of eligible D cuts is $`g(a)`$. Thus on each
word the changes sum in cubed units to
$`s(64ct-u^3)\prod_i g(a_i)=0`$. The omitted small side 01
has zero weight. Nonnegativity and completeness hold on all
Alice inputs for both signs and at every Bob input, hence on
all 125,000 pairs of local labels. A response on only QQQ and
DDD without the mixed contributions would use a different prior.

The [checker](../checks/separate.py) carries out these column sums before
symmetry reduction. It evaluates the final masses

```math
M_s(a,r)(1+s\, t\prod_i f(x_i))/16
```

at all orientations, summing over survivors at each fixed
loss, sign and cut to get the row total. Divide each cell by
that total for the Schmidt probabilities. An occupied side of
size three in j coordinates gives rank $`3^j2^{3-j}`$. Every
positive cell probability after normalization exceeds $`1/32`$.
For fixed numbers of Q and D positions use the representative
small sides 34 and 04 and all 1,728 histories and 125 loss
rows. Coordinate permutations, neutral permutations, and
swapping the marks with the corresponding change of s give
the multiplicities. For DDD only the permitted sign contributes
at each tuple. In the early comparison retain both.

## The sign and the controls

| Choice | Change from $`3\log_2(6)/2`$ in ebits per triple |
| --- | ---: |
| One coarse sign | $`+7.34248810054\cdot10^{-28}`$ |
| Reverse the sign at Bob only | $`-8.51229027\cdot10^{-24}`$ |
| Replace it by a fair coin with the same reply | $`-2.12639958\cdot10^{-24}`$ |
| Use the pre-report cuts unchanged at the required sign | $`-2.12937843\cdot10^{-24}`$ |
| Commit early, report optional | 0 |
| Raise u to $`1/1000`$, adapting t and both replies | $`-5.26421687\cdot10^{-26}`$ |

On the first row, the increase in mean log side volume is
$`5.86323685\cdot10^{-24}`$ bits. The within-row nonuniformity
spends almost all of it. Integer logs are enclosed using
[70 terms after binary reduction](../checks/ranking.py), rounding each
lower term in units of $`10^{-60}`$ and bounding the geometric
tail by one unit. The strict gain lies between 7.34248 and
7.34249 times $`10^{-28}`$. The [second calculation](../checks/second_separate.py)
uses a separate row-defect series and tests the fine noisy
signs. It counts the 91,125 labeled loss rows and uses a series for the entropy lost to nonuniformity in each row. The final setting has a larger gain in log volume but a still larger loss within the rows.

The five costs in [the transcript identity](rates.md#the-actual-transcript)
for the positive case are approximately 0.0409095871,
$`2.65933\cdot10^{-25}`$, 0.0474309465,
$`1.86345\cdot10^{-24}`$ and $`1.82263\cdot10^{-24}`$ bits per
triple in that order. Summing before rounding reproduces
the charged yield. The first cost alone leaves at most
1.308292 per success even with general PPT continuation after
the preparation. This is also within the [two-test exclusion](overlap.md).
The two upper tests are alternatives.

If cuts are chosen early the orientation is fair before the
required report. With its omission allowed the optimum on these
inputs is exactly the independent rate, attained by the original
product cut mixture. If the sign is compulsory, every earlier
choice loses at least $`1.6\cdot10^{-24}`$ bits per triple. To
see this use the uniform prediction in each box, then update
it by the actual likelihood as in [the six-flag comparison](sharing.md#exact-comparisons).
The expected reduction at x is the divergence of the sign
law from the box's sign law. On balanced cuts the uniform mean
of the mark product has magnitude at most $`1/8`$. On an all-mark
survivor word the divergence is at least $`(7t/8)^2/(2\ln2)`$
by Pinsker. An unbalanced tuple already has a mean log-size
shortfall at least $`\log_2(3/2)/2`$ before the update, more
than that charge even on every orientation. The all-mark
probability is $`[(4+5u)/(12(1+u))]^3`$.

## What full recovery costs on these same inputs

Let S be any actual receiver report on N of these independent
flags. There is a channel from the pair A that simulates
the conditional **marginal** of E given X. In the units of
the displayed prior, assign a weight to every three-site set.
It is $`3u`$ on the neutral triple, $`2+u/2`$ on sets with one
mark, and $`2u`$ on sets with both marks. The sum on triples
containing an edge equals that edge's weight in each of the
three cases. Given the edge, draw a triple containing it with
these relative weights and output its third site. For fixed
survivor x and candidate output e, summing the triples through
both x and e proves the claim. This simulator usually gives
a different label from the actual loss. It is only a way to
compare the channels out of X.

Use its independent product and the Markov property of S given
X. Then $`I(S;E^N)\le I(S;A^N)`$, so for every joint reply

```math
Y\le N H(X|E)-I(X^N;S|A^N).
```

Suppose Alice could recover all $`U_i=f(X_i)`$ with vanishing
word error, or just a vanishing mean fraction of mistakes.
The two orientations of a pair give distinct marks with
probability $`2/3`$ over A. Thus $`H(U|A)=2/3`$ bit, and the
last information costs at least $`2N/3-o(N)`$ by conditional
data processing and the error indicator per position.
Here $`H(X|E)<1.862789`$, giving the 1.2-bit exclusion. This
test allows an encoder seeing all of X. It concerns these
ternary marks. It does not require reliable recovery of a
different noisy refinement for the same coarse bit.

Physically measuring the ternary marks and keeping the
proposed reply yields just 1.49970018 bits **per triple**,
against 3.87744375 rounded for the coherent bit. Given the
losses and actual cuts and sign the marks still have more
than 2.37 bits of uncertainty per triple, the difference
of the two conditional entropies. Given Alice's pairs and
just the one bit, at least one bit remains in the mean.
She can take the decision without learning those labels.
For a direct off-diagonal test take losses 333, small sides
34 throughout and survivors 000 or 110. At either sign both
amplitudes survive. Reading the marks destroys their coherence
even if the result is then forgotten. The separate noisy binary
refinement in [the other implementation](../checks/second_separate.py)
costs about $`3.10333\cdot10^{-8}`$ bits per triple on the fixed
reply. Neither refinement has the same instrument as the
coarse positive root.

For independent repetitions the exact entropy adds and the
[bank limit](rates.md) gives a strict but very small increase
in both physical coefficients relative to independent crossing.
This gain is **smaller** than the earlier tuned gain of about
$`4.781\cdot10^{-14}`$ per triple. Its role is to separate the
order and recovery claims under a fully independent preparation.
