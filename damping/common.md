# When the first message costs vanishing information

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Measure Bob's first report S by the extra information it
carries about X **given the losses E**. This is an entropy
cost in the proof. Classical communication itself is free.
On repeated copies of any fixed finite source, the limiting
best crossing rate at vanishing cost reduces to an optimization
on **one copy**. The copy can itself contain arbitrarily many
flags. A small change in the source can make the convergence
very different.

## The component rule

Use bits. Fix a law p of k occupied pairs. As in
[the experiment](resampling.md#the-law-and-the-identity),
given the pairs A, orient them independently and fairly
to give X and E. Join the X words to the E words of
positive probability by an edge whenever a joint history
has positive probability. Use distinct left and right
copies of the alphabet. Let Z be the index of the
connected component. Either word determines Z.

This is the classical common part of
[Gács and Körner](https://cs-web.bu.edu/faculty/gacs/papers/commoninf.pdf#page=1).
See also [Salamatian, Cohen and Médard, Section II](https://arxiv.org/pdf/1601.06882#page=2)
for the bipartite graph. Any exact common function agrees
along every edge, hence throughout each component. We
need to control noisy joint reports too. The following
proof uses a [strong data-processing inequality](https://arxiv.org/abs/1508.06025)
and spells out the comparison for the cut decision.

Let V be the maximum of $`H(X\mid E,Z,R)`$ over all
single-group kernels from A, Z to straddling cuts R.
Compactness and continuity give a maximum. On N independent
copies allow any joint S from $`X^N`$, followed by any joint
cuts $`R^N`$ from $`A^N,S`$. Count the entire report visible
to Alice, including any public randomization, or condition
consistently on independent public coins. Set

```math
d=I(X^N;S\mid E^N)/N .
```

**Theorem.** The best limiting rate per group as $`d\to0`$
is V. Reporting $`Z^N`$ itself costs zero and independent
optimal replies attain V. In the other direction there is
a constant $`c>0`$ depending on the source such that, with
$`t=\min(1,\sqrt{d\ln(2)/(2c)})`$,

```math
\begin{aligned}
&\frac{H(X^N\mid E^N,S,R^N)}{N}\\
&\quad\le V+h_2(\min(t,1/2))+2kt .
\end{aligned}
```

### Why a nearly free report cannot do more

In a fixed component let $`\mu`$ be the conditional law of X,
K the channel to E and m the smallest positive X mass.
Take g to be the minimum of
$`𝔼\mathop{\mathrm{Var}}\nolimits (f(X)\mid E)`$ on centered
functions of X of variance one. It is positive. A function
of zero conditional variance is constant on all neighbors
of each E word, hence on the component. Use compactness,
and take $`g=1`$ on a singleton X support.

Given an alternative input law on that support, let f
be its density relative to $`\mu`$. The output density is
its conditional expectation given E under the reference.
By convexity of $`u\ln u-mu^2/2`$ on $`[0,1/m]`$, the loss in
relative entropy is at least
$`(m/2)𝔼\mathop{\mathrm{Var}}\nolimits (f(X)\mid E)`$ in nats.
This is at least $`mg/2`$ times the input divergence since
the variance dominates that divergence by $`\ln u\le u-1`$.
Take c to be the smallest $`mg/2`$ among components.

Condition on a whole word of components. The source and
channel are now products. Averaging the divergence comparison
over posteriors and expanding by the chain rule gives, on
that slice,

```math
\begin{aligned}
 I(S;E^N)&=\sum_j I(S,E_{< j};E_j)\\
 &\le (1-c)\sum_j I(S,E_{< j};X_j)\\
 &\le (1-c) I(S;X^N).
 \end{aligned}
```

Earlier E letters can be generated from earlier X letters
independently of S and the present input, given those earlier
letters. Average over components. Since $`Z^N`$ is a function
of either word, $`c I(S;X^N\mid Z^N)\le Nd`$.

The X letters are independent given all pairs and components.
Using conditional subadditivity and the actual message order,

```math
\begin{aligned}
&\sum_j I(X_j;R_j\mid A_j,Z_j)\\
&\quad\le I(X^N;R^N\mid A^N,Z^N)\\
&\quad\le I(X^N;S\mid A^N,Z^N)\\
&\quad\le I(X^N;S\mid Z^N).
\end{aligned}
```

At each group replace the response by a fresh draw from its
actual conditional law given $`A_j,Z_j`$. This remains a legal
crossing kernel. The divergence from the original marginal
to this replacement is the corresponding summand, since E
is determined by X and A. Pinsker and Jensen give mean
total variation at most t. For distance u, split two laws
into their common mass $`1-u`$ and their respective remainders.
Conditioning on the mixture label costs at most $`h_2(u)`$.
There are at most $`4^k`$ possible X at any E, so the change
in conditional entropy is at most $`h_2(u)+2ku`$. Sum, using
concavity and dropping all conditioning except the current
loss, component and response in each term. This proves the
theorem. An uncharged key or a change of the underlying
law during the sequence would violate the hypotheses.

## Why the law must be fixed

Perturb the [two-flag example](answer.md) by mixing its pair
law with the uniform distribution on all 100 pair words,
of weight $`\epsilon`$. Prepare this marginal coherently, with
no extra tag. Keep Bob's bit and the full simple reply,
including independent uniform G cuts outside the original
support. For $`\epsilon>0`$ the bipartite support is connected.
Any two X words admit an E word differing in both positions
from both. The component rule now says that **every** sequence
with vanishing conditional information rate reaches at most
the optimum for early cuts.

Nevertheless throughout $`0\le\epsilon\le10^{-6}`$ the simple
reply still beats the best earlier choice by **more than
0.1004 ebits per flag**. Let $`Y_0`$ and Y be the original
optimal early and simple adaptive rates per word. For any
fixed instrument the joint squared probabilities are affine
in the mixture. By concavity the new simple yield is at least
$`(1-\epsilon)Y`$. Introducing the mixture label in the proof
bounds the best early yield above by

```math
(1-\epsilon)Y_0+4\epsilon+h_2(\epsilon).
```

This works for every single-word early kernel, with at most
four bits given the losses, and subadditivity again covers
joint early choices. Subtract and divide by two.
[The arithmetic check](../checks/free_reply.py) verifies the strict lower
bound at the largest noise. It is monotone on this interval.

The bit is a function of X. Guessing it from the parity of
the losses errs with probability at most $`\epsilon`$, so
its cost is at most $`h_2(\epsilon)`$ bits per word. At every
positive noise here it costs strictly more than zero because
both parities can occur at one loss. At one part per million
it costs about **0.00001048948 bits per word**.
Thus one can keep a substantial decision advantage as the
cost tends to zero by changing the law, even though no such
advantage survives at vanishing cost on any **fixed**
positive-noise member. There is no source-independent error
term tending to zero in the theorem.

For contrast, if every component in the fixed source is
unchanged under exchange of the X and E alphabets, reversing
all orientations preserves the response law at given A, Z.
It pairs a survivor side size j with $`5-j`$. The mean log
size is at most $`\log_2(6)/2`$ per flag. For one flag, even
a component exchanged with a distinct partner has this
ceiling on averaging the two directions. The corresponding
undirected component is bipartite, so its two classes have
sizes with product at most six. The same bound follows for
independent positions by applying the component rule per
position. For a general coupled law with components exchanged
under reversal, the sizes of whole word classes need not
give this single-position restriction.
