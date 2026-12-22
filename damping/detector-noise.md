# Noise before the first report

[Research home](../README.md) · [Amplitude damping](README.md) · [Seven and eight saved blocks](../contents.md#seven-and-eight-saved-blocks) · [Checks](../checks/README.md#first-measurements)

Suppose Bob calculates his answer probabilities as follows.
Independently for each surviving name, with probability **3.142%**
replace it by a uniform name from the five. He can apply any
finite reporting rule to the whole resulting word. This describes
a table of probabilities. He uses **one positive square root**
of each summed likelihood, keeping as much coherence as this
measurement permits.

**At every length this misses the leading three-rail rate.**
The replacement can draw the original name again. The chance
of a literal change per letter in this example is 2.5136%.
At eight blocks replacing a single name with probability 25.5%
already suffices, even if the choice of position is hidden.

These conclusions assume the [given measurement order](first-tests.md).
Alice can optimize the joint preparation and all separating cuts.
The probability model differs from [mixing a whole quantum
instrument with noise](weak-simulation.md) or measuring the
individual letters and then erasing them. See the [references](../REFERENCES.md#first-measurements).

## An index that neither lab observes

Use the [second-survivor identity](first-tests.md#a-second-survivor-at-the-same-loss).
In particular $`\Delta\ge D_X+I(X;R\mid S)`$. The latter
sum is the divergence of the actual X,S,R distribution from

```math
                 Q(x,s,r)=5^{-n}b_s(x)P(r\mid s).
```

Complete the conditional distribution at unused labels arbitrarily.
Write the likelihood as a sum of nonnegative functions
$`b_s(x)=\sum_u b_{su}(x)`$. Lift both laws by choosing u
with probability $`b_{su}(x)/b_s(x)`$ on positive cells.
This changes no divergence. The actual history probabilities in the
calculation simply acquire $`b_{su}`$ in place of $`b_s`$. The
reply is still the same at fixed occupied pairs and s. The proof
never grants the laboratories the index u.

Fix s,r,u and read the survivor letters successively in the
calculation. The conditional divergences add by the chain rule.
At a given prefix suppose the remaining likelihood has the
form $`f_x g(v)`$, where x is the next letter, v is the rest
of the word and f is positive with sum one. The next-letter
reference law is f. For the actual law p of that letter we have

```math
 \sum_x p_x \frac{\sigma_x}{f_x}=0,\qquad
 \sigma_x=
 \begin{cases}
  1 & x\text{ on the smaller side of the cut},\\
 -1 & x\text{ on the larger side}.
 \end{cases}
```

At fixed occupied pairs and other orientations, reversing this
coin exchanges the two signs. The likelihood factor cancels.
The prior, reply probability and g are identical. Thus the
zero mean uses the **same** reply even when the other letters
influence the likelihood.

Compare p with f tilted by this score. For any real t the
contribution is at least

```math
       -\ln\sum_x f_x\exp(t\sigma_x/f_x).
```

If $`f_x\ge m`$, every f is a mixture of permutations of
$`(m,m,m,m,1-4m)`$. The sum inside the log is convex in f,
since $`y\exp(a/y)`$ has nonnegative second derivative.
It suffices to check the five vertices at all 15 cuts.

| Minimum m | t divided by m | Contribution above, in nats |
| ---: | ---: | ---: |
| .006284 | .2471 | .0007805503 |
| .051 | .2437 | .00626396 |
| .02 | .246 | .002477 |

For the first example condition on every intermediate word.
A fixed intermediate letter has likelihood .006284 at four
names and the remaining mass at the fifth. Every position
contributes the first bound. Its value exceeds the
[per-block allowance](first-tests.md#two-benchmarks)
$`\ln(15625/15552)/6`$. Any larger uniform replacement
probability works by composition.

For the second example choose a position independently of the
input, and allow even the reporting rule to depend on that choice.
Use the position and its replacement result as the mathematical
index. Read everything else first and the chosen letter last.
The second row then gives the whole-bank bound, above .006244.
If a summand ignores a position entirely, that position alone
pays at least $`\ln(5/\sqrt{24})`$, by binary divergence of
a fair side from a side of size at most two under uniform names.

## Where the single-letter estimate stops

Take $`m=.006283`$, put the large entry of f at name 4 and
use the two likelihoods f and $`1-f`$. Use the fixed cut
01 against 234 and let

```math
 g=(1279,1279,780,780,998),\qquad T=2558 .
```

Each side has g mass T. Give crossing pair xy probability
$`g_xg_y/T^2`$, and always return the same cut on this support.
Complete all other columns by separating cuts. At the f answer
the actual p is proportional to $`f_x g_x`$. Its divergence
from f is below .000780434, **less** than the per-block tie
allowance. Thus the single contribution alone cannot certify
the first row at this smaller m. This is a boundary of the test.
The cut here is fixed in advance, so the full experiment cannot
beat optimized silence.

## Different tests for different answers

At eight blocks a deficit at most .0064 is impossible if each
positive answer passes at least one of these tests.

* Its likelihood is supported on at most 2,067 words.
* It is a nonnegative sum of functions each ignoring some
  position, possibly different ones.
* It is a nonnegative sum of products on the eight letters,
  each normalized factor having minimum at least .02.

One must control the weighting across answers. Set
$`p_s=P(S=s),\ \omega_s=5^{-8}\sum_x b_s(x)`$,
$`\nu_s(x)=b_s(x)/(5^8\omega_s)`$ and $`u_s=p_s/\omega_s`$.
With redrawn pair B use the following quantity for each
positive s.

```math
\begin{aligned}
 C_s={}&D_{\mathrm{KL}}(P_{X\mid s}\Vert\nu_s)
   +D_{\mathrm{KL}}(P_{B\mid s}\Vert\pi)
   + I(X;B,R\mid S=s)\\
   &+\ln u_s+.9(1/u_s-1).
\end{aligned}
```

Its mean is at most $`\Delta`$. The first divergence plus the
log ratio averages to $`D_X`$, and the last adjustment has
nonpositive mean. Let $`D_s`$ be the divergence of a fresh fair
orientation of B from uniform at s, as in [the list proof](word-lists.md#counting-the-positions-with-two-frequent-names).
Its mean is also at most $`\Delta`$.

For a short list apply the local bound in [that proof](word-lists.md#the-local-comparison)
with $`\alpha=.9`$ and now $`z=P(s\mid B)/\omega_s`$.
The mean of $`1/z`$ given s is at most $`1/u_s`$.
The log sum at s averages to the second divergence plus
$`\ln u_s`$ and the mean of
$`\ln(.9+.1M\omega_s/b_s(X))`$. By tilting $`\nu_s`$,
this last mean less the first divergence is at most
$`\ln(.9+.1K_s/D)`$, with $`M=256,D=5^8/M`$ and
$`K_s`$ the likelihood support size.
Equation (3) of the list proof now gives

```math
 C_s+1.2555D_s\ge .0492993-\ln(.9+.1K_s/D)>.0144352 .
```

For either other test the first divergence plus
$`I(X;R\mid S=s)`$ suffices for the hidden-index argument
at that answer. It gives at least $`\ln(5/\sqrt{24})`$
or more than $`8(.002477)`$ respectively. The log adjustment
is at least $`\ln(.9)+.1>-.005361`$. Thus the left side of
the last display still exceeds .0144352. Average once and
use $`.0144352=2.2555(.0064)`$.

## An input-dependent choice of test

Index the words from 0 to 390,624 in base five. Give one broad
answer probability

```math
 b_*(x)=\frac{16+\sum_i\mathbf{1}\{\sum_{j\ne i}x_j=0\bmod 5\}}{1024}.
```

Otherwise announce the index modulo 197. The broad answer
depends on every position, yet is a sum of eight terms each
ignoring one position. Every other answer has support on
1,982 or 1,983 words. Each of those lists meets each coordinate
line at most once. No positive summand can be constant along
any axis there or positive everywhere. With a uniform prior
the broad column alone contributes more than 6,100 to mean
support, defeating the mean list test. Conversely, even giving
that column all eight uniform-letter charges would contribute
less than .00383 nats at its largest probability. Testing the
answers separately in a common bound is what makes the example
work. [Check the example and the noise constants](../checks/detectors/noise.py).
