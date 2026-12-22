# Exchanging two survivors

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#eight-tests)

There is extra information at the first position in the
[prefix proof](eight-prefixes.md). At fixed E,S,R the original
survivor X and the redrawn survivor W are exchangeable. Consider
a loss and a redrawn survivor that both avoid the two likeliest
names, while the original survivor is one of those two. Swapping
the survivors then forces a different event. This lowers the
first loss from .014644 to .00868.

Use the [same bank and notation](eight-tests.md#one-experiment-and-two-extra-draws).
Put $`V_1=H(W_1\mid B,R,S)`$, $`J_1=I(X_1;B,R\mid S)`$
and $`\mu=P_{X_1}`$. The claim for the first position is

```math
\begin{aligned}
 &V_1+8J_1+7I(B_1;S)+11D(\mu\Vert U_5)\\
 &\qquad>.276[H(X_1\mid S)-\ln2]-.00868 .
\end{aligned}
```

## A signed test for a swap

At fixed s, sort $`p=P_{X_1\mid s}`$ decreasingly. In this
order let $`G=\{1,2\}`$, $`L=\{3,4,5\}`$, $`x=p_3`$,
$`y=p_4`$, $`z=p_5`$. For $`b=B_1`$ and $`j=X_1`$ define

```math
 D_b(j)=\mathbf{1}_{b\subset L,\ j\in G}
      -\mathbf{1}_{|b\cap L|=1,\ j\in L\setminus b}.
```

Exchanging X and W sends every occurrence of the first event
into the second at the same E,S,R. Indeed E stays in L while the
pair acquires an endpoint in G, and the old W letter differs
from E. Thus the score has nonpositive mean at s. For fixed b
its range has length at most one.

Given B,R,s, let v be the law of $`X_1`$ and u its mass on one
cut side. Its side entropy contributes $`h(u)`$ to $`V_1`$.
In this chapter set $`\eta=.12`$ and use

```math
 g(t)=-6\ln(t^{7/6}+(1-t)^{7/6}),\qquad a(t)=e^{-g(t)/7}.
```

Grouping seven of the eight divergences by the cut as in
[the prefix argument](eight-prefixes.md#entropy-of-the-next-letter)
gives

```math
\begin{aligned}
 h(u)+8D(v\Vert p)+\eta\mathrm E_v D_b
 \ \ge\ g(\min_{j\in b}p_j)+\eta\mathrm E_p D_b-\eta^2/8 .
\end{aligned}
```

For the last divergence use $`2w^2-\eta w\ge-\eta^2/8`$
at total variation w. On averaging, the score on the left
can be dropped by its sign.

## Scores shared across all ten pairs

Write $`a=a(x)`$, $`f=e^{-\eta(1-x)/7}`$ and
$`d=e^{\eta x/7}-f`$. Now use u for a vector of scores,

```math
 u_1=u_2=a+d,\qquad u_3=a-d,\qquad
 u_j=2f a(p_j)-a+d\quad(j=4,5).
```

For every pair b,

```math
 \exp\left[-\frac{g(\min_{j\in b}p_j)+
                \eta\mathrm E_p D_b+\eta(y+z)}7\right]
   \le\tfrac12\sum_{j\in b}u_j .
```

On the pair within G the left side is at most a. Pairing G
with 3 gives a. Pairing G with $`j=4,5`$ gives at most
$`e^{\eta x/7}a(p_j)\le f a(p_j)+d`$. Pairing 3 with j
gives $`f a(p_j)`$. For 4 and 5 the spare term on the right
is $`f a(y)-a+d\ge0`$ since $`a(y)\ge a`$ and $`d\ge1-f`$.

Tilt the unconditional law of $`B_1`$ by the exponential on the
left and compare with its conditional law at s. Fair orientation
makes the prior mean on the right $`\mu\cdot u`$, restoring
the original names. Nonnegative divergence and
$`-\ln t\ge1-t`$ give

```math
 V_1+8J_1+7I(B_1;S)
 \ge\mathrm E_S[7(1-\mu\cdot u)-\eta(y+z)-\eta^2/8].
```

Let $`v'=u+.26p`$, with bars denoting uniform means.
We may replace $`\mu\cdot u`$ by
$`\bar u+(\mu-U_5)\cdot v'`$ because the increase averaged
over s is $`.26\sum_j(\mu_j-1/5)^2\ge0`$. This uses a
single prior for all answers.

For the nonuniformity term we use

```math
 11D(\mu\Vert U_5)-7(\mu-U_5)\cdot v'
       \ge -2.5\,\mathrm{Var}_{U_5}(v').
```

Indeed $`.90\le a(t)\le1,\ f\ge .98,\ 0\le d\le .038`$.
The last two u entries are between $`(2f-1)a`$ and
$`2-.90+.038`$. With $`p_4,p_5\le1/4`$ this puts every
entry of $`v'`$ in $`[.862,1.298]`$. Tilt the uniform law
by the exponential of $`t=(7/11)(v'-\bar v')`$.
For $`|t|\le b=.44(7/11)`$, the series gives
$`e^t\le1+t+t^2/(2(1-b/3))`$. Use $`\ln(1+t)\le t`$
on the resulting mean and $`49/[22(1-b/3)]<2.5`$.

## From three names to five

By the [tail entropy bound](eight-prefixes.md#entropy-of-the-next-letter),
with $`k(t)=h(t)-t\ln2`$ and $`w=(p_1-p_2)/2`$,

```math
 H(p)-\ln2\le k(x)+k(y)+k(z)-2w^2 .
```

Equalizing the first two entries reduces the variance by
$`2(.26)^2w^2/5`$, covered by the last term. For the equalized
triple $`p^0=((1-x)/2,(1-x)/2,x,0,0)`$, let $`u^0,v^0`$
be the scores u and $`v'`$ by the same formulas. On
$`0\le x\le1/3`$, the [integer check](../checks/eight-tests/swap.py)
gives

```math
\begin{aligned}
 7(1-\bar u^0)-2.5\,\mathrm{Var}_{U_5}(v^0)-\eta^2/8
     &>.276 k(x)-.008,\\
 v^0_3-\bar v^0 &\ge-.08 .
\end{aligned}
```

Restore $`t=y,z`$ to the tail positions, reducing the two
equal top entries accordingly. Each restored u entry falls by
$`l_t=2f(1-a(t))`$. In fact no entry of $`v'`$ increases.
The function a is the $`\ell_{7/6}`$ norm of $`(t,1-t)`$,
hence convex. Since $`a(1/2)<.91`$, its chord gives
$`l_t\ge2(.98)(.18)t\ge .26t`$.

All centered entries, before and after restoration, are at least
$`-.11`$. For the top three use $`v'_1,v'_2\ge v'_3=v^0_3`$
and the decreasing mean. For the last two, differentiation
gives $`-a'(t)\ge .1`$ through $`1/3`$ because
$`(2/3)^{1/6}-(1/3)^{1/6}>.1`$. With $`d\ge(1-f)a`$,

```math
 v'_j-v'_3\ge[2(.98)(.1)-.26](x-p_j)\ge-.064/3 .
```

The sum of the decreases in entries is $`l_y+l_z`$. In the
difference of the two sums of centered squares, the change in
mean multiplies a sum of centered entries and cancels. Hence
the variance increase is at most $`.22(l_y+l_z)/5`$. After
the $`\eta t`$ charge the net gain per tail is at least

```math
 \frac{6.45}{5}\,2(.98)(1-a(t))-.12t
       >.276 k(t)-.00034,\qquad 0\le t\le1/4.
```

The [same check](../checks/eight-tests/swap.py) verifies this
last inequality. The loss is $`.008+2(.00034)=.00868`$.

## Restoring the last seven positions

Use the [product comparison](eight-prefixes.md#paying-for-a-nonuniform-preparation)
on positions 2 through 8, keeping $`X_1`$ in every prefix.
Its terms are $`V-V_1,\ 8(J-J_1),\ 4I(B_{2:8};S,X)`$
and $`11D_{2:8}`$. The third is at most $`4(I+J)`$.
Add the first-position bound, using
$`D(\mu\Vert U_5)+D_{2:8}\le D_X`$ and $`I(B_1;S)\le I`$.
Substitute $`V=H-8C+D_X+I`$ to get

```math
 .724H+12\Delta>8(C-.276\ln2)-7(.014644)-.00868.
```

At $`\Delta\le .006244`$ this proves the [2,330 bound](eight-tests.md).
The arithmetic uses outward integer sixth and seventh roots,
the odd log series through degree 41 after reduction to
$`[1,2]`$, and the exponential through degree 11 at arguments
at most $`1/50`$. The tails are bounded by
$`2/(43\cdot3^{43}(1-1/9))`$ and $`2/(50^{12}12!)`$.
The checker bisects, enclosing each centered entry before
squaring. It accepts 1,649 triple intervals and 327 tail intervals.

## Why the improvement stops after one position

Here is a complete experiment in which conditioning on the first
letter **reverses the sign** of the swap test at the second.
Use names 0 through 4. Take the first two occupied pairs to be
04 and 04 with probability $`1/4`$, otherwise 24 and 24. All
remaining pairs are 34. Bob reports whether the first two
survivors are 00 or 22, using a common yes label.

With probability $`1/3`$ Alice isolates the larger endpoint
everywhere. Otherwise use that endpoint and the smallest
unoccupied name, except on 04 and 24 where the chosen side is
43. This rule separates the occupied names on every input.

On yes, at position two take $`G=\{0,1\}`$. The
[two-guess event](eight-tests.md#how-often-can-two-guesses-succeed)
has probability $`1/2`$ and the mean swap score is zero.
Condition also on $`X_1=0`$. Now the event has probability
$`7/8`$ and the mean score is $`3/4`$, with G holding the two
most likely names using increasing tie breaking. The
[enumeration](../checks/eight-tests/swap.py) retains 1,024
positive histories and redraws only within each actual E,S,R.
