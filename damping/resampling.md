# What a second survivor reveals about the first pair

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

A heavily biased preparation can have *perfectly uniform*
survivor labels. It can even retain enough conditional entropy
to clear the three-rail slope test before either lab speaks. There is another
test. Draw a second possible survivor after fixing the loss
and the public conversation. To get close to the information
ceiling, that new draw must look nearly uniform even to someone
who knows **all the original pairs**. This tests the entire
bank, including correlations hidden from either endpoint alone.

Here are three consequences for the five-site experiment. Each
applies at every length and every message strength. The prior
may correlate the pairs arbitrarily. Here a win means strictly
improving the **coefficient of survival as survival tends to
zero**. The [finite-survival comparison](prepared.md#why-the-limit-matters)
can go the other way. A win over three rails to first order
needs all of the following.

* Average the most probable pair's mass over positions. This
  average must be below **0.18**. With uniform endpoint marginals
  it must be below **0.171**.
* Choose any five-cycle at each position. The word recording
  which pairs lie on those cycles must have more than **0.54
  bits of entropy per position**, computed jointly.
* Even with high entropy, constraining just the parities of
  those bits can be fatal. One prescribed parity per group
  of up to **eight** positions rules out a win, with any
  interactions between groups. There is also a quantitative
  test for imperfect or overlapping constraints.

These are necessary conditions. The [cycle tests](cycles.md)
give the last two results. [The physical comparison](prepared.md)
accounts for both channel setups. A further [partial transpose
bound](transpose.md) concerns the state even before a receiver
chooses a measurement.

## The law and the identity

Use nats unless specified. Start with n publicly counted flags,
each with one survivor out of two excited sites. Condition on
the initial public preparation. Alice's unordered pairs A have
law p. Given these pairs, the survivor X and opposite endpoint
E come from independent fair orientations. Bob sends S from
the entire X. Alice sends R from A, S, specifying cuts separating
the endpoints in every position. Write $`T=(S,R)`$. For the
[actual operations](coding.md#input-order-and-score)
the mass on a compatible history is

```math
p(a)2^{-n} b(s\mid x)q(r\mid a,s).
```

A single positive square root implements each actual outcome.
A record of a finer label can change the state. The mean
entropy left for joint distillation is exactly
$`Y=H(X\mid E,T)`$. The side word for X given R is determined by E.
Bob can announce it without disturbing the pure component at E.
Alice can then extract E from her own pairs without reading X.
At fixed E, T the two labs have distinct Schmidt labels for
each possible X. The pure ensemble supplies both the entropy
upper bound and the attainable concentration rate on repetition.
Neither lab measures the environment.

In the probability calculation only, independently draw W
from the law of X given E, T. Thus X and W are exchangeable
given E, T. Write $`A'_i=\{W_i,E_i\}`$ and $`U`$ for the uniform
law on all $`5^n`$ words. In particular $`A'`$ has law p. Put
$`C=\ln(5/2)`$ and $`\Delta=nC-Y`$. Then

```math
\begin{aligned}
 \Delta={}&D(P_{A,W}\Vert p\otimes U)\\
          &+I(A;S\mid W)+I(W;R\mid A,S).
 \end{aligned}
```

Indeed W determines the same side word as X at this transcript.
Given A, T, W we know E exactly, by choosing the opposite
endpoint in each original pair. Hence
$`H(W\mid A,T)=H(X\mid A,S)+Y`$ by resampling and the order
of Alice's response. By Bob's kernel and the common marginal
law of $`(X,S)`$ and $`(W,S)`$,

```math
I(W;S\mid A)-I(X;S\mid A)=I(A;S\mid W).
```

Add $`I(W;T\mid A)`$ to the first entropy and use
$`H(X\mid A)=n\ln2`$. This proves the identity. It charges the
actual transcript and is an alternative to the
[five-term formula](rates.md#the-actual-transcript).
The two deficits cannot be added.

A win needs $`\Delta/n`$ below
$`\ln(5/2)-5\ln(3)/6=0.000780491317\ldots`$.
This is a rate of divergence. It need not give close
distributions in total variation on the whole word.

## A frequent pair

Choose any two-site set L at each position in advance,
possibly a different one at each position. At one position,
let $`k=|A_i\cap L|`$, and set

```math
\begin{aligned}
 F={}&\mathbf{1}\{k=2,\ W_i\notin L\}\\
 &-\mathbf{1}\{k=1,\ W_i\in L\setminus A_i\}.
 \end{aligned}
```

Here $`F\le\mathbf{1}\{A_i=L\}-\mathbf{1}\{A'_i=L\}`$.
Leaving L gives the positive term. Entering L requires
the negative event, but this event can also occur without
entering L. For example the original survivor and W can
be the two distinct letters of L with a loss outside.
Consequently $`𝔼 F\le0`$.

Use a positive weight $`u^{\mathbf{1}\{W_i\in L\}}s^F`$ with
$`0< s\le1`$. Its uniform means in order $`k=0,1,2`$ are

```math
\begin{aligned}
z_0&=(2u+3)/5,\\
z_1&=(u/s+u+3)/5,\\
z_2&=(2u+3s)/5 .
\end{aligned}
```

Let m be the mean probability of $`A_i=L`$, and x the mean
probability that the survivor belongs to L. The latter
equals the corresponding share for W. The mean fractions
of the three classes are $`1-2x+m,2(x-m),m`$. Normalize the
product of the weights relative to the uniform word at each
fixed A. Nonnegativity of the divergence to this tilted law
gives

```math
\begin{aligned}
 \Delta/n \ \ge{}& x\ln u-(1-2x+m)\ln z_0\\
                  &-2(x-m)\ln z_1-m\ln z_2 .
 \end{aligned}
```

All three choices below have $`z_1^2>z_0 z_2`$, so the estimate
increases with m. To eliminate x set $`v=59/58`$, $`u=v^2`$ and
$`s=u/[v(2u+3)-u-3]`$. Then $`z_1=v z_0`$.

| Condition | Lower bound on deficit, nats per flag | Upper bound in bits per flag |
| --- | ---: | ---: |
| $`m\ge0.18`$, any x | 0.0008317 | 1.320729 |
| $`m\ge0.171`$, $`x=0.4`$ | 0.0007927 | 1.320785 |
| $`m\ge13/40`$, $`x=0.4`$ | 0.2222001 | 1.001362 |

The last two rows use $`(u,s)=(0.943,0.866)`$ and
$`(0.232,0.055)`$. Use any predetermined tie rule to select
a most probable pair. Public preparations can be included
in the averages by using the conditional weights throughout.
The [integer check](../checks/prices.py) encloses the log prices and
tests the pointwise inequality at every possible local
choice. The displayed upper bounds use the unrounded prices.

For the last row, give edge 01 mass 13/40, each of its
six neighbors 1/40, and each opposite triangle edge 7/40.
The two endpoint laws are uniform. The original conditional
entropy on one position is

```math
\ln16-(13\ln13+21\ln7)/40>0.91737
```

against a required 0.91551024… nats. Thus the unmeasured
entropy test alone cannot exclude independent copies. The
new bound covers even arbitrary couplings of these marginals.
Changing to mass 2/5 on edge 01 with no connecting edges
leaves only $`0.6\ln2`$ nats. This is why the nearly isolated
case makes a better challenge than complete isolation.

## A broader version and its boundary

For the first term of the identity there is a useful extension.
After preparation let the two labs have any finite list of
positive diagonal product outcomes t with squared multipliers
$`Q(t\mid a,y)=\alpha_t(a)\beta_t(y)`$ summing to one on
**every** local input a, y. This permits a complete separable
list without an ordered implementation. A crossing leaf gets
the preceding exact entropy. On other leaves with local labels retained up to isometries,
allow the greatest
of zero and the two signed coherent informations, an achievable
hashing score on repetitions. Here Y denotes the sum of these
credits with actual outcome probabilities.

On a credited leaf draw W as above, now conditional on E, t.
On a discarded leaf set $`W=X`$. In both cases the exchange
symmetry and law of $`A'`$ persist. On a crossing leaf we have
$`H(W\mid A,t)=H(X\mid A,t)+H(X\mid E,t)`$.
On a general credited leaf,

```math
\begin{aligned}
 H(W\mid A,t)&\ge H(X\mid E,t),\\
 I(W;A\mid t)&\le I(E;A\mid t).
 \end{aligned}
```

The first follows by conditioning also on E and the second by
the resampling chain. Subtract $`H(X\mid A,t)=H(E\mid A,t)`$
from the entropy of W given A, t. These two estimates bound
the difference below by $`H(A\mid t)-H(E\mid t)`$ and
$`H(X\mid t)-H(E\mid t)`$ respectively. The identities use that
any two of A, X, E determine the third. The local and joint
spectra on a fully refined positive diagonal leaf are the
distributions of A, X and E, since distinct compatible histories
cannot agree in two labels. The [hashing inequality](https://arxiv.org/pdf/quant-ph/0306078#page=7)
is the operational lower bound being evaluated.

Under the resampled law the expectation of $`\ln Q(T\mid A,W)`$
is the original expectation of $`\ln Q(T\mid A,X)`$ because
the log splits into two functions of pairs of variables whose
laws are unchanged. Positive atoms have positive reference
mass. Thus

```math
\begin{aligned}
&D(P_{A,W,T}\Vert p\, U\, Q)\\
&\quad=n\ln(5/2)+H(X\mid A,T)\\
&\qquad-H(W\mid A,T)\\
&\quad\le n\ln(5/2)-Y .
\end{aligned}
```

Dropping T recovers the same divergence test on A, W. Every
application using only that test, the equal marginals and
exchange symmetry extends to this score. A rejected input
must still be accounted for. Merely completing the physical
histories can fail. For example on one uniform flag give one
outcome to each possible opposite endpoint e, keeping pairs
containing e and survivors different from e. Each physical
history is counted once and the apparent yield is $`\ln4`$.
On every incompatible input both endpoints of the pair
qualify, so the purported sum is twice the identity there.

This extension bounds a specific choice of credit for ambiguous
leaves. A flag uniform on the three edges of a triangle has
zero coherent information in either direction. Yet selecting
two edges through a fixed vertex at Alice and the other two
vertices at Bob yields a Bell pair with probability 1/3.
The unrestricted continuation question needs its own bound.
