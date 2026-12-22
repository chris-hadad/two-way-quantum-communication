# When Alice can nearly identify all the survivors

[Research home](../README.md) · [Amplitude damping](README.md) · [All five names and sharp reports](../contents.md#all-five-names-and-sharp-reports) · [Checks](../checks/README.md)

In the [ordered experiment](experiment.md) let
$`T=H(X\mid A,S)`$ be the uncertainty in the orientations
left to an analyst knowing Alice's pairs and Bob's report.
At **every** positive bank size n, a yield at least
$`5\ln(3)/6`$ per flag requires

```math
T/n>0.05351\text{ nats}.
```

This is more than 0.07719 bits per flag. It applies to
arbitrary joint reports on the five-valued sites, on any
prepared law. It complements the [earlier lower bound on
both orientation probabilities](bias.md). A winning
protocol would have to leave many possibilities together
while sometimes favoring one endpoint very strongly.
The intermediate regime remains open.

## What the one-position estimate lost

Keep the [earlier notation](bias.md#the-cost-of-using-later-pairs)
for the loss side D and the two public records F. Use
$`G=I(X;E\mid F,D)`$, $`L=I(A;D\mid F)`$, $`B=\ln(6)/2`$ and
$`C=\ln(5/2)`$. Fix any order. Put

```math
\begin{aligned}
 Z_i&=(F,X_{< i},A_{>i}),\\
 c&=\sum_i I(X_i;A_{>i}\mid F,X_{< i}),\\
 s_i&=B-H(X_i\mid D_i,Z_i),\\
 d_*&=H(D\mid F)-\sum_i H(D_i\mid Z_i).
 \end{aligned}
```

The mixed observation has a genuine single-position law.
With earlier survivors and later pairs given, Bob's likelihood
of S at each possible current survivor averages over the fair
later orientations. Alice's kernel at a given current pair
averages over the earlier hidden pairs. These pairs have no
further effect on the orientation odds. At a fixed record
and side write t for the distribution of the survivor there
and $`M(t)=(\sum_x\sqrt{t_x})^2`$. The [one-position proof](bias.md#price-on-one-position)
gives $`𝔼 M(t)\le5/2`$ by Cauchy and the full likelihood
columns, and $`H(t)\le\ln2+\alpha(M(t)-2)`$ for
$`\alpha=\ln(3/2)`$. Thus $`s_i`$ is the sum of two nonnegative
terms,

```math
\begin{aligned}
&\alpha(5/2-𝔼 M(t)), \\
&𝔼[\ln2+\alpha(M(t)-2)-H(t)] .
\end{aligned}
```

The first term needs the average. At a single branch one can
have more than B. By comparing the forward entropy chains for
D with and without all A, $`0\le d_*\le L`$. The earlier
survivors fix earlier sides and are recoverable from them at
fixed $`(A,F)`$. Expanding the definitions now gives the equality

```math
c-G-\sum_i s_i=Y+d_*-nB .
```

This equality on its own cannot price the left side. In
the [two checksum examples](limits.md#a-large-correction-at-low-yield)
the earlier survivors and later pairs determine the current
survivor in every order. The merged-symbol example has
$`c=Y=(2n/5-1+(3/5)^n)\ln2`$. With a fixed balanced cut and
two sums one has $`c=Y=nB-(1-2^{-n})\ln6`$. Both have
$`G=T=0`$. Both losses above contribute at every position,
respectively $`3\alpha/2`$ and $`\ln(4/3)`$ since $`M=1`$.
Thus $`c`$ can exceed 43 times the deficit, yet the net
correction is negative. Replacing the side word and both
sums by a uniform random message with probability $`10^{-4}`$
still gives $`T/n\le h(10^{-4})/n+10^{-4}\ln2`$ by disclosing
the coin in the proof. Here h denotes binary entropy.
[Direct tests](../checks/sharp_histories.py) enumerate the clean and noisy
cases and evaluate the two chain orders of c.

At the rational [sign replies](sign.md), the two losses
no longer take their extreme values. The following checks
use **the same histories** for every entry, in nats per
triple. The third value in each row uses the full-support perturbation.

| Term | Dense, sparse and perturbed |
| --- | --- |
| c | .036704, .025415, .037418 |
| Cauchy | .063899, .045837, .066045 |
| Entropy | .036504, .022599, .041581 |
| G | .006505, .000670, .006811 |
| Net correction | −.070204, −.043692, −.077018 |

These are diagnostics. No sign of the correction on
untried preparations is assumed.

## Where to get an independent charge

Draw W from the actual row at $`(E,F)`$ as in the
[deficit calculation](experiment.md#two-comparisons-on-the-same-histories).
Also draw U by **fresh** independent fair choices within
the original pairs A, independent of everything else given
A. U has the original law of X. Since
$`J=I(W;A,R\mid S)`$ and $`U-A-S`$ is a Markov chain,

```math
\Delta=n\ln5-H(U\mid S)+J+I(A;S\mid U).
```

Take $`O_i=(S,W_{< i},U_{>i})`$. At that observation let
p be the conditional law of $`U_i`$, q that of $`W_i`$, and
r that of $`W_i`$ given also $`(A,R)`$. Define $`d=D(r\Vert q)`$,
and let $`\beta`$ be the smaller cut-side probability under r.
For $`\nu`$ uniform on five sites,

```math
\begin{aligned}
 \sum_i𝔼[D(p\Vert\nu)+d]&\le\Delta,\\
 \sum_i𝔼[H(q)-d]&=Y+T,\\
 \sum_i𝔼 h(\beta)&\le T .
 \end{aligned}
```

For the first line the extra charge over $`n\ln5-H(U\mid S)`$
in the p terms is
$`\sum_i I(U_i;W_{< i}\mid S,U_{>i})`$.
Expand in both indices, or telescope the information
between the two partial words. This equals
$`\sum_i I(W_i;U_{>i}\mid S,W_{< i})`$.
Exactly that amount is removed from J in the d terms.
The fresh suffix gives no extra information given $`(A,F)`$.
The second line is therefore $`H(W\mid A,F)`$, which is
$`Y+T`$. In the last line the side prefix is already known
and $`H(D\mid A,F)=T`$. Using the W prefix without this fresh
suffix can charge the same information twice. Even the laws
of $`X_i`$ and $`W_i`$ given $`S,W_{< i}`$ can differ. An
[enumerated parity example](../checks/fresh_endpoints.py)
gives total variation $`4573/24000`$ on the joint laws with
that prefix.

There is a useful cut prediction test even at intermediate
uncertainty. Given the whole $`(S,W)`$ the sum of divergences of the
conditional $`U_i`$ from uniform is at most $`\Delta`$ by
conditional subadditivity and $`I(U;S,W)\le I(A;S,W)`$.
Interchange $`(X,W)`$, using fresh endpoints of the pairs
$`\{W_i,E_i\}`$. Suppose at a visible $`S,X_{< i}`$ a specified
two-site part is used with probability r. A fresh endpoint
falls there with probability at least $`r/2`$. Charge binary
divergence of $`\max(2/5,r/2)`$ from $`2/5`$. For instance if
the cut is predictable with certainty on at least 18%
of the contexts, averaged over positions with the true weights,
the cost is at least $`0.18\ln(25/24)/2>0.00367`$ per flag.
The prediction cannot use the actual reply as an input.

## Five possible sites

Set $`f(t)=-10\ln(t^{11/10}+(1-t)^{11/10})`$ on $`[0,1/2]`$.
Let m be the smaller q probability of the two sites of
$`A_i`$. Either cut side has q mass at least m. Coarse grain
to the side of r mass $`\beta`$, of q mass b. Minimizing
$`h(\beta)+11D_{\mathrm{bin}}(\beta\Vert b)`$ gives $`f(b)`$
for $`b\le1/2`$ by normalizing the powers of b and $`1-b`$.
If $`b>1/2`$ replace b by $`1/2`$ to decrease the divergence.
By monotonicity, including zero entries by limits,

```math
h(\beta)+11d\ge f(m).
```

Sort q increasingly, calling its first three entries
$`x,y,t`$. Then $`t\le1/3`$. Each endpoint j occurs in the
pair with probability $`2p_j`$ conditional on $`O_i`$.
Shortfalls below $`f(t)`$ can only come from the first
two sites. Thus

```math
𝔼[f(m)\mid O_i]\ge
 f(t)-2\sum_{j=1}^2 p_j[f(t)-f(q_j)] .
```

Take $`K=3.9`$, $`a=11K-1=41.9`$, $`u(s)=\exp(2Kf(s)/a)`$.
Subtract $`aD(p\Vert\nu)`$ and optimize the last linear term
in p by tilting the uniform law. The conditional mean of
$`H(q)-Kh(\beta)-(a+1)d-aD(p\Vert\nu)`$ is at most

```math
\begin{aligned}
&H(q)-Kf(t) \\
&\quad+a\ln\frac{3+u(t)[1/u(x)+1/u(y)]}5 .
\end{aligned}
```

This in turn is bounded by $`M_0(t)+N(x)+N(y)`$, where

```math
\begin{aligned}
 M_0(t)&=h(t)+(1-t)\ln2-Kf(t)\\
 &\quad+a\ln[(3+2u(t))/5],\\
 N(s)&=s(1-\ln(2s))-(2K/5)f(s).
 \end{aligned}
```

For entropy equalize the largest two entries and use the
tangent to their joint contribution at $`x+y=0`$. Its slope
is at most $`1-\ln2`$. For the log term put $`u=u(t)`$.
The saving relative to $`x=y=0`$ is at least
$`a u\sum_{s=x,y}(1-e^{-2K f(s)/a})/(3+2u)`$ with the
sum counting both entries. Use $`1-e^{-v}\ge ve^{-v/2}`$
and $`\sqrt u/(3+2u)\ge1/5`$ for $`1\le u\le9/4`$.
In fact $`u\le 2^{78/419}< 3/2`$.

[Integer interval arithmetic](../checks/orientation_price.py)
on $`[0,1/3]`$ proves $`M_0< 0.7275965`$ and $`N< 0.0000015`$.
For each interval evaluate the increasing entropy parts at
the right endpoint and the decreasing penalty parts at
the left. The derivative of the combined penalty in
$`M_0`$ with respect to f is $`K(2u-3)/(3+2u)< 0`$.
The program bounds the tenth roots by integer bisection,
the exponential by positive Taylor terms and the logarithms
by range reduction and the positive odd series. Summing
the three local estimates proves

```math
Y< 0.7276 n+2.9T+41.9\Delta .
```

At the target this gives the stated strict lower bound on T.
For the original correction, $`d_*\le L\le\Delta`$ gives

```math
\begin{aligned}
c-G-\sum_i s_i&\le n(C-B), \\
c-G-\sum_i s_i&\le n(0.7276-B) \\
&\quad+2.9T+42.9\Delta .
\end{aligned}
```

Splitting at $`\Delta=n(C-B)/25`$ proves a bound of
**$`25\Delta`$** whenever $`T/n\le0.05298`$.
The [site labels](labels.md) with all positions covered
and [zero-cost triangles](triangle.md) have enough deficit
for the first term alone to suffice. See the [arithmetic](../checks/sharp_rates.py).
For general intermediate T a simultaneous upper price at
these different observations is still missing.
