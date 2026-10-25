# Anchor-face transport and its degree-two tangent cycle

Date: 2026-10-25. The three anchored strip chains admit an exact common-chain identity whose complete correction contains only one single-color, single-denominator kernel. Independently, the geometric family intersection with a physical strip face has a definite nonzero compact class: it is the degree-two transfer of a horizontal elliptic cycle. Its two projection branch points are exactly the regular partial intersections already found in the tangent residue. These statements determine a genuine piece of the physical tangent-cycle transport while retaining the seam and collision corrections.

The entry was reread in full. This derivation uses [the anchor kernel identity](one-nome-anchor-descent-period-37.md) and [the normalized family curve](one-nome-rank-three-family-curve-37.md), and awaits separate review. It does not infer a unit coefficient for every isolated Bethe cap or identify the complete physical period with the symmetric current of batch 37.

## Exact chain identity

Use one anchored difference chart $z_1=u_1-u_3$, $z_2=u_2-u_3$, and write $T_i$ for translation of particle $i$ by $-\omega$. On difference-dependent objects,

$$
T_1T_2T_3=1.
\tag{1}
$$

Their height directions are $v_1=(1,0)$, $v_2=(0,1)$, $v_3=(-1,-1)$. Let $C_0$ be the common horizontal real torus, with compatible generic offsets and the same continuation convention for every term. The three cyclic anchored short-strip chains are

$$
C_1=(1-T_2)(1-T_3)C_0,\quad
C_2=(1-T_3)(1-T_1)C_0,\quad
C_3=(1-T_1)(1-T_2)C_0.
\tag{2}
$$

These are sums of translated real tori. The three cyclic coordinate choices have determinant $+1$, so they use one common holomorphic two-form $\Omega=dz_1\wedge dz_2$.

Direct subtraction gives identities of these actual chains:

$$
\boxed{
C_1-C_3=(1-T_2)(T_1-T_3)C_0,
\qquad
C_2-C_3=(1-T_1)(T_2-T_3)C_0.
}
\tag{3}
$$

No replacement by a local residue torus occurs in (3). Every translated vertex and its sign appears explicitly. As a geometric check, the three positively oriented height parallelograms tile the hexagon with consecutive vertices

$$
v_1+v_2,\quad v_2,\quad-v_1,\quad-v_1-v_2,\quad-v_2,\quad v_1.
$$

Their boundaries are different, so this tiling is not an equality of the three individual strip chains.

## Complete denominator-omitted correction

Keep the exact finite traces

$$
E_i=S_if,\qquad S_i=\sum_{m=0}^{L-1}T_i^m,\qquad
G_i=S_jS_kf,\qquad
K_i=\frac{G_i\Omega}{D_jD_k},\qquad D_i=1-\chi_i,
\tag{4}
$$

where $\{i,j,k\}=\{1,2,3\}$ and $L=50$. The finite carry identity is

$$
(1-T_j^*)K_i=\frac{E_k\Omega}{D_k}.
\tag{5}
$$

Pair (3) with the appropriate anchored kernel and apply (5) before taking any residue. Commutativity of the translations gives

$$
\boxed{
\begin{aligned}
\langle C_1,K_1\rangle
&=\langle C_3,K_1\rangle
+\left\langle C_0,(T_1^*-T_3^*)\frac{E_3\Omega}{D_3}\right\rangle,\\
\langle C_2,K_2\rangle
&=\langle C_3,K_2\rangle
+\left\langle C_0,(T_2^*-T_3^*)\frac{E_3\Omega}{D_3}\right\rangle.
\end{aligned}}
\tag{6}
$$

All three physical anchored integrals equal the same unprefactored index integral $\mathcal J$. Summing (6) with the anchor-three integral therefore proves

$$
\boxed{
3\mathcal J
=\left\langle C_3,K_1+K_2+K_3\right\rangle
+\left\langle C_0,(T_1^*+T_2^*-2T_3^*)
\frac{E_3\Omega}{D_3}\right\rangle.
}
\tag{7}
$$

Using the exact anchor-sum identity of batch 37 turns its first term into

$$
\left\langle C_3,
\left(\frac{E_1}{D_1}+\frac{E_2}{D_2}+\frac{E_3}{D_3}-f\right)\Omega
\right\rangle.
\tag{8}
$$

Equations (7)--(8) transport all three anchors to one common chain with a completely explicit correction. They involve only the three single-color traces. They do not set the second term in (7) to zero.

The identities are initially understood where all vertex integrals are regular and then continued as one complete expression, retaining every contour crossing. Because (3) is a finite chain identity, compatible pole indentations preserve it; if a deformation introduces collision or partial-intersection caps, the same caps occur in the paired expression. The correction is therefore fixed by the physical finite carry, not an independently chosen extra term.

## Difference map of the normalized family

Let $C$ now denote the compact genus-two normalization of the anchored ordered family, to distinguish it from the contour symbols $C_i$. The root maps

$$
\pi_i:C\longrightarrow E'=E/\langle a\rangle,
\qquad a=1/3,
$$

have degree two, obey $\sum_i\pi_i=\mathrm{constant}$, and satisfy the norm/pullback relations

$$
\pi_{i*}\pi_j^*=
\begin{cases}[2],&i=j,\\[-1],&i\ne j.\end{cases}
\tag{9}
$$

The actual anchored difference functions are maps to the original elliptic curve,

$$
z_1=u_1-u_3:C\to E,
\qquad z_2=u_2-u_3:C\to E.
\tag{10}
$$

They are well defined under the common $a$-translation used to construct $C$. If $q:E\to E'$ is the degree-three quotient, then $q\circ z_i=\pi_i-\pi_3$. Formula (9) gives

$$
(\pi_i-\pi_3)_*(\pi_i-\pi_3)^*=[6].
$$

Thus $\deg(q\circ z_i)=6$ and

$$
\boxed{\deg z_1=\deg z_2=2.}
\tag{11}
$$

The cross-pairing is equally explicit. For $i\ne j$ in $\{1,2\}$, (9) gives

$$
(\pi_i-\pi_3)_*(\pi_j-\pi_3)^*=[3].
$$

Since $q q^\vee=[3]$ and $q$ is an isogeny, it follows that

$$
\boxed{z_{i*}z_j^*=
\begin{pmatrix}2&1\\1&2\end{pmatrix}_{ij}.}
\tag{12}
$$

The resulting map $\operatorname{Jac}(C)\to E^2$ is an isogeny of degree three. This statement concerns the actual physical difference coordinates, in addition to the $E'^2$ isogeny of batch 37.

## Physical face and transfer class

Choose a horizontal loop $A_\eta\subset E$ avoiding the finitely many branch values and collision images. Let $A_i$ be the short annulus in coordinate $z_i$ whose upper and lower edges differ by $-\omega$. The three-dimensional face chain $\partial A_1\times A_2$ is the usual filling used to convert $C_3=\partial A_1\times\partial A_2$ into a family tube.

Project the upper $z_1$ face to $E^2$. The first coordinate is $A_\eta$, and the second annulus represents a complete elliptic fundamental region. Its intersection with the family, after identifying the $z_2$ seams, is exactly

$$
\boxed{\Gamma_1=z_1^{-1}(A_\eta)=z_1^![A_\eta].}
\tag{13}
$$

Here $z_1^!$ is the ordinary transfer on one-cycles. Every regular preimage appears once. A branch-free horizontal loop can lift either to two degree-one components or to one degree-two component; its total transfer class is the same in both descriptions. The analogous face gives $\Gamma_2=z_2^![A_\eta]$.

This identifies the compact homology class of a genuine face-intersection cycle, not the coefficient of a chosen local cap. The seams are essential: a chosen universal-cover representative of $\Gamma_i$ can be cut into arcs by the other coordinate's strip boundary, and its current must then include the known finite-carry transitions. Forgetting those transitions does not change the geometric compact class but does change the period of a nonperiodic tangent representative.

Orient each transfer by the complex orientation and the positive real direction of $A_\eta$. Formula (12) gives

$$
\boxed{
z_{i*}\Gamma_i=2[A],\qquad
z_{j*}\Gamma_i=[A]\quad(j\ne i),
}
\tag{14}
$$

where $[A]$ is the horizontal elliptic class. In particular,

$$
\int_{\Gamma_1}dz_1=2,\quad
\int_{\Gamma_1}dz_2=1,\quad
\int_{\Gamma_2}dz_1=1,\quad
\int_{\Gamma_2}dz_2=2.
\tag{15}
$$

Both physical face classes are nonzero. If $[B]$ is the nome cycle with $[A]\cdot[B]=1$, the four transfer classes $z_i^![A],z_i^![B]$ have intersection matrix

$$
\begin{pmatrix}0&M\\-M&0\end{pmatrix},
\qquad M=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\tag{16}
$$

They span a sublattice of index three in $H_1(C,\mathbb Z)$, because its determinant is nine and the full genus-two intersection lattice is unimodular. Thus the compact part of the physical face transport is explicitly located in the four-dimensional handle sector. It is not zero merely because the unordered pencil is rational.

## Projection branch and retained partial intersection

Use the Hesse fiber coordinates of batch 37:

$$
x_i^3-\lambda t x_i+(t^3+1)=0,
\qquad
du_i=\frac{c\,dt}{3x_i^2-\lambda t},
\qquad
a_i=3i\sqrt3\frac{x_i}{t}.
\tag{17}
$$

Away from a Weyl discriminant, $dz_1=0$ is equivalent to equality of $3x_1^2-\lambda t$ and $3x_3^2-\lambda t$. Since $x_1\ne x_3$, this means $x_1=-x_3$, hence $x_2=0$. Therefore the two points with $x_2=0$ over $T=t^3=-1$ are branch points of $z_1$. Their ramification is simple: the corresponding $x_2$ has a simple zero as $t$ varies, while the other roots remain nonzero. Riemann--Hurwitz for the degree-two map $C\to E$ gives total ramification two, so these are all its branch points. Cyclically,

$$
\boxed{
\operatorname{Ram}(z_1)=\{a_2=0\},\qquad
\operatorname{Ram}(z_2)=\{a_1=0\},\qquad
\operatorname{Ram}(z_1-z_2)=\{a_3=0\}.
}
\tag{18}
$$

All six points in (18) are regular particle configurations, not Weyl or chiral collisions. At the first pair, the middle root $u_2$ is a flex of the degree-three embedding, so $u_1+u_3=2u_2$ and $z_1=2z_2$ on $E$. Swapping particles one and three exchanges the pair and sends its two $z_1$ branch values to their negatives.

The normal residue of the anchor-three carry has precisely the denominator associated with this branch locus:

$$
(1-T_1^*)\eta_3
=\operatorname{Res}_{F}\frac{E_2\Omega}{D_2}.
\tag{19}
$$

Consequently the partial intersections retained in batch 37 occur at the branch points of the very elliptic projection whose horizontal transfer is the physical face class (13). This identifies their geometric role in transport. It does not assert cancellation of the simple-denominator residue at those points: such cancellation would require the complete numerator or an additional paired-current argument.

## Actual selected family tube

The face construction gives more than the compact homology class. Set

$$
H_2=\frac{E_2\Omega}{D_2},\qquad
\eta_3=\operatorname{Res}_F K_3,\qquad
\beta_2=\operatorname{Res}_F H_2.
\tag{20}
$$

Here the normal-residue convention is the coefficient of $dq/q$ in $dq\wedge dt$, with $q$ normal to the family. Choose the horizontal $z_1$ loop to avoid the finite branch, collision, and additional polar images, and retain all nonfamily polar tubes separately. In the first $z_2$ contour reduction, the complete short strip contains one lift of each of the two family points over a generic $z_1$. Its selected family tube therefore has unit incidence on every local lift of the transfer cycle $\Gamma_1$.

The upper $z_1$ face gives $2\pi i\int_{\Gamma_1}\eta_3$. The sign is fixed by the convention just stated: the negative annulus orientation contributes a minus sign, while writing $dz_1\wedge dz_2$ in normal-first order contributes the second minus sign. The lower face is its $T_1$ translate, with the same indented paths and normal tubes. Pairing the two faces and using (19) gives

$$
\boxed{\mathcal J_{F,3}^{\mathrm{selected}}
=2\pi i\int_{\Gamma_1}\beta_2.}
\tag{21}
$$

This is the contribution of the selected complete regular-family tube in this iterated physical contour reduction. Other Bethe-divisor tubes and collision caps remain separate terms in the full index. Equation (21) does not identify the whole index with a family contribution.

The second-coordinate seam ambiguity cancels exactly after this first carry. Indeed,

$$
(1-T_2^*)H_2=f\Omega,
\qquad
\boxed{(1-T_2^*)\beta_2=\operatorname{Res}_F(f\Omega)=0}
\tag{22}
$$

on the regular family. The physical numerator is holomorphic there. Thus cuts of $\Gamma_1$ at $z_2$ strip seams have matching tangent currents; their endpoints and corners cancel in the complete selected family tube. This is an exact current identity, rather than a claim that an individual double-pole representative is periodic. At excluded collision points the separate collision currents must still be retained.

## Complete two-sheet horizontal integral

The Hesse expressions give a particularly short scalar formula for (21). Since $\delta=(x_1-x_2)(x_1-x_3)(x_2-x_3)$ and $\sum_i x_i=0$,

$$
dz_1=c\left(\frac1{P'(x_1)}-\frac1{P'(x_3)}\right)dt
=\frac{3c x_2}{\delta}\,dt.
\tag{23}
$$

Combining $\beta_2=E_2J\,dt/a_2$ with $J=3c^2/\delta$ gives

$$
\boxed{\beta_2
=\frac{c\,t\,E_2|_F}{3i\sqrt3\,x_2^2}\,dz_1.}
\tag{24}
$$

The factor $t/x_2^2$ is invariant under the common $a$-translation, so it is a function on the anchored normalization. For a fixed lift of $z=z_1$ on the horizontal loop, define the complete two-sheet trace

$$
\mathcal B_2(z)=\frac{c}{3i\sqrt3}
\sum_{p\in z_1^{-1}(z)}
\frac{t(p)E_2(p)}{x_2(p)^2}.
\tag{25}
$$

The sum includes both preimages with multiplicity. Its finite numerator is exactly $E_2=\sum_{m=0}^{L-1}f(u-m\omega e_2)$, so no complete two-color trace or first normal derivative is required. Equation (22) makes (25) independent of the choice of the $z_2$ strip representative. It is periodic under $z\mapsto z+1$; no short-nome periodicity in $z$ is assumed.

The actual selected period is consequently

$$
\boxed{\mathcal J_{F,3}^{\mathrm{selected}}
=2\pi i\int_{A_\eta}\mathcal B_2(z)\,dz.}
\tag{26}
$$

Formula (26) is a one-dimensional integral of an explicitly specified complete degree-two trace along the original horizontal physical face. Its poles at the branch values of (18), and any collision images, remain in the contour prescription. A complete cluster that includes other divisor branches can change their apparent local residue accounting; no branch-point pole is deleted solely because it is a ramification point of the family projection.

## Global midpoint component

The extra divisor meeting the family is global and elementary. In the anchored chart,

$$
D_2=1-S(z_2)S(z_2-z_1).
\tag{27}
$$

Since $S(w)S(-w)=1$, it vanishes on the elliptic midpoint curve

$$
\boxed{M_2=\{2z_2=z_1\text{ on }E\}
=\{(z_1,z_2)=(2w,w):w\in E\}.}
\tag{28}
$$

The projection $M_2\to E_{z_1}$ is the unramified doubling map of degree four. Over a regular generic $z_1$, the full equation $D_2=0$ has degree six by the finite-fiber calculation of batch 35. The family contributes degree two by (11), and $M_2$ contributes degree four. Both are generically reduced and distinct. Therefore, away from the deleted particle-collision locus, the complete zero divisor is exactly the family plus the midpoint curve. There is no further generic component.

At a regular point with $x_2=0$, two family roots and one midpoint root meet in the $z_2$ fiber. Thus the relevant ordinary fiber cluster has three roots, even though the family trace alone has two sheets. This distinguishes the selected-family pole from the complete-cluster current.

The boundary intersections are fixed as well. The map $2z_2-z_1:C\to E$ has degree

$$
(-1,2)\begin{pmatrix}2&1\\1&2\end{pmatrix}
\binom{-1}{2}=6.
$$

Its zero divisor contains the two regular points in $\{a_2=0\}$ and all four normalized string branches, since each anchored exact-string configuration obeys $2z_2-z_1=0$. These six distinct points exhaust the degree, so every zero is simple and there are no further intersections on the normalization. In particular, each physical string configuration is approached by two family branches meeting the same midpoint curve.

For a generic midpoint $w$, let $g(w)=\partial_w\log S(w)$, which is even. Then

$$
\partial_{z_2}D_2\big|_{(2w,w)}=-2g(w).
$$

With the normal-first convention used above, the midpoint current is therefore

$$
\boxed{\beta_{M_2}
=\frac{E_2(2w,w)}{2g(w)}\,dz_1.}
\tag{29}
$$

Its pushforward is the complete sum over the four solutions of $2w=z_1$. At a family/midpoint intersection, the complete three-root fixed-contour residue, rather than its separate family and midpoint terms, is the object that continues through the collision. Equations (25) and (29) supply both explicit pieces; the cancellation and the remaining physical gamma-pole accounting must be performed on their complete combination.

## Remaining relative datum

Equations (7)--(8) give an exact common-chain assembly; (13)--(18) determine the compact class and branch endpoints of its family-face transport; and (21)--(26) fix the selected regular-family tube with unit local transfer incidence and cancel its second-coordinate seam current. The remaining terms are the other divisor tubes, the puncture-loop changes caused by continuation of the horizontal loop, and the associated collision or partial-intersection caps. Their complete assembly, and the evaluation of the explicit horizontal integral (26), remain necessary for the full physical trace.
