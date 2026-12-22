# What a faster decoder has to do on impossible inputs

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

For the [uniform split preparation and XOR](tight.md), use the
[PPT distillation problem](ppt.md) with the same one-survivor
basis. The fidelity effect $`B`$ is the target projector pulled
back through the **whole** decoder, including its failures.
The target overlap is $`\mathop{\mathrm{Tr}}\nolimits(\rho B)`$. All sign
conditions here refer to the real nonnegative history amplitudes
in the original site basis. They concern the composite effect
in that basis, independently of which gates implement it.

Use $`K\ge2`$ throughout this comparison. A rank-one target has
identity fidelity effect, which could violate the support condition.
In each public branch let $`P`$ project onto **all compatible basis
pairs**, before summing histories at fixed losses. For example,
sixteen compatible choices sharing one double loss supply sixteen
basis directions here, even though the density matrix has just
one coherent direction for that loss. On a bank use the tensor
product of these projectors. For many independent
pairs, either of the following restrictions gives exactly
the rate [of the diagonal comparison](tight.md), about
**2.76024129 bits per pair**.

1. The effect is supported on the compatible pairs, $`B=PBP`$.
   It can have arbitrary complex phases there.
2. Its entries on the impossible subspace $`(I-P)B(I-P)`$ have
   nonnegative real part entry by entry in the original site
   basis. There is no sign requirement within
   the compatible subspace.

The second condition includes the first and the fully entrywise
nonnegative case. The **upper** bound covers ordinary LOCC
decoders satisfying either test. The matching construction is
a PPT channel. The test covers decoders using arbitrary local
bases. The [unrestricted PPT value](ppt.md) clears three rails.
Both restrictions in this chapter put the threshold below
three rails and even below independent processing. In particular,
any win on this measured input needs a negative contribution
from impossible inputs. Whether ordinary local operations can
obtain the necessary size and useful rate is open.

## A positive test with no outside support

Use the [two tests](ppt.md#two-positive-tests-for-the-lower-estimate)
on the five-hit state with the following changes, depending on
$`0\le u\le 8/45`$. Distances count changed sites as in that proof.

* For $`T_M`$ retain the within-square entries but replace the
  coupling between the two squares by $`u`$.
* For $`T_D`$ set $`v=1-4u`$ (a matrix parameter here), use entries $`(1,(1+v)/2,v)`$ by
  distance on a physical four-by-four square, and remove
  **all** impossible-input terms.

Both operators are entrywise nonnegative, have orthogonal supports
and vanish off the compatible subspace. The square spectra give
positive semidefiniteness and respective norms

```math
R_M(u)=4+9u,\qquad R_D(u)=4+12v=16-48u .
```

The physical vectors have these eigenvalues. After partial transpose
their **sum** is entrywise nonnegative with every row sum at most
one. In particular on the delicate $`D_0`$ sum block the contributions
are $`4u`$ and $`v`$. On $`D_1`$ only $`(1+v)/2`$ remains off the diagonal.
The other sum blocks are unchanged. A joint test with different
nonnegative coefficients bounded by $`1/K`$ on tensor products
of the two tests therefore has transposed norm at most $`1/K`$
by the absolute row sums.

For four hits, an explicit test with the same support and sign
conditions avoids relying on an unspecified extension of the
rank-eight protocol. At fixed loss one axis has four possible
sites in one half, the other has three in one half. On those
twelve histories use

```math
J_4\otimes (I_3+J_3)/2
```

in the indicated order and zero elsewhere. This is positive with
norm $`R_4=8`$, attained on the uniform vector. In a transposed row
an axis with a repeated site must stay fixed there. In the first
axis without a repeat there is one other choice in the same half,
giving factor one. In the other axis without a repeat there are
two choices within the three-site majority, each giving $`1/2`$.
To see that no opposite orientation is missed, the multiset sum
has half counts two and two on the four-choice axis and three
and one on the other. The three-and-one sum forces the survivor
half in that coordinate since triples must meet both halves.
The announced XOR then fixes the half in the first coordinate.
Hence the transposed row sums are one on the relevant blocks.
This gives a direct four-hit effect on the original basis.

With $`Z_n(u)`$ the product of these three $`R`$ values under the
[original weights](ppt.md#finite-statement), use the tensor tests
with coefficients $`\min(1/K,1/Z_n(u))`$. This gives overlap at
least $`\mathrm{𝔼}\min(1,Z_n(u)/K)`$ by the same orthogonal-support
argument. The entire effect satisfies both restrictions, including
on the original unflagged basis since the four- and five-hit
subspaces are disjoint Alice basis sets. At $`u=8/45`$ the values
are $`8,28/5,112/15`$. This proves the lower rate.

## A comparator which is indefinite before transpose

Work on the five-hit input. Start from the [equal-difference
matrix](ppt.md#the-upper-estimate) $`U`$. Modify it to $`W`$ as
follows, using [the six profiles](tight.md#a-code-on-the-actual-alternatives).

* Retain every $`M`$ block of ones.
* On the physical $`D_2`$ loss block use
  $`3I+(J_4-I)\otimes(J_4-I)`$.
* On each impossible $`D_1`$ block use $`J_4-I`$. Keep the $`D_0`$
  diagonal equal to one.

The second bullet is [the singleton matrix](comparison.md#the-two-quadrants).
Its uniform eigenvalue is 12 and its other eigenvalues are
nonnegative. Thus the compatible compression of $`W/L`$ dominates
$`4\rho_M+(3/4)\rho_D`$, with $`L=1152`$. There are no couplings
between the compatible and impossible subspaces. The remaining
entries are nonnegative but the $`D_1`$ block is indefinite.

In the transposed matrix the $`M`$ blocks are all ones as before.
The $`D_2`$ scalar is three. The $`D_1`$ block vanishes. On $`D_0`$
all entries, **both within and between the squares**, equal one.
The formerly missing neighbor entry now comes from $`J_4-I`$.
Hence $`W^\Gamma\ge0`$ and its trace is $`28L`$. Using the matrix
with the impossible blocks zeroed would have invalidated this
step. The point of the sign restriction is that the restored
entries cannot decrease the expectation against $`B`$.

To formalize this, let $`H`$ be a nonnegative linear combination
of $`W,U`$ divided by $`L`$, with the analogous separable comparison
on the four-hit side and local flags. It has nonnegative entries,
$`H^\Gamma\ge0`$, and no coupling between compatible and impossible
inputs. Normalize to unit trace. On $`n`$ copies, the compatible
compression of $`H^{\otimes n}`$ tensors, and the remaining
entries are still nonnegative. Thus for a test obeying either
restriction

```math
\mathop{\mathrm{Tr}}\nolimits(P H^{\otimes n}P B)
     \le \mathop{\mathrm{Tr}}\nolimits(H^{\otimes n} B)
     \le 1/K .                                                \quad\text{(1)}
```

The last inequality uses $`\|B^\Gamma\|_\infty\le1/K`$. The
middle quantity need not be an expectation on a density matrix.

## Rate, exponent and the necessary signed contribution

Let $`p=(4,4,1)/9`$ in the order $`4,M,D`$. For $`0\le s\le1`$ put

```math
A(s)=\max_{0\le u\le8/45}\sum_i p_i R_i(u)^s .
```

For either restriction the overlap is at most $`A(s)^n/K^s`$.
In fact when $`0< s< 1`$, at the maximizing $`u_s`$ the ratio
$`R_D/R_M`$ equals
$`\min(4,(4/3)^{1/(1-s)})`$. Differentiate the strictly concave
objective, with endpoint $`u=0`$ when the first argument in
the minimum wins. Define $`d_i=p_i R_i(u_s)^{s-1}/A(s)`$.
Then $`b/a\in[3/4,1]`$ for $`a=d_M/4,\ b=d_D`$.
Take the five-hit part of $`H`$ to be

```math
[\,4(a-b) W+(4b-3a)U\,]/L .
```

Both coefficients are nonnegative, the compressed comparator
dominates $`d_M\rho_M+d_D\rho_D`$, and its trace is
$`16(a+b)`$. This is exactly $`d_M R_M(u_s)+d_D R_D(u_s)`$:
either $`b=3a/4`$ or $`u_s=0`$. Use $`8d_4`$ times the trace-one
comparison in the four-hit part. Total trace is one.
Apply (1) and [the Hölder argument](ppt.md#the-upper-estimate)
to obtain the stated bound. Take limits for $`s=0,1`$.

The sharp exponent at rate $`r`$ is

```math
\max_{0\le s\le1}\{s r-\log_2 A(s)\}.
```

Indeed for a maximizing $`s`$ take $`u_s`$ in the lower estimate
and types near $`p_i R_i(u_s)^s/A(s)`$. The derivative of
$`\log_2 A(s)`$ is their mean log value by the maximizing condition.
At zero take $`u_0=8/45`$, the right limit. At one take $`u_1=0`$.
The same multinomial bounds and endpoint derivative inequalities
as in [the unrestricted exponent](ppt.md#rate-and-exponent) give
the reverse inequality. In particular the right derivative at
zero gives the claimed rate $`C`$.

For an **unrestricted** PPT test use this last comparator at
$`s=0`$. Write $`H_{\mathrm{out}}=H^{\otimes n}-P H^{\otimes n} P`$.
The full trace in (1) still has upper bound $`1/K`$.
For every $`\epsilon>0`$ the typical products satisfy
$`Z_n(u_0)\le2^{n(C+\epsilon)}`$ except on an event of probability
$`o(1)`$. Domination on the compatible subspace gives

```math
\mathop{\mathrm{Tr}}\nolimits(\rho^{\otimes n} B)
 \le o(1)+2^{n(C+\epsilon)}
                   [1/K-\mathop{\mathrm{Tr}}\nolimits(H_{\mathrm{out}}B)] .
```

Consequently, at any fixed rate $`r>C+\epsilon`$ with overlap
tending to one, the negative contribution scaled by $`K`$
must be at least
$`(1-o(1))K\,2^{-n(C+\epsilon)}-1`$.
This certificate is specific to the projected resource and
basis. It applies to LOCC as a subclass of PPT.
A single negative entry is no guarantee of a useful rate.

## A local control that evades the sign condition

The condition is substantive even for ordinary LOCC. Fix a
five-hit grid's two majority pairs in the low halves and vary
its two minority sites over a two-by-two square in the high
halves. Test one local vector per side. Use Alice's equal
superposition over these four occupied grids and Bob's vector
with signs $`+,-,-,+`$ and equal moduli on the four corresponding
high cells. Announce the local yes or no outcomes. If both
say yes, output $`|0,0\rangle`$ for a rank-$`K`$ target, $`K\ge2`$.
Otherwise output $`|0,1\rangle`$. Extend the tests by zero on
the other basis labels and include their local complements.
This uses no entanglement.

In the product vector expectation of the impossible part of
the **unscaled** $`W`$, four $`D_0`$ diagonal terms contribute
$`4/16`$. For each direction of a single mismatched site there
are four ordered off-diagonal $`D_1`$ terms, each $`-1/16`$.
The total is $`-1/4`$. The fidelity effect has this expectation
divided by $`K`$. Yet on the actual input the only possible
common-loss overlap is proportional to $`1-1-1+1=0`$. The control
changes the sign without making a useful state. It also shows
why imposing the sign condition on every local decoder would
be wrong.

## Perfect targets and the fluctuation scale

There is also a finite separation. The maximum rank with unit overlap
on $`n`$ pairs under either restriction is exactly
$`\lfloor(112/19)^n\rfloor`$. Under unrestricted PPT processing it
is $`\lfloor(25/4)^n\rfloor`$. **Even one pair distinguishes the
two rules at rank six.**

Indeed unit overlap on the mixture implies unit overlap on
every component, including the string consisting entirely of
five-hit outcomes. There use $`H=W/(28L)`$ alone. Its compatible
compression dominates $`(4\rho_M+(3/4)\rho_D)/28`$.
The expectation on a perfect output test of the tensor power
of this last operator is $`(19/112)^n`$. Apply (1). Conversely
the two tests above still work at $`u=4/19`$, since $`v=3/19`$
is nonnegative, the two square spectra are positive semidefinite
and the same row-sum conditions hold. Both hidden types then
have value $`112/19`$ and the four-hit value is eight. The
minimum over all strings supplies the required rank. Under
unrestricted PPT processing condition in the proof on the
all-$`M`$ string instead. The [majority comparator](ppt.md#the-upper-estimate)
$`V/(25L)`$ has transposed norm one and dominates $`4\rho_M/25`$,
so $`K\le(25/4)^n`$. The joint test there attains every allowed
integer rank.

At **one pair and rank six** the restricted optimum overlap
is exactly $`107/108`$, while unrestricted PPT gives one. On the
five-hit component write $`f_M,f_D`$ for the two conditional
overlaps of a common decoder. The same $`W/(28L)`$ comparison
gives $`4f_M+(3/4)f_D\le28/6`$. Thus $`4f_M+f_D\le59/12`$.
The four-hit component contributes at most $`4/9`$, so the total
is at most $`(4+59/12)/9`$. Choose $`u=5/24`$ for the lower
construction. This lies between $`8/45`$ and $`4/19`$ and gives
$`R_M=47/8`$, $`R_D=6`$. The same matrix tests therefore give
$`f_M=47/48`$, $`f_D=1`$ and unit overlap on four hits. A local
control using the whole-half responses gives at least $`23/27`$.
It gives rank eight on four hits, and ranks four and sixteen
with probabilities $`4/5,1/5`$ on five hits. Convert larger
ranks down locally and embed the smaller rank. No optimality
claim for the local control is intended.

There is also a common second-order rule. Use the corresponding
three values $`R_i`$ from the unrestricted calculation or from the
restricted tests at $`u_0=8/45`$. In either case let $`C`$ be the
mean of $`\log_2 R`$ and $`V_{\log}`$ its strictly positive variance.
For any $`z>0`$,

```math
\Pr(Z_n\ge K)\le F_n(K)\le\Pr(Z_n>z)+z/K .
```

The lower bound follows from the tests and the upper from the
comparator with $`s=0`$, splitting at $`z`$. Taking
$`z=K 2^{-n^{1/4}}`$ and applying the central limit theorem shows
that if $`\log_2 K=nC+t\sqrt n+o(\sqrt n)`$, the optimal overlap
converges to $`1-\Phi(t/\sqrt{V_{\log}})`$, where $`\Phi`$ is the
standard normal distribution function. The exact rank result
uses unit overlap. Rates allowing vanishing error have different
thresholds.

[Check the spectra, overlap and negative control](../checks/signs.py) ·
[One further operation class](preserving.md)
