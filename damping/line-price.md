# A five-cycle at the critical density

[Research home](../README.md) · [Amplitude damping](README.md) · [One bit and linear reports](../contents.md#one-bit-and-linear-reports) · [Checks](../checks/README.md)

At one density the ordinary bound comes too close. The
translator of a single bit follows an odd cycle through
the possible outputs. This lets us compute the exact
envelope for one output line. Use [the layer argument](density.md)
and its notation for the full syndrome over the field of five elements.
The two bounds needed below are for the junction of
the second and third price intervals.

Use $`d=51/14`$, $`a_m=d\,g_m(d)`$, $`t=C(d-k)`$, with
$`(k,C)=(1,.63)`$ or $`(2,1.01)`$. On a fixed active site, condition
on A and the later block names. The full output consists of
independent noise from the other fair orientations, translated
by one of two distinct vectors. Condition also on the coset
of the span of their difference. This coset does not indicate
the bit. In cyclic coordinates the noise has probabilities
$`q_i`$, $`i\in𝔽_5`$, and the output has probabilities
$`w_i/2`$ with $`w_i=q_i+q_{i-1}`$. The conditional bit distribution
has odds $`q_i:q_{i-1}`$. The reply is chosen after observing the
output, with no further access to the bit. Conditional on any
randomness of that kernel we may list its side size $`m_i`$ for
the untranslated bit at each output. The other size is $`5-m_i`$.

Combine the side credit with minus t times the divergence
of the bit from fair. As in the block argument, the credits
have been multiplied by d for the contribution **per rank**.
Reindex the two contributions involving each $`q_i`$. The
result on the line is

```math
t\sum_{i:q_i>0}q_i\ln
 \frac{b_i\sqrt{w_iw_{i+1}}}{2q_i}
 \ \le\ t\ln\left(\frac12\sum_i b_i\sqrt{w_iw_{i+1}}\right)
 \ \le\ t\ln(\lambda_{\max}(D)/2),
 \qquad
 b_i=\exp[(a_{m_i}+a_{5-m_{i+1}})/(2t)] .
```

Here D is the real symmetric adjacency matrix on the five-cycle
with edge weight $`b_i`$ between i and $`i+1`$. Jensen and the
Rayleigh quotient give the inequalities since $`\sum_i w_i=2`$.
The bound is exact for this relaxation. Choose a positive top
eigenvector z of squared norm two and set
$`q_i=b_i z_i z_{i+1}/\lambda_{\max}`$. These sum to one and the
eigenvector equation gives $`w_i=z_i^2`$. Both inequalities
become equalities. There is no assertion that a full physical
syndrome can realize these noise laws simultaneously.

[The integer check](../checks/line_price.py) treats the $`4^5`$ directed
choices at **each** price. For $`m=1,2,3,4`$ the quantities
$`\exp a_m`$ are respectively

```math
1,\quad(2^d+U)/5,\quad(3^d+U)/5,\quad(4^d+4)/5,
 \qquad U=2\left[\left(\frac{\sqrt5+1}{2}\right)^d+
                   \left(\frac{\sqrt5-1}{2}\right)^d\right].
```

Use integer powers to round $`\exp(a_m/(2t))`$ upward on the
grid of step $`10^{-5}`$. Test positive leading principal minors of a
scalar matrix minus the resulting adjacency. In the final
determinant include the wraparound edge's transposition and
both directed cycles. Increasing positive weights can only
increase the top eigenvalue by taking nonnegative maximizing
vectors. The two upper bounds are 9.005 and 9.063. The
positive odd series for $`\ln u`$ in $`(u-1)/(u+1)`$ with
geometric tail then verifies

```math
d\ln6/2-t\ln(\lambda_{\max}(D)/2)
     -C(\ln 5-(k+1)\ln 2/2)>.18.
```

For the numerical check run **python3 -BS checks/line_price.py**
from the repository root. It gives integer lower bounds
on the margins in millionths of a nat. The interpolation
to both neighboring densities is justified in
[the price calculation](density.md#the-prices-per-rank).
