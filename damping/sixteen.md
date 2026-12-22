# A hidden simulation needs sixteen settings

[Research home](../README.md) · [Amplitude damping](README.md) · [Weak measurements and overlapping signals](../contents.md#weak-measurements-and-overlapping-signals) · [Checks](../checks/README.md)

For the [sharp sign](three-marks.md), choose a setting independently
of the input. It gives one fixed deterministic binary labeling of
the five names at each position and an arbitrary stochastic sign
table on the three resulting bits. Only the resulting *probabilities*
are being simulated. The physical instrument can use their square
roots directly without constructing any setting. The following
count concerns this exact class of simulations. The prices at the
end concern disclosure on the one-percent input.

## The two sorts of tables

Write H for the letters 0, 1. On H triples the sign is surely plus
for an even number of ones, and minus with probability 1/3 for an
odd number. Every setting has to respect the certain answers. Let
D be the settings separating 0 and 1 on **every** axis. The other
settings P must answer plus on all H triples, since they cannot
distinguish some single flip. D therefore has mass at least 1/3.

Replace one H by 2. The probability of plus must be 1/6. On each
D setting at least half the answers averaged over the two uniform
H letters are plus, by the certain even answers. This forces D to
have mass exactly 1/3 and P to answer minus for a single 2. Hence
each P labeling puts 0 and 1 together opposite 2. Every D setting
has to answer minus on every odd H triple, so it is parity
everywhere, naming the labels of 0 and 1 positive and negative.
For two 2s and one H, plus has probability 5/6. The average in D
is 1/2, forcing P to answer plus. Thus P also uses parity, except
that on the all-negative cell it may give plus with some
setting-dependent probability q.

For D denote the random signs on 2, 3, 4 at axis i by
$`Z_i,X_i,Y_i`$. Each is fair and any two on different axes are
uncorrelated. Indeed put the specified low letters on one or two
axes and H letters elsewhere. Both the target and P are unchanged
on varying any H letter, whereas the contribution from D changes
sign. It must vanish.

For P let $`M_3,M_4`$ be the random subsets of axes on which 3, 4
respectively have positive label. On one or two low letters the
P expectations are now fixed. For $`j,k\in\{3,4\}`$ and $`i\ne l`$
they imply

```math
\begin{gathered}
 \Pr_P(i\in M_j)=1/4,\\
 \Pr_P(i\in M_j,l\in M_k)=\mathbf1_{j=k}/8.
 \end{gathered}
```

Indeed the mean sign on one such letter is $`-1/2`$ within P,
and on two it is $`1/2`$ for equal letters and zero otherwise.
Consequently the sets can both be nonempty only as the same
singleton. In units of $`1/16`$, write $`t_j`$ for the mass of
$`M_j=\{1,2,3\}`$. Each specified pair alone has mass $`2-t_j`$
and each specified singleton alone in that marginal has mass
$`t_j`$, so $`0\le t_j\le2`$.

For a low triple b let $`L_i(2)=Z_i,L_i(3)=X_i,L_i(4)=Y_i`$ in D.
In P let $`A_i(2)=0`$ and $`A_i(j)=\mathbf1_{i\in M_j}`$ otherwise.
Expansion of the three-factor parity term in P gives

```math
\begin{gathered}
 T_b:=𝔼_D\prod_i L_i(b_i)
   \\
 =\sum_{j=3,4}(1-t_j)\mathbf1_{b=jjj}
     \\
 -4𝔼_P\left[q\prod_i(1-A_i(b_i))\right].
 \end{gathered}
```

In fact the P contribution to three times the overall mean is
twice the expectation of $`\prod_i(2A_i-1)`$ plus four times the
displayed q term. The first part agrees with the required sum
of marks except for excess $`t_j-1`$ at jjj. In particular
$`T_{222}=-4𝔼_P q`$ gives $`𝔼_P q\le1/4`$.

## Achieving sixteen

Use the following list with masses in units of **1/24**.

* Four D settings of weight two each put all three low letters
  together on each axis. Use the four low sign triples of product
  minus one.
* For P take the two empty sets together with weight five. Give
  the same singleton to both sets with weight one per singleton.
  Give either set any pair or the full triple with the other set
  empty, with weight one per choice. Use $`q=4/5`$ on the two-empty
  setting and zero elsewhere.

The P marginals have $`t_3=t_4=1`$. The exceptional cell contributes
exactly the correction for the D product of minus one at every
low triple. [The integer check](../checks/binary_marks.py) verifies the full
sign kernel on all 125 words.

## Why fewer cannot work

The D support has size at least one plus the sum over axes of
the real linear dimensions of the three signs there. This follows
by orthogonality across axes and to constants in the space of
functions on the D settings. Each dimension is at least one.

An endpoint $`t_3=0`$ or 2 forces $`X_i`$ and $`Z_i`$ linearly independent
on every axis. First, for any order $`i,j,k`$ the moment equation gives

```math
\begin{aligned}
 &𝔼_D[(X_i-Z_i)(X_j-Z_j)(X_k-Z_k)]\\
 &=𝔼_D[(X_i-Y_i)(X_j-Z_j)(X_k-Z_k)]\\
 &=1-t_3+4𝔼_P[q\mathbf1_{M_3=\{1,2,3\}}].
 \end{aligned}
```

The second equality of products uses the impossibility of
$`i\in M_4,j\in M_3`$. The value is 1 at zero and at most
$`-1+4(2/16)=-1/2`$ at two. Thus $`X_i`$ cannot equal either other
sign. If $`X_i=-Z_i`$, the moments for 222 and for 3 at i with
the other two letters 2 are opposites, both nonpositive.
This forces $`𝔼_P q=0`$, contradicting the opposite
moments condition for 333 and its replacement by 2 at i.
The same reasoning applies to 4 at its endpoints.

Also $`X_i=-Y_i`$ is impossible at an endpoint of $`t_3`$.
At two, the 333 moment is negative and the moment replacing
one 3 by 4 is nonpositive. At zero, consider 3 or 4 at i with
two 2s. Both moments must vanish, so positive q would require
$`i\in M_3\cap M_4`$, impossible with zero singleton mass.
With q zero, the moments for 333 and a single replacement by 4
cannot be opposites. Hence if both parameters are endpoints,
all three signs on each axis are linearly independent. Two
nonproportional fair signs take all four pairs of values.
Any linear combination of them taking only values in
$`\{-1,1\}`$ must equal one of the signs up to overall reversal.

It remains to count P. Each parameter in the interior needs
four distinct settings with a set of size two or three.
An endpoint needs three such settings at zero and one at two.
These counts add since the other set must be empty.
If either parameter is positive, the three singleton positions
need at least three further settings. The two-empty setting
has mass $`4-t_3-t_4`$ plus the total shared singleton mass in
the $`1/16`$ units. Thus it is present except possibly at two
upper endpoints without shared singletons, when six distinct
singleton settings are needed.

| Interior parameters | Minimum D count from dimension | Lower bound for P |
| ---: | ---: | ---: |
| 2 | 4 | 12 |
| 1 | 7 | 9 |
| 0 | 10 | 6 |

Every row requires at least sixteen settings.

## Giving the setting to Alice

On the one-percent prior, allow Alice to redesign the entire
reply for each public setting and sign. For any fixed pair,
separate the two endpoints and place the other three sites
in all eight ways. A given orientation and cut then specify
a survivor side with size $`d_i`$ and sum of marks $`z_i`$.
The box has $`\left(\prod d_i+s\prod z_i\right)/2`$ words of
parity s. In P also allow every all-negative word for plus,
adding $`\prod_i((d_i-z_i)/2)`$ to its rank. Keep them in the
minus rank too. These are support bounds even at the endpoints
of q.

Charge each orientation the log rank of its box, weighted by
the actual sign probability. At each input maximize the total
charge separately for each sign over all compatible cuts.
The charges before maximization are affine in q, so the bound
at q is at most the linear interpolation of the endpoint
bounds. On D, flipping an axis merely relabels the sign, so
one or two positive names suffice. On P use two, three or four.
The input allows independent permutations of the two high
and the three low names. Grouping edges by the two marks and
keeping the union of their placements preserves an upper bound.

The [enumeration](../checks/binary_marks.py) gives these outward ceilings
in bits per triple, including the original fair orientations.

| Case | Upper |
| --- | ---: |
| D | 3.40199124 |
| P, q zero | 3.61923421 |
| P, q one | 3.78297900 |
| All binary settings disclosed | **3.57411069** |

The final row uses $`𝔼_P q\le1/4`$ and the forced section
weights. It covers **every** such public simulation of the kernel,
even ones using more than sixteen settings.

For the different selector choosing W, U, V equiprobably, read
one product sign with a fair tie on zero. Predict a survivor
proportionally to $`1+s\prod m_i`$ within its box, with $`m_i`$
its individual marks. The normalizer is $`\prod d_i+s\prod z_i`$.
Use the negative log prediction in the same calculation. The
ceilings are 3.87228045 on W, 3.64036000 on U and V, and
**3.71766682** overall. The tie is already incorporated in the
single public sign likelihood. Neither calculation assumes that
the original coarse reply is retained.
