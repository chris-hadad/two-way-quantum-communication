# How much can Bob measure on three five-site blocks?

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

Take [three successful blocks](pool.md#threshold-and-matched-strategy).
Before any further messages the [sector bound](sector.md)
exceeds the three-rail benchmark by about 0.003378 ebits per
triple. Does a measurement spend that margin? **If Bob goes
first, every nontrivial projective measurement does**, even
if he keeps the full quantum state in each outcome. Some
exchanges of messages have the same limitation.

Start with independent uniform five-site blocks, each with two
excitations. Bob announces the number of survivors in each
block. Take three with one survivor each. A triple is fresh
if the three signals are independent copies of the conditioned
state and independent of the earlier history when opened. The
labs share no entanglement in advance and cannot access losses.

Write $`R=(5/2)^3=125/8`$. We measure a saving $`s_0`$ in nats per
triple by how far we can lower the ceiling $`\ln R`$ for reliable
distillation. To exclude a leading gain over three rails at
high loss it suffices that $`s_0\ge b`$, where

```math
b=\ln R-\tfrac52\ln3=0.00234147395\ldots .
```

**Theorem.** Each row gives a lower bound on the saving when
the labs open each fresh triple as indicated. The measurements
have public outcomes. We allow arbitrary subsequent collective
processing by [completely PPT-preserving operations](sector.md).
The last column bounds the leading coefficient in ebits per
channel use per unit survival, rounded up.

| Opening of each fresh triple | Saving | Upper coefficient |
| --- | ---: | ---: |
| Bob makes any nontrivial projective measurement | 0.0097575192 | 0.526895 |
| Bob uses any instrument with effects of rank at most 110 | 0.00239172 | 0.528312 |
| Alice excludes a sum residue, then Bob makes any nontrivial projective measurement | 0.00257243688 | 0.528277 |
| Bob makes any first report, Alice excludes a sum residue, then Bob finishes with cumulative ranks at most 85 | 0.00238103 | 0.528314 |
| Bob's first effects are within 13% of scalar, Alice excludes a sum residue, then Bob makes any nontrivial projective measurement on the retained support | 0.00240306 | 0.528309 |

Three rails has coefficient $`\log_2(3)/3=0.52832083\ldots`$.
A projective measurement is nontrivial if it has at least two
nonzero outcomes. Ranks refer to the **effects on Bob's original
125-dimensional input**, including every preceding operation of
his on this path. The rank tests allow arbitrary eigenvalues,
complex bases and entangled vectors across the three signals.
A projection on an ancilla can induce a full-rank unsharp effect
on the input.

In the [exclusion](#sharp-measurements-and-a-coupled-alice-announcement),
Alice reports a residue modulo five that the sum of her six
site labels cannot equal. The [last row](#bob-can-speak-before-and-after-the-exclusion)
uses a two-sided eigenvalue bound on each first effect. In
all rows the choices may depend on the preceding reports.
The [exponential overlap bound](#exponential-overlap-bound)
requires a product of states conditional on the public history.

More generally, (5) tests any finite sequence of local operations
and messages stopped on every path **within one triple**. The
calculation uses the [marginal subtraction](first.md#a-local-marginal-can-be-subtracted)
and [stopping argument](stopping.md). It keeps track of how much
of the change in Alice's state survives her own filters, including
filters with a kernel. These tests leave unrestricted local
distillation open.

## The two states and a test on a whole prefix

At survival $`0< v<1`$ each history with one survivor has amplitude
$`\sqrt{v(1-v)/10}`$ before conditioning. There are 20 such histories,
so the public count has probability $`2v(1-v)`$. With $`i`$ the
survivor and $`j`$ the loss, the normalized purification is

```math
20^{-1/2}\sum_{i\ne j}|\{i,j\}\rangle_A |i\rangle_B |j\rangle_E .
```

Call the reduced state $`\rho_1`$. Its phase comparison $`\sigma_1`$
twirls the uniform product over edges and sites by independent
opposite site phases, using third roots. Equal characters for
occupied survivors are exactly the common lost sites. A missed
site gives a unique character. Thus
$`\sigma_1=(2/5)\rho_1+\sum_{S,i\notin S}|S,i\rangle\langle S,i|/50`$
and the comparison is separable. Take three copies for $`\rho,\sigma`$,
so $`\rho\preceq R\sigma`$. Both states have maximally mixed marginals,
in dimensions $`d=1000`$ and $`n=125`$.

For one axis put

```math
\begin{aligned}
 F_{ij}&=\sum_{l\notin\{i,j\}}
 |\{i,l\}\rangle\langle\{j,l\}|,\\
 T(M)&=\tfrac12\sum_{ij}M_{ij}F_{ij},\\
 V(M)&=\tfrac15\left[(\mathop{\mathrm{Tr}}\nolimits M)I+
                 \sum_{i\ne j}M_{ij}F_{ij}\right].
\end{aligned}
```

Use $`T_3=T^{\otimes3}`$, $`V_3=V^{\otimes3}`$. These are unital
completely positive maps preserving normalized trace. In particular
the unnormalized Alice states after a Bob effect $`G`$ are
$`T_3(G^{\mathrm{T}})/d`$ and $`V_3(G^{\mathrm{T}})/d`$. The transpose
is global. The adjoint of $`T`$ has the isometric description
in the purity calculation below, and $`V`$ also follows
from the positive phase comparison by the same Choi correspondence.

Stop any complete finite tree of local messages at one node
on each path, using only reports available by that node.
A prefix consists of all actions up to such a stop. Dilate each
local operation, keeping local purifying systems until the stop
and applying later maps to their intended registers. Each
stopped path $`t`$ has a product Kraus operator with cumulative
input effects $`H,G`$ on Alice and Bob. Up to local isometries
its factors are $`\sqrt H,\sqrt G`$. The actual mixed branches
are recoverable by local channels.

Use the same prefix on $`\rho`$ and $`\sigma`$. Write $`p,s`$ for
the respective probabilities of this whole transcript. Include
all local randomization in the effects and keep outcomes even
if impossible on the true input. Omit zero effects. Put

```math
\begin{aligned}
 q&=\mathop{\mathrm{Tr}}\nolimits G/n,\qquad M=G^{\mathrm{T}}/q,\\
 X&=T_3(M),\qquad Y=V_3(M),\\
 D&=X-Y,\qquad E=(X+2Y)/3.
\end{aligned}
```

The two unnormalized Alice states are $`U=q\sqrt H X\sqrt H/d`$
and $`W=q\sqrt H Y\sqrt H/d`$, of traces $`p,s`$. In general
$`p,s,q`$ differ.

On a path with $`p>0`$ let $`L_t`$ be the joint relative entropy
of the normalized true state against the normalized comparison,
less the corresponding Alice marginal divergence. The comparison
remains separable by locality. By [marginal subtraction](first.md#a-local-marginal-can-be-subtracted)
this difference bounds the regularized relative entropy of
entanglement on the path. Domination bounds the joint divergence
by $`\ln R+\ln(s/p)`$. Thus

```math
\begin{aligned}
 \ln R-\sum_t p_t L_t &\ge \sum_t 𝒟(U_t\Vert W_t),\\
 𝒟(U\Vert W)&=\mathop{\mathrm{Tr}}\nolimits U(\ln U-\ln W)-p+s .
\end{aligned}
\quad\text{(1)}
```

Indeed the right summand is $`p`$ times the normalized Alice
divergence plus $`p\ln(p/s)-p+s`$. Each is nonnegative, with
the whole summand equal to $`s`$ when $`p=0`$. The linear corrections
cancel because both laws sum to one. We may replace $`L_t`$ by
the lesser of this bound and any other justified branch bound.

### A lower bound that survives Alice's filter

For a positive matrix $`H`$ use its own orthonormal eigenbasis
with eigenvalues $`h_i`$ and put

```math
𝒬_H(D)=\frac1d\sum_{ij}\frac{2h_i h_j}{h_i+h_j}|D_{ij}|^2,
 \qquad
 \eta(H)=\inf_{\substack{D\ne0\\D\in\mathop{\mathrm{im}}\nolimits(T_3-V_3)}}
              \frac{𝒬_H(D)}{\|D\|_2^2} ,
```

with $`0/0=0`$ and $`\|D\|_2^2=\mathop{\mathrm{Tr}}\nolimits D^*D/d`$.
Use the input dimension for normalized norms on Bob. This
coefficient is homogeneous in $`H`$ and at least $`\lambda_{\min}(H)`$.
For a projection it measures the least fraction of squared norm
remaining after compression. The target subspace has a fixed
finite description, even when $`H`$ changes between branches.

For every nonzero Bob effect we have

```math
𝒟(U\Vert W)\ \ge\
                   \frac{q\,𝒬_H(D)}{2\|E\|_\infty}.
\quad\text{(2)}
```

Measure Alice in an eigenbasis of any Hermitian test $`Z`$.
Data processing gives a lower bound on $`𝒟`$ by the sum of the
scalar divergences of the measured weights $`x,y`$. For $`x,y>0`$,
Taylor's formula and Jensen's inequality with density $`2(1-t)`$
give

```math
x\ln(x/y)-x+y
=(x-y)^2\int_0^1\frac{1-t}{y+t(x-y)}\,dt
\ge\frac{(x-y)^2}{2(x+2y)/3}.
```

Take limits at zero. The operator with these denominator
weights before the factor two is $`(U+2W)/3\preceq q\|E\|_\infty H/d`$.
Weighted Cauchy–Schwarz with the test eigenvalues therefore
gives the lower bound

```math
\frac{q}{2d\|E\|_\infty}
 \frac{(\mathop{\mathrm{Tr}}\nolimits Z\sqrt H D\sqrt H)^2}{\mathop{\mathrm{Tr}}\nolimits H Z^2}.
```

Take $`Z_{ij}=2\sqrt{h_i h_j}D_{ij}/(h_i+h_j)`$, zero on the
joint kernel. The trace before squaring and the denominator
both equal $`d\,𝒬_H(D)`$. If this value vanishes the bound
is immediate. This proves (2) without commuting either state with $`H`$.

## The rank test

Split one-axis matrices orthogonally into scalars, centered
diagonals and off-diagonals. The $`T`$ images are orthogonal.
On the centered spaces the ratio of squared normalized norms
is $`\gamma=3/8`$. Indeed

```math
\mathop{\mathrm{Tr}}\nolimits F_{ij}^*F_{kl}=3\delta_{ik}\delta_{jl}
+\delta_{ij}\delta_{kl}.
```

Count the three possible common sites after a change and
the one shared edge of distinct sites.

The $`V`$ images equal the $`T`$ images times $`1,0,\mu=2/5`$,
respectively. Therefore on any sector with $`k`$ centered factors
the squared coefficients of $`T_3-V_3`$ are $`\gamma^k(1-\theta)^2`$,
where $`\theta=\mu^k`$ if all centered factors are off-diagonal and
zero otherwise. In particular

```math
\|D\|_2^2\ge a\|M-I\|_2^2,\qquad
 a=\gamma^3(1-\mu^3)^2=0.046200375 .
\quad\text{(3)}
```

This tests a flat-diagonal perturbation even if it vanishes on
all proper partial traces.

Write $`r=\mathop{\mathrm{rank}}\nolimits G`$, $`u=r/n`$, $`P`$ for the support of
$`M`$ and $`z=\|M-P/u\|_2`$. By orthogonality,
$`\|M-I\|_2^2=(1-u)/u+z^2`$.
The key bound on the denominator is

```math
\|E\|_\infty\le 1/u+c z,\qquad c^2=6.980661 .
\quad\text{(4)}
```

Unital positivity controls the part from $`P/u`$. The perturbation
is traceless, and the purity proof below bounds its image in
operator norm by $`c z`$. Thus a few large eigenvalues do not
escape the test just by inflating the denominator.

Combining (1)–(4) gives the general test

```math
\begin{aligned}
 \ln R-\sum_t p_t L_t
 &\ge\sum_t q_t\eta(H_t)
 \frac{a[(1-u_t)/u_t+z_t^2]}{2(1/u_t+c z_t)}\\
 &\ge\sum_t q_t\eta(H_t) f(u_t),\\
 f(u)&=\frac{a(1-u)}{1+\sqrt{1+c^2 u(1-u)}} .
\end{aligned}
\quad\text{(5)}
```

The minimization over $`z\ge0`$ follows by completing a square
or differentiation. The function decreases since its reciprocal
apart from $`a`$ is $`1/(1-u)+\sqrt{1/(1-u)^2+c^2 u/(1-u)}`$.
The first inequality can still give a positive saving at full rank.

With Bob alone $`\sum q_t=1`$ and $`\eta(I)=1`$, proving the second
row of the table by $`f(110/125)=0.00239172317\ldots>b`$.
The rank-only calculation at 111 gives $`0.00224815\ldots< b`$.
Thus rank 111 remains undecided by this certificate. The weighted
sum can still clear the target without any individual rank cap.
For example with all ranks at most 62, even with intervening
Alice replies, $`\sum_t q_t\eta(H_t)\ge 0.27`$ suffices.

### Purity calculation for the denominator

The ordinary trace adjoint $`T^*`$ sends an edge state to
one partial trace of the isometry

```math
|ij\rangle\longmapsto
 (|i,j\rangle+|j,i\rangle)/\sqrt2,\qquad i< j.
```

For a pure input the two-body coefficient matrix $`B`$
is symmetric with zero diagonal and has ordinary Frobenius
norm one. Its reduced state has purity

```math
\mathop{\mathrm{Tr}}\nolimits[(BB^*)^2]\le 13/20 .
```

Replacing entries by absolute values can only increase that trace
by its quartic expansion. For the real nonnegative matrix take
the largest eigenvalue $`\lambda`$, which dominates all absolute
eigenvalues by the Rayleigh quotient with absolute vectors.
Cauchy–Schwarz off the diagonal gives
$`t=\lambda^2\le1-\sum_i x_i^4\le4/5`$ for a real unit maximizing
vector $`x`$. For $`t\le13/20`$ the fourth powers sum to at most
$`t`$. Otherwise put the other four eigenvalues at
$`-\lambda/4+y_i`$. They have $`\sum y_i=0`$ and
$`v=\sum y_i^2=1-5t/4<3/16`$. The sum of fourth powers is bounded by

```math
\tfrac{65}{64}t^2+\tfrac38 t v+\sqrt t\,v^{3/2}+v^2
 \ \le\ \tfrac{13}{20}(1-v)^2+\tfrac7{10}v+v^2
 \ \le\ \tfrac{13}{20}.
```

In the expansion use $`|\sum y_i^3|\le v^{3/2}`$,
$`\sum y_i^4\le v^2`$ and $`\sqrt{tv}\le 2/5`$. Here $`v`$ denotes
only the squared deviation in this calculation. Uniform
positive off-diagonals attain the bound.

For $`k`$ axes the purity is at most $`(13/20)^k`$ even with
entangled inputs. To see why the tensor step works, the
four-linear contraction $`\mathop{\mathrm{Tr}}\nolimits(B_1 B_2^* B_3 B_4^*)`$
on one axis has nonnegative coefficients in the edge bases. On
arbitrary four unit vectors its absolute value is at most $`13/20`$
by Schatten Hölder, or two applications of Hilbert–Schmidt
Cauchy–Schwarz to the same product. The multi-axis contraction
has precisely the tensor product coefficients. Group each input
by its first edge, bound the inner contraction inductively by
$`(13/20)^{k-1}`$ times the four slice norms, and then apply the
one-axis bound to the four nonnegative lists of norms. This proves
the claim on pure inputs and convexity extends it to mixed inputs.

For a unit test vector on Alice's triple, let $`\tau`$ be its
image as a state under $`(T^*)^{\otimes3}`$. Every reduced state on
$`k`$ axes satisfies that purity bound since $`T^*`$ is a channel.
Write the normalized density $`n\tau`$ in scalar, diagonal and
off-diagonal modes. For $`0\le w\le1`$, the sum of squared normalized
mode norms weighted by $`w^k`$ is bounded by
$`(1+w(5\cdot13/20-1))^3`$. Indeed retain each axis independently
with probability $`w`$, replacing the others by maximally mixed
states. The expected squared normalized norm of the resulting
density relative to uniform gives the weighted sum, since every
centered factor must be retained. The preceding reduced purities
give the stated bound.

For the adjoint of $`(T_3+2V_3)/3`$ the mode multipliers on that
density are $`(1+2\theta)/3`$. Their squares are at most
$`(1+4\mu^k+4\mu^{2k})/9`$. Removing the scalar component, the
squared normalized norm is at most

```math
c^2=\big[(13/4)^3+4(1+9\mu/4)^3+4(1+9\mu^2/4)^3\big]/9-1 .
```

Pair this centered density with $`M-P/u`$ in the normalized
trace. Cauchy–Schwarz bounds the absolute expectation by
$`c z`$ for every unit test vector, proving (4).

## Sharp measurements and a coupled Alice announcement

For a sharp split select one projector of rank $`1\le j\le62`$
and its complement. A refinement is part of the later processing.
Let $`q=j/n`$. Given the preceding effect $`H`$ at Alice, the sum of
the two terms on the right of (1) is at least

```math
2a\,\eta(H) q(1-q).
\quad\text{(6)}
```

Indeed the two unnormalized Alice states sum over the reports to
$`H/d`$ for either experiment. In a common measurement basis on
Alice this gives a weighted binary divergence on every basis
vector. Use $`d_{\rm bin}(x\Vert y)\ge2(x-y)^2`$ by the scalar
second derivative, then the same test $`Z`$ as in (2) for the
unscaled difference $`(T_3-V_3)(G^{\mathrm{T}})`$. Its squared norm
is at least $`a q(1-q)`$ by (3).

For $`H=I`$ and $`j\ge15`$, (6) proves the first row. For
$`1\le j\le14`$, dephase the true projected state on Bob's
$`j`$-dimensional support. This separable comparison dominates
the true state divided by $`j`$, since dephasing is an average
of $`j`$ phase unitaries including identity. Thus use $`\ln j`$
on this branch and $`\ln R`$ on its complement where $`s=p`$.
The saving $`q\ln(R/j)\ge0.01229926`$ follows by concavity
and the two endpoints. This covers sparse and flat rank one.

Now identify sites with $`ℤ/5`$. For each of the five
residues $`b_0`$, Alice can announce **one excluded residue** by
the effect $`H_{b_0}=P_{b_0}/4`$, where $`P_{b_0}`$ keeps exactly the
words whose six site labels do not sum to $`b_0`$. Each word is
kept four times. Each effect has normalized trace $`1/5`$.
All proper coordinate marginals are uniform since edge sums on
any axis take each value twice. Each report rules out some joint words
while preserving every proper marginal. We claim

```math
\eta(P_{b_0})\ge1/3 .
\quad\text{(7)}
```

Group the entries of any matrix in the image of $`T_3-V_3`$
according to which axes change between Alice's row and column.
The groups have disjoint supports. On a changed axis fix the
ordered replacement $`i\to j`$ and the labels on the
other two axes. The matrix entry is independent of the common
site $`l\notin\{i,j\}`$ by the formula for $`F_{ij}`$. Each endpoint
excludes at most one of those three sites, leaving at least one
of three equal squared magnitudes. For diagonal entries fix the
other two axes. On the ten edges of the first axis the entries
have form $`a_i+a_j`$. The two deleted edges of a fixed sum are
disjoint. The orthogonal projection onto this incidence subspace
has entries $`(|S\cap S'|-1/2)/3`$, from the incidence Gram
$`3I+\mathbf1\mathbf1^*`$. Its compression to the two deleted
edges has diagonal $`1/2`$ and off-diagonal $`-1/6`$, with largest
eigenvalue $`2/3`$. Hence at most this fraction of squared norm
can be deleted. This proves (7).

By homogeneity, $`\eta(H_{b_0})\ge1/12`$. Conditional on each
announcement the $`q`$ values of Bob's next measurement sum to
one, so $`\sum_t q_t\eta(H_t)\ge5/12`$. For the third row of the
table each Alice report has true and comparison probability
$`1/5`$. With $`j\ge9`$, (6) therefore gives at least
$`(5/12)2a(9/125)(116/125)`$ **per unit announcement probability**.

For $`j\le8`$ write $`p'`$ for the selected conditional true
probability. Its comparison probability is $`q`$ since the Alice
effect is diagonal and the comparison receiver remains uniform.
Use $`\ln R+\ln[(1-q)/(1-p')]`$ on the complement and the lesser
of $`\ln j`$ and $`\ln R+\ln(q/p')`$ on the selected class, weighting
only positive-probability branches. Thus the conditional saving
is at least

```math
\max\{p'\ln(R/j),p'\ln(p'/q)\}+q-p'
 \ \ge\ q\left[1-\max(0,1-\ln(R/j))R/j\right].
```

Use $`x\ln(x/y)\ge x-y`$ on the complement. The last minimization
splits at $`p'=qR/j`$. All eight lower bounds exceed $`0.0079`$,
so different ranks on different announcements also obey the row.

## Bob can speak before and after the exclusion

Allow any initial Bob instrument with effects $`B_l`$ and
$`q_l=\mathop{\mathrm{Tr}}\nolimits B_l/n`$. Conditional on $`l`$, Alice can
even change the site labeling separately in each coordinate
before the sum exclusion. The relabelings preserve (7). For
each fixed $`l`$ and each exclusion the cumulative Bob effects
sum to $`B_l`$ over his next reports, so their $`q_t`$ sum to $`q_l`$.

Consequently $`\sum_t q_t\eta(H_t)\ge5/12`$ remains true.
By (5) the saving in the fourth row is at least
$`(5/12)f(85/125)>0.00238103`$. This uses cumulative ranks
on the original input regardless of the first instrument.

Here is a different control for a weak initial report followed
by an arbitrary sharp measurement, including very unequal ranks.
Suppose $`m q_l I\preceq B_l\preceq M_0 q_l I`$ with $`m=0.87`$, $`M_0=1.13`$.
Keep the square-root quantum output on its 125-dimensional
support. A second nontrivial projection on this space, chosen
from both reports, can be coarsened to $`P,I-P`$ with
$`j=\mathop{\mathrm{rank}}\nolimits P\le62`$. Equivalent isometries are allowed.
Projection on a larger dilation giving an unsharp effect on this
space is outside this last row.

For fixed $`l`$ and an exclusion effect $`H`$, the two cumulative
effects are $`G_+=\sqrt{B_l}P\sqrt{B_l}`$ and $`G_-=B_l-G_+`$.
Put $`D_\pm=(T_3-V_3)(G_\pm^{\mathrm{T}})`$ without rescaling.
Apply the scalar argument of (2) to both reports jointly, using
the test $`Z`$ from (2) for $`D_+-D_-`$. Assign opposite signs
to its values on the two reports. The sum of the denominator
operators is at most $`M_0 q_l H/d`$ by unital positivity applied
to $`B_l^{\mathrm{T}}`$. Thus (2) in this form gives

```math
\sum_{\pm}𝒟(U_\pm\Vert W_\pm)
 \ \ge\ \frac{𝒬_H(D_+-D_-)}{2M_0 q_l}.
```

The signed difference of Bob's effects $`\sqrt{B_l}(2P-I)\sqrt{B_l}`$ has $`j`$
positive and $`n-j`$ negative eigenvalues by invertible congruence.
All absolute eigenvalues are at least $`m q_l`$ by the inverse
operator norm. Its centered squared normalized norm is therefore
at least $`4m^2q_l^2(j/n)(1-j/n)`$ by the pairwise formula for
variance. Equations (3) and (7) now give a saving at least

```math
\frac{q_l}{5}\,\frac5{12}
             \frac{m^2}{M_0}\,2a\,\frac jn(1-j/n).
```

For $`j\ge13`$ this is at least $`0.00240306 q_l/5`$.
Here $`q_l/5`$ is the **comparison** mass of the first two
reports. The true mass can differ.

For $`j\le12`$ use the dimension bound on $`G_+`$ in addition to
the joint domination bound. The separable comparison mass on
that report is $`s=\mathop{\mathrm{Tr}}\nolimits(G_+)/(5n)\ge m q_l j/(5n)`$
by diagonality of $`H`$. A branch of true mass $`p`$ with both
bounds available contributes at least
$`\max\{p\ln(R/j),p\ln(p/s)\}-p+s`$ to the total saving after
adding the zero-sum linear corrections across all reports.
The other branches still have nonnegative contributions.
Minimizing as in the previous section gives at least
$`m(q_l/5)(j/n)[1-\max(0,1-\ln(R/j))R/j]`$, which exceeds
$`0.00347 q_l/5`$. Summing proves the last row. This argument
does not add two marginal charges at different times.

## From a prefix to a rate

Use the [target test for public flags](first.md#why-this-bounds-a-rate)
with the true law of the stopped paths. On repetitions of a
finite bank one can group identical flags and use a product of
comparisons on the groups. The cost per triple is bounded by
$`\sum_t p_t L_t`$. For a maximally entangled target of announced
rank $`K`$ and overlap $`F`$ on the normalized output, the upper
bound on $`𝔼[F\ln K]`$ has an additional $`\ln2`$ for the entire
bank. This allowance vanishes per triple in the limit.

For the mean bound the prefix on each fresh triple may even
be chosen classically from results of processing earlier
triples. On repetitions of the finite protocol, prepare a
[separate supply for each choice](first.md#choices-using-earlier-pairs),
with expected use plus sublinear concentration slack. The probability
of any shortage tends to zero. Repeating and hashing positive
outcomes also bounds mean positive reverse coherent information
after finite local continuation. This argument requires the
next triple to be independent when opened.

At fixed survival $`0< v<1`$, group successes in public order.
Among $`N`$ independent blocks with $`n_k`$ counts of $`k`$
survivors there are $`\lfloor n_1/3\rfloor`$ triples. By the
[binomial count law](pool.md#threshold-and-matched-strategy),
the per-use ceiling in ebits for a saving $`s_0`$ is

```math
\frac{2v(1-v)(\ln R-s_0)/3+v^2\ln 10}{5\ln2}.
```

The zero count is separable. The two-survivor state costs
at most $`\ln10`$ and at most two ungrouped successes cost
$`\ln 5`$ each by receiver dimension, even under joint processing.
Take the bank limit first. The resulting coefficient as
$`v\downarrow0`$ is at most $`2(\ln R-s_0)/(15\ln2)`$.

### Exponential overlap bound

In each row suppose all openings on fresh triples precede the
collective processing. Choices may depend on counts, earlier
public labels and independent coins. The remaining quantum
state is a product conditional on the entire public history.
At any fixed positive excess over the rate ceiling, the total
overlap carried by outputs above that rate decays exponentially.

Indeed the two branch probabilities coincide for a Bob-only
prefix. For the exclusions, each survivor triple $`x`$ belongs to
$`4^3`$ occupied words. Of these at most $`4^2`$ have the forbidden
sum since fixing the first two remaining sites determines at
most one third site. This is unchanged by site relabeling.
The conditional Bob marginal after diagonal Alice filtering
is diagonal before the cumulative $`G`$ is tested. Thus relative
to the uniform comparison, each such path with positive comparison mass has
$`p/s\ge(3/4)/(4/5)=15/16`$ by averaging with the diagonal of $`G`$.
Consequently the normalized joint state is dominated by its
comparison times $`C=(16/15)R=50/3`$ uniformly. For a branch
priced by dimension take the dephased comparison instead.
That domination factor is at most 14 and the Alice marginal
is unchanged by dephasing.

For a projective measurement with more than two outcomes, take
one original outcome as the small part and refine its complement
on both states. The uniform domination argument still applies to
every normalized refined comparison. Refinement can only reduce
the conditional average of the joint divergence less the Alice
divergence. The joint divergence cannot increase on recording the
refinement, while the Alice divergence on the refined states
with their flags is at least the previous Alice divergence by
forgetting flags. The two classical divergences cancel. Thus
the table gives the required conditional mean even for choices
using all the earlier reports.

Apply (1) of the [conditional product bound](strong.md#the-conditional-product-assumption)
with $`C=50/3`$ and $`L=\ln R-s_0`$ per opening. For $`m`$ openings
and $`0< z\le1/2`$ it gives

```math
𝔼[F\,\mathbf1_{\ln K\ge r}]
 \le 4\exp\!\left[-\frac{z}{2+z}(r-mL-4Cmz)\right].
```

Given the public counts, extra inputs with domination factor
$`D_0\le5^2\,10^{n_2}`$ from the unused successes and $`n_2`$
two-survivor blocks replace $`r`$ by $`r-\ln D_0`$ in the test.
Indeed pull the target effect back through the joint distiller
with these extra true inputs fixed. Against any PPT comparison
on the openings its expectation is at most $`D_0 e^{-r}`$,
by replacing the extras by their dominating PPT inputs.
At fixed survival the binomial count tails are exponentially
small. Choose a count tolerance and then $`z`$ small enough to
retain a fixed excess. There is no uniform exponent asserted
down to zero survival.

### Limits

* The test applies to publicly declared outcomes. A receiver may
  keep the entire quantum branch. If a choice is merely an
  internal Kraus decomposition of a retained coherent isometry,
  that decomposition is not a public report.
* There is **no** uniform extension to every nonscalar instrument
  under PPT continuation. Use an independent coin to do nothing
  with probability $`0.9995`$ and otherwise measure a nontrivial
  projection. Discard the measured triples. By the
  [attainable sector rate](sector.md#a-separable-protocol-with-less-than-one-ebit-of-loss) the unchanged ones
  give $`0.9995\ln R>(5/2)\ln3`$ under PPT operations.
  The coin can even be replaced by two genuinely unsharp full-rank
  outcomes $`(I\pm hS)/2`$ for any Hermitian unitary $`S`$ with both
  signs, $`h=0.0005`$. Invert each square-root branch locally with
  success operator $`\sqrt{(1-h)/2}`$ times its inverse. Each
  operator is a contraction and the total exact restoration
  probability is $`1-h`$. This is a lower bound under PPT, with
  no inferred ordinary local gain.
* Announcing the **actual** sum residue instead of an exclusion
  can send $`\eta`$ to zero. A matrix unit changing just one site
  has all its Alice entries between different sum classes. The
  diagonal compression then annihilates its image. Thus (7)
  depends on exactly what Alice reports.

## Checks in the original coordinates

Run `python3 -B checks/prefix.py` from the repository root
with NumPy. The [program](../checks/prefix.py) sets one numerical
thread. Rational logarithm tails and squaring comparisons verify
the five ceilings and the entire integer rank range.

The ordered matrix-unit Gram entries and residue deletions are
checked exactly. Complex probes compare the tensor contraction to
individual Alice entries recomputed by summing common lost sites
and missed-site fibers. A rank-15 projector with every proper
partial trace proportional to identity has squared ratio
$`0.050358375`$. A phased rank-25 Fourier projection with all variation
in the joint off-diagonal space reaches $`0.046200375`$ in (3).
We also test unequal eigenvalues at rank 110, sparse and flat
rank one, singular harmonic tests and entangled purity inputs.

In a complete example Bob first measures in a seeded complex basis
with eigenvalues $`0.5(1\pm 0.13s)`$, where $`s`$ lists 62 of each sign
and a zero. Alice interchanges sites zero and one on the first
axis for the negative report, then performs the exclusion. Bob
chooses fresh complex projectors for each pair of reports. In
residue order the smaller ranks are $`1,12,13,25,62`$ after
the positive first report and $`3,6,14,15,60`$ after the negative.
All twenty final transcripts have positive true mass, and both
the true and comparison masses sum to one. The selected rank-13
transcript has masses $`0.010348979`$ and $`0.010346474`$ respectively.
For each transcript and both labs, reshape the diagonal of its
cumulative effect across each one-versus-two cut. Using a largest
entry as pivot, the least across cuts and transcripts of the
largest absolute two-by-two minor tested was about $`0.000237004`$.
Thus neither lab’s effect factors across any such cut. The signed
test alone, without the dimension shortcut, saves about $`0.009154444`$
nats on this tree. These diagnostics use absolute tolerance
$`5\cdot10^{-10}`$ for matrix identities. The general result
uses the operator inequalities above.

The same calculation evaluates the signed coherent information
$`S(A)-S(E)`$ in reverse and $`S(B)-S(E)`$ forward in bits. Here
$`E`$ denotes the hidden loss register, so $`S(AB)=S(E)`$ by
purity on each path. For word indices $`S,T`$ the unnormalized
Alice matrix has entries $`\sqrt{h_S h_T}\sum_e G_{y,x}/8000`$,
summing over common losses with $`x=S\setminus e`$ and
$`y=T\setminus e`$ coordinate by coordinate. The loss matrix
sums over common words, retaining the same order of indices.
For Bob use the spectrum of $`\sqrt N G\sqrt N/8000`$ with $`N`$
diagonal and $`N_{xx}=\sum_{S:x\in S}h_S`$. Membership here also
holds coordinate by coordinate. The diagonal $`h`$ of the actual
Alice effect includes its scale.

The program constructs every entry from the original 8,000
histories and compares the entire Alice matrix with the tensor
contraction. Each of the three traces agrees with the true
path mass. The 20 lines report both probabilities, both signed
scores and the reverse score after replacing Bob's effect by
its diagonal. The diagnostic entropies omit eigenvalues at most
$`10^{-11}`$ before division by $`8000p`$.

After replacing negative scores by zero on each transcript,
the mean reverse score is **2.642656 bits per triple**. The
clipped forward mean is zero. The rank-one outcome, of
probability about 0.00078714, gives exactly zero reverse
score, since Alice and the loss then have equal spectra up to
zeros. The other nineteen reverse scores are positive. With
all off-diagonal effect entries removed the reverse mean would
be **2.677478**. On the rank-13 branch the actual reverse score
is 2.362185 bits and the diagonal calculation gives 2.673135.
These numerical examples can vary with the implementation of
the random generator or matrix factorizations. The analytic
bounds are independent of the random seed.
