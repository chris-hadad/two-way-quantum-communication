# When the preparation changes with the bank

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

A report that carries vanishing information per flag **given the
losses** can change the best reply even when the support graph is
connected at every size. The [three-flag example](majority.md)
does this by changing the law. When the pairs are independent,
however, **no such report can improve the best earlier choice by
a positive limiting rate**, no matter how their individual laws
vary. This comparison allows arbitrary joint reports and joint
replies, including nonlinear codes.

Here is a quantitative version for certain dependent sources too.
No fixed lower bound on positive probabilities or on a graph
contraction constant is needed. The proof uses the classical
common part in the [fixed-source analysis](common.md)
but changes the graph with the actual law.

## The bound

Use [the full order](ordered-rate.md) and nats. Let $`F(p)`$ be the
maximum of $`H(X\mid E,R)`$ over all earlier replies on p, omitting
the first report. It is at most $`n\ln(6)/2`$ by fairness at
fixed pairs and cuts. Let J be any auxiliary label generated
from A before orientation. Equivalently prepare a mixture by
its marginal law on A, with no physical reading of J. Set

```math
\begin{aligned}
 L&=I(X;S\mid E),\\
 \xi&=\sum_i H(E_i\mid X_i,J)-H(E\mid X,J),\\
 u&=(L+2\xi)/n .
 \end{aligned}
```

The dependence charge $`\xi`$ is nonnegative. It is exactly
the total correlation of A given J minus that of X given J,
where total correlation is the sum of marginal entropies
minus the joint entropy. Indeed $`(X,E)`$ and A have the same
total correlation by the conditionally independent fair
orientations. X and E have identical marginal word laws
given J. Thus $`\xi`$ is also the loss in summing the
individual upper entropies of X given E instead of using
the joint one, with J fixed.

For any $`t>0`$, let $`\phi(v)=h(z)+z\ln4`$, where
$`z=\min(v,4/5)`$ and h is binary entropy in nats. Then

```math
\begin{aligned}
 Y&\le F(p)+H(J\mid E)+\xi\\
  &\quad+n[\phi(10t)+\phi(\sqrt{320u/t})].
 \end{aligned}
```

For $`u>0`$ take $`t=(3.2u)^{1/3}`$. For $`u=0`$ take the
infimum. Thus if $`L,\xi,H(J\mid E)`$ are sublinear in n,
the best earlier choice suffices up to $`o(n)`$.
For independent inputs take J constant. The more precise
first cost $`I(X;J\mid E,S,R)`$ also works in place of
$`H(J\mid E)`$.

## The local classes and their cost

At each position and J discard from the **graph only** all
pairs with conditional probability below t. On two copies
of the site alphabet join X sites to E sites by both
orientations of the retained edges. Let $`D_i`$ be the
component of the X site, a function of $`X_i,J`$. Isolated
X sites have their own classes. Equivalently identify
vertices linked by a chain of shared neighbors. In the
undirected graph of retained pairs, an odd cycle in a
connected component permits every pair of vertices there
to be joined by an even walk. Thus the X class is constant
there. In a bipartite component each part is one X class.

In the proof set $`W=(S,D)`$ and $`U_i=(W,X_{< i},E_{>i})`$.
The reverse entropy chain gives

```math
\sum_i I(U_i;E_i\mid X_i,J)\le\xi.
```

Indeed conditioning the subtracted entropies also on the
rest of X gives $`H(E\mid X,J)`$ in sum since W then
conveys no information about E. Next replace E by X one
position at a time in the word entropy given W, J. By the
equality of the initial word laws,

```math
\begin{aligned}
 &\sum_i [I(U_i;X_i\mid J)-I(U_i;E_i\mid J)]\\
 &\quad=H(E\mid W,J)-H(X\mid W,J)\\
 &\quad=I(X;W\mid E,J)\\
 &\quad\le L+\sum_i H(D_i\mid E_i,J).
 \end{aligned}
```

Here $`I(X;S\mid E,J)\le L`$ by Bob's kernel. When
rewriting the summands using the two conditional mutual
informations, remove $`D_i`$ from the first information
argument by conditioning on it. This subtracts exactly
$`H(D_i\mid E_i,J)`$ since $`D_i`$ is part of $`U_i`$ and
known from $`X_i,J`$. Hence

```math
\begin{aligned}
 \sum_i \gamma_i&\le L+2\xi,\\
 \gamma_i&=I(U_i;E_i\mid X_i,J)\\
 &\quad+I(U_i;X_i\mid E_i,D_i,J).
 \end{aligned}
```

In particular there is no assumption that D can be read
exactly from E after the graph is trimmed.

### A uniform path estimate

Fix a value of J and write $`\gamma`$ for the current summand
at that value. Write $`P_x,P_{xe},P_{ed}`$ for the conditional
laws of $`U_i`$ given respectively $`X_i=x`$, that site and
$`E_i=e`$, or $`E_i=e,D_i=d`$. For each retained oriented edge
the divergences from $`P_{xe}`$ to $`P_x`$ and to $`P_{e,d(x)}`$
occur in $`\gamma`$ with weight at least $`t/2`$.
The squared Euclidean distance between square roots of
probabilities is bounded by divergence, by $`-\ln u\ge 1-u`$
at the square-root likelihood ratio. Two X sites in a class
are linked by at most four shared-neighbor steps. A shortest
path uses distinct oriented edges. Each step takes four
differences through the intermediate laws just defined.
The triangle inequality and Cauchy give

```math
\|\sqrt{P_x}-\sqrt{P_{x'}}\|_2^2\le32\gamma/t.
```

Let Q be the class average with positive mixing weights
$`w_x`$. By convexity this same bound holds against Q instead
of $`P_{x'}`$. Since $`P_x/Q\le 1/w_x`$,

```math
\begin{aligned}
 w_x D(P_x\Vert Q)
 &\le w_x\sum_v (P_x(v)-Q(v))^2/Q(v)\\
 &\le (1+\sqrt{w_x})^2
        \|\sqrt{P_x}-\sqrt Q\|_2^2 .
 \end{aligned}
```

Use $`\ln u\le u-1`$ and factor the difference of squares
on positive support. At most five terms contribute, giving
a factor at most 20. Average over classes and J and use
the forward chain in X to obtain

```math
\begin{aligned}
 I(X;S\mid D,J)
 &\le\sum_i I(X_i;U_i\mid D_i,J)\\
 &\le640(L+2\xi)/t .
 \end{aligned}
```

This estimate is deliberately conservative.

## Constructing an earlier choice

On retained edges in components containing an odd cycle, sum
the individual informations $`I(X_i;R_i\mid A_i=a,J=j)`$
with their actual weights. Their total is at most
$`I(X;S\mid D,J)`$. To see this, condition locally on
$`A_i,J,D_i`$. On these edges the class was already determined
by the pair. Giving the other pairs, classes and the first
report can only increase the information about $`X_i`$ in
the reply. The other pairs and classes by themselves give
nothing about $`X_i`$ given $`A_i,J,D_i`$. Summing gives at most
$`I(X;S\mid A,J,D)`$ by conditional independence of the
orientations given $`A,J,D`$. This is at most $`I(X;S\mid D,J)`$
by Bob's order.

Sample J given A and use independent cuts given the
individual pairs and J, with the following rules. Sum over J
in the kernel **before** taking the square root. On each
retained bipartite component use its bipartition with unused
vertices assigned arbitrarily. On retained components with an
odd cycle use the actual marginal law of $`R_i`$ given $`A_i,J`$.
On discarded edges choose any legal split. Call the resulting
reply $`R^*`$.

For the score at fixed J use conditional subadditivity.
Revealing the discarded-edge indicator at each position
and bounding the discarded contribution costs at most
$`n\phi(10t)`$ since there are ten possible edges and at most
four possible survivors given a loss. For retained edges the
component is known from the loss. The bipartition cuts
lose nothing compared with dropping the actual reports
on those components. On the other retained components drop
S. Replacing the reply by its marginal changes the law of
$`X_i,E_i,R_i`$ by mean total variation at most
$`\sqrt{320u/t}`$, by the preceding information bound,
Pinsker and Jensen. At distance v, split the two distributions
into their common mass and remainders. Revealing the mixture
label costs at most $`h(v)`$ and the differing mass costs
at most $`v\ln4`$. Concavity of $`\phi`$ bounds the total change
by $`n\phi(\sqrt{320u/t})`$. Average with zero cost on the
other cases. On the earlier side remove the extra conditioning
and keep the nonnegative discarded contributions.

Finally the triples $`(X_i,E_i,R_i^*)`$ have the same total
correlation given J as A, by local generation and recovery
of the edges. The total correlation of $`(E_i,R_i^*)`$ given
J is at least that of E by projection. Subtracting gives

```math
\begin{aligned}
&\sum_i H(X_i\mid E_i,R_i^*,J) \\
&\quad\le H(X\mid E,R^*,J)+\xi \\
&\quad\le F(p)+\xi .
\end{aligned}
```

Paying for J at the start proves the assertion.

## What can still go wrong?

The [majority example](majority.md) prevents dropping
the dependence and label costs wholesale. Reversal invariance
is a different obstruction to an **absolute** win. If the
effective cut distribution given $`A,X`$ is unchanged when
X is replaced by E, the orientations have fair single-site
marginals given the pairs and cuts. The log-size bound
then gives $`Y\le nB`$ with $`B=\ln(6)/2`$. It does not bound
the gain over the best earlier choice on that same input
by zero.

A [noisy code construction](limits.md#changing-the-input)
can have extensive dependence and almost full orientation
disclosure and still obey the bound. The [numerical checks](../checks/changing.py)
also include examples in which retaining the dependence
visible at the endpoint strictly reduces the error term.
