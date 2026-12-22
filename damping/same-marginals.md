# The same small quantum states can give different yields

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#matching-quantum-states)

**Later paper.** [The standalone preprint](../paper/matching.md)
strengthens both long-range comparisons below and adds an
explicit example at 54. This note and its calculations give
the original guarantees.

Suppose Bob has 500 saved blocks. A referee can inspect Bob's
**entire** system and choose any 55 blocks on which to inspect
Alice and even the inaccessible environment as well. Could
complete knowledge of all those density matrices tell us how
much entanglement the two labs can distill in the
[five-site experiment](counted.md#what-each-lab-can-do)?

**No.** There are two preparations giving exactly the same
density matrix for each choice. On one, Bob can stay silent
at the first step and beat every allowed first measurement
and reply on the other. The gap is more than .0085 nats
per saved block, or more than six ebits over the 500 blocks.
It persists if the laboratories group arbitrarily many
independent copies before choosing their two messages.

[An example with eight blocks](matched-small.md#six-words-at-eight)
· [The construction for large collections](matched-long.md)
· [Run three checks](../checks/README.md#matching-quantum-states)
· [Related results](../REFERENCES.md#entanglement-and-reduced-states)

## Which optimum is being compared?

Save n five-site blocks, also called flags, in which exactly
one of two excitations survives. Alice has an orthogonal label
for each unordered pair of occupied sites. In the announced
coordinates after [public preparation](counted.md#what-each-lab-can-do),
the word A of these pairs has a specified joint distribution
in squared amplitudes. All amplitudes in our two preparations
are strictly positive on the allowed histories. There are
no phases. A survivor word X at Bob and a loss word E in
the environment take opposite endpoints in each pair by
independent fair orientations.

**Fix that preparation.** Bob can send any finite report S
from the entire survivor word. Alice chooses a reply R from
the pair word and S. It gives a cut of the five names at
each position, with the occupied pair on opposite sides.
One against four and two against three are both allowed.
Each kernel is complete and may be stochastic, with one
positive diagonal square root per observed outcome. The reply
uses the same probabilities on every orientation of A.

Bob then announces the survivor sides. Alice recovers and
announces the lost names. Within each loss component the
sides were already fixed by E and R. Neither lab reads the
environment. At each label the survivors index distinct
Schmidt vectors on both sides. The yield on repetitions and
the upper bound on subsequent collective distillation are

```math
 Y=H(X\mid E,S,R)
```

in nats per collection, by [concentration and the converse](counted.md#what-repetition-costs).
A silent Bob skips only S. Write $`b=\tfrac12\ln 6`$ and
$`C=\ln(5/2)`$. With S constant, each position's mean log
size of the survivor side is at most b by fair orientation.
Uniform pairs and a uniformly chosen balanced separating cut
attain b per position. Allowing S raises the general information
ceiling to C. The two inputs below share the same local evidence
yet allow quite different yields below that ceiling.

## The comparison

For each row and each eligible n there are two fixed inputs,
called high and low. A position means **a whole saved block**
with Alice's label, Bob's survivor and the loss register.
For each set of at most t positions the two reduced quantum
states agree exactly, including all off-diagonal entries.
One may also keep all of Bob's other registers, or at each
remaining position choose either Bob's register or the loss
register. This comparison describes the states a referee
could see. It gives the labs no extra access.

| Number n of flags | Matched positions t | Strict lower bound on the gap in nats per flag |
| --- | --- | ---: |
| Every n from 8 | The larger of 1 and the integer part of n/18 | .030 |
| Every n from 500 | The integer part of 11% of n | .0085 |

The rows use different inputs. On **both** inputs the entire
survivor word and the entire loss word, separately, are
maximally mixed. On every nonempty subset I the initial
law of the orientations satisfies

```math
                  H(X_I\mid E_I)>|I|C.
```

This is Shannon entropy of the classical history probabilities
in the indicated basis. The unmeasured quantum system has a
different conditional entropy. Tracing Alice leaves orthogonal
symmetric states of the endpoint pairs, mixed according to
the edge law. Its entropy on I is $`|I|\ln 5+H(Z_I)`$ with
the bit word Z defined below. Subtracting the entropy of the
loss gives just $`H(Z_I)`$. The elementary classical ceiling
on every subset therefore tests a different quantity.

Take r independent repetitions of the prepared n flags.
For every positive integer r, product silence on high beats
the best joint conversation on low by more than the stated
gap times $`rn`$ nats. The lower bounds below have uniform
slack, so the gap persists on taking the supremum over r.
The first measurement and reply on low can each span
**all** the repetitions.

The bounds concern the inputs after preparation. Changing
the input, adding an instrument before this order or optimizing
over unrestricted local operations and classical communication
would ask a different question. The result leaves the general
channel capacity open. It is compatible with silence being
suboptimal on [other inputs](gain.md).

## How one bit becomes a physical block

Number the names 0 through 4 in a circle. Color an edge by
its cyclic distance, using bit 0 for distance one and bit 1
for distance two. The two colors give two five-cycles. Write
$`z(a)`$ for the bit of an edge a. Lift a logical bit by
the isometry

```math
 V|j\rangle=\frac1{\sqrt{10}}
    \sum_{\substack{x\ne e\\z(\{x,e\})=j}}
       |\{x,e\}\rangle_A |x\rangle_B |e\rangle_E .
```

For a unit vector of positive amplitudes $`u_z`$ on n bits,
apply this isometry at all positions. The resulting state
is exactly the public preparation with
$`\pi(a)=5^{-n}u_{z(a)}^2`$ for each edge word a, applying z
coordinatewise. Alice uses the single filter for the announced
permutation, with no reading of the colors. We use Z for the
logical word in the squared law. Its distribution is $`u_z^2`$.

Two facts let us work with much smaller objects.

* Tracing out Alice and the loss sends $`|j\rangle\langle k|`$
  to $`\delta_{jk}I_5/5`$ on Bob. The edge and loss determine
  the survivor and the bit, and each name occurs twice in
  each cycle. The same holds with the endpoints interchanged.
  At omitted sites the retained endpoint therefore factors as
  an independent maximally mixed state. At the other sites just
  lift the reduced logical density matrix by V.
* Given Z, E is uniform. Given E and Z, each survivor has two
  equiprobable choices in its cycle, independently. Conversely
  X and E recover Z. This proves, on every subset,

```math
          H(X_I\mid E_I)=|I|\ln 2+H(Z_I).
```

It remains to make $`H(Z_I)>|I|\ln(5/4)`$ while matching
the logical matrices. We arrange that on every set of j
positions up to t the common matrix is

```math
 (1-\eta) I_{2^j}/2^j+\eta |+\rangle_j\langle+|_j ,
```

where the plus vector has all entries $`2^{-j/2}`$. In
particular both inputs have the same small **positive**
coherences. Matching only the diagonal would be easier.

## A silent lower bound

On high take no first report. For each pair choose uniformly
from the six separating cuts of size two against three,
independently at different positions. On uniform independent
edges the conditional survivor is uniform in the box of sides
opposite E. Under the chosen input the cross entropy against
this same box distribution is still $`nb`$. Each orientation
remains fair given the edge and cut.

By the chain rule, divergence of the survivor posteriors
averaged under the actual loss and cut is at most the divergence
of the entire experiment from the uniform-edge experiment.
Only the initial word probabilities changed. This gives

```math
       Y_{\rm high}\ge nb-\bigl[n\ln 2-H(Z)\bigr].
```

At 500 flags our high input pays at most **four bits in the
entire collection** by this argument. The [large construction](matched-long.md)
explains how this is possible with 55 positions matched.
The [other half of the proof](matched-small.md) upper-bounds
the low yield even with feedback.

## Operational costs

For one n-flag preparation the public permutation needs at most
$`\lceil n\log_2 120\rceil`$ bits, the high reply
$`\lceil n\log_2 10\rceil`$, the sides n and the recovered losses
$`\lceil n\log_2 5\rceil`$. At eight these are 56, 27, 8 and
19 bits respectively. The low conversation uses the ceilings
of the binary logarithms of its two alphabet sizes for S and R.
Include the count records and any concentration messages.
The comparisons allow free classical communication, no initial
shared entanglement and no extra observations. The pure rank is
the number of positive histories at each loss and transcript,
at most four choices per position. Complete zero-credit aborts
by legal replies for upper bounds.

Use the [actual count probabilities](counted.md#two-normalizations),
with shortages and failures weighted by their probabilities.
On growth require vanishing mean infidelity and vanishing mean
infidelity times log rank per use, as in the
[error account](counted.md#what-repetition-costs). First take
repetitions at fixed survival probability. For a gap g in
nats per flag the corresponding differences of leading channel
coefficients are at least $`2g/(5\ln 2)`$ and $`g/(4\ln 2)`$
respectively, keeping the other count branches the same. Neither
comparison identifies the best rate at fixed survival.

## A finite error bound

For the two stated finite families, take a list of independent
high inputs with N flags in total. Each collection can have
its own eligible length. The allowance of t retained positions
applies separately to each collection.

Each high logical density relative to the uniform cube lies
between $`2^{-24}`$ and $`2^4`$. The short construction has
[cube amplitude c](matched-small.md#matching-positive-amplitudes)
at least $`\eta/2`$ by rationalizing the difference of roots.
In the [large construction](matched-long.md#high-input-from-a-field-product)
the smaller amplitude relative to the cube is at least
$`(\eta-p)/2\ge .00025`$ by the same argument. The upper
bound follows from uniformity within the parity classes or
field fibers. Thus the posterior density relative to the
uniform box, after normalization, lies between $`2^{-28}`$
and $`2^{28}`$ for each collection.

Sample a Schmidt label mathematically. Its surprise in bits
is the sum of N independent log box sizes and at most N/8
independent corrections in $`[-28,28]`$. The first terms
take the values 1 and $`\log_2 3`$ by fair orientation even
given all edges and cuts. The corrections are independent
across collections. Apply the bounded-sum inequality separately
with slack $`\delta N/2`$ on each sum. The probability of
falling more than $`\delta N`$ below the total mean M is at
most $`2\exp(-\delta^2N/784)`$ for $`\delta>0`$.

Target $`K=\lfloor M-\delta N-1\rfloor\ge0`$ Bell pairs.
At each announced pure label exclude Schmidt probabilities
above $`2^{-K-1}`$. Abort if the excluded mass exceeds half
or if a projection selects that part. Failure costs at most
twice the mean excluded mass. On success the normalized
probabilities are at most $`2^{-K}`$, enough for exact
conversion by [majorization](https://arxiv.org/abs/quant-ph/9811053).
With a product fallback the trace norm error is at most
$`8\exp(-\delta^2N/784)`$ plus twice the flag collection
failure probability. This bound uses the fixed table
parameters, before the optional growing-m limit.

## A place to challenge the proof

The low bound makes a second **mathematical draw** at the same
loss and public transcript. This allows a swap of the two
survivors without any change of probability. The subtle point is
that the likelihood of the original first answer still belongs
to the original survivor. Try this on the
[two-position calculation](../checks/marginals/physical.py)
before [working through the upper bound](matched-small.md).
A further question is how much of the separation survives if
a lab may coherently move information between blocks before
choosing these instruments.
