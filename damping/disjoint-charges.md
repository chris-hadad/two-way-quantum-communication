# Dividing the cost of the shared word

[Damping](README.md) · [Checks](../checks/README.md#feedback) · [Seven words and their rows](disjoint-inputs.md#the-shared-word)
· [Why the charges suffice](disjoint-rows.md)

At a fixed representative table we have two uniform crossings,
with weights t and $`1-t`$. Their words are H,P,Q,R and H,U,V,W.
The difficulty is H. Its four possible replies are 00, 01, 10
and 11. The silent choice spends t on 00 and $`1-t`$ on 11.
A general reply can move mass in either direction or give some
of it to 01 and 10. We will balance the cost across all seven
words using just these four probabilities.

Each charge below is linear in the nine likelihoods. At a fixed
reply multiply each word's charge by its mass **per orientation**,
including the reply probability and before the likelihood.
The [row tests](disjoint-rows.md) show that the sum over words
pays for all rows at that reply, including all four orientations.
Here we specify the charges and show that their total is exactly
the silent allowance after subtracting the cost of the names
within each color.

## Allocating the replies at H

In the first crossing's coordinates use the names on the left.
In the second crossing's own coordinates use the names on the
right, obtained by exchanging colors 0 and 1 on both axes.

```math
 \begin{pmatrix}a&b&c\\d&e&f\\g&h&i\end{pmatrix},
 \qquad
 \begin{pmatrix}e&d&f\\b&a&c\\h&g&i\end{pmatrix}.
```

In the second coordinates P,Q,R stand for U,V,W respectively.
In either system the main reply M is 00 in local colors and
the two mixed replies I,J are 01 and 10. Thus the first I and
second J refer to the same physical color reply.

Write $`h_{ij}`$ for the actual reply probabilities at H in the
first coordinates. For now take $`0< t<1`$.

* **Balanced allocation.** If $`h_{00}\le t`$ and $`h_{11}\le1-t`$,
  give the first crossing all of 00 and enough of 01 and 10 to
  bring its total to t. Give the second the rest. Each has its
  original weight, so put $`m=1`$ in each.
* **Imbalanced allocation.** Otherwise exchange the crossings
  if necessary so that $`h_{11}>1-t`$. Give the first all of 00,
  01 and 10. The second gets just 11. Call the first the donor
  and the second the receiver. Write their respective totals as
  $`t(1-z)`$ and $`(1-t)(1+s)`$. Thus $`tz=(1-t)s`$. Put
  $`m=1-z`$ on the donor and $`m=1+s`$ on the receiver.

Within each allocation use proportions $`p=1-u-v,u,v`$ on M,I,J
in its own coordinates. On the receiver $`p=1`$. We take $`z<1`$
until the [endpoint argument](#zero-allocations-and-endpoints).

Write $`M,I,J`$ also for the charges on those replies at H.
Each of P,Q,R has one charge for all its replies. The total cost
per unit mixing weight in one crossing, in units of $`1/36`$, is

```math
             4m(pM+uI+vJ)+2P+2Q+R.
```

In particular, suppose both allocations give mass to the same
mixed reply. Use the first charge at H for **all** of the H mass
on that reply, obtaining one upper bound. Use the second charge
for all of it, obtaining another. Keep the other words' charges
fixed. Average these bounds in the proportions allocated to
that reply. This gives the displayed split cost while bounding the
entropy of the original unsplit rows. If H never uses that reply,
use an available bound with zero mass on H. The other words
are still covered.

## Parameters

All finite decimals denote exact rationals. Set

```math
 \begin{aligned}
 \alpha&=\ln(3/2), & L&=\ln3,\\
 C&=2\alpha, & T&=L+\alpha,\\
 r&=.700, & K&=C-r/4, & D&=2L-r .
 \end{aligned}
```

For an imbalance put

```math
       \lambda=.086,\qquad G=K-\lambda z,\qquad Y=K-\lambda z^2 .
```

Use $`\tau=\sqrt{k\ell}`$ throughout.

| Allocation | $`k,\ell,\tau`$ | $`\beta,\epsilon,\sigma`$ | $`w`$ |
| --- | --- | --- | ---: |
| Balanced | all .61097 | .39033, .10535, .12743 | .27142 |
| Donor | $`K^2/G,\ Y^2/G,\ KY/G`$ | .390, .058, .064 | .302 |
| Receiver | all Y | unused | .274 |

Each charge has two parts. The first uses the four cells b,c,d,g.
The second uses e,f,h,i. Cell a has zero silent cost in these
coordinates.

## The first part

At H define the two linear forms

```math
    D_1=(\alpha-\tau/2)d+(k/2)g,\qquad
    D_2=(\alpha-\tau/2)b+(k/2)c .
```

Use $`D_1+D_2`$ for M, $`D_1+\beta c`$ for I and
$`D_2+\beta g`$ for J. On the receiver only M is needed.

For P,Q,R first put $`A=mv`$ and use

```math
 \begin{aligned}
 U_d&=\ell+A(C-\tau-\sigma),\\
 U_g&=L-\tau+A(k-2\beta+\epsilon).
 \end{aligned}
```

| Word | Terms on d,g |
| --- | --- |
| P | $`U_d d+U_g g`$ |
| Q | $`(\alpha+A\sigma)d`$ |
| R | $`(L-2A\epsilon)g`$ |

Add the transposed table for b,c, interchanging P and Q and
using $`A=mu`$. In both tables omit the A terms on the receiver.
The adjustment pays exactly for changing the H charge. For example
the d,g change at H is $`4A(\beta g-D_1)`$. The changes at P,Q,R
with multipliers 2, 2 and 1 sum to

```math
     2A(C-\tau)d+2A(k-2\beta)g=-4A(\beta g-D_1).
```

## The second part

Use the following forms at the vertices of the triangle of
proportions. Number the vertices 0, 1, 2 for all M, all I, all J.
Even where a main reply has zero proportion, specify its charge
for use in interpolation.

| Word and reply | Terms on e,f,h,i |
| --- | --- |
| H at M | $`a_e e+a_h h+a_f f+(r/4)i`$ |
| H at I, vertex 1 | $`E e+H_h h+H_f f`$ |
| P | $`X_P e+B_P h+w f`$ |
| Q | $`X_Q e+B_Q f+w h`$ |
| R | $`r e+B_R i`$ |

Transpose vertex 1 to get vertex 2, including the J charge and
the interchange of P,Q. The receiver needs just vertex 0.

### Balanced allocation

Set

```math
 \begin{aligned}
 X&=.52966,\qquad P_0=.67934,\qquad E=.00835,\\
 H_h&=.37994,\qquad H_f=.30786 .
 \end{aligned}
```

| Coefficients | Vertex 0 | Vertex 1 |
| --- | --- | --- |
| $`a_e,a_h,a_f`$ | $`K-X,X/2,X/2`$ | .09926, .28445, .26483 |
| $`X_P,X_Q`$ | both X | $`P_0,2(K-E)-P_0`$ |
| $`B_P,B_Q`$ | both $`T-X-w`$ | $`T-2H_h-w,T-2H_f-w`$ |
| $`B_R`$ | D | $`2L`$ |

### Imbalanced allocation

Use $`x=.533,\ c_0=K-x,\ \delta=.150`$. On the donor set

```math
 \begin{aligned}
 F&=(x-\delta z^2)/2,\qquad O=.060-.035z,\\
 E&=.125,\qquad H_h=.305,\qquad H_f=\tau/2+.005,\\
 B(y)&=T-zY-2my-w .
 \end{aligned}
```

| Coefficients | Vertex 0 | Vertex 1 |
| --- | --- | --- |
| $`a_e,a_h,a_f`$ | $`c_0/m,F,F`$ | $`c_0/m+O,F,F`$ |
| $`X_P,X_Q`$ | both x | both $`K-mE`$ |
| $`B_P,B_Q`$ | both $`B(F)`$ | $`B(H_h),B(H_f)`$ |
| $`B_R`$ | D | $`2L-rz`$ |

On the receiver use

```math
 \begin{aligned}
 a_e&=c_0/m, &a_h=a_f&=x/2,\\
 X_P=X_Q&=x, &B_P=B_Q&=T-x+c_0s-w,\qquad B_R=D.
 \end{aligned}
```

### Interpolation

Interpolate the second parts of P,Q,R with weights p,u,v.
Denote the main charges at the three vertices by
$`M_0,M_1,M_2`$ and the other two by $`I_1,J_2`$, still using
only this second part. At H use

```math
 \begin{aligned}
   M&=pM_0+uM_1+vM_2,\\
   I&=I_1+p(M_0-M_1),\\
   J&=J_2+p(M_0-M_2).
 \end{aligned}
```

The last two adjustments let us charge a rare reply differently
from a reply used all the time. They cancel in the average since

```math
           pM+uI+vJ=pM_0+uI_1+vJ_2 .
```

For fixed proportions and either choice of the H charge on a
mixed reply, each row bound is linear in the assigned coefficients.
So we can verify the interpolations at the vertices, keeping
the actual row masses fixed in those tests.

## Adding the charges

The silent coefficients per unit mixing weight come from multiplying the
per-orientation weights $`4,2,2,1`$ by the log costs of the
surviving colors, then summing orientations. For example,
survivor 01 occurs in H and P, giving $`(4+2)\alpha`$.
The balanced allocation gives exactly the silent column below.
The two changes are each in the crossing's **own** coordinates.

| Cell | Silent | Donor change | Receiver change |
| --- | ---: | ---: | ---: |
| a | 0 | 0 | 0 |
| e | $`4C`$ | 0 | 0 |
| b,d | $`6\alpha`$ | $`(-4\alpha+2Y)z`$ | $`(4\alpha-2Y)s`$ |
| c,g | $`3L`$ | $`-2Kz`$ | $`2Ys`$ |
| f,h | $`2T`$ | $`-2Yz`$ | $`2Ks`$ |
| i | $`2L`$ | $`-rz`$ | $`rs`$ |

For d and g the first part gives the changes

```math
    4(m-1)\alpha+2(\ell-m\tau),\qquad 2(mk-\tau).
```

On the donor $`Y-mK=zG`$, giving $`\ell-m\tau=Yz`$ and
$`mk-\tau=-Kz`$. For the second part it suffices to add the
charges used at each vertex, by the interpolation identity.
For instance, on the donor e has coefficient
$`4c_0+4x+r=4C`$ at 0 and $`4mE+4(K-mE)+r=4C`$ at 1.
On h the coefficient is $`4my+2B(y)+2w=2(T-zY)`$, with
$`y=F`$ or $`H_h`$ respectively. On i the coefficient at 0
is $`mr+D=2L-rz`$, the same as the entire R contribution at 1.
The other entries follow by the same additions.

Swapping colors interchanges the c,g group with f,h and preserves
the b,d group. Thus after multiplying by t and $`1-t`$ the changes
cancel, since $`tz=(1-t)s`$. Restoring the factor $`1/36`$ gives
exactly the required color cost.

## Zero allocations and endpoints

The [row proof](disjoint-rows.md) uses $`0< t<1`$ and $`z<1`$.
At $`z=1`$ all of H goes to 11. **At fixed interior t**, change
only H to give probability $`\eta`$ to 00 and $`1-\eta`$ to 11,
with $`0<\eta< t`$. Both are legal on all orientations. Now
$`z=1-\eta/t<1`$. Let $`\eta`$ decrease to zero in the actual
entropy inequality. Every homogeneous row entropy is continuous
even at zero mass and the silent cost has not changed. Exchange
the crossings for the opposite case.

Only then take either endpoint of t, keeping the likelihood and
the completed reply law fixed. Both the row entropies and the
silent cost are continuous. No limit of an individual charge
such as $`c_0/m`$ is needed.

## Checking the cancellations

Run `python3 -IBS checks/feedback/totals.py` from the repository root.
This [separate check](../checks/feedback/totals.py) reconstructs
the silent costs and all nine entries of the table above in each
component's own coordinates. It adds the corrections on I and J
separately before exchanging the two doublets. It also checks the
original sites and the 16 representative tables.

For the sums use rational interpolation with $`\alpha,L`$ treated
as independent. On the donor, multiply by G to clear the common
denominator. The factor m in the H charge cancels its reciprocal.
The degrees are at most two in $`\alpha`$, one in L, four in z,
and two in each share u and v. Indeed $`G\ell=Y^2`$,
$`G\tau=KY`$, $`Gk=K^2`$ and $`GzY`$ has degree four in z.
There is one linear interpolation and one multiplication by a share.
The receiver totals are affine in s and at most quadratic in z.
Thus three values of $`\alpha`$, two of L, five of z, three per
share and two of s suffice, with unused variables omitted. The
[matrices and entropy tests](disjoint-rows.md#checking-the-numbers)
have their own verification.
