# One preparation for the whole first report

[Research home](../README.md) · [Amplitude damping](README.md) · [Report size and matching marginals](../contents.md#report-size-and-matching-marginals) · [Checks](../checks/README.md#how-many-answers)

We first solve the local problem for a **specified** weak first
measurement. This is the step that lets us [optimize over all
such measurements](simplex.md) afterward. One input has to work
for every answer, even an answer that is almost never heard.

Use the [ordered five-site experiment](counted.md).
All entropies on this page are in nats. Let u be the uniform
distribution on all $`5^n`$ survivor words. At a finite first report
with likelihoods $`b_i`$, set

```math
p_i=𝔼_u b_i,\qquad b_i=p_i(1+t g_i).
```

Drop only identically zero columns. Thus the p's sum to one, every
g has uniform mean zero and $`\sum_i p_i g_i(x)=0`$ at every x.
These weights need not be the observed outcome probabilities.
Use the RMS norm for u. Assume $`\Vert g_i-g_j\Vert_u\le1`$ for every
pair of answers. Then $`d_i=\Vert g_i\Vert_u\le1`$, and

```math
V=\sum_i p_i d_i^2=\tfrac12 \sum_{ij}p_i p_j\Vert g_i-g_j\Vert_u^2
 \le(1-\sum_i p_i^2)/2 .
```

The smallest possible t in this description is the diameter of
the normalized likelihoods. A zero diameter means independent
public randomness. Splitting an answer into copies in fixed
proportions changes neither diameter nor V at fixed t.

**The fixed-report formula.** Let $`F(b)`$ be the best yield
$`H(X\mid E,i,R)`$ over all joint pair preparations and replies,
with these first likelihoods required. Put
$`B=\tfrac12 \ln6,\ C_n=8\cdot7^n`$. If $`0 < t C_n\le1/200`$, then

```math
\left|F(b)-nB-t^2\max_c\sum_i p_i Q_c(g_i)\right|
 \le 100 C_n^3 t^3 V . \quad\text{(1)}
```

Here c ranges over the $`10^n`$ balanced cut tuples, and the
quadratic form is given below. **One c serves the whole sum.**
The actual replies in the achieving protocol may change with i.
They must do so for a positive gain over silence, since early
cuts cannot beat the silent optimum.
Taking the maximum separately in each summand could overstate
the answer. There is no minimum $`p_i`$, and the directions,
weights and alphabet may all change with t. The radius is
deliberately conservative and depends on length.

We use [the earlier local forecast](response.md) and
[its signed construction](latin.md). The new step is
to price the differences from one weighted quadratic form and
compensate all columns with one positive preparation. The finite
error retains the factor V even for rare answers.

## One forecast

Writing the pair preparation as $`\pi`$, a triple of public
preparation, answer i and reply r has oriented masses

```math
2^{-n}\pi(A)b_i(X)q_i(r\mid A).
```

These are squared amplitudes conditional on the preparation.
Keep the same $`q_i`$ on all reversals at A. At each positive
loss row a probability forecast on the opposite box gives an
upper bound on entropy by cross entropy. Hence a price at A,r
for column i is the **fair** orientation mean of $`1+t g_i(X)`$
times the negative log forecast. Average it with
$`p_i\pi(A)q_i(r\mid A)`$. A forecast that matches the row law
gives equality. Null rows cost zero. The public side and loss
readouts preserve the corresponding Schmidt probabilities, including
when a reply groups several hidden summands under one square root.

First fix a balanced c, suppress i and denote the uniform crossing
pair law by $`\mu_c`$, extended by fair orientation. The endpoints
on the two sides are independent uniform choices. Given E the
survivor is uniform on the opposite box of size M. Use bars for
this conditional mean and o for the orientation mean at fixed A.
On pair functions $`P k=o(\bar k)`$. It has eigenvalues
$`1,1/2,0`$ at one site on constants, centered functions of one
endpoint and centered interactions respectively. This follows
by retaining a uniformly chosen endpoint and resampling the other.
The n-site operator is their tensor product. In particular
$`\Vert (I-P)^{-1}\Vert_2\le2`$ on functions centered at this cut.

Put $`a=\ln(3/2),\ b=\ln(8/9)`$. Define the price on **all** A

```math
L_g(A)=nb\,o(g)+\frac a2\sum_{j=1}^n\sum_{z=0}^4
                  o_{-j}(g(X_{-j},z)).
```

Here z fills coordinate j, and the other coordinates retain
their order. On sides of size 2 or 3, $`\ln d=b+a d`$.
Averaging the size times a uniform survivor on either side
therefore gives
$`𝔼_{\mu_c}g\ln M=𝔼_{\mu_c}L_g`$.
Solve with centered k

```math
(I-P)k=o[g(\ln M-1)+\bar g]-L_g,\qquad h=g+k .
```

Predict in each row proportionally to
$`(1+tg)(1+tk+t^2 j)`$, where j is a centered pair function.
Define

```math
\begin{aligned}
 D(A)&=o\left[g(\bar h-h)+\overline{g k}
        -\bar h^2/2+(g^2+k^2)/2\right],\\
 Q_c(g)&=𝔼_{\mu_c}D
 =\tfrac12 \left(\langle k,(I-P)k\rangle_{\mu_c}
                  -𝔼_{\mu_c}\mathop{\mathrm{Var}}\nolimits (g\mid E)\right).
 \end{aligned} \quad\text{(2)}
```

Expansion of the log of the row mean minus the cell log gives
the price

```math
nB+t L_g(A)+t^2[D(A)-(I-P)j(A)]+\text{remainder}. \quad\text{(3)}
```

To see (3), subtract the log of the cell density from the log
of its row mean and add the log of M. The linear coefficient
after weighting by the first likelihood is
$`o[g(\ln M-1)+\bar g]-(I-P)k=L_g`$.
The constant uses $`o(\ln M)=nB`$ for every A. In (2) the mixed
terms cancel by conditioning on E.

## What the form measures

In the survivor law for this c, split each site orthogonally
into constants, the sign that is +1 on the large side and −1 on the small one, and the two spaces of
within-side contrasts. Each contrast is supported on its side
and sums to zero there. In a tensor of m contrasts with constants
elsewhere let D now denote the sum of the m side sizes. The
orientation mean evaluates each contrast on its endpoint and
divides by two. Its squared norm falls by $`2^{-m}`$.
For $`m\ge1`$ the right side defining k is $`(aD-1)o(g)`$. The terms for
constant sites cancel against the price, while each contrast
site contributes its size in the log. P on this endpoint tensor
has eigenvalue $`2^{-m}`$. A side sign anywhere kills the right
side, since its orientation average is zero and its size
moment is already in the price. With only sides, $`\bar g=g`$.
With any contrast, $`\bar g=0`$. The endpoint images of the
surviving tensor spaces are mutually orthogonal.

Thus the eigenvalues for **twice** (2) in the survivor law are

| Component | Eigenvalue |
| --- | ---: |
| Only side information, including a constant | 0 |
| At least one side sign and one contrast | −1 |
| m contrasts and no side sign | $`(aD-1)^2/(2^m-1)-1`$ |

For the last row $`2m\le D\le3m`$. Only three contrasts all
on the large sides give a positive eigenvalue,
$`\Gamma=(9a-1)^2/7-1`$. Check the endpoints through four and
also $`m=3,D=8`$. Starting at four, the squared numerator at
$`D=3m`$ grows by a factor below two. All absolute eigenvalues
are at most one. In particular $`\Vert k\Vert_2\le2\Vert g\Vert_2`$, since
the first quadratic term inside the parentheses of (2) is at
most twice $`\Vert g\Vert_2^2`$ and $`I-P`$ has gap $`1/2`$.
Here both norms use the cut law, one on A and the other on X.

## One price across answers

Let T send a function of the pair word to its means under the
balanced crossing laws. At one site the matrix is $`1/6`$ for
a crossing and zero otherwise. Its inverse has entry 1 if the
pair intersects the small side and −2 otherwise. Indeed among
the six pairs crossing a given cut, the number disjoint from
another small side is two unless those small sides agree,
when it is zero. Tensor the inverse. Its absolute row sums
are $`13^n`$.

Set $`\widehat Q(c)=\sum_i p_i Q_c(g_i)`$ and

```math
Z_i=T^{-1}\big(Q_{\cdot}(g_i)-\widehat Q\big).
```

The functions $`Z_i`$ sum to zero with weights $`p_i`$ at
**each A**, just like $`L_{g_i}`$. In (3) choose

```math
j=(I-P)^{-1}\big(D-Z_i-\widehat Q(c)\big).
```

The argument is centered by construction. The quadratic price
is now $`Z_i(A)+\widehat Q(c)`$. Replace the last term by its
maximum over c. If the reply contains a singleton use the
uniform box forecast. Its constant term is at most $`nB-a/2`$,
which pays for all differences at small t as checked below.
Summing over every reply at A and using one common $`\pi`$
then cancels **both** prices. This proves the upper direction
of (1), including singular priors.

## A common preparation that reaches the price

Fix a maximizing c and take its first adjustment $`k_i`$
for each column. Express the signed pair mass as

```math
\mu_c k_i=\sum_r v_{ir}\mu_r,\qquad
        v_i=T^{-\mathrm T}(\mu_c k_i).
```

Use balanced r and column-vector conventions. Thus
$`\sum_r v_{ir}=0`$. Choose numbers $`a_r\ge\max(0,\max_i v_{ir})`$
and set $`A_0=\sum_r a_r`$. At answer i allocate the following
pre-likelihood mass to each pair and reply,

```math
w_i(A,r)=
 \frac{\mathbf{1}_{\{r=c\}}\mu_c(A)(1+t k_i(A))
            +t(a_r-v_{ir})\mu_r(A)}{1+t A_0}. \quad\text{(4)}
```

It is nonnegative on the stated interval. Its sum in r is
$`\pi(A)=(\mu_c(A)+t\sum_r a_r\mu_r(A))/(1+tA_0)`$, independent
of i. Prepare this actual distribution and use
$`q_i(r\mid A)=w_i(A,r)/\pi(A)`$. On a hole use any separating
choice. At omission the mixture itself attains $`nB`$.

For a lower bound on (4), count any coincident contributions
to a reply separately in the entropy calculation. Conditioning
on an additional index only decreases entropy. No laboratory
needs to read that index. The main row forecast with $`j=0`$
now matches the row law. Integrating (3) and subtracting the
constant and linear prices gives $`t^2 Q_c(g_i)`$ through
second order. Each auxiliary uniform crossing law has no
remaining first-order cost. The total auxiliary mass before
division is $`tA_0`$ for every i. This proves the lower
direction with the errors below. In fact the same input can
be used for every list attaining its maximum at c, by taking
the common upper envelope for $`a_r`$ in the next paragraph.

## Explicit uniform error

Put $`H=5^{n/2},\ U=(5/4)^n,\ K=2(15/2)^{n/2}`$ and
$`W=C_n`$. The pointwise survivor density relative to u is
at most U. The $`6^n`$ crossing words are equiprobable.
Consequently

```math
|g_i|\le H d_i,\quad |k_i|\le K d_i,\quad
 |D|\le8 K^2d_i^2,\quad |Q_c(g_i)|\le U d_i^2/2 .
```

One may choose $`a_r=K\sum_A\mu_c(A)|(T^{-1})_{Ar}|`$,
so $`A_0=K13^n,\ A_0U\le W^3`$. Write
$`r_i=(d_i^2+V)^{1/2}`$, which is below $`5/4`$.
Then $`|Z_i|\le13^n U r_i^2/2`$ and

```math
\Vert j\Vert_\infty\le2\sqrt{6^n}(8K^2+13^n U)r_i^2
 \le W^2 r_i^2 .
```

For the last inequality divide by $`64\cdot49^n`$ and check
the two decreasing terms at one. Also $`K,nH\le W`$.

Use $`\epsilon=t W r_i\le.01`$. The cell density is $`1+z`$
with $`z=t h+t^2(g k+j)+t^3 g j`$. Its three parts are bounded
by $`2\epsilon,2\epsilon^2,\epsilon^3`$. The same holds for the
row mean. All factors are positive. For either log the error
after the first two powers of t is below $`9\epsilon^3`$
for positive $`\epsilon`$. Indeed $`|z|\le2.021\epsilon`$.
Retain the last term of z as error, replace $`z^2`$ by
$`t^2h^2`$ at cost at most $`4.021(2.01)\epsilon^3`$ before
halving, and use $`|z|^3/(3(1-|z|))`$ for the log tail.
The row version uses the square of the row mean of h.
The second-order polynomial coefficient of either log times
$`t^2`$ is bounded by $`4\epsilon^2`$. Thus after subtraction
and multiplication by $`1+tg`$ the error in (3) is at most
$`30\epsilon^3`$, also at zero. On a singleton tuple the
absolute first-order difference is at most
$`t(\ln4+2)nH d_i`$, since $`|L_g|\le2nH d_i`$. The quadratic
difference from zero is at most $`t^2 W^2r_i^2`$. Together
these are below $`a/2`$. Finally $`\sum p_i r_i^3\le(5/2)V`$.

For the lower bound take $`r_i=d_i`$ in the main term with
$`j=0`$. The additional cubic cost from averaging D against
$`1+t k_i`$ is at most $`8 W^3 t^3d_i^3`$. Each auxiliary
distribution loses at most $`t^2 U d_i^2`$ after the price
subtractions. Its remaining loss is the difference of the cell
and row averages of $`x\ln x`$ at $`1+tg`$ and its row mean,
bounded by the second derivative $`1/(1-tH)`$ times half the
second moment of $`tg`$. Division in (4) can lower the main
quadratic term by at most $`t^3 A_0 U d_i^2/2`$.
Averaging gives (1).
