# Finite-coupling evidence

## Status

This route has not determined the proposition. It identifies concrete limitations of finite-order bulk calculations and two useful analytic directions. The literature search was bounded and targeted; it is not a complete status audit or a proof that no relevant theorem exists. The authoritative question remains [Physics Atlas #116](../input/116-planar-n4-current-bounce-holomorphy.md).

The distinction throughout is between the exact planar, finite-coupling, zero-momentum R-current response and an approximation to another channel or background. A failure of a truncated bulk model is neither an exact counterexample nor a failure of the physical-input assumptions in the question.

## Higher-derivative approximation

Waeber–Schäfer derive corrected gauge-field equations and finite-coupling transport, spectral and QNM data at order \(\gamma=\zeta(3)/(8\lambda^{3/2})\). Their partial resummation solves the truncated equation at finite \(\gamma\), thereby selecting higher-order contributions without controlling all terms at those orders. The paper explicitly leaves its reliability interval uncertain. This supplies perturbative information in the correct current channel, but no exact large-frequency remainder estimate. The coupled equations are labelled `finaleq1` and `finaleq2`; the resummation discussion starts at source line 839. [Local source](../input/arxiv-1804.01912v3/source/paperv3.tex), [arXiv:1804.01912v3](https://arxiv.org/abs/1804.01912v3), revised 10 July 2018.

Buchel–Kovtun provide a concrete warning about this procedure in the stress-tensor channel. For the order-\(\alpha'^3\) equations treated nonperturbatively, they find causality-violating modes at arbitrarily small positive \(\gamma\). Their correlated limit holds \(\gamma|\mathfrak q|^2\) fixed, with onset \(|\mathfrak q|\sim\gamma^{-1/2}\sim\lambda^{3/4}\); see equations (1.1)–(1.3). A selected order-\(\gamma^2\) extension retains the artifact, while the omitted tower can change the conclusion. This is a result for metric helicities and large complex momentum, not the rest-frame zero-momentum R-current or exact SYM. It reinforces the need to retain strict perturbative scope. [arXiv:2610.28319v1](https://arxiv.org/html/2610.28319v1), submitted 20 October 2026, before the question's 26 October audit.

## Exact string example

The NS5/cigar calculation has an exact reflection coefficient whose complex-frequency tails obey, after contour rotation,

\[
|e^{-i\hat\omega t}R^{\mathrm{exact}}(\hat\omega)|
\leq \exp\left[-\frac{2\sin\theta}{k}r\log r+C_{\theta,K}r\right]
\]

for \(t\) in a compact set \(K\), fixed finite \(k>1\), and \(0<\theta<\pi/2\). The resulting Fourier integral is entire. Its fixed-order large-\(k\) expansion still produces singular poles. More strongly, its classical QNM pole locations stay unchanged while residues and closing-arc contributions change enough to remove the bounce. Consequently, QNM locations alone are insufficient without residue and contour control. This is a useful model for the needed sectorial estimate, but its reflection amplitude is not the AdS5 R-current correlator. The authors explicitly leave the SYM extension open. See local source labels `entire-bound` and `discussion-classical-pole-sum`, and Sections 3.3–4. [Local source](../input/arxiv-2610.12311v1/source/paper-draft.tex), [arXiv:2610.12311v1](https://arxiv.org/html/2610.12311v1), submitted 8 October 2026.

## OPE background

Caron-Huot's Section IV.F argues that the infinite-coupling current spectral function has no medium-dependent power corrections under stated OPE assumptions, and expects finite-large-coupling tails \(\omega^{-n}\) with \(n\sim\lambda^{1/4}\). This expectation is not a nonvanishing-coefficient theorem for our normalized current. It nevertheless cautions against imposing an exponentially small remainder after subtracting only the vacuum contribution. [Asymptotics of thermal spectral functions](https://arxiv.org/html/0903.3958v2#S4.SS6), version 2 dated 2 April 2009.

The following elementary implication is derived here, rather than attributed to that paper. Write the two-sided spectral response as

\[
\widehat C_\lambda(\nu)=\frac{\rho_\lambda(\nu)}{2\sinh(\nu/2)}.
\]

For positive \(\nu\), a term \(a_\lambda\nu^{2-\Delta_\lambda}\) in \(\rho_\lambda\) produces a leading term \(a_\lambda\nu^{2-\Delta_\lambda}e^{-\nu/2}\) in \(\widehat C_\lambda\). Its positive-frequency transform above a fixed cutoff \(M>0\) is

\[
a_\lambda\int_M^\infty \nu^{2-\Delta_\lambda}
e^{-(1/2+iz)\nu}\,d\nu
=a_\lambda(1/2+iz)^{\Delta_\lambda-3}
\Gamma\!\left(3-\Delta_\lambda,M(1/2+iz)\right).
\]

The equality initially holds for \(\operatorname{Im}z<1/2\), up to the overall Fourier normalization. This individual term continues along the selected corridor: its possible branch point is \(z=i/2\), outside \(\Omega_\epsilon\), and a branch can be fixed by continuation from the strip. The negative-frequency counterpart has its branch point at \(-i/2\). The additional thermal factors follow from \((2\sinh(\nu/2))^{-1}=\sum_{m\geq0}e^{-(m+1/2)\nu}\) and give imaginary-axis branch points. None of this licenses summing an uncontrolled infinite OPE expansion off strip.

Thus power tails need not themselves obstruct the desired corridor. They mean that an affirmative proof based on a remainder estimate must separate and analytically control the full relevant OPE background, then control the exponentially small oscillatory sector and its remainder. A finite asymptotic expansion cannot justify that separation for the exact response.

## Resurgent direction

Grassi–Jia reconstruct a scalar thermal retarded correlator from a Borel-resummed high-energy expansion in a complex-frequency chamber. Their equations (4)–(6) use a scalar wave equation on neutral classical AdS black-brane or black-hole metrics. In the planar \(d=4\) case the reconstruction wedge is \(\pi/4<\arg\omega<3\pi/4\), equation (35). The text after equation (39) says its zero-momentum Stokes jump needs separate treatment. The discussion leaves a field-theoretic derivation and extension beyond classical gravity open. This is relevant machinery for separating a perturbative OPE expansion from exponentially small sectors; it is not finite-\(\lambda\) current data. [Resurgence of Black Holes in Thermal OPE, arXiv:2610.37554v1](https://arxiv.org/html/2610.37554v1), submitted 27 October 2026, after the question's audit.

## Next decisive input

The directly relevant RR construction [Cho–Gomide–Scheinpflug–Yin, arXiv:2507.12921v1](https://arxiv.org/abs/2507.12921v1) builds the vacuum \(AdS_5\times S^5\) string-field solution through third order in RR flux and studies its pp-wave limit. It does not establish a convergent all-order thermal background or its R-current source map. [The background-domain analysis](curved-background-source.md) identifies the actual polynomial source profiles and the missing local-to-global norm. The new [all-valence matter estimate](string-background-valence.md) supplies a quantitative part of a possible construction, while leaving the ghost/PCO top-form and complex source transport open. A targeted search for an exact finite-coupling current completion supplied no additional decisive input; this remains a bounded search, not an exhaustive literature-status claim.

An affirmative route needs an exact finite-\(\lambda\) representation whose tails admit suitable contour deformation or analytically controlled OPE subtraction on one common tube. The decay constants and function bounds may depend on \(\lambda\); the problem requires a common domain, not a normal family as \(\lambda\to\infty\).

A negative route needs exact surviving singularities for arbitrarily large finite coupling. Perturbative displacement, finite-mode numerics, or asymptotic QNM locations without residues and arc estimates do not supply this. No such decisive input was obtained in this bounded search.
