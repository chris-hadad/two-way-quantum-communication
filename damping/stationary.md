# A second proof for the six-by-six array

[Research home](../README.md) · [Amplitude damping](README.md) · [Two rare successes](../contents.md#two-rare-successes) · [Checks](../checks/README.md)

This gives an independent route to the equality case of the
[weighted proof](unequal.md#equality-for-the-price). It uses a second
contact argument and scalar inequalities in place of the positive
matrix test. The signs of the two flags here are complementary
to the marking convention in that proof.

## Result

For nonnegative six-by-six arrays $`z,t`$, let $`p=\sum_{ij}z_{ij}t_{ij}`$, $`q_{ij}=z_{ij}t_{ij}/p`$ for $`p>0`$, and $`H(q)=-\sum q_{ij}\,\log q_{ij}`$. Interpret $`pH(q)=0`$ at $`p=0`$. A plus sign in an index denotes summation over it. Set

```math
\begin{aligned}
 F &= \sum_i z_{i+}t_{i+}+\sum_j z_{+j}t_{+j},\\
 G(z,t) &= \sum_{ij}\big[(z_{i+}-kz_{ij})(t_{+j}-kt_{ij})
 -(kz_{ij}-z_{i+})_+(kt_{ij}-t_{+j})_+\big],\\
 T_b(z,t)&=a\|z\|_1\|t\|_1+bp+cF+L[G(z,t)+G(t,z)]/2 .
\end{aligned}
```

Then

```math
T_{.93845}(z,t)-p H(q)\ \ge\ (2.07985-\log 8) p .
```

The constant on the right is positive, approximately $`0.00040845832016407175`$, and sharp. When $`p>0`$, equality holds precisely when the two arrays are positive constants, possibly different, on the same full $`2\times4`$ or $`4\times2`$ subrectangle and vanish elsewhere. For $`p=0`$, equality requires one array to vanish identically.

The proof below uses a finite, exact Python check in [the second checker](../checks/stationary.py). It uses no channel assumptions beyond the stated scalar problem. All logarithms are natural. All input constants and bounds expressed as terminating decimals are exact rationals.

It suffices to prove the version with

```math
b_* = \log 8-8a-6c=\log 8-1.1414,\qquad
 a=.133,\quad c=.0129,\quad L=.0189,\quad k=6.8.
```

Indeed, the given $`b`$ exceeds this by exactly the asserted sharp margin. On a uniform common rectangle with sides 2 and 4 the two positive-part subtractions cancel their respective products on the support. Off the support at least one factor vanishes. Thus both $`G`$'s vanish, $`\|z\|_1\|t\|_1/p=8`$, $`F/p=6`$, and $`H=\log 8`$.

## 1. Coefficients with the positive-part decisions fixed

Call a cell $`s=(i,j)`$ active in the first orientation when both $`kz_s-z_{i+}`$ and $`kt_s-t_{+j}`$ are strictly positive. For the second orientation interchange $`z,t`$. Write $`P_s,Q_s`$ for their indicator bits and
$`u_s=2-P_s-Q_s`$. In particular $`u_s=2`$ if $`z_st_s=0`$. Cells are adjacent when distinct and in a common row or column.

The raw products in the two $`G`$'s each sum to $`\|z\|_1\|t\|_1-kF+k^2p`$. Before the active subtractions, the resulting three coefficients of mass product, $`p`$, and $`F`$ are $`A=a+L=.1519`$, $`b_*+k^2 L`$, and $`-D=c-kL=-.11562`$. With the active decisions fixed, $`T_{b_*}`$ is bilinear. The coefficient of $`z_st_s`$ is

```math
d_{u_s}=d_0+\beta u_s,\qquad d_0=\log 8-.9826,\qquad
 \beta=L(k-1)^2/2=.317898.
```

For distinct $`s=(i,j), l=(r,v)`$, put $`N=P_{iv}+Q_{rj}`$. The coefficient of $`z_s t_l`$ is

```math
\begin{cases}
 .03628+.05481 N & \text{if adjacent},\\
 .1519-.00945 N & \text{otherwise}.
 \end{cases}
```

These follow by expanding each active product, using $`A-D=.03628`$ and $`L(k-1)/2=.05481`$. Every coefficient is at least $`.03628`$. This resolves $`p=0`$, including equality.

Set $`w_s=\sqrt{z_s t_s}`$. For a distinct pair with both weights positive, apply AM–GM to the two ordered terms. Their sum is bounded below by $`2m_{sl}w_s w_l`$ for the following symmetric $`m`$. For adjacent pairs use

```math
M=\begin{pmatrix}
 .14590&.11528&.09109\\
 .11528&.07275&.05748\\
 .09109&.05748&.03628
 \end{pmatrix},\qquad
 m_{sl}=M_{u_s u_l}+.01834\,\mathbf 1\{u_s=u_l=1,\ P_s=P_l\}.
```

For nonadjacent pairs use

```math
m_{sl}=.133+g_{u_{iv}}+g_{u_{rj}},\qquad
 (g_0,g_1,g_2)=(0,.00456,.00945).
```

To verify the rounding, the two ordered coefficients involve the crossed sums of two pairs of bits. Square $`m_{sl}`$ and compare with the product for each of the sixteen bit patterns. The routine `check_coefficients` does this with integers and rationals. Terms involving a site with zero weight can be discarded since the coefficients are positive.

There is a subtlety in this reduction. If the weights become arbitrarily small, letting a nominally active cell retain a discount on products of its neighbors can give an unjustified bound at a support change. The next two steps control this issue before using stationarity in the relaxed problem.

## 2. A lower bound on every occupied mass in the original problem

Normalize $`p=1`$ when convenient, so $`q_s=w_s^2`$. For arbitrary $`p>0`$ use the homogeneous expressions

```math
V=T_{b_*}+\sum_s w_s^2\,\log(w_s^2/p),\qquad
 J=(\sum_s w_s)^2-p.
```

Zero entropy terms are zero. There is a number $`\tau\ge0`$ such that $`V+\tau J\ge0`$ everywhere and equality holds for a maximizing pair with at least two occupied sites. Take the maximum of $`-V/J`$ over pairs with $`V\le0`$ and $`p=1`$, balancing the two array norms by reciprocal rescaling. The common rectangle supplies a point with $`V=0`$. Continuity, the coefficient lower bound and $`H\le\,\log36`$ bound the balanced norms, so this set is compact. A support with just one positive product has $`V\ge d_0>0`$, hence $`J>0`$ throughout this set. Call a maximizing pair a contact.

At a contact, scale both entries of an occupied cell $`s`$ by $`x`$, starting at $`x=1`$, keeping all other entries fixed. Freeze all the original active decisions in the polynomial. This gives an upper bound near $`x=1`$, since the strictly active products remain active there and any omitted subtractions are nonnegative. This upper bound touches zero and has derivative zero. Put $`q=q_s`$, $`u=u_s`$, and denote by $`X_s`$ the terms linear in $`x`$ from the frozen bilinear part and $`\tau J`$. Differentiation gives

```math
X_s+2q(d_u+\log q)=0.
```

On deleting the cell by taking $`x=0`$, all originally active products at other cells remain active since the row and column sums only decrease. Each active product at the deleted cell requires undoing a subtraction of $`L/2`$ times the product of its two corresponding remaining line sums. Each of those sums was less than $`(k-1)`$ times the relevant entry, so the total correction is at most $`E_s=\beta(2-u)q`$. The new entropy expression includes the normalization term $`-(1-q)\,\log(1-q)`$. Consequently

```math
0\le -q(d_u+\log q)-X_s-(1-q)\,\log(1-q)+E_s.
```

Substitution yields

```math
q(-d_2-\log q)+(1-q)\,\log(1-q)\le0 .
```

The left side is zero at zero by continuity, strictly concave on $`(0,1/2)`$, and positive at $`C=.062`$, as checked with rational log bounds. In particular **every occupied mass exceeds $`C`$** at an original contact.

## 3. Relaxed contact and deletion

Consider every support of size $`n\ge2`$ with probabilities $`q_s\ge C`$, every choice of the two bits on that support, and both bits zero elsewhere. Thus $`n\le16`$. Use

```math
W=\sum_s q_s(d_{u_s}+\log q_s)+2\sum_{s< l}m_{sl}w_s w_l,
 \qquad w_s=\sqrt{q_s}.
```

As before, take a maximum $`\lambda`$ of $`-W/J`$ on this compact union. The common rectangle with both bits active gives $`W=0`$, so $`\lambda\ge0`$. It suffices to show that $`\lambda=0`$ and identify the maximizing contacts. Indeed, any original contact maps to a point of this union with $`W\le V`$ and the same $`J`$, giving $`\lambda\ge\tau`$.

At a relaxed contact, the function $`W+\lambda J`$ attains its global minimum zero. Put

```math
A_s=d_{u_s}+\log q_s+\sum_{l\ne s}(m_{sl}+\lambda)w_l/w_s.
```

The weighted mean $`\sum_s q_s A_s`$ is zero. By transferring probability between coordinates, all free sites (those with $`q_s>C`$) have equal $`A_s`$, and each boundary site has $`A_s`$ at least this large. The derivatives on the simplex differ by $`A_s-A_l`$. Since $`nC< 1`$, there is a free site. If any boundary sites exist, one of them has $`A_s\ge0`$.

Delete any site $`s`$ with $`A_s\ge0`$, rescaling the remaining probabilities to sum to one. This preserves the cutoff. A remaining singleton is also nonnegative. The only changes in coefficients on the remaining support come from replacing $`g_{u_s}`$ by $`g_2`$ for pairs that have $`s`$ as a crossed corner. If $`r,c'`$ count the other occupied sites in the row and column of $`s`$, the correction before renormalization is

```math
E_s=2(g_2-g_{u_s})\Big(\sum_{\mathrm{row}}w_l\Big)\Big(\sum_{\mathrm{col}}w_l\Big)
 \le (g_2-g_{u_s})\sqrt{r c'}\,[1-q_s-(n-1-r-c')C].
```

Both sums exclude $`s`$. The inequality is Cauchy–Schwarz followed by twice the geometric mean being bounded by the sum. Multiplying the new value of $`W+\lambda J`$ by $`1-q_s`$ gives

```math
0\le q_s(d_{u_s}+\log q_s)-2q_s A_s-(1-q_s)\,\log(1-q_s)+E_s.
```

It follows that

```math
f_{n,r,c',u}(q_s)\le0,\qquad
 f_{n,r,c',u}(x)=x(-d_u-\log x)+(1-x)\,\log(1-x)
 -(g_2-g_u)\sqrt{r c'}\,[1-x-(n-1-r-c')C].
```

This would be impossible at the boundary. Even replacing $`\sqrt{r c'}`$ by 5 and discarding the other-site cutoff in the bracket gives a strictly positive lower bound for $`f(C)`$ for all three labels. The exact check verifies positivity using each local pattern. Thus the contact is interior, **all $`A_s=0`$**, and the deletion inequality holds at every site.

For each site compute a strict lower bound $`\ell_s`$ for its probability. Start at $`C`$, then advance in steps of .001 up to .135 or $`1-(n-1)C`$, whichever comes first, while positivity of $`f`$ is certified. Strict concavity on $`(0,1/2)`$ ensures positivity everywhere between the certified endpoints. Stopping early only weakens the bound.

## 4. Filters and a global value bound

Stationarity and $`\lambda\ge0`$ imply

```math
\sum_{j\ne s}m_{sj}\sqrt{\ell_j}
 \le \sqrt{\ell_s}(-d_{u_s}-\log \ell_s).
```

Here $`x\mapsto\sqrt x(-d_u-\log x)`$ decreases for $`x\ge C`$, since $`d_0+\log C+2>0`$. For an initial local test use the common lower mass $`C`$, adjacent coefficient $`M_{u_s,2}`$, and nonadjacent coefficient .133 on the left. A later test uses the actual site bounds and the displayed pair coefficients, omitting the nonnegative orientation increment. Also $`\sum_s \ell_s< 1`$.

A label change gives another necessary condition. For $`u_s=1`$ change to 0. For $`u_s=2`$ change to 1 and average the two possible orientations. The diagonal decreases by $`\beta`$, the crossed-corner contributions can only decrease, and each adjacent coefficient increases by at most $`b_u'`$ in this comparison, where $`b'_1=.04253`$, $`b'_2=.02445`$. These bounds follow directly from $`M`$ including the orientation increment. Since the average change in $`W`$ must be nonnegative, Cauchy–Schwarz with $`k'=r+c'`$ gives

```math
\beta^2 \ell_s\le 4(b'_u)^2 k' [1-\ell_s-(n-1-k')C].
```

For the remaining cases define

```math
R_s=d_{u_s}+\sum_{l\ne s}m_{sl}-\log n.
```

One can use any lower bounds on the coefficients in this expression, including omission of the orientation increments. For the full coefficients, the identity underlying the bound is

```math
W=\sum_s q_s R_s+\sum_s q_s\,\log(nq_s)
       -\sum_{s< l} m_{sl}(w_s-w_l)^2 .
```

Define $`h(t)=(t\,\log t-t+1)/(\sqrt t-1)^2`$, continuously extended by $`h(1)=2`$. It is increasing. The derivative of $`h(x^2)`$ is $`2(x^2-1-2x\,\log x)/(x-1)^3`$, whose numerator inside parentheses has derivative $`2(x-1-\log x)\ge0`$ and vanishes at 1. Thus

```math
W\ge \sum_s q_s R_s+\rho\sum_s(w_s-1/\sqrt n)^2,
 \qquad \rho\le h(nC)-.1519n.
```

Indeed, apply $`h(nq_s)\ge h(nC)`$ to the entropy term and use $`m_{sl}\le.1519`$ together with
$`\sum_{s< l}(w_s-w_l)^2\le n\sum_s(w_s-1/\sqrt n)^2`$.
Every case reaching this step has a certified $`\rho>0`$.

Either of two sufficient tests certifies $`W>0`$.

1. $`\sum_s \ell_s R_s+(1-\sum_s \ell_s)\min_s R_s>0`$.
2. All $`R_s+\rho>0`$ and $`\sum_s\rho/(R_s+\rho)< n`$. This follows by minimizing the displayed quadratic in each $`w_s`$ separately over the real line.

If neither test succeeds with the orientation increment omitted, enumerate all assignments of the single active orientation at the sites with $`u_s=1`$ and repeat the tests. The only remaining supports are the two full rectangles with every $`u_s=0`$ and every $`R_s=0`$. For them $`\rho>0`$ forces uniformity at any nonpositive value. Hence $`\lambda=0`$, proving the result. At equality in the original problem, one-sided entries must vanish by strict positivity of their discarded cross terms. On either surviving rectangle the two ordered coefficients for each pair agree, so equality in AM–GM requires $`z_s/t_s`$ constant. Combined with uniform $`q`$ this gives precisely the stated arrays.

## 5. Reproduction and scope of the finite check

From the repository root use Python 3.10 or later with assertions enabled.

```sh
python3 -BS checks/stationary.py
python3 -BS checks/orbits.py
```

Only the first command is required for the proof. It uses integer arithmetic, exact fractions, integer square roots, and explicit enclosing intervals for logs. On $`1\le x\le2`$, with $`t=(x-1)/(x+1)`$, it sums $`2t^j/j`$ for odd $`j\le31`$ and bounds the positive tail by $`2t^{33}/[33(1-t^2)]`$. Reciprocation and removing powers of two cover other arguments. It rounds values outward. All finite tests discard a candidate only when a necessary condition fails or a strictly positive lower bound is established. For $`n=8`$ the diagonal minus $`\log n`$ is exact.

For support enumeration, permute rows into decreasing degree and maximize the resulting binary matrix in row-major lexicographic order over permutations within tied row degrees and arbitrary column permutations. This representative has decreasing row masks within ties and lexicographically decreasing columns. The enumerator enforces the latter condition by remembering adjacent columns still tied on the rows seen so far. Empty rows are trailing and implicit. The enumerator permits duplicates of an orbit, which do not affect the argument. Labels are assigned after generating supports.

The first command prints a table. Its final two columns count label assignments needing orientation checks and the resulting tested orientations. The only cases reaching the orientation check occur at support sizes 6, 7 and 8. [The orbit check](../checks/orbits.py) separately counts support orbits by Burnside's formula and compares canonical signatures from the enumerator for all sizes 2 through 16. It also compares the original and expanded expressions exactly on the stated tests and 256 seeded integer-array pairs. Its decimal gaps are illustrative.

This establishes the specified scalar inequality with its sharp slack. See [the reduction](hits.md) for the argument from multiple hits to one common loss.
