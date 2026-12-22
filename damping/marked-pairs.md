# When even rare marked pairs make the weak report lose

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

Consider three flags in [the ordered experiment](marked-gain.md). Fix the
prepared law, possibly correlated. Let Bob's sign likelihood be

```math
\begin{gathered}
 b_s(x)=\frac12(1+s t\sum_j w_j U_j(x)),\\
 0< t\le 10^{-4},\quad \sum_j w_j=1,\quad w_j\ge0 .
 \end{gathered}
```

Each $`U_j`$ is a product over the three axes of relabelings of
$`(1,-1,0,0,0)`$. The distinguished product $`U_0`$ has weight
$`1-\lambda`$ with $`0\le\lambda\le 1.51\cdot10^{-6}`$. Number its
marked pair 01 on each axis in the announced coordinates. Put $`r`$
equal to the number of 01 edges in Alice's word. Use nats,
$`h=\ln(6)/2`$, and set

```math
\begin{gathered}
 A=.0000485,\\
 B=(A,-.01170,-.02200,-.02911),\\
 C_j=A-B_j .
 \end{gathered}
```

**Every** reply, including all singleton cuts and randomized joint
choices, satisfies

```math
Y-3h\ \le\ t^2\left[A-(1-\lambda)𝔼 C_r
                          +\frac{4\lambda}{1-t^2}\right].       \quad\text{(1)}
```

Only the measured triple and this range of first reports are
restricted. For example the bound is negative whenever any one
of the following holds.

* $`\Pr(r>0)\ge .0047`$.
* $`𝔼 r/3\ge .0019`$, since $`C_j\ge .0097j`$.
* The edges are independent with 01 probabilities at least .0016.
  The price is increasing in the count, so the binomial law at
  .0016 suffices.

For the two five-name [witnesses](marked-gain.md) use $`t=\tau+9\xi`$
and $`\lambda=9\xi/t`$. The two binary controls have $`t=T`$ and
$`\lambda=0`$. At the independent $`d=.01`$ law, all four lose
**over $`6.1\cdot10^{-13}`$ nats per triple** relative to $`3h`$.
Even with arbitrary correlations at those one-axis marginals the
shortfall exceeds $`4.8\cdot10^{-13}`$.

For the independent balanced segment the comparison to omission
is attained without a report. On one axis choose a cut with zero,
one or two marks on its small side with respective probabilities
$`.6-3d,6d,.4-3d`$, uniform within the chosen type, and mix its
uniform crossing laws. The 01 edge has mass $`d`$. Each site lies
on the small side with probability $`.4`$ and therefore has uniform
survivor marginal. Symmetry gives the individual mixed and remaining
edge masses $`(.4-d)/3`$ and $`(.2+d)/3`$. This realizes the given
law with a legal reply by conditioning on the actual edge.
Products give $`3h`$. For correlated inputs $`3h`$ is an absolute
comparison and need not be achievable on that input.

## A price on every occupied word

First take just $`U=U_0`$, with $`z=st`$, $`g=U(x)`$, and
$`\alpha=\ln(3/2)`$, $`\beta=\ln(8/9)`$. For a fixed cut provide
positive predictions $`q_e(x)`$ in each survivor box opposite a
loss $`e`$. For each word average over its eight orientations.
The price to bound is

```math
𝔼_{x\mid a}\big[(1+zg)\ln(1/q_e(x))-3h-3\beta z g\big].
                                                               \quad\text{(2)}
```

If this is at most $`B_r z^2`$, multiply by the prior times the
reply probabilities and average signs. Cross entropy bounds the
actual score. The last term cancels, since each sign uses the
same prior and each column sums to one. This gives
$`Y-3h\le t^2(A-𝔼 C_r)`$ for the single product. A
singleton cut on any axis allows uniform box predictions with
price at most $`-\alpha/2+6|z|`$, since the product of side sizes
on that axis is four and $`\ln(4^3)+3|\beta|< 6`$.

On a balanced cut let $`D`$ be the sum of the three survivor side
sizes, $`W_e`$ their product. Choose predictions proportional to
$`(1+zg)y_a(z)`$ on each box, with $`y_a`$ a cubic starting at one.
Write $`R_e`$ for the mean of these weights over the $`W_e`$ entries.
Since $`\ln W_e=3\beta+\alpha D`$ and its mean at each word is $`3h`$,
(2) is

```math
\begin{gathered}
 \alpha z𝔼_{x\mid a}gD+
 \\
 𝔼_{x\mid a}(1+zg)
  [\ln R_e-\ln y_a-\ln(1+zg)].
 \end{gathered} \quad\text{(3)}
```

Use the optimal prediction construction of the [binary comparison](binary.md)
with a different price. The following specifies all the finite
calculations. The bound concerns the actual sign, even if the
chosen predictors would fail to define reply probabilities.

### Constructing the cubics

Let $`F`$ average word values over the survivor box given a loss,
$`D_0`$ average loss values over orientations given the word, and
$`P=D_0 F`$. At order $`k=1,2,3`$, first take $`[z^k]y=0`$. Form the
coefficient vector $`v`$ of (3) by averaging the actual orientations,
computing $`R`$ as specified. For any unit-constant polynomial $`p`$,
compute $`\ell_k=[z^k]\ln p`$ by

```math
\ell_k=p_k-\frac1k\sum_{i=1}^{k-1} i\ell_i p_{k-i}.
```

Adding the coefficient $`u`$ to $`y`$ changes $`v`$ by $`(P-I)u`$.
Let $`\bar v`$ be its mean and take

```math
u=\left(I+\frac{22P+8P^2+64P^3}{21}\right)(v-\bar v).
```

On one axis $`P`$ is the average of resampling the large endpoint
and resampling the small endpoint. It has eigenvalues $`1,1/2,0`$.
The three-axis tensor therefore has nonconstant eigenvalues among
$`1/2,1/4,1/8,0`$, on which the displayed polynomial equals
$`1/(1-x)`$. The checker also verifies $`v+(P-I)u=\bar v`$ on
every word after each step. The resulting first-order coefficient
is zero.

### Error and coverage

The [exact checker](../checks/weak_prices.py) treats both endpoints
$`.40546510,.40546511`$ for $`\alpha`$. The genuine expression (3)
with its logarithms evaluated on the physical masses is affine in
the side-size charge when the last bracket is replaced by the
negative within-box divergence. This last replacement is exact
after summing actual word masses using the true conditional
predictions. Equivalently, for each fixed protocol use the
orientation term at either endpoint plus the **same** negative
divergence. Upper-bound that sum by the predictors at that
endpoint. Interpolate those upper bounds, allowing the two sets
of predictors to differ. No interpolation of outcome probabilities
is needed.

For $`p=y,R,1+zg`$, all coefficients of $`p`$ and the first three
log coefficients have magnitude at most one. Thus $`p>.999`$ in
the range. If $`q`$ is the cubic log approximation, $`p'-pq'`$ has
no term below degree three. Its remaining absolute coefficient
sum is at most $`4+2+6+12=24`$, by counting products of each term
of $`q'`$ with the polynomial of degree at most four. Dividing
by $`p`$ and integrating bounds the log error by $`7|z|^4`$.
After multiplying by $`1+zg`$ and dropping degree four the total
error in (3) is below $`25|z|^4`$.

There are ten balanced shapes up to permuting the axes and the
neutral sites and exchanging the marks. A mark exchange reversing
the product is covered by the two signs of $`z`$. The script counts
all 1,000 balanced tuples and checks 216 words and all orientations
per representative per endpoint. If $`j`$ axes split the marks,
the resulting upper coefficient after the error allowance is
below $`B_j`$. An occupied 01 edge forces a split, so $`j\ge r`$
and $`B_j\le B_r`$.

## How much hiding the component can buy

Introduce a classical random variable $`J`$ only in the law of
squared weights. Conditional on $`J=j`$ use sign product $`U_j`$ at
strength $`t`$, with $`J`$ drawn independently before all histories.
Use Alice's original reply, which sees $`s`$ and the word. Marginalizing
$`J`$ gives the law of the specified single filter. The chain rule
adds $`I(X;J\mid E,s,R)`$ to the conditional score with the label.
Here $`R`$ is the reply. The single-product estimate conditional on
$`J`$ gives $`A-𝔼 C_r`$ on the distinguished component and
at most $`A`$ on every other one, in units of $`t^2`$ above baseline.

Given $`X,s`$ the loss and reply carry no further information on $`J`$.
Thus

```math
\begin{gathered}
 I(X;J\mid E,s,R)\\
 \le I(X,E,R;J\mid s)=I(X;J\mid s)
 \\
 \le I(s;J\mid X).
 \end{gathered}
```

The last inequality uses independence before the sign.
Bound the latter by predicting the sign from $`X`$ with the
distinguished component's probabilities. For two binary laws
with signed biases $`v,w`$, the relative entropy is at most
$`(v-w)^2/(1-w^2)`$ by $`\ln u\le u-1`$. Only weight $`\lambda`$
can contribute and $`|v-w|\le2t`$. This proves (1). It does not
identify a physical erasure of a label after a finer measurement.

For a product of first reports on disjoint triples the estimates
add even for a correlated prior and joint replies. Conditional
on a triple's word and sign, its orientation law is unchanged by
the other words and signs. Thus the marginal local reply is a
legal kernel. The entropy of the full survivor string conditional
on all data is at most the sum of entropies conditional on the
local data. This argument makes no claim about reports on
overlapping triples or an arbitrary joint report.

## A stronger component if the label is read

For disclosure in the [other calculation](marked-gain.md) we also need
a single product at **exactly** $`t=10^{-4}`$, on an unrestricted
prior. The sign-specific deduction $`6st^2 V(a)`$ in (2) still
cancels between signs, where $`V=8𝔼_{x\mid a}g`$. With
this deduction, the price on every word is **below**
$`-1.8\cdot10^{-13}`$ nats. For a singleton cut increase the
previous upper bound by at most $`6t^2`$.

For balanced cuts use the cubic construction again, doing each
sign separately. Deduct $`6sV`$ at degree two and use the rational
$`.405465108108164`$ for $`\alpha`$ only to propose predictions.
Round the resulting $`y_a(st)`$ to the nearest multiple of
$`10^{-24}`$. On a cell form the positive integer
$`m_{x,e}=10^{24}y_a(st)(10000+sg)`$ and sum within each loss row
to get $`m_e`$. Re-evaluate the price by using
$`\ln m_e-\ln m_{x,e}`$ in (2), including the extra deduction.
The integer logarithms from [the score checker](../checks/marked_gain.py)
are accurate within $`10^6`$ units at scale $`10^{62}`$. The
$`10^7`$-unit allowance covers two such logs of mean total
weight below 1.001, the $`1.5\ln 6`$ baseline and the
$`3\beta stV/8`$ term. No rounding in the proposal enters
this proof. An early proposal using the lower endpoint for
$`\alpha`$ failed the finite price check. Increasing precision
in the proposal restored the stated margin.
