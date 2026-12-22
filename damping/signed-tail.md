# Four answers from 34 flags onward

[Research home](../README.md) · [Amplitude damping](README.md) · [Proving the four-answer bound](../contents.md#proving-the-four-answer-bound) · [Checks](../checks/README.md)

At 35 flags, take the trigonometric score from Appendix K of
[version 3.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf) and evaluate it at $`x=3/4`$.
The result is about .00049424. Replace every coefficient by
its absolute value and the result drops below −.003. Just
delete the negative coefficients and the result is below −.001.
We need a nonnegative score. How can we afford to take absolute
values later in the proof?

The answer involves the order of two averages. First we bound
the probabilities of the reports using positivity of the
**whole function**. That leaves fair choices of orientation.
Only after averaging those choices do we take the absolute
values of the individual coefficients. A large coefficient
can cost very little if its frequency nearly cancels across
the orientations.

With this freedom the [loss forecast](long-flags.md) gives a
strict loss against the leading rate of three rails for any
four answers at every length from 35 onward. At 34 we also
use sines and keep the same reciprocal probability in two
different estimates. The [choice after six pairs](suffix-prices.md)
reaches 33. The [four-answer overview](four-answers.md) puts
these lengths together with the short ones.

## The score before taking absolute values

Use the [ordered experiment](counted.md#what-each-lab-can-do)
at one public preparation. The n unordered pairs have any joint
law. Orient them independently and fairly to give the survivor X
and the loss E. Bob reports S by likelihoods $`b_s(X)`$ summing
to one on every word. Alice replies once from the pair word and
S, with any joint stochastic choice of separating cuts. Both cut
shapes are allowed. Complete unused inputs, use one positive square
root per actual outcome and keep the probability of every branch.

Write R for the reply. We measure the deficit in nats and
bound the sum of the report maxima,

```math
 \Delta=n\ln(5/2)-H(X\mid E,S,R),\qquad
 J=\sum_s\max_x b_s(x)\le4.0001 .
```

The maximum includes unused words. This permits any finite
alphabet satisfying the bound. Four answers give $`J\le4`$.
Our conclusion here is $`\Delta>.000781n`$ at every $`n\ge34`$.
A [leading tie](counted.md#two-normalizations) would require
$`\Delta/n\le\ln(5/2)-(5/6)\ln3 < .000781`$.

The loss E is a conditioning variable in the analysis. Neither
laboratory gets a copy. For each s draw Alice's reply before
weighting by Bob's likelihood. At a reply of positive mass call
the conditional pair law Q. Predict the survivor from the loss one
site at a time using the marginal on the opposite side given the
preceding pairs. Write T for the product of these predictions. The
[two normalizations](long-flags.md#what-we-pay-for-on-a-list-of-pairs)
give, under the actual law,

```math
 Z=-\ln T-n\ln(5/2),\qquad
 \mathrm{𝔼}e^Z\le1,\qquad \Delta\ge-\mathrm{𝔼}Z .
```

Use real coefficients in a finite sum and require the following
inequalities for every real x, with $`\lambda>0`$.

```math
 L(x)=\sum_j\big[a_j\cos(k_jx/2)+b_j\sin(k_jx/2)\big]\ge0 ,
```

```math
 -x+\lambda(e^x-1)+e^{x/2}L(x)\ge c .
```

Here $`b_j`$ denotes a sine coefficient. We have
$`\Delta\ge c-\mathrm{𝔼}[e^{Z/2}L(Z)]`$. The reward in brackets
is nonnegative at every history. Replacing each report likelihood
by its maximum thus gives an upper bound on its expectation.
Now we can average over the fair orientations under Q, separately
for every s and reply.

At one realized pair sort the reciprocals of its two endpoint
probabilities given the preceding pairs as $`v\ge w\ge1`$. Put

```math
 t=e^z=\sqrt{v/w},\quad M=\frac{\sqrt v+\sqrt w}{\sqrt{10}},
 \quad H_k(z)^2=1-\frac{2t}{(1+t)^2}(1-\cos(kz)).
```

Averaging $`e^{(1+\mathrm i k)Z/2}`$ over that orientation gives
a factor of modulus $`M H_k(z)`$. For example, if $`kz=\pi`$
the two contributions point in opposite directions and
$`H_k(z)=(t-1)/(t+1)`$. For $`kz=2\pi`$ they add and the
angular factor is one. Conditional on the whole pair word,
each frequency runs through the entire product. A bound on
the mean reward is therefore

```math
 \sum_j h_j\prod_i M_i H_{k_j}(z_i),\qquad
 h_j\ge\sqrt{a_j^2+b_j^2}.
```

This is where we can forget the signs. The likelihood has
already been removed.

## From 35 flags to the infinite tail

The [six signed rows](../checks/signed_tail.py) use $`k_j=j`$
and zero sine coefficients. Take $`h_j=|a_j|`$ in the product
bound. The rows check the scalar inequalities
by Bernstein subdivision in $`\cos(x/2)`$ for positivity, then
by a second derivative bound on $`[-3,3]`$ after multiplying
the second comparison by $`e^{-x/2}`$. Outside that interval
the linear and exponential terms suffice. In evaluating a
lower bound on a negative coefficient times a cosine, use the
**upper** bound on the cosine. The opening example uses the
first row, with the cosine arguments $`3j/8`$.

For an index $`d\ge1`$ take the price

```math
 W_d=\frac12+\frac{v+dw}{6+4d},\qquad
 P_d(z,w)=\frac{W_d}{M}
   =\frac{1+u_dw}{2(1+t)\sqrt{w/10}},\qquad
 u_d=\frac{t^2+d}{3+2d}.
```

Each $`W_d`$ has conditional mean at most one. Before sorting,
the mean reciprocal on a side counts its supported names.
Putting the larger side first gives mean numerator at most
$`\max(3+2d,4+d)=3+2d`$. Sorting can only decrease it.
Consequently the product of any number of successive copies
of one price has mean at most one, even for dependent pairs.

On the last $`n-m`$ positions use $`H_k\le1`$ and eliminate M
backwards at cost $`\rho=(\sqrt3+\sqrt2)/\sqrt{10}<.99494`$
per site by concavity of the square root. On the first m
positions minimize $`P_1`$ and $`P_6`$ separately over
$`w\ge1`$, at $`w=\max(1,1/u_d)`$. Call the two minima
$`P_d^*(z)`$. For every list of m contrasts the row verifies

```math
 \sum_j h_j\prod_i H_j(z_i)
 \le F\prod_i P_1^*(z_i)+G\prod_i P_6^*(z_i).
```

Multiply by the m factors M and use the price expectations.
The reply probabilities sum to one for each s. The report
maxima sum to J. Thus

```math
             \Delta\ge c-J(F+G)(.99494)^{n-m}.
```

For example, throughout 52–81 we use $`m=52`$,
$`c=.157790`$ and $`F+G=.017600+.009400=.027`$.
At the far endpoint the excess over the required deficit is

```math
 .157790-4.0001(.027)(.99494)^{29}-81(.000781)
       >.001301409 .
```

The [length check](../checks/answer_lengths.py) takes both
coefficients directly from each row and checks every integer
from 35 to 299. From 300 the zero frequency gives
$`\mathrm{𝔼}e^{Z/2}\le J\rho^n`$. Jensen gives
$`\Delta\ge-2\ln(J\rho^n)`$. It suffices that
$`4.0001(.99494/(1-.000781/2))^{300}<1`$ since the base is
below one and $`1-.000781/2<e^{-.000781/2}`$.

## At 34 both prices see the same pair

The [34-flag check](../checks/shared_scale.py) takes $`k_j=2j`$
through $`j=36`$. Use its integer arrays A and B divided by
$`10^9`$ for the cosine and sine coefficients. On each active
index take $`10^9 h_j=1+\lfloor\sqrt{A_j^2+B_j^2}\rfloor`$.
To see why the sines help, omit them at $`x=-7/32`$. With
$`\lambda=.957049319`$ the scalar left side including the
linear and exponential terms falls below .110847, short of
$`c=.112690`$. For the full score substitute $`y=\tan(x/2)`$.
Multiplication by $`(1+y^2)^{36}`$ turns the jth harmonic
into the real and imaginary parts of
$`(1+\mathrm i y)^{2j}(1+y^2)^{36-j}`$. Bernstein tests on
both signs of y include the infinite endpoint.

Keep $`P_1(z,w)`$ and $`P_8(z,w)`$ at the same w at each
position. Even at $`z=0`$ the separate minima would use
$`w=5/2`$ and $`w=19/9`$. For a more stringent test, take 32
copies of $`(z,w)=(5/256,111/50)`$ and two of $`(333/256,1)`$.
Use $`F=.013537`$ and $`G=.007979`$. The angular sum exceeds
.0735. Keeping the scales but using second index 6 pays below
.0704. Using index 8 but minimizing separately pays below
.0723. Both changes fail on this one list.

These numerical examples can be checked directly using `exp`
and `trig` in the same file, with arguments in units of
$`2^{-80}`$. For a lower bound on the angular sum use the
lower cosine at $`2jz`$, the lower t in the decreasing prefactor,
and $`\lfloor\sqrt{A_j^2+B_j^2}\rfloor/10^9`$ for each modulus.
For an upper price use the upper t in the numerator and the
lower in the denominator. The separately minimized version
can use the minimizer of this upper function. The example
tests proposed inequalities on lists. Realizing the list as
a physical preparation is a separate question.

For the successful comparison we bound the angular sum by
$`F\prod_i P_1(z_i,w_i)+G\prod_i P_8(z_i,w_i)`$. At any
$`0<r<1`$ the weighted arithmetic-geometric mean inequality
gives a lower bound on this sum of price products,

```math
 (F/r)^r(G/(1-r))^{1-r}
   \prod_i\min_{w\ge1} P_1(z_i,w)^r P_8(z_i,w)^{1-r}.
```

Use the same r throughout the list. The sign of the logarithmic
derivative in w is the sign of

```math
       u_1u_8w^2+(2r-1)(u_1-u_8)w-1 .
```

Take the positive root or one, whichever is larger. Thus we
can eliminate the scale while preserving the fact that there
is only one w at a site.

## Why the finite checks cover every list

Both calculations partition $`[0,2]`$ in z and use one more
interval for the increasing prices beyond two, with angular
bounds one there. On a finite interval interpolate geometrically
between endpoints. For width l set $`b=l^2/8`$. The second
derivative of each log price is at most one, so multiplying
both endpoint prices by $`1-b`$ gives a lower interpolation.
For the angular factor a positive lower bound D on its square
gives $`(\ln H_k)''\ge-(1+k^2)/(4D)-1/4`$. Inflate the two
endpoint upper bounds by $`1/(1-q)`$ when
$`q=b((1+k^2)/(4D)+1/4)<1`$. One may instead use a common
cap from the cosine extrema. Choose one method for **both**
ends of that interval for each frequency.

Each entry can now be replaced by two weighted endpoints at
its original scale. Divide by the first price product and hold
fixed the weighted sum of log price ratios. The right side is
constant. Each term on the left is a nonnegative multiple of
an exponential of an affine function of the weights, so the sum
is convex. Including total weight gives two equalities. Thus a
maximizing vertex uses at most two entries. Their multiplicities
can be **real**.

The cosine rows use the [harmonic comparison](long-flags.md#just-two-contrasts-with-no-fit)
between multiplicities. At 34 use the common-scale lower bound
above, trying multiples of $`1/64`$ for r including the two
limiting cases. A single r that pays at both ends of a segment
pays throughout by Hölder's inequality and geometric interpolation.
Otherwise bisect the segment by directed square roots, or refine
the contrast intervals. The final cover at 34 has 309 endpoints
and 47,586 distinct unordered pairs. It gives

```math
       \Delta\ge .112690-.021516J
              \ge .0266238484 > 34(.000781) .
```

## Shortening without adding flags

A zero contrast gives $`H_k(0)=1`$ for every k. Inserting such
entries leaves the angular product unchanged. The two price
products gain different factors. For k entries with a common
reciprocal w use

```math
 p_d(w)=\frac{1+w(1+d)/(3+2d)}{2\sqrt{.4w}},
 \qquad C_n=F p_1(w)^k+G p_d(w)^k .
```

At 26 insert eight entries with $`w=2.28`$ in the length-34
comparison with $`d=8`$. For 27 through 32 use the
[33-flag comparison](suffix-prices.md) with $`d=7`$ and its
own F and G. Insert $`k=33-n`$ entries **at the beginning**
of the six-entry prefix. Take w successively equal to 2.28,
2.29, 2.30, 2.31, 2.31 and 2.32. These scales are all in the
band where the correction to the second price vanishes.

At 27 the choice for the last 27 sites uses a fixed prefix.
At 32 it uses the first five actual pairs. Restore M only
on the actual positions when taking expectations. This gives
$`\Delta\ge c-J C_n`$. For example $`C_{32}\le.022529924365`$,
so $`J\le3.889`$ still gives a margin above .00001389 nats
over $`32(.000781)`$.

For 26 through 32 the sufficient bounds on J are respectively
3.138, 3.295, 3.417, 3.539, 3.658, 3.775 and 3.889. The earlier
comparisons suffice for $`J\le3.023`$ at 7 through 25. The [projection argument](competing-answers.md) strengthens the
bounds on J at 29, 31 and 32. The [short-length
proofs](reversals.md) complete the four-answer comparison at
seven through twelve and allow J at most four at eight, ten
and twelve.

See Appendix K of [version 3.0](https://github.com/chris-hadad/two-way-quantum-communication/blob/734e1951a11ec65861400a1bfca82bfb5b523a2b/paper/one-bit.pdf) for all
coefficients and enclosure details. Run from the repository root
with assertions enabled. The first two checks use $`J=4`$. The
last applies the earlier $`4.0001`$ test and checks the
bounds for the shortened comparisons. It takes the 33-flag
comparison as given. Run the
[suffix checks](suffix-prices.md) to verify that comparison.

```sh
python3 -BS checks/signed_tail.py
python3 -BS checks/shared_scale.py
python3 -BS checks/answer_lengths.py
```
