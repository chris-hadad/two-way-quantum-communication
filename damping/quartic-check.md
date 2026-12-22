# Checking the two quartic reports

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

The [experiments](quartic.md) use exact probabilities. The truncations
below apply only to their verification. From the repository root run

```sh
python3 -BS checks/quartic.py
```

The [checker](../checks/quartic.py) uses the standard library and
[these integer routines](../checks/bank_cycle.py). It runs both cases
sequentially, in one thread, and refuses optimized Python. The optional
`--controls` argument stops after the small comparisons, the full
likelihood checks and the frequency cutoff test. Only the default run
certifies the two gains.

## Two laws on the same histories

For a group enumerate the $`45`$ possible cut tuples and $`12^2`$
oriented crossings of each. A history has mass equal to its tuple
probability under $`B_s`$ divided by $`144`$. The program checks the
identity $`B_s(A)=B(A)(1+stV)`$ on all 100 unordered pair words for
each sign, including zero. This leads to two different counts.

* The row normalizer $`\lambda_s`$ uses the original masses.
* For scores, divide each mass by $`1+stV`$. This restores the same
  pair law $`B`$ before every reply while keeping the conditional cuts
  $`q_s`$ and the fair orientations. Call this law $`P_s`$ for one group.

Aggregate by $`(V,U,L_i,Z_i)`$, where $`L_i`$ is the number of survivors
on larger sides minus one, multiplied by $`\ln(3/2)`$. Use $`Z_i=Z_{0i}`$
for zero and $`Z_i=Z_{ci}`$ for either common sign, before scaling. The
program checks the common marginal of $`(V,U)`$, the vanishing mean of
$`L_i`$ for each $`V`$, and the symmetry taking
$`(V,U,L_i,Z_i,s)`$ to $`(-V,-U,L_i,-Z_i,-s)`$. Under the rare reference
the total mass at fractional nonzero $`Z_i`$ is exactly $`w`$.

## Normalizing the comparison

Write $`Z=\sum_i Z_i`$ and $`v_s=\alpha Z^2+\gamma Z`$, with
$`(\alpha,\gamma)=(A_0/z_0^2,0)`$ or $`(A_c/z_c^2,sD_c/z_c)`$.
Under $`B_s`$ the single-group $`Z_i`$ law is symmetric, supported on
$`[-1,1]`$ and has second moment below $`3/25`$. The two common
signs give the same reference law of $`Z_i`$. Let $`\mu_j=𝔼 Z_i^{2j}`$
and $`R_j=𝔼 Z^{2j}`$. For the one-group moment generating
function $`F`$, equating coefficients in $`F(F^m)'=mF'F^m`$ gives

```math
R_0=1,\qquad
R_j=\sum_{i=1}^j \mu_i
 \left[m\binom{2j-1}{2i-1}-\binom{2j-1}{2i}\right] R_{j-i}.
```

These are rational moments. For $`j\ge1`$,
$`\mu_j\le3/25\le(2j-1)!!/5^j`$, since the right side has its minimum
at 2 and 3. Hence $`F(x)`$ is bounded coefficientwise by $`e^{x^2/10}`$
and $`R_j\le(2j-1)!!(m/5)^j`$. The checker sums through $`j=48`$ the
terms

```math
R_j\sum_{i=0}^j
 \frac{\alpha^{j-i}\gamma^{2i}}{(j-i)!(2i)!}
```

of $`𝔼[e^{\alpha Z^2}\cosh(\gamma Z)]`$. The absolute
coefficients are bounded by those of $`e^{(|\alpha|+\gamma^2/2)Z^2}`$.
Using $`\binom{2j}{j}\le4^j`$ bounds the absolute tail by
$`\rho^{49}/(1-\rho)`$, where $`\rho=(2|\alpha|+\gamma^2)m/5<1/4`$.
Take logs of both endpoints, checking $`|\lambda_s|<1`$.

## Computing the joint quantities

At centered frequencies $`k,j`$ modulo $`M,J`$ respectively, set

```math
\begin{aligned}
 \omega&=\exp(2\pi\mathrm{i}(kV/M+jU/J)),\qquad
 \phi=𝔼_{P_s}\omega,\\
 F_s&=𝔼_{P_s}[\omega(L_i+\ln(1+stV)+\alpha Z_i^2+\gamma Z_i)],\\
 G_s&=𝔼_{P_s}[\omega Z_i].
\end{aligned}
```

The common characteristic function $`\phi`$ is real. Expanding the
square of the sum of marks gives the score transform

```math
C_s=m\phi^{m-1}F_s+m(m-1)\alpha\phi^{m-2}G_s^2-\lambda_s\phi^m.
```

The second term counts ordered distinct groups. Their phases multiply,
so this is an ordinary complex square. For an even report function $`b`$
write $`\widehat b_j=J^{-1}\sum_u b(u)\cos(2\pi ju/J)`$. Sum
$`\widehat b_j C_s`$ over $`j`$ using $`H`$ on rare and $`1-H`$ on common.
Then invert over $`k`$ with $`e^{-2\pi\mathrm{i}ky/M}/M`$. This gives
$`a_y c_{sy}`$. Inverting $`\phi^m`$ instead gives $`a_y k_y`$ with
$`H`$ and $`a_y d_y`$ with $`D_{\mathrm{Ber}}(H\Vert\beta)`$.
Using only $`j=0`$ with unit weight gives $`a_y`$.

Four further quantities give the timing controls. For each $`s=\pm1`$
compute the two transforms

```math
\begin{aligned}
 &m\phi^{m-1}\left(𝔼_{P_s}[\omega L_i]
                    -𝔼_{P_0}[\omega L_i]\right),\\
 &m\phi^{m-1}𝔼_{P_s}[\omega\ln(1+stV)].
\end{aligned}
```

Invert the first against $`1-H`$ for the mean box excess. Indeed at
fixed $`y`$ the unsigned law gives $`L`$ mean zero, so subtracting its
common part adds its rare part. Invert the second at $`j=0`$ for the
omission calculation. These are joint entries, still weighted by
$`a_y`$. Only after inversion mix the two signs with $`r_{sy}`$.
All actual averages use the density $`e^{g_y}/N`$ on $`|y|\le R`$.
The sign reflection above exchanges $`y`$ and $`-y`$, so the program
counts each positive retained residue twice and zero once.
All aliases of a retained residue are included.

## What the frequency cutoff costs

The mass at $`(V,U)=(0,0)`$ exceeds half, so $`0<\phi\le1`$. With
$`P_v=(1-w)4/9+w/4`$, the masses at $`(1,0)`$ and $`(1,1)`$ are
$`3P_v/8`$ and $`P_v/8`$, with matching negatives. Keep
$`|k|,|j|\le80`$. Let $`D`$ be the distance from $`k+2j`$ to the nearest multiple
of $`M`$.
Since $`2|j|\le|k|+D`$ we have
$`3k^2+D^2\ge3\max(k^2,j^2)`$. From
$`1-\cos(2\pi x)\ge8x^2`$ for $`|x|\le1/2`$, each omitted mode satisfies

```math
(m-2)(1-\phi)\ge
 \frac{8(m-2)P_v}{4M^2}(3k^2+D^2)>90.
```

Thus $`\phi^{m-2}\le e^{-90}`$. After removing this factor the score
has magnitude at most

```math
m+mt/(1-t)+|\gamma|m+|\alpha|m^2+1<4m .
```

The size difference costs at most $`2m`$ and the omission term at most
$`mt/(1-t)`$. Probability transform coefficients cost at most one.
The Bernoulli divergence multiplies only $`\phi^m`$ and is at most
$`\ln(1/\beta)<5`$. There are at most $`MJ`$ modes with inverse scale
$`1/M`$. Since $`e>27/10`$, the total omitted contribution to any
joint entry is bounded by $`4mJ(10/27)^{90}<10^{-25}`$. Add this
radius to **each of the ten entries before division**. The program
checks positive lower endpoints for $`a_y`$, $`a_y k_y`$ and
$`a_y(1-k_y)`$ on every retained residue.

## Arithmetic and controls

The [integer routines](bank-cycle.md#cyclic-calculation-and-arithmetic-checks)
use intervals with 176 fractional bits, flooring lower endpoints and
rounding upper endpoints up. Multiplication takes extrema over the four
endpoint products. Division encloses reciprocals of positive intervals.
Complex products use the real interval operations. The primitive root
starts from $`\cos(\pi/2)=0`$ with repeated half angles by integer square
root. From $`c=\cos(2\pi/M)`$ take the positive sine $`\sqrt{1-c^2}`$.
Products and quadrant rotations enclose every required phase.

After extracting powers of two, take logs by 60 terms of
$`2\mathop{\mathrm{atanh}}\nolimits (x)`$ for $`0\le x\le1/3`$, including
$`\ln2`$ at $`1/3`$. The remaining odd series is at most
$`18/(8\cdot121\cdot3^{121})`$. For exponentials with arguments
checked in $`[-16,16]`$, divide by 128, use degree 29 on
$`[-1/8,1/8]`$ with remainder at most $`2/(8^{30}30!)`$, then square
seven times. Each series remainder fits in one unit of the working
scale before further operations. The tests use integer endpoints and
exact fractions. Printed intervals round outward once more.

As a control take two groups, both moduli four and report probabilities
$`1/7,2/5,4/5`$ at distances $`0,1,2`$. Compare the normalizers through
$`j=8`$, with the same geometric tail, to direct exponentiation on every
pair of marks. For each of the four residues compare all ten untruncated
inversions against sums over products of the grouped histories. Both
interval widths must be below $`10^{-30}`$ and the intervals must overlap.
Reversing the quadratic cross term breaks agreement in all three score
columns. Dropping the rare split marks from the score alone breaks
agreement precisely in the rare column.

The full run gives these outward enclosures. The increment is
$`G/(n\ln2)`$ in ebits per flag. The last row encloses the **lower-bound
expression**, with the actual entropy bounded above separately by the
[box calculation](quartic.md#checks-on-the-same-input).

| Quantity | 700,000 flags | 2,800,000 flags |
| --- | ---: | ---: |
| $`\lambda_0`$ | [.0486478206096268, .0486478206096269] | [.0721816870739050, .0721816870739051] |
| $`\lambda_{\pm1}`$ | [−.0004389963278168, −.0004389963278167] | [−.0033581146993378, −.0033581146993377] |
| $`N`$ | [1.0000005787952951, 1.0000005787952952] | [1.0000516727913019, 1.0000516727913020] |
| $`D_{\mathrm{Ber}}(p_0\Vert\beta)`$ | [.0000000004137888, .0000000004137889] | [.0000000004492045, .0000000004492046] |
| $`10^{12}`$ times the increment | [1.1937454736293, 1.1937454736296] | [26.6238577992839, 26.6238577992843] |
