# When the entire survivor word is uniform

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

On the [original flags](sharing.md#physical-order-and-exact-score),
allow arbitrary public diagonal preparation, represented by a
law $`p`$ of the occupied word $`A`$, with independent fair orientations
given $`A`$. Suppose at that public outcome $`X`$ is uniform on **all**
$`5^n`$ survivor strings. The pair words can be very far from
independent. Bob may make an arbitrary joint positive diagonal
measurement. Alice can use the entire word and his report
to choose any crossing cuts, including singleton sides.

**Local theorem.** At each fixed $`n`$, for all sufficiently weak
measurements the yield is at most $`nh`$, $`h=(\ln6)/2`$ in nats.
In fact write each used likelihood as $`w_s(1+g_s(X))`$ with
$`w_s`$ its uniform mean, and take all $`\|g_s\|_\infty`$ sufficiently
small depending on $`n`$. Then

```math
Y\le nh-\frac{0.0003}{n}\sum_s w_s 𝔼_{\mathrm{unif}}g_s^2 . \quad\text{(1)}
```

The neighborhood is independent of $`p`$ and the number of reports
at that $`n`$. It may shrink with $`n`$. This is stronger than the
[fresh-word test](variation.md#what-happens-without-the-preliminary-filter)
in the allowed preparations, with a weaker numerical margin.
[An explicit quantitative version](radius.md) gives a stronger
loss coefficient, using a different argument. [Hidden translations](hiding.md) address the case in which
the cost per axis
merely tends to zero.

## Why the mixture of cuts matters

The following argument uses only one normalized likelihood
$`1+t g`$, where $`g`$ has uniform mean zero and variance one.
For each possible cut tuple $`C`$ use the reference with uniform
independent endpoints on its opposite sides and fair orientations.
Let $`a(A)`$ be a nonnegative density of mean one on those
crossing words, and keep its pre-likelihood mass separately.
The mixture over all cuts has word law $`p`$. For upper bounds
complete discarded branches with any crossing cuts.

Use the [quadratic calculation](variation.md#diagonalizing-the-comparison)
with $`\alpha=\ln(3/2)`$. Its reference charge averages to $`nh`$
on the full mixture even on this one report. Indeed at fixed
word, averaging the two orientations at $`i`$ in the resampling
term gives half the sum of the likelihood over all five choices
at $`i`$, independent of the actual crossing cut. The other survivors
are uniform jointly when averaged over $`p`$. No assumption of
uniformity of the pairs was used.

At zero strength equality requires only balanced cuts, with
$`a=1`$ on every used tuple. The uniform box condition at every
loss, first taking all small endpoints as losses and then all
large endpoints, forces this constancy, including the possibility
of zero rows. Write $`\pi(C)`$ for any such mixture. The survivor
law on it is a mixture of independent products with one-axis
law $`\rho_C`$ giving each small site $`1/4`$ and each large site
$`1/6`$. Its mean is uniform on whole strings.

Here is the optimized quadratic coefficient in a convenient
basis. On each axis under $`\rho_C`$ use the orthogonal spaces

* constants,
* $`O`$, the orientation contrast taking values $`+1,-1`$ on large
  and small sites,
* $`L`$, the centered contrasts supported on the three large sites,
* $`S`$, the centered contrast supported on the two small sites.

Decompose $`g`$ in their tensor product for this $`C`$. Let $`W`$ be the
total squared norm of terms containing $`L`$ or $`S`$, so $`W`$ equals the
mean variance within survivor boxes. Let $`P`$ be the squared norm
of terms having exactly three $`L`$ factors and otherwise constants.
The coefficient $`Q_C(g)`$ of the best branch excess in nats,
after optimization over $`a`$, has the following rule for $`2Q_C`$.

1. Orientation-only terms ($`W`$ excludes them) give zero. A term
   in $`W`$ containing $`O`$ costs its whole squared norm.
2. For a term containing only constants and $`k`$ active $`L`$ or $`S`$
   factors, let $`d`$ be the sum of the active side sizes. Multiply
   its squared norm by
   $`(\alpha d-1)^2/(2^k-1)-1`$.

Indeed, in the endpoint formula the $`O`$ factors give the mean-zero
variation across unused orientations. Without $`O`$ the optimal
coefficient on the corresponding endpoint product is
$`(\alpha d-1)/(2^k-1)`$. Orthogonality leaves no cross terms.
The only positive coefficient is that of $`P`$, less than 0.0026.
All other costs inside $`W`$ are above 0.0038. Let $`B`$ collect terms
in $`W`$ of support at least three containing $`S`$ or $`O`$. Each costs
at least 0.2, since with $`S`$ we have $`d\le3k-1`$. The smallest
margin there is at four. See [the scalar checks](../checks/flat.py).

## Three axes in counting measure

On a triple use the ordinary Euclidean norm over the labels.
Let $`G`$ be a tensor centered separately on all three axes.
At a balanced tuple use $`L`$ and $`S`$ as before and let $`O`$ now be the
**centered** line constant on each side. These three spaces are
orthogonal in counting measure. The orientation contrast here
is recentered by subtracting its arithmetic mean on all five sites. Call a projection bad if its
three letters are neither LLL nor OOO. Denote their joint
orthogonal projection by $`B_3`$.

Suppose on **one** of the three axes every site has probability
at least $`b`$ of belonging to the small side. The other two cuts
may be arbitrarily dependent. Then

```math
𝔼\|B_3 G\|^2\ge (b/14)\|G\|^2 . \quad\text{(2)}
```

Here is a proof. Normalize $`G`$ to unit norm. On the chosen axis,
give edge $`e`$ the probability of being the small pair divided by $`b`$.
The weighted degrees are at least one. For each edge the cost
may be minimized over all choices on the other axes. These are
nonnegative costs, so a lower bound for every extreme fractional
edge cover suffices.

For clarity, weights above one can be reduced to one. At a
minimum choose an extreme point of the original cover polyhedron.
This exists since the nonnegative polyhedron has no line and the
minimum is attained. In each connected component of its positive
edges there are at most as many edges as tight vertices. Otherwise
a nonzero perturbation preserving all tight degrees is possible in
both directions. A tree has at most one slack vertex. Except for
a single edge, every leaf must be tight (a slack leaf makes its
neighbor slack), so all its incident weights are one, making its
neighbors slack. Thus the tree is a star. A component with one
cycle has every degree tight, hence has no leaves. An even cycle
allows alternating perturbations. An odd cycle has all weights
one half. On five sites the options are the five-cycle, the
five-site star, or an edge together with a triangle or a
three-site star.

The bad cost dominates the squared $`S`$ projection on the chosen
axis. Its weighted sum uses half the weighted graph Laplacian.
For the two connected possibilities its gap on centered vectors
exceeds $`1/14`$ (at least $`(1-\cos(2\pi/5))/2`$).
For the two disconnected possibilities let $`v`$ be the unit centered
contrast constant on each of the components of sizes two and
three. Write $`G=v\otimes H+G'`$ with $`G'`$ orthogonal on that
axis and $`\gamma=\|G'\|^2`$. The $`S`$ cost is at least $`\gamma/2`$
by the component gaps. It suffices to consider $`\gamma < 1/7`$.

On an edge inside the three-site component $`v`$ has $`L`$ and $`O`$ squared
projections $`5/9,4/9`$ respectively, and no $`S`$ projection. The
other two axes' LL and OO projections are orthogonal. Thus at
most $`5/9`$ of the energy of $`v\otimes H`$ can be in LLL and OOO
combined. The triangle inequality gives a bad norm on each
such edge of at least
$`(2/3)\sqrt{1-\gamma}-\sqrt\gamma`$. Their total edge weight
is at least $`3/2`$. Even at $`\gamma=1/7`$, this weighted squared
cost exceeds $`1/14`$, proving (2).

## Hiding the choice of a triple in the rest of the word

Merely summing a bound conditional on every other axis could
charge a high-order term many times. Use the following auxiliary
randomization in the proof. Given $`C`$ choose $`Z_i`$ independently
uniform on each small side, and given $`Z`$ draw the $`X_i`$ independently
from

```math
q_{Z_i}=(5/6)\,{\mathrm{uniform}}_5+(1/6)\,\delta_{Z_i}.
```

This gives exactly $`\rho_C`$ per site. Since $`X`$ is jointly uniform,
$`Z`$ is jointly uniform too. The matrix from $`Z`$ to $`X`$ is invertible,
with eigenvalues one and $`1/6`$. In particular, for any triple $`T`$
and any fixed $`Z_{-T}`$, each site of any axis in $`T`$ has probability
$`2/5`$ to belong to its small pair under the conditional cut law.
Indeed $`Z_i`$ is uniform and, given $`C`$, uniform within that pair
independently of $`Z_{-T}`$.

Average $`g`$ over the axes outside $`T`$ using $`q_{Z_i}`$, and center
in the counting norm on each of the three remaining axes.
This gives a tensor $`G_T`$ depending only on $`Z_{-T}`$. Apply
(2) conditionally with $`b=2/5`$. On summing over $`T`$ we obtain

```math
\begin{aligned}
 𝔼 B &\ge \frac1{216}\sum_T 𝔼\|B_3G_T\|^2\\
 &\ge \frac1{35\cdot216}\sum_T 𝔼\|G_T\|^2\\
 &\ge \frac1{35}𝔼 P .
\end{aligned} \quad\text{(3)}
```

To check the first and last steps, fix $`C`$ and expand in the
$`\rho_C`$ basis. Centering on an axis of $`T`$ kills a constant.
The squared counting norms of $`L`$, $`S`$ and $`O`$ divided by their
squared $`\rho_C`$ norms are respectively $`6,4,24/5`$ after
centering. Their images stay orthogonal. On an outside axis
averaging with $`q_{Z_i}`$ kills $`L`$ and $`O`$. For $`S`$ the result is
the original small-site contrast at $`Z_i`$ divided by six,
of squared norm ratio $`1/18`$ in the law of $`Z_i`$ given $`C`$.
This is orthogonal to constants. Thus no cross terms remain.
Each $`P`$ term appears in the last sum with factor 216.
A bad term of total support $`k`$ can contribute to the first
sum after division by 216 at most
$`\binom k3 (1/18)^{k-3}`$ times its squared norm, at most
one for $`k\ge3`$. Only terms in $`B`$ can contribute there.
This handles high-order dependence on a hidden selector.

## Strictness and finite neighborhoods

The coefficient bounds and (3) give
$`2𝔼 Q_C\le -0.0025𝔼 W`$.
Indeed $`0.0026+0.0025 < (0.2-0.0025)/35`$.
To see a definite margin, condition on $`X_{-i}`$. The conditional
cut distribution still gives each site small-side probability
$`2/5`$, since the remaining $`X`$ coordinate is uniform. For any
centered slice $`u`$ on this coordinate the mean within-side variance
is at least $`5/18`$ of its uniform squared norm. The total second
moment is $`\|u\|^2/5`$ in counting notation, and the second moment
of the side means is
$`(13/72)𝔼(\sum_{j\in{\mathrm{small}}}u_j)^2\le(13/72)(4/5)\|u\|^2`$.
Within-box variance dominates this further conditioned variance.
Sum over axes and divide by $`n`$. The sum of the uniform one-axis
conditional variances is at least the full variance by the
orthogonal product expansion. Hence $`𝔼 W\ge5/(18n)`$.

Finally, at a fixed $`n`$ all used branch densities $`a`$ of mean one
range over compact simplices and $`g`$ over a compact sphere. At
zero the optimum on a balanced branch is uniquely constant.
The Hessian cost on mean-zero deviations of $`a`$ is at least
half their squared norm, by the [endpoint decomposition](variation.md#diagonalizing-the-comparison).
Thus the maximizing density lies within $`O_n(t)`$ of one for
small $`t`$. More explicitly, compactness first localizes it to
a neighborhood of one. There the Taylor bound is a negative
quadratic plus $`O_n(t\|a-1\|+t^2)`$ and a smaller remainder,
and one itself loses at most order $`t^2`$. The optimized excess
is consequently at most $`t^2 Q_C(g)+O_n(t^3)`$. Unbalanced
branches have a fixed strict deficit at zero, uniform over $`a`$.

If (1) failed for one normalized report along $`t\to0`$,
take a convergent subsequence of its directions, pre-likelihood
masses, priors and kernels. The limit must attain equality at
zero, so it is precisely a mixture considered above. For an
upper bound drop the nonpositive unbalanced branches. Divide
by $`t^2`$ and use (3) at the limit. The result is at most
$`-0.0025\cdot5/(36n) < -0.0003/n`$, a contradiction.
The bound for one report is uniform at each $`n`$. Average with
the actual weights $`w_s`$ to get (1). Constant reports use
the ordinary early bound. This argument does not apply
a smooth expansion to branches of vanishing mass.

## Nearly uniform preparations

For a sum of full-alphabet centered triple tensors, with optional
terms of lower order, the tensor $`G_T`$ above is just the $`T`$
term and does not require sampling the other axes. At an
unperturbed equality mixture, the averaged optimized quadratic
coefficient is nonpositive if **each active triple** contains
an axis with every site's small-side probability at least
0.14. Indeed (2) now gives $`𝔼 B\ge0.01𝔼 P`$,
and $`B`$ costs at least 0.28 for support three, more than enough.
If the score is a function of at most two axes the positive
part is absent directly.

The survivor probability of a site equals $`1/6`$ plus its
small-side probability divided by 12. In particular a marginal
divergence from uniform at most 0.0008 nats suffices by Pinsker.
Thus in this quadratic test a positive coefficient requires a
triple **all three of whose axes** have an underrepresented
site. This does not prohibit spending the entire allowance on
a small fraction of the signals. At fixed $`n`$ the compactness
argument also gives a neighborhood of the exact full-law
condition for the unrestricted quadratic obstruction. Neither
conclusion gives a length-independent neighborhood.
[Hiding a codeword](hiding.md) explains why the distinction
matters.
