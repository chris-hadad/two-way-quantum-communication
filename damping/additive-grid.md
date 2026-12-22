# The remaining two-by-three box

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#short-bank)

The [box reduction](additive-boxes.md) leaves six cells with
entries equal to a row function plus a column function. Move
the minimum of the row function to the column function. Both
remain nonnegative. The zero table is immediate, so scale the
five function values to sum to one. This preserves every ratio
of a line sum to an entry. After permuting names we have

```math
\begin{pmatrix}
t & u & v\\
c+t & c+u & c+v
\end{pmatrix},
\qquad
0\le t\le u\le v,\quad c\ge0,\quad c+t+u+v=1 .
```

In the column for w the ratios L on positive cells are
$`2+1/w`$ and $`2+(1+c)/(c+w)`$. Write
$`\alpha=\ln(3/2)`$, $`f(z)=e^{-\alpha/z}`$ for positive z and
$`f(0)=0`$. Each cell contributes a common factor $`(2/3)^2`$
times an f value. The required bound $`W_D\le(8/9)^2`$ is
therefore

```math
 F_c(t)+F_c(u)+F_c(v)\le16/9,\qquad
 F_c(w)=f(w)+f\left(\frac{c+w}{1+c}\right).
```

A finite cover can certify strict inequalities away from the
ties. We handle the regions containing ties first.

## Where equalizing columns works

For $`z>\alpha/2`$ we have $`f''(z)<0`$. In particular,
$`F_c`$ is strictly concave on $`[.21,1]`$, since its second
argument is at least w there and $`\alpha<.42`$.

**If $`t\ge.21`$**, replace t, u and v by their mean.
This increases the left side strictly unless all three
already agree. The resulting table is a product of a function
of the row and a constant function of the column. The
[one-side inequality](additive-boxes.md#why-one-sum-is-enough)
applied twice proves the bound. Equality requires a constant
positive table here, since both rows are positive.

**If $`a=c+t\le.1`$ and $`u\ge.21`$**, replace u and v by
their mean $`m=(1-a)/2`$. Then $`(c+m)/(1+c)\le1/2`$ since
$`c\le a`$. Using $`1/(1-a)\ge1+a`$ gives

```math
 F_c(u)+F_c(v)\le2F_c(m)
 \le\frac89\left(e^{-2\alpha a}+1\right).
```

For positive a the gap from $`16/9`$ is greater than $`a/2`$.
Indeed $`1-e^{-y}\ge y/(1+y)`$ for $`y\ge0`$, so the gap
divided by a is at least
$`(8/9)(4/5)/(1+.08)>1/2`$ using $`2\alpha>4/5`$.
The remaining term is smaller than this gap,

```math
 \frac{F_c(t)}{a}\le\frac{2f(a)}{a}
 \le20(2/3)^{10}<.4 ,
```

because $`f(a)/a`$ increases up to $`\alpha`$. At $`a=0`$
equality requires $`c=t=0`$ and $`u=v=1/2`$. This gives a
constant on a two-by-two support. Both analytic regions thus
give the needed equality condition.

## An integer cover of the rest

The [checker](../checks/README.md#short-bank) starts with the
unit cube in $`(c,t,u)`$. Each visit uses a closed cube with
lower corner $`(C,T,U)/d`$ and side length $`1/d`$. Set
$`V=d-C-T-U`$ so $`v\le V/d`$. Apply the following tests in
order.

| Test | Reason to stop on this cube | Count |
| --- | --- | ---: |
| $`V< U`$ or $`T>U+1`$ | No ordered triple | 1,089 |
| $`100T\ge21d`$ | All three columns can be equalized | 404 |
| $`10(C+T+2)\le d`$ and $`100U\ge21d`$ | The two larger columns suffice | 48 |
| Strict upper bound below $`16/9`$ | No equality here | 4,242 |

For the last test use $`c'=(C+1)/d`$ and evaluate an upper
bound on

```math
 F_{c'}((T+1)/d)+F_{c'}((U+1)/d)+F_{c'}(V/d).
```

First raise c while the three true arguments w are still at
most one. The ratio $`(c+w)/(1+c)`$ is then nondecreasing in c.
Next raise each w at fixed $`c'`$. These separate upper bounds
need not themselves satisfy the sum constraint.

For exact arithmetic put $`l=.4054`$. With $`h=1/5`$, use the
series for $`2\,\mathrm{atanh}(h)`$ to bound the logarithm,

```math
 l< A=2(h+h^3/3+h^5/5)<\alpha
 \le A+\frac{2h^7}{7(1-h^2)}<.42 .
```

For each positive rational z bound $`10^8 f(z)`$ from above by
the integer

```math
 \left\lceil
 \frac{10^8}{\sum_{k=0}^{10}(l/z)^k/k!}
 \right\rceil .
```

The denominator is a lower bound on $`e^{\alpha/z}`$.
For $`l/z=p/q`$ multiply through by $`10!\,q^{10}`$ to compute
the ceiling by integer division. Use zero at zero. Accept only
if nine times the sum of the six integers is strictly less than
$`16\cdot10^8`$.

Otherwise bisect all three axes and visit all eight children.
The checker verifies 826 splits and 5,783 leaves, with no
unresolved cube at denominator 256. This comparison includes
the boundaries of the cubes and any zero entries. Together
with the two analytic cases it completes the box estimate.
