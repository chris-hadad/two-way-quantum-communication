# Noncommuting receiver measurements at any length

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

The [one-intervention bound](length.md) survives a
quantum change of the experiment. Retain the uniform
five-site weight-two preparation, public count-one
flags and reverse coherent information, clipped at zero.
Treat $`n`$ of these successes at once. Alice may make
an arbitrary initial joint instrument and report.
Bob makes one joint instrument. Alice may respond with
any final instrument and rejection. On each credited
refined outcome require the following of Bob's effect
on his $`5^n`$ input.

* It is diagonal in a product of one-signal bases,
  allowing **arbitrary joint eigenvalues**, including
  zeros. Within a signal partition its sites into
  singletons and pairs and take any orthonormal basis
  of each part. Unequal amplitudes and complex phases
  are allowed.
* The site partition, basis and weights can be chosen
  **separately for every outcome**. In particular
  effects can fail to commute. No such restriction is
  needed on wholly rejected outcomes.

The mean is **less than 1.319218 bits per success**
for every length. Thus even a highly coupled instrument
of this kind with a reply cannot beat three rails.
For a finite tree with returns, impose the condition
only on Bob's accumulated effect on each credited
Kraus path. A gain at any $`n\ge2`$ requires

```math
\sum_u p_u [I(M;E\mid u)-I(M;B\mid u)] > .019772 n
\quad\text{(1)}
```

in nats. Here $`M`$ is the message at an intermediate
Alice split, $`B,E`$ are the **quantum** receiver and
loss systems at that split, and the probabilities
are physical. Use a fully refined tree, retaining
all local purifications. The sum omits initial
Alice actions and her purely terminal responses.
A message controlling whether to return must be
included. For one-Kraus reports in a pure protocol
the sum uses the actual reports. With hidden Kraus
indices it is a condition on the refinement, which
can be more informative than the public discussion.
Even if (1) holds, the two labs need a working protocol.

In fact the basis on the $`n`$ systems may be constructed
**in sequence**. At each step choose any unprocessed
signal and any such one-signal basis as a function of
earlier basis labels. The leaves of this mathematical
basis construction are orthogonal strings of product
vectors. It is only a way to specify an eigenbasis for
one effect. The parties need not read those labels.

## Measuring both endpoints in the proof

On a single normalized refined branch with a nonzero
effect on Bob, use a local isometry to write his operator
as a diagonal filter in the chosen basis. Resolve his
output into the corresponding orthogonal labels $`X`$
for a calculation. Write $`J=I(X;A)`$ and $`D=I(X;E)`$
on the resulting classical-quantum state, using quantum
mutual information throughout. Given an outcome, $`AE`$
is pure. Hence the signed reverse credit is

```math
\begin{aligned}
 r &= S(A)-S(E)=J-D,\\
 J &\le H(X),\\
 J &\le I(X;AE)=S(B).
\end{aligned}
\quad\text{(2)}
```

The last entropy is that of the actual post-filter
receiver **before** reading $`X`$. The last bound is
data processing. It is the reason one does not have
to bound the increase in the measured receiver
entropy or force distinct reports into a common basis.

Consider a one-signal unit input mode $`u`$ supported
on one or two sites. A forbidden loss mode is $`w=u`$
for one site, and $`w=(u_i,-u_j)`$ on the two sites
$`i,j`$ otherwise. If a two-site basis is used, apply
the same diagonal sign to **both** of its vectors.
The forbidden modes make up an orthonormal basis too.
Indeed for every occupied pair $`i',j'`$ the contraction
of the physical vector with $`u,w`$ on the two outputs
is proportional to

```math
\overline{u_{i'}w_{j'}+u_{j'}w_{i'}}=0 .
```

This calculation is independent of Alice's map and
all other labels. The two terms with the same occupied
pair cancel. The environment is never measured by
the protocol. The basis used in this proof may differ
from the one diagonalizing the receiver effect.

At a prefix of the calculation of $`X`$, let $`i`$ be
the next chosen axis and measure its environment
in the forbidden basis. The two labels cannot agree,
even after summing over all later labels. Therefore

```math
\begin{aligned}
 S(X_i E_i)&\le H(X_i,Y_i)\\
           &\le A_0+17 I(X_i;Y_i)\\
           &\le A_0+17 I(X_i;E_i),
\end{aligned}
```

where $`A_0=\ln 6+.007`$, all quantities are conditional on that prefix
and $`Y_i`$ is the proof measurement on $`E_i`$. This
uses entropy increase under projective dephasing,
[the five-symbol lemma](length.md#the-entropy-inequality)
and data processing. Sum with the actual prefix
probabilities. For a fixed signal order, the chain
rule gives $`S(XE)\le\sum_i S(X_i E_i|X_{ < i})`$ by
dropping the past environment from the conditioning,
and $`\sum I(X_i;E_i|X_{ < i})\le I(X;E)`$. For an order
selected by earlier labels, expand $`S(XE)`$ using
the next classical label and its selected quantum
factor, conditioning the rest on both. Drop the
selected quantum factor by strong subadditivity,
then repeat in each classical subtree. This is the
same bound. The chain for $`I(X;E)`$ can keep all
of $`E`$ at every step before reducing to the selected
factor. Consequently $`H(X)+S(E)\le n A_0+18D`$.
With (2) this gives

```math
18r+S(E)-S(B)\le n A_0+16J .
\quad\text{(3)}
```

In detail, $`2r+S(E)-S(B)\le H(X)+S(E)-2D`$
by the two bounds on $`J`$. Using only the classical
entropy bound on $`J`$ here would leave an uncontrolled
coherence term.

## A trace calculation without a common basis

Write $`F`$ for Alice's cumulative operator and $`G`$
for Bob's positive effect, with eigenvalues $`b_x`$.
Let $`\tau=\mathop{\mathrm{Tr}}\nolimits F^*F\mathop{\mathrm{Tr}}\nolimits G`$
and $`p`$ be the actual probability of this path.
For the **unscaled** single-signal vector the map
from losses to Alice after selecting mode $`u`$ is

```math
V_u|j\rangle=\sum_{i\ne j}\overline{u_i}|\{i,j\}\rangle .
```

On the two support sites its image lies in the one
double-occupation line with unit row norm. On each
other site the images are orthonormal and orthogonal
to that line. For a singleton one column vanishes
and all others are orthonormal. Thus $`V_u V_u^*\le I`$.
The product $`V_x`$ obeys the same inequality even
for a sequentially chosen product vector. No requirement
of simultaneous diagonalization of these products
has been used.

The unnormalized conditional Alice operator for label
$`x`$ is $`b_x F V_x V_x^*F^*/20^n`$. It is bounded by
$`b_x F F^*/20^n`$. Thus the normalized classical-quantum
state of $`X,A`$ is dominated by $`\tau/(20^n p)`$ times
the product of the normalized $`b_x`$ law and the
normalized $`FF^*`$ operator. Operator monotonicity
of the logarithm on supports gives the relative entropy
bound against that product. Subtracting two nonnegative
marginal divergences gives

```math
J\le\ln\frac{\tau}{20^n p}.
\quad\text{(4)}
```

This uses all labels, including those absent from
the physical state. For a complete tree $`\sum\tau=50^n`$
by taking the trace of the entire effect sum. Thus for
a retained mass $`1-f`$, log-sum gives
$`\sum_{\mathrm{retained}}pJ\le(1-f)\ln[(5/2)^n/(1-f)]`$.
This is the full discard estimate needed below.
The condition on the modes matters. With $`u`$ uniform
on three sites, the corresponding three-row submatrix
of $`V_u`$ has squared norm $`4/3`$. There is also no
nonzero forbidden $`w`$, since three nonzero entries
force all their ratios $`w_i/u_i`$ to be zero by
the three pair equations, and then the outside
entries vanish. This rejects two steps in this proof,
without certifying a better rate.

## Ordered probabilities and clipping

For each final Alice instrument combine the positive
credited replies into one coherent success and the
others into one failure. Retain Alice's outcome register
locally and coherently within each part. Dephasing that
register and using the flag recovers the previous weighted
scores, so data processing on the receiving register
makes the new success an upper bound. Bob's effect
has not changed. This step is only for terminal
instruments leaving Bob's map fixed. A deterministic
decision suffices when Bob finishes. Include all other
failures. Report the binary decision even if there is
no later use for it.

Initially $`S(B)-S(E)=0`$ because the two outputs of
each success are exchangeable. They stay exchangeable
on each initial Alice report. A Bob split has mean
increment $`I(M;E)-I(M;AE)\le0`$, using purity before
and on each refinement. An Alice split instead gives
$`I(M;E)-I(M;B)`$. The terminal binary choices together
add at most $`h(f)`$, the binary entropy of the total
failure frequency $`f`$. These are entropies of the
true states, so the argument also covers arbitrary
earlier coherent measurements. At failure use
$`S(E)-S(B)\le n\ln\,5`$, which pays for zero credit.
Now sum (3) on the successes and use (4). For
the resulting upper credit $`Y`$ in nats,

```math
\begin{aligned}
 18Y&\le n(A_0+16\ln(5/2))+h(f)-f g_n\\
    &\qquad+\sum_u p_u[I(M;E|u)-I(M;B|u)],\\
 g_n&=n(A_0-\ln\,5)+16(n\ln(5/2)-1).
\end{aligned}
```

As [checked for the diagonal case](length.md#keeping-the-unused-budget),
$`h(f)-fg_n < .00000114`$ for every $`n\ge2`$. This proves
the one-intervention result and (1) in that range.
The bound holds even conditionally on any initial
Alice report. In (4) then absorb its weight into $`F`$
and divide the starting trace and the starting true
mass by their common probability. The trace-to-probability
ratio is unchanged because the initial Alice marginal
is uniform.

For $`n=1`$ use the [two-site operator proof](pairs.md#an-upper-estimate-uniform-in-the-eigenvectors).
Here the one-count purification has the same form with
the common squared normalization $`1/20`$, a one-site loss
and four possible extensions. The proof diagonalizes each
two-site block, bounds its double-occupation contribution
by its larger eigenvalue and uses at most six extensions,
or five others if the active list is nonempty. Four,
or three others, meet both limits. Thus the same scalar
check at $`a=.387`$, $`b=\ln\,3-3a`$ yields
$`p S(B|E)\le a\,\tau/20+bp`$. Indeed the normalized input
operator on both labs has norm $`4/20`$ so $`p\le4\tau/20`$
and $`a+4b > 0`$ handles discards. Summing gives
$`(\ln\,3-.387/2)/\ln\,2 < 1.306`$ bits.
This part permits arbitrary returns on the one signal.
It is also valid with an earlier Alice report absorbed
in the first map as above.

## What a more general measurement has to change

Take $`n\ge2`$. There is a version for **every** effect.
In the specification of an eigenbasis, stop resolving
paired axes after any number of the allowed steps.
At this prefix of the basis take any orthonormal
basis, even an entangled one, on the remaining $`m`$
signals together. There can be different $`m`$ on
different prefixes. Count $`m`$ on each full retained
label, using the actual conditional mass when
measuring it in the proof, and use zero at failures.
The extreme choice $`m=n`$ everywhere on success is
always available. A gain at the three-rail threshold
requires

```math
\sum_u p_u[I(M;E|u)-I(M;B|u)]
    + [2\ln\,5-A_0+16\ln(8/5)]\,𝔼 m > .019772 n .
\quad\text{(5)}
```

In particular with one Bob intervention it needs
more than .00221 of the signals unresolved in
this sense on average, **for every** such description.
This is a necessary condition on the geometry of
the effects. It does not require implementing the
basis readout. A different ordering can give a
stronger test. The estimate may be weak for a
small perturbation that breaks all exact zeros.

For the entropy part, stop the conditional chain
at the indicated prefix and use $`2m\ln\,5`$ on the
joint entropy of the remaining classical labels and
quantum environments. This costs at most the first
two terms of the bracket times the mean unresolved
count. For the trace part, for a unit vector $`u`$
on one site register and a unit loss vector $`v`$,

```math
\|V_u v\|^2=1+|\langle\overline u,v\rangle|^2
           -2\sum_i |u_i v_i|^2\le 8/5 .
```

The inequality uses Cauchy–Schwarz on the five products.
The multilinear form from the original tensor of zeros
and ones contracts any three unit vectors on their
respective $`m`$-signal spaces to magnitude at most
$`(8/5)^{m/2}`$. Slice the vectors at the first signal,
apply the bound inductively to the remaining vectors
and then use the one-site bound on the three lists
of slice norms, of norm one. This works because
the tensor coefficients are nonnegative in the
original bases. Thus $`V_x V_x^*\le(8/5)^m I`$ for
each full eigenvector with such a residual. In
(4), keeping the diagonal classical label, the
operator log comparison now pays an additional
$`m\ln(8/5)`$ averaged over **its** true distribution.
The trace comparison product itself is unchanged.
This proves (5). In particular even changing a
sublinear number of factors in each eigenvector
at a common terminal prefix of the allowed kind
cannot change the one-intervention conclusion in
the large-bank limit.

## Scope

The method prices the stated reverse information on
every finite bank, allowing interactions that are
neither acyclic nor weak. At fixed survival the
one-count yield contributes at most
$`2(1.319218)v(1-v)/5`$ bits per call with a single
receiver intervention, before the separately priced
two-count term. The proof is independent of a quantum
channel reduction. A protocol with feedback can
change the endpoint entropy balance. A measurement
using larger coherent blocks or a genuinely entangled
effect basis may fail (4) or the exclusion test.
Other distillation procedures need their own bounds.
No inaccessible measurement becomes part of the
implementation.

## Direct checks with unequal rotations

Run `python3 -B checks/rotation.py` with NumPy and assertions
enabled. The [script](../checks/rotation.py) specifies four joint
effects. Here are details for reproducing the test.
At Alice first use the words with 4 occupied on each
axis, giving 64 labels in lexicographic order. Map each
label $`j`$ to coordinates $`j,j+13,j+27`$ modulo 64 with
amplitudes $`1,.25i,.1\exp(.23ij)`$, changing the first
amplitude at $`j=0`$ to 2. Normalize the whole map to
unit Frobenius norm. Complete it by all independent
site signs and site permutations on the three signals,
each with squared prefactor $`1000/N`$ for the total
number $`N`$ of relabelings. The different word signs
are distinct characters, so the effect sum has no
off-diagonal entries. Every input is equally frequent.
Bob can correct the relabeling and the remaining
phase depends only on the loss. All preparations are
therefore equivalent. The code uses that conditional
normalization throughout.

Use two sequential bases leaving 4 fixed and pairing
the other four sites. One has unequal magnitudes,
the other is balanced, both have nonreal phases.
In each basis split the indicated weight $`h`$ into
$`h y`$ and $`h(1-y)`$. In the first basis use $`h=.37`$
when the first site index is 4 and $`.61`$ otherwise.
In the second take the complement. The weights $`y`$
depend jointly on all three indices as specified
in the script. Since the split by 4 on the first
axis is common, the four effects sum to identity.
The Frobenius norm of the commutator of effects one
and three exceeds .002. All three singleton cuts
of the diagonal weights have rank greater than one
at both laboratories.

| Probability | Signed reverse nats | $`S(B)-S(E)`$ | $`J`$ | $`D`$ |
| ---: | ---: | ---: | ---: | ---: |
| .080036 | 3.370542 | 3.658753 | 3.864277 | .493735 |
| .409964 | −.111373 | −.320140 | 1.850231 | 1.961604 |
| .054538 | 3.012221 | 3.375719 | 3.723877 | .711656 |
| .455462 | −.323924 | −.765008 | 1.630514 | 1.954438 |

The clipped mean is .434045 nats per triple. There
is no final Alice filter in this test. The bias in
column three takes both signs, so a pathwise ordering
of the two marginal entropies is unsafe.
On every row the entropy of
the measured receiver exceeds its actual entropy.
The calculation verifies all one-coordinate exclusions
on the wavefunction, both information bounds,
the noncommuting effect sum and the retained-mass
cost. Matrix and entropy tests use $`2\cdot10^{-10}`$
absolute tolerance and ignore eigenvalues below
$`10^{-14}`$ in the diagnostic entropies. The separate
three-site and entangled two-axis cases test the
failure and sharp norm factor in (5). Only the
rational bounds and mathematical argument determine
the claimed ceilings.

A [second check](../checks/endpoints.py) uses an
independent entropy recursion. In each subtree
first dephase its selected environment axis
in the forbidden basis, calling that label $`Y`$
and the remaining environment $`R`$. For the current
and later output symbols $`X,U`$ the chain rule gives

```math
\begin{aligned}
 H(XU)+S(YR)-18I(XU;YR)
 &= H(X)+H(Y)-18I(X;Y) \\
 &\quad+H(U|XY)+S(R|XY)-18I(U;R|XY)\\
 &\quad-17I(U;Y|X)-17I(X;R|Y).
\end{aligned}
```

The last two terms are nonpositive. At fixed $`X,Y`$
the remaining supports still meet the exclusions,
giving the estimate by induction. Run
`python3 -B checks/endpoints.py` for a cut with high
conditional credit and a fully costed two-axis
protocol with noncommuting branches and rejections.
The [continuous test](continuous.md) also allows
small entangling changes to a chosen basis.
