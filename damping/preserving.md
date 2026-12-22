# A third exact comparison on the same output

[Research home](../README.md) · [Amplitude damping](README.md) · [After a public bit](../contents.md#after-a-public-bit) · [Checks](../checks/README.md)

A global channel can be required to take every separable input
of the two laboratories to a separable output. No such requirement
is imposed here after extension by local identities on other systems.
Call this the **non-entangling** class. Every channel admitting a
complete product Kraus list is non-entangling. The converse is false.
This class is different from completely PPT-preserving channels.
It is useful here because the general classical information ceiling
can be attained exactly on the measured state, and exceeds even
the [unrestricted PPT answer](ppt.md).

Use the [uniform preparation](tight.md). For the public four- and
five-hit classes put $`r_4=8,\ r_5=32/5`$. For a string $`t`$ of
independent classes put $`r_t=\prod_i r_{t_i}`$, with probabilities
$`4/9,5/9`$. Then the exact optimal overlap for rank $`K`$ on a bank
of any length is

```math
\mathrm{𝔼}_t \min(1,r_t/K).
```

The rate is $`(12+5\log_2(32/5))/9=2.821151058\ldots`$ bits
per pair. This is the information left after the first bit.
The strict comparison with the PPT rate is certified by
$`8^4(32/5)^5>43\,750\,000`$. It is a comparison on this state,
without claiming a set inclusion between the two channel classes.

A direct product-overlap calculation gives an exact test at every rank.
The non-entangling test criterion is standard. See
[Regula, Fang, Wang and Gu, Lemma 13](https://arxiv.org/pdf/1906.01648v2#page=9)
and [Brandão and Datta, Theorem 1](https://arxiv.org/pdf/0905.2673). We never assert that
arbitrary tensor products of non-entangling channels are free.

## Product overlap with the support

On a fixed class let $`P`$ be the orthogonal projector onto the
span of the equal-amplitude loss vectors. This is smaller than
the space of all compatible basis rows used in [the decoder
comparison](signs.md). Its maximum expectation on product states
is $`1/r_i`$, and the bounds multiply for a string of classes.
It suffices to test pure products by convexity. Write
$`D_e`$ for the possible cells at a loss $`e`$. The expectation is
the squared norm of the contraction of the nonnegative tensor
with entries $`1/\sqrt{|D_e|}`$ at compatible $`(S,x,e)`$ with
the two local unit vectors. Optimize against a third unit
vector on $`e`$ to obtain the trilinear norm. Absolute values
suffice. The trilinear norm of a product of nonnegative tensors
is multiplicative even with jointly chosen vectors on each leg.
Indeed at fixed indices of the first tensor, bound the remaining
contraction by the second norm times the three slice norms. The
vectors of slice norms have norm one. Apply the first norm.
Products attain the reverse inequality.

In one half, the map sending an unordered occupied pair to
the two orders of surviving and lost site has squared trilinear
norm $`3/2`$. For unit nonnegative vectors $`x,y`$ on four sites,

```math
\sum_{i< j}(x_i y_j+x_j y_i)^2
 =1+\langle x,y\rangle^2-2\sum_i x_i^2y_i^2
 \le 3/2
```

by Cauchy. Constant vectors attain this. A copied label shared
by two legs has norm one.

On five hits separate the input vectors into their two
orientations. Let $`\alpha_h,\beta_h`$ be their nonnegative
slice norms, by majority quadrant on Alice and survivor quadrant
on Bob. Both two-vectors have norm one. On $`M`$ there are two
unordered-pair maps and two copied minority labels. The two
orientations can contribute at the same loss, so use the triangle
inequality before squaring. On $`D`$ the copied minority labels go
to Bob and the majority pairs to the loss register. The latter
distinguish the two orientations. Thus the support expectation
is at most

```math
\frac{(3/2)^2}{18}(\alpha\cdot\beta)^2
 +\frac1{16}(\alpha_0^2\beta_1^2+\alpha_1^2\beta_0^2)
 \le\frac5{32}.
```

Use $`(\alpha_0\beta_1-\alpha_1\beta_0)^2=1-(\alpha\cdot\beta)^2`$
and $`\alpha_0\alpha_1\beta_0\beta_1\le1/4`$.
On four hits the loss fixes both orientations, giving only
one unordered-pair map per term. The sum is at most
$`(3/2)\sum_{h,k}\alpha_h^2\beta_k^2/12=1/8`$.
Uniform product vectors give equality in both cases since
every occupied row has the same number of hits. This proves
the claimed support bounds.

## One operation, including the rejection outcome

Condition on the public classes, which Alice can measure without
changing the state. Test their product support projector multiplied
by $`\min(1,r_t/K)`$. Return the maximally entangled target on yes
and its normalized orthogonal complement on no, without announcing
the result of this internal test. At $`K=1`$ just prepare a product
state. Any separable input gives an isotropic output with overlap
at most $`1/K`$. These outputs are separable. Twirling pure products
by $`U\otimes\bar U`$ realizes overlaps zero and $`1/K`$ and mixing
covers the interval. The whole map on the bank is therefore
non-entangling, including with the public class flags. It has
the stated overlap on the measured input.

Conversely, on every class string the tensor product of the
[phase comparisons](ppt.md#the-upper-estimate) is separable and
dominates the conditional input divided by $`r_t`$. Testing the
target after any non-entangling channel gives overlap at most
$`r_t/K`$. This holds even if the channel ignores the class, by
feeding it that component of the mixture. Averaging proves
optimality. The same law of large numbers and type estimates as
in [the PPT proof](ppt.md#rate-and-exponent) give the rate and
the exponential limit with $`R`$ replaced by $`r`$. None of these
operations gives the original laboratories a hidden loss or
a new physical communication link.

[Return to the damping guide](README.md) ·
[Open questions](../README.md#where-to-challenge-the-argument)
