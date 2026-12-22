# A bound along survivor prefixes

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#eight-tests)

If the next survivor letter is predictable after Bob's answer
and the preceding letters, what happens when Alice's cut puts
two likely names on opposite sides? Either the side still carries
entropy or learning the pair and reply changes the prediction.
We sum these alternatives along the word, paying for the
information only once.

Use the [actual law and redraw](eight-tests.md#one-experiment-and-two-extra-draws).
This chapter proves

```math
 .724H+12\Delta>8(C-.276\ln2-.014644).
```

This already requires $`\exp H>2311`$ at $`\Delta\le .006244`$.
We will also need the argument for just the last seven positions,
to [improve the first term](eight-swap.md).

## Entropy of the next letter

Put $`T=(S,X)`$. At position i let $`p=p_i(T)`$ be the law
of $`X_i`$ given $`S,X_{< i}`$. Sort its entries decreasingly,
retaining the original names and breaking ties consistently.
Write $`x=p_3,\ y=p_4,\ z=p_5,\ d=(p_1-p_2)/2`$.
For binary entropy h and $`k(t)=h(t)-t\ln2`$,

```math
 H(p)-\ln2\le k(x)+k(y)+k(z)-2d^2 .
```

Indeed reveal the three tail indicators first and bound their
joint entropy by the sum. If none occurs, binary Pinsker
bounds the weighted remaining entropy by
$`(p_1+p_2)\ln2-2d^2/(p_1+p_2)`$.

For a pair b define

```math
\begin{aligned}
 g(t)&=-7\ln(t^{8/7}+(1-t)^{8/7}),\qquad a(t)=e^{-g(t)/4},\\
 G_i(T,b)&=g\big(\min_{j\in b}p_i(T)(j)\big).
\end{aligned}
```

Let $`V_i=H(W_i\mid B,R,S,W_{< i})`$ and
$`J_i=I(X_i;B,R\mid S,X_{< i})`$. Their sums are V and J.
We claim $`V_i+8J_i\ge\mathrm E G_i(T,B_i)`$.
At fixed B,R the sides of X determine W and conversely.
Condition further on $`X_{< i}`$, which already fixes earlier
sides. Let u and t be probabilities of one side under the
current letter law given $`B,R,S,X_{< i}`$ and under p,
respectively. Group the divergence in $`J_i`$ by that cut. Then

```math
 h(u)+8d_{\mathrm{Bern}}(u\Vert t)\ge g(t)\ge G_i(T,B_i).
```

The first difference is seven times the divergence against the
normalized $`8/7`$ powers of the binary t law. At the endpoints
$`u=t`$ almost surely. Each side contains an endpoint of $`B_i`$,
and g is symmetric and increasing through one half.

## From pairs to a product on letters

Define the following scores, with $`a=a(x)`$,

```math
\begin{aligned}
 u&=(a,a,a,2a(y)-a,2a(z)-a),\\
 D_0&=(a+2a(y)+2a(z))/5,\qquad F=u/D_0 .
\end{aligned}
```

All entries are positive and $`D_0\ge2^{-1/4}>5/6`$.
For every pair b,

```math
 e^{-G_i(T,b)/4}\le\tfrac12\sum_{j\in b}u_j .
```

This follows by monotonicity among the first three names, with
equality for one of those names paired with a tail name. For
the last two together use $`a(y)+a(z)-a\ge a(z)`$.

Take $`\Lambda`$ to be all positions or just the last seven. Subscripts
$`\Lambda`$ restrict words to that set, and $`D_\Lambda`$ denotes
the divergence of $`P_{X_\Lambda}`$ from uniform. For w on these
positions, using original names, set

```math
 K_T(w)=\prod_{i\in\Lambda}F_i(w_i),\qquad
 A_T(w)=K_T(w)-1+.3\sum_{i\in\Lambda}(p_i(T)(w_i)-1/5).
```

Compare the conditional law of $`B_\Lambda`$ given T with its
marginal $`\pi_\Lambda`$ tilted by $`\exp(-\sum_i G_i/4)`$.
All sums in this comparison are over $`\Lambda`$. Nonnegativity
of the resulting divergence gives

```math
\begin{aligned}
 &\mathrm E\sum_i G_i(T,B_i)+4 I(B_\Lambda;T)\\
 &\quad\ge -4\mathrm E_T\ln\mathrm E_{b\sim\pi_\Lambda}
               \exp(-\textstyle\sum_i G_i(T,b_i)/4)\\
 &\quad\ge -4\mathrm E_T\left[\sum_i\ln D_{0,i}
                   +\ln\mathrm E_{w\sim P_{X_\Lambda}} K_T(w)\right]\\
 &\quad\ge -4\mathrm E_T\sum_i\ln D_{0,i}
               -4\mathrm E_{T,w} A_T(w).
\end{aligned}
```

The middle step chooses independent fair endpoints in the prior
pair word. In the last two lines w is **independent of T**.
Use $`\ln t\le t-1`$, then add the linear correction with a
minus sign because its expected summand is

```math
 \mathrm E_{T,w}[p_i(T)(w_i)-1/5]
    =\sum_j(P(X_i=j)-1/5)^2\ge0 .
```

Merely matching the marginal would fail. With uniform X and a
report identifying X, shifting each letter of X by one modulo
five gives a uniform w but makes every summand equal to $`-1/5`$.

## Paying for a nonuniform preparation

Take $`\theta=4/11`$. Adding $`11D_\Lambda`$ to the preceding
bound pays for the last term up to
$`11\mathrm E_T\ln\mathrm E_U e^{\theta A_T}`$, by tilting the
uniform word law U on $`\Lambda`$. Bound this cost one position
at a time. For eight independent uniform names $`j_l`$ define

```math
 \ell(p,F)=\frac{11}{8}\ln\mathrm E
 \exp\left[\theta\left(\prod_{l=1}^8 F_{j_{l}}-1+
           .3\sum_{l=1}^8(p_{j_{l}}-1/5)\right)\right].
```

Pad seven factors to eight with $`F=1,\ p=U_5`$, contributing
zero to the log bound. For each T we have

```math
 11\ln\mathrm E_U e^{\theta A_T}\le\sum_i \ell(p_i,F_i).
```

Indeed expand the exponential of the product. Apart from
$`e^{-37\theta/25}`$ the expectation becomes

```math
 \sum_{k\ge0}\frac{\theta^k}{k!}\prod_i M_k(p_i,F_i),
 \qquad M_k(p,F)=\tfrac15\sum_j e^{.3\theta p_j}F_j^k .
```

Apply Hölder over k with eight equal exponents. This step uses
independent **uniform comparison letters** only.

The one-position estimate proved below is

```math
 -4\ln D_0-\ell(p,F)>.276(H(p)-\ln2)-.014644 .
```

Combining the inequalities gives the form we will reuse,

```math
\begin{aligned}
 &\sum_{i\in\Lambda}(V_i+8J_i)+4I(B_\Lambda;T)+11D_\Lambda\\
 &\quad>.276\sum_{i\in\Lambda}(H(X_i\mid S,X_{< i})-\ln2)
                   -.014644|\Lambda|.
\end{aligned}
```

For eight positions use $`I(B;T)\le I+J`$ and
$`V=H-8C+D_X+I`$. The total terms beyond $`H-8C`$ cost
at most $`12(D_X+I+J)=12\Delta`$, proving the opening bound.

## Checking the one-position estimate

First equalize the largest two probabilities. When changing
back, the corresponding sum of two terms in each $`M_k`$
picks up a factor $`\cosh(.3\theta d)\le e^{(.3\theta d)^2/2}`$
since $`F_1=F_2`$. Thus the increase in $`\ell`$ is at most
$`11(.3\theta)^2d^2/2\le.552d^2`$, covered by the entropy
estimate above.

The function $`\ell`$ is convex in each vector separately.
For p this follows from the log of a sum of exponentials of
affine functions. For positive F put $`R=\prod_l F_{j_l}`$.
The second derivative of the log expectation along a direction
v is $`\theta^2\mathrm{Var}(R')+\theta\mathrm E R''`$ in
the tilted law. Expanding $`e^{\theta R}`$ makes that law a
mixture over k of independent identically distributed letters
with weights proportional to $`e^{.3\theta p_j}F_j^k`$.
On each component
$`\mathrm E R''=8\cdot7(\mathrm E v_j)^2(\mathrm E F_j)^6\ge0`$.

For fixed $`x\in[0,1/3]`$, use these two sets of vertices.

* In p keep the third entry x. Set the last two to zero or x,
  with r of them equal to x. Split the remainder equally between
  the first two entries.
* In u keep the first three entries a. Set the last two to a
  or $`2-a`$, with m of them high. Divide by the vertex mean
  to obtain the normalized vertex F.

The auxiliary probabilities need no sorting. Align the high
scores with the nonzero tail entries as much as possible to
maximize each $`M_k`$ by rearrangement. With $`D_*=(4+a)/5`$,
the [integer calculation](../checks/eight-tests/prefixes.py)
gives at each of the nine choices of m,r

```math
 \ell(p',F')+.276 k(x)+4\ln D_*
     <.014560+.020rx+.008(2-m)g(x).
```

Interpolate first in probabilities, so the mean of $`rx`$ is
$`y+z`$. To interpolate normalized scores, multiply each raw
vertex weight by its vertex mean divided by $`D_0`$. These
adjusted weights sum to one and each multiplier is at most
$`6/5`$. Before adjustment the mean of $`2-m`$ is
$`(2-a(y)-a(z))/(1-a)`$ for $`a<1`$. As
$`g(x)/(1-a)\le4/a<24/5`$, the last term costs at most
$`.08(2-a(y)-a(z))`$. At $`a=1`$ it vanishes. Also

```math
 -4\ln D_0\ge -4\ln D_*+1.6(2-a(y)-a(z)).
```

Each tail $`t=y,z`$ therefore contributes at least
$`1.52(1-a(t))-.020t`$, checked to exceed
$`.276 k(t)-.000042`$ on $`[0,1/4]`$. The total loss
is $`.014560+2(.000042)=.014644`$, as claimed.

## Arithmetic

The [program](../checks/eight-tests/prefixes.py) bisects until
a strict outward bound holds on each closed interval. It uses
integer seventh and fourth roots for a, and powers of two to
reduce log arguments to $`[1,2]`$. The odd series for
$`2\tanh^{-1}((t-1)/(t+1))`$ through degree 39 has remaining
tail at most $`2/(41\cdot3^{41}(1-1/9))`$.

Over a cell, k and g increase and a decreases. The two normalized
scores are $`5a/(5a+2m(1-a))`$ and $`5(2-a)/(5a+2m(1-a))`$.
Use the upper endpoint of a for the first and the lower for the
second. Use upper bounds on the probabilities in the exponentials.
Their arguments are below $`1/9`$, so after degree 13 the tail
is at most $`2/(9^{14}14!)`$. Sum $`\theta^k M_k^8/k!`$
through $`k=43`$. Since $`F_j\le7/5`$, $`\theta(7/5)^8<6`$
and the exponential of the sum of the eight probability terms
is below three, the missing tail is below $`6\cdot6^{44}/44!`$.
The code checks these remainders against its fixed precision.
