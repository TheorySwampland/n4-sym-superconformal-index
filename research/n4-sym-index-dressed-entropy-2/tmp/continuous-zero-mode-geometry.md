# Continuous zero-mode geometry

Date: 2026-10-28. Fifteenth analytic batch, starting from e8f2f40. Status: exact unsymmetrized level pushforward, a canonical completed zero packet, an explicit transport-boundary formula, and a local Weyl-quotient residue lemma. The final [parent theorem](../work/continuous-zero-mode-pressure.md) now assigns and bounds the complete three-coset packets through the coherent proper trace; the local formulas here do not identify an older individual side cap with the canonical filling. The exploration entry and fifteenth coordination were read in full. No standard determinant was rederived and no parameter scan was used. New derivations await independent review.

The input is the whole three-coset source divided by every nonzero $H$-character normal block on $Y\le m/\log^8m$, together with the exact invariant-subspace reduction. Its scalar restriction to the continuous curve is controlled, but that restriction alone does not evaluate the unsymmetrized zero-mode current. This note retains the complete first normal jet and distinguishes the intrinsic level completion from the actual original transport cap.

## Exact primitive chart

Let $F_1=1-A_1$ and $F_2=1-A_2$ be the actual two reduced Bethe equations after hard elimination, with every coordinate and logarithmic-equation unit retained in the density. On a regular part of the continuous curve choose a chart

\[
h=F_2,\qquad t\text{ a curve coordinate},\qquad
F_1=hL(h,t).
\tag{1}
\]

Write the full reduced form as

\[
\Psi=
\frac{P(h,t)\,dh\wedge dt}
{(2\pi i)^2h^2L(h,t)}.
\tag{2}
\]

Thus $P$ includes the full hard-reduced physical source and the Jacobian of the coordinate change. It is not replaced by its value at $h=0$.

The complete normal residue is

\[
\boxed{
\eta=
\left.\partial_h\!\left(\frac{P(h,t)}{L(h,t)}\right)\right|_{h=0}
\frac{dt}{2\pi i}.}
\tag{3}
\]

It contains both the transverse source jet and the transverse equation jet. In particular, changing $P$ by $hJ$ while leaving its curve value fixed changes (3) by $J(0,t)\,dt/[2\pi iL(0,t)]$. There is no general reason for that change to have zero periods.

For the degree-three quotient fiber, with inverse logarithmic velocities $v_X,v_Y,v_Z$, the intrinsic ratio is

\[
\boxed{L_0(t)=L(0,t)=\frac{v_X}{v_Z}
=\frac{K(Z)}{K(X)}.}
\tag{4}
\]

The three cyclic choices of $(F_1,F_2)$ cover ordinary ramification points: if one equation is a bad primitive local defining function, another remains available. A simultaneous failure is a triple fiber and is treated below rather than divided out.

## Canonical level and generic target

Fix $r>0$ outside the moduli of critical values and end values of $L_0$. For sufficiently small $\epsilon>0$, the actual level

\[
|F_2|=\epsilon,\qquad |F_1|=r\epsilon
\tag{5}
\]

projects to the deformation of

\[
\gamma_r=\{|L_0|=r\}
=\partial\{|L_0|<r\}.
\]

Every inverse branch is retained. Generic nearby constant targets satisfy $h=\epsilon_2$ and $L(\epsilon_2,t)=\epsilon_1/\epsilon_2$ in the same chart; no chosen root is separated from the rest of that inverse fiber.

The exact level formula is

\[
\boxed{
\int_{\Gamma_r}^{(F_1,F_2)\ {\rm orientation}}\Psi
=-\int_{\gamma_r}\eta.}
\tag{6}
\]

Here $\gamma_r$ has the positive boundary orientation of $\{|L_0|<r\}$. The minus sign is required because

\[
d\arg F_1\wedge d\arg F_2
=-d\arg h\wedge d\arg L.
\]

To prove (6), use $(h,L)$ as coordinates on each inverse branch. The coefficient is $P/L_t$, and the $h$-circle selects its first derivative at fixed $L$. Returning to the $t$ coordinate gives

\[
\left.\partial_h\!\left(\frac P{L_t}\right)\right|_L
\frac{dL}{L}
=
\left.\partial_h\!\left(\frac P L\right)\right|_t dt
-d_t\left.\left(\frac{P L_h}{L L_t}\right)\right|_{h=0}.
\tag{7}
\]

The last term is an exact differential on the closed lifted level. This proof includes the motion of the level; replacing it by a fixed tangent circle without (7) would omit a term. A common continuation includes complete Laurent boundary groups if inverse branches meet.

At fixed rank, a complete packet boundary avoiding the actual denominators has a holomorphic target germ. A sufficiently small centered target average recovers its value at the physical target. This assertion concerns that fixed complete boundary. It does not say that a transported open cap has the same value, or that the packet integral is constant at nonzero target.

## Fixed-degree geometry

On the ordered quotient-fiber normalization, the projections to each edge point have degree two. The logarithmic derivative $K$ has at most four simple poles on the elliptic curve. Consequently

\[
\deg L_0\le16.
\tag{8}
\]

The ordered curve has genus four in the regular case. Singular limits retain its normalization and complete local branches. A nonconstant $L_0$ therefore has at most $2\deg L_0+6\le38$ critical points, counted with multiplicity. Constant components either contribute no level at a chosen radius or are retained as exceptional target levels; one can avoid their finitely many values.

All intrinsic end ratios are explicit. Electric and ordinary two-edge ramification ends give $0,\infty,-1$. At an ordinary vector fiber, the relation $K(v)=-2K(0)$ gives ratios in $\{1,-2,-1/2\}$. At a triple vector fiber the limiting ratios have unit modulus. Thus one may choose

\[
\boxed{r\in[5/4,7/4]}
\tag{9}
\]

at a fixed positive distance from the moduli of the remaining finitely many critical values. The distance can be chosen independently of rank because the number of excluded values is bounded. This retains all branches and avoids every end in target-ratio space.

The complete standard determinant theorem also gives a quantitative geometric anchor. For each nonzero order-three point $t$ of $E/H$, let $J/H=\langle t\rangle$. The two standard characters of $J$ trivial on $H$ have the actual eigenvalue

\[
\Lambda_{J,\pm}=3\sum_{h\in H}k(t+h).
\tag{10}
\]

The full standard product lower bound and the uniform polynomial upper bounds on its other eigenvalues imply an individual lower bound $\exp[-o(N^2)]$ in (10), uniformly over the four order-three lines. These are exactly the nonvector triple-fiber degenerations: a triple fiber at $t$ has Abel sum $3t=0$.

There is an explicit fixed-degree certificate for this statement. In the projection presentation

\[
z=\frac{Y}{X-E},\qquad
Y^2=4X^3-g_2X-g_3,
\]

the fiber polynomial is

\[
P_z(X)=X^3-\frac{z^2}{4}X^2+
\left(\frac{Ez^2}{2}-\frac{g_2}{4}\right)X
-\frac{E^2z^2+g_3}{4}.
\]

Put $D(z)=\operatorname{disc}_X P_z$ and

\[
\begin{aligned}
H(E)={}&-432E^4g_2-864E^3g_3+72E^2g_2^2\\
&+216Eg_2g_3+g_2^3+108g_3^2.
\end{aligned}
\]

Direct polynomial expansion gives

\[
\boxed{
\operatorname{disc}_zD
=\frac{(g_2^3-27g_3^2)(-4E^3+Eg_2+g_3)H(E)^6}{2^{56}}.}
\tag{11}
\]

For

\[
\psi_3(X)=3X^4-\frac32g_2X^2-3g_3X-\frac{g_2^2}{16},
\]
\[
F_E(X)=4X^3+g_2X+2g_3-E(12X^2-g_2),
\]

one has

\[
\boxed{\operatorname{Res}_X(\psi_3,F_E)
=-4(g_2^3-27g_3^2)H(E).}
\tag{12}
\]

If $R=(1+kz)/(1-kz)$, then at a nonzero order-three point,

\[
K(t)=\frac{kF_E(X_t)}
{(X_t-E)^2-k^2Y_t^2}.
\tag{13}
\]

The denominators in (13) are physical electric-divisor factors. The inherited low-torsion clearance controls them; the elliptic discriminant costs only $\exp[O(Y)]$. Equations (10)–(13) therefore control the nonvector discriminant on the selected regulator without assuming an unanchored generic separation. The polynomial expansions were checked exactly with SymPy; their reproducible source is [continuous_zero_mode_discriminant.py](continuous_zero_mode_discriminant.py).

The affine projection chart $E=\infty$ contains the triple vector fiber. It is not covered by a lower bound on nonzero order-three eigenvalues. It is retained by the local quotient construction below.

Given the separate normal-jet bound of the form $\exp[o(N^2)]$ times a fixed contact-pole weight, these fixed-degree charts bound the whole intrinsic level (6) by $\exp[o(N^2)]$. Complete end groups are evaluated on their surrounding boundaries; their individual nearby residues need not be separated. This is a bound for the intrinsic level after the stated hard reduction. Identifying all original end branches with that hard-reduced packet still requires the actual local current transformation, especially at an electric base locus.

## Canonical completion

Let $\nu_a$ be the intrinsic simple-pole form produced by one unit of the actual gamma period carry. The normal residue (3) is generally not a single-valued meromorphic form on the quotient curve. Its changes under period lifts are the already derived gamma cocycles.

For arbitrary $H$, the total vertical carry of a quotient-period translation $\lambda\in L_H$ is

\[
\ell_\lambda=m\,\frac{\operatorname{Im}\lambda}
{\operatorname{Im}\tau}\in\mathbb Z.
\tag{14}
\]

This follows by summing the actual carries in the permutation of the $m$ points of a coset. The scalar hard density transforms by $A_{{\rm eff},a}^{\ell_\lambda}$. The familiar factor $m$ is the particular original nome shift $\lambda=\tau$, not every short quotient period.

Use the physical heights $H_a=m\,\operatorname{Im}v_a/\operatorname{Im}\tau$ of the original coset representatives. Then

\[
\widehat\eta=\eta-\sum_aH_a\nu_a,\qquad
d\widehat\eta=-\mathcal K,\qquad
\mathcal K=\sum_a dH_a\wedge\nu_a
\tag{15}
\]

descend with the chosen normal prescription and its exact tangential differentials.

Let $D_r=\{|L_0|<r\}$ on the normalized curve, and remove small disks around every puncture it contains. Denote the positively oriented boundary of their union by $c_r$. Stokes gives the exact canonical packet

\[
\boxed{
\int_{\gamma_r}\widehat\eta+
\int_{D_r\setminus{\rm disks}}\mathcal K
-\int_{c_r}\widehat\eta=0.}
\tag{16}
\]

Every electric, vector, ramification and period-seam cap belonging to this filling is present. The standard ordered Leray orientation changes the overall sign according to (6). Equation (16) is an evaluated complete canonical zero packet. It does not identify $D_r$ with the cap assigned by the original global gauge-chain transport.

## Explicit boundary transgression

The difference between an intrinsic period and an open cap can be written directly. Expand

\[
\frac{P(h,t)}{L(h,t)}
=A(t)+hB(t)+h^2C(h,t).
\]

On a primitive chart there is an exact decomposition

\[
\boxed{
\Psi=\frac{dh}{2\pi i h}\wedge\eta+d\Theta,\qquad
\Theta=-\frac{A(t)}{(2\pi i)^2h}\,dt+
\frac1{(2\pi i)^2}\left(\int_0^h C(s,t)\,ds\right)dt.}
\tag{17}
\]

For any actual two-chain $\Sigma$ contained in that punctured chart,

\[
\boxed{
\int_\Sigma\Psi
=\int_\Sigma\frac{dh}{2\pi i h}\wedge\eta
+\int_{\partial\Sigma}\Theta.}
\tag{18}
\]

After subdivision, internal chart boundaries retain the differences of their $\Theta$ forms, together with the gamma transition data. They are not silently canceled unless the actual completed chain cancels them.

The leading $A/h$ in (17) can be large on an incomplete target-transport boundary even when both $A$ and the closed normal residue are controlled. On a full closed normal level its contribution is exact and integrates to zero. This is the precise term missed by replacing an open original side cap by a curve period.

If $\mathcal H$ is the actual global transport chain and $U$ is a component neighborhood, restricting it creates

\[
\partial(\mathcal H\cap U)
=(\partial\mathcal H)\cap U+
\mathcal H\cap\partial U
\]

with the actual orientation. The second term is an additional interface. Applying (17)–(18) to the restricted chain retains its normal transgression, seam pieces, and physical puncture boundaries. There is presently no established identity replacing that entire interface by the canonical filling $D_r$, nor a bound on its projected coefficient norm. The global semialgebraic component count before hard reduction does not itself prove such a bound.

## Complete local vector quotient

There is a useful local transformation for a genuinely complete vector packet. Its hypotheses are essential:

* The neighborhood has no electric divisor.
* The whole packet boundary is fixed and avoids the physical denominators at zero target.
* Every transported face and discriminant-boundary piece belonging to that packet is retained.
* The packet is averaged equivariantly under the finite permutations of each colliding cluster.

The centered physical target average may be taken in the zero-sum logarithmic target ball. This ball is permutation-invariant. On the fixed packet boundary, holomorphic mean value recovers the physical zero-target value.

Locally the logarithmic Bethe map is the gradient of a holomorphic permutation-invariant potential $\Phi$. For one cluster of three roots $z_i$, set $q=(e_1,e_2,e_3)$. Permutation equivariance gives holomorphic symmetric interpolation coefficients

\[
g_i=G_0+G_1z_i+G_2z_i^2.
\tag{19}
\]

Alternating Cramer numerators are divisible by the Vandermonde, including across repeated roots. Moreover,

\[
g=J_q^{\mathsf T}\nabla_q\Phi,
\qquad \det J_q=\pm V(z).
\tag{20}
\]

The full physical vector numerator is $V(z)^2$ times a holomorphic unit. Every original logarithmic-equation unit is retained before taking its finite-group average; it is not replaced by its value on the curve.

For the residue calculation, use the auxiliary potential deformation

\[
\Phi\longmapsto\Phi-\varepsilon\cdot q.
\tag{21}
\]

It changes the auxiliary equations, not the physical source. The ordinary target family and (21) are generally different at nonzero parameter. They have only the same zero-target value on the same fixed complete boundary.

For generic $\varepsilon$, ordinary quotient critical points satisfy $\nabla_q\Phi=\varepsilon$. At a regular lift,

\[
\det\operatorname{Hess}_z(\Phi-\varepsilon q)
=(\det J_q)^2\det\operatorname{Hess}_q\Phi.
\tag{22}
\]

Thus the Vandermonde square in the full source cancels exactly, and the number of regular lifts cancels the local permutation normalization. Generic critical points lying on a collision stratum but not solving the saturated quotient equations are Morse in the normal directions: the quadratic invariant supplies the normal Hessian parameter, while generic values make the tangential critical equations transverse. Their original source has $V^2=0$, so their complete ordinary residues vanish.

The generic residue identity, with its actual packet incidences, therefore passes to the zero-parameter limit and proves:

\[
\boxed{
\text{The completed averaged local vector packet equals its
saturated quotient-gradient current.}}
\tag{23}
\]

All branches in the fixed packet are included. This is a zero-target transformation law for that packet, not deformation invariance at nonzero target and not a replacement of the entire original transport by a new auxiliary contour.

For $m$ clusters, use the product of these finite quotients and retain the original common SU direction. The group size is $6^m$, with logarithmic cost $O(N)$. The same argument includes double collisions as their lower-dimensional strata.

## Saturated normal Jacobian

On the physical solution family, the derivative of (19) has no derivative-of-equation-matrix term because $G=0$. Both the equation interpolation matrix and the coordinate Jacobian have determinant $V$. Hence each actual nonzero $H$-character block obeys

\[
\boxed{
\det B_{H,\chi}^{\rm original}
=\pm V_{\rm fiber}^2\det B_{H,\chi}^{\rm saturated}.}
\tag{24}
\]

Together with the inherited fiber identity,

\[
\det B_{H,\chi}^{\rm saturated}
=\pm d_{H,\chi}\frac{\mathfrak n(\xi)}{V_{\rm fiber}^2}.
\tag{25}
\]

At an ordinary vector fiber, $\mathfrak n(\xi)$ and $V_{\rm fiber}^2$ have the same double zero. At the triple vector fiber, if $R(u)=-1+c_3u^3+\cdots$, both vanish to order six in an ordered local parameter and their ratio has nonzero limit proportional to $c_3^2$.

The homogeneous chord chart makes the nearby case exact. Write

\[
R_\beta(u)=-\frac{Y-(sX+b_\beta)}{Y+(sX+b_\beta)},\qquad
s=\frac{\wp''(\beta)}{\wp'(\beta)},\quad
b_\beta=\wp'(\beta)-s\wp(\beta).
\]

Near the triple divisor $3O$, write its chord as
$Z+aX+bY=0$. The actual fiber condition is exactly

\[
\boxed{b_\beta a-s=0.}
\tag{26}
\]

At $s=0$, $b_\beta=\wp'(\beta)\ne0$. The existing first-or-third row-jet anchor controls $b_\beta$ when $s$ is small, so this chart has no inverse-$s$ loss. For centered gauge roots $r_i$, the edge variables satisfy

\[
A=r_1-r_2,\quad B=r_2-r_3,\quad C=r_3-r_1,
\]
\[
e_2(A,B,C)=3e_2(r_1,r_2,r_3),\qquad
(ABC)^2=-4e_2(r)^3-27e_3(r)^2.
\tag{27}
\]

Thus the branch condition (26) has a nonzero derivative in the actual gauge quadratic invariant near the triple point. The edge-divisor parameter is not globally identified with the gauge-Weyl quotient; the finite center choices, Jacobians, and multiplicities remain.

Equations (24)–(25) hold on the physical solution family. Off that family,

\[
Dg=A\,DG\,J_q+(DA)G,
\]

so one must not infer a pointwise factorization of the old hard-reduced density by $V^2$. The valid passage is the complete-current transformation (23), followed by hard reduction in the saturated variables. The electric wheel requires the separate full opening chart below.

## Electric opening and proper hard trace

The full electric wheel admits a resolution containing every opening direction. For each $h\in H$, use its two actual wheel coordinates and set

\[
u_h=\sigma_hv_h^2,\qquad w_h=v_h.
\tag{28}
\]

The complete local multipliers are

\[
A_{A,h}=a_h(\sigma v^2,v,c)
\frac{(1-\sigma_hv_h)^2}{\sigma_h},\qquad
A_{B,h}=\frac{b_h(\sigma v^2,v,c)}
{(1-\sigma_hv_h)^2},\qquad
A_{C,h}=c_h(\sigma v^2,v,c)\sigma_h,
\tag{29}
\]

where the coefficient functions are holomorphic nonzero units. Every cross-wheel factor is retained. The original source pole $\prod_hu_h^{-1}$ times the coordinate Jacobian $\prod_hv_h^2$ becomes a holomorphic unit times $\prod_h\sigma_h^{-1}$.

A finite nonzero physical target forces $\sigma_h$ to a finite nonzero value. Directly, a finite nonzero limit of $(u_h-w_h)^2/u_h$ at $u_h,w_h\to0$ forces $u_h$ to be of order $w_h^2$. Thus neither $\sigma_h=0$ nor $\sigma_h=\infty$ supplies another proper local physical fiber. The affine vector $(v_h)$ includes all mixed opening directions that appeared as remote projective directions after an unnecessary common substitution $v_h=tr_h$.

On the uniform physical curve, each actual nonzero-character input-coordinate Jacobian is $v^2$. Therefore

\[
\boxed{
\det B^{\rm resolved}_{H,\chi}
=v^2\det B_{H,\chi}
=v^2d_{H,\chi}\mathfrak n(\xi)
\longrightarrow c_Hd_{H,\chi}\ne0.}
\tag{30}
\]

The coefficient uses $\xi=c'_Hv^2+O(v^3)$ and the nonzero physical double-zero coefficient. Low-torsion clearance controls its size and inverse. The complete resolved hard derivative is invertible at the wheel point, so its implicit solution and full hard residue density extend holomorphically in the two retained coordinates and generic small hard targets. A sufficiently small hard polydisk gives a proper one-branch local hard trace. Equation (28) proves that this trace includes all finite-target opening directions, rather than only the uniform $r_h=1$ chart.

After this trace, choose $h=F_A$ as primitive normal coordinate. The actual physical branch gives

\[
F_B=h\,v\,U(h,v),\qquad U(0,0)\ne0.
\tag{31}
\]

The full resolved source and volume are holomorphic, say $D(h,v)\,dh\wedge dv$. Thus

\[
\boxed{
\Psi_{\rm electric}
=\frac{D(h,v)\,dh\wedge dv}
{(2\pi i)^2h^2vU(h,v)},\qquad
\eta_{\rm electric}
=\left.\partial_h\!\left(\frac D U\right)\right|_{h=0}
\frac{dv}{2\pi i v}.}
\tag{32}
\]

The complete electric zero-mode end has at most a simple intrinsic pole. Its coefficient is the actual first normal jet. It is not set to zero because a native rank-three model happens to cancel. The scalar quotient and normal-jet estimates control this coefficient by $\exp[o(N^2)]$ in the stated shape range.

Generic nearby targets are completed on the fixed resolved packet before the physical limit. The contact circle in (32), its target-transport tube, and its physical period-carry cap all remain. This completes the local electric opening interface; it does not place the entire original global side cap inside this chart.

## Meromorphic completion from the dynamic theta source

A stronger completion is available when the proper graph trace uses the actual dynamically elliptic source

\[
G(u)=W(u)\prod_{i\ne{\rm anchor}}
\frac{\theta_p(z_iA_i(u))}{\theta_p(z_i)}.
\tag{33}
\]

The factors in (33) are kept as one full source. Original vector zeros cancel their introduced coordinate denominators. Since $A_j$ is invariant under every original nome shift and
$\theta_p(pz)=-z^{-1}\theta_p(z)$, the shift of the $i$th ratio is $A_i^{-1}$. It cancels the exact $W\mapsto A_iW$. Thus $G$ is elliptic off shell.

On the three-coset fixed subspace put

\[
E_a=\sum_{\substack{i\in{\cal O}_a\\i\ne{\rm anchor}}}
T_\theta(z_i),\qquad
T_\theta(z)=z\partial_z\log\theta_p(z).
\]

Using $F_a=1-A_a$ and $F_0=-F_1-F_2+O(F^2)$ gives the exact first-jet expansion

\[
\frac GW
=1-(E_1-E_0)F_1-(E_2-E_0)F_2+O(F^2).
\tag{34}
\]

The hard Bethe map and its Jacobian are unchanged. Therefore the full normal residues obey

\[
\boxed{
\eta_G=\eta_W+
(E_1-E_0)\nu_1^{\rm unit}
+(E_2-E_0)\nu_2^{\rm unit},}
\tag{35}
\]

where

\[
\nu_1^{\rm unit}=-\operatorname{Res}_{C}\frac{D\,\Omega}{F_2},
\qquad
\nu_2^{\rm unit}=-\operatorname{Res}_{C}\frac{D\,\Omega}{F_1}.
\]

Every source, coordinate and equation unit in $D$ is the same in both terms. The terms $O(F^2)$ have no normal residue because both $F_i$ vanish to first order on the regular component. Equation (35) is an identity for the actual first jet, not a substitution of a scalar curve value for the source.

Under a quotient-period carry $\ell$, the corresponding $E_a-E_0$ decreases by $\ell$, while $\eta_W$ increases by $\ell\nu_a^{\rm unit}$. Thus (35) is a meromorphic, periodic completion. It replaces the real-height and curvature representative by an explicit holomorphic theta correction. On a canonical filling its complete period is an ordinary sum of all enclosed Laurent residues. The correction in (35) is a cap term; it is not zero in general.

The vector treatment must use the complete packet. A fixed-anchor $G$ can have only one remaining zero on a collision divisor involving the anchor. It is incorrect to divide that ordered source pointwise by a Vandermonde square. Instead average the complete source/current, its target, and its gauge-coordinate transformation under the actual finite Weyl orbit. Each ordered $G$ is holomorphic and vanishes to at least first order on a collision divisor. Its Weyl-invariant average is even in the corresponding reflection coordinate and hence vanishes to at least second order. The averaged source is divisible by the full local Vandermonde square. The current transformation (23) then applies with its induced quotient density and all branches retained.

For the main selected-regulator argument one may also refine the same tiny real phase interval to bound $K_H(0)$ away from zero at subquadratic logarithmic cost. This function has pole degree at most $4m$ and an explicit nonzero residue $-3/(2\pi i)$ at a point of $H$, so the same anchored finite-family selection applies. That refinement excludes an exact triple vector fiber without altering radii or the limiting supporting point. Every actual vector end is then a completed $S_2$ packet. Its elementary local change is pointwise at zero target:

\[
g_{\rm odd}=d\,G_{\rm odd},\qquad q=d^2,\qquad
d^2H\,\frac{dd}{d\,G_{\rm odd}}
=\frac{H}{2}\frac{dq}{G_{\rm odd}}.
\tag{36}
\]

The full two-sheet packet cancels the factor $1/2$ with its local Weyl multiplicity. Centered target averaging is taken on the same fixed complete boundary before this zero-target transformation. The $S_3$ geometry above remains a separate exact local interface; it is not needed to assume an unproved generic-target confinement at a selected triple collision.

The proper dynamically elliptic trace must still be related to the original full index by its complete global identity. Equation (35) identifies the continuous cap correction in that trace representative if that global identification is supplied. It does not declare an old original side cap equal to the intrinsic theta correction.

## Remaining original cap

The new exact conclusions are the full first-jet level formula (6), the canonical completed zero (16), the open-cap transgression (18), and the complete local vector transformation under its stated fixed-packet hypotheses. The discriminant identities identify the quantitative nonvector geometry, while the homogeneous chord chart handles the vector critical limit without a false nonzero-order-three anchor at the identity.

The entire original assigned cap is still not the canonical $D_r$ filling. The restriction of the original transport to a component neighborhood carries its actual $\partial U$ interface; its pushforward and external part remain. No assertion that every cap is small is made. The known positive-rate basic transport cap already rules out such an assertion in the full standard-plus-complement decomposition.

A completed pressure theorem still needs the actual global pushforward of the restricted relative chain and a bound for its retained interface or an evaluated coherent cancellation with its outside piece. The local electric opening and the explicit dynamic theta correction above do not by themselves identify that global current. No rate for the full original continuous complement, and no four-charge coefficient conclusion, is obtained here.

## Final integration update

The preceding remaining-cap discussion records the limitation of the local formulas alone. The final [primitive proper-trace construction](primitive-bethe-trace.md), together with the regular isolation, selected ordinary vector packets, complete Weyl current projector, and all-opening product-wheel charts, supplies the coherent packet assignment used in [the parent theorem](../work/continuous-zero-mode-pressure.md). That theorem now bounds the sum of the absolute values of the complete three-coset packets by zero upper quadratic pressure through all ranks.

This completion assigns the whole packet and its coherent cap correction in the final original trace. It does not identify an older individual $\mathcal H$-side cap with $D_r$, and does not assert that every cap is small in every representation. Other nonstandard or excess physical-fiber components and the four-charge coefficient problem remain outside the completed family theorem.
