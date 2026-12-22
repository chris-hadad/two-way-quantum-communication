# A uniform loss on two fixed lines

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

For either of the following values of $`\tau`$, allow any prior on the
1,000 pair words and any correlated Alice reply supported on products
of separating cuts. Bob's likelihood is
$`(1+s(\tau U+\xi Z))/2`$, with the same $`U,Z`$ as in
[the physical reconstruction](marked-gain.md). Work in nats per
triple. The result is

```math
\boxed{\begin{gathered}
 Y \le Y_*(\tau)+3\cdot10^{-46}-0.1755029\,\xi^2
              \\
 (|\xi|\le 10^{-3}).
 \end{gathered}}
```

Here $`Y_*(\tau)`$ is the yield of an explicit feasible rule at $`\xi=0`$.
The bound includes the endpoints. It implies a weaker quadratic bound with
allowance $`10^{-30}`$ and coefficient $`0.175-118|\xi|`$.

The reference points are given below. Let $`L_0=\frac32\ln 6`$. In each
row $`10^{42}(Y_*-L_0)`$ lies strictly between the two integers.

| $`10^{29}\tau`$ | Lower | Upper |
| ---: | ---: | ---: |
| 4547581670012854131191578 | 33139285534683017012272160357 | 33139285534683017012272160359 |
| 4547580510346296454907596 | 33139285534698352659525079315 | 33139285534698352659525079317 |

Consequently, any maximizer on either line within this interval has
$`|\xi|< 4.14\cdot10^{-23}`$. At either corresponding fitted nonzero
$`\xi`$ the loss to its feasible reference exceeds $`1.0114\cdot10^{-23}`$
nats even with arbitrary prior and separating reply redesign. This
coexists with the strict value of distinguishing all five names for
the particular fixed replies studied earlier. The tiny positive
allowance leaves exact optimality at zero open. Other score directions,
other marked coefficients and other kinds of replies remain open.

## Inputs and reproducibility

The [integer program](../checks/weak_lines.py) includes the
coefficient block for both feasible reference tables and
trial prices. Search iterations construct explicit polynomials.
Their convergence is immaterial. The final test bounds the
physical entropy using those polynomials.

## Lower comparison

Use the main and auxiliary cuts defined in
[the physical reconstruction](marked-gain.md). For each crossing
word add UNIT to the supplied integer offset in the appropriate column.
The main key is the number of marked large endpoints and $`sV`$. The
auxiliary key is the sorted triple of codes
$`\sigma_i(2f(j_i)-f(\ell_i))`$.
On the 34 cubed main cut at sign $`+`$ let $`m`$ be the sum of raw weights
times $`V`$. Define $`z`$ likewise on the 04 cubed auxiliary cut at sign
$`-`$. Use $`R_M,R_A`$ for the two raw sums. Multiply main raw weights by
$`4z`$, auxiliary raw weights by $`m`$ and divide both by
$`108(zR_M+mR_A)`$.

The program enumerates all 27 main and 108 auxiliary cuts at each sign
and verifies the raw sums and signed moments, strict positivity on the
support and equality of both summed priors on all 1,000 words. The
public preparation, the diagonal square roots and the pure-state
continuation from the physical reconstruction apply directly. For the
entropy it sums all physical orientations and checks total mass one
and every positive Schmidt probability above $`1/32`$. The reported
reference subtracts $`L_0`$ inside the sum. No subtraction of nearly
equal floating-point yields is involved.

For clarity, in the two-mark rule replace the raw
weights on the main and auxiliary cuts of the
[five-name construction](marked-gain.md) by the
integer tables MAIN and AUX of [the program](../checks/weak_lines.py).
Each entry is an offset to add to $`10^{22}`$. On the main
table use the count of marked large endpoints and $`sV`$.
On the auxiliary table sort the three codes
$`\sigma_i(2f(j_i)-f(\ell_i))`$. Each table has two columns
for the two specified strengths. Use the corresponding
column throughout. Set the extra bias $`\xi`$ to zero
on both lower witnesses. The second gives
$`4.7809882899512673464\ldots\cdot10^{-14}`$ bits per
triple above omission, the largest verified finite
gain among these two weak products. The [noisy bit](bank-bit.md) on a larger bank earns more per flag. The upper comparison
below covers the other choices of $`\xi`$, allowing
redesign of the shared prior and all replies.

## Upper comparison by cross entropy

Write $`M_s(a,r)`$ for any legal joint mass of the pair word and Alice
reply before multiplication by Bob's likelihood. Thus
$`\sum_r M_s(a,r)=\pi(a)`$ at both signs. For a fixed cut $`r`$ and sign $`s`$
let

```math
\begin{gathered}
 b_x=1+s(\tau U(x)+\xi Z(x)),\\
 \Omega(a)=\sum_i(n(j_i)+n(\ell_i))\prod_{k\ne i}(f(j_k)+f(\ell_k)).
 \end{gathered}
```

For each crossing word $`a`$ choose a strictly positive test weight
$`y_a(\xi)`$. At loss $`e`$ predict the survivor $`x`$ by probabilities
proportional to $`y_{x\cup e}b_x`$. Let $`J_e`$ be the number of survivors
crossing that loss and let $`C_e`$ be the arithmetic mean of $`y_{x\cup e}b_x`$
in this box. The prediction has full support even if the actual rule
omits many words. By the cross entropy inequality,

```math
\begin{gathered}
 Y-L_0\le\frac12\sum_{s,a,r}M_s(a,r)G_{sar},\\
 G_{sar}=\frac18\sum_{x\text{ orients }a} b_x
 \\
 \left[\ln J_e-L_0+\ln C_e-\ln y_a-\ln b_x\right].
 \end{gathered}
```

The loss word is the complement of the orientation in the pair word.
This expression applies even if the reply is refined into additional
labels. Discarded words can be assigned separating cuts for an upper
comparison. Giving the parties the loss registers as classical labels
after these reports gives the pure-state ceiling proved in the physical
reconstruction.

We may subtract $`s(pV+q\xi\Omega)`$ from every $`G_{sar}`$. These terms
cancel for **every** common prior, word by word. For a
supplied DUAL row $`(d_0,d_1,d_2)`$ set

```math
\begin{gathered}
 p=d_1/10^{42}-(15/16)\tau\ln(3/2)+h/10^{60},\\
 q=d_2/10^{42}-(15/16)\ln(3/2).
 \end{gathered}
```

The two $`h`$ values in table order are 1212842229866286918844 and
866034786342529919949. The linear subtraction converts the numerical
guides to the centering used in $`G`$. We chose the small extra shift by
estimating the difference between the main and auxiliary bounds at
zero divided by their difference in mean $`sV`$. The proof checks the
resulting prices directly. The first guide $`d_0`$ is used to report the
reference interval. The final inequality compares to the computed
feasible entropy itself.

If any coordinate has side sizes one and four, use a uniform predictor.
The average of $`\ln J_e-L_0`$ over orientations loses at least
$`\ln(3/2)/2>0.2`$. Its absolute value is at most five and
$`|b_x-1|< 0.0031`$. Since $`|V|\le1`$, $`|\Omega|\le9`$,
$`|p|< 10^{-4}`$ and $`|q|< 1`$, even the priced upper value is below
$`-0.17`$. This settles these cuts. For the remaining cuts each small
side has two sites. The formula for $`\ln J_e-L_0`$ simplifies to
$`(k-3/2)\ln(3/2)`$ for $`k`$ survivors on the large sides.

## Finding positive test weights

Index each of the 216 words by three local pairs $`(j,\ell)`$ in
a two-by-three rectangle. A box at fixed orientation specifies the
opposite endpoint on every axis. Averaging over such boxes and then
over orientations gives an operator $`B`$ on the words. On a single
rectangle let $`P_j,P_\ell`$ be the projections onto functions of the
indicated endpoint and $`J`$ the projection onto constants. Then
$`B=((P_j+P_\ell)/2)^{\otimes3}`$. With $`Q=P_j+P_\ell-2J`$, the local
operator is $`J+Q/2`$.

The derivative of the vector $`G`$ with respect to the 216 test weights
at $`b=y=1`$ is $`B-I`$. On centered functions the inverse of $`I-B`$ is
the identity plus, for each choice of $`k>0`$ axes carrying $`Q`$ and
the others $`J`$, that product projection divided by $`2^k-1`$. These
coefficients follow from the eigenvalue $`2^{-k}`$. The search uses
this inverse on the centered price residual to update the constant
term of $`y`$. It then solves for successive coefficients of $`\xi`$ by
the same correction, using the derivative at the fitted constant
term. The test weights can be rescaled together without changing a
prediction. This explains why a centered residual suffices.

## Checking the full interval

The final test takes a polynomial $`y`$ of degree $`m=2,3`$ or $`4`$. For
each of $`y_a,C_e,b_x`$, divide the polynomial by its positive constant
term to obtain $`1+\sum_{j=1}^{m+1}p_j u^j`$ with $`u=\xi`$ and missing
coefficients zero. The checker bounds $`|p_j|`$ by $`P_j`$ separately for
each of the three families. With $`\delta=10^{-3}`$ it verifies
$`v=\sum P_j\delta^j< 1`$. This proves positivity of the weights and
normalizers throughout the interval.

For the log of this normalized polynomial compute coefficients

```math
\ell_j=p_j-\frac1j\sum_{k=1}^{j-1}k\ell_k p_{j-k},\qquad 1\le j\le m.
```

Define $`Q_j`$ by replacing $`p,\ell`$ on the right with $`P,Q`$ and the
minus sign with plus. Then $`|\ell_j|\le Q_j`$. For the omitted log
tail a valid coefficient of $`|u|^{m+1}`$ is

```math
E=\frac{(m+1)P_{m+1}+
 \sum_{k=1}^m kQ_k\sum_{i=m+1-k}^{m+1}P_i\delta^{k+i-1-m}}
 {(m+1)(1-v)}.
```

Indeed differentiate the difference from the truncated log, clear
the denominator by multiplying by the normalized polynomial, and
use the recurrence to cancel all powers below $`m`$. The numerator
remaining is bounded by $`|u|^m`$ times the numerator above. Divide
by at least $`1-v`$ and integrate. On multiplying by $`b_x`$, the
remainder coefficient for that family becomes at most
$`1.003 E+3 Q_m`$. Indeed $`U,Z`$ have disjoint supports since
$`U`$ requires all three names marked and $`Z`$ requires exactly
two. Thus the likelihood multiplier on the entire interval
is at most $`1+\max(\tau,3\delta)=1.003`$. The negative sign
at $`(4,0,0)`$ attains this value when $`\xi=.001`$. The program
checks the disjoint supports and both endpoints in every
orientation. Add these bounds over the three logs to obtain $`R`$.

Let $`a_j`$ denote the resulting coefficients of the priced $`G`$ for
each word. Use an upper bound $`A`$ on $`a_0-(Y_*-L_0)`$, an upper
bound $`B`$ on $`|a_1|`$ and the upper bound

```math
C=\max a_2+\sum_{j=3}^m\max |a_j|\delta^{j-2}+R\delta^{m-1}.
```

All maxima run over the 216 words at that sign and cut. Include the
arithmetic allowances below. The price-adjusted excess over the
reference is at most $`A+B|u|+Cu^2`$. The checker verifies

```math
\begin{gathered}
 D=-C-0.1755029>0,\\
 A+B^2/(4D)< 3\cdot10^{-46}
 \end{gathered}
```

by exact rational inequalities. Completing the square proves the
claim for each word and hence for arbitrary mixtures.

## Arithmetic and coverage

One integer unit is $`10^{-60}`$. For $`\ln(3/2)`$ use 50 odd terms of
twice the inverse hyperbolic tangent at $`1/5`$. For log ratios close to
one the argument has magnitude at most $`10^{-3}`$ by integer test,
and ten odd terms suffice. Each geometric tail is below one unit.
Rounding down each term costs less than one unit. Thus the log errors
are below 51 and 11 units respectively. The direct feasible reference
has error below 100 units since it is a normalized mean.

The normalized polynomial coefficients are floored to one unit and
their absolute bounds rounded up by a unit. The checker verifies
$`P_j< 100`$ and computed log coefficients of magnitude below 100.
If all previous coefficient errors are at most $`e`$ units, the
recurrence gives error at most $`2+(j-1)(100e+100)`$ units at order
$`j`$, starting at two for the first coefficient. This follows by
expanding each product error with one exact and one computed factor.
For degree at most four the bound is under $`2\cdot10^7`$ units.
Three logs, multiplication by the affine likelihood, orientation
averaging and prices cost less than $`10^{12}`$ units in total per
coefficient. The checker allows $`10^{-48}`$ for each coefficient
and separately for the reference. All remainder and final scalar
bounds are exact fractions, with explicit rational type checks.

Only axis permutation is used to reduce cuts. The score, price and
orientation sum are invariant under permuting all coordinates together.
The ten two-site cuts therefore give 220 unordered triples, each
checked at both signs for each $`\tau`$. The program builds the
polynomials and verifies the test again on these signs and cuts.
For each line 426 cases passed at degree two, 12 at degree three
and two at degree four. The smallest $`D`$ occurs at the 34 cubed cut.
In table order the two lower bounds for $`D`$ were
$`17511\cdot10^{-12}`$ and $`17513\cdot10^{-12}`$. The upper bounds for
the maximum of $`A+B^2/(4D)`$ were $`23622\cdot10^{-50}`$ and
$`16713\cdot10^{-50}`$. These numbers are from the exact rational run.
