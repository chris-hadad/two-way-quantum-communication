# Five names and a single cut

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Take independent five-site flags. Two of the sites are **twins**,
called H. The remaining three sites, called L, each form a class
of their own. Use individual pair weights $`2/15`$ on each of
the six mixed pairs and $`1/15`$ on each of the three LL pairs.
The two twins never occur as a pair. Either endpoint in a random
orientation is uniform on the five sites.

Our test allows **every stochastic report on the whole word of
actual survivors**. Alice replies with any joint choice of
separating cuts. In particular she can split the twins. The
measurement order is the one in [the physical experiment](counted.md).
At every positive length the yield is below **1.320699 ebits
per one-count flag**. A leading gain over three rails needs
more than 1.320802. This is an upper bound for the specified
preparation and order. There is no restriction to reports
that respect a class partition.

Here is why the problem resists a one-position test. A global
checksum can determine the last twin after all the other survivors
are known. Collapsing the two names erases the checksum. Conversely,
an analyst seeing a prefix can imagine a set of sharp orientations
that need never come from one conversation. We will use **two
properties of the same record**. Bob must assign a single likelihood
to a survivor however it was paired. And histories with a common
loss and public transcript must be consistent with one another.

The [whole balanced segment](ten-edges.md) now has an all-length bound. The estimate here remains stronger at the missing-edge endpoint.

## The comparison to certify

Write $`A,X,E`$ for the original pair, survivor and loss words,
$`S,R`$ for the two reports in that order, and $`F=(S,R)`$.
Use nats. Define

```math
\begin{aligned}
 C&=\ln(5/2),\qquad c=5\ln(3)/6,\\
 Y&=H(X\mid E,F),\quad T=H(X\mid A,S),\\
 \Delta&=n C-Y,\quad a_0=I(A;S).
 \end{aligned}
```

The constants used below are
$`\rho=.16`$, $`\epsilon=.0036`$, $`\lambda=.2`$ and $`\gamma=.085`$.
The two local estimates have respective prices
$`e=.0021488`$ and $`l=.000895`$. Their combination gives

```math
\begin{aligned}
&\epsilon(Y-nc)+n[\rho e+(1-\rho)l] \\
&\quad\le (1+\lambda+\gamma)\Delta .
\end{aligned}
```

This inequality requires both the [early estimate](sample.md)
and the complete [late certificate](redraw.md). The
[changing-input extension](new-edges.md) states exactly which
extra costs are needed away from the independent law.

## Two possible histories of one experiment

At fixed $`E,F`$ draw W independently from the conditional
distribution of X. Form $`A'_i=\{E_i,W_i\}`$. This extra draw
is only in the argument. Let $`D_i`$ name the side containing
$`X_i`$, with a fixed public side convention. The cut separates
the occupied pair, so the survivor side is determined by
$`E_i,R`$ and is the same for W. The joint laws of $`(A,F,D)`$
and $`(A',F,D)`$ coincide. Given $`A',F,D`$ we can recover $`(E,W)`$.
Thus

```math
\begin{aligned}
H(X\mid A^\prime,F)&= H(D\mid A^\prime,F) \\
&\quad+ H(X\mid E,W,F) \\
&= T+Y, \\
J&=I(X;A^\prime,R\mid S) \\
&=H(X\mid S)-T-Y .
\end{aligned}
```

In the first line D is known from $`(X,R)`$. In the second,
given $`(A,R)`$ the side and survivor words determine one another,
and Alice's reply supplies no further orientation information
given $`(A,S)`$. For any prepared law, since Bob's report uses
only X and $`H(X\mid A)=n\ln 2`$,

```math
\Delta=n\ln5-H(X)+a_0+J .
```

For our reference input the first term vanishes. Two separate
estimates will be useful. Let $`B_i`$ be the unordered pair of
**classes** on axis i, likewise $`B'_i`$ for the redraw. Write p
for their reference marginal. Then

```math
\begin{aligned}
 L:=I(D;A\mid F)&\le J,\\
 \sum_i𝔼 D_{\mathrm{KL}}(P_{B'_i\mid X,S}\Vert p)
 &\le I(A';X,S)\le \Delta .
 \end{aligned}
```

For the first, take the side of X given R, use data
processing and exchange the histories. For the second,
the redrawn class edges are independent before conditioning,
so conditional subadditivity gives the first inequality.
For the last use $`I(A';S)=a_0`$ and $`I(A';X\mid S)\le J`$.
We pay $`\lambda`$ times the first price and $`\gamma`$ times
the second. Treating these as independent portions of
one deficit would not follow.

## The observers

Use any order of positions. At the current position write
$`Z=(S,X_{< i})`$ and let $`q`$ be the distribution of the current
survivor class given Z. Let $`w_u`$ be the distribution of the
surviving name in class u there, completed arbitrarily on null
classes. The within-class entropy is
$`M=\sum q_u H(w_u)\le q_0\ln2`$. Number H as class 0 and
the three individual L sites as classes 1 through 3.
The nominal class distribution $`\pi`$ and channel K from
survivor class to companion class are

```math
\begin{aligned}
\pi&=(2,1,1,1)/5, \\
K&=\frac16\begin{pmatrix}0&2&2&2\\4&0&1&1\\4&1&0&1\\4&1&1&0\end{pmatrix}.
\end{aligned}
```

Before orientation, fill in a representative of H at every
position. Use the actual high name when present, an independent
fair bit otherwise. This whole table N is independent of the
class edges on the stated input. It is never measured. In the
proof let $`(U,V)`$ be the words of survivor and loss classes.
Condition more finely than Z, on $`S,N,U_{< i},B_{>i}`$.
Before S, on fixing the remaining data in this list, the
current class edge still has law p. The likelihood of the
observed S if the current survivor is u is

```math
g_u=2^{-(n-i)}
 \sum_{x_{>i}} b(S\mid X_{< i},N_i(u),x_{>i}),
```

where $`N_i(u)`$ uses the selected name in H and the actual
singleton otherwise. The sum uses the two possible endpoints
of every later pair. In particular $`g_u`$ does not vary with
the current loss. With $`f`$ the posterior survivor class law
at this finer observation, the directed weights are $`f_uK_{uv}`$
and $`𝔼[f\mid Z]=q`$. On the edge uv put

```math
\begin{aligned}
m_{uv}&=f_uK_{uv}+f_vK_{vu}, \\
t_{uv}&=f_u K_{uv}/m_{uv}.
\end{aligned}
```

Omit zero-weight edges. Giving the remaining pairs does not
change these odds. The current and future orientation coins
were fair and independent of the earlier pairs after fixing
the prefix and pairs in question. At a fixed occupied edge
the hidden earlier pairs have the same law under both
orientations after S. Alice therefore uses the **same
distribution of cuts** on both orientations. The forward
contribution to T averages $`\sum_{u< v}m_{uv} h(t_{uv})`$,
where h is binary entropy. The full table given A adds
only independent auxiliary randomness.

In the coarser observation $`F,D_{< i}`$ let d be the probability
of the first public side. In the finer conditioning on
$`A,F,X_{< i}`$ the probability of that side equals $`t_{uv}`$
or its complement. Complement d also if needed when comparing
to $`t_{uv}`$. The total mean binary divergence of these
probabilities is L by the chain rule. The size
$`\max(d,1-d)`$ is the same on the two redrawn histories
and is available **without** specifying the survivor prefix.

## Predicting the survivor on a cut

At Z use any positive forecasts $`h_{v,B}`$ for the survivor
class, one probability vector on each nonempty subset B of
classes other than the current loss class v. Here B is a
set of candidates, distinct from the word of occupied class
edges. For a site x on the side opposite the loss, with
class $`u\ne v`$, give it probability

```math
w_u(x)\exp𝔼_B\ln h_{v,B}(u).
```

In this expectation include u. For each of the two remaining
classes draw one auxiliary representative using its w law,
independently, and include its class if that name lies on
x's side. Assign zero to all impossible sites. The sum of
the assigned masses is at most one. Replacing each geometric
mean by its arithmetic mean can only increase the sum.
The enlarged sum equals the expected total forecast mass
when a name is drawn for **all** classes other than v and
B consists of those on the opposite side from the loss.
This is the probability that B is nonempty. This draw to
normalize a prediction uses the w laws at Z. It need have
no relation to the table N in the original likelihood.

The log loss bounds the forward contribution to Y since
the predictor uses only the actual loss, cuts and Z. The
name cost averages M. In the cost beyond names, couple the
two auxiliary names identically on reversing the occupied
edge. Thus if u uses $`B_{uv}`$, v uses its complement
$`B_{vu}`$. This remains true when the cut splits H.
It suffices to take a maximum over **four** placements on
each occupied edge. The six edges use one common f.
The early and late proofs upper-bound the binary entropy
and this prediction cost together for every possible f.
Choosing a new likelihood separately for each edge would
lose the test.

## How the two estimates combine

Draw an independent random order and an independent
$`N_0\sim{\rm Bin}(n,\rho)`$. Call the first $`N_0`$ positions
early for this proof. No timing in the physical protocol
is changed. Denote the physical forward chain contributions
given Z by $`Y_i,T_i`$. Put

```math
D_i^*=(1+\epsilon)Y_i+T_i-H(q)-M .
```

The sum of their means is $`\epsilon Y-J`$.
The [early argument](sample.md) bounds the sum on the
random early set by $`\rho n(\epsilon c-e)+a_0`$ in
expectation. The [other argument](redraw.md) gives at
most $`(1-\rho)n(\epsilon c-l)+\lambda L+\gamma\Delta`$
on the rest. Both include terms proportional to $`q_0-2/5`$
whose expectations vanish separately since the order and
length are independent of the protocol. Add the two
bounds and use $`a_0+J=\Delta`$. This yields the stated
comparison. In particular the count of early positions
is random even for a very small bank. For the erasure
comparison first choose a uniform order and retain
each index with probability $`\rho`$ independently. List the
retained indices in that order followed by the others in
that order. The resulting order and the count have exactly
the required joint law.

We initially used $`\rho=.095`$, giving 1.320790 ebits
rounded up. The [stronger argument](sample.md) pays for a
larger sample using the spare margin of the same orientation
tests. The [extension](new-edges.md) includes an independent
remainder of up to 8.437% with arbitrary dependence inside
it. Neither bound requires the laboratories to measure
individual survivor names before choosing their reports.
