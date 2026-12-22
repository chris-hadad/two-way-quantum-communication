# Three coupled successes with any number of replies

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

**Theorem.** On a triple of five-site, weight-two probes
with exactly one survivor each, take any finite local
protocol with two-way classical communication. Either
party may go first and may return to the same signals.
Use the mean of the positive part of the final reverse
coherent information $`S(A)-S(AB)`$, with arbitrary rejection.
On each credited path, refined to individual local Kraus
operators, require Bob's accumulated **effect on the input**
to be diagonal in the original 125 survivor labels. Allow
arbitrary nonnegative entries including zeros, arbitrary
intermediate operations, and arbitrary joint Alice operations.
No prior entanglement or other quantum channel is supplied.

Then the mean in nats per triple is at most

```math
\frac{21969}{8000}=2.746125 < \frac52\ln 3 .
\quad\text{(1)}
```

That is **3.961821 bits** rounded up, below the threshold
of 3.96240625… for improving the linear coefficient. The [complete product list](#the-complete-list)
without a local order gives 3.965084 bits rounded. Local order thus makes a measurable difference even with
a genuine interaction among all three signals. The best
local score in this class is at least the [joint crossing
value](gain.md#checking-the-difference), just above
3.877443751081782 bits, and below 3.961821 bits. A [bank version](#banks-and-where-the-condition-matters)
allows joint operations at Alice. The [next comparison](senders.md)
allows a choice of hashing direction and gives a condition
for bounding further distillation. The unrestricted rate
remains open.

## Mass on the original inputs

For one block the no-jump and jump matrices are
$`\mathop{\mathrm{diag}}\nolimits(1,\sqrt v)`$ and $`\sqrt{1-v}|0\rangle\langle1|`$.
Alice keeps orthogonal labels of the ten equally weighted
occupation pairs. Bob counts survivors publicly. The
one-count probability is $`2v(1-v)`$ and the conditional
purification of three such successes is

```math
\frac1{\sqrt{8000}}\sum_S\sum_{x\in S}
                |S\rangle_A |x\rangle_B |S\setminus x\rangle_E .
```

Here membership, union and removal are coordinatewise.
The unavailable loss tuple $`E`$ has one site per signal.
Work with unnormalized local weights $`\alpha_S,\beta_y`$,
the squared column norms of the two accumulated operators
on **all** $`1000\cdot125`$ pairs of input labels. Each starts
at one. At a split one list is unchanged and the other
is divided into lists summing to it entrywise by local
completeness. This holds for arbitrary intermediate bases,
zeros and complex Kraus operators. Refining local instruments
in the proof need not reveal additional data to a speaker.

On a credited path Bob's nonzero columns are orthogonal.
Its probability is $`p/8000`$ with
$`p=\sum_S\alpha_S\sum_{x\in S}\beta_x`$. At $`p > 0`$ use the
classical law proportional to $`\alpha_S\beta_x`$ on hits.
As in the [two-signal result](unequal.md#labels-and-two-experiments),
the signed score is at most

```math
H(S)-H(E)=H(X\mid E)-H(X\mid S).
\quad\text{(2)}
```

Indeed the quantum score is $`S(B|E)`$ on the purification.
Restore Bob's orthogonal labels by isometry. Apply independent
site signs jointly to survivor and loss in the proof. Their
product labels $`S`$ exactly. Averaging can only increase
conditional entropy by concavity and invariance under local
unitaries. The result has orthogonal rank-one blocks by word
and a diagonal loss marginal. This proves (2) for arbitrary
overlap of Alice's columns. Diagonal local filters attain
equality. Coarse outputs are bounded by their refined mean
by convexity of clipped negative conditional entropy, provided
the credited refinements qualify. We need no formula for the
physical probability of a discarded nondiagonal path.

## One cut of three signals

Use coordinate 1 as the row axis and the pair 2,3 as the
column axis, **without factoring its weights**. Write $`S=(T,U)`$
and $`y=(i,j)`$ in this order. Membership $`j\in U`$ requires
both column incidences. Let $`p_R,p_C`$ be the sums of all
$`\alpha_S\beta_y`$ retaining just the row incidence and just
the column incidence, respectively. The full mass $`p`$
retains both.

At each crossing of a row occupation $`T`$ with a column
label $`j`$ define

```math
\begin{aligned}
 A&=\alpha(S_R=T), & Q&=\alpha(S_R=T,j\in S_C),\\
 C&=\beta(Y_C=j), & V&=\beta(Y_R\in T,Y_C=j),\\
 f&=A-kQ, & g&=C-hV.
\end{aligned}
```

These are sums of weights, without normalization.
Put $`k=14.5`$, $`h=6`$ and
$`G_1=\sum_{T,j}[fg-(-f)_+(-g)_+]`$.
For $`G_2`$ exchange the axes **and the thresholds**,
using 6 in the first factor and 14.5 in the second.
With $`(a,b,c,d,L)=(.061,1.68925,.021,.0082,.005)`$ define

```math
\begin{aligned}
P&=a\|\alpha\|_1\|\beta\|_1+b p+c p_C+d p_R\\
 &\quad +\tfrac{L}{2}(G_1+G_2).
\end{aligned}
\quad\text{(3)}
```

The subtracted product of positive parts is convex in
each laboratory's weights separately. Thus $`P`$ is separately
concave and homogeneous. Summing the children's prices
never exceeds their parent's price. A general product list
has no corresponding intermediate hypotheses.
On point masses with neither incidence, column only, row
only and both, respectively, (3) is $`a+L`$, $`a+c-L(k-1)`$,
$`a+d-L(h-1)`$ and $`a+b+c+d`$. All are positive. Thus $`P`$
is nonnegative by separate superadditivity even on completely
discarded outcomes.

With uniform Bob weights both second factors $`g`$ are
negative, because $`h > 5/2`$ and $`k > 25/4`$. The crossed sums
are therefore nonpositive for **every** starting Alice
prior and vanish at the original uniform prior. Dividing
the root price by the initial hit mass bounds the mean by

```math
a\,125/8+b+c\,5/2+d\,25/4=21969/8000 .
```

It remains to prove that the price actually covers the
leaf. Counting just the number of compatible words loses
the distinction between the complete product list and a
local procedure. Also, pricing a single possible loss can
discard contributions from other hits on the same word.

## Keeping every hit

Here is the extension of the [random-subset argument](hits.md)
needed for a column with **two** sites, one per signal.
It works with either orientation. At fixed loss $`e`$ there
are four free row labels and sixteen free column labels,
those avoiding the respective lost sites. A cell $`x`$
determines its word $`S_x=e\cup x`$. Among the free cells
only $`x`$ hits that word. Define $`s_S=\sum_{y\in S}\beta_y`$.
Keep each free $`x`$ independently with probability
$`\beta_x/s_{S_x}`$, zero at zero denominator. On kept cells
use weights $`z_x=\alpha_{S_x}`$ and $`t_x=s_{S_x}`$, zero
elsewhere. This randomization belongs only to the proof.

The [four-by-sixteen lemma](table.md) applies to these two
tables. The lifted row and column matches are precisely
equalities of their respective labels. The two crossed
sums are $`G(z,t)`$ and $`G(t,z)`$ from that lemma. A crossing
with an incompatible fixed label has a zero factor or
the corresponding full sum as specified in (3). For example
a column outside the free set has $`C=0`$. Here and below
expectation is taken separately for the random table at
each $`e`$.

Write $`m_x=\alpha_{S_x}\beta_x`$, $`p_e=\sum m_x`$ and
$`m'_x=z_x t_x`$, $`p'=\sum m'_x`$. Their respective means
are $`m_x,p_e`$. Convexity of $`u\ln\,u`$ gives

```math
𝔼[p'H(m'/p')]\ge
       p_e H(m/p_e)+\sum_x m_x\ln(\beta_x/s_{S_x}).
```

Indeed $`𝔼[m'_x\ln\,m'_x]=m_x\ln(\alpha_{S_x}s_{S_x})`$
on positive terms. Summing over $`e`$ covers $`p`$ times
(2) and the left side is nonnegative. This pays for
clipping at zero, not clipping on fictitious loss flags.

Expand (3) into a bilinear part and the two subtractions.
The bilinear part has positive coefficients on all four
incidence types. A hit pair $`(S,y)`$ occurs in a random
table only at $`e=S\setminus y`$ and its expected product
is $`\alpha_S\beta_y`$. For a miss the representing cell
$`x\in S`$ differs from $`y`$. If both are free the expected
product is $`\alpha_S(\beta_x/s_S)\beta_y`$ by independent
retention. Otherwise it contributes zero. Summing these
over $`x`$ costs at most $`\alpha_S\beta_y`$.

For each subtracted term we need the **reverse**
comparison. Fix $`T,j`$ and consider $`(kQ-A)_+(hV-C)_+`$.
Suppose $`V > 0`$, set $`K=k-1`$, $`H_0=h-1`$, $`D=C-V`$, and
write $`v_i=\beta_{ij}`$ for $`i\in T`$. For every $`S=(T,U)`$
with $`j\in U`$ and every $`i\in T`$ use the loss
$`e=S\setminus(i,j)`$. These are distinct as $`T,j`$ are fixed.
Conditional on keeping this cell, the two positive matched
terms in the random crossing use $`\alpha_S,s_S`$. The
unmatched sums on its row and column are independent since
they use disjoint other cells. The latter has mean at most
$`D`$ and the former has mean

```math
O_{S,i}=\sum_{\substack{m\ne j\\m\ {\mathrm{free\ at}}\ e_C}}
  \alpha_{T,e_C\cup m}\frac{\beta_{im}}{s_{T,e_C\cup m}} .
```

Take zero fractions at zero denominator. In particular a
different column may agree with $`j`$ in **one** coordinate.
An unmatched row for the exchanged orientation may be
incompatible at a lost site and is then absent, which
only reduces the upper bound $`D`$. Jensen on each factor
shows that this loss pays at least

```math
\frac{v_i}{s_S}(K\alpha_S-O_{S,i})_+(H_0s_S-D)_+
 \ \ge\ \frac{v_i}{V}(K\alpha_S-O_{S,i})_+(H_0 V-D)_+ .
```

Here $`s_S\ge V`$ and zero $`v_i`$ requires no conditioning.
In the sum of all $`O_{S,i}`$ a contribution determines a
word $`(T,U')`$ with $`j\notin U'`$ and a hit $`(i,m)`$ on it.
These data uniquely recover $`e_C=U'\setminus m`$ and
$`U=e_C\cup j`$. Some data never arise. Their hit fractions
on a given word sum to at most one. Thus
$`\sum_{S,i}(v_i/V)O_{S,i}\le A-Q`$. Since $`\sum_i v_i/V=1`$,
summing the lower bounds and using convexity of the
positive part recovers at least the desired subtraction.
At $`V=0`$ this is immediate. This proves that the sum of
expected table prices cannot exceed (3), completing (1).

## Banks, and where the condition matters

Start with independent publicly counted successes.
Bob may choose fresh triples based on all earlier
classical reports and return to opened triples arbitrarily.
Keep the quantum registers at Bob for different triples
separate, using only classical control across triples.
Alice may operate jointly. Require the stated accumulated
effect per opened triple on each credited refined path.
A processed triple kept aside on such a path still has
to qualify. Measure any unused and untouched receiver
labels in the site basis for the upper estimate, at no
credit for them.

At an opening put every other system, except this triple's
receiver and loss, inside the Alice vectors **in the proof**.
The untouched triple has uniform survivor given its word.
Earlier operations can change the word vectors arbitrarily.
The initial weights and price ratios are exactly those
allowed in (3). Later messages either split this receiver
list or act on the enlarged other side, so the tree proof
applies conditionally at each opening. On a pure path
strong subadditivity and the chain rule give
$`S(B_{\rm all}|E_{\rm all})\le\sum_g S(B_g|E_g)`$.
Use positive parts and sum over the actual opening
probabilities. Private refinements, arbitrary orders of
processing and a variable number of triples cause no extra
cost in this upper bound. Thus (1) holds per expected
opening, even if the final hash is credited on the entire
bank. A later joint receiver register that can steer a
different triple is outside the argument. Merely knowing
a terminal factorization across triples does not give the
needed local prefix splits.

Use the [physical rate calculation](guesses.md) with
$`Y=(21969/8000)/\ln 2`$ as an upper comparison for this
score. The direct slope is below .528243 and the eight-site split
slope below .528273. The
argument needs the original basis. Even a fixed balanced
change of modes can leave a second compatible cell on
one free word, as in [the double-occupation example](basis.md#where-the-change-of-basis-stops).
The comparison does not price arbitrary joint distillation
after the credited filters.

## The complete list

For the [larger permission](sector.md) take one
fixed lost site in each coordinate. Relabel the
remaining sites $`0,1,2,3`$. Use the following
16-word codes with the indicated probabilities.

| Code | Probability |
| --- | ---: |
| A two by two by four box | $`93/104`$ |
| $`(a,b,a+b \bmod 4)`$ over all four values of $`a,b`$ | $`6/104`$ |
| Two cubes with side two, disjoint on all axes | $`5/104`$ |

Permute coordinates uniformly. Delete one uniformly
random word with probability $`3/8`$. For each resulting
code of size $`m`$ project on the words formed by adding
the fixed losses to these cells at Alice, and onto
the cells at Bob. Include all independent relabelings
of the five sites on the three axes, with effect scale
$`8000 w/[m (5!)^3]`$ for code probability $`w`$. The
only physical hits are the matching cells, all with
the same loss. They yield $`\log_2\,m`$ bits.

To verify completeness let $`d_J`$ count ordered pairs
of codewords agreeing outside a coordinate set $`J`$,
divided by $`m`$. Before deletion the means for one
and two coordinates in $`J`$ are $`33/13`$ and $`83/13`$.
Deletion multiplies the excess over one in expectation
by $`39/40`$. The means become $`5/2`$ and $`25/4`$.
For the empty set the mean is one and for all three
it is $`125/8`$. Subtracting values on proper subsets
recovers all eight exact mismatch counts. By site
permutation symmetry the effects sum to one on each
input of each type and they have no off-diagonal
entries. The mean is $`(3\log_2 15+20)/8`$ bits.
The [same list fails the order test](senders.md#controls-on-phases-and-on-a-complete-list).
A [different, coherent list](coherent.md) shows a
limitation of this proof beyond the diagonal effects.
