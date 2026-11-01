# Planar current bounce holomorphy research status

The proposition in [Physics Atlas 116](../input/116-planar-n4-current-bounce-holomorphy.md) remains **undecided**. This exploration has established an exactly normalized classical benchmark, a conditional retarded continuation theorem, and explicit spectral models showing why perturbative information does not decide the question. None is an affirmative theorem or a counterexample for the exact finite-coupling SYM current.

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

The next missing estimate is therefore specific: control of the complete projected current coefficients with their causal integration weights, including the endpoint and resonant sectors. Bounds for local scalar coefficients at zero spatial separation do not supply it.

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

1. Establish the derived spin-weighted summability bound for the actual current coefficients, retaining lightcone distributions and resonant logarithmic terms. Large-spin thermal inversion data are a possible source of the required suppression; no such estimate has been established here.
2. Identify a theory-specific constraint on the large-index QNM distribution or complex-frequency indicator. The thermal product assumptions alone have now been shown insufficient in the model class above.
3. Seek a theory-specific sectorial estimate or nonperturbative reconstruction that controls the complete OPE background and the exponentially small bounce sector together.

The classical calculation, conditional theorem, and model construction are recorded with derivations. They have not undergone a separately commissioned independent review. The actual yes-or-no research target remains open in this unit.
