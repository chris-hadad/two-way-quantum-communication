# Checking a large bank without enumerating its words

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

Run **python3 -BS checks/bank_steps.py** from the repository root with assertions
enabled. This calculation checks the $`\ln N`$ contribution,
enough for a gain above $`2.442\cdot10^{-11}`$ ebits per flag.
The stronger [one-bit bound](bank-bit.md) of $`2.44228\cdot10^{-11}`$
also uses the positive binary divergence. The
[other calculation](bank-cycle.md)
works on the two cyclic groups directly and verifies both
terms to the required precision. These are two
finite calculations sharing the same proposed protocol.
Neither relies on the Gaussian search that suggested it.

## Local variables

Use m, t, w, H, y, s and Z as in the experiment. At one
group, enumerate all 45 pairs of cuts, the 36 pair words
on each and four orientations. The reference probabilities
are the cut weights in $`B_s`$ divided by 144. For the
averages conditioning on the residue y use those weights
**divided again** by $`1+stV`$. This restores the same
physical law on pair words for every reply rule.

Let $`d=520/1177`$, $`q=129/1177`$. The joint law of $`V,U`$
under this common pair law has mass $`d/8`$ at each
$`(1,1),(-1,-1)`$, $`3d/8`$ at each $`(1,0),(-1,0)`$,
and less than $`1/500`$ at each $`(0,1),(0,-1)`$. Remaining
mass is at $`(0,0)`$. For the row normalizers under the
**original** $`B_s`$, each $`Z_i`$ is centered with
$`P(Z_i=\pm1)=q/2`$ per sign. The program verifies these
facts, full support of the unmodified pair references,
the likelihood ratios for every pair word, the symmetry of
the two sign prices, and the 65-knot table including the
zero override. Reversing the marks on one axis per group
reflects y and the sum of U and reverses the common sign.
It preserves the side-size score and flips each $`Z_i`$.

## Normalizing the comparison on rows

Let $`R_j`$ denote the moment of order $`2j`$ of $`\sum_i Z_i`$
under any reference $`B_s^m`$. The generating function is
$`[1+q(\cosh z-1)]^m`$. Logarithmic differentiation gives

```math
R_0=1,\qquad jR_j=q\sum_{i=1}^j
    ((m+1)i-j)\binom{2j}{2i}R_{j-i}.
```

The program sums through $`j=48`$ the even coefficients of
$`\exp(bz^2)\cosh(cz)`$ times $`R_j/468^{2j}`$, for
$`v_s(Z)=bZ^2+cZ`$. By comparing coefficients
$`1+q(\cosh z-1)\le\exp(z^2/6)`$ since
$`q\le(2j-1)!!/3^j`$ for $`j\ge1`$. Absolute coefficients
of the first series are bounded by those of
$`\exp((|b|+c^2/2)z^2)`$. Thus the tail costs at most
$`\rho^{49}/(1-\rho)`$, with
$`\rho=(2|b|+c^2)m/(3\cdot468^2)<.4`$.
The rational moment bounds give a log interval narrower
than $`10^{-18}`$ in each case. The implementation subtracts
the upper endpoint. In bounding the error below, first
regard the subtracted constants as those exact upper
endpoints. The actual normalized prices can then increase
each conditional score by at most $`10^{-18}`$, with the
appropriate branch weight.

## Only one Fourier sum

Use frequencies $`\nu=2\pi k/8192`$. Define a Laurent
polynomial with coefficients in the V direction,

```math
F(z)=𝔼 z^V e^{i\nu U}
     =a e^{-i\psi}/z+b+a e^{i\psi}z.
```

The coefficients depend on k. Here a and b are real
and positive, $`2a+b\le1`$. Write $`F_D`$ for inserting
a one-group variable D in this expectation using
the correct conditional cut kernel. To evaluate the
cell statistic $`L+\ell_s+M_s`$ put

```math
D=(\#\text{large}-1)\ln(3/2)+\ln(1+stV)
    + cZ_i/468+b_s^* Z_i^2/468^2,
```

where $`b_s^*`$ is the quadratic row coefficient.
With $`\lambda_s`$ the row log normalizer, the generating
function for the weighted sum is exactly

```math
F^{m-2}\left[m F_D F+
   m(m-1)b_s^* F_{Z_i}^2/468^2-\lambda_s F^2\right].
```

The square involves two different ordered groups, with
the same Fourier phase. Replacing it by an absolute
square changes the test. For a plain mass use $`F^m`$.
Multiply by the real Fourier coefficient of H, $`1-H`$
or $`D_{\mathrm{Ber}}(H\Vert p_*)`$, as applicable. The functions
are even. Keep the real part and count positive frequencies
twice, with k zero counted once. This evaluates each
weighted y mass **before dividing by the probability of y**.

Retain $`|k|\le48`$. The coefficient norm of F is at most

```math
1-d\big(1-|.75+.25 e^{i\nu}|\big)
 \le 1-.08(1-\cos\nu),
```

by the displayed probabilities and $`1-\sqrt{1-x}\ge x/2`$.
For any other centered frequency, $`1-\cos\nu`$ is at least
its value at $`2\pi\cdot49/8192`$. Using $`\pi>3.14`$ and
$`1-\cos x\ge x^2/2-x^4/24`$ there, the coefficient norm
of $`F^{m-2}`$ is below $`e^{-110}`$. The additional factors
including any Fourier weight have norm less than $`10^8`$.
Indeed the log-side term costs less than $`.41m`$, the log
ratio less than $`m/1169`$, the linear and quadratic row
terms at most $`.00513m/468+.06432(m/468)^2`$, the log
normalizer less than one and the Bernoulli cost less
than four. The omitted total is below $`10^{-33}`$.

For these modes extract the coefficient of the actual
integer sum y. The other integers representing this same
residue have magnitude at least $`16384-5400`$. At tilt
$`.01`$ their total probability is at most

```math
2\exp[-.01(16384-5400)+md(\cosh(.01)-1)]< 2 e^{-65}.
```

Use $`\cosh(.01)-1<.000050001`$ by the positive series.
Even after multiplying by a bound of $`10^8`$ on a
physical score, this contribution is below $`10^{-18}`$.
This estimate applies to the actual probabilities and
bounded weighted quantities, before Fourier expansion.
No prior on a noncyclic sum replaces the stated protocol.

## Positive recurrence

Write $`n'=m-2`$. To obtain the coefficient at j of
$`F^{n'}`$, extract at $`|j|`$ in $`[a/z+b+az]^{n'}`$ and
multiply by $`e^{ij\psi}`$. Let $`u_j`$ be the positive
coefficient for $`j\ge0`$. For $`j\ge1`$ the ratios
$`r_j=u_j/u_{j-1}`$ satisfy

```math
r_j=\frac{(n'-j+1)a}{j b+(n'+j+1)a r_{j+1}}
```

by differentiating the polynomial. They are at most one.
A symmetric decreasing sequence on either side of its
central maximum is a nonnegative sum of centered interval
indicators, and convolving two such indicators preserves
this property. Here $`b>2a`$. Start with the entire interval
$`[0,1]`$ at index 22,001. Backward division with crossed
endpoints and outward rounding bounds the needed ratios.
Apply this to the **rounded** a and b.

Set $`u_0`$ temporarily to one and use the ratios through
14,000. Every lower and upper product differs by at most
$`10^{13}`$ units of the fixed scale, tested individually.
Normalize the coefficients to mass $`(2a+b)^{n'}`$. In the
normalized nonnegative walk the chance of a nonzero
step is at most one half. Its moment generating function
is bounded by $`\cosh^2(x/2)\le e^{x^2/4}`$. The two tails
past 14,000 therefore have total normalized mass below
$`2e^{-98}< 10^{-40}`$. Truncation of the denominator changes
a normalized coefficient by less than $`10^{-39}`$.

## Rounding and checks

The calculation uses integers of unbounded size with
$`D=2^{210}`$ units per real one. Here are conservative
error bounds for the fixed-point steps. Diagnostic
decimal conversions are excluded from all decisions.

* For the log on $`[1,2]`$ sum the odd series for twice
  atanh through degree 143 at argument at most $`1/3`$.
  The tail is below one unit. The argument and its
  square cost at most two units each, all iterated
  powers at most four by contraction. Even charging five
  units per term before doubling gives under 1,000
  units. The magnitude of the extracted power of two
  is checked at most 256. For exponentials on $`[-32,32]`$
  divide by 64, use degree 60 with error below a unit,
  and square six times. The Taylor recurrence contributes
  less than three units. Each squaring has error at
  most one unit plus $`(2e^{2^j/2}+1)`$ times the old
  error at step $`j=0,\ldots,5`$, hence absolute error
  less than $`10^{-40}`$.
* Eleven half angles starting at $`\pi/2`$ give the
  primitive cosine, with error below two units since the
  derivative is at most one half. Computing its positive
  sine costs less than $`10^5`$ units by the square root
  identity and $`\sin(2\pi/8192)>1/2000`$. Complex
  multiplication rounds by less than two units in norm.
  Thus all powers through 8192 are within $`10^{10}`$ units,
  using $`(1+10^5/D)^{8192}`$ as a norm bound. The program
  checks closure at one period. Each Fourier weight and
  one-group coefficient has error below $`10^{12}`$ units,
  by averaging with the rational entries, likelihood and
  log bounds above.
* For the retained frequencies $`a>1/5`$. The rounded
  phase factor obtained by division has error below
  $`10^{14}`$ units and norm at most $`1+10^{14}/D`$.
  Its powers through 5,402 thus cost under $`10^{19}`$
  units. The rounded positive polynomial differs from
  the exact positive polynomial in coefficient norm by
  less than $`10^{13}`$ units. Taking its power costs below
  $`10^{20}`$ units by the telescoping difference of powers,
  including the fixed-point powering error. Since the
  relative-mass sum is at least one, the ratio enclosures
  change its reciprocal by at most $`3\cdot 10^{17}`$ units.
  Including the tail, each extracted complex coefficient
  has absolute error below $`10^{-38}`$. The five-term
  shifts in brackets above have combined coefficient
  error below $`10^{25}`$ units by the product rule and the
  bound $`10^8`$ on all weights. Hence the retained-mode
  computation adds less than $`10^{-26}`$ absolute error
  per joint quantity. Together with the other residues,
  the dropped modes and the normalizer bounds, **$`10^{-18}`$**
  suffices for each joint mass and score. In the normalizer
  step the error is multiplied by the corresponding joint
  mass, at most $`.01`$ by the same computation or by the
  single-walk bound below.

For the last observation, the maximum y probability is
below .01 even for the full walk. For example on the
integer line invert its characteristic function
$`(1-d+d\cos x)^m\le \exp(-2md x^2/\pi^2)`$ for
$`|x|\le\pi`$. Integrating the latter on the real line
gives $`\sqrt{\pi/(8md)}<.001`$. The residue estimate
above applies on the retained domain.

At each y the checked approximate mass a exceeds $`10^{-11}`$,
the two report fractions are between .01 and .99 and
the individual common cost ratios have magnitude at most 15.
The function

```math
k\ln((\exp(c/k)+\exp(d/k))/2)
```

has derivatives in c,d nonnegative summing to one and
derivative in k between $`-\ln 2`$ and zero. Use the **joint**
common weight $`k=a_y(1-k_y)`$ here.
The error in the numerator of $`g_y`$ is at most
$`5\cdot10^{-18}`$, including the two other scores.
For the elementary exponentials and log in that numerator,
the ratios entering the log are above $`e^{-15}`$, so
the absolute transcendental error there is below $`10^{-31}`$.
The computed $`|g_y|\le2.999`$, hence the actual $`|g_y|< 3`$
and $`|g_y-\widehat g_y|< 10^{-6}`$. More usefully the
error in $`a_y e^{g_y}`$ is below $`250\cdot10^{-18}`$ by
the derivative bound on its two joint arguments. Summing
10,801 terms gives less than $`3\cdot10^{-12}`$ error in N.

For the probability and mean report divergence, multiply
the joint report mass or joint divergence by $`e^{g_y}`$.
For the box score also multiply by the sign probabilities.
The two common log prices $`c/k,d/k`$ change by at most
$`32\cdot10^{-18}/k`$ since the error in k is at most
$`2\cdot10^{-18}`$. The logistic derivative is at most
$`1/4`$ and $`k>.09a_y`$ by the stronger tested bound.
The mean box numerator therefore costs less than
$`10^6\cdot10^{-18}`$ per residue, using the checked bound
of $`32a_y`$ on each term and $`e^{3.001}< 21`$. After
normalization $`10^{-7}`$ suffices for the reported
diagnostic intervals in [the protocol](bank-bit.md).
The sharper digits quoted for N, $`\ln N`$ and the rare
probability use the [independent calculation](bank-cycle.md).
Both proofs count all nonzero rows.
