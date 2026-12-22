# A preparation that costs arbitrarily little at the first test

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

The preparation in [the six-signal example](sharing.md) already
excludes three rails. But even the **full** survivor entropy at
that point has a serious limitation. For the original order
of messages there is **no loss in the supremal asymptotic
crossing rate** if we require

```math
\frac{D(P_X\Vert{\mathrm{uniform}})}{n}\ \longrightarrow\ 0
```

on **each** public preparation as the number of successes $`n`$
grows. One can simultaneously make every sufficiently small
fraction of the survivor coordinates exactly uniform jointly.
Here the fraction can depend on the fixed protocol being
reproduced. There are no idle axes, postselected codebooks,
loss measurements or extra rounds.

In particular the tiny gains from the shared triples can survive
this test. The new receiver likelihood uses a global decision on
his survivors. It need not remain a sum of triples or factor into
fixed sign channels. The same hidden choice is decodable from
the losses in the proof. This is why the construction alone
cannot turn a subthreshold protocol into a win.

## A whole protocol as the input

Take any fixed $`k`$-axis experiment from the [physical model](sharing.md#physical-order-and-exact-score).
It suffices to use one announced word law $`p`$. Different initial
outcomes can be optimized separately and any one law can be
prepared by the full permutation orbit. Complete any discards
with crossing cuts, increasing the possible yield. Use finite
alphabets. Let $`q`$ be the distribution of the complete survivor
word in $`𝐅_5^k`$. Write $`D=k\ln5-H(q)`$ in nats, and $`Y`$
for the optimum continuation $`H(X|E,S,R)`$ after the specified
reports. If $`D`$ vanishes, repeating the experiment is sufficient.
Suppose $`D>0`$.

Repeat the $`k`$-axis preparation $`N`$ times. Use $`n=kN`$. Choose a
linear space $`C`$ in $`𝐅_5^n`$ of dimension $`\ell`$ and use a
uniform hidden translation $`Z`$ in $`C`$, simultaneously shifting the
site labels on both ends of every pair. Concretely Alice
prepares the word law

```math
p'(a)=5^{-\ell}\sum_{z\in C} p^{\otimes N}(a-z)
```

by the public permutation instrument. The minus sign on a
pair translates both its endpoints. The preparation does not read $`z`$.
In these public coordinates $`X`$ has law $`Z+V`$ where $`V`$ has
distribution $`q^{\otimes N}`$, independent of $`Z`$. $`E`$ has the same
marginal channel from $`Z`$, since orientations are fair. The
two noise words need not be independent of one another.

## Choosing the translations

Take $`\epsilon>0`$ with $`2\epsilon < D`$ and
$`\ell =\lfloor N(D-2\epsilon)/\ln5\rfloor`$. At each coset of $`C`$ fix
a minimum self-information representative for the noise,
breaking ties once. Bob's mathematical decoder $`\widehat Z(x)`$
subtracts this representative from $`x`$. Its error probability is
the same at every translation. Choose a uniformly random linear subspace of
dimension $`\ell`$. This is a [linear coding argument](../REFERENCES.md#overlapping-tests-and-preparation). For any nonzero difference $`w`$,

```math
\Pr(w\in C)=\frac{5^\ell -1}{5^n-1}\le5^{\ell -n}.
```

The set of noise words with self-information at most
$`N(H(q)+\epsilon)`$ has size at most $`\exp(N(H(q)+\epsilon))`$.
When the true noise lies there, any wrong decision requires
a collision with another member in its coset. The expected
error over spaces is therefore at most

```math
\begin{aligned}
 e_N={}&\Pr[-\ln q^{\otimes N}(V)>N(H(q)+\epsilon)]\\
      &+e^{-N\epsilon}.
\end{aligned}
```

Use Chebyshev with the one-block variance divided by
$`N\epsilon^2`$, or a bounded-sum tail on the positive support.
Zero noise probabilities cause no exception.

Choose $`0 < \delta < 1/2`$ so
$`h_{\mathrm{nat}}(\delta)+\delta\ln4 < (D-2\epsilon)/k`$,
where $`h_{\mathrm{nat}}`$ is binary entropy in nats. The probability of any
nonzero dual codeword with at most $`\delta n`$ nonzero entries
is bounded by

```math
\begin{aligned}
 &5^{-\ell}\sum_{j=1}^{\lfloor\delta n\rfloor}\binom nj4^j\\
 &\quad\le5^{-\ell}\exp[n(h_{\mathrm{nat}}(\delta)+\delta\ln4)] .
\end{aligned}
```

The inequality follows from the binomial probabilities at
$`\delta`$ on that weight interval. The bound tends to zero.
Thus some fixed $`C`$ avoids those dual words and has decoding
error $`e\le2e_N`$ for large $`N`$. Its projection on every such
subset is surjective, since a proper linear image would
have a nonzero annihilator. Adding a uniform codeword makes
the marginal on that subset exactly uniform, at **every**
preparation outcome. In particular one cannot detect this
preparation by checking a fixed number of axes.

Conditioning on the decoder-error bit costs
$`h_{\mathrm{nat}}(e)`$. Paying at most $`\ln|C|`$ on error
then gives Fano's bound $`H(Z|X)\le h_{\mathrm{nat}}(e)+e \ell \ln5`$. Therefore

```math
\begin{aligned}
 D(P_X\Vert U_n) &= ND-\ell\ln5+H(Z|X)\\
 &\le 2N\epsilon+\ln5\\
 &\quad +h_{\mathrm{nat}}(e)+e \ell\ln5 .
\end{aligned} \quad\text{(1)}
```

Taking $`\epsilon=N^{-1/4}`$ eventually works with a fixed
sufficiently small $`\delta`$. This establishes vanishing cost
**per signal**. It does not give vanishing total cost or
total variation. In fact (1)'s equality gives a lower bound
of $`2N\epsilon`$ on the total cost.

## Implementing the hidden choice

Bob uses the original product report likelihood on the word
$`x-\widehat Z(x)`$. At every $`x`$ its sum over reports is one.
Use a single positive square root per actual report. Bob
**does not** measure or send the decoded translation. He can
calculate the likelihood coherently and uncompute his work
registers. In her reply Alice includes $`z`$ with probability

```math
\frac{5^{-\ell}p^{\otimes N}(a-z)}{p'(a)} ,
```

then uses the original reply law on $`a-z`$ at the received
report. Translate each reported cut back by $`z`$. These choices
form one diagonal instrument, complete at each word for every
report, even if the decoder made a mistake. Use arbitrary
crossings on prior zeros. The denominator is independent of
the report. The expression is a factorization of pre-likelihood
weights, not a claim that Alice sees the actual posterior of
an earlier measurement of $`z`$. At each fixed loss, Bob's final
side readout and Alice's extraction work exactly as before.

Compare the resulting **squared-amplitude** law to the ideal
one with $`z`$ supplied for Bob's first operation and included in
the final transcript. The laws agree on the word, orientations
and mathematical $`z`$ before the report, and have identical later
kernels on correct decoding. Couple them to agree with probability
at least $`1-e`$. For any two such laws the conditional entropies
of a variable on $`5^n`$ symbols differ by at most
$`h_{\mathrm{nat}}(e)+en\ln5`$ for small $`e`$. Indeed condition on
the mismatch flag, keep the common successful part and bound
the other entropy by its log alphabet size. The exact entropy
formula makes this a rate comparison without a claim about
simulating an unknown quantum input in trace norm. The yield
per group therefore lies within that error of $`NY`$. This
proves the assertion after dividing by $`n`$. For the supremum
over base protocols use a diagonal sequence of these finite
constructions, without asserting a uniform marginal fraction
as $`k`$ changes.

The reliability argument still takes large independent banks
at fixed survival for each finite group. If decoding errors
occur those leaves are included in the entropy computation.
The final concentration error can be sent to zero independently,
as in [the physical comparison](sharing.md#physical-rates). The
code is fixed by existence, with a finite exhaustive construction
available. It can require exponential space and time. Classical
communication is free. The extra index uses at most
$`\lceil \ell \log_2 5\rceil`$ bits in the reply. No extra ebits are
borrowed.

## Where the cost returns

Keeping $`z`$ in the reply actually gives
$`Y_{\mathrm{new}}\le n\ln(5/2)-ND`$ by applying the initial
information upper bound at fixed $`z`$ in the joint law.
Conditioned on $`z`$, Bob simply uses a particular channel from
$`X`$, even on errors, and Alice's subsequent cuts are legal.
This also explains why it is safe to analyze that ordering
in the proof even though $`z`$ was hidden physically.

What if she sends only the translated cuts? Sum her compatible
probabilities over $`z`$ before taking their square roots. In the
entropy law this removes $`z`$ from the conditioning. The gain
from doing so is at most $`H(Z|E)`$, which is bounded by
$`h_{\mathrm{nat}}(e)+e \ell \ln5`$ because the complementary word
has the very same decoder guarantee. Thus even the merged
reply preserves the original rate in the limit. This
upper argument never uses the loss register in either lab.
A different initial source, receiver likelihood or response
can change the conclusion.

[The finite check](../checks/hiding.py) gives explicit scales. For the
six-signal distribution $`D`$ is between 0.056743 and 0.056744
nats per six. Use $`N=10^{10}`$, $`\epsilon=0.001`$,
$`\delta=1/2000`$. Self-information per six is below 12 nats.
The Hoeffding exponent is above 138, the collision exponent
above 138 as well, and the dual union bound below one half.
Thus there exists a code with $`e < 10^{-58}`$, every set of
30 million sites uniform, and the full initial cost below
0.000334 nats per site. The entropy error is below $`10^{-45}`$
nats per entire group. The gain of either six-signal example
still exceeds $`1.04\cdot10^{-14}`$ bits per six, well below
the freely tuned disjoint comparison. No code of that size
was instantiated. A three-axis repetition code with the
fixed small side 34 and a noisy first-site test checks
the original probabilities, including 300 null words,
decoder error $`45/64`$ and variation $`167/1728`$ from the
ideal joint law. The very high error is intentional.

The [flat-law analysis](flat.md) addresses the
stronger requirement of exact uniformity on **all** coordinates
at once. The limits in that analysis are different.
