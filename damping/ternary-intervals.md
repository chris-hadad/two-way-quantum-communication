# How to cover every intermediate probability

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#ternary)

[The bit table](ternary.md) · [Forecasts at a knot](ternary-forecasts.md)

The two deterministic completions of a grid both obey the
ceiling. Interpolating their yields alone could still miss a
gain. Mixing the probabilities can make the survivor harder to
predict after the messages. The needed allowance depends only
on how often a survivor lands on a moving cell.

## A convex function of the probability

Fix a preparation and all reply laws, including legal choices
at unused inputs. Let M be the set of cells labelled 1. With
$`m_A=|C(A)\cap M|`$, the probability of hitting this set before
the report is

```math
          \mu=\Pr(X\in M)=\tfrac14\sum_A\pi(A)m_A.
```

Write $`\phi(u)=u\ln u`$, with $`\phi(0)=0`$, and put
$`h(t)=-\phi(t)-\phi(1-t)`$. Then

```math
                   Y(t)-\mu h(t)\quad\text{is convex.}
```

Indeed, one row indexed by loss, report and reply has masses
$`v_x=c_x b_s(x)`$, where $`c_x=\pi(A)q_s(r\mid A)/4`$ is fixed
and x and the loss determine A. Its contribution to Y is

```math
          \phi\left(\sum_x v_x\right)-\sum_x\phi(v_x).
```

The first term is convex because the sum is affine in t.
In the second term use
$`\phi(c b)=b\phi(c)+c\phi(b)`$. Summing over replies removes
$`q_s`$ from the coefficient of $`\phi(b_s(x))`$ by completeness.
Summing over both reports leaves precisely $`\mu h(t)`$ plus
an affine function. Zero masses obey the same identity.

## A tangent for each interval

Call g a credit at a tested value t when we can prove
$`Y(t)+\mu g\le\ln6`$ for every strategy. For $`0 < c < 1`$
the affine function

```math
             \ell_c(t)=-t\ln c-(1-t)\ln(1-c)
```

lies above h, and their difference is the Bernoulli relative
entropy $`D(t\Vert c)`$. Given credits at a and b, it suffices
to find c with

```math
                D(a\Vert c)\le g_a,\qquad D(b\Vert c)\le g_b.
```

Indeed $`Y-\mu h+\mu\ell_c`$ is convex, dominates Y and is
at most $`\ln6`$ at both endpoints. This works for any fixed
physical strategy, so the maximizing strategy can vary with t.
The forecasts proving the two endpoint bounds can differ too.

Use the following five intervals and their reflections under
$`t\mapsto1-t`$, replacing c by $`1-c`$ on reflection.

| Left × 32 | Right × 32 | Left credit × 10,000 | Right credit × 10,000 | Tangency point |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 100 | 165 | 98/10000 |
| 1 | 4 | 165 | 165 | 4810/65536 |
| 4 | 8 | 165 | 131 | 12107/65536 |
| 8 | 12 | 131 | 92 | 20405/65536 |
| 12 | 16 | 92 | 80 | 28650/65536 |

[The rational checks](../checks/ternary/controls.py) verify
all 20 inequalities. They normalize positive log arguments by
powers of two and use the
[series and geometric tail](ternary-checks.md#arithmetic)
with exact fractions, reversing the bounds when taking reciprocals.
The first tangent sits close to zero for a reason. A tangent
at the midpoint $`1/64`$ would cost $`\ln(64/63)>0.01`$
at zero, more than our deterministic credit.

## What remains to prove

At each of the nine interior knots the
[forecast test](ternary-forecasts.md) attempts to establish the
full listed credit. At either deterministic completion a separate
calculation gives at least 0.01 nat whenever that completion is
non-neutral. This suffices because $`\mu\le1`$.

A neutral completion can attain the ceiling. Even in the interior
a requested credit can be too large. Each coarse interval uses
the tangent argument only if **both full credits** are available.
The [finer partition](ternary-endpoints.md) covers every remaining
interval, with special care at a tie.
