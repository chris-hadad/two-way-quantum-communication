# A second proof and the high-rate LOCC exponent

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md)

This [independent derivation](../PROVENANCE.md#results-on-amplitude-damping) replaces the
sector expansion by a complex interpolation of the two Kraus
operators **inside the entire adaptive experiment**. It leads
to the following alternate formula for [the exponent](exponent.md).
This also determines a range on which the original LOCC exponent
is sharp. All logarithms are base two. Assume $`0< v< 1`$.

For $`0< s< 1`$ define

```math
 w_s=1-(1-v)^{1/(1-s)},\quad
 a_s=(v/w_s^{1-s})^{1/s},\quad L_s=\log_2(1+a_s).
```

Extend continuously to $`w_0=v`$, $`w_1=1`$,
$`a_0=v(1-v)^{(1-v)/v}`$ and $`a_1=v`$. For $`a_0`$ differentiate
$`\log v-(1-s)\log w_s`$ at zero. This gives the following equivalent expression for the exponent.

```math
                 E_v(r)=\max_{0\le s\le1}s(r-L_s). \quad\text{(1)}
```

At $`r\ge r_*=h(v/(1+v))`$ this is $`r-\log_2(1+v)`$ and is
the optimal asymptotic exponent even under ordinary LOCC.

## The interpolation

Fix the entire $`N`$-call experiment and put $`w=w_s`$,
$`b=a_s/(1+a_s)`$. At every call use the two matrices

```math
 B_0(z)=\mathop{\mathrm{diag}}\nolimits\big((1-b)^{z/2},w^{(1-z)/2}b^{z/2}\big),
 \quad B_1(z)=(1-w)^{(1-z)/2}(1-b)^{z/2}|0\rangle\langle1| .
```

Use real logarithms of the positive bases to define the powers.
Keep the two Kraus records in fresh inaccessible registers.
Dilate the fixed free operations, retaining their private records
untouched. The vector after projection on the target is a bounded
analytic vector $`f(z)`$ on the strip $`0< \Re z< 1`$, continuous
on the boundary. Indeed it is a finite sum of exponentials with
fixed vector coefficients. Its squared norm is the unnormalized
overlap with the completely positive substitutions. No assertion
about the free nature of the purifications is needed.

On the left edge the substituted calls are channels and
$`\|f(it)\|\le1`$. On the right edge add the third matrix
$`\sqrt b|1\rangle\langle0|`$. This gives a measure-and-prepare
channel. To see it, let $`\delta`$ be the relative phase in $`B_0`$.
The unnormalized Choi matrix of the completed channel is the
average of the outer products of the vectors

```math
 (|0\rangle+e^{i\theta}|1\rangle)
 \otimes(\sqrt{1-b}|0\rangle+
          e^{i(\delta-\theta)}\sqrt b|1\rangle)
```

for three equally spaced angles. Three distinct phase classes
give exactly the three Kraus vectors. The outer products of
the conjugated input vectors, divided by three, sum to the identity.
The extra Kraus choices contribute nonnegative terms to the
overlap, even with feedback, by linearity in each use with the
other operations fixed. The completed experiment gives PPT
output, so $`\|f(1+it)\|\le K^{-1/2}`$. Apply the three-lines
principle to a scalar projection on the direction of $`f(s)`$
times $`K^{z/2}`$. For instance multiply by
$`\exp(\epsilon(z^2-1))`$ before using finite rectangles and let
their heights grow, then send $`\epsilon`$ down to zero.
This gives $`\|f(s)\|^2\le K^{-s}`$.

At $`s`$ the matrices are exactly the physical pair times
$`(1-b)^{s/2}`$, since $`(1-w)^{1-s}=1-v`$ and
$`w^{1-s}a_s^s=v`$. Consequently
$`F\le 2^{-Ns(r-L_s)}`$. At $`v=1/2`$, $`s=1/2`$ one has
$`w=3/4`$, $`b=1/4`$. In particular, **any** 252-call protocol
aiming at 126 Bell pairs has overlap at most
$`(8/9)^{63}< 0.000599`$. [Check the numerical example](../checks/exponent.py). This uses every outcome and makes
no reference to the existing 252-site policy.

## How the expressions meet

For any point of the triangle in [the type formula](exponent.md#result)
and $`0< s< 1`$, direct expansion yields

```math
 A_v(x,y)-s I(x,y)+s L_s
   =(1-s)x D_2(y/x\Vert w_s)+s D_2(y\Vert b).
```

Thus the minimum in that formula is at least the maximum in (1).
At $`y_s=b`$, $`x_s=b/w_s`$ both divergences vanish. These are
feasible since $`v\le w_s`$ gives $`a_s\le w_s`$.
The continuous curve of $`I(x_s,y_s)`$ runs from $`C_v`$ to $`r_*`$.
For any intermediate rate choose a point where $`I=r`$. It gives
the reverse inequality. Below $`C_v`$ use the zero endpoint,
and above $`r_*`$ use the endpoint one. Hence (1) is exact,
independently of any numerical optimization.

If $`r\ge r_*`$, use the weight-$`k`$ input with $`k/N\to v/(1+v)`$.
The no-loss branch has probability $`v^k`$ and gives the full
maximally entangled rank $`\binom N k`$ by LOCC. Reduce rank
deterministically or embed to obtain overlap
$`\min(1,\binom N k/K)`$ there. Discard the others for this
lower bound. The exponential cost is at most
$`-x\log_2 v+r-h(x)=r-\log_2(1+v)`$ at $`x=v/(1+v)`$.
This includes the threshold by continuity for sequences of rates.
At $`K\ge2^N`$ there is even finite equality. Send one half of
$`\sqrt{1-x}|00\rangle+\sqrt{x}|11\rangle`$ independently at
that same $`x`$ and embed. Only the no-loss terms contribute
to the overlap, giving exactly $`(1+v)^N/K`$.

An extrapolation of the simple linear exponent to lower rates
would not be sharp. The strong converse above $`C_v`$ does not
determine the LOCC capacity at or below $`C_v`$. See the
[prior work](../REFERENCES.md#strong-converses-and-operation-classes) for other applications
of interpolation and of PPT constraints.
