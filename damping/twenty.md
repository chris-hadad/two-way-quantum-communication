# Why changing only the cosine sum cannot reach 20

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

At 20 flags the [21-flag prices](three-answers.md#two-bounds-paid-on-each-pair) give a genuine
obstruction to this proof strategy. **Every mixture of those two
price products and every nonnegative cosine envelope at the same
exponential tilt** can certify at most .014261 nats of deficit
from the inequalities below. The required comparison exceeds
.0156 nats. The [proof with opposite orders](opposite-chains.md)
now excludes a physical tie at 20. It uses the common pair law
across orientations instead of the fixed prices tested here.

## Scope

Allow any finite nonnegative measure $`\mu`$ on frequencies with
$`F(x)=\int\cos(\theta x)\,d\mu(\theta)\ge0`$ for every real $`x`$.
This includes the Gaussian and finite cosine tests. Suppose

```math
 c\le -x+\lambda(e^x-1)+e^{x/2}F(x)
```

for every $`x`$, and for every length-20 list $`L`$ the path test

```math
 \int K_L(\theta)\,d\mu(\theta)\le
 B\left(\alpha D_{L1}+(1-\alpha)D_{L2}\right)
```

holds with $`B\ge0,\ 0\le\alpha\le1`$. Here
$`D_{Lh}=\prod_{i\in L} P_{ih}`$ uses the two fixed normalized
prices in the finite proof. With $`t=e^z`$ the normalized
common-frequency product is

```math
 K_L(\theta)=\prod_{i\in L}
 \sqrt{1-\frac{2t_i}{(1+t_i)^2}(1-\cos(2\theta z_i))}.
```

The claimed deficit guarantee for $`J=3`$ would be $`c-3B`$.

## Two test lists and six scalar points

The entries below are $`(z,w)`$, with reciprocal $`w`$ on the
two-label side and $`v=w e^{2z}`$ on the three-label side.

| List | Entries | Multiplier $`\xi_L`$ |
| --- | --- | --- |
| A | 18 copies of $`(.04,2.08)`$ and two of $`(1.28,1.30)`$ | .471180 |
| B | 20 copies of $`(.26,1.90)`$ | .064800 |

Every tested entry is allowed. For example, marginals on a
three-two cut can assign probabilities $`1/v,1/w`$ to the chosen
endpoints and positive remaining mass to the other labels.
These lists test a pointwise inequality. No claim is made about
the total yield of a preparation that can realize an entry.

The [exact checker](../checks/twenty.py) gives
$`\sum_L \xi_L D_{L1}\le .999962`$ and
$`\sum_L \xi_L D_{L2}\le .999964`$.
Therefore $`\sum_L\xi_L\int K_L\,d\mu\le B`$ independently of
the choice of $`\alpha`$.

For $`j=2,\ldots,7`$, set $`x_j=j/25`$ and take weights
$`\eta_j=(159326,203127,280526,209359,118390,29272)/10^6`$
in order. These sum to one. At each $`j`$ mix the scalar test
at $`x_j,-x_j`$ with probabilities $`1/(1+e^{x_j})`$ and
$`e^{x_j}/(1+e^{x_j})`$. This cancels the term with $`\lambda`$
exactly. Evenness of $`F`$ gives

```math
 c\le \sum_j\eta_j x_j\tanh(x_j/2)
      +\sum_j\eta_j\mathop{\mathrm{sech}}\nolimits(x_j/2) F(x_j).
```

The first sum is at most .014261. The second is at most $`3B`$.

## Continuous frequency check

The final inequality follows by integrating this pointwise bound
with $`s=\theta/25`$ and nonnegative coefficients $`b_j`$
given by the sparse integer table `HELP` divided by $`10^6`$
in the checker.

```math
 \sum_j\eta_j\mathop{\mathrm{sech}}\nolimits(x_j/2)\cos(js)
       +\sum_j b_j\cos(js)
 \le 3\sum_L \xi_L K_L(\theta).
```

The added terms integrate to $`\sum_j b_j F(j/25)\ge0`$.
They permit a sharper test of oscillating functions than
pointwise comparison without using the required sign of $`F`$.
Combining the bounds proves $`c-3B\le .014261`$.

All multiplicities in the lists are even. With
$`u=(1+\cos s)/2`$, each $`\cos(js)`$ is the real part
of $`(\sqrt u+\sqrt{-1}\sqrt{1-u})^{2j}`$.
The checker expands these polynomials directly by the binomial
theorem. It bounds $`2t/(1+t)^2`$ upward so that the nonnegative
angular factors on the right are bounded below. It encloses the
hyperbolic secants and pays the absolute coefficient errors
uniformly using $`|\cos(js)|\le1`$.
The resulting lower polynomial for right minus left has degree
130. Integer Bernstein subdivision proves positivity on all of
$`[0,1]`$ in 22 accepted intervals.

Run `python3 -BS checks/twenty.py` from the repository root. The
[other controls](../checks/three_controls.py) include the simpler
failure of reusing the unchanged 21-flag parameters at 20.
