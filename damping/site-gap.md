# A positive gap without fixing the input graph

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

Take **any** joint preparation in the [ordered experiment](counted.md).
Let $`p_i`$ be the actual distribution of the unordered pair
at i. It may be different at each position and size, with
any missing edges. Write

```math
\begin{aligned}
 C&=\ln(5/2),\qquad\Delta=nC-Y,\\
 \mathrm{TC}(V)&=\sum_i H(V_i)-H(V),\\
 \xi&=\mathrm{TC}(A)-\mathrm{TC}(X).
 \end{aligned}
```

At every positive length we obtain

```math
\frac{\Delta+\xi/2}{n}>2.3\cdot10^{-8}
 \qquad\text{in nats.}
```

In particular the information ceiling C cannot even
be approached by independent preparations or when
$`\xi=o(n)`$. This includes independent inputs that
change with the length of the experiment. The gap
required to exclude three rails is much larger,
about .00078049 nats. The [missing-edge theorem](five-names.md)
reaches that comparison on its specified inputs.
For large $`\xi`$ this general bound can be vacuous.

The point of the argument is to test two descriptions
of one position. Comparing two possible survivors on
the same loss record forces most likely positions
toward a uniform distribution if the deficit is tiny.
But then the odds needed to make the two orientations
fit their cut sizes cannot come from a common first
likelihood around a triangle.

## What is charged

Write F for the pair of reports and D for the survivor
side word. [Draw W independently from the same row](five-names.md#two-possible-histories-of-one-experiment)
given $`(E,F)`$, and form $`A'_i=\{W_i,E_i\}`$. That argument
gives $`J=I(X;A',R\mid S)`$ and

```math
\Delta=n\ln5-H(X)+I(A;S)+J .
```

Work in any fixed order. At a position put
$`Z=(S,X_{< i})`$, $`Z'=(S,W_{< i})`$, $`B=A_{>i}`$,
$`q=P(X_i\mid Z)`$ and $`q'=P(W_i\mid Z')`$.
Write $`p,\pi`$ for the marginal pair and site laws at i,
$`\nu`$ for uniform on five sites, and
$`K_{uv}=p_{uv}/(2\pi_u)`$ on positive rows off the
diagonal. Complete unused rows arbitrarily. Here K
acts on individual sites.

At each i,Z take these nonnegative charges, with
conditional means over any additional data. The third
uses the unconditional law at that i.

1. Divergence of $`\pi`$ from $`\nu`$.
2. Divergence of the new pair law given Z from p.
3. Divergence of the joint law of $`A'_i,X_i`$ from $`p\otimes\pi`$.
4. Divergence of the $`X_i`$ law given $`Z,Z',R,A'_i`$ from q.
5. Divergence of the $`W_i`$ law given $`Z,Z',R,A_i`$ from $`q'`$.
6. Divergence of the $`E_i`$ law given $`X_i,Z,B`$ from the row $`K_{X_i}`$.
7. Divergence of the side law given $`A,R,Z`$ from the side
   predictor obtained by applying the current cut to q.

Write these as $`c_1,\ldots,c_7`$, and let L denote their
sum on this page. We use

```math
\sum_i𝔼 L\le 6\Delta+3\xi .
```

Indeed, by giving all $`(X,S)`$ and applying conditional
subadditivity, the sum for 2 costs at most
$`\mathrm{TC}(A)+I(A';X,S)`$. Also
$`I(A';X,S)\le I(A;S)+J`$. Adding the sum for 1 gives
at most $`\Delta+\xi`$. For 3 use the same proof with X
and drop the nonnegative sum for 1. For 4, the whole
$`A',R`$ and the survivor prefix determine the W prefix
by the shared sides. Thus the forward X chain costs
at most J. Exchange the draws for 5, averaging over
both prefixes. No exchange at a fixed X prefix is used.

For 6, expand $`H(E\mid X)`$ backwards. Given the survivors
and later pairs, the future orientations contribute
nothing to the conditional current loss law. Before S
they are fresh fair coins. The likelihood given the
prefix, current survivor and later pairs therefore
does not change this loss law either. Thus the sum
is exactly $`\sum_i H(E_i\mid X_i)-H(E\mid X)=\xi`$,
using $`H(X,E)=H(A)+n\ln2`$ and the marginal versions.
This also proves $`\xi\ge0`$.

Finally, at Z the divergence in 7 is bounded in mean
by $`I_Z(X_i;R)+I_Z(D_i;A\mid R)`$ by inserting the side
law given $`(Z,R)`$ and projecting the first divergence.
The subscript denotes evaluation at the specified Z.
Adding $`I_Z(X_i;E\mid R,D_i)`$ gives
$`H(q)-H_Z(X_i\mid A,R)-H_Z(X_i\mid E,R)`$,
summing to J. These estimates give even $`5\Delta+3\xi`$.

## Moving probability between the two pairs

For a set U of at least two sites, every one of q mass
at least m, let $`a,a'`$ be the probabilities given Z that
the original or new pair lies wholly in U. Then

```math
\begin{aligned}
 c_4+c_5&\ge b(m)(a-a')^2,\\
 b(m)&=\begin{cases}
 .59m&0< m\le.03,\\
 .50m&.03< m\le.2 .
 \end{cases}
 \end{aligned}
```

Condition also on $`Z',R`$. If the cut does not split U
both internal probabilities vanish. Otherwise let t
be the smaller actual probability of the two sides
for the survivor. Its predicted probability under q
is at least m. Let z be the signed difference before
averaging out $`Z',R`$.

To verify the estimate, let $`t_j`$ be the two side
probabilities. Given survivor side j let $`x_j,w_j`$
be the probabilities that X and W at i are in U.
Let $`e_j`$ be the probability of membership for the
lost site on side j **when the other side is selected**.
Unused conditional laws can be arbitrary. Each of the
divergences in 4 and 5 splits into the side divergence,
the side information with the opposite pair, the
within-side divergence and the within-side information
with that pair.

For a specified j, project each pair onto membership
of its endpoint on side j. Comparing its two conditional
laws to their mixture by Pinsker shows that the two
side informations together pay at least

```math
t(1-t)\max_j(x_j-w_j)^2 .
```

Indeed the separate bounds for a fixed j are
$`2t(1-t)(x_j-e_j)^2`$ and $`2t(1-t)(w_j-e_j)^2`$.
Take the larger joint bound over j, without summing it twice.

At fixed side the opposite pair identifies the loss.
Call the conditional covariances of the two membership
indicators for $`(X,E)`$ and $`(W,E)`$ respectively $`v_j,v'_j`$.
In a binary joint table total variation from the product
is twice the absolute covariance. Thus the two within-side
informations together pay at least
$`4(\sum_j t_j(v_j-v'_j))^2`$. Now

```math
z=\sum_j t_j[(x_j-w_j)e_{1-j}+v_j-v'_j].
```

Combining the two quadratic bounds by Cauchy gives
at least $`(16/17)t(1-t)z^2`$, since $`t(1-t)\le1/4`$.

The X side divergence remains available. If $`t< m`$
it is at least the binary divergence $`k(t,m)`$.
Put $`r=(16/17)(1-m)`$. Since $`|z|\le1`$, the combined
coefficient of $`z^2`$ is then at least

```math
\begin{aligned}
k(t,m)+rt&\ge-\ln(1-m+m e^{-r}) \\
&\ge m(1-e^{-r}).
\end{aligned}
```

This is the normalized binary tilt. For $`t\ge m`$
the quadratic coefficient alone is at least $`rm`$.
Both suffice. Average over $`Z',R`$ and use Jensen.

Write $`a_0`$ for the internal probability under the
directed weights $`q_u K_{uv}`$, and $`p(U)`$ for the one
under p. The preceding result and charges 2,6 imply

```math
\begin{aligned}
|a_0-p(U)|&\le\sqrt{(c_4+c_5)/b(m)} \\
&\quad+\sqrt{c_2/2}+\sqrt{c_6/2}.
\end{aligned}
```

## Which graphs could have all charges small?

Use each row of the table separately. Assume
$`L\le2\eta^2`$ at i,Z and call a site active if
its q mass is at least m.

| m | $`\eta`$ | Edge error and entropy bounds |
| ---: | ---: | --- |
| .002 | .00021 | .095 and .733 |
| .008 | .00040 | .090 and .817 |
| .030 | .00059 | .069 and 1.033 |

We have $`\pi_u\ge.2-\eta`$ and $`p_{uv}\le.16+4.4\eta`$.
For the latter, fix the two-element set H consisting
of u,v. Pointwise

```math
\begin{aligned}
 &{\mathbf{1}}_{A'_i=H,\, X_i\notin H}\\
 &-{\mathbf{1}}_{|A'_i\cap H|=1,\,X_i\in H\setminus A'_i}\\
 &\le {\mathbf{1}}_{A'_i=H}-{\mathbf{1}}_{A_i=H}.
 \end{aligned}
```

The right side has unconditional mean zero.
Under $`p\otimes\nu`$ the mean on the left would be
$`p_{uv}-.4\pi(H)`$. By charges 1 and 3 the change
is at most $`4\eta`$ since the indicator difference has
range two.

Call edges with mass at least $`k=.0368`$ strong.
Every vertex has at least three strong neighbors, since
$`2(.16+4.4\eta)+2k< 2(.2-\eta)`$. Only a matching can
be missing from this graph. Apply the subset bound
to a strong edge with two active endpoints, using
$`a_0=p_{uv}(q_u/(2\pi_u)+q_v/(2\pi_v))`$. Cauchy gives

```math
\begin{aligned}
|q_u+q_v-.4|&\le\eta\sqrt{D_m}, \\
D_m&=(.4/k)^2(2/b(m)+2) \\
&\quad+1/(.2-\eta)^2 .
\end{aligned}
```

The last coefficient uses $`q_u+q_v\le1`$ and charge 1.
This is below the tabulated edge error. Among three
active sites there is a two-edge path. Among four
there is a perfect matching. Either would place total
mass below one even adding $`2m`$ for the other sites.
If all five are active, every site is on a strong
triangle. Adding two edge sums and subtracting the
third gives every mass above .057.

In that last case take a set U of at least three
entries where $`q-\pi`$ has the same weak sign, using
ties on either side. Then

```math
\begin{aligned}
|a_0-p(U)|&=\sum_{u\in U}|q_u-\pi_u| K_u(U) \\
&\ge .184\,\mathrm{TV}(q,\pi).
\end{aligned}
```

Choose the whole sign class. There are at most
two sites outside, and
$`1-(.16+4.4\eta)/(.2-\eta)>.184`$.
Reapply the subset bound, first at .057 and then
at .17. With $`R_*=\mathrm{TV}(q,\nu)`$ the first pass
gives $`R_*<.03`$, so every site has mass above .17.
On the second reserve half of charge 6 for the next step.
Cauchy applied to the four square-root terms including
$`\sqrt{c_1/2}`$ gives

```math
\begin{aligned}
 Q(m)&=1+(4/m+3)/.184^2,\\
 R_*^2&\le Q(.17)(L-c_6/2-c_7)/2 .
 \end{aligned}
```

## The three odds must multiply to one

Refine Z by B, obtaining the site distribution f.
Take a maximizing site for $`f_u/\pi_u`$, whose ratio
is at least one, and a strong triangle containing it.
In the reference directed law $`f_uK_{uv}`$ each incident
edge has mass at least $`k/2`$. Its orientation odds
are the ratio of the two values of $`f_u/\pi_u`$.
If the two fractions are within .024 of interior
fifths, the other two site ratios exceed
$`.176/.824>.21`$. Thus the third edge has reference
mass at least $`.21k`$. The three fractions cannot all
be this close. Otherwise all six weights are positive
and the product of cyclic odds is one. The 64 intervals
formed from the odds at $`j/5\pm.024`$ for $`1\le j\le4`$
all exclude one. At radius .025 this argument fails.

Thus select, before R, a reference edge with mass at
least $`.21k`$ and fraction r at distance at least .024
from all interior fifths. Its mean actual mass is above
$`.21k-\sqrt{c_6/2}>.007`$ by projection even when
the edge varies with B. Conditional on that edge let
the actual orientation probability be u. Giving the
earlier hidden pairs and the reply does not change u.
The current orientations were fair, the first likelihood
averages over the same later pairs, and the reply uses
one kernel on the two orientations. At positive mass
half of charge 6 and all of 7 pay at least

```math
(u-r)^2+2(u-s)^2\ge(2/3)(.024-R_*)_+^2
```

per unit mass, where s is the q probability of the
corresponding cut side. This follows from the binary
chain inside the selected edge and may use a different
s at each response. Combining the disjoint charges gives

```math
\begin{aligned}
.024&\le R_*+\sqrt{3(c_6/2+c_7)/(.014)} \\
&\le\eta\sqrt{Q(.17)+3/.007}<.024 .
\end{aligned}
```

This contradiction leaves at most two active sites.
Their complement has mass at most $`3m`$. Hence $`H(q)`$
is at most $`h(3m)+(1-3m)\ln2+3m\ln3`$, below the table's
entropy bound. Using the three rows and $`H(q)< 1.61`$
in succession yields
$`L\ge .00000078(H(q)-.733)`$ pointwise. Finally the chain
of these entropies sums to $`H(X\mid S)\ge nC-\Delta`$.
This proves the claimed strict positive gap.

[Graph, arithmetic and adverse checks](../checks/graph_gap.py)
cover the shared-pair indicators and all 26 labeled graphs.
[A second verification](../checks/graph_again.py)
uses integer exponential comparisons. The strongest
remaining question is how much of this argument can be
made quantitative at the three-rail threshold.
