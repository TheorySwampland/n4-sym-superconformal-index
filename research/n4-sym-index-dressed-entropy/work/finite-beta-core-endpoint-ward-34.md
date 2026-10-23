# Endpoint pressure control from the dilation identity

Date: 2026-10-23. Batch 34. A regular transported conditional core has an endpoint current of order at most \(N\) relative to its signed integral, provided its absolute gas has uniform analytic fluctuation bounds and its phase has a uniform nonzero mean. Consequently the endpoint term in the normalized logarithm is \(O(N^{-1})\) along a fixed finite-length continuation. Exponential suppression of that endpoint current is unnecessary.

The proof uses an exact dilation identity. Its leading \(N^2\) term cancels by the equilibrium virial equation, leaving only controlled fluctuations. The sign of the absolute endpoint density then bounds the two endpoints separately. No theorem at rank \(N-1\), edge scaling limit, or approximation of the full physical tail is required.

The [quadratic-phase theorem](finite-beta-quadratic-gaussian-continuation-34.md) supplies the noncancellation input without assuming a small imaginary pair interaction, under its regular real-gas hypotheses. Applying the resulting continuation mechanism to a particular physical source path still requires verification of those hypotheses. The full-circle exterior terms in the [exact batch-33 connection](finite-beta-full-tail-core-connection-33.md) remain a separate signed problem.

## Real core and uniform input

Fix a real interval \(I=[-A,A]\), \(A>0\), and a complex neighborhood \(U\) of \(I\). Let \(s\) range over a compact parameter interval. The positive core density is

\[
f_{N,s}^{\mathrm R}(\boldsymbol x)=
\Delta(\boldsymbol x)^2
\exp\left[
N\sum_i V_s(x_i)
+\frac12\sum_{i,j}K_s(x_i,x_j)
+\sum_i r_{N,s}(x_i)
\right],
\tag{1}
\]

where \(V_s,K_s,r_{N,s}\) are real on their real arguments, \(K_s\) is symmetric, and they have uniformly bounded holomorphic extensions to fixed slightly larger domains. The full double sum in (1) includes its diagonal; any compensating bounded diagonal term is part of \(r_{N,s}\).

Write

\[
Z_{N,s}^{\mathrm R}
=\frac1{N!}\int_{I^N}f_{N,s}^{\mathrm R}
\prod_i\frac{dx_i}{2\pi},
\qquad
\nu_{N,s}=\sum_i\delta_{x_i}-N\mu_s,
\tag{2}
\]

where \(\mu_s\) is the mass-one equilibrium measure for the leading real action. Assume its support is contained strictly inside \(I\), with a uniform gap, and that it has a regular soft edge. Keeping the integration endpoints outside the equilibrium support avoids imposing a hard wall exactly at a soft edge.

The analytic fluctuation input needed below is the following bound on a fixed contour \(C\subset U\) enclosing \(I\):

\[
\sup_{N,s,z\in C}
\mathbb E_{N,s}^{\mathrm R}
\left|\nu_{N,s}\left[\frac1{z-x}\right]\right|^2
\le M_C<\infty.
\tag{3}
\]

It follows from the uniform real correlation estimates used in the quadratic-phase theorem. The endpoint proof only needs (3), not Gaussian convergence itself. With \(\Lambda_C=\operatorname{length}(C)/(2\pi)\), Cauchy's formula gives

\[
\begin{aligned}
|\mathbb E\nu_{N,s}[f]|
&\le \Lambda_C\|f\|_C\sqrt{M_C},\\
\mathbb E|\nu_{N,s}^{\otimes2}[G]|
&\le \Lambda_C^2\|G\|_{C^2}M_C.
\end{aligned}
\tag{4}
\]

All functions used below are analytic on these domains. The constants in (4) are uniform along the parameter path and the original regulator collar.

## Exact dilation identity

Define the two positive endpoint insertions by

\[
E_{N,s}^{\mathrm R,\pm}
=\frac1{(N-1)!}
\int_{I^{N-1}}
f_{N,s}^{\mathrm R}(\pm A,x_2,\ldots,x_N)
\prod_{j=2}^{N}\frac{dx_j}{2\pi}.
\tag{5}
\]

Put

\[
D_s(x,y)=(x\partial_x+y\partial_y)K_s(x,y),
\qquad Q_{N,s}(x)=x r_{N,s}'(x).
\tag{6}
\]

Integrate \(\sum_i\partial_{x_i}(x_i f_{N,s}^{\mathrm R})\) over the box. The Vandermonde derivative contributes \(N(N-1)\), and differentiation of the \(N\) coordinate factors contributes \(N\). They combine exactly to \(N^2\). Symmetry therefore gives

\[
\boxed{
\frac{A}{2\pi}
\frac{E_{N,s}^{\mathrm R,+}+E_{N,s}^{\mathrm R,-}}
{Z_{N,s}^{\mathrm R}}
=
\mathbb E_{N,s}^{\mathrm R}\left[
N^2+N\sum_i x_iV_s'(x_i)
+\frac12\sum_{i,j}D_s(x_i,x_j)
+\sum_iQ_{N,s}(x_i)
\right].}
\tag{7}
\]

There is no internal boundary contribution from eigenvalue coincidences: the squared Vandermonde vanishes there. Alternatively, one may integrate over the full box before introducing ordered chambers. Every normalization in (7) follows from \(N/N!=1/(N-1)!\), with one factor \(1/(2\pi)\) from the endpoint coordinate.

## Equilibrium cancellation

On the equilibrium support, differentiating the Euler–Lagrange equation gives

\[
V_s'(x)
+2\operatorname{PV}\int\frac{d\mu_s(y)}{x-y}
+\int\partial_xK_s(x,y)\,d\mu_s(y)=0.
\tag{8}
\]

Multiply by \(x\), integrate, and symmetrize the singular double integral. Its value is one, since
\(x/(x-y)+y/(y-x)=1\). Symmetry of \(K_s\) then gives the exact virial identity

\[
\boxed{
1+\mu_s[xV_s']
+\frac12\mu_s^{\otimes2}[D_s]=0.}
\tag{9}
\]

The soft-edge and interior-support assumptions ensure that no hard-wall pressure enters (8)–(9).

Set

\[
F_s(x)=xV_s'(x)+\int D_s(x,y)\,d\mu_s(y).
\tag{10}
\]

Expanding the empirical measure in (7) as \(N\mu_s+\nu_{N,s}\), and using (9), leaves

\[
\begin{aligned}
\frac{A}{2\pi}
\frac{E_{N,s}^{\mathrm R,+}+E_{N,s}^{\mathrm R,-}}
{Z_{N,s}^{\mathrm R}}
={}&N\mathbb E\nu_{N,s}[F_s]
+\frac12\mathbb E\nu_{N,s}^{\otimes2}[D_s]\\
&+N\mu_s[Q_{N,s}]
+\mathbb E\nu_{N,s}[Q_{N,s}].
\end{aligned}
\tag{11}
\]

All test functions in (11) have uniform analytic bounds. Equations (3)–(4) imply that the right side has absolute value at most \(C_WN\). The left side is nonnegative. Thus

\[
\boxed{
0\le
\frac{E_{N,s}^{\mathrm R,+}+E_{N,s}^{\mathrm R,-}}
{2\pi Z_{N,s}^{\mathrm R}}
\le\frac{C_W}{A}N.}
\tag{12}
\]

For example, if \(F_*,D_*,Q_*\) bound respectively the norms of \(F_s,D_s,Q_{N,s}\) on \(C,C^2,C\), one may take

\[
C_W=
\Lambda_C\sqrt{M_C}(F_*+Q_*)
+\frac12\Lambda_C^2M_CD_*+Q_*.
\tag{13}
\]

This bound is deliberately loose. Its usefulness is the power \(N\), which follows from the exact cancellation in (9), rather than a sharp edge asymptotic.

## Transfer to the signed complex core

Let \(\chi_s\) be a holomorphic injective parametrization of the physical complex core \(\Gamma_s=\chi_s(I)\), with

\[
\inf_{s,x\in I}|\chi_s'(x)|\ge m_\chi>0.
\tag{14}
\]

Suppose the pullback of its complete conditional integrand, including every contour Jacobian, has modulus \(f_{N,s}^{\mathrm R}\). Denote its signed integral by \(H_N(s)\), normalized by \(1/N!\) and \(d\theta/(2\pi)\) as in batch 33. The noncancellation input is

\[
|H_N(s)|\ge c_{\rm ph}Z_{N,s}^{\mathrm R},
\qquad c_{\rm ph}>0,
\tag{15}
\]

uniformly for sufficiently large \(N\) along the path. The quadratic-phase theorem supplies (15) when the transported imaginary leading variation is constant and the real gas satisfies its uniform central-limit hypotheses. Its determinant formula permits a bounded analytic imaginary kernel of arbitrary size; it does not require a small phase.

Let \(E_N^\pm(s)\) be the signed insertion with one physical angular coordinate fixed at \(\chi_s(\pm A)\). Pulling back the remaining coordinates leaves exactly one Jacobian absent compared with the endpoint value of the full pulled-back density. Therefore

\[
|E_N^\pm(s)|
\le\frac{E_{N,s}^{\mathrm R,\pm}}
{|\chi_s'(\pm A)|}.
\tag{16}
\]

Combining (12), (14), and (15) proves the signed endpoint bound

\[
\boxed{
\frac{|E_N^+(s)|+|E_N^-(s)|}{|H_N(s)|}
\le\frac{2\pi C_W}{A m_\chi c_{\rm ph}}N.}
\tag{17}
\]

The absolute insertion at rank \(N-1\) still contains the original rank-\(N\) source and all of its mutual interactions. The proof never replaces it by a separately normalized lower-rank model or assumes a lower-rank complex asymptotic.

## Integrated pressure transport

Write the physical endpoints as \(B_\pm(s)=\chi_s(\pm A)\), and suppose their total variation along the path is bounded independently of \(N\). With the source fixed, the exact contour derivative is

\[
\left.\frac{d}{ds}H_N(s)\right|_{\rm endpoint}
=\frac{B_+'(s)E_N^+(s)-B_-'(s)E_N^-(s)}{2\pi}.
\tag{18}
\]

For symmetric endpoints \(B_+=b\), \(B_-=-b\), this is the endpoint formula in [the collinear current note](finite-beta-collinear-endpoint-current-33.md). Interior contour motion has no separate term when the integrand is holomorphic on the deformation domain; any residue obstruction must be excluded before applying (18).

Equation (17) gives the concrete estimate

\[
\boxed{
\int
\left|
\frac{B_+'E_N^+-B_-'E_N^-}{2\pi N^2H_N}
\right|ds
\le
\frac{C_W}{A m_\chi c_{\rm ph}N}
\int\max(|B_+'|,|B_-'|)\,ds
=O(N^{-1}).}
\tag{19}
\]

This proves the integrated \(o(N^2)\) endpoint-ratio criterion from batch 33 under the stated regularity hypotheses. It bounds the signed normalized logarithm directly; it does not require the endpoint current itself to be exponentially smaller than the core.

The same assumptions also control source derivatives. For an analytic physical test \(f\), its pullback \(f\circ\chi_s\) has bounded norm. The fluctuation moment bound, Cauchy–Schwarz, and (15) give

\[
\frac1N\left\langle\sum_i f(\theta_i)\right\rangle_{\rm signed}
=\mu_s[f\circ\chi_s]+O(N^{-1})
\tag{20}
\]

uniformly. No identification of a signed finite-rank measure with a positive measure is made: positivity is used only before the bounded phase insertion.

For fixed fugacities, let a finite leading head \(u_m(s),w_m(s)\) vary on the path while its complete complementary pair product is retained. The exact physical covariance convention is

\[
c_m=\frac{1-t^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right].
\tag{21}
\]

It already includes \(1/m\). Equations (18)–(20) imply

\[
\begin{aligned}
\frac{d}{ds}\left[
N^{-2}\log H_N(s)-\sum_{m\le M}\frac{u_mw_m}{c_m}
\right]
={}&\sum_{m\le M}
\left[
u_m'\left(\mu_m(s)-\frac{w_m}{c_m}\right)
+w_m'\left(\mu_{-m}(s)-\frac{u_m}{c_m}\right)
\right]
+O(N^{-1}),
\end{aligned}
\tag{22}
\]

where \(\mu_{\pm m}(s)=\mu_s[e^{\pm im\chi_s(x)}]\), and the path derivatives are bounded. Zero covariance modes can instead be expressed in Cartesian Gaussian coordinates. The canonical multiplier is independent of the source and endpoint variables and therefore does not change (22). The same argument includes a varying analytic pair bath by adding its exact pair derivative and the corresponding equilibrium term.

Thus, on any compact regular continuation satisfying the premises, the normalized core pressure transports by the equilibrium envelope equation with an actual \(O(N^{-1})\) error. The core is zero-free for large rank by (15). Connecting such a path to a proved initial core value identifies its pressure along the path; merely drawing a formal stationary branch is insufficient to supply the premises.

## Semicircle transport and the exterior gap

There is a useful way to establish the real exterior premise inside the enlarged core. Suppose an exact complex equilibrium is transported from

\[
d\mu_{\rm sc}(x)=\frac2\pi\sqrt{1-x^2}\,dx,
\qquad -1<x<1,
\]

by a holomorphic injective \(\chi\), defined on a neighborhood of \([-A,A]\) with \(A>1\). Include the divided-difference logarithm in the transported pair kernel \(\widetilde K\). The complex equilibrium identity on the support and the elementary semicircle logarithmic potential give

\[
\boxed{
\widetilde V(x)+\int\widetilde K(x,y)\,d\mu_{\rm sc}(y)
=C-2x^2.}
\tag{23}
\]

Both sides of (23) are analytic regular functions. The identity theorem extends it to the whole connected neighborhood on which the transport and kernel are defined. In particular, its real part holds beyond the support. The full real effective potential, including the logarithmic interaction, therefore has the exact exterior gap

\[
\boxed{
F^{\mathrm R}(x)-\ell^{\mathrm R}
=-4\int_1^{|x|}\sqrt{t^2-1}\,dt<0,
\qquad 1<|x|\le A.}
\tag{24}
\]

For example, differentiating the semicircle logarithmic potential gives \(F'(x)=-4\sqrt{x^2-1}\) for \(x>1\); the gap vanishes at the edge, fixing the constant. It is the same gap as in the Gaussian real model. Thus a whole-core exact semicircle transport makes this exterior inequality automatic; it need not be inferred from force probes on the support.

Together with coercivity of the real energy quadratic form, (24) proves uniqueness of the real equilibrium on the enlarged interval by the exact quadratic energy comparison. The support and its density factor remain the fixed semicircle. The substantive requirements are still exact transport on the enlarged neighborhood, pair-logarithm clearance, and the uniform real fluctuation estimates. A positive-mass curve known only on its support does not yet supply that extension.

## Physical scope

Every constant above can be uniform in the original collar \(\delta_N=\beta/N^2\) whenever the complete continued pair kernel has a fixed zero- and pole-free neighborhood of the transported core and the real fluctuation hypotheses remain uniform. The finite-prefix representation retains the full meromorphic tail, including when its ordinary all-mode source series fails to converge.

The moderate complex endpoint in [the batch-33 continuation](finite-beta-one-cut-continuation-33.md) has numerically observed divisor clearance. That observation alone does not certify the real coercivity, holomorphic transport on a whole enlarged core, or uniform fluctuation hypotheses used here. Those are concrete remaining conditions for applying the new mechanism there. The final vector-zero wall lacks a fixed regular pair neighborhood; (17)–(22) cannot be extended to it without new estimates.

Finally, the exact full-circle decomposition contains exterior sectors and endpoint pieces that need not lie on a family with the above regular positive pullbacks. This theorem controls the endpoint derivative of such a family. It does not silently bound every exterior or cap integral in that decomposition, perform the outer Gaussian integral, or establish the physical index pressure. Its new conclusion is the proved \(O(N)\) signed endpoint ratio and consequent core-pressure continuation under an explicit set of real regularity and phase hypotheses.
