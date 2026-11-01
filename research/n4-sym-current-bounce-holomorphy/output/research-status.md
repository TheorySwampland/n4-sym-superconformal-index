# Planar current bounce holomorphy research status

The proposition in [Physics Atlas 116](../input/116-planar-n4-current-bounce-holomorphy.md) remains **undecided**. The strongest current result is a reduction of the zero-momentum spatial-current response to the Euclidean current trace, together with conditional theorems that continue controlled spin families through the bounce corridor. The classical benchmark and spectral ambiguity constructions identify what these theorems must add to perturbative information. None establishes an affirmative theorem or a counterexample for the complete finite-coupling SYM response.

The entry and source-authority statement were read in full at the start of this exploration. The observable, order of limits, selected corridor, and finite-coupling quantifiers remain those in the input. In particular, the goal is a common continuation domain for the whole strong-coupling tail; no coupling-uniform amplitude bound is required.

## Classical result

With the specified vacuum-normalized current and Fourier convention

\[
C_\infty(z)=\int_{\mathbb R}\frac{d\nu}{2\pi}
e^{-i\nu z}\,\frac{A\nu^2}{\cosh(\nu/2)-\cos(\nu/2)},
\]

the normalization is \(A=\pi^3/12\). The exact continuation has

\[
\operatorname{PP}_{z=1/2+i}C_\infty(z)
=\frac{i\pi^2}{6(z-1/2-i)^3}.
\]

This is the only classical pole inside any prescribed \(\Omega_\epsilon\), \(0<\epsilon\leq1/8\). A normally convergent double series gives the full pole lattice. Subtracting the first thermal and oscillatory spectral terms leaves a Fourier remainder holomorphic for \(|\operatorname{Im}z|<3/2\), with an explicit integrable bound. See [the full derivation](../work/classical-benchmark.md).

The same note states a sufficient negative criterion: an exact nonzero oscillatory exponential tail with an analytically controlled background and a strictly faster exponentially decaying remainder yields a genuine pole. Establishing that decomposition for a sequence of arbitrarily large finite couplings would refute the proposition. A finite-order shift supplies neither the background control nor the remainder estimate.

## Conditional affirmative result

Write \(R_\lambda(u)\) for the exact positive-time integrated retarded germ, with \(R=-i\langle[j,j]\rangle\). KMS gives the strip-edge identity needed for

\[
F_\lambda(z)=C_\lambda(z-i)+iR_\lambda(z-i/2)
\]

above the upper physical-strip boundary. Distributional analytic gluing makes this an extension of \(C_\lambda\), provided the boundary distributions and retarded germ satisfy the stated hypotheses. The bounce maps to \(u_b=(1+i)/2\); the shifted \(C_\lambda\) term is holomorphic there and cannot cancel a retarded singularity.

A common retarded domain \(\{\operatorname{Re}u>0,\ |u|<R\}\) with \(R>1/\sqrt2\) suffices. More strongly, convergence of the exact integrated retarded generalized-power OPE at \(r_0=7/8\), with agreement with the physical germ, would establish the full permitted width \(\epsilon=1/8\). Abel summation proves this implication without requiring any coupling-uniform bound on OPE partial sums. See [the theorem and its hypotheses](../work/retarded-continuation.md).

Neither physical-strip convergence in the planar limit nor positivity of the full spectral density bounds dimension-ordered signed OPE partial sums. The finite-central-charge scalar theorem therefore cannot be passed to this planar integrated current with the available estimates. Spatial integration also requires tensor, spin, and lightcone control. Failure of the sufficient radial OPE criterion would not itself refute the target; continuation through the selected corridor can be possible even when a radial series has a smaller convergence radius.

## Causal integration result

Microcausality reduces the real positive-time spatial integral to \(r<t\). For a projected angular harmonic of degree \(J\), the ordinary-integrable range \(\Delta-J>4\) gives the exact weight

\[
I_{\Delta,J}=\pi2^{\Delta-3}(J+1)
\frac{\Gamma((\Delta+J-2)/2)\Gamma((\Delta-J-4)/2)}{\Gamma(\Delta-2)}.
\]

This weight can grow nearly as \(2^\Delta\), so compact causal support does not preserve the local Euclidean OPE radius. [The causal integration calculation](../work/causal-integration.md) proves the formula, derives a spin-weighted summability condition, and distinguishes ordinary integrable terms from lightcone distributions and logarithmic resonances. A current tensor projection is essential: even the vacuum identity contributes more than one angular harmonic. The vacuum projection reproduces the normalized retarded coefficient \(\pi^2/(3t^3)\).

The tensor projection has now been derived explicitly, as described below. The remaining estimate concerns its complete thermal coefficients, including endpoint and resonant sectors. Bounds for local scalar coefficients at zero spatial separation do not supply it.

## Current trace reduction

The [conserved tensor calculation](../work/current-tensor.md) gives a simpler exact formulation. If \(T_{\Delta,J}\) is the coefficient of \(\rho^{\Delta-6}U_J(\tau/\rho)\) in the Euclidean current trace, its integrated positive-time retarded coefficient is

\[
\mathfrak b_{\Delta,J}=\frac13W_{\Delta,J}T_{\Delta,J},
\qquad
W_{\Delta,J}=2\sin\pi(\Delta/2-3)\,I_{\Delta,J},
\]

with distributional limits at resonances. At the level of the complete response, the integrated charge-density commutator vanishes for positive time and spatial isotropy leaves three equal spatial-current components. Thus the target is one third of the retarded trace. No finite density susceptibility is needed for this statement.

The trace has the pure scalar harmonic expansion used in thermal inversion. Consequently a separate spinning inversion kernel is unnecessary: the existing contour argument applies if its angular analyticity and growth hypotheses hold for the trace. These hypotheses and a controlled local planar trace are additional inputs; the problem assumes only the integrated planar physical-strip limit. The full Ward derivation also shows that current conservation does not automatically cancel the exponential high-spin integration cost.

## Spin sum continuation

[The fixed-twist theorem](../work/large-spin-thermal.md) proves right-half-plane continuation when the exact trace coefficients are controlled Mellin moments supported on \([1,\infty)\). A beta integral sums the even-spin series into a rational kernel proportional to \((1-X^2)/(1+X^2)^2\), with \(X=2ux/v\). Its singularities lie only at imaginary \(u\). Finite low-spin subtractions and finite endpoint derivatives are included. A controlled remainder supported on \(v\geq2\) supplies \(2^{-J}\) suppression and gives absolute convergence at least for \(|u|<1\).

[The moving-spin theorem](../work/spin-resummation.md) handles exact analytic spin interpolations with subexponential positive-real-spin growth and sufficiently small vertical exponential type. It yields a common sector containing \(u_b=(1+i)/2\). A logarithmically growing twist contributes no positive vertical exponential type under the stated complex-spin asymptotic hypothesis, although its real-spin behavior alone does not prove that hypothesis.

These results show that the radius-\(1/2\) obstruction of a raw high-spin series can be bypassed by controlled summation. They do not establish the required exact trace representations, the moving-trajectory residue bounds, or normal convergence of the sum over all twists and families. That complete sum can be singular even when every individual family continues.

## Scalar OPE and thermal data

[The current OPE calculation](../work/current-ope.md) fixes the scalar-singlet contribution to the high-frequency spectral power tail, including its gamma-function coefficient and vacuum normalization. It proves that every finite collection of cutoff power or logarithmic tails, with the full KMS factor retained, is holomorphic on each prescribed \(\Omega_\epsilon\). An unprotected-operator tail can dominate the classical oscillatory exponential on the real frequency axis without settling bounce holomorphy.

The kinematic coefficient grows factorially with dimension. A controlled sum therefore needs the actual thermal OPE products, not just the vacuum dimensions. The thermal trace samples diagonal heavy-state matrix elements at dimensions of order \(N^2(RT)^4\) in the plasma limit. Fixed-charge vacuum integrability data do not provide this ensemble. The available massive-field one-point estimate also lacks uniform validity over the fixed-coupling string tower, because its saddle reaches string-scale curvature.

## Perturbative ambiguity

[An explicit construction](../work/spectral-ambiguity.md) gives two even positive meromorphic spectral families with KMS detailed balance, identical leading ultraviolet normalization, the same classical limit on \(S\), and the same complete asymptotic expansion in \(\lambda^{-3/2}\). Their difference and every time derivative are \(O(e^{-\lambda})\) on closed narrower physical strips.

One family has poles at \(1/2+i(1+\lambda^{-3/4})\), and thus violates every proposed common neighborhood at sufficiently large coupling even though the old bounce point is regular. The other has a common extension to \(\Omega_{1/8}\) at every finite coupling. The construction uses a Gaussian suppression of an exponentially small spectral sector to produce the latter family.

These models are not derived from a local SYM current. They establish only that the stated weaker analytic data and all perturbative coefficients do not force either answer. Exact theory-specific information about the completion remains essential.

The ambiguity persists under stronger spectral assumptions. [A second construction](../work/thermal-product.md) imposes no frequency-plane zeros and an entire reciprocal of exponential type exactly \(1/2\). Finite replacements in a thermal product give a family holomorphic on \(S\cup\{\operatorname{Re}z>0\}\), proved through an exact constant-coefficient ODE. A displaced classical family instead has poles at \(1/2-e^{-\lambda}+i\). Both approach the classical response with error \(O(e^{-\lambda})\) on narrower physical strips. This second pair has a trivial common formal expansion and piecewise coupling dependence in the affirmative family; it does not match actual SYM perturbation theory. Its implication is that the thermal product assumptions and exponential type still do not fix the necessary asymptotic pole distribution.

## Literature implication

The targeted source search has supplied no decisive exact finite-coupling input. [The evidence note](../work/finite-coupling-evidence.md) records its scope and source passages:

* The corrected order-\(\lambda^{-3/2}\) current equations and their partial resummation do not control the exact ultraviolet tail.
* The exact cigar example removes the bounce while keeping classical QNM locations. Residues and contour arcs matter as well as pole positions.
* Finite-coupling algebraic OPE tails can have individually harmless continuation through this corridor, but they prevent assuming an exponential remainder after subtracting only the vacuum term. The full relevant OPE background needs control.
* Recent scalar resurgence machinery and stress-tensor truncation instabilities concern different channels or approximations. They do not settle the selected current proposition.

This is a bounded investigation, not a claim of an exhaustive literature-status proof.

## Next research target

The unresolved quantity is the exact finite-coupling planar response at arbitrarily high frequency, or an equivalent controlled continuation of its positive-time retarded germ. The most useful next steps are:

1. Establish angular analyticity and growth bounds for the exact planar current trace, or a finite-\(N\) trace inversion with sufficient control to take the required limit.
2. Apply that inversion to exact fixed or moving spin families, including resonant logarithmic terms, and bound their complete twist sum on a common corridor. The single-family continuation machinery is now available.
3. In parallel, identify a theory-specific constraint on the large-index QNM distribution or an exact spectral remainder. Thermal product assumptions and finite collections of OPE tails have both proved insufficient by themselves.

The classical calculation, conditional theorem, and model construction are recorded with derivations. They have not undergone a separately commissioned independent review. The actual yes-or-no research target remains open in this unit.
