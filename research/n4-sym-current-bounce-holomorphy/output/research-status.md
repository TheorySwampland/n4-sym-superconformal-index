# Planar current bounce holomorphy research status

The proposition in [Physics Atlas 116](../input/116-planar-n4-current-bounce-holomorphy.md) remains **undecided**. The results include an exact spectral formula for the formal first string correction and its seventh-order leading bounce divergence; a reduction of the zero-momentum response to the Euclidean current trace; and conditional continuation and coupling-growth theorems. A local formulation now removes the global-supercharge assumption from the protected Ward defect. Nonlinear massive-response estimates and an exactly summed pole tower give more concrete control of model remainders. None establishes an affirmative theorem or a counterexample for the complete finite-coupling SYM response.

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

[The exact classical resummation](../work/classical-resummation.md) now reconstructs the full oscillatory spectral sector from the factorial momentum-space OPE. Its Borel transform is the vacuum-subtracted retarded time function; contour rotation crosses poles at \(n(1+i)/2\), and their residues reproduce the exact Poisson-kernel spectral response. The contour arcs are controlled explicitly. This verifies the all-order mechanism in the classical benchmark, without supplying a finite-coupling summation theorem.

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

## Finite central charge angular bound

[The angular analysis](../work/thermal-angular.md) resolves a substantial part of the inversion assumptions at each finite \(N\). Relativistic causality gives the nonperturbative screening bound \(E\geq|\omega_n|\). Together with spatial reflection positivity, it yields the needed complex-angle analyticity on the sector generated by the current. The normalized dimension-three short-distance behavior bounds growth on closed angular subsectors. Displaced contours retain the endpoint distributions and give fixed-radius angular inversion for even \(J>12\), a sufficient nonoptimal threshold.

The planar step is still separate. A concrete sufficient estimate is a uniform cumulative bound on the positive KK spectral measure,

\[
\sup_N M_{N,\lambda}(E)\leq K_\lambda(1+E)^6.
\]

It would transfer the angular bounds, provided the local planar correlator is identified on a Euclidean set. The constant may depend on coupling. Vacuum current normalization fixes the finite-\(N\) ultraviolet asymptotic but does not make its onset uniform in \(N\); the stipulated zero-momentum strip limit does not bound the full local KK measure.

[A Gaussian comparison](../work/gaussian-local-comparison.md) proves a restricted positive result: when one positive relativistic invariant-mass measure determines the complete conserved-current thermal covariance, the zero-momentum response inside the physical strip bounds every separated local positive KK norm. The proof retains the tensor weights and all transverse momenta. This gives local normality in that class, but not a uniform short-distance power bound. Interacting thermal response functions do not have the assumed common mass representation. An attempted free-scalar condensate counterexample fails under the actual ball integral: its static long-range gradient term leaves a nonzero constant in the integrated response, which grows together with the local norm.

[The spatial screening decomposition](../work/spatial-screening-tensor.md) identifies the missing sector more precisely. At each nonzero Matsubara frequency, spatial rotations allow positive spin-one and scalar screening measures. The scalar part contributes to the local reflected norm while its canonical spatial-current tensor vanishes at zero momentum. Contact terms and physical-time KMS positivity tie the frequencies together, so freely changing those measures does not construct a thermal counterexample. A finite-moment Ward estimate exists, but its positive moments diverge for a continuum dimension-three current.

## Thermal source test

[The source analysis](../work/thermal-source-bound.md) tests whether thermodynamics can supply that uniform bound. For the specified generator, the exact half-BPS tower \((\operatorname{Tr}Z^2)^m\) has \(Q^T=m\) and sphere energy \(2m/R\). Its positive Gibbs contribution diverges at \(|\mu|\geq2/R\). A genuine homogeneous chemical-potential neighborhood therefore shrinks to zero in the prescribed flat limit. This blocks a source-analyticity shortcut; it does not invalidate the zero-source canonical state or imply a divergent susceptibility.

Localized sources remain a possible route. A uniform zero-free bidisk and an \(O(C_J)\) bound on the connected source functional would bound separated normalized current correlations by Cauchy's estimate. A color-independent Sobolev inequality prevents the classical bosonic runaway for sufficiently small localized \(L^3\) source norm. The full quantum bound, including fermions, renormalization, localization of the free-energy change, and scale dependence, remains unproved. Zero-source pressure and static susceptibility do not supply it.

[The regulated quantum calculation](../work/quantum-source-bound.md) advances this route in two ways. Momentum-square completion is an exact operator identity for the bosonic part. More substantially, successive conditional-Gaussian bounds give a scalar-current variance proportional to \(N^2-1\) while retaining arbitrary nonnegative commutator coupling and gauge backgrounds. The estimate is for a positive bosonic cutoff measure; the full Yukawa/Pfaffian measure and ultraviolet contact removal remain outside it.

For a localized fermionic perturbation of the full regulated interacting Hamiltonian, bounded-operator estimates give a volume-local \(O(N^2)\) free-energy bound. An \(N\)-independent zero-free source disk would then yield an \(O(N^2)\) Hessian by Carathéodory's estimate. The generic perturbation bound guarantees only a disk of order \(N^{-2}\). A static Gaussian-fermion determinant has the desired uniform strip exactly, but time-dependent backgrounds, gauge projection and the coupled theory do not inherit that determinant argument automatically. Unitary imaginary-source bounds also do not provide the missing disk.

[The Yukawa-force calculation](../work/yukawa-force-bound.md) now controls an actual interaction term without assuming Pfaffian positivity. In canonical conventions its sharp fixed-direction bound is

\[
\sum_a(\mathcal F_I^a)^2\leq\frac{40}{3}\lambda(N^2-1).
\]

The proof uses the maximal Casimir of the adjoint fermion Fock representation; even restricting to color singlets does not improve this norm. Operator square completion and a gauge-invariant virial relation preserve the desired color scaling. Their direct scalar-moment bounds nevertheless grow as inverse powers of the sphere curvature mass. Uniform infrared control, connected current fluctuations, and ultraviolet contact removal are still needed for the flat thermal limit.

[The nonstatic projection](../work/nonstatic-current-projection.md) narrows that estimate to the observable actually needed. Holomorphic extension of \(C_\lambda''\) on the prescribed star-shaped domain is equivalent to extension of \(C_\lambda\), with integration constants fixed on \(S\). The associated descendant KK measure kills the external zero Matsubara mode and has a gap \(2\pi T\). Directly subtracting that mode instead creates an artificial spatial singularity and cannot be used casually inside inversion.

The integrated scalar-current vertex annihilates the kernel of the covariant spatial Laplacian. A computed static/nonstatic scalar contribution is infrared finite without the curvature mass. These results show that bounding every scalar amplitude was stronger than necessary. They do not gap every internal constituent or control the interacting screening residues; the relevant gradient and Ward cancellations must be retained in the full theory.

[The current sum rule](../work/current-fsum.md) gives an exact canonical-cutoff improvement. The global spatial-current double commutator reduces to gradient, scalar-potential, fermion-kinetic, and Yukawa energies, with no inverse scalar mass. General spatial localization introduces scalar-amplitude terms, while a transverse plane wave avoids them. The bare positive spectral sum still contains a quartically divergent vacuum contribution; subtracting it removes positivity. Gaussian time smearing defines an exact positive finite-energy window with normalized vacuum contribution \(\pi^2E^4/48\), but its unequal-time thermal correction is not fixed by the equal-time energy identity. The transverse partially integrated sector is therefore a more focused route, with ultraviolet control still required.

[A continuum filtered sum rule](../work/current-signed-moment.md) advances the ultraviolet step. A combination of Euclidean responses at \(Q,2Q,3Q\) cancels both allowed contact polynomials and gives a positive rational spectral window. Under a stated planar thermal OPE hypothesis, its vacuum-subtracted first moment tends to \(-4\epsilon/(45C_J)\), where \(\epsilon\) is the thermal energy density. The [protected stress coefficient](../work/current-stress-ope.md) is derived independently from vacuum \(JJT\) data. Restoring the finite positive vacuum window then bounds the planar zero-momentum spectral weight below energy \(Q\) by \(O_\lambda(Q^4)\). The result needs the relevant planar OPE and does not supply uniform finite-\(N\) local control. The dimension-four BPS double trace is suppressed only after the planar limit; at finite \(N\), its slightly lower dimension can obstruct the ordinary unfiltered moment.

[The transverse three-momentum difference](../work/transverse-screening-difference.md) gives a separate positive continuum observable. At each Matsubara frequency, \(F_n(0)-2F_n(Q^2)+F_n(2Q^2)\) cancels contact terms and has a positive screening kernel. Its sum bounds the local transfer norm after integrating along the current polarization. This reduces that route to a finite three-momentum estimate. It is not determined by the problem's zero-momentum strip data, and the partially integrated operator needs its own continuation argument. The continuum vacuum also retains a nonzero threshold moment \(\pi^2Q^4/12\), which a naive cancellation of bare current sum rules would miss.

The attempted interaction bound now has concrete limitations. [An exact reflection smearing](../work/current-reflection-comparison.md) represents the positive difference without ultraviolet divergence, but ordinary Gaussian self-variance domination loses that cancellation. The scalar commutator potential is not jointly convex, and the fermionic trace subtracts a positive Yukawa covariance from its scalar Hessian. [Color-singlet fermion trial states](../work/fermion-current-energy-obstruction.md) have separated current covariance of order \(N^4\) with energy of order \(N^2\); these are not Gibbs states or counterexamples to the stipulated strip limit. [The massive oscillator calibration](../work/current-resolvent-obstruction.md) shows why retaining the spectral resolvent matters: its susceptibility remains bounded when its bare double commutator grows with the mass. An explicit free Landau-cut calculation also makes the three-momentum physical-frequency density negative in part of its support, even though its spatial screening representation is positive. A bound must use the actual Gibbs weights and retain the appropriate resolvent.

[The actual supersymmetry descendant](../work/current-susy-descendant.md) gives a more specific thermal route. A transverse current component is a supervariation of \(\chi\sim\operatorname{tr}(\phi\psi)\), but its positive CAR norm retains a scalar singlet. [The exact Gibbs Ward identity](../work/thermal-susy-pairing.md) preserves the resolvent and isolates a connected causal Ward defect; it retains the required \(H\pm P_3\) kinematics. CPT makes its zero-momentum or momentum-even/opposite-helicity average odd in time. The earlier claim for each directed finite-momentum channel has been corrected: that channel only obeys simultaneous frequency and momentum reversal. An R-charge insertion gives \(\langle WR\rangle=r\langle h\rangle/2\) under the stated regulated charge-algebra and thermodynamic-limit hypotheses. Existence of these global-charge insertions is not supplied by the ordinary local thermal limit. [Causally buffered supercharge smearing](../work/local-thermal-susy-ward.md) preserves the local transformation with a finite vacuum norm, although localization flux and composite correlations remain.

[The local double-variation formulation](../work/local-ward-remainder.md) removes that global-insertion requirement from the defect itself. Define \(\mathcal L_q(B)=-\tfrac12\langle\delta_{q^\dagger}\delta_qB\rangle_\beta\) by local supersymmetry derivations. It equals the regulated \(\langle WB\rangle\) when that product exists, while the bilocal version involves only ordinary current and predecessor two-point distributions. The protected R-current insertion is therefore fixed by the local stress expectation. Long singlet even-spin superprimaries have zero direct contribution; their first allowed defect data are level-four descendants of dimension \(\Delta+2\), independent of the bottom one-point function. This supplies a two-power improvement for each long contribution, but no bound on their complete sum. [The sphere analysis](../work/sphere-local-susy-limit.md) separates this local construction from the additional estimates required to identify a limit of global sphere-charge products.

[The protected Ward-defect exchange](../work/current-protected-exchange.md) is now explicit. For its stated canonical helicity and Fourier convention, the unnormalized protected resolvent term is

\[
G_{W,E}^{(R)}(\Omega,k)
=\frac{\epsilon(3k^2-\Omega^2-4i\Omega k)}{18(\Omega^2+k^2)^2}.
\]

The spatial pressure insertion is essential to its value \(-\epsilon/(18\Omega^2)\) at zero momentum. [An independent protected spinor-stress calculation](../work/spinor-current-stress.md) reproduces the current stress coefficient after including \(2G_W\). The momentum-even difference \(\Delta_Q(2G_W)\) survives, with leading term \(-2\epsilon Q^4/\Omega^6\). These are protected OPE contributions, not the full finite-frequency defect; their [lightcone Wilson distributions](../work/protected-ward-distribution.md) do not identify a physical isolated plasma excitation. Neither the local defect functional nor the historical \(W\)-weighted shorthand is generally KMS, so its imaginary-frequency resolvent is not silently treated as a compact Euclidean thermal transform. The unproved input is the remainder and connected resolvent bound.

[The local-defect moment](../work/local-ward-moment.md) gives a conditional observable consequence. At zero momentum its signed density is \(\rho_{J_1}(\omega)-\omega s_{\chi_1}(\omega)\), with exact vacuum cancellation. Euclidean OPE control plus subtracted dispersion gives a rationally filtered first moment \(-\epsilon/18\); weighted real-axis integrability additionally gives the ordinary moment. The local selection rule leaves only the protected conserved-current block at that leading degree, while long contributions start two inverse powers later. These statements retain the predecessor's component normalization and do not turn the signed moment into a total-variation or positive-residue bound.

[The Konishi source identity](../work/konishi-source-identity.md) tests whether the first unknown scalar could be eliminated by an equation of motion. A compensated field rescaling is contact-only, but the conformal-primary Konishi descendant is non-null. A raw Kähler source also changes gauge and superpotential coordinates; it is not the tangent derivative of the N=4 pressure. [A direct weak-coupling calculation](../work/konishi-thermal-leading.md) gives \(\langle\mathcal S_{\rm alg}\rangle_T-\langle\mathcal S_{\rm alg}\rangle_0=-3\lambda(N^2-1)T^4/16+O(\lambda^{3/2}(N^2-1)T^4)\) in its explicit leading descendant normalization, including both Yukawa and quartic contributions. [The anomaly matching](../work/konishi-anomaly-thermal.md) keeps the supersymmetric descendant definition and excludes adding an arbitrary thermally enhanced multi-trace term. Thus a universal thermal-vanishing shortcut is excluded. [The component projection](../work/konishi-current-projection.md) retains this scalar at zero momentum and identifies a separate spin-two source; neither is fixed by the pressure restricted to the conformal line.

## Spin sum continuation

[The fixed-twist theorem](../work/large-spin-thermal.md) proves right-half-plane continuation when the exact trace coefficients are controlled Mellin moments supported on \([1,\infty)\). A beta integral sums the even-spin series into a rational kernel proportional to \((1-X^2)/(1+X^2)^2\), with \(X=2ux/v\). Its singularities lie only at imaginary \(u\). Finite low-spin subtractions within each fixed-twist family and finite endpoint derivatives are included. A controlled remainder supported on \(v\geq2\) supplies \(2^{-J}\) suppression and gives absolute convergence at least for \(|u|<1\).

[The moving-spin theorem](../work/spin-resummation.md) handles exact analytic spin interpolations with subexponential positive-real-spin growth and sufficiently small vertical exponential type. It yields a common sector containing \(u_b=(1+i)/2\). A logarithmically growing twist contributes no positive vertical exponential type under the stated complex-spin asymptotic hypothesis, although its real-spin behavior alone does not prove that hypothesis.

These results show that the radius-\(1/2\) obstruction of a raw high-spin series can be bypassed by controlled summation. They do not establish the required exact trace representations, the moving-trajectory residue bounds, or normal convergence of the sum over all twists and families. That complete sum can be singular even when every individual family continues.

## Complete family estimate

[The full-sum analysis](../work/complete-inversion.md) makes the remaining quantitative requirement explicit. For exact fixed-twist Mellin representations, the large-twist kernel obeys

\[
\sup_{u\in K}|H_\sigma(u)|
\lesssim_K M_\sigma\sigma^{-3/2}
\left(\max_{u\in K}|u|\right)^\sigma,
\]

where \(M_\sigma\) includes the total measure variation of every family at that twist. A shared strict measure-growth exponent below \(\tfrac12\log2\) suffices for some positive common width; the full width \(1/8\) requires the stronger threshold \(0.1837945\ldots\). These are sufficient absolute bounds for the specified representation, not necessary conditions for the full correlator.

An alternative formula sums the sector into a primitive of a second-sheet discontinuity of the complete trace. At the bounce it probes \(|v\bar z|\leq1/2\), but on continued angular sheets. Ordinary Euclidean radial convergence does not control that object. A direct interchange with the original real-domain inversion integral fails an absolute-convergence test because its dimension Mellin kernel grows exponentially in both vertical directions.

[The continued-cut geometry](../work/continued-cut-geometry.md) shows why the direct positive norm estimate cannot simply replace the missing bound. The second discontinuity contains four continued branch values, while the two physical Wightman orderings control only their direct tubes. At the bounce, the two relevant \(\bar z\) paths end at the same coordinate with arguments \(3\pi/2\) and \(-\pi/2\), differing by a full winding. Continuing the spectral representation along the crossed path requires a positive exponential moment rather than its controlled damping. No thermal-image local-OPE norm patch covers this endpoint. This rules out that shortcut, not the desired continuation.

[The operator analysis](../work/radial-monodromy.md) retains the valid radial monodromy unitary, including the central full rotation that commutes with the canonical cylinder Hamiltonian. The obstruction is its channel: it phases the exchanged OPE state, whereas a Gibbs-trace insertion phases thermal energy states. A single such insertion even changes the identity coefficient to a twisted partition-function ratio. The required bound is instead a thermal-to-radial norm comparison or a controlled thermal Gram form. Ordinary relative entropy does not supply the stronger relative-density moment needed for that comparison. Near-degenerate mixing can compensate \(N^{-2}\) phase changes with \(N^2\) thermal weights, so protected leading dimensions do not remove the issue.

The omitted low-spin sector still contains infinitely many scaling dimensions. Logarithmic and endpoint terms must also be retained. The classical resummation demonstrates why: nonzero high-order retarded coefficients coexist with vanishing discontinuity of regular pure protected blocks. Thermally enhanced mixing can preserve logarithmic contributions even when anomalous dimensions vanish as \(N\to\infty\); the actual current mixing coefficients and their complete sum remain unknown.

[The Hagedorn analysis](../work/hagedorn-thermal-norm.md) tests an actual finite-string counting input. Its exponent tends to zero as \(2\sqrt2\pi\lambda^{-1/4}\), and ideal planar multi-trace counting preserves the same convergence threshold. Cauchy–Schwarz would halve this counting contribution, but still requires a thermal matrix-element norm with its planar normalization controlled. An explicit signed-measure construction further shows that bounds on every spin moment do not bound the total variation used in the complete-family criterion. Hagedorn data therefore supply a favorable counting scale, without the two missing weighted estimates.

[The Blaschke-family construction](../work/blaschke-family-growth.md) strengthens that obstruction beyond total variation. Exact real signed measures on a fixed compact support have every spin moment bounded by one, yet their actual beta-integrated continuation kernel grows exponentially at the bounce. A diagonal twist sequence has an absolutely convergent local Euclidean expansion and a normal initial retarded sum, while the continued family terms do not tend to zero. This does not rule out another resummation or provide physical CFT data. The same note weakens the sufficient absolute-measure hypothesis to a fixed finite-order distribution norm, a negative Sobolev norm, or an analytic functional norm, retaining the earlier exponential margin.

[The complete-trace angular projection](../work/kms-angular-projection.md) gives a constructive alternative to separate fixed-twist measures. An exact Cauchy projection and radial primitives reconstruct the initial retarded germ while retaining moving twists and cancellations between families. An explicit integrable contour majorant would continue that formula. KMS improves the radial image geometry on every trimmed integration triangle, but the margin collapses at its endpoints and the transported winding remains. Its simultaneous action on the two complex coordinates also preserves their same-sign imaginary parts, so it cannot move the necessary residues into a direct positive screening tube. The new formula specifies a complete-correlator estimate; KMS alone does not supply it.

[The moving-logarithmic-twist theorem](../work/log-spin-moment-calculus.md) treats a specific class of actual large-spin behavior without freezing the trajectory. An exact \(a\log(1+k/\eta)\) twist shift acts by a Mellin average of real contractions of the same coefficient moment functional. It gives continuation on \(\operatorname{Re}u>0,\ |u|<1\), containing the full permitted translated tube. A finite-variation moment norm controls exact trajectory corrections, and the genuine one-loop harmonic-number trajectory satisfies this class after a cutoff. Formal large-spin expansions and the known cusp coefficient do not establish that norm for the exact finite-coupling QSC trajectory or its thermal coefficients; bounded-twist multi-trace families remain separate.

[The classical folded-string bound](../work/classical-spin-hardy-bound.md) verifies the remainder norm for another physical benchmark, using its exact elliptic parametrization rather than a formal large-spin series. A controlled inverse gives a logarithmic remainder analytic in a shifted right half-plane and bounded by \(O(\log|S|/|S|)\). Hardy–Laplace theory turns it into an exact finite-variation moment after a spin cutoff. This handles the full classical folded trajectory, conditional on the separate thermal coefficient norm; it does not establish the exact finite-coupling QSC remainder.

## Scalar OPE and thermal data

[The current OPE calculation](../work/current-ope.md) fixes the scalar-singlet contribution to the high-frequency spectral power tail, including its gamma-function coefficient and vacuum normalization. It proves that every finite collection of cutoff power or logarithmic tails, with the full KMS factor retained, is holomorphic on each prescribed \(\Omega_\epsilon\). An unprotected-operator tail can dominate the classical oscillatory exponential on the real frequency axis without settling bounce holomorphy.

The kinematic coefficient grows factorially with dimension. A controlled sum therefore needs the actual thermal OPE products, not just the vacuum dimensions. The thermal trace samples diagonal heavy-state matrix elements at dimensions of order \(N^2(RT)^4\) in the plasma limit. Fixed-charge vacuum integrability data do not provide this ensemble. The available massive-field one-point estimate also lacks uniform validity over the fixed-coupling string tower, because its saddle reaches string-scale curvature.

[The canonical heavy-current vertex](../work/current-heavy-vertex.md) computes a more favorable scalar-probe product. A specified \(\varphi_\Delta F^2\) interaction gives a normalized current OPE coefficient proportional to \(g_\Delta\Delta^5 2^{-\Delta}/\sin(\pi\Delta/2)\). Combining it with the specified classical \(\varphi W^2\) one-point formula gives kinematic growth exponent \(\log[\pi/(2\sqrt2)]=0.105009115\ldots\). This is below the complete-family sufficient threshold before density and coupling growth are included. Neither the actual string couplings, resonance mixing, uniform thermal probe approximation, nor the high-spin measure follows from that fixed-vertex calculation.

[The supermultiplet projection](../work/massive-supermultiplet-coupling.md) now closes the separate vacuum projection gap. Viewing the selected R-current as an \(\mathcal N=1\) flavor current gives its exact unit-normalized \(JJK\) coefficient from the common \(20'\)-scalar coefficient, with no additional kinematic zero for \(\Delta_K>4\). A published stress component yields the polynomial \((\Delta_K-4)(\Delta_K-6)(\Delta_K-8)(\Delta_K-10)\), nonzero for \(\Delta_K>10\). These statements include the full physical current, rather than a metric-only mode. Nonzero cubic data still do not fix the thermal contraction: an explicit higher-curvature probe source changes or cancels the one-point function while preserving the same cubic vertex. The remaining invariant input is the complete thermal higher-point completion and mixing.

## String propagation test

[The radial null calculation](../work/radial-string-limit.md) finds a flat classical Penrose limit, with vanishing limiting five-form and free quadratic string modes. It therefore supplies no universal \(\omega\log\omega\) phase that would remove the bounce. Nonradial rays have inverse-square tidal profiles, but that limit does not commute with setting the boundary momentum to zero and leaves singular-endpoint matching undetermined.

[The first nonlinear radial interaction](../work/radial-string-interaction.md) now goes beyond that quadratic limit. The true null Fermi metric has \(g_{uu}|_{V=0}=2r_h^4(X^2)^2/(3L^2u^6)+O(X^6)\), with \(u\) the affine radial coordinate; its pure AdS counterpart vanishes exactly. The constrained bosonic Hamiltonian and source normalization give a quartic strength \(\alpha'^3E^2r_h^4/(L^2u^6)\). At the classical current matching radius this reproduces \(\lambda^{-3/2}\nu^4\). This establishes a nonlinear black-brane tidal vertex, without determining its normal-ordered elastic current matrix element. The Green–Schwarz/RR completion, endpoint matching and fixed-coupling high-frequency resummation remain necessary.

[The finite-segment calculation](../work/radial-string-transition.md) evaluates a nonzero, level-matched vacuum-to-four-oscillator transition from that vertex. At fixed regular radial endpoints, interaction duration reduces its enhancement to \(\nu/\lambda\); \(\sqrt\lambda\ll\nu\ll\lambda\) gives a rapid weak transition in the specified endpoint basis. A cutoff-independent Born estimate controls regulated evolution, without proving an unregulated propagator for the negative quartic truncation. Fermionic vertices cannot cancel this four-boson coefficient at the first transverse interaction order. The fixed-endpoint hierarchy fails at the shrinking current matching radius, where oscillatory phases and other quartic terms matter. This identifies an inelastic channel, not an elastic boundary-current phase.

[The inclusive pulse calculation](../work/radial-string-inclusive.md) sums all four-boson final states and gives \(P_{\rm inel}\sim(19\pi^4/18)J_w^2\), with \(J_w\asymp\nu/\lambda\), a uniform regulated probability remainder, and invariance under consistent endpoint transformations. It also proves why this is insufficient for the current: purely forward unitary channel conversion leaves the total horizon flux \(T^\dagger T\) unchanged. Massless-channel depletion can therefore coexist with zero absorptive-response change. The complete boundary-source, reflection, and transmission map is the necessary missing object; the isolated switched quartic metric is not itself an established IIB background.

[The stationary channel model](../work/radial-string-stationary.md) supplies an energy- and flux-conserving embedding of those first transition amplitudes. Forward conversion samples \(E-k_m\), while reflection samples \(E+k_m\); only the latter changes inclusive transmission. The note controls open-channel thresholds and the closed-channel remainder. An exact analytic two-channel example has algebraic forward conversion and exponentially smaller reflection, yet first Born reflection has an exponentially large relative error in the rapid weak-conversion window. Moreover, high oscillator levels negligible in the forward probability can dominate the reflected exponential. Thus absolute perturbative control and a forward level cutoff do not determine the bounce-sensitive reflection sector, even in this controlled auxiliary setting.

[The actual black-brane mass barrier](../work/radial-string-mass-barrier.md) replaces the slab kinematics by a monotone scalar radial potential. Every finite mass has the same zero-frequency horizon threshold; the apparent local thresholds are Airy turning points. At fixed exterior radii and fixed positive energy, the absorptive kernel has a controlled exponential \(e^{-\mu[D(R)+D(R')]}\), with \(D(R)=\tfrac L2\operatorname{arcosh}(R^2/r_h^2)\). The note also gives the exact sourced-flux and boundary-response formulas. This exponential does not bound the local real virtual kernel, and its Hagedorn comparison applies only to appropriately weighted sources away from the horizon.

[The horizon-source overlap](../work/horizon-source-overlap.md) identifies the complementary mass weight. Regular optical mixing \(W=-Fvq\) acting on a unit-flux ingoing light wave produces \(|vq|^2/M^4\), rather than exponential mass suppression. An exact Rindler calculation and a horizon-normalized Volterra comparison establish this for the actual scalar black-brane operator at fixed positive energy, with relative error \(O((ML)^{-2})\). A finite-order source zero improves only the inverse-mass power. For the explicit quartic creator, the already summed oscillator weights have a finite \(M^{-4}\) norm; an extra Hagedorn multiplicity must not be inserted into that sum. This controls one massive-channel cut, not the complete current change or the full string vertex.

The [logarithmic real-energy extension](../work/radial-string-mass-barrier.md#a-logarithmic-real-energy-window) preserves that mass weight uniformly for \(E/\kappa\leq A\log(\mu L)\), \(A<2/\pi\), with relative error \(O_A((\mu L)^{-2+\pi A}\log(\mu L))\). Its explicit constants expose the remaining limitation: in string variables the permitted real-frequency cutoff has coefficient below two, whereas the physical-strip tail estimate can require a larger coefficient. It also does not cover the complex frequency line. Thus this is a proved growing-energy estimate, but it does not close the exact-current interchange problem.

[The current wave equation](../work/current-string-scale.md) identifies a different regime. Its near-singularity potential is \(-5/[36(r_*-r_{*,s})^2]\). The matching radius scales as \(r_\nu/r_h\asymp|\nu|^{-1/3}\), so \(\alpha'|\mathcal C|\asymp\lambda^{-1/2}|\nu|^{4/3}\). Classical matching necessarily loses low-curvature control around \(|\nu|\asymp\lambda^{3/8}\). The corresponding core lies at proper time of order \(\ell_s\), with a spacelike Kasner asymptotic that retains order-one string corrections.

This is a breakdown scale, not a prediction of the exact smoothing width or displaced pole. Other string effects may matter earlier. The exact current connection data through the completed core, including its complex-frequency growth, are still missing. Neither the flat radial plane wave nor a selected nonsingular metric supplies them.

[The strict corrected-current equations](../work/current-core-perturbation.md) now provide an exact first-order reduction: \(B=A+(2\gamma/3)C\) eliminates the five-form correction while preserving the boundary current source, response, and incoming horizon condition. Its leading inner equation has expansion parameter \(\varepsilon=\gamma w^4\), with \(w=\nu/(2\pi)\) to zeroth order. The logarithmic coefficients are \(\pm65/2\), and the normal-form monodromy trace is \(1+65\pi\sqrt3\,\varepsilon+O(\varepsilon^2)\). The earlier \(\pm85/4\) coefficients belonged to the isolated Maxwell block.

A rational differential transformation then reduces the complete first-order inner problem to a Bessel wave with index \(1/3+(65/2)\varepsilon\). It preserves the canonical waves at infinity and gives the half-turn connection coefficient

\[
S_\varepsilon=i\left[1-\frac{65\pi\sqrt3}{2}\varepsilon\right]+O(\varepsilon^2).
\]

Both the five-form reduction and the leading inner Stokes problem are solved at this perturbative order. [The subsequent global calculation](../work/current-monodromy-variation.md) then determines the entire first-order real-frequency spectral correction from an exact monodromy residue and classical hypergeometric data. The trace identity supplies the small exponential explicitly, allowing ordinary-error Bessel matching to prove its leading oscillatory tail. For the Fourier-integrated formal coefficient, the result is

\[
\lim_{\delta\downarrow0}\delta^7C_1(z_b-i\delta)
=-\frac{975\sqrt3}{8\pi}.
\]

This is a genuine singularity with seventh-order leading blowup of the formal corrected-equation coefficient. It does not assert meromorphy of its remainder. Identifying \(C_1\) with a locally uniform coefficient of the exact SYM strip response still requires a uniform spectral remainder and an interchange of limits. No finite-coupling pole follows. A reproducible high-precision calculation checks the exact formula against its high-frequency coefficient and the known low-frequency correction.

[The special Kasner reduction](../work/kasner-reduction.md) consistently reduces the homogeneous NS–NS background sector to one function, with known canonical coefficient

\[
F(H)=4H^2+\frac{5\zeta(3)}{16}\alpha'^3H^8+\cdots.
\]

A globally strictly convex continuation of that function would reach divergent curvature in finite proper time in the chosen variables. Neither global convexity nor the exact function is known. Restricted field redefinitions can remove its higher terms order by order, so metric regularity cannot be transferred between schemes without transforming the probe and controlling the nonperturbative field map.

[The flat-string amplitude test](../work/string-amplitude-limit.md) further restricts a softness argument. The exact Virasoro–Shapiro dressing is one at strict forward transfer, and its fixed-transfer limit is a power law. In a controlled D3 tidal eikonal determinant, the potential energy-log-energy phase cancels between tidal eigenvalues. Neither result supplies the needed complex-frequency estimate for this thermal current. Every background multiplicity contributes at the same planar order, so a fixed-multiplicity on-shell amplitude is insufficient.

Here a core map means auxiliary analytic connection data inherited from the full thermal problem. The physical retarded response is fixed by the exterior problem and ingoing horizon regularity; no independent reflection boundary condition at the future singularity is being introduced.

[The thermal-winding test](../work/thermal-winding-test.md) examines a different possible mechanism. The local type-II Rindler thermal scalar has a Gaussian zero mode of proper width \(\ell_s\), but this does not fix its background amplitude or a current reflection factor. A thermodynamic loop is not automatically a leading planar current effect; a classical winding deformation and its exact R-current coupling would be additional data. The known cigar phase uses more than the local zero-mode equation. Winding remains possible, with no controlled AdS5 current construction obtained here.

[A massive Euclidean resolvent](../work/massive-resolvent-scale.md) supplies a controlled additional remainder scale. For a scalar with curvature-shaped source on the smooth Euclidean black brane, the exact Mehler–Fock measure gives derivative coefficients \(a_n\sim8\pi^2\Gamma(2n+6)/(2\pi)^{2n+6}\). The expansion is genuinely Gevrey-2, with fixed-sign optimal error \(4\pi^2m^{7/2}e^{-2\pi m}\), \(m=ML/4\). At the first massive string mass this is \(e^{-\pi\lambda^{1/4}}\). The exact positive-axis Borel sum has no adjustable ambiguity. Finite low-order subtractions do not change this order. Massive string couplings exist, but the actual IIB thermal-current projection and possible cancellations have not been computed; this model does not establish the current's Gevrey class or its continuation.

## Perturbative ambiguity

[An explicit construction](../work/spectral-ambiguity.md) gives two even positive meromorphic spectral families with KMS detailed balance, identical leading ultraviolet normalization, the same classical limit on \(S\), and the same complete asymptotic expansion in \(\lambda^{-3/2}\). Their difference and every time derivative are \(O(e^{-\lambda})\) on closed narrower physical strips.

One family has poles at \(1/2+i(1+\lambda^{-3/4})\), and thus violates every proposed common neighborhood at sufficiently large coupling even though the old bounce point is regular. The other has a common extension to \(\Omega_{1/8}\) at every finite coupling. The construction uses a Gaussian suppression of an exponentially small spectral sector to produce the latter family.

These models are not derived from a local SYM current. They establish only that the stated weaker analytic data and all perturbative coefficients do not force either answer. Exact theory-specific information about the completion remains essential.

The ambiguity persists under stronger spectral assumptions. [A second construction](../work/thermal-product.md) imposes no frequency-plane zeros and an entire reciprocal of exponential type exactly \(1/2\). Finite replacements in a thermal product give a family holomorphic on \(S\cup\{\operatorname{Re}z>0\}\), proved through an exact constant-coefficient ODE. A displaced classical family instead has poles at \(1/2-e^{-\lambda}+i\). Both approach the classical response with error \(O(e^{-\lambda})\) on narrower physical strips. This second pair has a trivial common formal expansion and piecewise coupling dependence in the affirmative family; it does not match actual SYM perturbation theory. Its implication is that the thermal product assumptions and exponential type still do not fix the necessary asymptotic pole distribution.

## Euclidean strip control

[A discrete-data theorem](../work/euclidean-strip-transfer.md) proves that convergence of exact contact-free Euclidean responses at all fixed positive Matsubara frequencies to the classical spectral data implies locally uniform convergence of \(C_\lambda''\) on the physical strip. One positive three-frequency combination bounds the weighted spectral measure. Analytic uniqueness for the Matsubara sample and weak convergence then control both zero-frequency concentration and ultraviolet escape. Static integration constants remain separate. The theorem does not establish the required exact Euclidean convergence for SYM or transfer finite-order formal coefficients by itself.

[The logarithmic-frequency criterion](../work/logarithmic-frequency-transfer.md) gives a quantitative next step. If that positive frequency window grows at most polynomially in \(h^{-1}\), its exact tail on \(|\operatorname{Im}z|\leq b<1/2\) is bounded by \(C h^{-M}R^7e^{-(1/2-b)R}\). A perturbative estimate only up to \(R=A\log(1/h)\), with sufficiently large fixed \(A\), then identifies any fixed-order descendant coefficient on the strip. This reduces the interchange problem without requiring a perturbative estimate at the string-scale frequency. The actual growing-window EFT bound is still required, and neither theorem reaches the bounce corridor.

[The exact thermal contour](../work/vertical-frequency-transfer.md) further replaces a real-spectral total-variation estimate by an analytic-response estimate away from the spectral cut. It reconstructs \(C_h''\) from the contact-free divided difference on \(\operatorname{Re}Q=\sigma\), \(0<\sigma<2\pi\), with thermal kernel \(1/\sin(Q/2)\). Positivity bounds the unexamined contour tail. A polynomially controlled remainder on the segment \(|\operatorname{Im}Q|\leq A\log(1/h)\) therefore transfers to the strip when \(A>(M+p)/(1/2-b)\). This is a more direct sufficient input for a bulk resolvent estimate; the corresponding exact SYM bound remains unproved.

[The exterior resolvent theorem](../work/exterior-resolvent-bound.md) realizes this criterion for an exact model built from the known first-order corrected Maxwell equation. Positive exterior coefficients, a rotated energy estimate, and boundary Hardy estimates give \(|H_\gamma-H_0-\gamma H_1|\leq C\gamma^2(1+|n|)^3\) for its contact-free divided difference on a whole vertical frequency strip. An order-uniform iteration proves a Gevrey-1 expansion in \(\gamma\) for \(C_\gamma''\) on the physical strip. Thus its first formal correction is an actual strip coefficient of this model. The proof uses only the smooth exterior and retains the source normalization and contact terms. The model's continuation beyond first order is a choice, so comparing exact IIB to it remains necessary.

[The massive scalar–Maxwell exchange](../work/massive-current-remainder.md) realizes this type of estimate in a specified current model. Derivatives can be placed on the fixed curvature source, leaving a current-source norm bounded by \(Cn^4\) at positive Matsubara frequencies. A source lift and the positive exterior Schrödinger resolvent extend it to a polynomial bound on an entire line \(1/2<\operatorname{Re}n<1\). The resulting remainder is \(|\mathcal R_{N,n}|\leq C_{N,\sigma}m^{-2N-2}(1+|n|)^{14}\), which supplies a controlled logarithmic-window input inside the thermal contour range \(Q=2\pi n\). This proves a concrete massive-current EFT estimate, while leaving its identification with a surviving IIB contribution and the full tower sum open.

[The mixed-current asymptotic](../work/massive-current-asymptotic.md) now closes the cancellation question within that specified model. At the first physical Matsubara frequency, exact Maxwell connection data and an Abel–Fourier contour give an eventually positive mixed spectral density \(8\pi c_1s^2e^{-2\pi s}\), with \(c_1>0\). Its coefficients genuinely grow as \(\Gamma(2N+3)\), and its optimal remainder is \((-1)^N4\pi c_1m^{1/2}e^{-2\pi m}[1+o(1)]\). Thus the current contraction preserves Gevrey-2 and the exponential scale; the unresolved cancellation is now the complete IIB source and channel sum, rather than this scalar–Maxwell contraction.

[The analytic-source theorem](../work/analytic-curvature-source.md) extends that estimate to infinitely many curvature vertices summed before expansion. The norm \(\mathcal A_\tau(J)=\|e^{\tau\sqrt P}J\|\) controls every derivative coefficient. A weighted sum of these norms and the mass-radius margin \(\inf_\ell\mu_\ell\tau_\ell>0\) then give a uniform Gevrey-2 estimate for the specified scalar tower. An exact generating-source example shows that a positive infinite tail can change the exponential scale, so fixed vertices do not determine it. The note identifies concrete arbitrary-multiplicity vertex majorants that would imply the norm; existing string-amplitude and string-field constructions have not supplied those bounds for the IIB black-brane response.

[The nonlinear radial theorem](../work/nonlinear-massive-response.md) now treats \((m^2+P)\phi+g_2\phi^2+g_3\phi^3=J\) in an explicit Banach algebra of hyperbolic-isometry derivatives. The resolvent contracts in the same analytic norm, and a residual estimate proves an all-orders Gevrey-2 bound with a mass threshold independent of truncation order. A nonzero \(g_2\) gives a nonzero model-current correction at order \(m^{-6}\). Weighted column-sum conditions extend existence and the remainder to a nonlinear scalar tower with bounded mixing. These are concrete sufficient vertex estimates; they have not been established for the IIB interactions.

[The stubbed cubic calculation](../work/stubbed-cubic-vertex-bound.md) supplies an actual string-vertex estimate in a restricted setting. Published local coordinates give explicit matter, ghost, and picture-changing kernels for the flat NSNS cubic vertex, with an exponential oscillator weight and a finite absolute column sum over all levels. Two fixed RR inputs into arbitrary NSNS output have a separate explicit bound. The [kernel script](../work/cubic-superghost-kernel.py) records the rational superghost calculation. These estimates include state degeneracy, but concern fixed flat momentum fibers; target-space derivative norms, odd-RR output, the finite RR background, and the physical source map remain additional requirements.

[The massive Schur interface](../work/massive-schur-interface.md) states how such a vertex norm would enter the current problem. Proper-volume mass coercivity survives the gapless optical horizon. Under an explicit \(V_h=hV_0\) mixing assumption and a form-range bound, eliminating the heavy sector gives a local \(h^3\) term with \(O(h^{7/2}\operatorname{poly}|n|)\) remainder. The exact block formula retains the effective source and boundary contact. A weaker stationary-action criterion needs only matching on the reference current solution and a sufficiently small residual. The known quartic creator has the required finite inverse-mass-squared sum, but the full IIB vertex scaling and gauge/background comparison have not been established.

[The digamma pole calibration](../work/digamma-pole-tower.md) supplies an exactly summed infinite linear tower. The operator \(h[\psi(1+hP)-\psi(1)]/(hP)\) is a positive sum of masses \(m_\ell^2=\ell/h\) with weights \(1/\ell\). Its expansion multiplies each single-pole coefficient by \(\zeta(N+2)\), and the sharp optimal remainder equals the lightest-pole value to relative \(1+o(1)\), for both the diagonal source and the first-Matsubara current contraction. The higher levels cannot cancel the first Borel singularity. This channel function occurs in the exact flat-string forward-transfer derivative, but its positive radial realization does not include the crossed channel or supply the thermal background-field map.

The same note extracts the exact gravity-subtracted forward scalar kernel \(-D(x)/x^2=\sum_{\ell\geq1}\ell^{-2}[(\ell-x)^{-1}+(\ell+x)^{-1}]\). Restoring \(h=\alpha'/4\), its first local term is \(2\zeta(3)h^3\). One compatible Euclidean channel realizes the Schur scaling \((V_hJ)_\ell=hJ/\ell\) and a finite \(\zeta(3)\) mass-weighted norm. The exact statement concerns the on-shell scalar dressing; removing its kinematic tensor does not determine the full off-shell current vertex or contact completion.

## Coupling growth obstruction

[A propagation theorem](../work/polynomial-growth-obstruction.md) gives a stronger conditional test. A family holomorphic on one common domain, with locally polynomial growth in \(h^{-1}\) and a complete locally uniform power expansion on the physical strip, has every asymptotic coefficient holomorphic on that domain. Richardson extrapolation and harmonic-measure bounds prove this without assuming analyticity in \(h\).

For \(h=\lambda^{-1/2}\), an affirmative current continuation with such an all-orders expansion and the singular classical leading term would therefore require superpolynomial growth on some compact subset of \(\Omega_\epsilon\). This is a compact-supremum, subsequential statement, not a claim about the value at the old bounce point. Neither the all-orders strip remainder nor a polynomial off-strip bound has been established for the actual current. The proposition explicitly permits unrestricted coupling growth, so it is not refuted by this theorem.

[The Gevrey refinement](../work/gevrey-growth-obstruction.md) makes this obstruction quantitative. If the exact strip remainder obeys \(C A^q(q!)^s h^q\), a common holomorphic domain with a singular classical limit requires \(\|F_{h_n}\|_K\geq\exp(c h_n^{-1/s})\) on some compact set along a sequence. The proof uses extrapolation at parameter ratios in \([1/2,1]\), with controlled exponential amplification. A hypothetical Gevrey-\(4/3\) string expansion would therefore require at least \(\exp(c\lambda^{3/8})\) growth. An explicit entire approximation of a third-order pole shows that this scale is sharp and that the value at the old pole can still grow only polynomially. The actual current's Gevrey estimate remains unproved.

The explicit models warn against selecting \(4/3\) from the first corrected inner equation alone. The truncated exterior Maxwell family has a proved Gevrey-1 upper remainder in \(\gamma\), whereas the massive scalar–Maxwell contraction has genuine Gevrey-2 growth in the inverse squared mass. The latter would correspond to the growth theorem's \(e^{c\lambda^{1/4}}\) scale if it governed the exact current expansion. No such order has been established for the complete IIB response.

[The exact cigar calibration](../work/cigar-coupling-growth.md) realizes the allowed behavior. In its fixed normalization, the entire finite-level transform has a complete inverse-level strip expansion but satisfies

\[
|R_k(a+i\pi)|\sim\frac{k}{\sqrt\pi}e^{ka/4}
\quad\text{for every fixed }a>0.
\]

The controlling frequency is exponentially large, \(\omega_*\sim ke^{ka/2}\). Thus every neighborhood of that model's classical bounce violates a polynomial parameter bound. This is an exact calibration of the growth theorem, not a transfer of cigar dynamics to SYM.

## Literature implication

The targeted source search has supplied no decisive exact finite-coupling input. [The evidence note](../work/finite-coupling-evidence.md) records its scope and source passages:

* The corrected order-\(\lambda^{-3/2}\) current equations and their partial resummation do not control the exact ultraviolet tail.
* The exact cigar example removes the bounce while keeping classical QNM locations. Residues and contour arcs matter as well as pole positions.
* Finite-coupling algebraic OPE tails can have individually harmless continuation through this corridor, but they prevent assuming an exponential remainder after subtracting only the vacuum term. The full relevant OPE background needs control.
* Recent scalar resurgence machinery and stress-tensor truncation instabilities concern different channels or approximations. They do not settle the selected current proposition.

This is a bounded investigation, not a claim of an exhaustive literature-status proof.

## Next research target

The unresolved quantity is the exact finite-coupling planar response at arbitrarily high frequency, or an equivalent controlled continuation of its positive-time retarded germ. The most useful next steps are:

1. Bound the positive transverse three-momentum difference uniformly in \(N\), using either the local supersymmetry Ward defect and fermionic resolvent or the scalar screening measure with its frequency/contact constraints. The protected block is known without a separate global insertion; the remaining local descendant one-point functions and the complete unequal-time remainder still need control.
2. Bound the complete continued trace branches, the thermal radial functional after channel monodromy, or a fixed distribution/analytic-functional norm of the summed inversion measures with a shared strict exponential margin. The complete-trace Cauchy formula retains moving trajectories and family cancellations, but still needs endpoint and transported-sheet control, as well as the infinite low-spin sector. Bounded spin coefficients and KMS image geometry alone do not supply these estimates.
3. Establish the fixed Euclidean positive-window bound and a logarithmic-frequency EFT remainder for the invariant nonlinear IIB thermal completion. The Schur and stationary-action criteria identify sufficient mass-weighted source and mixing estimates; the stubbed flat cubic vertex supplies part of the oscillator bound. Its derivative/RR-background and physical-source maps remain to be controlled. Horizon-reaching sources require polynomial mass weights, while fixed-radius barriers only suppress absorption. The regime \(\nu\sim\lambda^{3/8}\) still requires the full string completion. The Gevrey growth theorem remains a conditional test, not a verdict.

The classical calculation, conditional theorem, and model construction are recorded with derivations. They have not undergone a separately commissioned independent review. The actual yes-or-no research target remains open in this unit.
