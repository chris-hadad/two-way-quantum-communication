# How many bits should Bob spend on the first message?

[Research home](../README.md) · [Amplitude damping](README.md) · [Three and four answers](../contents.md#three-and-four-answers) · [Checks](../checks/README.md)

This is a rate curve for a particular source. See also the
[general empirical coordination result](report-cost.md) and
the [regularized comparison](report-limits.md) over all
finite input designs.

Take k independent copies of the [missing-color triple](permutations.md).
Let Bob send one answer about all the survivors, then let
Alice use all her pairs to choose the separating cuts. With one
answer per bank drawn from at most $`2^{k/4}`$ possibilities,
the best asymptotic yield is **2.5 ebits per triple**.
Thus a quarter of a bit of first communication per triple
suffices to get the same limiting yield as the best separate
binary reports. Conversely, any strictly smaller first rate
gives a strictly smaller limiting yield in this order.
The compression has to preserve the surviving alternatives
coherently.

We give an exact curve over an interval of message rates.
It includes arbitrary stochastic reports on all five names
and joint replies of both cut shapes. We also give the full
curve when Bob uses only the four categories that both
the survivor and loss determine. The only communication
being priced here is the size of the first receiver answer.
The preparation, cuts, sides, loss readout and distillation
still use free classical communication as in
[the physical protocol](counted.md).

## The curve at low rates

Use nats to price a report. Put $`m=\lfloor\exp(k R_0)\rfloor`$.
Write $`G(k,m)`$ for the greatest achievable number of **class
bits** on the bank. The [name reduction](permutations.md#why-splitting-a-color-into-individual-names-cannot-help)
adds $`2k`$ bits for the independent uniform names of this preparation.
For $`d\in[1/3,1]`$ write

```math
 D(d)=d\ln(3d)+(1-d)\ln(3(1-d)/2).
```

Put $`d(t)=t^2/(t^2+2)`$ and $`R_0(t)=3D(d(t))/4`$.
For $`1\le t\le t_*`$,

```math
 \boxed{\lim_{k\to\infty}G(k,\lfloor\exp(kR_0(t))\rfloor)/k
       =3d(t)/4 .}
```

The upper bound holds at every finite k. Up to $`t=2`$,
or $`R_0=(\ln2)/4`$, the proof uses just a change of
probabilities. The [six-state check](../checks/answer_rate.py) extends
it to a root $`2.0789761076765<t_*<2.0789761076766`$.
The endpoint gives about .512739 class bit per triple at
.1914374 nats. This endpoint is the limit of this upper-bound argument.
The true optimum may follow the curve farther.

### Coding the useful colors

Let $`C_i`$ be the missing color of the three survivors at
triple i, or $`*`$ for a permutation. These variables are
independent and uniform on four symbols. The loss word
determines them too. Give Bob a list of m words of k ordinary
colors each. He sends the first index maximizing the number
of matches with C. A star never matches. On each triple
Alice targets the corresponding color of that word. As
in the [count protocol](permutations.md#one-report-on-many-triples),
each match gives one class bit, every miss gives zero.
The index is a single projection. Bob does not read C first.

Draw each letter in a trial list independently and uniformly
on three colors. Given L nonstars, the m scores are independent
binomials with parameters $`L,1/3`$. For any $`1/3<d<1`$
the chance for one word to reach $`Ld`$ is at least

```math
 \exp[-L D(\lceil Ld\rceil/L)]/(L+1).
```

Indeed at the tilted success probability $`\lceil Ld\rceil/L`$
that count is a mode and has at least $`1/(L+1)`$ of the mass.
Since $`L/k`$ tends to $`3/4`$, failure of the entire list tends
to zero when $`R_0>3D(d)/4`$. Average to fix a deterministic list
and increase d to the boundary. At zero rate use a single
constant word. This is a [classical coding argument](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf).
Compare the [encoder's knowledge of the relevant positions](https://arxiv.org/pdf/cs/0408062#page=3).
The quantum question is whether other measurements of these
signals could do better.

### The prediction that bounds any actual reply

After reducing to classes let $`A_i`$ denote the omitted
permutation and $`X_i,E_i`$ the survivor and loss words on
triple i. Let $`B_i`$ be the other omission compatible with
$`E_i`$. Each legal reply restricts the possible omission to
a pair of vertices out of the six permutations. Given the
actual one, it therefore predicts one neighbor. The log rank
in class bits is at most the number of correct predictions.
For this upper bound we can let the decoder optimize each
guess as a function of the whole omission word and the report,
and even drop the restriction that the two vertices give
identical replies. A deterministic best guess suffices.

Put $`U_i=(S,A_{-i})`$ where $`A_{-i}`$ contains the other
omissions. Product preparations and the allowed first
measurement give $`U_i-X_i-A_i`$ in Markov order. Conditional
subadditivity and independence across input triples give

```math
 \ln m\ge I(X^k;S\mid A^k)\ge\sum_i I(X_i;U_i\mid A_i).
```

These are classical information quantities on the squared
amplitudes. This is the decoder-side-information inequality
of [Wyner and Ziv](https://web.mit.edu/6.962/www/www_fall_2001/kusuma/wynerziv.pdf)
in the present finite setting. The upper bound on entropy by
prediction and the particular neighbor score require the
structure of the physical experiment.

Suppress the coordinate index. Set $`\lambda=2\ln t`$,
$`K=(t^2+2)/3`$ and let $`h(X)=\ln K`$ on repeated colors,
zero on permutations. We need

```math
 \lambda\Pr(f_U(A)=B)-I(X;U\mid A)\le\mathrm{𝔼} h(X)
 =\tfrac34\ln K. \quad\text{(1)}
```

Indeed summing and dividing by $`\lambda k`$ gives the claimed
upper bound by substitution for $`t>1`$. At zero rate use the
exact silence result.

At a fixed A there are three ordinary targets of probability
$`1/4`$ each and two permutation targets of probability $`1/8`$
each. For an ordinary guess the conditional mean of
$`\exp(\lambda\mathbf{1}_{\rm hit}-h(X))`$ is one. For a
permutation guess it is $`3/(4K)+(1+t^2)/8`$, at most one
for $`1\le t\le2`$. Comparison of each posterior given $`A,U`$
with this tilted distribution proves (1) in that range.

## Keeping the two inputs of every survivor word

The last argument even lets the encoder know A. In reality
there are exactly two possible omissions at every survivor
word. Write $`x\sim(i,j)`$ when these vertices are i and j.
For fixed U let v be the posterior of X and put
$`w_i=\sqrt{\Pr(A=i\mid U)}`$. The two vertices are still
equally probable given $`X,U`$. Thus
$`w_i^2=\tfrac12\sum_{x\text{ compatible with }i}v_x`$.
The information cost conditional on this auxiliary value
is the divergence of v from uniform on 24 minus the
divergence of $`w^2`$ from uniform on six. Its expression is

```math
 \sum_{x\sim(i,j)} v_x\ln\frac{4v_x}{w_i w_j}.
```

Count each x once, even when the same vertex pair occurs
again. For the neighbor map f at this U, let $`n_x`$ count
the vertices at which it predicts correctly when X equals x.
Define a symmetric matrix with zero diagonal and entries

```math
 M_{ij}=\sum_{x\sim(i,j)} t^{n_x}\exp[-h(x)] .
```

By Jensen the conditional mean of the score less information
cost and h is at most

```math
 \ln\left(\tfrac14\sum_{x\sim(i,j)}t^{n_x}e^{-h(x)}w_iw_j\right)
   =\ln(w^\mathrm TM w/8).
```

First sum only where $`v_x>0`$, then add missing nonnegative
terms. It suffices to have $`8I-M`$ positive semidefinite
because $`w`$ has unit norm.

### An integer certificate

[The program](../checks/answer_rate.py) constructs all 24 incidence
records by orienting the original pairs. At each of $`5^6`$
neighbor maps form

```math
 P(z)=(t^2+2)(8I-M),\qquad z=t-2 .
```

Every matrix entry has degree at most four. On $`0\le z\le h_0`$
with $`h_0=79/1000`$, write its power coefficients as $`P_j`$.
The degree-four Bernstein coefficients are

```math
 B_i=\sum_{j=0}^i \binom ij h_0^j P_j/\binom4j .
```

The identity follows by averaging over
$`i\sim\mathrm{Bin}(4,z/h_0)`$. This expresses the matrix
itself as a convex combination. Multiply by $`12\cdot1000^4`$
and use exact integer elimination.

Every coefficient matrix has a positive definite first
five-by-five block. By the successive leading minors, 15,604
policies have five positive definite coefficient matrices.
Three have five positive semidefinite singular matrices.
At the other 18 only the last coefficient has negative
determinant. For these 18 the checker computes the determinant
polynomial **of P itself** by expanding minors in the original
entries. All 18 are identical, including the policy with images
$`(1,2,4,0,0,2)`$ on zero-based lexicographic permutations.
The polynomial is strictly decreasing on this interval by
bounding the positive derivative terms at $`h_0`$ and keeping
the constant derivative term. It crosses zero in the stated
bracket, defining $`t_*`$ after adding two. The five-dimensional
leading block stays positive definite, so the determinant
test suffices. This completes the proof.

For t just above that root, the same posterior test really
fails. The matrix M has positive entries off the diagonal.
With positive unit eigenvector w for its largest eigenvalue
$`\mu>8`$, set $`v_x=2t^{n_x}e^{-h(x)}w_iw_j/\mu`$.
The masses sum to one, the induced vertex marginal is $`w^2`$
and Jensen is exact. This tests the inequality at a single
posterior. It does not implement a better physical protocol.

## All rates for the four categories

Restrict Bob to using $`C^k`$, still allowing stochastic
reports and arbitrary joint replies. Score a correct
ordinary guess by one, a correct star guess by one half,
and a miss by zero. This defines $`g(c,j)`$.
The exact finite optimum in class bits is the largest
expected best score over lists of m four-symbol words.

Indeed the whole A is independent of $`C^k,S`$, and
on a star the correct permutation neighbor given those
data and A is still a fair choice of two. For each A
the prediction upper bound is therefore at most the best
list score. In the other direction send the first maximizing
index and use the ordinary target or the fair permutation
reply at each coordinate. The code index is known from
the losses. At a star match the two eligible histories on
the shared reply have equal probabilities, and this reply
occurs half the time. The stated score is the actual mean
entropy.

For the limiting solution maximize the mean single-letter
score subject to $`I(C;J)\le R_0`$, with C uniform. To see
the converse use
$`\sum_i I(C_i;J_i)\le I(C^k;J^k)\le\ln m`$ and average
the induced channels, using convexity of mutual information
at fixed input. Conversely for any such law with strict
slack, draw list entries independently from the marginal of
J. At a typical input the probability of a conditional type
approximating this law is $`\exp[-k(I(C;J)+o(1))]`$ by the
multinomial formula. The preceding covering argument applies.
Use continuity for the boundary and a constant guess at zero.

For $`t>1`$ put

```math
 u=\max\left(0,\frac{t^2-3t-1}{4(t^2-1)}\right),\quad
 K=1+(t^2-1)(1-u)/3,\quad B=1+(t-1)u .
```

The limiting class bits per triple y and the first rate are

```math
 y=\frac{t^2(1-u)}{4K}+\frac{tu}{8B},\qquad
 R_0=2y\ln t-\tfrac34\ln K-\tfrac14\ln B.
```

To check, for any output distribution q the log-sum bound
on $`\lambda\mathrm{𝔼} g-I(C;J)`$ at that marginal is
$`\tfrac14\sum_c\ln\sum_j q_j e^{\lambda g(c,j)}`$.
Concavity permits averaging over color permutations. At
star mass u the remaining q entries are $`(1-u)/3`$.
Maximizing the resulting function of u gives the displayed
value by differentiation. Tilting q at each c by
$`e^{\lambda g(c,j)}`$ attains that bound. Its output law is q
since the partial derivatives on the active entries are
equal with q-weighted mean one. The maximized logarithmic
sum is convex in $`\lambda`$, with derivative y and strict
increase of that derivative on both pieces by the positive
conditional score variance. Hence these rates run continuously
from zero to $`\ln4`$. A star first receives positive mass
above $`t=(3+\sqrt{13})/2`$. Sending the four-symbol string
attains $`7/8`$ class bit per triple at any rate at least $`\ln4`$.

For unrestricted first reports the last curve beyond
$`t_*`$ is an achievable lower bound. Even without any
message limit the class yield cannot exceed
$`3/4+\log_2(3/2)/4`$ per triple. Condition on the star
locations and their permutation parities, known from the
loss. Bound the ordinary positions by one bit each and
then give their histories in the entropy chain. On the
remaining j positions each fixed parity gives a uniform
triangle with A, X and E its three distinct vertices.
The separating reply allows at most two possible A values
per coordinate. The reciprocal argument of
[the single-report comparison](one-bit.md#lengths-1-and-2-and-a-support-budget-at-all-lengths)
on a three-letter alphabet gives a mean squared sum of square
roots at most $`(3/2)^j`$. On a reply permitting only one
vertex, the two possible surviving vertices for that
omission can be put on opposite sides by any valid class
cut on the triangle. If two omissions are allowed, isolate
the third vertex. In both cases this gives a separating
reply on the encoded triangle, with the original labels
retained. Jensen bounds the entropy by $`j\log_2(3/2)`$.
Thus the residual unlimited-rate gap here is less than
.021241 class bit per triple.

Every construction sends one public index using at most
$`\lceil\log_2 m\rceil`$ bits. A direct list requires
$`O(km)`$ symbols and comparisons. Its scores can be
computed reversibly with workspace uncomputed before
reporting. A random list proves existence, without a
supplied secret seed. Repeat the finite experiment for
a fixed k and list before increasing k. Use the [rank,
error, supply and rate rules](permutations.md#full-support-and-costs)
in that order. Even the upper bound here gives less than
.966 ebit per saved flag. None of these optimizations
establishes a high-loss win.
