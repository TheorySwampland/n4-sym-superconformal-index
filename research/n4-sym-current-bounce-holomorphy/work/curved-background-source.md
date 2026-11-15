# Weak curvature and the physical string background source

Small curvature on the smooth exterior does not make the complete black-brane background a small vector in the flat momentum-space norm used for string-vertex estimates. This failure occurs before any uncertain high-order string interaction: the actual RR deformation begins with a constant field-strength profile, and its massless metric backreaction is quadratic in normal coordinates. The first is a delta distribution in target momentum; the second is a derivative of that distribution. Neither belongs to the flat Fourier–Sobolev space used in the completed cubic estimate.

There is also a geometric distinction between local and global smallness. Normal coordinates make the metric close to its tangent-space value on a sufficiently small proper ball. The required ball can contain many string lengths at strong coupling. However, even the exact \(S^5\) factor is not a uniformly small metric perturbation over a curvature-size region, and the massless inverse that builds that region is not bounded in a global small-amplitude flat norm. The derivations below specify this obstruction and the additional current-source transport problem. They do not prove divergence of a suitable covariant string-field expansion, nor decide the bounce proposition.

## The available RR background construction

[Cho–Gomide–Scheinpflug–Yin, arXiv:2507.12921v1, sections 2, 4, 6 and 8](https://arxiv.org/html/2507.12921v1) constructs the \(AdS_5\times S^5\) type-IIB string-field background through third order in inverse radius. Its first RR profile is constant; the second-order metric profile is quadratic. The massive field is eliminated with the Siegel-gauge homotopy on the complement of the \(L_0^+\)-nilpotent sector. The paper does not establish all-order existence for the AdS solution. Its pp-wave simplification does not truncate the massive field or determine all fluctuation data. The linearized operator contains arbitrary background multiplicity, schematically

\[
Q_\Psi\Phi=Q\Phi+
\sum_{k\geq1}\frac1{k!}[\Psi^{\otimes k},\Phi].
\tag{1}
\]

This is actual IIB source information. It identifies an appropriate starting point for a bounded-current-map calculation, but supplies no convergence or operator norm for (1), and does not construct the thermal black brane.

## Local geometric size on the black-brane exterior

Let

\[
\mu=\frac{\ell_s}{L}=\lambda^{-1/4},
\qquad h=\frac{\alpha'}{L^2}=\mu^2.
\tag{2}
\]

For the classical ten-dimensional black brane times \(S^5\), orthonormal curvature components are \(O(L^{-2})\) throughout the exterior. The varying Weyl amplitude is proportional to

\[
w(r)=\left(\frac{r_h}{r}\right)^4.
\]

Its uniform proper-distance behavior is explicit. In units \(L=r_h=1\), define \(\xi\) by \(d\xi=dr/\sqrt{r^2-r^{-2}}\), with \(\xi=0\) at the horizon. Then

\[
r^2=\cosh(2\xi),\qquad
w(\xi)=\operatorname{sech}^2(2\xi).
\tag{3}
\]

The latter is analytic in the fixed strip \(|\operatorname{Im}\xi|<\pi/4\). In particular, each fixed proper derivative of the varying curvature profile is bounded independently of the exterior point. The tip is regular when its angular coordinate has period \(2\pi\). A coordinate singularity in \(g_{rr}\) is not a curvature enhancement there.

The normalized five-form entering the classical field equations has orthonormal size \(O(L^{-1})\), with \(F_5\) proportional to the sum of the two volume forms. Consequently its string-scale dimensionless size is \(O(\mu)\); the metric curvature size is \(O(\mu^2)\). A constant dilaton can move factors of \(g_s\) between the flux and its normalization; these statements refer to the combination sourcing curvature. The planar limit does not provide an additional small factor for the classical flux.

In normal coordinates \(X^a=\ell_s y^a\) about an exterior point,

\[
g_{ab}(\ell_s y)
=\eta_{ab}-\frac{\alpha'}3R_{acbd}y^cy^d
+O(\ell_s^3\nabla R\,|y|^3).
\tag{4}
\]

On a proper ball of radius \(\ell=aL\), with fixed small \(a\), the metric deviation is \(O(a^2)\). This ball contains \(a/\mu\) string lengths. More flexibly, \(a=\mu^b\), \(0<b<1\), gives

\[
\|g-\eta\|_{\rm local}=O(\mu^{2b}),
\qquad \frac\ell{\ell_s}=\mu^{b-1}\longrightarrow\infty.
\tag{5}
\]

Thus the local weak-curvature idea has a real parametric margin. A locally small chart is not the missing obstruction. The issue is whether these local descriptions can be assembled into a bounded physical string-field and current map, including arbitrarily high oscillator levels and the boundary-source condition.

## A global amplitude norm already fails for the sphere

The distinction can be seen in the exact \(S^5\) metric, without a string truncation. In geodesic normal coordinates about a point, the transverse metric coefficient at geodesic distance \(s\) is

\[
g_\perp(s)=\left(\frac{\sin(s/L)}{s/L}\right)^2,
\qquad 0\leq s<\pi L.
\tag{6}
\]

At every fixed curvature-size fraction \(s=cL\), \(0<c<\pi\),

\[
1-g_\perp(cL)=1-\left(\frac{\sin c}{c}\right)^2>0,
\tag{7}
\]

independently of \(\mu\). In string-unit coordinates \(y=s/\ell_s\), its formal small-\(\mu\) expansion begins

\[
g_\perp(\ell_s y)
=1-\frac{\mu^2y^2}{3}+O(\mu^4y^4).
\tag{8}
\]

Each nonconstant coefficient is unbounded on a fixed complete flat coordinate space. Even a bounded formal continuation of (6) to all real \(y\) would not approach one in the global supremum norm: points \(y=c/\mu\) retain the deviation (7). Physically, the normal chart also ends at a \(\mu\)-dependent cut locus. These are precise failures of a single global small-metric-amplitude interpretation of weak curvature. They are not failures of the underlying geometry or of a local covariant description.

The five-form adds a related global qualification. Its nonzero flux through \(S^5\) forbids a single global four-form potential with \(F_5=dC_4\), by Stokes' theorem. Gauge patches or field-strength variables are required. This does not obstruct the RR string-field construction, which uses field-strength data; it prevents replacing the physical flux by one globally small potential in a flat chart without tracking its transition data.

## The flat norm and massless inverse obstruction

Consider the type of target-momentum norm used for the flat convolution estimate,

\[
\|f\|_{s,a}^2
=\int_{\mathbb R^{10}}d^{10}p\,
\langle p\rangle^{2s}e^{2a|p|}|\widehat f(p)|^2,
\tag{9}
\]

with a separate weighted oscillator norm understood. A constant RR background has Fourier transform proportional to \(\delta(p)\); a quadratic metric coefficient has transform proportional to \(\partial_p^2\delta(p)\). Neither is an element of (9), for any positive or finite negative choice of the displayed weights. The problem is not a large value of the norm but absence from its domain. An \(L^1\) Fourier algebra has the same issue unless explicitly enlarged to include distributions or measures; adjoining only constants still does not admit the quadratic coefficient.

The reason this occurs is the massless, rather than massive, part of the background recursion. At second order, a nonzero constant RR stress tensor sources a constant right-hand side in a flat massless metric equation. The relevant fixed-gauge component has the schematic form

\[
\Delta u=\mu^2 c,\qquad c\ne0.
\tag{10}
\]

No bounded global solution exists on Euclidean flat space. If \(\overline u(R)\) is its spherical mean in \(d\) dimensions, averaging (10) gives

\[
\overline u(R)=u(0)+\frac{\mu^2c}{2d}R^2.
\tag{11}
\]

Adding a regular harmonic function does not change that mean. Thus a bounded right inverse for the massless equation cannot map this constant source back into a global bounded-amplitude background space. The quadratic growth found in the actual string-field construction is exactly the geometrically required response, rather than a poor estimate to be improved by more stubs.

On a finite ball of radius \(R\) in string units, the inverse costs \(R^2\), and the resulting perturbation is of size \(\mu^2R^2\). This reproduces (5) but becomes order one at the curvature radius \(R\sim\mu^{-1}\). A massive homotopy does not have this infrared problem; however, bounding that homotopy alone does not solve or bound the massless background and its global patching.

Higher normal-coordinate coefficients contain increasing powers of \(X\), as the exact sphere expression already shows. No extension by polynomials of a fixed finite degree accommodates the full background series. A distributional or uniformly local covariant module may do so, but its vertex continuity, derivative loss, gauge transformations, and current-source transport have to be proved in that enlarged space. A flat all-valence bound on ordinary wavepackets does not imply those statements.

## Mesoscopic patching and the actual propagated tail

The local scale separation is compatible with a constructive patch approach. In the notation \(h=\mu^2\), choose a proper patch radius

\[
R_{\rm patch}=Lh^a,\qquad 0<a<\frac12.
\tag{11a}
\]

The metric deviation is \(O(h^{2a})\), while \(R_{\rm patch}/\ell_s=h^{a-1/2}\) diverges. After factoring out a translation and a parallel orthonormal-frame rotation between adjacent normal charts, their remaining derivative distortion is \(O(R_{\rm patch}^2/L^2)\). Translations and frame rotations do not cost a flat real-Euclidean momentum norm. A cover of bounded local overlap therefore has a useful local smallness parameter. This is geometry, not yet a nonlinear SFT gluing theorem.

One quantitative correction is necessary: the Gaussian locality of a stubbed vertex does not persist as Gaussian locality of the background-field homotopy. For a physical Euclidean massive component of the flat Siegel propagator, a stub produces the momentum factor

\[
\frac{e^{-a_0\alpha'(p^2+M^2)}}{p^2+M^2}
=\int_{a_0\alpha'}^\infty ds\,e^{-s(p^2+M^2)},
\qquad a_0>0.
\tag{11b}
\]

After Fourier transformation in \(d\) target dimensions, its kernel at separation \(R\) is

\[
G_{M,a_0}(R)=\int_{a_0\alpha'}^\infty
\frac{ds}{(4\pi s)^{d/2}}
\exp\left[-M^2s-\frac{R^2}{4s}\right].
\tag{11c}
\]

The lower cutoff removes short proper time; it does not cap long proper time. For \(M>0\) and \(R\) large enough that the saddle \(s_*=R/(2M)\) lies above that cutoff, the leading exponential is \(e^{-MR}\). The omitted finite proper-time interval has the faster Gaussian decay \(e^{-R^2/(4a_0\alpha')}\). At \(M=0\) and \(d>2\), the leading tail is instead proportional to \(R^{2-d}\). These facts follow directly by minimizing the exponent in (11c) or by the standard massive Euclidean Green integral; they are not a speculative property of a curved string propagator.

For the lightest massive string scale \(M\asymp\ell_s^{-1}\), the heavy tail between mesoscopic patches is therefore of order

\[
\exp\left[-\frac{c}{h^{1/2-a}}\right],
\tag{11d}
\]

up to powers. This remains smaller than every power of \(h\), so it does not defeat a fixed-order patch construction. It is weaker than the Gaussian \(\exp[-c/h^{1-2a}]\) that one might infer by keeping only the stubs. The massless part has no comparable exponential localization and must be retained as a global geometric problem. The massive/massless split in the actual RR construction is therefore analytically necessary, not merely a bookkeeping choice.

Turning these observations into a bound still requires the nonlinear vertices and gauge/source transformations to act continuously on the localized background module, with constants surviving overlap and the massive contractions. Smooth compactly supported partitions also do not preserve a fixed analytic norm automatically; analytic localization or controlled derivative loss must be specified. No such quantitative patch construction is established in the inspected SFT source. The patch scaling is viable, but bounded overlap and a Gaussian stub alone do not complete it.

## What background independence and soft identities provide

[Sen, arXiv:1711.08468, sections 1, 3 and 6](https://arxiv.org/html/1711.08468) constructs field redefinitions between string field theories based on marginally related world-sheet SCFTs, including the type-II formulation. The proof is organized through infinitesimal deformations and permits breakdown of the field coordinates at finite deformation distance. It does not supply a quantitative operator norm for transporting a boundary current through the RR black-brane deformation, or establish the required family of thermal SCFTs.

The distinction between a background value and its current derivative matters. A formal field-coordinate map \(\mathcal F\) induces the fluctuation map

\[
\delta\Psi_{\rm new}
=D\mathcal F(\Psi_{\rm bg})\,\delta\Psi_{\rm old}.
\tag{12}
\]

A convergent value of \(\mathcal F(\Psi_{\rm bg})\) at one background does not imply a bounded Jacobian or inverse Jacobian in the radial current norm. Likewise, (1) must act boundedly on the actual nonnormalizable current lift and on its zero-source response space. These are the maps needed to retain the specified current normalization; covariance of an on-shell amplitude does not estimate them.

[Chakrabarti–Kashyap–Sahoo–Sen–Verma, arXiv:1707.06803](https://arxiv.org/abs/1707.06803) supplies leading and subleading identities for arbitrarily many soft gravitons at fixed finite multiplicity. Those identities constrain an on-shell soft limit. Their statement contains no uniform multiplicity remainder or off-shell background-field norm. Local curvature vertices carry additional soft momentum derivatives, while the RR background is independent field data. They therefore do not fill the domain and transport gaps above.

There is also a direct uniformity issue in the massless soft interpretation. For a background variation on scale \(L\), \(|q|\sim L^{-1}\). A level-\(\ell\) on-shell string state has \(|p|\sim\sqrt\ell/\ell_s\), so

\[
\alpha'|p\cdot q|\sim\mu\sqrt\ell.
\tag{13}
\]

Small curvature alone does not keep this parameter small over the full tower. A weighted oscillator estimate could still sum the high-level part, but it must be applied to the completed off-shell current map. A fixed-level soft theorem cannot be promoted to that estimate by taking \(\mu\) small first.

## The thermal boundary condition remains global

Even a successful vacuum RR construction would not automatically select the thermal background. Consider the classical blackening family

\[
f_b(r)=r^2-\frac{b}{r^2},\qquad b>0.
\]

Its tip is at \(r_+=b^{1/4}\), and smoothness fixes

\[
\beta(b)=\frac{4\pi}{f_b'(r_+)}=\frac\pi{b^{1/4}}.
\tag{14}
\]

Thus varying the blackening amplitude does not give a family of smooth Euclidean geometries with the same fixed boundary thermal period unless the horizon data and boundary normalization are varied consistently. At \(b=0\) the finite-radius cigar tip is absent. Local smallness in normal coordinates contains none of this state-selection information.

The physical current also supplies a sharper local test than the background itself. Near the tip, its continued regular profile behaves as \(A_n\sim\rho^n\), where \(\rho\) is proper distance in units of \(L\). The naive local-frequency parameter is

\[
\ell_s|\nabla\log A_n|\sim\frac{\mu|n|}{\rho}.
\tag{15}
\]

It is unbounded at the tip even on a logarithmic boundary-frequency window. The covariant source estimates already obtained in this unit show that differential-form and constraint cancellations can overcome this particular component estimate. Equation (15) rules out relying only on a uniform small proper-momentum assumption; it does not prove failure of the exact current EFT.

An ingoing Lorentzian coordinate does not by itself transfer the Euclidean stub norm through this issue. With \(dr_*=dr/f\), set \(v=t+r_*\). The Lorentzian metric becomes regular in \(v,r\). After \(t=-i\tau\), however, the corresponding coordinate is complex:

\[
w=iv=\tau+i r_*,\qquad dw=d\tau+i\,dr/f.
\tag{16}
\]

The Euclidean radial-time metric and its inverse principal symbol are

\[
ds_E^2=f\,dw^2-2i\,dw\,dr,
\qquad
g_E^{ab}p_ap_b=f p_r^2+2i p_wp_r.
\tag{17}
\]

For real momenta in the new coordinate labels, the real part is not a uniformly positive Euclidean quadratic form. Moreover, the coordinate Jacobian in (16) is unbounded at the tip. Thus the Gaussian damping used by the flat real-Euclidean vertex estimates cannot be carried to this chart by a uniformly bounded change of variables. A horizon-regular Lorentzian factor \(e^{-i\omega v}\) is valuable boundary-condition information, but it is not a proof of the required Euclidean analytic-Sobolev bound.

Equivalently, on the smooth Euclidean tangent plane the separated continued mode is locally \((X+iY)^n\). For noninteger complex \(n\), its branch or conormal behavior at the origin is retained by ordinary smooth real chart changes. The missing step is a source norm that respects this physical continuation and the full covariant cancellations, or a separately controlled complex-coordinate transport of the string vertices. It is not eliminated by choosing an ingoing coordinate and retaining the old Euclidean norm.

## Result and next physical input

The negative result is specific: the existing flat Fourier–Sobolev vertex bounds and a bounded massless fixed-point argument cannot directly construct the global AdS/RR background or its thermal current lift. The actual first two background orders lie outside that flat space, and the required massless inverse has the growth (11). Normal coordinates provide a controlled local patch with the margin (5), but do not remove this obstruction globally.

A viable continuation of this route would combine the all-valence oscillator estimate with a uniformly local covariant background module, retain the massless geometry and RR flux as background data, and prove bounded overlap/gauge maps together with the Jacobian (12) on the physical current source space. The heavy sector could then be solved using its mass gap without trying to invert the massless constant source in the flat norm. This changes the analytic task from summing flat vertices on an inadmissible background to proving a quantitative background-source transport theorem.

No inspected primary source establishes that theorem or a finite analytic radius for the needed thermal map. The identified failure is a limitation of the proposed flat-norm shortcut, not evidence that every covariant formulation has zero radius or that the bounce survives at finite coupling.
