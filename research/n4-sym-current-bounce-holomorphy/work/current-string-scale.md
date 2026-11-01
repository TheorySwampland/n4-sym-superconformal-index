# Current wave equation at the string scale

The classical zero-momentum Maxwell equation becomes sensitive to string-scale curvature at dimensionless frequency of order \(\lambda^{3/8}\). This follows from the current's own near-singularity wave equation and the AdS string dictionary. It identifies a nonuniform regime of the strong-coupling expansion; it does not establish the analytic structure of the exact finite-coupling response.

The local core problem is different from the radial Penrose limit. The latter is flat at the classical level, as derived in [the radial string calculation](radial-string-limit.md), whereas the full core retains string-scale curvature and interactions beyond the quadratic plane-wave worldsheet.

## Classical current equation

Use the classical AdS5 planar black-brane geometry underlying the supplied [thermal product benchmark](../input/arxiv-2304.12339v2/source/submission.tex), with its AdS and horizon scales restored:

\[
ds_5^2=-F(r)dt^2+\frac{dr^2}{F(r)}
+\frac{r^2}{L^2}d\mathbf x^2,
\qquad
F(r)=\frac{r^2}{L^2}-\frac{r_h^4}{L^2r^2},
\qquad
\beta=\frac{\pi L^2}{r_h}.
\]

The five-dimensional Maxwell field is the classical R-current mode. For \(A_x(t,r)=e^{-i\omega t}A(r)\) at zero spatial momentum,

\[
\partial_r\!\left(rF(r)\partial_r A\right)
+\frac{r\omega^2}{F(r)}A=0.
\tag{1}
\]

Constant powers of \(L\) cancel in this equation. It follows directly from \(\partial_M(\sqrt{-g}\,F^{Mx})=0\). The use of this equation is confined to the classical background; finite-coupling corrections to both the background and the current sector are not being discarded in the actual target.

Let \(dr_*/dr=F^{-1}\) and \(\psi=\sqrt r\,A\). Dots denote \(r_*\) derivatives. Then

\[
\ddot A+\frac Fr\dot A+\omega^2A=0,
\qquad
\ddot\psi+\bigl(\omega^2-V(r)\bigr)\psi=0,
\]

\[
V(r)=\frac{FF'}{2r}-\frac{F^2}{4r^2}.
\tag{2}
\]

Writing \(a=r_h^4/L^2\), the exact potential is

\[
V(r)=\frac{3r^2}{4L^4}
+\frac{a}{2L^2r^2}
-\frac{5a^2}{4r^6}.
\tag{3}
\]

Near the classical singularity,

\[
r_*-r_{*,s}=-\frac{r^3}{3a}+O(r^7),
\qquad
V(r)=-\frac5{36(r_*-r_{*,s})^2}
+\text{subleading terms}.
\tag{4}
\]

The local Schrödinger index is therefore \(1/3\): the two zero-frequency powers of \(\psi\) are \((r_*-r_{*,s})^{1/6}\) and \((r_*-r_{*,s})^{5/6}\). Equivalently \(A\) has the local behaviors \(1\) and \(r^2\). The inverse-square potential and the nontrivial complex connection problem remain present even though the radial null Penrose tidal matrix vanishes. The Maxwell transport equation is not the same object as the quadratic transverse string fluctuation equation.

## Frequency and curvature scales

Introduce the dimensionless tortoise displacement

\[
x=\frac{r_*-r_{*,s}}{\beta}
=-\frac1{3\pi}\left(\frac r{r_h}\right)^3
+\cdots,
\qquad \nu=\beta\omega.
\tag{5}
\]

The classical near-singularity wave equation balances its frequency term and inverse-square potential when \(|\nu x|=O(1)\). Thus the radius sampled in that matching region scales as

\[
\frac{r_\nu}{r_h}\asymp|\nu|^{-1/3}.
\tag{6}
\]

The Weyl curvature in an orthonormal frame has scale

\[
|\mathcal C|\asymp\frac1{L^2}
\left(\frac{r_h}{r}\right)^4.
\]

Using \(L^2/\alpha'=\sqrt\lambda\),

\[
\alpha'|\mathcal C(r_\nu)|
\asymp\lambda^{-1/2}|\nu|^{4/3}.
\tag{7}
\]

Consequently the low-curvature matching window is parametrically

\[
1\ll|\nu|\ll\lambda^{3/8}.
\tag{8}
\]

At \(|\nu|\asymp\lambda^{3/8}\), the classical matching region reaches string-scale curvature. Correspondingly,

\[
\frac{r_s}{r_h}\asymp\lambda^{-1/8},
\qquad
|x_s|\asymp\lambda^{-3/8}.
\tag{9}
\]

These are parametric estimates; constants depend on the selected curvature invariant and matching convention. The order-\(\alpha'^3\) curvature correction is already of order \((\alpha'\mathcal C)^3\asymp\lambda^{-3/2}\nu^4\) there. This is a background power-counting statement, not a calculation of the exact current correction or of a finite-coupling pole displacement.

[The strict corrected-current calculation](current-core-perturbation.md) now finds this same \(\gamma\nu^4\) scaling in a closed equation obtained from the exact first-order combination \(B=A+(2\gamma/3)C\). This combination preserves the boundary current source and response while eliminating the five-form correction. A rational differential transformation reduces the leading inner perturbation to a Bessel index shift \(\delta\eta=(65/2)\varepsilon\), determining both its monodromy variation and its half-turn Stokes coefficient. The [exact global monodromy calculation](current-monodromy-variation.md) then establishes the first-order boundary oscillatory coefficient and a seventh-order leading blowup of its Fourier-integrated formal correction. A uniform remainder for the exact SYM strip response and control of the higher string corrections remain necessary; no finite-coupling singularity is inferred.

Condition (8) is necessary for this low-curvature interior matching approximation, not sufficient for accuracy of the exact response. Massive string modes, thermal OPE terms, or other nonperturbative effects can matter earlier, especially relative to an exponentially small bounce sector. No uniform spectral remainder throughout that window is claimed.

A simple-pole or higher-pole Fourier contribution near the bounce samples frequencies of order \(1/|z-z_b|\). Equation (8) therefore ceases to control it when \(|z-z_b|\) is of order \(\lambda^{-3/8}\) or smaller. This is an estimate of the region in which the approximation fails. It is not a prediction of the exact smoothing width, peak height, or persistence of a shifted singularity. All of those require the completed response.

In particular, the problem asks for continuation at each fixed finite coupling, where \(|\nu|\) can exceed \(\lambda^{3/8}\) without bound. Staying within (8), however large that window becomes, cannot settle the common-neighborhood proposition.

## Proper-time core

Inside the horizon, let \(\tau_{\mathrm{int}}\) be proper time to the classical singularity. At small \(r\),

\[
\tau_{\mathrm{int}}
=\int_0^r\frac{dr'}{\sqrt{-F(r')}}
=\frac{Lr^2}{2r_h^2}+\cdots.
\tag{10}
\]

The core radius in (9) corresponds to

\[
\tau_{\mathrm{int},s}\asymp L\lambda^{-1/4}
=\sqrt{\alpha'}=:\ell_s.
\]

After constant coordinate rescalings, the classical local ten-dimensional metric has Kasner powers

\[
ds^2\simeq-d\tau_{\mathrm{int}}^2
+\tau_{\mathrm{int}}^{-1}dy_t^2
+\tau_{\mathrm{int}}\sum_{i=1}^3dy_i^2
+\sum_{a=1}^5dY_a^2.
\tag{11}
\]

The nine spatial exponents are \((-1/2,1/2,1/2,1/2,0,0,0,0,0)\); their sum and sum of squares are both one. The \(Y_a\) directions are a local tangent patch of the large S5. In the strong-coupling scaling limit measured in string units, the sphere curvature is suppressed by \(\alpha'/L^2\), and the classical five-form scale obeys \(\ell_s|F_5|\asymp\ell_s/L\to0\). The Schwarzschild curvature in (11), however, remains order one in string units at \(\tau_{\mathrm{int}}/\ell_s=O(1)\).

This identifies an asymptotic matching problem: a full tree-level string completion with spacelike Kasner behavior in its weak-curvature region. It does not specify a string background through \(\tau_{\mathrm{int}}=0\). The classical Kasner metric alone need not solve the all-order worldsheet conditions. The order of limits keeps string loops suppressed at fixed finite scaled distance after the planar limit, but it does not suppress the \(\alpha'\) interactions in the core or determine its boundary conditions.

A useful scaling of the classical equation is

\[
\widehat r=\lambda^{1/8}\frac r{r_h},
\qquad
\widehat x=\lambda^{3/8}x,
\qquad
\widehat\nu=\lambda^{-3/8}\nu.
\]

Its leading formal inner equation is

\[
\frac{d^2\psi}{d\widehat x^2}
+\left(\widehat\nu^2+\frac5{36\widehat x^2}\right)\psi=0.
\]

At finite \(\widehat r=O(1)\), omitted string corrections are order one. This displayed equation is therefore only the outer asymptotic form to be matched to a completed inner problem, not that completed problem itself.

## What an all-order ansatz supplies

There are proposed nonsingular Kasner completions in the string-cosmology literature. For example, [Revisiting Schwarzschild black hole singularity through string theory, arXiv:2402.05870v3](https://arxiv.org/html/2402.05870v3) uses the anisotropic Hohm–Zwiebach action, with a bosonic-string example. Its discussion after equation (6) states that the higher coefficients beyond those displayed are unknown; equations (22)–(24) leave resummation parameters free after matching the known coefficients. Such a construction does not determine the exact type-IIB completion or the current response in this problem. Regularity of a selected metric also would not by itself prove the required complex-frequency estimate.

The exact cigar result in the supplied [stringy-resolution source](../input/arxiv-2610.12311v1/source/paper-draft.tex) has an independently known reflection coefficient, which is precisely the additional ingredient absent here. Its nonlinear frequency phase and contour estimate cannot be inferred merely from the existence of a small core or copied to the radial AdS current.

## Consequence for the continuation problem

The retarded boundary response is fixed by the thermal exterior problem and its ingoing horizon condition. This calculation does not add an independent reflection boundary condition at the future spacelike singularity. A core connection map in complex WKB is auxiliary analytic continuation data inherited from that full problem; an exact exterior frequency representation could bypass a separate core model.

Within the complex-matching route, the calculation isolates the regime where the current's connection data, including mixing with other string modes, require full string control. A high-frequency estimate at fixed finite coupling must justify the selected time continuation. A finite number of higher-curvature terms, the flat radial Penrose limit, or the scale \(\lambda^{3/8}\) alone gives none of that data. [The string-amplitude analysis](string-amplitude-limit.md) distinguishes this connection problem from an on-shell flat-space reflection amplitude.

This route has therefore identified where the approximation loses control and why the simplest tidal-worldsheet mechanism is insufficient in this channel. It has not produced either a surviving finite-coupling singularity or a common holomorphic extension.

[The nonlinear radial string calculation](radial-string-interaction.md) now supplies a specific quartic bosonic vertex, after solving the constraints and calibrating genuine null Fermi coordinates against pure AdS. Its strength \(\alpha'^3E^2r_h^4/(L^2r^6)\) becomes \(\lambda^{-3/2}\nu^4\) at the matching radius. This relates the known breakdown scale to a local worldsheet interaction, without calculating a physical-current elastic phase or controlling the fixed-coupling ultraviolet limit.
