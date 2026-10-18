# Outward attached current

Date: 2026-10-18. The fixed-deficit attached current is jointly holomorphic in the exterior chamber $|t|,|u|>1$ when the frozen roots lie in a sufficiently thin common annulus and the source is holomorphic on the required product annulus. No inequality between the two positive scalar radial gaps is needed. A simultaneous outward deformation gives the same positive Young lists as the canonical interior construction. Its complete contour identity then proves holomorphy by induction on the number of auxiliary variables. This argument does not replace the current by a product of annular differences and gives no uniform norm as the scalar gaps vanish. The new deduction awaits independent review.

## Current and local domain

Use the kernel of [double-scalar-attached-current.md](double-scalar-attached-current.md):

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
c=\frac{1-tu}{(1-t)(1-u)}.
$$

For $r$ frozen roots $V$ and $d$ auxiliaries $X$, put

$$
K_{d\mid r}(X;V)
=\prod_{a<b}Q(x_a/x_b)\prod_{a,j}Q(x_a/v_j),
$$

$$
a_d^{(r)}[F](V)
=\frac1{d!}\int_{\Gamma^{\rm att}_{d\mid r}}
K_{d\mid r}(X;V)F(V\cup X)\,d\mu(X),
\qquad a_0^{(r)}[F]=F(V).
\tag{1}
$$

The meromorphic definition of (1) is the canonical positive Young sum, with its actual $d!$ auxiliary labelings. In particular,

$$
\mathcal G_{r+D,r}(V)
=c^{r+D}\mathscr Q_r(V)\,a_D^{(r)}[F](V),
\qquad
\mathscr Q_r(V)=\prod_{i<j}Q(v_i/v_j).
\tag{2}
$$

Fix a parameter point with $|t|,|u|>1$. On a sufficiently small open parameter neighborhood choose constant bounds

$$
1<q_{\min}\le |t|,|u|\le q_{\max},\qquad
v_{\min}\le |v_j|\le v_{\max},\qquad
\frac{v_{\max}}{v_{\min}}<q_{\min}.
\tag{3}
$$

Choose fixed radii, with strict margins,

$$
\frac{v_{\max}}{q_{\min}}<R_-<v_{\min},
\qquad R_0>v_{\max},
\qquad R_j>q_{\max}R_{j-1}\quad(1\le j\le D).
\tag{4}
$$

The source $F$, symmetric in its $r+D$ variables, must be jointly holomorphic on a neighborhood of the product annulus containing all radii from $R_-$ to $R_D$, including all frozen roots. The radii and source neighborhood remain fixed on the chosen parameter neighborhood. A Laurent polynomial source satisfies this condition everywhere in the exterior chamber. For an analytic source with a prescribed gauge annulus, (4) must fit inside that annulus; this is a source-domain restriction, not an anisotropic scalar-gap condition.

## Outward support

At generic parameters, start all auxiliary circles at $R_-$ and enlarge their common radius to $R_D$, keeping the roots frozen. Arbitrarily small distinct fixed offsets of the auxiliary logarithmic radii resolve simultaneous crossings. These offsets are smaller than the scalar radial gaps and the finite relevant content-radius separations. Ratios of still free auxiliary radii therefore never meet a scalar pole.

The initial circles lie outside every inverse root pole $v_j/t,v_j/u$ and inside every forward root pole $tv_j,uv_j$. At a residue, freeze the captured value and continue enlarging the circles of the unassigned variables.

The corner formula in [double-scalar-grouping.md, equation (10)](double-scalar-grouping.md) has forward candidates $\chi_a$ and reverse candidates $\chi_a/(tu)$. For a positive Young diagram:

* An interior reverse candidate is an already occupied southwest box.
* An axis reverse candidate is $t^{i-1}/u$ or $u^{j-1}/t$, strictly below the radius of an already occupied parent.

Every occupied parent was captured before the current outward frontier. Every reverse candidate is consequently behind that frontier, including candidates such as $t^2/u$ whose absolute radius may exceed one. Conversely, a new forward corner has radius strictly larger than each parent that makes it addable and is crossed later. Duplicate occupied contents cannot be captured again.

Induction on captures therefore gives exactly positive Young diagrams attached to the original roots. Every diagram with $d$ nonroot boxes has depth at most $d$, so (4) puts all its contents inside $R_d$. A label assignment to the nonroot boxes specifies one chronological radial order, and each box is addable at its turn. Hence there are exactly $d!$ assignments per ordered Young list, with no tableau factor. The positive logarithmic residues are the same rational corner weights as in the interior construction.

The resulting codimension-$d$ attached residue sum is thus the meromorphic current (1). In the contour identity, its sign is $(-1)^d$: an inner-circle integral equals the outer-circle integral minus the intervening positively oriented residues.

## Complete deformation identity

Define the unnormalized ordinary integral

$$
I_D(R;V,F)=
\int_{|x_1|=\cdots=|x_D|=R}
K_{D\mid r}(X;V)F(V\cup X)\,d\mu(X).
\tag{5}
$$

For $d$ captured variables and $D-d$ remaining variables $Y$ on the final circle $R_D$, define

$$
K_{\rm free}(Y)=\prod_{a<b}Q(y_a/y_b),
$$

$$
F_Y(Z)=F(Z\cup Y)
\prod_{z\in Z}\prod_{y\in Y}Q(z/y),
\qquad Z=V\cup X.
\tag{6}
$$

The source $F_Y$ is symmetric in all $r+d$ variables of $Z$. In particular, its root–spectator factors $Q(v_j/y)$ are included; omitting them would destroy that symmetry.

Expanding the simultaneous outward deformation into its continuing and residue branches gives

$$
\boxed{
\frac{I_D(R_-;V,F)}{D!}
=\sum_{d=0}^{D}
\frac{(-1)^d}{(D-d)!}
\int_{|Y|=R_D}
K_{\rm free}(Y)\,
a_d^{(r)}[F_Y](V)\,d\mu(Y).
}
\tag{7}
$$

For $d=D$ the integral is empty and the summand is $(-1)^D a_D^{(r)}[F]$. For $d=0$ it is $I_D(R_D;V,F)/D!$.

To check the coefficient, choose the $d$ captured labels in $\binom Dd$ ways. Their labeled residue sum is $d!a_d$. Division by the original $D!$ leaves $1/(D-d)!$. The remaining variables stay on their common moving circle until the final boundary; they never become additional frozen roots. All their interactions with the roots and captured variables are exactly those in (6).

This is a finite residue-theorem identity at generic parameters. It is not the integral over $(C_{R_D}-C_{R_-})^D$. The latter moves auxiliary variables independently, crosses free-pair poles, and has additional terms.

## Holomorphy induction

Prove the assertion for every $r$ and every symmetric jointly holomorphic source by induction on $D$. The case $D=0$ is immediate.

Both ordinary boundary integrals in (7) are jointly holomorphic. At $R_-$, inverse root poles are strictly inside and forward root poles strictly outside. At $R_D$, all root poles lie strictly inside. On either common auxiliary torus, free-pair ratios have modulus one, whereas $|t|,|u|>1$. No kernel denominator meets either boundary.

Consider a term with $d<D$. A spectator on $|y|=R_D$ introduces possible poles in a source variable $z$ only at

$$
z=ty,\ uy,\ y/t,\ y/u.
$$

By (4),

$$
\frac{R_D}{q_{\max}}>R_{D-1}\ge R_d.
\tag{8}
$$

All these poles are outside the entire shorter $d$-variable sweep. Thus $F_Y$ is a valid symmetric holomorphic source for the induction hypothesis, on a fixed neighborhood uniformly for $Y$ on its compact outer torus. That hypothesis makes $a_d^{(r)}[F_Y](V)$ jointly holomorphic in the original parameters and in $Y$. Its outer integral is therefore jointly holomorphic.

Solving (7) for its top term now gives

$$
a_D^{(r)}[F]
=(-1)^D\left[
\frac{I_D(R_-;V,F)}{D!}
-\sum_{d=0}^{D-1}
\frac{(-1)^d}{(D-d)!}
\int_{|Y|=R_D}K_{\rm free}(Y)
a_d^{(r)}[F_Y](V)\,d\mu(Y)
\right].
\tag{9}
$$

Every term on the right is jointly holomorphic. Since (9) agrees with the meromorphic Young sum on the generic open set, it extends that sum through all collisions in the neighborhood. This includes mixed scalar hook collisions and mixed-sign center divisors. The induction also applies to holomorphic parameter families of sources, which is required for (6).

The prefactors in (2) are holomorphic under (3): no root ratio has modulus $|t|^{\pm1}$ or $|u|^{\pm1}$, and $t,u\ne1$. Therefore the full fixed-deficit integrand $\mathcal G_{r+D,r}$ is jointly holomorphic as well, including at center diagonals.

## A normalization check

The one-color kernel

$$
Q_q(z)=\frac{(1-z)(1-z^{-1})}{(1-qz)(1-q/z)}
$$

with $q=2$, one root at 1, $D=2$, and $F=1$ gives a short check of (7). Take $1/2<R_-<1$ and $R_2>8$. Direct residues give

$$
I_2(R_-)=\frac1{28},\qquad
I_2(R_2)=\frac1{12},\qquad
\int_{|y|=R_2}a_1[F_y]\,d\mu(y)=\frac1{24},
\qquad
a_2=\frac1{56}.
$$

Thus

$$
\frac{I_2(R_-)}2
=\frac{I_2(R_2)}2-\frac1{24}+\frac1{56}.
$$

The corresponding product-annulus projection gives a different value. The lower-current spectator term in (7), rather than an annular product, is essential.

## Consequence and limitation

For roots on a common circle, every exterior scalar point admits a local choice of (3)–(4). The holomorphy conclusion has no requirement such as $\log|t|>C_D\log|u|$. The neighborhoods may shrink as either modulus approaches one.

This proves the cancellation of mixed-sign center poles in the complete fixed-$D$ group. For Laurent polynomial sources, any bounded mixed-sign divisor $v_i/v_j=t^a u^b$ meets such a common-radius exterior domain on a nonempty open part of that divisor; its rational principal-part coefficient consequently vanishes identically. Holomorphic sources are already covered locally by the parameter-family argument above.

No classification of every reverse residue flag is needed for this conclusion. The direct outward construction has positive Young support, and the full deformation identity proves that different representations at a mixed collision combine within the same $D$. A positive root merger is different: a relation $v_j=t^a u^b v_i$ with $a,b\ge0$, $a+b>0$, is excluded by (3). Extending the root contour through such a divisor requires its merger residue and may increase the deficit. Neither that merger theorem nor a fixed-width norm for the current follows from (9).

## Scalar pole order

The holomorphy theorem removes every mixed scalar hook divisor in the complete fixed-$D$ density. Indeed, every irreducible factor of $t^a-u^b$, with $a,b>0$, has a nonempty open part in $|t|,|u|>1$, including factors $t^{a/g}-\zeta u^{b/g}$ when $g=\gcd(a,b)$. Choose generic roots in a common thin annulus there. For a Laurent polynomial source, the theorem makes the rational principal part vanish on that open part, hence identically along the irreducible divisor. Normal Laurent approximation on the required source annulus gives the same cancellation for jointly holomorphic source families. Source singularities themselves are outside this assertion.

The remaining activity poles have a sharper bound than the number of boxes. Let $\lambda_1\ge\lambda_2\ge\cdots$ be the row lengths, $w=\lambda_1$, and put missing row lengths equal to zero. At a primitive $k$-th root of $t$, with $u$ generic, the arm-leg activity formula gives

$$
\operatorname{poleord}_t A_\lambda
=\sum_{j\ge1}\left\lfloor\frac{\lambda_j-\lambda_{j+1}}k\right\rfloor
-\left\lfloor\frac{w-1}k\right\rfloor
\le1.
\tag{10}
$$

Here a negative value denotes a zero. The denominator count comes from the leg-zero boxes: row $j$ contributes pure factors $1-t^m$ for $1\le m\le\lambda_j-\lambda_{j+1}$. In the numerator, only the nonroot boxes in row zero contribute, giving the second floor. All other factors are nonzero for generic $u$.

The first sum is at most $\lfloor w/k\rfloor$. A positive order in (10) occurs exactly when every difference $\lambda_j-\lambda_{j+1}$ is divisible by $k$, equivalently when every row length is divisible by $k$; its order is then exactly one. For $k\ge2$ this requires $|\lambda|\ge k$, and hence deficit $|\lambda|-1\ge k-1$. Thus, for generic centers away from center-merger denominators,

$$
\boxed{
\operatorname{poleord}_{\Phi_k(t)}\mathcal G_{N,r}
\le\left\lfloor\frac{D}{k-1}\right\rfloor
\quad(2\le k\le D+1),
\qquad
\operatorname{poleord}_{t=1}\mathcal G_{N,r}\le r=N-D.
}
\tag{11}
$$

There is no pure $t$ activity pole at a root of unity of order $k>D+1$. The column-height argument gives the identical statements for $u$. For $k=1$, each individual activity has a simple pole, which explains the bound $r$.

Writing $\Phi_k$ for the cyclotomic polynomial, the product

$$
(1-t)^r(1-u)^r
\prod_{k=2}^{D+1}
\bigl[\Phi_k(t)\Phi_k(u)\bigr]^{\lfloor D/(k-1)\rfloor}
\tag{12}
$$

therefore clears the scalar activity poles of the grouped density, including joint $t$- and $u$-root intersections. The mixed hook factors have already been removed as divisors, so they cannot reappear only at such an intersection. This statement assumes source holomorphy and a neighborhood avoiding center-merger divisors. It does not bound the additional singularity where a center-merger divisor itself collides with a scalar root.
