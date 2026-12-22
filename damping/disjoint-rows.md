# Testing the charges against every row

[Damping](README.md) · [Checks](../checks/README.md#feedback) · [The disjoint inputs](disjoint-inputs.md) · [The charge tables](disjoint-charges.md)
· [Numerical certificate](#checking-the-numbers)

Fix one representative table and use the [seven words](disjoint-inputs.md#the-shared-word).
The proof has two steps. Identify which terms of each word's
charge to use in a row. Then test a matrix of size at most four
against the entropy of that row. The matrix tests allow arbitrary
masses, so they work even when some of the words or likelihoods
are absent.

## A test independent of the masses

At one reply let $`u_j`$ be the mass of candidate j before its
likelihood $`b_j`$, including the reply probability. Write
$`y_j=\sqrt{u_j b_j}`$. Use a term $`H_{jk} b_k`$ from the charge
for word j together with the reverse term for word k. The
arithmetic-geometric mean inequality gives

```math
 u_j H_{jk}b_k+u_k H_{kj}b_j
 \ge 2\sqrt{H_{jk}H_{kj}}\,y_j y_k .
```

Thus we use the diagonal coefficients directly and the geometric
means as off-diagonals. Call a symmetric matrix B sufficient if
for all nonnegative y

```math
 y^\top B y\ge
 \sum_{j:y_j>0}y_j^2\ln(\|y\|^2/y_j^2).
```

We may lower entries or subtract a positive semidefinite form
before testing this bound. A principal submatrix of a sufficient matrix
works by setting the omitted coordinates to zero.

At each reply use a term of a word's charge at most once, across
all four orientations. At different replies it comes with each
reply's own probability. We can test vertices of a linear
interpolation of **charges** before taking geometric means, since
the original bound on the entropy is linear in the charges.
All the coefficients used below are nonnegative. The symbol r
now denotes the constant .700 in the charges.

## The mixed reply 01

Use the I charge on H. This is needed only for a balanced
allocation or for the donor. Primes denote the other crossing
in its own coordinates, where V is Q. Let $`U_d(A),U_g(A)`$
be the [two coefficients](disjoint-charges.md#the-first-part)
of P, with $`A=mv`$, and put $`\bar A=mu`$. On V we need
$`U'_d(\bar A'),U'_g(\bar A')`$ because P and Q exchange
under transposition. Suppress these arguments in this section.
Write $`\widehat E,\widehat H_h,\widehat H_f`$ for the current
I coefficients, including the [interpolation adjustment](disjoint-charges.md#interpolation).

Here is the complete assignment for the three rows. Each entry
is multiplied by the candidate's own mass before the likelihood.

| Row | H | P | V |
| --- | --- | --- | --- |
| He Ph | $`\widehat E e+\widehat H_h h`$ | $`X_P e+B_P h`$ | |
| Hd Pg Vf | $`(\alpha-\tau/2)d+(k/2)g+\widehat H_f f`$ | $`U_d d+U_g g+w f`$ | $`U'_d d+U'_g f+w'g`$ |
| Ha Vc | $`\beta c`$ | | $`X'_Q a+B'_Q c`$ |

For example, on Hd Pg Vf the matrix has diagonal and three
edges, in order 12, 13, 23,

```math
 \begin{aligned}
  &\alpha-\tau/2,\quad U_g,\quad U'_g,\\
  &\sqrt{k U_d/2},\quad
    \sqrt{\widehat H_f U'_d},\quad\sqrt{w w'} .
 \end{aligned}
```

[The program](../checks/feedback/disjoint.py) tests He Ph and
Ha Vc at the relevant vertices. In the donor case the receiver
has $`B'_Q\ge T-x-w'`$ and $`X'_Q=x`$. For Hd Pg Vf use the
following reductions.

* With balanced allocations $`\widehat H_f=H_f`$ throughout,
  since $`X/2=.26483`$. With this common coefficient test
  all four endpoint choices of $`A,\bar A'`$ in $`[0,1]`$.
* With an imbalance the donor has
  $`\widehat H_f=\tau/2+.005`$ at all three vertices, and
  $`\bar A'=0`$. Test $`A=0,1`$, which cover $`0\le A\le m`$.

With no correction on P the first two candidates alone give

```math
 Z(\tau)=
 \begin{pmatrix}\alpha-\tau/2&\tau/\sqrt2\\
                 \tau/\sqrt2&L-\tau\end{pmatrix}
```

since $`k\ell=\tau^2`$. The program tests this matrix at
$`\tau_{\max}=K^2/(K-\lambda)`$. Decreasing the argument adds
a nonnegative multiple of $`(y_1/\sqrt2-y_2)^2`$, so this also
covers the receiver's $`Z(Y)`$.

Exchanging colors and transposing covers the alternative charge
at H for the same mixed reply. This allows the averaging of
[the two bounds](disjoint-charges.md#allocating-the-replies-at-h).

## Replies 02 and 22

At 02 use the following terms, again keeping the three rows
separate.

| Row | Q | V | R |
| --- | --- | --- | --- |
| Qf Ri | $`B_Q f`$ | | $`B_R i`$ |
| Qd Ve Rg | $`(\alpha+A\sigma)d+X_Q e`$ | $`U'_d(\bar A')d+w'g`$ | $`(L-2A\epsilon)g+r e`$ |
| Qa Vb | $`U_d(\bar A)b`$ | $`X'_Q a+(\alpha+A'\sigma')b`$ | |

For Qf Ri, $`B_Q\ge\alpha`$ and $`B_R\ge L`$. These cover the
log costs of the forecast $`(2/3,1/3)`$. For Qd Ve Rg test the
matrix with diagonal and edges

```math
 \begin{aligned}
 &\alpha+A\sigma,\quad 0,\quad L-2A\epsilon,\\
 &\sqrt{X_Q U'_d(\bar A')},\quad 0,\quad \sqrt{r w'}.
 \end{aligned}
```

For balanced allocations lower $`X_Q U'_d`$ to $`Xk`$ and use
$`w'=.27142`$. For an imbalance lower the product to
$`x(K-\lambda)`$ and use $`w'\ge.274`$. Indeed the correction
to $`\ell`$ in $`U_d`$ is nonnegative, and in the imbalanced case
$`\ell\ge Y\ge K-\lambda`$ on both sides. When the donor has
$`X_Q=K-m/8< x`$ the program checks
$`(K-m/8)Y\ge x(K-\lambda)`$ directly. This covers the vertices
and hence their interpolations. With these lower edges
test the diagonal corrections at $`A=0,1`$ for each parameter
set. The receiver needs only zero correction. The Qa Vb matrix
is the first two coordinates of this test in reverse order with
the crossings exchanged.

At 22 the only ambiguous row is Ra We. Use $`r e`$ on R and
$`r a`$ on W, giving edge r with zero diagonals. This works
since $`r>\ln2`$ and binary entropy satisfies

```math
        H_2(p)\le 2\ln2\sqrt{p(1-p)}
```

in nats. Indeed, as a function of $`q=2\sqrt{p(1-p)}`$ its
second derivative is $`(\mathop{\mathrm{atanh}}\nolimits v-v)/v^3\ge0`$
where $`v=\sqrt{1-q^2}`$. Use the chord between 0 and 1.

## The four candidates at 00

Four of the rows at 00 have already been tested. Hd Pg uses
the first two coordinates of Hd Pg Vf, or $`Z(Y)`$ on the
receiver. Qd Rg uses the first and last coordinates of Qd Ve Rg.
Transpose these two assignments for Hb Qc and Pb Rc.
This spends just the first part of each charge.

Use the whole second part on He Ph Qf Ri, taking the M charge
for H. Put $`g_P=\sqrt{a_h X_P}`$ and $`g_Q=\sqrt{a_f X_Q}`$.
The matrix is

```math
       \begin{pmatrix}
       a_e & g_P & g_Q & r/2\\
       g_P & B_P & w &0\\
       g_Q & w & B_Q &0\\
       r/2 &0&0&B_R
       \end{pmatrix}.
```

The balanced matrices and the donor at vertex 1 are tested
directly. Transposition covers vertex 2. At vertex 0 on the
donor and on the receiver the middle two candidates are
symmetric. We reduce these two tests to size three.

Write $`\xi`$ for the first amplitude and $`\rho`$ for the norm
of the middle two. Keep both and the last amplitude fixed.
For $`\rho>0`$ put $`q=2y_2y_3/\rho^2`$. The entropy internal
to the middle pair costs at most $`\rho^2 q\ln2`$ by the binary
bound. Their sum is $`\rho\sqrt{1+q}`$, at least
$`\rho[1+(\sqrt2-1)q]`$. Thus the quadratic form minus entropy
is bounded below by the chord between one active middle and two equal
middles. The zero case follows by continuity.

For $`j=1,2`$ the respective matrices after merging are

```math
 \begin{pmatrix}
 c_0/m & \nu\sqrt{j/2} & r/2\\
 \nu\sqrt{j/2} & B_P+w\mathbf{1}_{j=2}-\ln j & 0\\
 r/2 & 0 & D
 \end{pmatrix},
 \qquad
 \nu=\begin{cases}
 \sqrt{x(x-\delta z^2)}&\text{donor},\\
 x&\text{receiver}.
 \end{cases}
```

For $`j=1`$ use interval tests on the donor. For the receiver
apply $`\xi^2/m+m\rho^2\ge2\xi\rho`$ to replace the first two
diagonals by $`0,T-K-w`$ and their edge by $`x/\sqrt2+c_0`$.

### Two equal middles

For $`j=2`$ both forms dominate

```math
 B_*=\begin{pmatrix}
 0&K&r/2\\ K&T-K-\ln2&0\\ r/2&0&D
 \end{pmatrix}.
```

For the receiver this is the same arithmetic-geometric mean
inequality. On the donor write $`\nu=x-\gamma z^2`$ where

```math
   \gamma=\frac{\delta}{1+\sqrt{1-\delta z^2/x}}\le.082 .
```

The difference of the forms is

```math
 (c_0/m)(\xi-m\rho)^2+
 z^2\big[(\lambda z+\delta m)\rho^2-2\gamma\xi\rho\big].
```

Complete the square in $`\xi`$ and use
$`2\gamma-\delta=\gamma^2 z^2/x`$. The coefficient left on
$`z^2\rho^2`$ is $`\lambda z-\gamma^2 z^2m(1/x+1/c_0)`$,
nonnegative by $`\lambda>.082^2(1/x+1/c_0)`$.

Use $`B_*`$ only on the cone $`\xi\ge\rho/10`$. At the boundary
merge these two coordinates with fixed squared proportions
$`p=1/101,1-p`$. Subtract their internal entropy from the
combined diagonal. The resulting binary test has edge
$`\sqrt p\,r/2`$, last diagonal D and first diagonal

```math
       (1-p)(T-K-\ln2)+2K\sqrt{p(1-p)}-H_2(p).
```

Use the support test below for the rest of the cone.

For $`\xi\le\rho/10`$ return to the actual three-way matrix.
Its middle diagonal exceeds .255 by the donor interval test or
the receiver formula. Predict the first two coordinates combined
against the last with probabilities $`31/40,9/40`$. The log
costs are below .255 and D respectively. Splitting the first two
adds at most $`\xi^2[1+\ln(1+(\rho/\xi)^2)]`$ by
$`\ln(1+t)\le t`$. Along with the .255 cost on the first
coordinate this is paid by $`2\nu\xi\rho`$. Indeed for
$`q=\xi/\rho`$ in $`(0,1/10]`$,

```math
 q[1.255+\ln(1+q^{-2})]\le (1.255+\ln101)/10<2(x-.082).
```

The left side is increasing by differentiation. Zero amplitudes
follow by continuity.

## Checking the numbers

From this repository's root run the [standalone program](../checks/feedback/disjoint.py)
with CPython 3.12 or later and assertions enabled.

```sh
python3 -IBS checks/feedback/disjoint.py
```

The program needs only the standard library. It reconstructs the
nine reply lists, tests the fixed and balanced matrices, then
covers $`0\le z\le1`$ in 108 dyadic intervals. The endpoint
$`m=0`$ itself is handled by [continuity of the yield](disjoint-charges.md#zero-allocations-and-endpoints).
The positive tangent margins exceed .000026. This is a margin
in the computation. The original entropy inequality can be tight.

### Testing each support

Use the [convex minimum argument](row-certificate.md#reducing-to-a-convex-set)
with a tangent to f itself. For a candidate matrix B put

```math
 \begin{aligned}
 f(y)&=y^\top B y+\sum_i y_i^2(\ln y_i^2-1),\\
 J(y)&=B+\mathop{\mathrm{diag}}\nolimits(2+\ln y_i^2),\\
 g(y)&=(J(y)-2I)y .
 \end{aligned}
```

Extend f continuously at zero. Minimizing along each ray shows
that B is sufficient exactly when $`\min f\ge-1`$. A minimum
exists by growth at infinity. Restrict a putative violating
minimum to its positive support. A singleton cannot violate.
In the cone test we already checked the boundary and omit
the impossible support with just the middle and last coordinates.

On every remaining relative interior the gradient is $`2g`$
and the Hessian $`2J`$. Stationarity forces $`y_i\le1`$, since
B is entrywise nonnegative. Also $`J(y)`$ must be positive
semidefinite. These conditions on the coordinates and J define
a convex region by concavity of the logarithms. The function f
is convex there. At a positive anchor a with coordinates at most
one, check $`J(a)\succ0`$ and use the tangent bound

```math
 1+f(a)-2\sum_i\max\{g_i(a)a_i,\ g_i(a)(a_i-1)\}>0 .
```

The anchor need only belong to this convex region, even when
the candidate minimum must also lie in the cone.

For equality cases use normalized squared coordinates in the
following proportions.

| Matrix | Proportions |
| --- | --- |
| $`Z(\tau)`$, including $`Z(0)`$ | 2, 1 |
| Balanced four-way row at vertex 0 | 4, 2, 2, 1 |
| $`B_*`$ on the cone | 4, 4, 1 |

Direct multiplication gives $`(Ba)_i/a_i=-\ln a_i^2`$.
For example on $`B_*`$ the ratios are $`K+r/4,\ T-\ln2,\ D+r`$,
equal to $`2\alpha,2\alpha,2L`$. Thus $`g(a)=0`$ and $`f(a)=-1`$
exactly. Positive definiteness of J suffices here. The program
reports six checks with exact anchors, counting the binary
tests in their different matrices.

For each four-way test the first and last coordinates alone
dominate the corresponding pair in $`B_*`$, where a zero middle
always satisfies the cone restriction. The other analytic omission
is the uncorrected pair $`Z(\tau)`$ in the donor triple, covered
by $`Z(\tau_{\max})`$.

### Bounding the interval matrices

On each interval use endpoint bounds for $`m,Y,G`$, then bound
$`k,\ell,\tau`$ by dividing positive lower numerators by upper
denominators and conversely. Use the smaller entries in a lower
matrix. For the donor's second part the useful identities are

```math
 \begin{aligned}
 B(F)+w &= T-x-c_0z+(\lambda z+\delta m)z^2,\\
 B(H_h)+w &= T-.610-(K-.610)z+\lambda z^3,\\
 B(H_f)+w &= T-\ell-.010m .
 \end{aligned}
```

The last uses $`zY+m\tau=\ell`$. Cap the first diagonal in
the donor's main charge at one half when using a lower bound.
For the uncorrected Hd Pg pair within Hd Pg Vf replace the
**entire** two-by-two block by $`Z(\tau^+)`$ with an upper
bound on $`\tau`$ no larger than $`\tau_{\max}`$. This subtracts
a positive semidefinite form and preserves exact equality on
that pair. Lowering the off-diagonal alone could lose equality.

When the tests do not certify an interval the program bisects
it, failing if it would have to go below width $`1/8192`$.
Only successful leaves establish coverage.

### Arithmetic

Floating point Newton steps only propose rational anchors.
All acceptance tests use integers and fractions. For logarithms,
reduce the argument to $`[1,2]`$ by at most 24 powers of two.
Use 40 odd terms of twice the inverse hyperbolic tangent at
$`(x-1)/(x+1)\le1/3`$. At scale $`10^{28}`$ flooring each
term loses less than 40 units in total and the tail less than
one by geometric comparison. This gives error below $`10^{-24}`$
after reduction. Square roots use integer square roots at the
same scale.

For clarity, the following loose bounds suffice for the propagated
error. In units of $`10^{-24}`$ the errors of $`K,T,D,G,Y,c_0`$
are at most two. The denominators G exceed .5 and the numerators
for $`k,\ell,\tau`$ are products of two terms below one, so each
quotient has error below 100 units. In the lower matrices the
only small denominator in $`c_0/m`$ is the **upper endpoint**
of m, at least $`1/8192`$. This contributes at most 16,384 units
and occurs only on a diagonal. All radicands in the program are
above .009. Their errors are below 10,000 units by the displayed
products and sums, so square roots amplify these errors by
at most six, plus one unit for rounding. The resulting entry
errors in J are below $`10^{-18}`$.

In dimension at most four this changes the smallest eigenvalue
by at most $`4\cdot10^{-18}`$ and the tangent expression by at
most $`48\cdot10^{-18}`$ for rational anchors in $`[.01,1]`$.
The program subtracts $`10^{-10}I`$ before testing J by exact
Schur complements and deducts $`10^{-10}`$ from strict tangent
bounds. For exact anchors the logarithms in J use the specified
squared fractions directly.

This finishes the row bounds. [Add the charges](disjoint-charges.md#adding-the-charges)
and [restore the physical names](disjoint-inputs.md#sixteen-representative-tables)
to obtain the claimed inequality for every likelihood and reply.
