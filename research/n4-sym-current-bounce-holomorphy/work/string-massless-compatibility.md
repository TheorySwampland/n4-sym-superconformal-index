# Massless RR compatibility and local metric matching

The first RR backreaction already imposes constraints that a bounded cutoff extension does not satisfy. A scalar cutoff of the constant five-form violates its Bianchi identity. Cutting the quadratic metric and its associated massless string fields produces annular residuals of order the curvature, with no exponential suppression in the chart radius. Conserved completion requires substantial compensating source moments. An explicit Weyl-sector construction shows why massless propagation can transmit annular matching data into an unsuppressed interior curvature.

There is nevertheless a positive first-order patch result: the quadratic normal-coordinate backgrounds match under an explicit transition, provided the ghost dilaton, auxiliary string field, and coordinate five-form are transformed together. This is a check of the actual first massless SFT equations and gauge convention, not another massive-field model. Global curved patching and the bounce proposition remain unproved.

## Actual lowest-order equation and identity

[Cho–Gomide–Scheinpflug–Yin, Sections 4.2–4.4 and Appendix D](https://arxiv.org/html/2507.12921v1) gives a constant first-order RR bispinor \(F_0\), a quadratic metric at second order, and the linearized gauge map for the massless string fields. In the source's field convention, define

\[
\begin{aligned}
(E_h)_{\mu\nu}&=4\Box h_{\mu\nu}
+\partial_\mu A_\nu+\partial_\nu A_\mu,\\
E_\phi&=2\Box\phi+\partial^\mu A_\mu,\\
(E_{\rm aux})_\nu&=A_\nu-2\partial_\nu\phi
+4\partial^\mu h_{\mu\nu}.
\end{aligned}
\tag{1}
\]

The actual order-\(F_0^2\) equations are

\[
(E_h)_{\mu\nu}=J_{\mu\nu},
\qquad E_\phi=0,
\qquad E_{\rm aux}=0,
\qquad
J_{\mu\nu}=2\operatorname{Tr}(F_0\gamma_\mu F_0\gamma_\nu).
\tag{2}
\]

The following identity is an immediate calculation, without imposing any equation:

\[
\boxed{
\partial^\mu(E_h)_{\mu\nu}
=\Box(E_{\rm aux})_\nu+\partial_\nu E_\phi.}
\tag{3}
\]

Thus a source only in the metric equation must obey \(\partial^\mu J_{\mu\nu}=0\). Constant RR flux satisfies this condition. Multiplication of its nonzero source by a cutoff generally does not.

The source uses embedding coordinates for its displayed quadratic SUGRA-frame solution; these are not geodesic normal coordinates. Its identification is \(\mu N_R=i/L\), including the phase in its RR convention. The normal-coordinate formulas below are obtained by a coordinate change, rather than by equating their quadratic coefficients to the embedding-coordinate coefficients.

## A scalar RR cutoff is not a source-free field

At leading order, the physical five-form is proportional to the sum of the volume forms of the two five-dimensional factors. Write its tangent-space value schematically as

\[
F_0=f\bigl(\operatorname{vol}_{A}+\operatorname{vol}_{S}\bigr),
\qquad |f|=O(L^{-1}),
\tag{4}
\]

with the appropriate constant phase on Wick rotation. If \(F_R=\chi_R F_0\), then

\[
dF_R=f\left(d_A\chi_R\wedge\operatorname{vol}_{S}
+d_S\chi_R\wedge\operatorname{vol}_{A}\right).
\tag{5}
\]

The two terms have different bidegrees. Closure forces both derivatives of \(\chi_R\) to vanish. Hence no nonconstant scalar cutoff of this actual flux is closed.

For a transition region of size \(R\), \(|dF_R|=O(|f|/R)\). This is not the ordinary curvature correction \(O(|f|R/L^2)\): their ratio is \(L^2/R^2\), large on a mesoscopic chart. The field amplitude can be small while its cutoff residual occurs earlier than the intended curved-background correction.

There is also an extension-independent statement. On Euclidean flat \(\mathbb R^{10}\), a smooth closed complex five-form satisfying the Euclidean self-duality condition is co-closed. Its components are harmonic. If it is compactly supported, integration by parts gives

\[
0=\langle F,(d\delta+\delta d)F\rangle
=\int|\nabla F|^2,
\tag{6}
\]

so \(F=0\). The Euclidean duality eigenvalue is \(\pm i\), since \(*^2=-1\) on five-forms; this does not affect the positive componentwise Hodge identity. A potential-based cutoff can restore closure, but cannot simultaneously produce a nonzero compactly supported source-free self-dual field. Bounded harmonic components are constant, so a bounded source-free flat extension has the same obstruction to localization.

These statements concern the Euclidean flat tangent problem. They do not exclude the global flux on \(AdS_5\times S^5\), where geometry and flux topology are retained.

## Explicit normal-coordinate massless field

For a five-dimensional constant-curvature block with \(K=\pm L^{-2}\), use normal coordinates \(y^a\), with the flat block metric understood in contractions. To first order in curvature,

\[
\begin{aligned}
h_{ab}&=-\frac K3\left(y^2\delta_{ab}-y_ay_b\right),\\
\phi_{\rm block}&=-\frac{K(d-1)}3y^2,\\
A_a&=-\frac{8K(d-1)}3y_a,
\qquad d=5.
\end{aligned}
\tag{7}
\]

The full \(\phi\) is the sum of the two block expressions. Its equality to \(\operatorname{tr}h\) keeps the physical dilaton \((\operatorname{tr}h-\phi)/4\) constant. Direct differentiation gives

\[
\partial^b h_{ab}=\frac{K(d-1)}3y_a,
\qquad
\Box h_{ab}=-\frac{2K(d-1)}3\delta_{ab},
\tag{8}
\]

and hence

\[
E_{\rm aux}=0,
\qquad
(E_h)_{ab}=-8(d-1)K\delta_{ab}=-8\operatorname{Ric}_{ab}.
\tag{9}
\]

Each block contributes \(-4d(d-1)K\) to \(E_\phi\). The two curvatures have opposite signs and equal dimensions, so the complete ten-dimensional \(E_\phi\) vanishes. Checking the dilaton equation on only one block would give an incorrect obstruction.

Equation (7) follows from the source's embedding solution by the block coordinate map \(x_{\rm emb}=y-Ky^2y/6+O(K^2|y|^5)\), together with its ghost/auxiliary gauge transformation. It supplies an explicit local solution of the relevant massless SFT equation, with the source normalization of (2).

## Cutoff residual at the curvature order

Choose \(\chi_R(x)=\chi(x/R)\), equal to one on the radius-\(R\) ball and zero outside radius \(2R\). Apply it to all fields in (7). For a quadratic \(h\), quadratic \(\phi\), and linear \(A\), the exact commutator formulas from (1) are

\[
\begin{aligned}
E_h(\chi_Rh,\chi_RA)
={}&\chi_RJ
+4(\Box\chi_R)h
+8\partial\chi_R\cdot\partial h\\
&+(d\chi_R)\otimes A+A\otimes(d\chi_R),\\
E_\phi(\chi_R\phi,\chi_RA)
={}&2(\Box\chi_R)\phi
+4\partial\chi_R\cdot\partial\phi
+\partial\chi_R\cdot A,\\
(E_{\rm aux})_\nu(\chi_Rh,\chi_R\phi,\chi_RA)
={}&-2\phi\,\partial_\nu\chi_R
+4h_{\mu\nu}\partial^\mu\chi_R.
\end{aligned}
\tag{10}
\]

All new terms are supported in the annulus. Since \(h,\phi=O(KR^2)\), \(A=O(KR)\) there,

\[
\|E_h-\chi_RJ\|_\infty+
\|E_\phi\|_\infty=O(|K|),
\qquad
\|E_{\rm aux}\|_\infty=O(|K|R).
\tag{11}
\]

The algebraic RR stress associated with \(\chi_RF_0\) is \(\chi_R^2J\), so comparison with it adds \((\chi_R-\chi_R^2)J\), again of order \(|K|\). The cut RR field already violates its own first-order equation, so this algebraic source is not asserted to be a consistent exact SFT source. Identity (3) explains the required accompanying annular defects.

An inverse massless second-order operator rescales an annular source \(Kf(x/R)\) to a field of scale \(KR^2\): explicitly, if \(\Delta u=f\), then \(\Delta[KR^2u(x/R)]=Kf(x/R)\). There is therefore no small factor in (11) compared with the complete patch metric amplitude. The exponentially small extension ambiguity of the massive solution cannot be transferred to the massless correction by retaining only the distance to this annulus.

## Conservation and source moments

A compactly supported symmetric tensor \(S_{\mu\nu}\) satisfying \(\partial^\mu S_{\mu\nu}=0\) obeys

\[
\int S_{\mu\nu}=0,
\qquad
\int x_\alpha S_{\mu\nu}=0.
\tag{12}
\]

The first identity follows by integrating \(\partial^\rho(x_\mu S_{\rho\nu})\). For the second, let \(M_{\alpha;\mu\nu}=\int x_\alpha S_{\mu\nu}\). Integrating the divergence of \(x_\alpha x_\mu S_{\rho\nu}\) makes \(M\) antisymmetric in its first two indices, while symmetry of \(S\) makes it symmetric in its last two. Cycling these two symmetries gives \(M=-M\).

Therefore a compact conserved completion of the constant RR stress inside a radius-\(R\) ball requires an annular integrated tensor cancelling its \(O(JR^{10})\) monopole. If that completion is supported inside radius \(2R\), some annular component has amplitude at least a constant times the corresponding nonzero component of \(J\). Enlarging the chart does not make the compensating stress exponentially small.

Conservation does not supply every multipole condition needed for exponential massless decay. For a compact source \(f\) of a scalar Poisson equation in dimension \(D>2\), the exterior Newton potential has the usual harmonic-multipole expansion. Exponential decay at infinity forces every harmonic moment \(\int H_\ell(x)f(x)dx\) to vanish, for all homogeneous harmonic polynomials \(H_\ell\). Equivalently the exterior potential is identically zero: its Kelvin transform is harmonic near the origin and vanishes to every order there. The same condition applies componentwise to the gauge-fixed tensor Poisson equation, with its gauge constraints retained. The monopole and dipole conditions in (12) are necessary but not sufficient for this infinite set of cancellations.

## A conserved annular source with interior Weyl response

The massless obstruction is visible in gauge-invariant curvature, not only in a removable constant metric shift. Let \(W_{\mu\alpha\nu\beta}\) be a nonzero constant algebraic Weyl tensor and set

\[
w_{\mu\nu}(x)=-\frac13
W_{\mu\alpha\nu\beta}x^\alpha x^\beta.
\tag{13}
\]

Its trace, divergence, and componentwise Laplacian vanish by Weyl tracelessness and curvature symmetries. Thus the linearized Einstein operator \(\mathcal G\) satisfies \(\mathcal G w=0\), while its linearized Riemann curvature is \(W\) in the displayed normal-coordinate convention.

Now define

\[
S_R=\mathcal G(\chi_Rw).
\tag{14}
\]

The linearized Bianchi identity makes \(S_R\) exactly conserved. It is supported in the annulus \(R<|x|<2R\), with

\[
\|S_R\|_\infty\leq C|W|,
\qquad
\|\chi_Rw\|_\infty\leq C|W|R^2.
\tag{15}
\]

Nevertheless its displayed metric response has curvature \(W\) throughout the inner ball, including its center. Distance from the annular source gives no exponential attenuation of this curvature. These are signed matching sources, not a claim that every \(S_R\) is realizable as a physical RR stress tensor. They show that a massless matching/inverse estimate cannot inherit the previously proved massive locality merely from conservation and a bounded source amplitude.

This free Weyl data is relevant to the actual background. In units \(L=1\), the five-dimensional planar black-brane metric with \(f(r)=r^2-b/r^2\) has sectional curvatures

\[
K_{tr}=-1+3b/r^4,
\qquad K_{ti}=K_{ri}=-1-b/r^4,
\qquad K_{ij}=-1+b/r^4.
\tag{16}
\]

Their sums give \(\operatorname{Ric}=-4g\), independently of \(b\), but their Weyl part is nonzero for \(b\ne0\). Thus the same local Ricci/flux equation admits different Weyl data; the thermal geometry needs global boundary and regularity information. Equation (13) is precisely the leading normal-coordinate homogeneous sector that the local Ricci source does not fix.

## First overlap transition in the actual field frame

Let the new center be \(\exp_p(a)\), with its frame obtained by parallel transport from \(p\). For one constant-curvature block, the old and new normal coordinates are related by

\[
x=a+y+\xi(y)+O(K^2R^5),
\]

\[
\boxed{
\xi(y)=K\left[
\frac{a^2y-(a\cdot y)a}{6}
+\frac{(a\cdot y)y-y^2a}{3}\right].}
\tag{17}
\]

This follows by integrating the normal-coordinate Christoffel symbol
\(\Gamma^i{}_{jk}=-K(\delta^i_kx_j+\delta^i_jx_k-2\delta_{jk}x^i)/3\), including the parallel-transported initial frame. Its displacement is \(O(KR^3)\), and its derivative differs from identity by \(O(KR^2)\). Direct differentiation of (17) shows that \(\partial\xi+(\partial\xi)^T\) cancels the translation-only difference between the two quadratic metrics in (7).

The source's actual SFT gauge law has \(\delta h=(\partial V+(\partial V)^T)/8\), \(\delta\phi=(\partial\cdot V)/4\), and \(\delta A=-\Box V/2\). Taking \(V=8\xi\) gives

\[
\delta h=\partial\xi+(\partial\xi)^T,
\qquad \delta\phi=2\partial\cdot\xi,
\qquad \delta A=-4\Box\xi.
\tag{18}
\]

For (17),

\[
\partial\cdot\xi=K(d-1)
\left(\frac{a^2}{6}+\frac{a\cdot y}{3}\right),
\qquad
\Box\xi=-\frac{2K(d-1)}3a.
\tag{19}
\]

Substituting these into (18) cancels the center-dependent terms in \(\phi(a+y)\) and \(A(a+y)\) from (7), as well as in the metric. The physical dilaton is unchanged. A metric-only overlap map would omit required massless string-field components.

The coordinate volume form is

\[
\operatorname{vol}(x)=
\left[1-\frac{(d-1)Kx^2}{6}\right]d^dx+O(K^2R^4).
\tag{20}
\]

Its pullback uses \(\det(\partial x/\partial y)=1+\partial\cdot\xi+O(K^2R^4)\). Equations (19)–(20) cancel all \(a\)-dependent terms and leave the corresponding volume density at \(y\). The RR overlap therefore works at order \(fKR^2\) when the physical volume-form correction is kept. Keeping only constant coordinate components would leave a five-form mismatch of that order.

For a varying-curvature geometry, the coordinate correction has the invariant leading form \(R(y,a)a/6+R(y,a)y/3\), with remainder \(O(|\nabla\operatorname{Rm}|R_{\rm patch}^4+|\operatorname{Rm}|^2R_{\rm patch}^5)\). The black-brane transition must use its full curvature, including Weyl components. The constant-curvature formula alone does not patch the thermal metric globally.

## What massive elimination preserves conditionally

There is an exact Noether statement that identifies the missing compatibility input. Suppose a complete gauge-invariant action \(I(B,H)\) exists on the chosen domain and the eliminated massive field solves its full stationary equation \(I_H(B,H(B))=0\). Then

\[
I_{\rm eff}(B)=I(B,H(B)),
\qquad
\frac{\delta I_{\rm eff}}{\delta B}=I_B(B,H(B)).
\tag{21}
\]

The parent Noether identity reduces on this stationary surface to the massless identity. In a covariant field convention it relates the divergence of the metric equation to the RR, dilaton, and other retained equations. Therefore the induced metric source is conserved when those retained matter equations hold. It is not separately conserved for arbitrary prescribed off-shell massless input.

A bounded fixed point for a gauge-fixed massive denominator does not alone prove the full-action, gauge-identity, or stationary-surface hypotheses of (21). At the first perturbative order the actual SFT statement is already explicit: \(Q\psi_1=0\) implies that the quadratic bracket source is \(Q\)-closed by the string-product identity; cutting \(\psi_1\) destroys that implication. Equations (3) and (5) are its concrete massless manifestations.

The results isolate a viable next step: retain the massless geometric and RR constraints as global data, while using bounded local extensions only to solve and compare massive fields. The first overlap map is compatible with the actual field convention, but the required global gauge transport, Weyl/state selection, and exact current continuation are still missing.

The five-dimensional polynomial metric, ghost-dilaton, and auxiliary overlap identities, the auxiliary constraint, and \(E_h=-8\operatorname{Ric}\) were checked symbolically with `uv run --no-project --with sympy python`. The general cutoff, moment, and Noether statements follow from the displayed identities. No separately commissioned review was performed.
