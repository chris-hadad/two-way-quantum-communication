# Arbitrary two-site receiver blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Rank and coherent decoding](../contents.md#rank-and-coherent-decoding) · [Checks](../checks/README.md)

The [balanced-basis proof](acyclic.md) needs equal
diagonal entries inside each coherent two-site block.
What happens if the receiver favors one site? The
loss after a double occupation can now be a superposition
of modes. We bound the full loss matrix before reducing
the estimate to scalar inequalities.

**Bound.** Consider a finite bank of independent
[eight-site successes](pool.md) with three excitations
and one survivor each. Use no shared entangled seed.
Refine paths to product Kraus operators across the
laboratories. On each credited refined path suppose
Bob's **accumulated effect** factors across the individual
successes in the original site coordinates.
Within each factor allow **arbitrary** positive
semidefinite blocks on disjoint pairs of rails, and
any singleton entries. The partitions, all relative
weights and all phases can depend on the terminal
path. Alice may act jointly. All intermediate
operations may be joint and the depth unrestricted
and finite. Under these conditions even a complete
separable instrument has expected positive reverse
coherent information, the mean of $`[S(A)-S(AB)]_+`$,
at most

```math
 \frac{2(\ln3-.387/3)}{\ln2}
         = 2.79770968089\ldots\quad\text{bits per pair}. \quad\text{(1)}
```

The same ceiling per pair applies to banks of all
sizes, counting a spare success at half the bound.
This is below the [three-rail threshold](pool.md#threshold-and-matched-strategy)
of $`16\log_2(3)/9`$. The leading coefficient in bits
per channel use is below $`0.524571`$. In the balanced
case [the forest result](acyclic.md) is sharper and
allows different groupings. The present argument
does not assert the exact optimum for arbitrary
two-site blocks. This bound applies to the stated terminal effects and
score. Unrestricted distillation remains open.

## From a loss matrix to conditional entropy

Use nats, $`a=.387`$ exactly and $`b=\ln3-3a< 0`$. For
one success write $`b_i`$ for Bob's columns in the
original basis and $`M_{ij}=\langle b_i,b_j\rangle`$.
Normalize $`M`$ to trace one, absorbing the scalar into
Alice's effect. A zero map gives no credit. The one-survivor
purification and the map on the word basis are

```math
 \begin{aligned}
 |\Psi\rangle&=\frac1{\sqrt{168}}\sum_{|S|=3}\sum_{i\in S}
 |S\rangle_A|i\rangle_B|S\setminus\{i\}\rangle_E ,\\
 J|S\rangle&=\sum_{i\in S} b_i\otimes|S\setminus\{i\}\rangle_E .
 \end{aligned}
```

There are 56 possible words and 28 possible loss labels.
The main operator estimate, proved below, is

```math
   \left\|\mathop{\mathrm{Tr}}\nolimits_B f(JJ^*)\right\|_\infty
          \le 3e^{-3a},\qquad f(y)=e^{-a/y}\quad(y>0),\quad f(0)=0. \quad\text{(2)}
```

In particular the kernel contributes **zero**.

Here is the relative entropy argument, including the effect
of normalizing the reference. Write $`u_S`$ for Alice's
columns with the common $`1/\sqrt{168}`$ included and
$`X_{ST}=\langle u_T,u_S\rangle`$ for their transposed Gram
matrix. The unnormalized state of receiver and loss is
$`\tau=JXJ^*`$ with trace $`p`$. For $`p>0`$ use the state
$`\rho=\tau/p`$.

Allow any positive definite $`D`$ on the word
space, put $`C=JD^{-1}J^*`$ and set $`R=f(C)`$. We use $`D=I`$
here. The [integer proof](line.md#the-spectral-test) uses a
different $`D`$ that accounts for the mismatch weight. The
support of $`R`$ is the range of $`J`$, so it contains the
support of $`\tau`$. Relative entropy decreases on tracing
out Bob when applied to $`\rho`$ and $`R/(\mathop{\mathrm{Tr}}\nolimits R)`$.
Write $`R_E=\mathop{\mathrm{Tr}}\nolimits_B R`$ and similarly for $`\tau`$.
Expand the two divergences and cancel the log trace on
both sides to obtain

```math
 \begin{aligned}
 p S(B\mid E)_\rho
 &\le \mathop{\mathrm{Tr}}\nolimits(\tau_E\ln\,R_E)-\mathop{\mathrm{Tr}}\nolimits(\tau\ln\,R)\\
 &\le p\ln\|R_E\|_\infty+a\mathop{\mathrm{Tr}}\nolimits(\tau C^+)\\
 &\le p\ln\|R_E\|_\infty+a\mathop{\mathrm{Tr}}\nolimits(XD) .
 \end{aligned} \quad\text{(3)}
```

Logs and the inverse $`C^+`$ are taken on the supports.
For the last line put $`L=JD^{-1/2}`$, so $`C=LL^*`$.
The singular value decomposition shows that $`L^*C^+L`$
is the orthogonal projection onto the range of $`L^*`$.
Thus $`J^*C^+J\preceq D`$ even at rank loss. This derivation
uses the actual quantum loss state throughout.

At $`D=I`$, equations (2) and (3) give
$`pS(B\mid E)_\rho\le at+bp`$ with $`t=\mathop{\mathrm{Tr}}\nolimits X`$.
Here $`t`$ is the weight
of the same path on replacing the input by $`I/168`$ on
the original 56 by 8 label space, since Bob's Gram has
trace one. This replacement has trace $`8/3`$.

## Paying for the bank and discarded paths

On a credited path the product Gram of Bob's columns
allows his map to be written as the product of the
single-success column maps followed by a joint isometry
on their span. The isometry preserves the relevant
entropies. For a bank of $`N`$ successes, purity with
the losses retained and strong subadditivity give

```math
 S(A)-S(AB)=S(B_1\cdots B_N\mid E_1\cdots E_N)
          \le\sum_{i=1}^N S(B_i\mid E_i).
```

In applying (3) to signal $`i`$, collect all other
systems, including the other receiver outputs and
losses, in the vectors $`u_S`$. This is just a way
of taking the marginal. The associated $`t_i`$ replaces
only signal $`i`$ by $`I/168`$ and keeps the true input on
all others. Hence $`p[S(A)-S(AB)]\le\sum_i(at_i+bp)`$.

The sign of the right side matters because $`b< 0`$.
The actual one-count state is the sum of 28 outer
products divided by 168. Its vectors at distinct losses
have disjoint supports and squared norm six. Thus this
state is bounded above by $`6I/168`$. It follows that
$`p\le6t_i`$ for **every** positive effect on the bank,
including any discarded effect with no product structure.
Since $`a+6b>0`$, every $`at_i+bp`$ is nonnegative. This
pays for clipping, discarding and zero-probability paths.
Completeness on all input labels gives $`\sum p=1`$ and
$`\sum t_i=8/3`$ for each $`i`$. The bound per success is
therefore

```math
       (8/3)a+b=\ln3-a/3,
```

which proves (1) given (2). Forgetting a refinement
cannot increase the mean since $`[-S(B\mid A)]_+`$ is
convex. The required factorization is on the credited
refinements themselves.

The same accounting applies per expected pair opened
adaptively when Bob opens untouched successes in pairs
and keeps operations on different opened pairs separate.
With Bob untouched and arbitrary prefix Alice columns,
the initial replacement weight per signal is $`8/3`$ times
the opening probability. Indeed tracing over Bob gives
$`I/56`$ for the true Alice marginal and $`8I/168`$ for the
replacement. The order $`p\le6t_i`$ survives the prefix
map. Conditional completeness pays for all descendants.
Charge every opened signal, even one put aside, with
the same terminal requirements on credited paths.
Unopened discards can be refined in the site basis.

## An upper estimate uniform in the eigenvectors

Diagonalize each block. In a singly occupied block
use the eigenmodes on the input label space of $`J`$.
A double occupation has just one label. The matrix
$`J^*J`$ is diagonal in these coordinates. In the
physical basis an off-diagonal entry requires
exchanging two sites in the same pair. A single
occupation contributes its chosen eigenvalue, and
a full block the sum of its eigenvalues. If a double
is hit, tracing the receiver leaves a two by two
matrix with **those same eigenvalues** on the
single-loss space, possibly in a different basis.
Indeed for a double on sites $`i,j`$ the image of
the hit in this block is $`b_i\otimes|j\rangle+b_j\otimes|i\rangle`$.
If $`G`$ denotes this two-site Gram block and $`P`$ exchanges
the two sites, tracing out Bob gives $`PG^{\mathrm{T}}P`$.
An unbalanced rotation can mix the two loss labels.

Write $`g(y)=e^{-a/y}/y`$ at positive $`y`$ and $`g(0)=0`$.
By functional calculus
$`f(JJ^*)=Jg(J^*J)J^*`$. Tracing Bob kills cross
terms between different hit blocks. The resulting
operator splits according to how many losses
occupy each block. An unhit singly occupied block
passes its eigenmode unchanged into the loss label.
In one such sector, empty blocks
can be hit in each of their modes. A singly occupied
pair can be hit by making it double. A full block
cannot be hit.

At each singly occupied pair replace the two-mode
loss matrix by its larger eigenvalue times identity.
This is an upper bound in matrix order. Its multiplier
is $`g`$ evaluated on the total weight of the other
occupied modes plus the full weight of this pair.
Thus the multiplier acts on **other** blocks
only. It is nonnegative and commutes with this
replacement. No common eigenbasis of $`G`$ and $`PG^{\mathrm{T}}P`$
is needed.

The resulting whole operator is diagonal. In one
diagonal entry let $`s`$ be the sum of the weights
of the occupied loss modes, using both weights on
a double. Write $`r_i,t_i`$ for the occupied and
opposite eigenvalues in a singly occupied pair.
Its new contribution is $`\max(r_i,t_i)g(s+t_i)`$.

* If $`r_i< t_i`$, include $`t_i`$ with the empty
  alternatives. Each such weight $`x`$ contributes
  $`x g(s+x)`$.
* Otherwise put $`i`$ on the active list. It contributes
  $`r_i g(s+t_i)`$. Define $`v=s+\sum_{i\ \mathrm{active}} t_i`$.
  Thus $`s\le v\le1`$, the weights of the empty
  alternatives sum to $`1-v`$, and the active numerators sum to at most $`s`$.
  Here $`v`$ is an auxiliary weight, distinct from channel survival.

At fixed $`s,v`$, maximize the empty contributions
at equal positive values using [the two-entry
variation](line.md#accounting-at-one-loss). With
$`j`$ positive entries this gives
$`(1-v)g(s+(1-v)/j)`$. If there is an active pair
there are at most **five** other possibilities,
since a two-site loss leaves six vacancies.
Each vacancy corresponds to a mode in an empty block
or to a singly occupied pair. This counts
available modes, with zero weights permitted.
With no active pair use six. The active contribution
is bounded by $`s\max_{s\le t\le v}g(t)`$ and hence
by $`e^{-a/v}`$, taken to be zero at zero. Indeed
$`s g(t)=(s/t)e^{-a/t}\le e^{-a/v}`$ for positive $`t`$
in that interval.

## The scalar checks

Let $`K=3e^{-3a}`$. Start with $`0\le v\le.05`$.

* For $`j=1,2`$ use $`s+(1-v)/j\ge(1-v)/2>a`$.
  The empty sum is at most $`2e^{-2a}`$, leaving
  more than $`e^{-a/.05}`$.
* For $`j\ge3`$ the argument of $`g`$ is at most
  $`(1+2v)/3< a`$. Use this argument since $`g`$
  increases there. The log derivative of the bound
  on the empty sum is
  $`-3/[(1-v)(1+2v)]+6a/(1+2v)^2\le-.67`$.
  To check the derivative put it over the common
  denominator $`(1-v)(1+2v)^2\le1+3v`$. Its numerator
  is $`-3+6a-(6+6a)v`$. Thus the empty sum is at most
  $`K e^{-.67v}`$.
  The remaining inequality
  $`e^{-a/v}\le K(1-e^{-.67v})`$ follows at .05
  and hence throughout, dividing by $`v`$ and using
  opposite monotonicities. At zero use the limit.

For $`.05\le v\le.2`$ use
$`e^{-a/v}+(1-v)/(ae)`$. At larger $`v`$ without
active contributions the second term alone suffices.

For $`.2\le v\le1`$ with an active pair, the sum

```math
      s\max_{s\le t\le v}g(t)+(1-v)g(s+(1-v)/j)
```

is nondecreasing in $`s`$ on $`[0,v]`$. Indeed $`g'\ge-.54`$
as its minimum occurs at $`a/y=2-\sqrt2`$.
For $`s\le a`$ the slope of the first term is at least
$`g(.2)>.7`$. For $`a< s\le.55`$ it is
$`a e^{-a/s}/s^2>.54`$. Above .55 it is at least
$`a e^{-a}>.54(1-.55)`$. These bounds pay any negative
slope of the second term. Take $`s=v`$. Since $`j\le5`$
and $`g`$ decreases after its maximum at $`a`$, we obtain
the upper bound

```math
             e^{-a/v}+(1-v)g(\max(a,(1+4v)/5)).
```

The case of no empty contribution uses just the first
term. These estimates cover all boundary values.

Run `python3 -B checks/pairs.py` on one numerical
thread. The [checker](../checks/pairs.py) uses rational
bounds for the strict inequalities.
For the two closed intervals beginning at .05 and .2
it evaluates the increasing term at the
right endpoint and the decreasing one at the left
on 15 and 400 subintervals, respectively. The resulting
upper bound is below .93888, with $`K>.93951`$.
The check uses reciprocals of positive Taylor
polynomials to degree 16 and, where needed on
$`[0,4]`$, the first omitted term times $`4/3`$.
Logarithms use the odd series for twice the inverse
hyperbolic tangent with a geometric remainder.
These comparisons certify the strict signs independently
of the floating-point matrix tests.

## Boundaries of the test

At the [integer slope](line.md#the-spectral-test) $`a_0=\ln(3/2)`$
with the **uncorrected** reference $`D=I`$, even an allowed effect
fails the corresponding $`8/9`$ test. Put mass $`7/20`$
on the bright mode of a balanced rank-one block,
zero on its opposite, $`13/100`$ each on five
singletons and zero on the last. At a loss with
the bright mode and that last site, the double
occupation contributes with argument $`.35`$ and the five
singletons with argument $`.35+.13=.48`$. Thus the
scalar value is

```math
           e^{-a_0/.35}+\frac{.65}{.48}e^{-a_0/.48}>.8958 .
```

At the new slope an effect **outside** this block family
still fails the test. Use $`M=(I_7+\mathbf1\mathbf1^*)/14`$
on seven sites and zero on the eighth. Take the uniform
unit loss vector on the seven pairs containing the eighth
site. The hit must be among the first seven sites. Index
the contributing triples by their two occupied sites among
those seven, and write $`V`$ for the unsigned site-by-pair
incidence matrix. On these triples $`K'=J^*J`$ satisfies

```math
         14K'=2I+V^*V,\qquad VV^*=5I+\mathbf1\mathbf1^* .
```

Indeed the diagonal of $`14K'`$ is four and two distinct
pairs have entry one exactly when they share a site.
Contracting $`J`$ against the chosen loss vector sums the
two receiver columns of each pair and divides by $`\sqrt7`$.
Thus the test value on this vector is

```math
 \mathop{\mathrm{Tr}}\nolimits\left[\frac{V^* M_7 V}{7}g(K')\right]
   =\frac{48e^{-a}+30e^{-2a}}{49}>.9475>K ,
```

where $`M_7`$ is the active block of $`M`$. The constant
direction and the six centered directions give eigenvalues
$`1`$ and $`1/2`$ of $`K'`$ on the range of $`V^*`$. Both adverse
effects are contractions with ordinary complements. Neither
failed comparison implies an improved protocol.

The replay also compares 80 complex matrices by
a direct 56-word construction and separate assembly
of the loss blocks with their full rotated spectra.
It includes rank drops and weak directions. Separate
controls cover the two adverse effects and equality in (2)
for three equal singleton weights and a loss avoiding them. The
numerical comparison uses tolerance $`10^{-10}`$
and a $`10^{-12}`$ support cutoff. It is distinct
from the interval proof.

For the channel rate, return to survival probability $`v`$.
The count-one probability is $`3v(1-v)^2`$, so the bound
from these successes per channel use in bits is

```math
       \frac{3v(1-v)^2}{8\ln2}(\ln3-.129).
```

Use [public pooling](exchange.md), growing the bank at fixed
$`0< v< 1`$ before decreasing survival. Discarding other counts
or processing them separately with bounded yield gives no
additional linear term. The losses remain inaccessible.
