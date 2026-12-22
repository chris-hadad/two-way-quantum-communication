# Pricing a change in the preparation

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

We bound the [early and late optima](moving-support.md) for the
same compulsory bit. Alice can choose any law on the 100 pair
words. She has 64 joint separating replies at each word. Under
early choice the reply cannot depend on the bit. The bit is
still in the transcript when the remaining entropy is counted.

## A joint optimization

Here is a method for extracting necessary properties of **all**
optimizers. For arbitrary positive weights $`w_A`$ ask for the
maximum

```math
                  V_w=\max_{\pi,q}\{Y+𝔼_\pi\ln w_A\},
             \qquad Y=H(X\mid E,S,R).
```

The extra term lets us test where the input places probability.
Only Y counts towards the yield. Write z for a probability distribution on attainable
$`s,r,e`$ rows and use positive entries initially. Put $`h=4b_s(x)`$
in the formulas below. At fixed A group terms by s for late,
or put both signals together in one group for early. In group g
ignore zero h, set $`k_g=\sum_{(s,x)\in g} h`$, and skip empty
groups. For each separating r put

```math
 U_{Agr}=\prod_{(s,x)\in g}(4z_{s,r,e}/h)^{h/k_g},
 \quad W_{Ag}=\sum_{r} U_{Agr},\quad
 T_A=\prod_g W_{Ag}^{k_g/16},\qquad
 F_w=4\sum_A w_A T_A .
```

The e in a term is always the opposite corner. Then

```math
          \ln F_w(z)\le V_w=\ln\max_{z'} F_w(z')
             \le \ln\max_j \partial_j F_w(z).                 \quad\text{(1)}
```

To see this, let P be the full physical history law and p its row
marginal on the loss, answer and reply.
Subtracting $`D(p\Vert z)`$ replaces Y by
$`H(P)+𝔼_P\ln z`$ since x and e determine A.
The maximization over each common reply is the finite entropy
variational formula. It gives law $`U_{Agr}/W_{Ag}`$, with the
same choice at every first answer for early, including unused
answers. In the late case fill a dormant group with any legal law.
The analogous maximization over $`\pi`$ uses weights $`w_A T_A`$.
Thus the maximum with the subtraction is $`\ln F_w`$.
Choose $`z=p`$ or a positive approximation for equality after
maximizing. Weighted geometric means are concave and increasing
in their arguments. All functions extend continuously to the closed
simplex. Homogeneity makes the tangent linear with no intercept,
giving the last bound. The contribution to the derivative at
$`j=(s,r,e)`$ from an occurrence of h is

```math
                   \frac{w_A T_A h U_{Agr}}{4z_j W_{Ag}}.
```

The entropy maximizations and the tangent use **one** preparation
for both signs. Reoptimizing it separately per sign loses the bound.

For a set B of pair words put $`w_A=\rho`$ on B and one elsewhere.
If $`Y\ge V_1-\epsilon`$, an upper certificate U for $`V_w`$
and a lower certificate D for $`V_1`$ give

```math
 \pi(B)\ln\rho \le U-D+\epsilon .                            \quad\text{(2)}
```

Thus two small changes of opposite sign can enclose the mass
even when several global optima have identical yield. For the first
edge outside the crossing use $`\rho=1\pm10^{-6}`$. For the second
edge use $`\rho=1.01`$. The three upper values, in that order
minus, plus and second, are 1.71166987918838, 1.71167041980838
and 1.71167014949796. The [integer calculation](../checks/short-bank/optimize.py)
uses the unrounded bounds. In particular none of the late maximizers
can stay on the old crossing support. The small upper bound for
the second exception does not prove its mass is zero.

## Moving all 25 probabilities independently

For **any** bit within .009 of [this table](moving-support.md) entry by entry
the optimized late rate remains below silence. Within .0005 the
late improvement over optimized early remains greater than .0029
nats per pair. This includes tables taking 25 distinct values,
with no class, symmetry or factorization constraint.

Keep the physical preparation and replies fixed. The total
variation distance of the two full history distributions is at most
the maximum absolute probability change d, since the kernels after
a given answer are identical. Decompose the distributions into
their common part and two remainders of mass $`t\le d`$.
Introducing the common-part indicator costs at most $`h_2(t)`$
in binary entropy with natural logarithms. The conditional entropy
on any remainder is at most $`\ln16`$, since the two losses leave
at most 16 choices. Thus at either timing the absolute change
is at most $`h_2(d)+d\ln16`$ for the stated d. The same uniform
comparison holds after optimizing the strategies. At .009 the
cost is below .076307453, and at .0005 below .005686621.

## Reproduction

The [short-bank checks](../checks/README.md#short-bank) include
[the optimizer](../checks/short-bank/optimize.py) and its
[weights](../checks/short-bank/weights.json). This part uses
only standard Python. Each nonzero
weight string n.k denotes $`n\cdot10^k`$ as integers. Entries are
in order of first appearance of row types for s, r, e in that nested
order, starting at zero, using singleton cuts before two-name cuts
and lexicographic order within each size. At each position the type
is the sorted list of the five triples of name class, membership in
the chosen cut side and equality to the loss. Classes at the first
site are 0, 1 and L, and at the second are C,L. There are 750 pairs
of types including the answer. Setting equal trial weights within
a type restricts no competing strategy.

The pilot iterated the physical marginal update from uniform,
floored very small proposals, and restarted signed optimizations
from the unweighted result. These iterations are only a search for z.
In (1) use the integer z in the file, dividing the resulting lower
expression by its mass before taking a log. The gradient has degree
zero. For each geometric mean bound the root by adjacent integers,
checking powers against the exact rational product. The upper
inner sum adds 64, one per possible cut. Use the upper outer and
inner roots and lower inner sum for each nonnegative derivative
contribution. Round each up at scale $`10^{80}`$. The sum times
the weights also checks the direction against the upper bound on
$`F_w`$. There are 28,672 positive oriented slots on 9,640 attainable
rows. No inactive term is used to form a logarithm or divisor.
For logarithms reduce by powers of two to $`[1,2]`$, then use
the odd atanh series through degree 63 with argument at most
$`1/3`$. Each omitted tail is below $`10^{-31}`$. Up to 500
reduced evaluations with 32 downward roundings in each fit in
the $`10^{-27}`$ allowance.
