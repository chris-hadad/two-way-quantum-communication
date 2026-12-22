# Why the three unsharp Pauli thresholds survive

[Research home](../README.md) · [Qubit instruments](README.md) · [Checks](../checks/README.md#qubit-instruments)

The [missing shared choice](shared-choice.md) matters for some
instruments, including the [four-label example](white-noise.md).
For the unsharp Pauli family a symmetry supplies exactly that
choice. We give a direct derivation of all three critical
visibilities from [Khandelwal and Tavakoli, Appendix D of v2](https://arxiv.org/html/2503.00956v2#A4).
The thresholds are the authors' results. Their validity here
does not establish a converse for arbitrary qubit instruments.

For a second derivation of the polynomial and the two auxiliary
signs to change in the authors' white-noise construction, see
[Section 8 of the draft](../paper/qubit-instruments.pdf) and the
[additional tests](../checks/README.md#the-qubit-draft).

Throughout use the [input PVM convention in Eq. (1)](https://arxiv.org/html/2503.00956v2#S2),
with a qubit input, qubit output and two labels. Use output first
and reference second. A normalized Choi matrix uses a unit
maximally entangled vector. Write $`Y`$ for Pauli Y.

## A symmetry restores the missing shared choice

On a qubit put $`\widetilde T=Y\overline T Y`$, where the bar
is entrywise conjugation. For Hermitian T this is
$`(\mathop{\mathrm{tr}}\nolimits T)I-T`$. On the two factors together put
$`\widetilde J=(Y\otimes Y)\overline J(Y\otimes Y)`$.
This operation preserves positivity, separability and trace,
commutes with taking the corresponding marginal, and exchanges
the two rays in every qubit basis. It is used to compare
representations, never as a physical channel.

Suppose $`\eta_-=\widetilde\eta_+`$. Then projective simulation
is equivalent to a single decomposition

```math
          \eta_+=C+L,\qquad C\ge0,\quad
          \mathop{\mathrm{tr}}\nolimits_{\rm out} C=(\mathop{\mathrm{tr}}\nolimits C)I/2,
          \quad L\text{ separable and positive}.
```

Necessity follows by resolving all classical choices first.
A trivial projection gives a scaled channel. A split gives a
product contribution at a fixed result. If both rays have the
same label it is also possible to group the split as a channel.

For sufficiency use trivial branches of weights
$`\mathop{\mathrm{tr}}\nolimits C`$ for each label, with normalized Choi
operators proportional to C and $`\widetilde C`$. On the remainder,
decompose $`L=\sum_l w_l\rho_l\otimes P_l^T`$ with output states
$`\rho_l`$ and pure ray projectors $`P_l`$. Use setting l with
probability $`2w_l`$. Measure $`P_l,I-P_l`$ and prepare
$`\rho_l,\widetilde\rho_l`$, respectively. This gives L and
$`\widetilde L`$ by the **same setting**. The probabilities sum
to one because the two given Choi traces are each one half.
Skip terms of weight zero.

In particular the necessary rank-vector decomposition is sufficient
on this class. Only its plus components are needed. For an
optimization over arbitrary noise and a symmetric target, one
may average any feasible test decomposition with its spin flip and
label exchange, doing the same to the noise. The trace, positivity,
channel and separability constraints survive this average. The
resulting mixture is symmetric at the **same** visibility. Thus
the restricted conclusion extends to that optimization too. An
arbitrarily specified nonsymmetric noise at a fixed visibility
does not get this argument.

## The three comparisons

By [Eqs. (28)–(33) in the HTML](https://arxiv.org/html/2503.00956v2#A4.E28)
the two Kraus matrices, up to naming the signs, are

```math
 K_+=\mathop{\mathrm{diag}}\nolimits(X,Z)/\sqrt2,\quad
 K_-=\mathop{\mathrm{diag}}\nolimits(Z,X)/\sqrt2,\quad
 X=\sqrt{1+\gamma},\quad Z=\sqrt{1-\gamma},\quad
 s=XZ,\qquad 0\le\gamma\le1 .
```

They give a spin-related pair of Choi operators. The dephasing
and white-noise pairs are also spin-related. In each comparison
v is the coefficient of this noiseless instrument. At $`\gamma=0`$
it is a fair coin leaving the input intact. At $`\gamma=1`$ it
is projective. Both endpoints allow $`v=1`$.

**Dephasing.** Four times the plus Choi matrix on 00 and 11
has diagonal $`1+v\gamma,1-v\gamma`$ and off-diagonal $`vs`$.
A separable positive operator on this support must be diagonal,
since the only product rays in the span are 00 and 11. C there
has equal diagonal entries, so $`vs\le1-v\gamma`$. At equality
take the computational basis measurement with probability
$`v\gamma`$, otherwise a fair coin and the identity channel.
This attains $`1/(\gamma+s)`$, [Eq. (D7)](https://arxiv.org/pdf/2503.00956v2#page=11).

**Optimized arbitrary noise.** Use unnormalized Choi matrices
$`J=2\eta`$ in this paragraph. Put $`a=1/\sqrt2,\ b=1-a`$.
Test the two outcomes by the vectorizations of
$`D_+=\mathop{\mathrm{diag}}\nolimits(a,b), D_-=\mathop{\mathrm{diag}}\nolimits(b,a)`$.
The sum $`\sum_\pm\langle D_\pm|J_\pm|D_\pm\rangle`$ is at most
one for a simulation. A trivial branch gives at most $`(a+b)^2`$
by trace duality. Indeed any unit linear combination of channel
Kraus operators is a contraction by Cauchy and trace preservation.
On a split each outcome has squared overlap at most $`a^2`$ by
restriction to one input ray. Take mixtures. The noiseless value
is $`c^2`$ for $`c=aX+bZ`$. Positivity of noise forces
$`v\le1/c^2`$.

To attain it mix identity with a fair label and the computational
basis measurement in proportions $`Z/c,(X-Z)/(\sqrt2c)`$.
The weights sum to one. On the plus result their Choi sum
dominates $`|K_+\rangle\langle K_+|/c^2`$ by weighted Cauchy
applied to $`K_+=(ZI+(X-Z)|0\rangle\langle0|)/\sqrt2`$.
Interchange signs and basis names for minus. The positive
differences sum to a scaled channel and supply the needed noise,
including the limiting zero-noise cases by continuity.
Since $`c^2=2-\sqrt2+(\sqrt2-1)(\gamma+s)`$ and
$`(\gamma+s-1)^2=2(1-\gamma)(1-s)`$ with
$`\gamma+s\ge1`$, this is [Eq. (D10)](https://arxiv.org/html/2503.00956v2#A4.E37).

## White noise as a scalar problem

Fix $`0<\gamma<1`$. At one, a nonzero separable L cannot lie on
the entangled Choi ray, and the unequal marginal excludes C alone.
The maximum lies below one. It exists because the two sets of
positive summands with bounded trace and the stated constraints
are compact. For $`v<1`$ put

```math
 r=\frac v{1-v},\quad A=1+2r(1+\gamma),\quad D=1+2r(1-\gamma),
 \quad \delta=A-D=4r\gamma,\quad W=2rs.
```

In units multiplying the normalized Choi matrix by $`8/(1-v)`$,
the plus matrix has diagonal $`(A,1,1,D)`$ in order 00,01,10,11
and corner coherence W. In these same units let x,y be the 00,11
diagonals of C.

The exact test is whether, for some $`0\le x\le A,0\le y\le D`$
with $`|x-y|\le1`$,

```math
 W\le\sqrt{xy}+
             \min\{\sqrt{(A-x)(D-y)},\sqrt{1-|x-y|}\}.
```

Indeed positivity bounds each corner coherence by the geometric
mean of its diagonal entries. In L the positive partial transpose
also bounds it by the geometric mean of the other two diagonal
entries. In C those middle entries have difference $`x-y`$ in
the order 01,10, by the channel condition. Take their smallest
nonnegative values, $`(x-y)_+,(y-x)_+`$, to maximize the latter
allowance in L. Split W into nonnegative parts within the two
bounds. Take all other off-diagonal entries zero. The result C
has the required marginal. For L with positive coherence l,
choose smaller or equal diagonals with both opposite products
equal to $`l^2`$. They are a nonnegative rank-one two-by-two
array. Take a product vector with the positive square roots
of those entries and average its projector over
$`\mathop{\mathrm{diag}}\nolimits(1,e^{it})\otimes\mathop{\mathrm{diag}}\nolimits(1,e^{-it})`$
at the three cube roots of unity. Only the corner coherence
survives. Restore the residual diagonal. This proves separability,
also immediate at zero coherence. Thus the scalar test is constructive.

There is no loss in $`x\ge y`$. For $`x< y`$, exchanging x and y
increases the first product under the minimum by
$`(A-D)(y-x)`$. For $`\delta\le1`$ choose $`x=A,y=D`$.
Then $`W<\sqrt{AD}`$. At $`\delta=1`$ the slack persists for
slightly larger r by taking $`x=D+1,y=D`$. Thus the critical
r is positive, finite and has $`\delta>1`$.

At that critical point put $`p=x-y\in[0,1]`$, $`u=\sqrt{1-p}`$.
For each p define

```math
 y_*(p)=\frac{A+D-p-\sqrt{(\delta-p)^2+4(1-p)}}{2}.
```

It is in $`(0,D]`$, where $`(A-p-y)(D-y)=1-p`$.
For $`0\le y\le y_*`$ the right side of the scalar test increases with y.
From $`y_*`$ to D it is the sum of the two geometric means
$`\sqrt{y(y+p)}+\sqrt{(A-p-y)(D-y)}`$, concave in y.
Its unconstrained maximum on $`[0,D]`$ is $`\sqrt{AD}`$,
attained at $`y=pD/\delta`$ by Cauchy. If this y lay in
$`[y_*,D]`$ for any p, the strict slack above W would contradict
criticality. A fixed p,y remains admissible for slightly larger
r, with x,y held fixed. Therefore the critical W is

```math
                  W=\max_{0\le p\le1}
                    \{\sqrt{y_*(y_*+p)}+\sqrt{1-p}\}.
```

Again any strict inequality would persist.

The maximizer is interior. At zero the derivative of the objective
is $`y_*'(0)>0`$, since $`D-y_*(0)<1`$ and

```math
 y_*'=\frac{1-(D-y_*)}{A+D-p-2y_*}.
```

At one the derivative tends to negative infinity. Here
$`\delta>1`$ keeps the first square root and $`y_*'`$ regular.

## Identifying the physical root

Use the authors' polynomial $`P(\gamma,v)`$ in
[Eq. (40) of the HTML](https://arxiv.org/html/2503.00956v2#A4.E40),
[Eq. (D13) of the PDF](https://arxiv.org/pdf/2503.00956v2#page=12).
We show why a critical point must be a root and why exactly one
root matters. The program contains the coefficient table as
integers, in ascending power order.

Write $`a=1+2r`$. The equality above and the interior maximum imply that

```math
 \sqrt{p^2+4(W-u)^2}+\sqrt{(\delta-p)^2+4u^2}-2a
```

vanishes to at least second order in u, where $`p=1-u^2`$.
In fact replacing W by the objective makes this expression
identically zero, and its derivative through W vanishes at
the maximizer. The square roots are smooth there. Squaring
to remove the two radicals gives a quartic with a repeated root,

```math
 G(u)=a^2[(1+u^2)^2+16r^2s^2-16rsu]
      -[1+4r+2r\gamma(1-u^2)+8r^2s^2-4rsu]^2 .
```

For the two positive roots f and g in the preceding sum,
$`-16G=[(f+g)^2-4a^2][(f-g)^2-4a^2]`$.
Only the forward implication is needed.

Place the descending coefficient vectors of $`G'`$ and
$`4G-uG'`$ in rows of length six, in that order. For each take
the three shifts by zero, one and two, padding with zeros.
At a repeated root this matrix kills $`(u^5,u^4,\ldots,1)^T`$.
Its determinant is exactly

```math
 -2^{14}r(1+\gamma)(1+2r)^4(1+4r)^2
       (1+r)^8 P(\gamma,r/(1+r)).
```

The [integer checker](../checks/instruments/pauli.py) verifies this identity by
polynomial interpolation. Substitute
$`\gamma=(1-z^2)/(1+z^2),\ s=2z/(1+z^2)`$. Multiplication by
$`(1+z^2)^{24}`$ clears all denominators. Each matrix row after
clearing its fourth power has degree at most four in r and
eight in z. Both sides have degrees at most 24 and 48
respectively. Evaluation at every $`r=1,\ldots,25`$ and
$`z=0,\ldots,48`$ suffices by the polynomial root bound in
each variable. Thus at criticality the physical v solves (D13).

For uniqueness consider $`(1+r)^8P(\gamma,r/(1+r))`$ in r.
Set $`\gamma=w/(1+w)`$ with $`w>0`$. For each degree i the
checker multiplies its coefficient by $`(1+w)^i`$ and prints the
integer coefficients in w. Degrees zero to five are positive,
and degree eight negative. Degree six is positive at $`w\le1`$.
Degree seven is nonpositive at $`w\ge1`$, since its positive
terms of degrees two and three sum to the absolute value of
the negative terms of degrees four and five at one.
There is one sign change ignoring zeros. Divide by r to the
power of the last positive term. The result is strictly decreasing
on positive r. This proves uniqueness. The limiting sharpness
endpoints already allow one and the checker verifies $`P=0`$
there at one.

For example at $`\gamma=4/5`$ the critical white-noise visibility
is in $`(.70213448,.70213449)`$. There is another root above one,
so use “largest” within **the visibility interval**. No claim
about a flaw follows from a root outside that interval.

[Check the polynomial](../checks/instruments/pauli.py) or
[run both calculations](../checks/README.md#qubit-instruments).
The program verifies the determinant identity, signs and
brackets. It does not assess other applications of the
rank conditions.
