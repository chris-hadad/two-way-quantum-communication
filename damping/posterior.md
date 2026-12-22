# A bound even when Alice chooses all the cuts together

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

Use the [five-site order](coding.md#input-order-and-score). The
message S is from the entire survivor word X. R uses all of A
and S, with any correlations between the decisions. There is no
ideal reply rule to impose. We ask how cheaply Alice could learn
enough extra information to make the **posterior of X a product**.
The refinement is only in the probability calculation. Making a
fine measurement physically could destroy the very gain being
bounded.

All quantities below are in nats. Write $`C=\ln(5/2)`$,
$`\delta=0.00130`$, $`Y=H(X|E, S, R)`$, and let n be the number of
flags. Allow a finite auxiliary W selected by a stochastic kernel
from X, S independently of A and the reply given those inputs.
Put $`U=(S, W)`$. A constant W is allowed.

**Theorem.** For independent pair priors, not necessarily
identical, suppose that the coordinates of X are conditionally
independent given U. Then

```math
Y\le n(C-\delta)+I(X;W|A, S). \quad\text{(1)}
```

In particular this covers a receiver effect that can be expressed
as a nonnegative sum of product likelihoods. Use the term label
as W and its posterior weights given X, S. One may optimize over
all such representations. The width of the list alone can badly
overstate its cost. The relevant quantity is what the label
*adds about the survivor* given the pair word and the **actual**
message. Any improvement over three rails would require more
than 0.0005195 nats per flag by this test.

If Alice can recover W from A, S with error e, the last term
is at most $`h(e)+en\ln2`$ by the error indicator. On failure
X has at most $`2^n`$ possible values given A. In particular,
take any product of single-site fine channels and **any**
joint stochastic report from the fine symbols. The full fine
word qualifies as W, since knowing it leaves independent
survivors. The limiting ceiling under reliable decoding is
therefore **1.320053 bits per success** rounded up, even with
an arbitrary joint response. It also applies when only
$`o(n)`$ nats of uncertainty remain in W given A, S. This test
does not prove the sharper independent value for unrestricted
joint responses. [Ordered decisions](decisions.md) and
[fixed replies](coding.md) have that extra structure.

For arbitrary priors and any W there is a robust version.
Define total correlation $`\mathop{\mathrm{TC}}\nolimits (X|U)= \sum_i H(X_i|U)-H(X|U)`$, with the same convention unconditionally.
Put

```math
\begin{aligned}
D_*&=\mathrm{TC}(X|U)+\mathrm{TC}(A)\\
&\quad-\mathrm{TC}(X).
\end{aligned}
```

Add $`2D_*`$ to the right of (1). Thus sublinear
dependence in these two tests and sublinear information cost
again exclude a strict leading win. The coefficient is a
sufficient estimate. The tests can become vacuous for a
strongly correlated prior or an expensive refinement.

## An entropy reduction

The [local bound](mixture.md) will apply one coordinate at a time. The issue is whether a common loss comparison exists for each coordinate even when the whole answer is selected jointly. We use a second copy of the pair labels in the proof only.

On each axis with $`H(X_i|E_i)\le C-\delta`$ simply charge that
entropy. More precisely put these axes in B, and the remaining
axes in G. By first expanding the entropy of $`X_B`$ and dropping
conditioning only on its term we pay at most $`|B|(C-\delta)`$
plus the entropy on G conditioned on $`L=(X_B, A_B)`$ as well
as $`E_G, S, R`$. This uses the equivalence of $`(X_B, E_B)`$ and L.
If G is empty we are done. By the chain rule
$`I(X_G;U|A_G, S, L)\le I(X;W|A, S)`$.

For the moment use X, A, E for the **remaining** vectors and
condition on L in all entropies. Let Z be a fresh draw from
$`P(A|U, L)`$ independent of the true labels and R given U, L.
This uses the entire conditional law, including its correlations.
For $`T=(S, R)`$ we have

```math
\begin{aligned}
&H(X|E,T,L)-I(X;U|A,S,L)\\
&\ \le H(X,E|U,T,L)-H(E|T,L)\\
&\qquad+H(Z|T,L)-H(Z|U,L).
\end{aligned} \quad\text{(2)}
```

Indeed $`H(X|T, E, L)=H(A|T, E, L)`$. Expanding the hidden information
with A first gives

```math
\begin{aligned}
I(U;A|E,T,L)
 & = I(U;A|S,L)\\
 &\quad + I(U;E|A,S,L)\\
 &\quad - I(U;E,R|S,L).
\end{aligned}
```

Here R is independent of the orientation and refinement given
the true pairs, L and S. The middle term is exactly the
information subtracted on the left in (2). Also
$`I(U;A|S, L)=I(U;Z|S, L)`$, and
$`I(U;Z|S, L)-I(U;R|S, L)\le I(U;Z|T, L)`$.
These facts give (2). Giving Alice Z in the actual experiment
would be a different task.

Order G and set $`V_i=(L, T, E_{< i},Z_{>i})`$. Replace Z by E one
coordinate at a time. The right side of (2) is at most the
sum of

```math
\begin{aligned}
 J_i={}&H(X_i,E_i|U, V_i)-H(E_i|V_i)\\
       &+H(Z_i|V_i)-H(Z_i|U, V_i).
 \end{aligned} \quad\text{(3)}
```

The two middle terms telescope. For the first term expand
the joint entropy in forward order, insert the independent
synthetic suffix given U, L and drop earlier X. The last term
is the reverse chain expansion, again by the construction of Z.

## Why dependence costs only twice

For each remaining i put

```math
\begin{aligned}
d_i&=I(A_i;U|X_i),\\
 b_i&=I(X_i;V_i|A_i,U),\\
 c_i&=I(Z_i;V_i|U),\\
 e_i&=d_i+b_i+c_i.
\end{aligned}
```

In particular $`Z_i`$ has the same joint law with U as $`A_i`$.
The synthetic suffix is drawn jointly given U, L without using
the true variables further. Consequently

```math
\sum_{i\in G}c_i=\sum_{i\in G} H(A_i|U)-H(A_G|U, L).
```

For $`b_i`$, condition the second entropy also on all of A
and the preceding survivors in G. The earlier losses are
then determined, and the reply and synthetic labels add no
further information. Hence

```math
\begin{aligned}
\sum_{i\in G} b_i
 &\le\sum_{i\in G} H(X_i|A_i,U)\\
 &\quad-H(X_G|A_G,U,L).
\end{aligned}
```

Together with the $`d_i`$ terms this gives

```math
\begin{aligned}
&\sum_{i\in G}e_i\\
 &\quad\le \sum_{i\in G}[H(X_i|U)+H(A_i|X_i)]\\
 &\qquad-H(X_G,A_G|U,L)\\
 &\quad\le \sum_{i=1}^n[H(X_i|U)+H(A_i|X_i)]\\
 &\qquad-H(X,A|U)\\
 &\quad=D_* .
\end{aligned} \quad\text{(4)}
```

The last inequality expands the full joint entropy on B first
and uses the whole original vectors again. The equality uses
$`U-X-A`$ and fair independent orientations given A. It also
shows why conditioning on every other axis separately might
overcount the same correlation.

Fix i in G. Suppress i, so X, A, E, Z, V now refer to this
coordinate's variables, and U is still the whole refinement.
Let p and $`\pi`$ be the original pair and endpoint marginals.
Let M be the original pair channel given the endpoint.
Write $`a^u=P(X|U=u)`$ before conditioning on V.
At fixed $`V=v`$ use the conditional mixture over u, setting

```math
\begin{aligned}
 P^u&=P(X, E|u,v),& m &= 𝔼_{u|v} a^u,\\
 d&=P(E|v),& z&=P(Z|v).
 \end{aligned}
```

All $`P^u`$ cross the cut specified by v. With $`g_u`$ as in
[the one-site inequality](mixture.md), expansion gives

```math
\begin{aligned}
&C-J_i+e_i\\
 &\quad=D(\pi\Vert\mathrm{uniform})\\
 &\qquad+𝔼_v[D(z\Vert p)+𝔼_{u|v}g_u].
\end{aligned} \quad\text{(5)}
```

Indeed in the mean of $`g_u`$ the cross-entropies are $`H(X|U)`$
and $`H(E|V)`$ and the subtracted entropy is $`H(X|A, U, V)`$.
The mean divergence of z is $`I(Z;V)`$. Use the chain rule
$`I(Z;V)+I(Z;U|V)=I(A;U)+c_i`$ and
$`I(A;U)+I(A;X|U)=I(A;X)+d_i`$.

Two terms remain to reach the one-site inequality.
Let $`q_u=M a^u`$ be its reference pair marginal and put
$`D_i=𝔼_u D(P(A|u)\Vert q_u)`$ with the unconditional
weights of U. The divergence of the original conditional
joint law on X, A from $`a^u`$ followed by M averages to $`d_i`$.
Decompose by pair first. Conditioning the true orientation
also on V then shows

```math
𝔼_{v,u} B_u=b_i+d_i-D_i,
```

where $`B_u`$ is the conditional orientation discrepancy in
the one-site inequality. On the other hand projecting away
U at fixed V gives

```math
\begin{aligned}
𝔼_v D(z\Vert M m)
 &\le 𝔼_{u,v}D(P(Z|u,v)\Vert q_u)\\
 &=c_i+D_i .
\end{aligned}
```

The two costs together are at most $`e_i`$. Every pair and
orientation occurring under the true law has positive
reference weight there. Complete the reverse channel arbitrarily
at unused sites. The artificial pair uses the entire conditional
law, so this argument still holds when the coordinates of Z
are dependent.

Apply [the local inequality](mixture.md) to (5) with these
two corrections. It gives $`J_i\le C-\delta+2e_i`$.
Summing, (2)–(4) give (1) with the stated $`2D_*`$ correction.
The proof did not assume that S is a product measurement or
that a hidden refinement was physically made. The [finite tests](../checks/posterior.py) include unequal priors, a common coin, sparse pairs, different orders, a low-entropy site and both discrepancy terms.

## What the test can see

For a product fine channel and arbitrary independent priors,
conditioning on the fine word removes all survivor correlations.
For a different example, suppose the likelihood on each report
becomes a product in the remaining coordinates after fixing
at most k survivor sites, possibly different sites depending
on the report. Under independent priors take the values on
those sites for W. Their entropy given A, S is at most $`k\ln2`$.
This argument permits more than one representation of an effect.
A short hidden description need not give a short actual report.

Conversely taking $`W=X`$ always gives a product posterior
and can incur a large information charge. The theorem is
silent on an arbitrary joint channel whose useful refinements
all require expensive information. The [coarse parity](separate.md)
deliberately avoids full mark recovery. It does not approach
the leading threshold.

There is also a direct test of preparations made as mixtures.
If an index J is used to specify a component law before fair
orientations and no instrument depends on this index except
through its existing arguments, then

```math
Y\le H(X|E, S, R, J)+H(J|E, S, R).
```

Apply the bound to each component with the same actual
operators and its own valid refinement and costs. In particular
a component label decodable from the losses at sublinear
entropy cost cannot evade a uniform component gap. This is
the relevant distinction in [the hidden translation](hiding.md).
There is no need to insert a measurement of J into the protocol.
