# A continuous test when the eigenvectors mix all sites

[Research home](../README.md) · [Amplitude damping](README.md) · [Three survivors and one return message](../contents.md#three-survivors-and-one-return-message) · [Checks](../checks/README.md)

The [endpoint calculation](rotation.md) also gives a
necessary inequality on **any** finite local protocol
on $`n\ge2`$ successes with this score. The cost below
can be very high. A simple use is to exclude perturbations
of the previously allowed receiver measurements even when
there are no exact zero entries left.

Use the same rule combining terminal Alice responses into
a success and a failure when Bob's cumulative map remains
fixed. At one success let the cumulative effects be
$`F^*F`$ at Alice and $`G`$ at Bob. Take **any**
decomposition

```math
G=\sum_{x\in[5]^n} b_x |v_x\rangle\langle v_x|,
          \qquad b_x\ge0,\quad \|v_x\|=1 .
```

Zero weights may be padded. The vectors need not be
orthogonal. The map with rows $`\sqrt{b_x}\langle v_x|`$
is isometric to Bob's map on its output support since the
two have identical Grams. Read the row index $`X`$ only in
the proof. Use $`J,D,p,\tau,V`$ in the sense of
[the trace calculation](rotation.md#a-trace-calculation-without-a-common-basis).
For an entangled $`v_x`$ use the full contraction $`V_{v_x}`$
from all losses to all occupied labels. It depends
antilinearly on $`v_x`$. Define

```math
c_x=\|V_{v_x}\|_\infty^2,\qquad
           q_x=b_x/\sum b_x,\qquad P_x=\Pr(X=x).
```

Every $`c_x`$ is positive, since the original hit tensor
has full receiver marginal rank. With this measurement
the first two bounds of the endpoint proof still hold.
Conditioning Alice on $`x`$ now gives domination by
$`c_x b_x FF^*/(20^n pP_x)`$. Therefore

```math
J\le\ln\frac{\tau}{20^n p}
            +\sum_x P_x\ln\,c_x-D_{\mathrm{KL}}(P\Vert q) .
\quad\text{(1)}
```

This follows by averaging the cost against the normalized
$`FF^*`$, dropping the divergence of the average. One may
retain that nonnegative subtraction as well.

Choose a five-outcome orthonormal loss basis at each
coordinate, possibly depending on **previous** $`X`$
labels. On a prefix write $`u`$ for the probability of
equality of the next two labels and $`t`$ for the probability
under their product marginals. Classical relative entropy
bounds their mutual information below by the binary
divergence $`d(u\Vert t)`$. In the proof of the five-symbol
bound replace $`t\le I`$ by

```math
t\le I+\gamma(u),\qquad
     \gamma(u)=\max_{0\le z\le1}[z-d(u\Vert z)]
              =\sqrt u-d(u\Vert\sqrt u).
```

Indeed the derivative in $`z`$ has the sign of $`u-z^2`$.
Take continuous limits at the endpoints. Also
$`0\le\gamma(u)\le h(u)+u`$ since
$`d(u\Vert z)\ge (1-u)z-h(u)`$.
The same quantum chain bound now costs an additional
$`18\sum_i𝔼\gamma(u_i)`$ on that branch.
All measurements of the loss are mathematical tests.

Let $`B`$ here denote the total information difference from (1) in
[the reply requirement](rotation.md), in nats.
If the reverse score reaches the physical threshold,
then for **every** such choice of decompositions and
proof bases, summing over retained reports $`s`$,

```math
B+\sum_s p_s\left\{16\left(\sum_x P_x\ln\,c_x-D_{\mathrm{KL}}(P\Vert q)\right)
              +18\sum_i𝔼\gamma(u_i)\right\} > .019772n .
\quad\text{(2)}
```

This follows by inserting (1) and the new entropy charge
before the same log-sum and discard steps. All conditional
quantities inside braces are on branch $`s`$. Purely
statistical tests on dephased input labels do not determine
these payments.

## How far a small change can go

For $`n=3`$, suppose at every retained report all positive
rows can be phased to within Euclidean distance .0006
of the corresponding vectors in **one** allowed sequential
basis for that report. There is no exact support or
orthogonality requirement on the perturbed rows.
Then a single joint Bob intervention still cannot win,
for arbitrary initial Alice and arbitrary terminal
Alice response and rejection. A missing singular
direction simply receives weight zero.

Indeed the contraction of the difference has norm at
most $`(8/5)^{3/2}(.0006)`$ by the [tensor bound](rotation.md#what-a-more-general-measurement-has-to-change).
Thus $`\ln\,c_x\le2(8/5)^{3/2}(.0006)`$. Use the
unperturbed excluded loss modes. Projecting onto
equality at even one specified coordinate kills
the ideal row. The unnormalized collision probability
at that label on the actual branch is at most

```math
b_x\mathop{\mathrm{Tr}}\nolimits(F^*F)(8/5)^3(.0006)^2/8000
```

by the squared norm bound and the physical amplitude.
Sum over retained rows and branches. The full trace
sum is at most $`50^3`$ by completeness. Thus each
mean collision probability, counting failures as zero,
is at most $`z=64(.0006)^2`$. Binary entropy concavity
and monotonicity up to one half give a charge per
success of at most

```math
\tfrac{32}3 (8/5)^{3/2}(.0006)+18[h(z)+z] < .01822 < .019772 .
```

At one receiver intervention $`B=0`$, a contradiction.
This neighborhood is quantitative but small. The
factor $`4^n`$ from the total trace prevents reading it
as a fixed radius at growing length.

Run `python3 -B checks/continuous.py` with NumPy. The
[check](../checks/continuous.py) treats complete measurements with
genuinely entangled directions and singular effects.
It rechecks the numerical margin with rational bounds
and challenges the small-change test with much larger
rotations. A positive right-hand allowance by itself
gives no lower rate.
