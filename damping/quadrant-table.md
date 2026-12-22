# Four arbitrary distributions on two saved blocks

[Research home](../README.md) · [Amplitude damping](README.md) · [Two blocks and noisy reports](../contents.md#two-blocks-and-noisy-reports) · [Checks](../checks/README.md#short-bank)

Split the five names on each block into two nonempty color
classes. The two splits can be different. Bob's answer can
depend on both survivors' colors. For each of the four color pairs he
can choose **any probability distribution** on the same finite
set of answers. The four distributions can have overlapping
supports, zeros and entirely different biases.

**The best silent yield is still an upper bound.** In the
[ordered five-site experiment](first-tests.md) on two saved
blocks the yield in nats satisfies

```math
                   Y=H(X\mid E,S,R)\le\ln 6 .
```

[Why the prices cancel](quadrant-prices.md) ·
[Small probabilities](quadrant-small.md) ·
[Singleton colors](quadrant-singleton.md) ·
[Covering the continuum](quadrant-checks.md) ·
[Run the checks](../checks/README.md#short-bank)

If both colorings split two names from three, **every such
report attains the bound with a suitable preparation and reply**.
For a bit, all four red probabilities in the four quadrants
can be chosen independently in $`[0,1]`$. This includes the
neutral grids in the [three-probability comparison](ternary.md).
The upper bound also holds if either or both colorings isolate
one name.

Equivalently, write the whole answer distribution at each of
the 25 cells. Beating silence requires at least three distinct
rows or at least three distinct columns of this array. Otherwise
group equal rows and equal columns, subdividing a single group
arbitrarily if necessary. These groups give the two colorings.
The result leaves general reports and unrestricted distillation
open.

## What Alice can change

Use the [encoding of Abdelhadi, Jochym-O'Connor, Siddhu and
Smolin](first-tests.md#which-measurement-is-being-tested).
The word $`A=(A_1,A_2)`$ gives two occupied names on each axis,
hence a rectangle with four corners $`C(A)=A_1\times A_2`$.
Call the occupied pair on each axis an edge.
Alice chooses any joint law $`\pi`$ on the 100 rectangles, shared
by all answers. The survivor X is a fair corner given A. The
loss E is its diagonal opposite $`e_A(X)`$, unseen by both labs.

Write $`b_s(x)`$ for Bob's probability of answer s at x. Alice
can use any joint distribution $`q_s(r\mid A)`$ on replies r
that separate the two occupied names on each axis. On each
axis she can isolate a name or split two names from three.
Her cuts are free to cross the colors. There are 225 cut pairs in all
and 64 choices at each A. The reply law must be the same
through all four orientations at fixed A and s. A history has
mass

```math
                \tfrac14\pi(A)b_s(x)q_s(r\mid A).
```

Use one positive diagonal square root per actual outcome. After
the side and opposite-site announcements, the masses normalized
at fixed loss and messages give the squared Schmidt coefficients.
This gives the stated entropy on repetition, with $`\ln 2`$ nats
per ebit.

For equality on balanced colorings, choose independent uniform
edges crossing the colors and reply with those very cuts. At
each loss the survivors are uniform on the opposite quadrant.
No answer of positive conditional probability changes that
uniform law. The four sizes 4, 6, 6 and 9 occur equally often
before the report. Averaging their logs gives $`\ln6`$.

## Why the answers must be considered together

The usual [line price](quadrant-prices.md) adds up to $`\ln6`$
over answers. It can **underestimate** the contribution of
one answer even in this family.

On both axes put names 0 and 1 in class 0 and the other
names in class 1. Give red the four probabilities
$`b=(1,0,0,1/6)`$ in order 00, 01, 10, 11 of the class labels.
Blue gets the complements. With probability $`3/8`$ choose both
edges independently and uniformly between $`\{0,1\}`$ and
$`\{2,3\}`$. Otherwise choose both independently and uniformly
between $`\{4\}`$ and $`\{2,3\}`$. Always separate $`\{2,3\}`$ from
the rest on both axes on this support. The [history check](quadrant-checks.md#the-original-histories)
gives

```math
          .020 < Y_b-\mathrm E_\pi L_A(b) < .021 .
```

Here $`Y_b`$ includes the probability of red. The full yield is
only about 1.016 nats. The proof allows a signed adjustment to
the price at each rectangle. It pairs answers so the adjustments
cancel even when Alice uses different replies.

This computer-assisted proof was developed in Codex under Chris
Hadad's direction. See the [contribution record](../AI-ASSISTANCE.md).
