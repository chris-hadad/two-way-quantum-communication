# Why rank seven needs more than the quadratic estimate

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

We give another way to prove a strict gap below three rails
for [a first projective measurement on a fresh pair](first.md).
In that proof two costs work together. Here we drop the
overlap cost altogether. A sharper estimate of the marginal
cost alone suffices.

Use natural logarithms. With $`R=64/9`$, our upper rate in nats
per pair is

```math
\ln R-\kappa,\qquad
 \kappa=\frac{9411019675}{1082331758592}
       =0.00869513400146\ldots .
\quad\text{(1)}
```

This is weaker than the bound using both costs but still
strictly below $`(16/9)\ln3`$. The required deduction is only
$`0.0085699928\ldots`$. The difference between the two proofs
matters most for a projector of rank seven.

## Measure the difference on Alice's side

Pick one nonzero projector $`G`$ of rank $`r\le32`$ and group
all other outcomes into its complement. Put $`p=r/64`$ and
$`d=56^2`$. Use the [true and comparison states](first.md#the-two-states-on-the-actual-pair)
of the first proof. Write $`X,Y`$ for the Alice effects of
that proof's equation (3). Thus the unnormalized Alice
marginals on the selected branch are $`X/d,Y/d`$ and on the
other branch $`(I-X)/d,(I-Y)/d`$. The branch probabilities
are the same for both inputs.

For $`1\le r\le6`$, pinching the small branch at Bob gives
an upper cost $`\ln r`$ there, while the other branch costs
at most $`\ln R`$. The saving $`p\ln(R/r)`$ is concave in $`r`$
and is at least $`0.0159280`$ at both endpoints.

For the other ranks use the same basis for both branches,
an eigenbasis of $`X-Y`$. Denote the diagonals of $`X,Y`$
in this basis by $`a_x,b_x`$. Alice's basis index $`x`$
has uniform law for either input after summing the flags.
Conditional on $`x`$ the flag has binary probabilities
$`a_x,1-a_x`$ or $`b_x,1-b_x`$. By data processing, measuring
Alice in this basis gives a lower bound $`D_*`$ on the mean
marginal divergence. With the usual conventions at zero,

```math
\begin{aligned}
 D_*&=\frac1d\sum_x d_{\rm bin}(a_x\Vert b_x),\\
 d_{\rm bin}(a\Vert b)&=a\ln(a/b)+(1-a)\ln((1-a)/(1-b)).
 \end{aligned}
```

This is a proof device. Neither party needs to measure
the basis index. Although $`X`$ and $`Y`$ may fail to commute,
the diagonal of their difference accounts for its entire
squared Frobenius norm.

## Use the curvature away from one half

Write $`\|M\|_2^2=\mathop{\mathrm{Tr}}\nolimits(M^*M)/\dim M`$ for
the normalized squared norm on square matrices. We use

```math
d_{\rm bin}(a\Vert b)
 \ge (a-b)^2\left[2+\tfrac83(b-\tfrac12)^2\right].
\quad\text{(2)}
```

Indeed $`h(z)=z\ln z+(1-z)\ln(1-z)`$ satisfies
$`h''(z)=1/[z(1-z)]\ge4+16(z-1/2)^2`$ in the interior.
Use the integral remainder for $`h(a)-h(b)-h'(b)(a-b)`$.
Writing $`u=a-1/2`$ and $`v=b-1/2`$, the extra term in the
coefficient of $`(a-b)^2`$ is at least

```math
16\int_0^1(1-t)((1-t)v+tu)^2\,dt
      =\tfrac43[(u+v)^2+2v^2].
```

Take limits at $`a=0,1`$. If $`b=0`$ or $`1`$, domination on
both branches forces $`a=b`$.

In particular $`D_*\ge2\|X-Y\|_2^2`$. Use also
$`(b-\tfrac12)^2\ge\tfrac12(p-\tfrac12)^2-(b-p)^2`$,
$`|a-b|\le1`$, and bound the sum of squared diagonal
deviations of $`Y`$ by its full squared deviation. This gives

```math
\begin{aligned}
 D_*&\ge U\|X-Y\|_2^2-W\|Y-pI\|_2^2,\\
 U&=2+\tfrac43(p-\tfrac12)^2,\qquad W=\tfrac83 .
 \end{aligned}
\quad\text{(3)}
```

The subtraction is small enough when the comparison marginal
is sufficiently flat.

## The least saving over all projectors

Recall the [one-axis maps](first.md#cost-of-changing-alices-state).
For clarity, let $`F_{ij}`$ be the sum of the matrices
$`|e\cup\{i\}\rangle\langle e\cup\{j\}|`$ over two-site loss
sets $`e`$ disjoint from $`\{i,j\}`$. Define

```math
\begin{aligned}
 T(M)&=\tfrac13\sum_{i,j}M_{ij}F_{ij},\\
 V(M)&=\tfrac18\left((\mathop{\mathrm{Tr}}\nolimits M)I+\sum_{i\ne j}M_{ij}F_{ij}\right).
 \end{aligned}
```

Then $`X=(T\otimes T)(G^\top)`$ and $`Y=(V\otimes V)(G^\top)`$.
The full transpose in the product site basis accounts for
the partial trace against $`|i\rangle\langle j|`$. Counting
triples gives

```math
\mathop{\mathrm{Tr}}\nolimits(F_{ij}^*F_{kl})
     =15\delta_{ik}\delta_{jl}+6\delta_{ij}\delta_{kl}.
```

Indeed an ordered replacement of a site has 15 possible
common loss sets and distinct replacements have disjoint
matrix support. A site lies in 21 triples and two distinct
sites occur together in six.

The scalar, traceless diagonal and off-diagonal spaces
have mutually orthogonal images under $`T`$. It is unital
and scales squared norm by $`\gamma=5/21`$ on either
nonscalar space. On those three spaces $`V`$ equals $`T`$
times $`1,0,3/8`$ respectively. Decompose $`G^\top-pI`$ into
the eight tensor sectors other than scalar times scalar.
Their squared norms sum to $`p(1-p)`$ by idempotence.
For a sector with $`k`$ nonscalar factors put $`\theta=0`$
if there is a traceless diagonal factor, and
$`\theta=(3/8)^k`$ otherwise. Per unit squared norm in
this sector the contributions to $`\|X-Y\|_2^2`$ and
$`\|Y-pI\|_2^2`$ are respectively

```math
\gamma^k(1-\theta)^2,\qquad \gamma^k\theta^2 .
```

For $`8\le r\le32`$ the first coefficient is smallest at
$`k=2,\theta=9/64`$. The simple quadratic bound gives at least

```math
2(5/21)^2(55/64)^2(1/8)(7/8)
       =0.009158300975\ldots >\kappa .
```

At $`r=7`$, $`p=7/64`$ and $`U=6769/3072`$. For fixed $`k`$,
$`\gamma^k[U(1-\theta)^2-W\theta^2]`$ decreases on
$`0\le\theta\le1`$. The respective minima for $`k=1,2`$ are

```math
\frac{477485}{4128768},\qquad \frac{495316825}{5549064192}.
```

The smaller times $`p(1-p)=399/4096`$ is exactly $`\kappa`$.
The uniform estimate using just the constant two in (2)
would have given $`0.0081566118\ldots`$ at this rank. Even
the actual quadratic term of a [flat complex projector](first.md#a-flat-diagonal-can-still-be-costly)
can fall short.

Combining the ranks proves (1) by [marginal subtraction](first.md#a-local-marginal-can-be-subtracted)
and [the rate argument](first.md#why-this-bounds-a-rate).
Refining the complement preserves the mean bound as in the
[exponential proof](strong.md#application-to-the-fresh-pairs).
Substituting $`L=\ln R-\kappa`$ there gives a high-loss
coefficient of at most $`0.5282869823`$.

## Exact constants and complex examples

Run `python3 -B checks/curvature.py`. The [check](../checks/curvature.py)
enumerates the phase characters and 4,096 Gram entries and
bounds every rank with rational arithmetic. For $`x\ge1`$ put
$`z=(x-1)/(x+1)`$. Truncating the odd series for $`\ln x`$
after $`2z^{119}/119`$ leaves a tail between zero and
$`2z^{121}/[121(1-z^2)]`$. In particular
$`\ln R-(16/9)\ln3<857/100000<\kappa`$.

For the numerical examples take a unit vector supported on the span of
$`|j,j\rangle`$ for $`0\le j<8`$, with coefficients proportional to
$`e^{2\pi i j/8}`$ or $`(j+1)e^{2\pi i j/8}`$ at site $`j`$.
Use the flat vector projector and the complements of each
vector projector **within that eight-dimensional span**.
The two complements have rank seven. Only common letters
of Alice's two triples can move, so fixed exclusive sets
split the matrices into blocks of size at most 56.
Diagonalizing the difference in each block checks the
inequalities, including zero true probabilities. The
unequal example has a commutator norm about $`0.003339`$.
The script uses $`10^{-12}`$ for zero rows and absolute
tolerance $`10^{-9}`$ on the summed entropy inequality.
These examples test the implementation. The sector
argument covers arbitrary projectors.
