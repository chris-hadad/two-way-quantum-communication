# How far a local decision can reach

[Research home](../README.md) · [Amplitude damping](README.md) · [Hidden decisions and new survivors](../contents.md#hidden-decisions-and-new-survivors) · [Checks](../checks/README.md)

The [group bound](levels.md) has a use beyond coding a particular
auxiliary. It excludes a leading win with **any joint receiver
message**, when Alice can use her occupied pairs in order in
groups of one or two. It also excludes *decoding only the
necessary decisions* for local replies of the kind below, even
when Alice uses **all** her pairs in decoding. These are different
restrictions. The [other obstruction](fresh.md)
does not constrain her decision at all but needs control of the
initial preparation.

Take independent groups with arbitrary, possibly different,
prepared pair laws. Correlations **inside** a group are allowed.
After preparation Bob uses a joint channel from all the survivors
X to the actual S. Unlimited classical length and hidden
randomization are allowed. Alice's reply R specifies crossing cuts
for all groups. A word that would fail may instead be assigned
legal cuts for an upper bound. Include any other public information
in the conditioning or drop it for an upper bound. Use nats.

* **Ordered reply.** In a fixed group order Alice can choose the
  current cuts from S, the pairs up to and including this group,
  and previous choices, with private randomness. The order may
  itself depend on S for a fixed partition. Then the full yield
  is at most $`\sum_i L((5/2)^{k_i})`$ for group sizes $`k_i`$.
  S can couple every group.
* **Computed decisions.** Permit an ideal decision for group i
  to depend on the pairs through i, the entire survivor string,
  and randomness available in the mathematical encoder. This
  randomness can also generate S and is independent of the
  pairs given X. The ideal cuts may use the decision, the pairs
  through i, S and private coins. They must cross. Suppose Alice
  can use *all* her pairs and S to implement cuts that differ
  from the ideal ones on a vanishing expected fraction of groups,
  under a coupling with the same A, X and S. She need not recover
  all the fine symbols, or even one complete fine symbol. For
  bounded group sizes the same bound holds up to a vanishing rate.
  This covers reliable recovery of local functions of stochastic
  ranks, including a function differing between the two orientations
  of just one possible pair. The ideal decisions can be correlated
  through the encoder.

With groups of size one these bounds recover the exact independent
optimum $`\ln(6)/2`$ per success. With size two they give at most
$`(3\ln6+\ln7)/8`$ per success, below 1.320281 bits. Both are
strictly below three rails. Joint decoding across an unbounded
number of these groups is included. A different partition chosen
after S could destroy the requisite prior property.

## An exact identity without independence

Use $`Z_i=(E_i,R_i)`$ and define, initially for any fixed order,

```math
\begin{aligned}
V_i&=(S,Z_{< i},A_{>i}),\\
 U_i&=(S,X_{< i},R_{< i},A_{-i}).
\end{aligned}
```

Here $`A_{-i}`$ denotes every group other than i. In particular
$`U_i`$ determines $`V_i`$. These are proof variables. Nothing
gives a lab the losses. The identity below holds for any joint prior and report laws.

```math
\begin{aligned}
&H(X|E,S,R)\\
&\quad=\sum_i\big[H(X_i|Z_i,V_i)\\
&\qquad\quad-I(X_i,R_i;U_i|A_i,V_i)\big].
\end{aligned} \quad\text{(1)}
```

Indeed the left side equals
$`H(A|S)-H(Z|S)+H(X, R|A, S)`$, because $`(X, E)`$ and $`(A, X)`$
determine one another. Replace successive A's by Z's in the
first difference and use the forward chain rule in the last
term. The summands become

```math
H(A_i|V_i)-H(Z_i|V_i)+H(X_i,R_i|A_i,U_i),
```

which gives (1). The same telescoping works conditional on each
S, hence for an S-dependent order. In applying the bound, collect
the terms back by the **original physical group**, including S
in the local variables even when a group's place in the order
changes.

In the ordered case the joint law of the previous replies given
all pairs and S depends only on earlier pairs and S. For the
ideal decisions, given all survivor labels and the other pairs,
the law of S and the earlier replies likewise uses no current
pair. By independent groups, in either case $`V_i-X_i-A_i`$.
This is unconditional, with the selected S part of $`V_i`$.
For an actual physical reply, even one using all pairs, we
also have $`X_i-(A_i,U_i)-R_i`$. Indeed the whole reply is
independent of X given A and S, including after conditioning on
earlier cuts and survivors. For an ordered physical reply we
can thus apply [the predictor](levels.md) to each summand.
The same argument applies to arbitrary priors satisfying those
two conditions **in a fixed or S-determined order**. A random
choice known via S is included. An order visible only to the
proof cannot be inserted in the two prefixes for free.

## The price of approximate decisions

The following estimate avoids imposing a word-error criterion.
It also tests what happens if the nominal decision is generated
using data that Alice never receives.

Write $`J(P)`$ for the [level-set integral](levels.md#common-information-must-pay-for-changing-the-decision)
of the pair X, R. Concavity of $`H-J`$ actually gives

```math
I(U;X, R)\ge J(P_{X, R})-𝔼_U J(P_{X, R|U})
```

without a Markov hypothesis. On at most m possible X values,

```math
J(P_{X, R})\le\sqrt{2m I(X;R)}. \quad\text{(2)}
```

To see this, $`-t\ln t\le\sqrt t(1-t)`$ for $`0\le t\le1`$,
by $`2\sinh z\ge2z`$ at $`t=e^{-2z}`$. In the integral at a
set B use $`\sqrt{p(B)}\le\sum_{i\in B}\sqrt{p_i}`$.
Integrating the resulting products of indicators gives at most

```math
\sum_{i,j}\sqrt{p_i}p_j
    \mathop{\mathrm{TV}}\nolimits (P_{R|i},P_{R|j}).
```

In fact the integral for an ordered pair is the sum over outputs
of the positive parts of the differences of those two probabilities.
Insert the marginal of R between them and use Cauchy and Pinsker
on each sum. Both contributions are at most $`\sqrt{m I(X;R)/2}`$.
This proves (2) with no cost for alphabet size of the hidden choice.

Apply (1) to the ideal cuts Q. With N groups of sizes at most k,
the total charge for the missing Markov property in the predictor
is at most

```math
\sqrt{2^{k+1}N\,I(X;Q|A, S)} .
```

Indeed the sum of
$`I(X_i;Q_i|A, S, X_{< i},Q_{< i})`$ is at most $`I(X;Q|A, S)`$
by first expanding Q in order and retaining just those X terms.
There are at most $`2^k`$ orientations given a group word. Apply
(2) conditionally, then Cauchy across groups. The first Markov
relation for V still holds under the ideal law.

Let $`\epsilon`$ be the mean fraction of different group replies.
Set $`b=h(\epsilon)+\epsilon k\ln15`$ with h binary entropy in
nats. Either cut word has conditional entropy at most $`Nb`$
given the other, by the mismatch indicators and the 15 possible
bipartitions per axis. For the actual physical R,
$`I(X;Q|A, S)\le I(X;Q, R|A, S)\le Nb`$. The difference of the two
yields has magnitude at most $`Nb`$ by conditioning on both.
Consequently the actual entropy is bounded by

```math
\begin{aligned}
&\sum_i L((5/2)^{k_i})\\
&\qquad+N(b+\sqrt{2^{k+1}b}).
\end{aligned} \quad\text{(3)}
```

A decoding error in a shared control that changes many replies
must be counted on every affected group. No hidden comparison
word is measured or appended to the transcript.

## Where the proof stops

The prior condition is used in the relation $`V_i-X_i-A_i`$.
A hidden common choice of pairs across groups may invalidate
it. Even with independent pairs, a previous cut selected using
the current pair can carry information about it beyond its
survivor, invalidating this relation as well. In particular
simply *describing* a joint posterior rule in coordinate order
does not make it ordered in the sense of this result. A
restriction to at most two flags in the ideal decision concerns
access to Alice's pairs. The amount of receiver data or number
of flags used in a joint code may be arbitrarily large.

For an order counterexample take two independent uniform
crossings of the same fixed balanced cut, with constant message
and cuts. Let the first group precede the second exactly when
its survivor is a designated site on the small side. The two
conditional independence relations still hold. But its
position would now reveal that event in the prefix variables.
When its loss is on the large side, the event distinguishes
the two equiprobable small sites. Otherwise the event is
impossible. The putative right side of (1) loses half a bit.
The [finite check](../checks/limits.py) verifies this on all 144 histories.

[Check conditional laws, order dependence and incorrect decisions](../checks/decision_order.py)
