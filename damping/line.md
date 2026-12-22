# Sharp integer prices with coherent two-site blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

The [bank bound](acyclic.md) uses a line through the two
points $`(m,\ln\,m)`$ and $`(m+1,\ln(m+1))`$. This page proves
the inequality for one signal. The slope works even on the
[first segment](#the-first-segment-needs-a-different-allocation),
where a natural test on the loss register fails.

**Local lemma.** Consider arbitrary $`n\ge k\ge1`$ and
one survivor. Allow a receiver effect with disjoint
two-site positive semidefinite blocks of equal diagonal
within each block, plus any nonnegative singletons.
There is no restriction on the phases, magnitudes of
the correlations or ratios of the weights in different
blocks. Zero and rank-one blocks are included. Alice's
columns can be arbitrary. Use the [conditional state](basis.md)
of the uniform input and let $`p`$ be the actual path probability.
Write $`r`$ for the weight of the same path on the following
unnormalized input of **original site** mismatches,

```math
 \omega=\frac1{k\binom nk}\sum_{|S|=k}\sum_{j\notin S}
 |S,j\rangle\langle S,j| .
```

This operator has trace $`n/k-1`$. These incompatible inputs
do not occur in the real experiment. The sum of their
weights over a complete instrument is nevertheless fixed.

For **every** positive integer $`m`$ put

```math
 a=\ln(1+1/m),\quad K_m=m e^{-ma},\quad b=\ln\,K_m.
```

Use nats and put $`[z]_+=\max(0,z)`$. On the actual pure
path with receiver $`B`$ and losses $`E`$ retained,

```math
             p[S(B\mid E)]_+\le a(p+r)+bp. \quad\text{(1)}
```

Here $`S(B\mid E)=S(A)-S(AB)`$ on the normalized path.
One can also absorb an arbitrary word prior into the Alice
columns, using the same columns in both weights. At $`p=0`$ use zero
on the left. For $`m\ge2`$ we prove the corresponding
[spectral test](#the-spectral-test) with its sharp constant. At $`m=1`$ that spectral test
**fails**, but a change of the cost among possible hits
on each word proves (1) anyway. The [companion check](../checks/line.py)
only uses rational arithmetic. It verifies numerical
endpoints, including the counterexample. The proof
covers the continuous parameters.

## From entropy to one sum at each loss

Use the [balanced basis](basis.md). Each survivor
label is a mode. On a two-site block its two modes
are called opposite. A word $`T`$ is still an ordinary
$`k`$-subset of the $`n`$ modes. A hit $`x\in T`$ is
equally likely as any other before filtering. But
if **both** modes were occupied, the loss retains the
**same** mode as $`x`$ in that block. This is the
source of the difficulty. The transformed loss
will be denoted by $`e`$. Each two of $`T,x,e`$
still specify the history. At fixed $`e`$ there are
$`n-k+1`$ possible extensions.

Each equal-diagonal two-site block admits a balanced
eigenbasis. Scale the nonzero receiver effect to trace one,
absorbing its scalar into Alice. Write $`\pi_x`$
for the eigenvalues on the modes and let $`\bar\pi`$
average the two entries within each pair, leaving
singletons alone. For a word put

```math
 q_T=\sum_{x\in T}\pi_x,\qquad h_T=\sum_{x\in T}\bar\pi_x,
 \qquad d_T=1+q_T-h_T .
```

With the original normalization included in Alice's
squared column norms $`A_T`$ in her transformed basis, we have
$`p=\sum A_T q_T`$ and $`r=\sum A_T(1-h_T)`$.
For the second identity the original diagonal of Bob's
effect is $`\bar\pi`$. The sum of its entries outside the
word is scalar on each space of fixed occupation counts in
the blocks. Thus it remains diagonal with entries $`1-h_T`$
after changing basis, including for complex columns.

By [the phase comparison](basis.md#the-phase-comparison-including-invalid-inputs),
$`S(B\mid E)\le H(T)-H(e)=H(x\mid e)-H(x\mid T)`$
on normalized hits of weight $`A_T\pi_x`$.
The last equality uses the fact that each pair of
variables determines the third.

Let $`c_{Tx}`$ be a charge with
$`\sum_{x\in T}\pi_x c_{Tx}=d_T`$ when $`q_T>0`$.
For each loss $`e`$, sum over possible hits $`x`$, using
the unique word $`T=T(e,x)`$ in each summand. If for every loss

```math
          \sum_{x\text{ at }e} \frac{\pi_x}{q_T}
                      e^{-a c_{Tx}}\le K_m, \quad\text{(2)}
```

then the entropy variational inequality at that loss
gives (1) before clipping. In detail, for the conditional
hit distribution $`w`$ the mean of
$`\ln[(\pi_x/q_T)e^{-a c_{Tx}}/w_x]`$ is bounded by the
log of the sum in (2). Average over losses, using
$`\Pr(x\mid T)=\pi_x/q_T`$. After multiplication by $`p`$
the result is

```math
 p[H(x\mid e)-H(x\mid T)]\le bp+a\sum_{T:q_T>0} A_T d_T
 \le bp+a(p+r).
```

Words with $`q_T=0`$ need no
charge and have nonnegative mismatch cost. Terms of
zero receiver weight are omitted throughout. The right side
of (1) is nonnegative since $`a+b=\ln\,m-(m-1)a\ge0`$,
including $`m=1`$. For this sign compare the first $`m-1`$
increments of the logarithm with its next increment $`a`$.

## The spectral test

Start with the uniform charge $`c_{Tx}=d_T/q_T`$ on each
word. Here is its operator interpretation, useful for
comparison with [arbitrary two-site blocks](pairs.md#from-a-loss-matrix-to-conditional-entropy).
Write $`b_i`$ for Bob's columns in the original site basis
and define

```math
 \begin{aligned}
 J|S\rangle&=\sum_{i\in S} b_i\otimes|S\setminus\{i\}\rangle,\\
 D&=I+J^*J-\mathop{\mathrm{diag}}\nolimits_{\mathrm{orig}}(J^*J),\\
 C&=JD^{-1}J^* .
 \end{aligned}
```

Use the word coordinates conjugate to Alice's, since
the coherent sum pairs matching word labels. Then $`J^*J`$
is diagonal with entries $`q_T`$. Indeed different words
cannot have both the same hit mode and the same loss.
The original diagonal part becomes the diagonal $`h_T`$,
by the same averaging within each pair as for $`\omega`$.
Thus $`D`$ has entries $`d_T`$. It is invertible since
$`h_T-q_T\le(1-q_T)/2`$, using only outside weight
in singly occupied pairs.

An orthonormal eigenbasis on the support of $`C`$ consists
of the normalized images of words with $`q_T>0`$, with eigenvalues $`q_T/d_T`$.
For $`f(y)=\exp(-a/y)`$ on $`y>0`$ set $`f(0)=0`$. Tracing
Bob out of $`f(C)`$ leaves a diagonal matrix on the losses.
The entry at $`e`$ is exactly the sum in (2). This is a
sufficient test for (1). We will bound it for all $`m\ge2`$.
The scalar formulation also lets us change the charges for
$`m=1`$ without changing their total on any word.

## Accounting at one loss

Group the sites by pairs and singletons. At the given
loss, let $`f`$ be the total weight of full groups
(including occupied singletons). In each singly
occupied pair write $`r_i`$ for the weight of the
mode in the loss and $`t_i`$ for its opposite.
Use

```math
 s=f+\sum_i r_i,\qquad u=f+\sum_i t_i,\qquad
 v=f+\sum_i(r_i+t_i).
```

Here $`v`$ denotes a weight, unrelated to channel survival.
We have $`0\le s,u\le v\le1`$, $`s\ge v-u`$ and
$`\sum r_i=v-u`$. Empty groups have mass $`1-v`$.

With this uniform charge a singly occupied pair contributes to (2) by a
double occupation in the word. Its term is

```math
       \frac{r_i}{k_i}\exp(-a D_i/k_i),\quad
       k_i=s+t_i,\quad D_i=1+(s-u-r_i+t_i)/2 .
```

An empty singleton of weight $`x`$ contributes

```math
 F(x)=\frac{x}{s+x}\exp[-a(1+(s-u)/2)/(s+x)] .
```

For an empty pair of weights $`x,y`$ add the two such
terms, with $`1+(s-u+x-y)/2`$ in the first exponent
and the opposite change in the other.

The following bounds retain the dependence on total
occupied weight that is lost by varying every denominator
freely. In the bounds below omit zero-weight terms,
including any with zero denominator.

* **All terms.** Each numerator of the exponential
  ratio before multiplication by $`a`$ is at least
  $`1-u/2`$ on singleton and double-occupation terms.
  Empty pairs can be replaced by singletons as proved
  just below. Since $`\max_{z>0} z^{-1}\exp(-a/z)=1/(ae)`$,
  where $`e`$ here is Euler's number, the sum is at most
  $`(1-u)/[ae(1-u/2)]`$. The numerators outside the
  exponentials sum to $`(v-u)+(1-v)=1-u`$ before
  division by their respective denominators.
* **Occupied groups.** Since
  $`D_i\ge1-(v-k_i)/2`$ and $`k_i\le v`$,
  $`D_i/k_i\ge 1/v`$. Also $`\sum_i r_i/k_i\le1`$.
  Thus their total is at most $`\exp(-a/v)`$, zero at
  $`v=0`$.
* **Empty groups.** After replacing the pairs,
  their total is at most $`(1-v)/[ae(1+(s-u)/2)]`$.
  For $`v< 1`$ one can also maximize the following
  expression over integers $`j`$ from one through the
  number of modes in empty groups.

```math
\frac{1-v}{y}\exp[-a(1+(s-u)/2)/y],
            \qquad y=s+(1-v)/j. \quad\text{(3)}
```

At $`v=1`$ the contribution is zero.

For the replacement and the integer restriction, use
the following elementary fact. At a maximum of
$`\sum G(x)`$ on a finite simplex, with
$`G(x)=x e^{-b'/(s+x)}/(s+x)`$ and $`b'>0`$, all positive
entries are equal. Set $`G(0)=0`$. The derivative is
$`(s+b')z^2(1-hz)e^{-b'z}`$, $`z=1/(s+x)`$ and
$`h=sb'/(s+b')`$. At unequal positive stationary
entries of reciprocal arguments $`w>q`$ the derivatives
are equal and positive. Their equality gives

```math
 b'=\frac{2\ln(w/q)}{w-q}
       -\frac{1}{w-q}\int_q^w\frac{h}{1-hz}\,dz.
```

The sum of the two second derivatives divided by
the common derivative is

```math
 b'(w^2+q^2)-2(w+q)+\frac{hw^2}{1-hw}+\frac{hq^2}{1-hq}>0.
```

Indeed $`\ln(w/q)>(w^2-q^2)/(w^2+q^2)`$ by
differentiation. Convexity bounds the integral mean
by the average of the endpoints, which is at most
their average weighted by the squared arguments
by monotonicity. This contradicts maximality along
a transfer between the two entries.

For an empty pair of fixed positive mass $`x+y`$, the two
contributions without the common factor $`e^{-a}`$
have this form with $`b'=a[1-(s+u+x+y)/2]>0`$.
Here $`s,u\le1-x-y`$ ensure positivity.
At the equal split the changes to the exponents
vanish. At a zero endpoint the change on the other
term is nonnegative in the cost, so one may drop it.
Thus at most two singleton terms suffice, with
mass unchanged. Apply the same fact again to all
remaining singleton terms to get (3).

## The integer bound near zero occupied weight

Take $`v\le4a^2/5`$ for $`m\ge2`$ and $`v\le1/5`$
for $`m=1`$. For $`v>0`$ write $`s=\eta v`$,
$`0\le\eta\le1`$. To upper-bound (3) put $`u=v`$.
The denominator in the exponent is $`y`$ and the
factor in its numerator is $`D=1-(1-\eta)v/2`$.

For $`j\le m`$, $`y\ge(1-v)/m\ge a`$. Indeed
$`ma\le 1/(1+a/2)`$ by $`m=1/(e^a-1)`$, and
$`4a(2+a)/5< 1`$ for $`a< .406`$.
For $`m=1`$ use $`a=\ln2< .8`$.
The expression decreases for $`y\ge a D`$.
Using $`(1-v)/m`$ and $`D\ge1-v/2`$ gives at most
$`K_m e^{-mav/2}`$.

For $`j\ge m+1`$ use the continuous maximum over
$`0< y\le y_0=(1-v)/(m+1)+\eta v`$. At $`v=0`$
the maximum is $`K_m`$, since $`1/(m+1)< a`$ and
$`(m+1)e^{-(m+1)a}=K_m`$.
On the piece where $`aD\le y_0`$, the maximum is
$`(1-v)/(ae D)`$ and its log derivative in $`v`$ at
fixed $`\eta`$ is at most $`-1/2`$. On the other piece
write $`z=1/(m+1)`$. The log derivative times
$`y_0^2`$ is

```math
      -az/2+\eta(a-z-az/2)-\eta^2 v/(1-v).
```

The affine part is at most $`-z^2/2`$ at both
endpoints in $`\eta`$. Use $`a\ge z`$ and
$`ma\le1-z/2`$, the trapezoid upper bound on the
integral of $`1/x`$ from $`m`$ to $`m+1`$. The last
term completes the bound $`-y_0^2/2`$ since
$`y_0^2\le(1-v)z^2+v\eta^2`$. The two pieces meet
continuously. This gives at most $`K_m e^{-v/2}`$.

For $`m\ge2`$ the empty contribution is therefore
at most $`K_m e^{-av}`$. We have
$`K_m=m(m/(m+1))^m\ge8/9`$ by evaluating at two
and differentiating its log for real $`m\ge2`$.
For $`0< v\le4a^2/5`$,

```math
 \frac{e^{-a/v}}{av}
 \le\frac{e^{-5/(4a)}}{(4/5)a^3}
 < .86
 < \frac89(1-2a^3/5)
 \le K_m\frac{1-e^{-av}}{av}.
```

The leftmost expression increases in $`v< a`$, the second
in $`a\le.406`$ by differentiation. Use the quadratic
Taylor bound on the right. Thus the occupied sum
is at most $`K_m(1-e^{-av})`$, as required.

For $`m=1`$ use $`K_1 e^{-av/2}`$ instead.
At $`v=1/5`$, $`e^{-a/v}=1/32< (1-e^{-a/10})/2`$.
After division by $`v`$ the left side increases and
the right side decreases. This proves (2) throughout
the small-weight interval. At $`v=0`$ use the empty
calculation directly.

## All remaining weights for m at least two

The exact integer cost as a fraction of $`1/(ae)`$
is

```math
                  ae K_m=ma\,e^{1-ma}\ge1-a^2/8 .
```

For clarity the derivative of the log of the middle
expression, with $`m=1/(e^a-1)`$, is
$`1/a-\coth(a/2)+a/(4\sinh^2(a/2))`$. This is at
least $`-a/4`$. Multiply the difference by
$`2a(\cosh a-1)`$. The result is
$`2(1+a^2/4)(\cosh a-1)-2a\sinh a+a^2`$.
Its coefficients vanish through degree two, and
at degree $`2j`$ for $`j\ge2`$ the numerator over
$`(2j)!`$ is $`(2j-1)(j-2)\ge0`$. Integrate from zero
and use $`e^{-t}\ge1-t`$.

If $`u\ge a^2/4`$ the all-terms bound suffices, since
$`(1-u)/(1-u/2)\le1-u/2`$.
Otherwise the occupied and empty bounds, divided
by $`1/(ae)`$, have sum at most

```math
           v\,\phi(a/v)+\frac{1-v}{1+v/2-a^2/4},
              \qquad \phi(z)=z e^{1-z}.
```

We have $`\phi(z)\le1`$ for $`z\ge0`$.
For $`4a^2/5\le v\le3/4`$ the second term saves
at least $`a^2/8`$ from $`1-v`$. The saving
$`(1-v)(v/2-a^2/4)/(1+v/2-a^2/4)`$ is concave
in $`v`$. Both endpoints suffice, using $`a\le.406`$.
For $`v\ge3/4`$, $`v[1-\phi(a/v)]\ge (3/4)[1-\phi(4\cdot.406/3)]>.406^2/8`$.
This completes the sharp spectral estimate. The constant
is attained, for example, by $`m`$ equally weighted singleton
hits and a loss using none of them, when at least $`m`$
extensions are available.

## The first segment needs a different allocation

At $`m=1`$ take $`k=2,n=3`$, one paired block with
eigenweights $`v,0`$ and a singleton of mass $`1-v`$.
Use the loss with the mode of weight $`v`$.
The unmodified test (2) reads

```math
           2^{-1/v}+(1-v)2^{-(1+v/2)}\le1/2 .
```

At $`v=39/40`$ the left side exceeds 0.50010.
This is a physical receiver effect with a
complement. It violates the pointwise exponential
comparison. To prove (1) we can still move some of the
charge among the hits of a word. First isolate the case
that needs this change.

Suppose **no mode of a two-site block**
has weight at least 0.85. For $`u\ge.12`$ the
all-terms bound gives at most $`.531(.88)/.94< 1/2`$
since $`1/(ae)< .531`$.
For $`v\ge.2`$, $`u\le.12`$, we refine the contribution from
the singly occupied pairs, called active here. Put $`r_*=\max_i r_i`$, using zero
on an empty list. With $`\Delta_i=v-k_i`$,

```math
 \frac{D_i}{k_i}-\frac1v=
 \frac{(\sum_j r_j-r_i)/2+\Delta_i(1/v-1/2)}{k_i}
 \ge\frac{v-r_i-t_i-f}{2v}.
```

Using $`1-e^{-a z/2}\ge(1-e^{-a/2})z`$ for
$`0\le z\le1`$, the fraction saved from $`e^{-a/v}`$
by the active terms is at least

```math
 \begin{aligned}
  &\frac f v+\sum_i\frac{r_i t_i}{v^2}
     +(1-e^{-a/2})\sum_i\frac{r_i(v-r_i-t_i-f)}{v^2}\\
  &\qquad\ge
 (1-e^{-a/2})\frac{v-u}{v}\left(1-\frac{r_*}{v}\right).
 \end{aligned}
```

The first two terms come from
$`1-\sum_i r_i/k_i=f/s+\sum_i r_i t_i/(s k_i)`$.
The second line uses $`\sum r_i=v-u\le v`$ and
$`r_i\le r_*`$. In particular the first two terms
cover the subtractions involving $`f`$ and $`t_i`$
in the last sum.
Here $`s>0`$ because $`v-u>0`$. Thus an upper bound
on (2) is

```math
 2^{-1/v}\left[1-\frac1{10}\max(1-.85/v,u/v)\right]
          +.531\frac{1-v}{1+v/2-u}. \quad\text{(4)}
```

Indeed $`(1-2^{-1/2})(1-.12/.2)>.1`$ and
$`r_*\le\min(.85,v-u)`$. For the empty groups use $`s\ge v-u`$.
On each interval $`l\le v\le h`$ of length .001
replace the exponential by $`2^{-1/h}`$, the maximum
by $`\max(1-.85/l,u/h)`$, and $`v`$ in the second
term by $`l`$. The resulting expression is convex
in $`u`$ on each side of its breakpoint. The two
endpoints and the clipped breakpoint on each of
800 intervals give a common upper bound below
.4994.

Now let a paired mode $`j`$ have weight $`z\ge.85`$.
It is unique. On words containing $`j`$ alone in
that pair change the charges in (2) by

```math
 c_{Tx}-d_T/q_T =
 \begin{cases}
 .3 & x\ne j,\\
 -.3(q_T-z)/z & x=j.
 \end{cases}
```

The weighted total on each word is unchanged.
Consider all possible occupations of this pair
in the loss.

* If the loss contains the opposite mode, then
  $`u\ge z`$. There is no rebate on that loss,
  so the previous all-terms bound suffices.
* If the loss contains $`j`$ only, $`v\ge z`$ and
  $`u\le1-z`$. The hit on $`j`$ makes a double
  occupation and gets no rebate. All empty-group
  contributions gain the factor $`2^{-.3}`$.
  Other active terms can only decrease. Thus the
  sum is at most
  $`2^{-1/v}+.531\,2^{-.3}(1-v)/(1+.85/2-.15)`$.
  The coefficient of $`1-v`$ is smaller than
  $`a/2`$. Concavity gives
  $`2^{-1/v}\le1/2-(a/2)(1-v)`$ here.
* If the pair is empty in the loss, the rebated
  term has $`d_T\ge 1+(2z-1)/2`$ and denominator
  at most one. Indeed the opposite mode and
  $`u`$ have combined weight at most $`1-z`$.
  Bound that term by
  $`2^{-(.5+z-.3(1-z)/z)}`$. For every other
  hit $`q_T\le1-z\le.15`$ because the word
  lacks $`j`$. This includes a hit on the opposite
  mode, which may have a large negative change
  from averaging. Always
  $`h_T-q_T\le(1-q_T)/2`$, since the only
  increases come from half of the outside
  mass in singly occupied pairs. Thus
  $`d_T\ge(1+q_T)/2`$. The multiplier of
  $`\pi_x`$ is bounded by
  $`2^{-1/2-1/(2q_T)}/q_T`$, increasing up
  to $`a/2`$ and below $`1/2`$ at .15.
  The entire sum is at most
  $`2^{-(.5+.85-.3\cdot.15/.85)}+.15/2 < 1/2`$.

This completes the first segment as well. The
transfer is only an entropy comparison. It is
never performed by a laboratory.

## Checking the strict inequalities

Run `python3 -B checks/line.py` from the repository root.
The [rational check](../checks/line.py) bounds $`\ln\,x`$
using the odd series for twice the inverse hyperbolic
tangent at $`(x-1)/(x+1)`$ through degree 49, with a
geometric tail. For the exponential on $`[0,4]`$, the
omitted positive tail starting at degree 20 is at most
$`5/4`$ of that term. The lower polynomial bound works
on the whole positive axis. The 800 closed intervals
give an upper bound below .4994. The [physical check](../checks/acyclic.py)
also reconstructs the operator from the original sites.
On the three-site example the sum drops from about
.500108 to .498434 after the transfer.

The [bank proof](acyclic.md#from-the-line-to-the-whole-bank) uses the scalar inequality
in each conditional distribution, including the repair.
