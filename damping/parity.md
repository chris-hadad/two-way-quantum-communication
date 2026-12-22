# How a parity measurement increases the half-survival rate

[Research home](../README.md) · [Amplitude damping](README.md) · [Damping rates and assisted operations](../contents.md#damping-rates-and-assisted-operations) · [Checks](../checks/README.md#damping-at-half-survival)

[Compare with the later 180- and 480-site constructions](half-survival.md) · [Run the 252-use check](../checks/README.md#damping-at-half-survival)

**12 December 2026.** The two-way entanglement generation rate of
qubit amplitude damping at survival $`1/2`$ is at least
**0.3063014185 ebits per physical use**. The [ordinary 252-site
certificate](partitions.md#a-finite-rate-certificate) gives 0.3050207852. The
[comparison upper bound](https://arxiv.org/html/2611.29650v1) is $`\log_2(5/4)`$. No statement about the high-loss coefficient
follows from this gain.

The key step is to announce the side of a loss while retaining two
coherent alternatives for the original occupancy. For a block of
twelve sites with four initial excitations and three survivors the
yield rises from the best ordinary cut value $`\log_2 45`$ to
$`\log_2 48`$ bits. This sector can occur inside the larger code. This direct rate is independent of the general channel proof.
It requires no initial Bell pairs.

## Physical state and measurements

Use log base two. Alice entangles her label $`S`$ uniformly with
the corresponding weight-$`k`$ basis word on $`n`$ qubits. Apply
$`\mathop{\mathrm{diag}}\nolimits(1,1/\sqrt2)`$ or
$`|0\rangle\langle1|/\sqrt2`$ at each transmitted site, recording
all losses in the environment. Bob reads his total survivor count
$`q`$. Its probability is $`\binom kq/2^k`$, and the normalized
purification is

```math
 \frac{1}{\sqrt{\binom nk\binom kq}}
 \sum_{\substack{|S|=k,\ X\subseteq S\\|X|=q}}
 |S\rangle_A |X\rangle_B |S\setminus X\rangle_E .
```

Write this resource as $`T(n,k,q)`$
after tracing the environment. Count every total, including zero.
The new leaves use exactly one loss, $`q=k-1`$. Exchange the
laboratories and complement both strings if desired, replacing
$`(n,k,q)`$ by $`(n,n-q,n-k)`$.

To announce a subset $`D`$ of size $`d`$ with a chosen occupancy
law $`w_i`$, Alice uses one diagonal operator per set $`D`$, with
entry at $`S`$

```math
 \sqrt{\frac{w_i}{\binom ki\binom{n-k}{d-i}}},\qquad i=|S\cap D|.
```

Only feasible $`i`$ receive positive weight. For any $`S`$ the
denominator counts compatible sets, so these operators are complete.
There is no measured intermediate $`i`$. Conditional on $`D`$,
the weights are still $`w_i`$ and all words at each occupancy
have equal positive amplitude. The one loss is uniform on the
$`k`$ occupied sites. Later choices apply the same rule to the
current group, branching coherently on the local total.
Implement each announced outcome with a single Kraus operator.
Uncompute any temporary local counts. Measuring the count first
and forgetting its value would dephase the alternatives.

All public transcript rates below refer to the full state kept by
the parties. In a branch with a coherent index $`u`$, suppose the
corresponding local weight spaces are mutually orthogonal on both
sides. At each index the remaining strings are uniform within the
prescribed counts. If the conditional loss distribution is the same
for each $`u`$, reverse hashing gives

```math
 \begin{gathered}
 S(A)-S(AB) \\
 = H(u)+\sum_u p_u\,[S(A\mid u)-S(E\mid u)] .
 \end{gathered}
```

Indeed each two of the three original labels determine the third,
so the sender and environment marginals are diagonal, and
$`S(AB)=S(E)`$ by purity. Thus the environment does not incur
the index entropy. Reading or dephasing $`u`$ removes that bonus
from this calculation. [Hashing](https://arxiv.org/pdf/quant-ph/0306078) and pure-state
concentration apply on repeated
independent blocks, grouped by public transcript. If a signed
rate is negative, discarding attains at least that value.

## Four excitations

Put $`f=n-d`$, with $`4\le d\le f`$. For a side of size $`x`$
with opposite size $`y`$, set

```math
 \begin{gathered}
 r=\lfloor x/2\rfloor,\quad s=x-r, \\
 t(x,y)=\frac{(r-1)(s-1)}{4\binom y2}.
 \end{gathered}
```

Use the subset operator with relative weights $`t(f,d),2,t(d,f)`$
on $`i=0,2,4`$. Bob reports the parity of his count in $`D`$.
Exactly one side has odd survivor count. It bears the loss because
both original counts are even. Call it $`H`$, of size $`x`$.
The initial occupations of $`H`$ are now two or four with relative
weights $`1,t(x,y)`$. The common allocation puts the loss on
each side with probability $`1/2`$. The other allocations put it
on their occupied side with certainty.

Alice announces a size-$`r`$ subset of $`H`$ bearing exactly half
its occupations. Bob announces which of these two subgroups has
fewer survivors. Each has loss probability $`1/2`$ under both
alternatives, even for unequal sizes. The subset itself is uniform
under each alternative by permutation symmetry. For the fixed
transcript the lost site is uniform in the announced lossy
subgroup, whatever the allocation. The two alternatives give
orthogonal local counts on both sides.

With two in $`H`$ the opposite side supplies a pure dimension
$`\binom y2`$ and the healthy subgroup supplies its size. The
lossy subgroup gives signed reverse rate zero. With four in
$`H`$ the opposite side has dimension one. The healthy subgroup
of size $`s`$ supplies $`\binom s2`$ while the lossy subgroup
of size $`r`$ gives signed rate
$`\log[\binom{r}{2}/r]`$, and vice versa. Averaging the two loss
directions gives the signed rates

```math
 \begin{gathered}
 M=\tfrac12\log(rs)+\log\binom y2, \\
 R=\tfrac12\log(rs)+\log\frac{(r-1)(s-1)}4 .
 \end{gathered}
```

In particular $`t=2^{R-M}`$. Reverse hash the whole branch,
retaining the occupancy coherence. Its yield averaged over the
subgroup announcement is

```math
 \begin{gathered}
 V(x,y)=\frac{M+tR}{1+t}+h_2\left(\frac{t}{1+t}\right)
       \\
 = M+\log(1+t).
 \end{gathered}
```

Take the weighted average of $`V(d,f)`$ and $`V(f,d)`$ with
weights $`1+t(d,f)`$ and $`1+t(f,d)`$. These ratios are convenient
achievable choices. Global optimality of the weights for unequal
sizes is open.

**Twelve sites.** For $`d=f=6`$, $`r=s=3`$, the initial probabilities on
$`0,2,4`$ are $`1/32,15/16,1/32`$. The conditional probability of four
in $`H`$ is $`1/16`$. Both allocations have a
healthy triple of dimension three and zero signed rate on the
lossy triple. Consequently the answer is
$`\log 3+(15/16)\log15+h_2(1/16)=\log48`$. Equivalently, the
receiver's message leaves 135 possibilities on Alice's side from
the common allocation and nine more from the rare allocation.
Their probabilities per word agree. Dividing by three equally
likely loss sites gives $`144/3=48`$. Measuring the allocation
first loses $`h_2(1/16)`$ bits from the signed hashing calculation.
The best ordinary 2+2 cut followed by a transversal in the lossy
half gives $`\log 45`$.

## Three excitations

Take $`d\ge3,\ f=n-d\ge2`$. Set weights $`1-p,p`$ on 1 and 3
in $`D`$. Bob reports parity of his count there.

* Odd parity means one initial excitation in $`D`$ and no loss
  there, of probability $`2(1-p)/3`$. Keep dimension $`d`$.
  In the complement Alice announces a balanced division carrying
  one occupation per group. Bob tells the surviving group. The
  lost one factors out, and the other gives on average
  $`\tfrac12\log(\lfloor f/2\rfloor\lceil f/2\rceil)`$.
* Even parity means a loss in $`D`$, with masses $`a=(1-p)/3`$
  and $`p`$ for the two alternatives. The environment is uniform
  on $`D`$ for both. Their signed reverse rates are
  $`\log\binom f2`$ and $`\log[\binom d3/d]`$.
  Reverse hash the whole conditional state, gaining the binary
  entropy of the posterior occupancy in addition.

Writing $`B(a,b)=(a+b)h_2(b/(a+b))`$, a lower bound on the total yield is

```math
 \begin{gathered}
 a\left[\log\binom f2+2\log d+
 \log(\lfloor f/2\rfloor\lceil f/2\rceil)\right]
 \\
 +p\log\frac{\binom d3}{d}+B(a,p).
 \end{gathered}
```

The certificate tries $`p=j/200`$ for $`j=1,\ldots,10`$.

## Eight sites and the final guessed position

This option improves slightly on reverse hashing at $`n=8,k=4`$.
Use the four-excitation scheme with equal halves, but weights
$`p/2,1-p,p/2`$ for $`p=1/23`$. After Bob reports the lossy
pair, the common alternative has a pure dimension
$`\binom42\cdot2=12`$ in the two healthy parts and Alice holds
the single lost position in the pair. In the rare alternative
both healthy parts have dimension one and Bob holds the position
as the pair's unique zero. This is a remaining correlation with
the environment, so the two healthy dimensions alone do not
justify adding a binary entropy.

Bob announces that zero on the rare alternative. On the common
one he announces a uniform position in the pair, using one
diagonal operator per announced position. Alice reports whether
the position is occupied in her string. A yes occurs always
on the rare alternative and half the time on the common one.
The true loss position then equals the reported one on both.
A no identifies the common alternative and the other position
as the loss. In every transcript there is just one environment
record and the two parties have a pure state. On yes the
common terms are uniform on 12 Schmidt labels and the rare term
uses a disjoint label. On no the 12 dimensions survive intact.
The net concentration yield, with both answers counted, is

```math
 \begin{gathered}
 (1-p)\log12+B((1-p)/2,p)\\
 =3.64499900954\ldots .
 \end{gathered}
```

Swapping the owner who reports the true position instead gives
$`3.5794945\ldots`$ at this $`p`$, below the ordinary optimum
$`\log12`$. Dephasing the alternatives gives $`3.4290945\ldots`$.
At eight original uses the one-loss branch has probability
$`4/16`$, so this replacement alone adds $`0.00187614\ldots`$
ebits per use against the same eight-use conventional code.
This latter difference is specific to that block.

## Comparators and integer certificate

The conventional comparator uses arbitrary binary fixed-occupancy
cuts, either exchange orientation at every node, ordinary hashing
in either direction and discard. It credits the sum of the child
yields. The [small checker](../checks/eight.py) enumerates every such
split at one loss through its two named roots. Each yield is a
linear combination of logarithms of the primes through 11 with
rational coefficients. Exact vector equality detects ties. Other
decisions require disjoint rational intervals obtained by the
series for $`\ln[(1+z)/(1-z)]`$ at $`0\le z\le1/3`$, bounding
the tail by a geometric series. This verifies optimality of
$`\log12`$ and $`\log45`$ in the stated comparison. The checker
also includes discarding an unoccupied site by a uniform compatible
subset measurement in either orientation. Repetition covers every
cut with a zero-occupancy child.

For the larger certificate start with $`n=252,k=97`$. Above size
72, follow the exact [original policy](../checks/cuts-252.txt.xz)
and use hashing or discard for unlisted states. At size at most 72,
optimize the ordinary binary cuts and both hashing directions
with the new leaves available. At any one-loss state also try
the appropriate new leaf in either orientation. For example the
state may arrive with $`k=n-3`$ and become a four-excitation state
after exchange. The public count and the fixed policy specify
the choice before any filtering.

For a split with $`i`$ of $`k`$ occupations in a group of size
$`i+\ell`$, and $`c=k-q`$ losses, the two child yields are
averaged with
$`\binom it\binom{k-i}{c-t}/\binom kc`$ for every feasible
left loss count $`t`$. The new code retains the same integer lower
logarithms, shifting signed ratios by an exact power of two
first. All leaf weights are rational. Each recurrence rounds
down in units of $`2^{-48}`$ bits. Finally average with
$`\binom{97}q/2^{97}`$ and divide by 252. Repetition and
typical-frequency slack permit a fixed output rate with vanishing
error. All uses and all transcripts, including those discarded,
are in the denominator.

## Checking the number

From the repository root run `python3 -BS checks/parity.py`.
[The recurrence](../checks/parity.py) counts all feasible survivor
assignments, equivalent to counting losses in the formula above.
It tries both orientations up to size 72, using both positive
occupied counts and the symmetry of the two children. Equal
integer scores may be resolved arbitrarily. The integer numerator is
3442697943788660178497611000192822172070033692 over
$`252\cdot 2^{145}`$. This gives at least 0.306301418524 ebits per use.
The matched comparison has the same reoptimization limit with
the new options disabled. It gives 0.305020785266 ebits per use.
To recompute that baseline alone, run
`python3 -BS checks/parity.py --ordinary`. These are achievable lower
estimates for the specified menus. Their difference does not bound
the improvement over an unknown optimal code.

[The eight-site enumeration](../checks/eight.py) checks 84,000
weighted paths and 6,720 public transcripts, along with the reversed
guess control. [The remaining examples](../checks/histories.py)
enumerate words and loss positions, fixing the reported sets by
symmetry and restoring their multiplicities. Seven cases, including
unequal group sizes, check the occupation entropies against the
analytic leaves to within $`10^{-12}`$ bits with a separate logarithm
calculation. In every case recording the occupation damages the
coherent contribution. All the required data and code are in
[the replay](../checks/README.md).
