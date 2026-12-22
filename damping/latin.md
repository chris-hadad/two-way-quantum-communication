# What wins in the weak limit

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

In the [response spectrum](response.md#the-two-spectra) the
only positive terms have three centered contrasts on large
sides, with eigenvalue $`\Gamma`$ for **twice** the quadratic
coefficient. On a triple the all-large cube has probability
$`1/8`$ under a fixed uniform crossing law. On that cube project
a direction $`|g|\le1`$ onto functions centered along all three
coordinates. The projections commute. Its squared norm is at
most the average variance along any one family of lines.
Three numbers in $`[-1,1]`$ have variance at most $`8/9`$,
by separate convexity and checking the corners. Consequently
$`Q_c(g)\le\Gamma/18`$ for every tuple c.

Equality requires the absence of all negative components.
The function is constant on every other side pattern.
On the cube it equals a constant plus a term with zero sum
on every line in every direction. Every line has two values
of one sign and one of the other, all of magnitude one.
All line means coincide, so the minority locations form a
Latin square. Conversely every such square gives equality.
The [independent argument](#why-the-limiting-prior-cannot-stay-fixed)
shows that two different cut tuples cannot maximize the
same direction. An optimal sequence for a symmetric sign
must approach the uniform crossing law of a maximizing cut
along a convergent subsequence. Holding that limiting prior
fixed instead prevents the positive coefficient. The next
construction shows how little movement of the prior suffices.

## Balancing the two physical columns

Use sites $`0,1,2`$ as marks and $`3,4`$ as neutral. On the main
tuple $`c=(34,34,34)`$ the marked letters occupy the large
sides. For a triple of marks set

```math
\begin{gathered}
 l(x)=1-2\mathbf1_{\{\sum_i x_i=0\bmod3\}},
 \\
 h(x)=l(x)-1/3,\\
 K=(9\ln(3/2)-1)/7 .
 \end{gathered}
```

Use sign likelihoods $`(1+s t g_t(x))/2`$, $`s=\pm1`$. Take
$`g_t=l`$ on the marked cube and a bounded constant on each
other side pattern for now. In the notation of the response
proof, the linear forecast adjustment is exactly $`K h(y)`$
on the main cut, where y is the word of the three marked
endpoints. Indeed only the all-large centered term survives
in k, with factors $`1/8`$ from the three averages and $`8/7`$
from inverting the centered operator.

Write $`\mu_r`$ for the uniform crossing law on any balanced
tuple r. For the auxiliary tuples each small side must
contain at least one mark. If it contains one, select that
mark as $`u_i`$ with factor $`j_i=1/2`$. If it contains two,
select the omitted mark with factor $`j_i=-1`$. Set
$`v_r=K h(u)\prod_i j_i`$ there and zero on other tuples.
Then

```math
\begin{gathered}
 \sum_r v_r\mu_r=\mu_c K h,\quad
 \sum_r v_r=0,\\
 \sum_r|v_r|=192K .
 \end{gathered}
```

Indeed the [crossing inverse](response.md#forecasts-at-a-single-cut-tuple)
applied to a centered one-axis function of the marked
endpoint on the main cut gives precisely these factors.
For a small part D and marked letter x, summing its inverse
coefficients over the two neutral endpoints and dividing by
six gives
$`1/3-|\,\{3,4\}\setminus D\,|\mathbf1_{x\notin D}/2`$.
Constant terms vanish. Apply this on all three axes and use
the zero line sums. Each choice of u contributes total
absolute factor eight and $`\sum_u |h(u)|=24`$.

Take these pre-sign masses on crossing words.

* At c take $`\mu_c(1+s t K h)`$.
* At every auxiliary r take $`t(|v_r|-s v_r)\mu_r`$.

Divide all by $`1+192Kt`$. Their sum over cuts is the same
prepared prior at **both** signs,

```math
p_t=(\mu_c+t\sum_r |v_r|\mu_r)/(1+192Kt).
```

The entries are nonnegative for small t. Alice uses this
prior in the public preparation and the corresponding
conditional reply probabilities after learning the sign.
Neither party obtains a latent choice of cut before that
reply. At omission, the displayed mixture itself realizes
$`3B`$ on the same prior.

For the actual sign the main contribution after the common
linear subtraction is $`Q_c t^2+O(t^3)`$, since its linear
tilt equals k. Each uniform auxiliary law has no remaining
linear term. Its mass is $`O(t)`$, so the total auxiliary
change is $`O(t^3)`$. This attains the coefficient in
[the length theorem](weak-length.md). To make the actual signs
equiprobable, set the outside constant so that
$`𝔼_{p_t}g_t(X)=0`$, using the survivor marginal.
It tends to $`-1/21`$ since the cube probability tends to
$`1/8`$ and its conditional mean to $`1/3`$. Adding a term
$`t(\mathbf1_{333}-\mathbf1_{444})`$ outside and recentering
there distinguishes all five names. The leading term is
unchanged. The outside values remain strictly within the
allowed range. The formulas use $`O(t)`$ changes in a fixed
finite alphabet with positive within-cut conditional bases.

## A rational finite experiment

For a short [replay](../checks/latin_gain.py) instead set the outside
constant to zero and keep the two exceptional words.
Take $`K=378455/10^6`$ and $`t=1/80000`$. This finite version
does not impose exact equipoise. Every orientation at
every occupied word uses the actual sign probability,
including multipliers $`1\pm t^2`$ on the two exceptional
words. We count 370 and 361 positive cut tuples for
minus and plus, respectively. All 1,000 pair-word
probabilities are positive. The 1,263,168 positive cells
form 91,375 pure labels of ranks 8, 12, 18 and 27.

The gain over omission is between $`9.2667073214`$ and
$`9.2667073215`$ in units of $`10^{-15}`$ **bits per triple**.
Tying the two neutral names back together increases the
gain by $`5.5004404915\ldots\cdot10^{-22}`$ bits at these
replies. Reversing the replies loses more than $`5\cdot10^{-11}`$
bits against omission. At twice the original strength the
gain is negative. At $`t=1/86000`$ it exceeds $`9.42\cdot10^{-15}`$
bits. The two signs and all positive orientations enter
the entropy sum. For an independent check, the direct
construction can be expanded by summing the signed
factors over the possible small sides crossing each
edge. The zero line sums leave exactly the cancellation
on the main tuple. Each positive
conditional Schmidt probability exceeds $`1/32`$.

This is a sharp **asymptotic direction** with a genuine
finite effect. The [retuned weak product](weak-lines.md)
still earns more. On a main cut of that example the
two-mark direction has only one third the maximum
quadratic coefficient because its centered product
has variance $`(2/3)^3`$ within the cube. A comparison
at finite strength also needs
to pay for the other cut masses.

## Why the limiting prior cannot stay fixed

A fixed direction cannot maximize on two different cut
tuples. At a coordinate where the tuples differ, take a
letter large for the first and small for the second.
On the plane with this value fixed the Latin property
for the first tuple would give three distinct rows.
For the second tuple two of those letters have the same
side and the rows must agree.

Suppose a sequence of pair laws and symmetric signs
approaches the sharp quadratic coefficient as the
strength tends to zero. At omission, equality in the
mean log box bound requires only two-versus-three
cuts. A positive cut allocation must have uniform
conditional survivor probabilities in every nonzero
box. Its density relative to the uniform crossing
law must therefore be a fixed point of the resampling
operator P, hence constant. Zero boxes obey this
conditioning identity as well. A limiting equality
prior is a mixture of the corresponding uniform laws.

Indeed, after merging duplicate responses the laws
live on finite sets. On a convergent subsequence,
continuity gives omission equality at the limit.
The [common quadratic price](response.md) there
averages to the mixture mean of the fixed-cut
coefficients. No cut exceeds the sharp value, and
the limiting direction maximizes only one. The
prior must therefore converge along that subsequence
to the single uniform crossing law.

Hold precisely that law fixed. On every other tuple
only a proper subset of its crossing words is available.
For each feasible such tuple the compact set of
normalized allocations therefore has a strict omission
gap. Singleton tuples also have a gap. On the retained
tuple, use the actual conditional forecast from the
fixed law and sign. Its prices are uniformly $`3B+O(t)`$.
For small t every competing tuple costs less in yield
than the same word masses priced with this forecast.
Thus using the retained cut alone stays optimal and
its yield cannot exceed omission. The positive
coefficient needs the small changes of the preparation.
