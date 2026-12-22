# What the first report must leave at eight blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#eight-tests)

[Dependent preparations ruled out at eight](hidden-parity.md) · [Numerical checks](../checks/README.md#eight-tests)

How precisely could Bob locate the surviving excitations while
still matching the leading rate of three rails? There are
390,625 survivor words on eight saved five-site blocks. In the
[ordered experiment](first-tests.md), **more than 2,330 effective
words must remain** after his first report. Here effective size
means $`\exp H(X\mid S)`$, with entropy in nats under the
actual preparation and measurement.

There is also a limit on guessing individual letters. Suppose
that, after hearing the report, we guess **two** of the five
names for each position. The best mean hit rate over the eight
positions must be **below .79939**. At any one fixed position
the hit rate must be below .89.

At the same time Bob must send a detectable signal. Test his
table on *uniform* words and score each answer with a sum of
functions of one or two letters, centered and normalized under
the uniform law. The [best mean score](eight-signal.md) must
**exceed .07383**. This test uses the entire table, including
inputs unused by the physical preparation.

These are necessary conditions. Whether any report can reach
the target at eight remains open. All the tests bound the same
deficit, so adding their lower bounds would count some of it
twice.

[Prefix bound](eight-prefixes.md) · [Sharper first term](eight-swap.md)
· [Uniform test](eight-signal.md) · [Numerical checks](../checks/README.md#eight-tests)
· [Runner](../checks/eight-tests/verify.py)

## One experiment and two extra draws

Use the [measurement and repetition rules](first-tests.md#which-measurement-is-being-tested).
For each public setting there is a single joint law $`\pi`$ on
the eight unordered pairs A. Fair independent orientations give
the survivor X and the opposite word E. Bob reports S from X,
then Alice replies R from A and S with eight separating cuts.
The weight of a history is

```math
 \pi(a)b_s(x)q_s(r\mid a)/256 .
```

Both finite kernels may be joint and stochastic. They are complete
on all inputs. The same reply law serves all orientations given
a and s. A cut can separate one name from four or two from three.
Use one positive diagonal square root per announced outcome.
Complete rejected histories with legal cuts for an upper bound.
After disclosure of the sides and recovered losses the full
Schmidt entropy credit is $`Y=H(X\mid E,S,R)`$, counting all
histories. With $`C=\ln(5/2)`$ and $`\Delta=8C-Y`$, a tie in
[either channel construction](first-tests.md#two-benchmarks) requires

```math
 \frac{Y}{8}\ge\frac56\ln3,\qquad
 \Delta\le\frac86\ln\frac{15625}{15552}<.006244 .
```

We prove the tests even at .006244 nats for the bank. Work at
one setting and then average, including the public label in all
the conditioning. The bounds on entropies and deficits are
affine before exponentiation. In the uniform test, average the
test scores using the public setting probabilities as well.

[Redraw W](first-tests.md#a-second-survivor-at-the-same-loss)
independently from the conditional law of X at the **same whole
E,S,R**. Put $`B_i=\{W_i,E_i\}`$. Next draw Z by fresh independent
fair choices from the pairs B. Neither draw is a physical step.
The laws of $`(B,W,S,R)`$ and $`(A,X,S,R)`$ agree. In particular
Z has marginal law $`P_X`$, even if this law is highly nonuniform.

Let U be uniform on words. Use D for relative entropy and write

```math
\begin{aligned}
 H&=H(X\mid S), & V&=H(W\mid B,R,S)=H(X\mid A,S),\\
 I&=I(A;S), & J&=I(X;B,R\mid S),\qquad D_X=D(P_X\Vert U).
\end{aligned}
```

Since S depends on X alone and $`H(X\mid A)=8\ln2`$, we have
$`H=8C-D_X-I+V`$. Given B and R, the sides of X identify W
and E. Given B,W,R,S, the mean remaining entropy of X is Y.
Consequently

```math
 H=Y+V+J,\qquad \Delta=D_X+I+J .
```

## How often can two guesses succeed?

At a positive answer s take one position and suppress its index.
Let G be any two names and L the other three. Count the event
that Z lies in L and either X lies in G or $`Z=X`$. Its probability
conditional on s is at most one half. In fact, in this conditional law,

```math
\begin{aligned}
 2P(\mathrm{event})
 &=\mathrm E|B\cap L|
    -\mathrm E[\mathbf{1}_{X\in L}|B\cap(L\setminus\{X\})|]\\
 &\le\mathrm E|B\cap L|-P(A\subset L)\le1 .
\end{aligned}
```

If $`A\subset L`$ the subtracted count includes E, which belongs
to B and differs from X. The last step uses equality of the
conditional pair laws of B and A. Replacing Z by an independent
uniform letter instead gives event probability $`(1+2p(G))/5`$,
where $`p=P_{X_i\mid s}`$.

Choose G to maximize $`p(G)=r_i(s)`$. With $`U_5`$ uniform
on names, define $`d_i(s)=D(P_{X_i,Z_i\mid s}\Vert p\times U_5)`$
and $`e_i(s)=\sqrt{d_i(s)/2}`$. Pinsker's inequality on the event
gives $`r_i(s)\le .75+2.5e_i(s)`$. The sum is controlled because
Z uses only B and fresh coins,

```math
\begin{aligned}
 \sum_i\mathrm E_S d_i(S)
 &\le 8\ln5-H(Z\mid X,S)=D_X+I(Z;X,S)\\
 &\le D_X+I(B;S)+I(B;X\mid S)\le\Delta .
\end{aligned}
```

The first inequality conditions each letter further on the
whole X and the preceding Z letters. Thus the mean of $`e_i(S)`$
over positions and answers is at most $`\sqrt{\Delta/16}<.019755`$.
The hit rate is therefore below .79939. On a fixed position
a mean hit rate at least .89 would cost $`2(.4\cdot.89-.3)^2=.006272`$
by Jensen, already too much.

The answer weights matter. Take independent uniform pairs
and use one likelihood $`(.445,.445,.11,0,0)`$ on the first
letter, with its complement as the other answer. The first
answer has exactly this posterior. Its independent uniform
comparison event has probability .556, forcing $`d_1(s)\ge.006272`$.
But the answer occurs with probability .2. Its contribution
alone does not exclude a tie.

A related bound is $`\sum_i H(X_i\mid S)/8>1.0449`$ nats.
Indeed $`p_j=P(W_i=j\mid s)\le2P(Z_i=j\mid s)\le.4+2e_i(s)`$.
With $`e=e_i(s)`$ the following vectors majorize p, padding
with zeros,

```math
\begin{cases}
 (.4+2e,.35+.5e,.25-2.5e) & 0\le e\le .1,\\
 (.4+2e,.6-2e) & .1\le e\le .3,\\
 (1) & e\ge .3.
\end{cases}
```

Their entropies are at least $`1.08-1.2e-29e^2`$.
The [check](../checks/eight-tests/swap.py) uses concavity on
intervals of length .0001 through .3 and the decreasing
polynomial thereafter. Average using the bounds on the first
two moments of e. Dependencies among letters prevent us from
using the sum of marginal entropies as a lower bound on H.

## How many words remain?

The [prefix proof](eight-prefixes.md) follows the conditional
law of each next survivor letter. It gives a first bound of
2,311. [Exchanging two survivors](eight-swap.md) improves the
first term of that argument, yielding

```math
 .724H+12\Delta>
 8(C-.276\ln2)-7(.014644)-.00868 .
```

At .006244 this gives $`H>\ln2330`$. For exact lists of sizes
$`K_s`$ covering all possible survivors given each positive s,
$`H\le\mathrm E\ln K_S\le\ln\mathrm E K_S`$. The result therefore
strengthens the [2,081 mean list test](word-lists.md) at eight.
It puts no such floor on each individual answer.

For example, take independent uniform pairs and report the
entire survivor word with probability .99, giving one common
answer otherwise. The mean support exceeds 3,907 but the
effective size is $`5^{.08}<2`$. Even allowing errors, a list
of mean size at most 2,081 must miss with probability above
.0096 at a tie. For mean size K and miss probability m, group
the divergence from $`U\times P_S`$ by the hit event to get

```math
 \ln(5^8)-H\ge d_{\mathrm{Bern}}(1-m\Vert K/5^8).
```

For $`K/5^8<1-m`$ the resulting upper bound on H increases
with either K or m. At 2,081 and .0096 it is already below
$`\ln2311`$, as [checked here](../checks/eight-tests/prefixes.py).
