# Three answers fall short at every length

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

Can a third answer raise the leading high-loss rate to that of three
rails? **No, for any number of saved blocks in this measurement order.**
The input may be correlated across all positions. Both measurements
can use arbitrary probabilities, including zeros. The statement is
uniform in the input, the response and the length.

A [saved flag](counted.md) comes from five sites. Two sites were
occupied and just one excitation reached Bob. Alice retains a coherent
label of the pair. Collect n flags. In a fixed public preparation let
A be the word of pairs, X the surviving sites and E the other sites.
Bob announces S from X. Alice's one joint reply R from A and S
separates the two sites of every pair. Each reported outcome uses
one nonnegative square root. Thus coherence survives within that
outcome.

With at most three values of S the yield on repetition in nats satisfies

```math
 \boxed{\ H(X\mid E,S,R) < n(\ln(5/2)-.000781)\ }.
```

That leaves fewer than **1.32080136 ebits per flag**. The
[direct and split conversions](counted.md#two-normalizations)
give slopes below **.52832055** and **.52832066**, respectively.
A leading tie requires more than 1.32080208 ebits per flag.
Triple rail gives more than .52832083 ebits per unit of survival.

A third answer can still help. Biasing [a two-position input](biased-cycle.md)
gives a strict advantage over **every** bit on that same input. On a
[triple](grid-rows.md) it is even possible to preserve a flat grid of
16 words on one branch and delete a single word on another. Why does
the [winning list of product operators](triple.md) fail to settle
the question? An ordered protocol pays for every other loss and
orientation on those replies as well. Completeness of the products
alone gives no such order.

[Extended proof record](../paper/record.md) · [PDF](../paper/record.pdf) ·
[Editable source](../paper/record.typ) · [Reproduce the checks](../checks/README.md#the-preprint-and-its-companion-results)

## Where to look for a counterexample

Write $`D=(5/2)^n`$, $`d=2^n`$, $`Y=H(X\mid E,S,R)`$ and
$`\Delta=\ln D-Y`$. We need a lower bound on the deficit. A
leading tie requires

```math
 \frac{\Delta}{n}\le\ln(5/2)-\frac56\ln3
       =.000780491317396989\ldots .
```

| Flags | Obstruction and verification |
| ---: | --- |
| 1 and 2 | [Interpolation between integer support sizes](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths) suffices for every finite alphabet. |
| 3 | [The earlier triple bound](#why-three-flags-were-already-covered) works with any finite alphabet. Independently, [three missed words](three-words.md) give a deficit of at least .002352 with three answers. |
| 4–6 | [Changing one side](flag-counts.md) restricts the others. The lower bounds with three answers are .0031264, .003912 and .005025 nats per whole collection. |
| 7–24 | [Two opposite orders](opposite-chains.md) let two active orientations constrain every later step. There are 2,841 cases of cut counts and a continuous probability bound inside each one. |
| 25 onward | [Five cosine comparisons](long-flags.md) bound a prediction on the actual loss. The zero frequency alone suffices from 235. |

The [earlier frequency proof](three-answers.md) gives another
calculation from 21 onward. It applies also to larger alphabets
at longer lengths. The [obstruction at 20](twenty.md) remains
a test of the fixed prices in that proof.

The [four-answer proof](four-answers.md) also covers every length.
The [missing-letter proof](reversals.md) covers every finite first
report through six flags. The [later proof](noisy-seven.md)
extends that exclusion to seven. A leading tie here needs **at
least five actual first answers and at least eight flags**.
Neither number is known to suffice.
Different measurement orders, coherent changes of basis,
nonseparating replies and ordinary two-way capacity remain open.

## Why three flags were already covered

The [16 December edition](https://github.com/chris-hadad/two-way-quantum-communication/blob/29857a941bd8b9eb9187d4f133fde598919b1af7/damping/three-answers.md) listed lengths 3 through 20 as open for
three answers. It overlooked an implication of the [ordered
triple bound](triple.md). That result prices the mean positive
reverse coherent information when Bob's accumulated effect is
diagonal in the original survivor basis on each credited path.

In the [physical protocol](counted.md#what-each-lab-can-do)
stop just before concentration. Bob has announced the word of
sides of the survivor. Alice has read only the opposite endpoints
of her pairs. These equal the losses. At each fixed loss, Bob's
sides were already determined by the cuts. Neither readout
distinguishes the different survivors on the same loss row.

Bob's effect is his first likelihood times a side projector.
Pulling it through the announced permutation just permutes the
diagonal. The remaining state on each positive path is pure,
with squared Schmidt weights proportional to
$`p(e\cup x)b_s(x)q_s(r\mid e\cup x)`$ inside the side box.
Thus the reverse information on the path equals its Schmidt
entropy. The mean of these path scores is precisely Y, for any
joint preparation. Applying the earlier bound gives

```math
 Y\le\frac{21969}{8000}=2.746125 < \frac52\ln 3 .
```

This prices the attainable mean. The separate loss-extension
comparison in [Proposition 1](../paper/record.pdf) bounds all
distillation on repetitions by that same mean. The readouts
matter. Before Bob reports the sides, even an uninformative
first answer on uniform balanced crossings leaves one bit of
ambiguity per pair about which endpoint survived.

The old [four-by-sixteen lemma](table.md) applies directly
to these pure leaves. Cut the first position from the last two.
At fixed loss e the free words are indexed by at most four rows
and sixteen columns. A pair word $`e\cup x`$ meets a survivor
in the side box on either axis exactly when the indices on that
axis agree. Hence the two tables are the local squared weights
on the pair words and on the survivors. The [ordered price](triple.md#one-cut-of-three-signals)
reduces to the table price. The [integer calculation](../checks/table.py)
checks 967,329 supports after sorting.

## What a combined answer can hide

The [four-block extension](four-columns.md) allows larger groups
and a set of repeated positions. Here we give the three-block
case, which produces a larger gap per flag.

Consider an arbitrary number of flags. Bob can first describe a
likelihood by a tree. At each prefix u take a nonempty group G
of at most three unused positions, chosen by u. Query only
the survivor names in G using a stochastic kernel chosen by u.
Continue until each position has appeared once. Silent queries
are allowed. Let T be the fine transcript and let S be any
stochastic function of T alone. Measure S coherently, with one
square root of the total likelihood. T is a variable in the
calculation and need never be measured.

The [one- and two-flag estimates](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths)
and the preceding triple estimate give, in nats,

```math
 Y\le .915375 n + I(X;T\mid E,S,R).
```

To see this, first include T in the conditioning. For each
transcript apply subadditivity on its partition and keep just
each group's own losses in the corresponding entropy. At u
the earlier queries depend on outside positions alone. Thus
the pair law in G can be arbitrary, but orientations given
these pairs are still fair and independent of the outside
variables. Given the pairs and u, conditioning on the group
answer preserves independence from the outside variables.
Later queries never return to G. Integrating over the outside
variables therefore produces a legal joint reply on G, with
the continuation, S and R as labels. Its cuts separate the
pairs in G. This extends the [product argument](sums.md#grouping-and-one-limitation)
to groups chosen by earlier answers.

The entropy term at u consequently costs at most .915375 per
position times the probability of visiting u. Every path uses
n positions. Removing T from the conditioning adds exactly
the information term above. Exposing T rules out a leading
tie. A combined answer attaining a tie would have to hide
more than .00013524 nats per flag in that term for every
such factorization.

For example take four independent uniform crossings between
01 and 23, leaving site 4 unused. At each loss the four low
bits of the surviving names are independent fair bits. Let
T give the parity of the first three bits and the fourth bit.
Let S give their sum modulo two. With the fixed cuts as reply,
measuring S preserves three ebits. Measuring T preserves two.
The difference is exactly the conditional information term.
Erasing part of a record after measurement cannot restore
this coherence.

## What the different orientations share

For each possible s, let $`b_s(x)`$ be Bob's probability of giving
this answer at x. The total over s is one for every word, including
unused ones. Alice must use the same law $`q_s(r\mid a)`$ for
every reversal of the pairs in a. First imagine drawing r using
the pair law $`p(a)`$ before applying Bob's likelihood, separately
for each answer. With $`\mu_s(r)=\sum_a p(a)q_s(r\mid a)>0`$
the conditional pair law is

```math
 Q(a)=p(a)q_s(r\mid a)/\mu_s(r).
```

All pairs in its support cross the indicated cuts. They can
still be oriented by independent fair coins. An orientation i
specifies the survivor side at each position, giving a box
$`B_i`$ of all words on those sides. The loss word is on
the opposite sides. Call the larger side high and the smaller
low. The split is two and three on a balanced cut, one and four
on a singleton cut.

In the coordinates of any orientation a crossing pair word
is identified with the survivor and loss words $`(x,e)`$. The
law on pairs is the **same Q for all d orientations**. Let

```math
 t_i=\sum_{x,e}Q(x,e)b_s(x),\qquad
 P_i(x,e)=\frac{Q(x,e)b_s(x)}{t_i}\quad(t_i>0).
```

The actual probability of this answer, reply and orientation
is $`\mu_s(r)t_i/d`$. The reply and loss already determine i.
Define the following cost for each such choice, suppressing
s and r in its index.

```math
 G_i=\frac1D\sum_{x\in B_i} b_s(x)
      +t_i[\ln D-1-H_{P_i}(X\mid E)] .
```

Drop terms of zero weight. Then

```math
 \Delta=\frac1d\mathrm{𝔼}\sum_{s,i}G_i .
```

Indeed the first terms sum to d at every draw by the box
partitions and column sums. The sum of the $`t_i`$ has mean
d. We may couple the reply draws independently. We never
condition an entropy on an unused reply.

## What one answer can recover

At fixed answer, reply and orientation put $`r_x=DQ_X(x)`$,
$`\nu_x(e)=Q(e\mid x)`$ and let $`W_i`$ be the loss marginal of
$`P_i`$. Define the affinity

```math
 w_x=\sum_e\sqrt{\nu_x(e)W_i(e)} .
```

Use arbitrary normalized conditionals on null events. For $`f\ge0`$
and $`\lambda>0`$ define

```math
 K_i=D^{-1}\sum_{x\in B_i} w_x^2 e^{1-\lambda/r_x},
 \qquad 𝓡_i=[\ln K_i+f+\lambda-1]_+ .
```

Zero $`r_x`$ gives a zero summand. Zero $`K_i`$ gives zero
refund. A cell with positive refund is called active. We have

```math
 G_i\ge\frac{1-\lambda}{D}\sum_{x\in B_i} b_s(x)
               +t_i(f+\lambda-1-𝓡_i).
```

To see this with positive $`t_i`$, subtract the first term
on the right and divide by $`t_i`$. Dropping nonnegative
contributions from zero marginal entries leaves

```math
 \sum_{x:u_x>0}u_x\left[
 \frac{\lambda}{r_x}-1+\ln(Du_x)+D_{\mathrm{KL}}(\nu_x\Vert W_i)
 \right],
 \qquad u_x=(P_i)_X(x).
```

Here $`P_i(E\mid x)=\nu_x`$ on the relevant rows. Jensen
bounds the divergence below by $`-\ln w_x^2`$, by averaging
the square root likelihood ratio. Log-sum gives the lower
bound $`-\ln K_i`$. At zero $`t_i`$ the result holds directly.
Since $`z e^{1-z}\le1`$ at $`z=\lambda/r_x`$, we have
$`K_i\le1/\lambda`$. In particular $`G_i\ge0`$ at
$`f=0,\lambda=1`$.

For the four-flag and longer geometric tests it is enough to
bound the **total refund on any one reply** by M. Use the same
f and $`\lambda`$ for all replies at the given length. Write

```math
 J=\sum_s\max_x b_s(x),\qquad
 \sum_i𝓡_i\le M\ \Longrightarrow\
       \Delta\ge f-\frac{JM}{d}.
```

Only in the refund term did we replace $`t_i`$ by the largest
likelihood at s. We counted every survivor word. The maximum
can be taken independently of the joint preparation.

For $`n\ge4`$ even $`J\le3.0007`$ suffices. The smaller lengths
are covered for every finite alphabet. For the alternative
geometric proof at three flags we have a different extension. Choose three labels. For every
set of three distinct survivor words, sum the likelihoods of
all other answers on those words. It suffices for each total
to be at most .0114. The two conditions are distinct. A uniform
six-label report has $`J=1`$ but would fail this omission test.

## The scalar and projection tests

Here is the main geometric step from Appendix D of the record.
Let $`v=\sqrt Q`$ in the space of crossing pair words and take

```math
 C_i=\{x\in B_i:\sqrt{r_x}\, w_x\ge1/2\},\qquad m_i=|C_i|.
```

For positive size, project v onto the functions
$`\mathbf{1}_{C_i}(x) g(e)/\sqrt{m_i}`$ for arbitrary g.
Denote the projection by $`\Pi_i`$ and the lost squared norm
by $`\eta_i=1-\|\Pi_i v\|^2`$. When this is small the pair
law is close, in square root coordinates, to a uniform survivor
set independent of the loss.

Put $`A=m_i/D,\ \alpha=\lambda A,\ y=\sqrt{A r_x},\ z=yw_x`$.
The [scalar checker](../checks/flag_geometry.py) tests the following
for $`B\ge0`$ and $`0 < p\le\sqrt A/2`$.

```math
 (z/y)^2 e^{\alpha(1-y^{-2})}
 \le 1+\alpha(y^2-1)-B(y^2+1-2z)
       \quad(p\le z\le y).
```

```math
 A e^{1-\alpha}(\alpha-B)\ge\frac1{e\lambda_{\mathrm{out}}^2}.
```

Usually $`\lambda_{\mathrm{out}}=\lambda`$. Change it when
the exponential off the selected set uses the indicated
other price. The first inequality bounds each summand on
the set after division by $`e^{1-\alpha}`$. Off the set
use $`w_x^2\le1/(4r_x)`$ and maximize $`u^2e^{-u}`$ at
two. The second inequality bounds the divided summand by
$`(\alpha-B)y^2`$.

Since $`\sum_x y^2=m_i`$, the sum of the coefficients of
$`-B`$ is $`m_i`$ times the squared distance to the particular
vector with $`g=\sqrt{W_i}`$. Orthogonal projection minimizes
distance. This gives

```math
 K_i\le A e^{1-\alpha}(1-B\eta_i).
```

Hence at every active cell with the ordinary price,

```math
 𝓡_i\le U(A)-B\eta_i,\qquad U(A)=f+\ln A+\lambda(1-A).
```

To rule out an entire tail of sizes take $`B=0`$ at the
adjacent limiting value A. The unscaled correction has
sign $`(m_i-AD)(1-\alpha)\le0`$, also covering an empty set.
To test the first scalar inequality use concavity of the
difference in z. At $`z=y`$ the log derivative test reduces
to the endpoint and equality at one. At $`z=p`$ it is
enough to test the endpoint and the larger root of a quadratic
in $`y^2`$ when it gives a possible interior minimum. Appendix D.3
derives the polynomials. The grid in the proof encloses these
tests on continuous domains. It never rounds an input law to
a grid.

## Two orientations at once

For nonnegative g and h, if $`\|\Pi_i\Pi_j\|^2\le Z`$, then

```math
 g\eta_i+h\eta_j\ge L(g,h,Z)
   =\frac{g+h-\sqrt{(g-h)^2+4ghZ}}{2}.
```

Concatenate orthonormal bases of the ranges scaled by
$`\sqrt g,\sqrt h`$. The Gram matrix has diagonal blocks g
and h times the identity and cross norm at most $`\sqrt{ghZ}`$.
Its largest eigenvalue is bounded by that of the corresponding
two-by-two matrix. Subtract from $`g+h`$.

On changed axes write a and b for the opposing survivor tuples.
At a fixed a let $`A_a`$ be the set of common survivor choices
that put the first word in its selected set. Define $`B_b`$ for
the second word. For sizes $`m,\ell`$ the cross Gram matrix is
a repeated block, one copy per common loss tuple. Bound the
squared norm by the sum of squared entries in **one** block.

```math
 \|\Pi_i\Pi_j\|^2\le
  \frac{\sum_{a,b}|A_a\cap B_b|^2}{m\ell}
  \le\frac{\sum_{a,b}\min(|A_a|,|B_b|)^2}{m\ell}.
```

If every unit vector in each range gives an event fixed squared
masses p and q, Cauchy–Schwarz on the event and its complement
instead bounds the cross norm by
$`\sqrt{p q}+\sqrt{(1-p)(1-q)}`$. For survivor events in a
range these are fractions of its selected words. This is how
counts on one orientation constrain the posterior allowed
on another.

[Three words](three-words.md) · [Counting the short cases](flag-counts.md)
· [Opposite chains](opposite-chains.md) · [The long cases](long-flags.md)
