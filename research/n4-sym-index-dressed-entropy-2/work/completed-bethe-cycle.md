# Completed local Bethe current and its exterior

Date: 2026-10-28. Twelfth analytic batch. Status: a zero-pressure complete averaged current near every nonbasic standard grid, an exactly cancelled physical rank-three cluster, and a sharp obstruction to bounding the whole current on its undeformed corner tori. The exterior signed current remains unresolved. New derivations await independent review.

The original index admits an exact auxiliary-area-averaged period-and-face representative. In that representative, polynomial-scale neighborhoods of every nonbasic standard configuration carry zero upper quadratic pressure at the rational supporting point and prime regulator. The estimate includes every raw cell current and proper-face portion in the averaging prescription; it does not divide by a Jacobian. It does not bound the caps needed to track roots that leave those cells. The exact exterior retains those transport terms, the basic neighborhood, scalar contacts, remaining continuous and common-zero pieces, and every refinement interface.

A separate calculation evaluates an analytically continued cell of the original rank-three annular filling. Its divergent isolated residue is cancelled exactly by the retained physical branch tube, including neighboring twisted roots. This is a completed physical cancellation, rather than a generic-twist zero assigned to a singular physical limit.

The original supporting index is not evaluated. The averaged local current is not identified with the twist-removed isolated standard residue sum, and the basic grid's global incidence remains unproved.

## Exact source and current

Put $L=\log4$ and retain

\[
x=e^{-\delta}e^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72},\qquad
p=q=\frac14e^{-\delta/2}e^{-2\pi i5/24},
\qquad xu^2=p^2.
\tag{1}
\]

For the all-rank local-current theorem, use

\[
Q_N\in[\log^2N,2\log^2N]\text{ prime},\qquad Q_N\nmid N,
\qquad\delta_N=\frac{2L}{2Q_N-1}.
\tag{2}
\]

Let $d=N-1$, fix $z_N=1$, and use the full pair product $\mathcal W$, original Cartan factor $\mathcal I_1$, and Bethe multipliers $A_i$ from [the pinned physical closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md). Its normalization is

\[
I_N=\frac{\mathcal I_1^d}{N!}\int_{\mathcal A}\mathcal W\,d\mu,
\qquad
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W\,d\mu}{\prod_i(1-\kappa_iA_i)}.
\tag{3}
\]

For $S\subset[d]$, let $\mathcal C_S$ carry the annular boundary $\mathbb T-p\mathbb T$ in coordinates of $S$ and the original $\mathbb T$ in every other coordinate. The complete identity is

\[
\boxed{
I_N=\frac{\mathcal I_1^d}{N!}
\sum_{S\subset[d]}w_S(\boldsymbol\kappa)
\int_{\mathcal C_S}\Psi_{\boldsymbol\kappa},
\qquad
w_S=\prod_{i\in S}\kappa_i\prod_{j\notin S}(1-\kappa_j).}
\tag{4}
\]

No proper face is discarded. At nonsingular twists, pulling all corners back to the original torus proves (4) pointwise. Common analytic continuation retains every crossed auxiliary divisor. The cleared expression

\[
\Psi_{\boldsymbol\kappa}=\frac{\mathcal P}{F_1\cdots F_d}\,d\mu,
\qquad F_i=C_i-\kappa_iB_i,\qquad
\mathcal P=\mathcal W\prod_iC_i
\tag{5}
\]

has holomorphic $\mathcal P$ on one period and includes all physical contact intersections. It does not remove the common-zero or continuous current.

## Exact averaged representative

The new [averaged-cluster calculation](../tmp/averaged-bethe-cluster.md) uses independent normalized complex area measures on

\[
D_\varepsilon=\{\kappa:|\kappa-1|<\varepsilon\},
\qquad0<\varepsilon\le1/2.
\]

The elementary estimate

\[
\boxed{
\int_{D_\varepsilon}\frac{d\nu_\varepsilon(\kappa)}{|1-\kappa A|}
\le\frac4\varepsilon\quad\text{for every }A\in\mathbb C}
\tag{6}
\]

controls an entire pole group without an inverse Jacobian. For $|A|>1/2$, write the denominator as $|A|\,|\kappa-A^{-1}|$ and integrate the locally integrable two-dimensional Cauchy kernel over a disk. The weighted bounds are

\[
\int\frac{|\kappa|\,d\nu_\varepsilon}{|1-\kappa A|}\le6/\varepsilon,
\qquad
\int\frac{|1-\kappa|\,d\nu_\varepsilon}{|1-\kappa A|}\le4.
\tag{7}
\]

At each fixed rank, the combined gauge-and-twist integrals on the original corner tori are absolutely convergent. Their full finite sum still cancels its denominator pointwise. Hence averaging the complete expression (4) gives exactly $I_N$ for every positive $\varepsilon$.

This is a direct integrable-current representative. An individual raw face integral need not agree with analytic continuation of that face's small-twist germ; no such agreement is asserted. Its complete weighted sum is the original physical index by the exact algebraic identity. Converting it later to a twist-removed residue prescription requires retaining every transport and interface current.

## Every nonbasic standard neighborhood

The previous batch proved

\[
\limsup_NN^{-2}\max_{H\ne H_{1,N,0}}
\log|\mathcal Z_H|\le0,\qquad
\mathcal Z_H=\mathcal I_1^d\mathcal W(H),
\tag{8}
\]

uniformly over all standard labels at (1)–(2). The new step transfers that complete-source bound to actual local current boundaries.

Every standard holonomy belongs to $E_\tau[N]$. Nonzero vector differences have separation at least $c/N$, and the prime flavor separation is at least $c/(Q_NN)$. Thus the full gamma source is regular on the product box of radius

\[
\boxed{r_N=(Q_NN^8)^{-1}}
\tag{9}
\]

around every standard lift. Its defining products give a per-pair logarithmic derivative bound $CQ_NN$. Consequently

\[
\sup_{\text{box about }H}
\left|\log\left|\frac{\mathcal I_1^d\mathcal W(z)}{\mathcal Z_H}\right|\right|
\le C Q_NN^3r_N=o(1).
\tag{10}
\]

Every pair and original source mode is included. No eigenvalue estimate is used.

Refine each original annular filling and original angular circle by lines immediately around its $N$-torsion coordinate grid. Apply the boundary operator only in the original annular coordinates of each $S$. Select all product cells whose boundary support lies in a nonbasic standard box, including one-sided period-boundary cells and their proper-face portions. Let $\mathcal L_{S,N}$ be their oriented boundary sum and retain

\[
\mathcal R_{S,N}=\mathcal C_S-\mathcal L_{S,N}.
\tag{11}
\]

This is a literal refinement of the original current, with every new interface assigned opposite signs in the two terms. The selected cell count, labels, boundary lifts, permutations, and total boundary measure cost only $\exp(O(N\log N))$. The complement can be kept as (11); no unused mesh edge is integrated separately through a physical pole.

Take the actual averaging scale

\[
\boxed{\varepsilon_N=N^{-3}.}
\tag{12}
\]

Define $\mathfrak L_N$ by the averaged formula (4) with $\mathcal C_S$ replaced by $\mathcal L_{S,N}$, and define $\mathfrak R_N$ using (11). Equations (6)–(10) give

\[
\boxed{\lim_NN^{-2}\log(1+|\mathfrak L_N|)=0,
\qquad I_N=\mathfrak L_N+\mathfrak R_N.}
\tag{13}
\]

The same zero upper rate holds before cancellation between selected cells, while integrating the absolute value in both gauge and twist variables. Regularization costs only $d\log(C/\varepsilon_N)=O(N\log N)$.

The selected current includes every ordinary or continuous piece present in its fixed cells at each integrated twist. It is not a sum over preselected isolated roots. Equation (13) remains distinct from a bound on the physical-twist values

\[
\mathcal B_H=(-1)^{N-1}
\frac{\mathcal Z_H}{\prod_{\chi\ne1}\Lambda_\chi}.
\]

The missing transport cost is explicit already in one variable. Averaging $du/[2\pi i(\lambda u-\eta)]$ on the fixed circle $|u|=r$ over the target disk $|\eta|<\varepsilon$, with $\varepsilon>|\lambda|r$, gives $\bar\lambda r^2/\varepsilon^2$. The contour followed with its root instead retains the residue $1/\lambda$. Their difference is a transport cap that can carry the entire large residue. Thus (13) does not control the analytically tracked physical root cluster. At linear order, keeping a specified root inside its chart requires $\varepsilon\lesssim r\,\sigma_{\min}(D)$, which can destroy the inexpensive regularization bound. A better complete-cluster boundary gap or cancellation needs its own proof.

The scale (12) is not sent to zero at fixed rank before the rank limit; the exact averaged original-index identity does not require that operation. All transport-cap discrepancies stay in the exterior when this representative is converted back to a common continued residue prescription.

Every physical scalar contact, common-zero piece outside these regular boxes, the basic neighborhood, all remaining proper-face pieces, and every refinement interface stay in $\mathfrak R_N$. Its signed rate is unknown.

## Physical residue and branch tube

The separate [rank-three incidence calculation](../tmp/bethe-original-incidence.md) uses common analytic continuation of a specified original annular cell. Near $(z_1,z_2)=(a^2,a)$, $a=p/u$, its exact cleared form is

\[
\Psi_{\boldsymbol\kappa}
=\frac{p(u,w)(u-w)^2}
{f_1(u,w;\kappa_1)f_2(u,w;\kappa_2)}
\frac{du\,dw}{(2\pi i)^2},
\]
\[
f_1=u-\kappa_1a_0(u,w)(u-w)^2,\qquad
f_2=(u-w)^2-\kappa_2b_0(u,w)w^2,
\tag{14}
\]

where $p(0,0)=p_*\ne0$, $a_0(0,0)=c\ne0$, and $b_0(0,0)=1$. The physical continuous branch implies the exact factorization

\[
f_2(u,w;1)=f_1(u,w;1)h(u,w),
\qquad h=u-2w+O((|u|+|w|)^2).
\]

Subdivide the two actual annular fillings by local disks $|u|<MR^2$, $|w|<R$, with fixed $M$ large and $R$ small. This product-cell integral has zero analytic germ at small auxiliary twists. Its complete continuation is zero.

At $\kappa_1=1-s$, $\kappa_2=1$, the normal coordinate $x=f_1(u,w;1)$ exhibits the physical branch pole $x=0$ and the nearby twisted normal root. The assigned outer normal contour encloses both. Their complete tangent-circle values are exactly

\[
\boxed{
\int_{\Gamma_{\rm root}}\Psi_{(1-s,1)}
=\frac{p_*}{2cs},\qquad
\int_{\Gamma_{\rm branch}}\Psi_{(1-s,1)}
=-\frac{p_*}{2cs}.}
\tag{15}
\]

The first is the previously known divergent isolated Grothendieck residue. The second is its actual retained branch cap. Their sum is zero, including all finite terms.

For generic nearby twists, the sum of the two normal residues is a holomorphic divided difference. After $u=wv$, it also extends through $w=0$ and every neighboring twisted-root collision. Thus (15) is a complete local-current cancellation.

All other refined cells and every original proper-face current remain. The branch tube is a face of this local refinement; it has not been identified with an individual global $J_1$ or $J_2$. The exterior continuous branch and its global incidence remain unestimated. The local radii are not rank-uniform.

## Null base cluster and resonance

The [embedded-cluster calculation](../tmp/bethe-cluster-bound.md) retains every spectator at the physical triad $z_1=a^2e^s$, $z_2=ae^w$, $z_N=1$. On a patch with no additional physical divisor,

\[
\boxed{1-\kappa_2\prod_{j=3}^{N-1}R(a/z_j)\ne0
\quad\Longrightarrow\quad
\mathcal P\in(F_1,F_2).}
\tag{16}
\]

Its full normal residue therefore vanishes before any spectator residue is taken. This permits multiple spectator roots and completed spectator currents; it assumes no spectator Jacobian bound. Every resonant, contact, and chart-boundary piece is retained.

The nonresonance condition is substantive. At rank four, every regular physical spectator solution has $z_3=a\xi$ for a nonidentity two-torsion point $\xi$, and $R(\xi)=1$. All those physical base packets are therefore resonant at $\boldsymbol\kappa=\mathbf1$. Generic-twist vanishing cannot determine their physical completion.

## The complete undeformed norm is too large

Let $V_N$ be the original full-source gauge total variation. Pulling the complete corner and face packets back to the original torus gives

\[
\mathfrak M_N^{\rm corner}
=\frac{|\mathcal I_1|^d}{N!}
\int_{\mathcal A}|\mathcal W|
\prod_i\frac{1+|\kappa_iA_i|}{|1-\kappa_iA_i|}\,|d\mu|
\ge V_N,
\]
\[
\mathfrak M_N^{\rm face}
=\frac{|\mathcal I_1|^d}{N!}
\int_{\mathcal A}|\mathcal W|
\prod_i\frac{|\kappa_i||1-A_i|+|1-\kappa_i|}
{|1-\kappa_iA_i|}\,|d\mu|
\ge V_N.
\tag{17}
\]

The same obstruction survives any pointwise regrouping whose kernels sum to one. The inherited complete-source trial-density bound gives

\[
\boxed{\liminf_NN^{-2}\log V_N>\frac{29}{400},}
\tag{18}
\]

well above the basic rate $P_0\approx0.027$. An explicit admissible twist makes this obstruction sharp:

\[
M_N(\delta)=(2^{20}\delta^{-3})^{N-1},\qquad
\kappa_N=[8N^2M_N(\delta)]^{-1},
\]
\[
\boxed{V_N\le\mathfrak M_N^{\rm face}(\kappa_N)
\le\mathfrak M_N^{\rm corner}(\kappa_N)
\le e^{1/N}V_N.}
\tag{19}
\]

Generic-twist root counting, denominator clearing, and corner regrouping therefore do not improve the global modulus pressure. Equation (13) evades no global inequality: it bounds only a specified source-bounded cell family and leaves its whole exterior current.

## Remaining physical value

The new estimate is (13), a complete local-current removal through every integer rank, together with the evaluated resonant cancellation (15). The standard-determinant teams address different quantities: fixed or growing cusp amplitudes and compact-shape hard/soft spectra. No individual inverse estimate is imported into the present current bound.

The tenth batch's complete auxiliary-pole packet still cancels exactly and removes no genuine scalar pole. The eleventh batch's fixed-phase scalar-contact family retains its proved four-charge error and larger-defect complement. Those decompositions are not silently intersected with (13).

The unresolved value is the signed exterior $\mathfrak R_N$, or its fully transported counterpart with every twist and refinement cap retained. It includes the basic region and the nonstandard physical competition needed to relate any standard dominance theorem to the original index. No present local cancellation establishes a full-index lower bound, an original four-charge entropy statement, or a counterexample to the universal proposition.
