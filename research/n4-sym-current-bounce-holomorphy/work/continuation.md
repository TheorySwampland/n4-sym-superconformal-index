# Current research handoff

The scientific proposition remains undecided. The main report is [research-status.md](../output/research-status.md). This handoff records the completed global current connection, Euclidean transfer theorem, massive-resolvent calculation, sum-rule and screening analysis. No exact finite-coupling verdict has been obtained.

## Current calculation

The corrected Maxwell/five-form system has an exact first-order decoupling. With \(f=u^2-1\), its strict equations have the form

\[
LA_1=S_A+\frac{4C}{u^2f},\qquad
\left(L+\frac6{u^2f}\right)C=S_C.
\]

Therefore \(B_1=A_1+2C/3\) obeys \(LB_1=S_A+2S_C/3\). Since \(C=O(u^3)\) at the AdS boundary, this combination preserves the current source and response coefficients. Both fields have the infalling horizon condition.

The completed calculation in [current-core-perturbation.md](current-core-perturbation.md) uses this boundary-preserving combination. Its leading normal-form inner potential has coefficients \(5951/81\) at \(\varepsilon z^{-4}\) and \(396340/2187\) at \(\varepsilon z^{-6}\), where \(\varepsilon=\gamma w^4\). The first logarithmic coefficients are \(\pm65/2\). The earlier \(\pm85/4\) coefficients concern the unmixed Maxwell block and must not be promoted to boundary-current data.

The rational differential transformation with \(\mathcal D=-65/(6z)-2831/(486z^3)\) reduces the inner equation to a Bessel index \(1/3+(65/2)\varepsilon\). It fixes the canonical half-turn coefficient \(S_\varepsilon=i[1-(65\pi\sqrt3/2)\varepsilon]+O(\varepsilon^2)\).

[The exact global calculation](current-monodromy-variation.md) now removes the first-order boundary spectral matching gap as well. At the ordinary classical point \(y=1/u=0\), the perturbative monodromy residue is

\[
K(w)=\begin{pmatrix}-195w^4/4&1000w^2/3\\-125w^2&195w^4/4\end{pmatrix}.
\]

The sphere monodromy trace relation and classical hypergeometric connection data give the complete formal first-order imaginary response. Ordinary-error Bessel matching suffices because the exact trace formula already extracts the small exponential. It proves \(I_1=-65\pi^2\sqrt3\,w^6e^{-\pi w}\cos\pi w+O(w^5e^{-\pi w})\), and hence

\[
\delta^7 C_1(z_b-i\delta)\longrightarrow-\frac{975\sqrt3}{8\pi}.
\]

This is a seventh-order leading blowup, not an established meromorphic Laurent pole. Here \(C_1\) is the Fourier-integrated formal corrected-equation coefficient. Identifying it as an actual locally uniform coefficient of exact SYM on the physical strip still requires a uniform spectral remainder and interchange estimate. The full string completion remains uncontrolled. The [90-digit numerical check](current-monodromy-check.py) verifies the exact formula's high-frequency limit, classical flux identity, and low-frequency \(125\gamma\) conductivity correction.

## Quantitative growth result

[The Gevrey theorem](gevrey-growth-obstruction.md) proves that a strip remainder bounded by \(C A^q(q!)^s h^q\), together with common-domain growth \(\log^+\|F_h\|_K=o(h^{-1/s})\), forces the leading strip coefficient to extend. Therefore smoothing a singular classical coefficient requires \(\exp(c h^{-1/s})\) growth on some compact set along a sequence. The hypothetical order \(s=4/3\), for \(h=\lambda^{-1/2}\), selects \(\exp(c\lambda^{3/8})\). An explicit entire approximation of a third-order pole proves sharpness and shows that the value at the old pole can remain polynomial. The actual string Gevrey remainder has not been established.

[The exact massive Euclidean model](massive-resolvent-scale.md) gives a competing, controlled large-order mechanism. The curvature source \(f=x^2\) and the positive scalar operator \(P=-x^2\partial_x[(1-x)\partial_x]\) yield an exact Mehler–Fock spectral measure for \(\langle f,(m^2+P)^{-1}f\rangle\). Its moments grow as \(8\pi^2\Gamma(2n+6)/(2\pi)^{2n+6}\), and the signed optimal error is \(4\pi^2m^{7/2}e^{-2\pi m}\). This is Gevrey-2 in \(m^{-2}\); at the first string mass, the exponential is \(e^{-\pi\lambda^{1/4}}\). Positive-axis Borel reconstruction fixes the error, with no free transseries parameter. The complete invariant IIB thermal projection and cancellations remain unknown, so neither \(4/3\) nor \(2\) is an established Gevrey order of the target correlator.

[The supermultiplet calculation](massive-supermultiplet-coupling.md) now closes the vacuum projection part of that gap. The full unit-normalized current obeys \(\langle jjK_\infty\rangle=(\lambda_s/12)(\delta\Box-\partial\partial)|x|^{\Delta_K-4}\); an actual stress component has the nonzero polynomial \((\Delta_K-4)(\Delta_K-6)(\Delta_K-8)(\Delta_K-10)\) for \(\Delta_K>10\). Both follow from the common scalar coefficient. The remaining unknown is the invariant thermal completion. A higher-curvature \(x^4\) source with coefficient \(O(\Delta_K^{-4})\) can change or cancel the probe thermal one-point coefficient while leaving cubic vacuum data fixed. This is not an IIB counterexample; it shows why higher-point completion cannot be omitted.

## Exact Euclidean transfer

[The discrete-data theorem](euclidean-strip-transfer.md) shows that convergence of the exact contact-free divided differences at all fixed positive Matsubara frequencies to the classical data implies locally uniform convergence of \(C_h''\) on the physical strip. One positive weighted spectral moment gives normality; a divergent Blaschke sum gives uniqueness; the measure argument handles mass at zero and infinity. Static constants remain separate, and finite-order coefficients do not follow from qualitative convergence alone.

[The logarithmic real-spectral criterion](logarithmic-frequency-transfer.md) uses the positive window to bound the exact tail by \(C h^{-M}R^7e^{-\delta R}\), \(\delta=1/2-\sup_K|\operatorname{Im}z|\). A fixed-order EFT remainder up to \(R=A\log(1/h)\) therefore suffices when \(A\delta>M+p\).

[The vertical-frequency theorem](vertical-frequency-transfer.md) is the more direct analytic-response version. It reconstructs \(C_h''\) exactly from a contour of the divided response \(H_h(Q)\) on \(0<\operatorname{Re}Q=\sigma<2\pi\), with kernel \(Q^2(Q^2-s_1)(Q^2-s_2)\cosh(Qz)/\sin(Q/2)\). Affine contacts vanish. A polynomially controlled remainder on a logarithmic segment of this line transfers to the strip; no total-variation approximation of the real spectral density is needed. The exact SYM remainder on that growing segment is still unproved.

[The massive-current model](massive-current-remainder.md) proves a concrete version of the needed estimate for a specified \(\phi W^2\) source and \(\phi F^2\) insertion. Its mixed static resolvent has remainder \(|\mathcal R_{N,n}|\leq C_{N,\sigma}m^{-2N-2}(1+|n|)^{14}\) on \(1/2<\operatorname{Re}n=\sigma<1\). At positive real Matsubara frequency, the source norm is at most \(Cn^4\). Derivatives act on the fixed curvature source, so no \(P^Ng_n\) domain assumption is needed. The complex-line proof uses a boundary source lift, a positive exterior Schrödinger resolvent, and the decaying horizon Jost solution. It covers the required contour \(Q=2\pi n\). Its full invariant IIB thermal completion and the complete string-field sum remain unproved.

[The complete analytic-source criterion](analytic-curvature-source.md) now permits summing infinitely many curvature vertices first. The source norm \(\mathcal A_\tau(J)=\|e^{\tau\sqrt P}J\|\) gives \(\|P^NJ\|\leq\mathcal A_\tau\tau^{-2N}(2N)!\). For scalar masses \(m_\ell=\mu_\ell m_*\), a finite weighted sum \(\sum C_\ell\mu_\ell^{-2}\mathcal A_{\tau_\ell}(J_\ell)\) and \(\inf\mu_\ell\tau_\ell>0\) control the entire scalar-tower remainder. An exact geometric source \(x^2/(1-qx)\) changes the sharp analytic radius to \(2\arccos\sqrt q\). Positivity or fixed-multiplicity data alone do not give a common radius. The note identifies explicit vertex and bounded-recursion majorants needed from IIB, including the field/source-map qualification.

## Nonlinear radial string interaction

[The radial interaction calculation](radial-string-interaction.md) derives the exact constrained bosonic radial Hamiltonian and then corrects the adapted coordinates to genuine null Fermi coordinates. The first nonzero transverse tidal coefficient is

\[
g_{uu}|_{V=0}=\frac{F'-uF''}{12u^3}(X^2)^2
=\frac{2r_h^4}{3L^2u^6}(X^2)^2+O(X^6).
\]

The pure AdS transverse exponential makes this coefficient vanish exactly. The normalized quartic strength is \(\alpha'^3E^2r_h^4/(L^2u^6)\), reproducing \(\lambda^{-3/2}\nu^4\) at the classical matching radius. The full Green–Schwarz/RR action, current-state matrix element and normal ordering, endpoint matching, and fixed-coupling resummation remain uncomputed. The flat Penrose result is therefore a quadratic statement, not the absence of all radial string interactions.

[The finite-segment transition](radial-string-transition.md) computes the normal-ordered vertex's matrix element to the normalized level-matched four-boson state \((a_n^\dagger)^2(b_n^\dagger)^2|0\rangle/2\). Its exact first-order coefficient is

\[
\mathcal A_n^{(1)}=
\frac{i\alpha'^2Er_h^4}{n^2L^2}
\int_{u_1}^{u_2}u^{-6}e^{4in(u-u_1)/(\alpha'E)}du.
\]

For fixed endpoints of order \(r_h\), the weak rapid regime is \(\sqrt\lambda\ll\nu\ll\lambda\), with amplitude of order \(\nu/\lambda\). A cutoff-independent two-insertion estimate bounds regulated Born remainders, but does not prove a unique continuum evolution of the negative quartic truncation. Fermionic oscillator counting prevents cancellation of this four-boson coefficient at the first transverse order. At a shrinking endpoint, phases and derivative vertices invalidate the fixed-segment dominance; endpoint dressing and the map to the boundary current remain essential.

## Current research direction

The notes [nonstatic-current-projection.md](nonstatic-current-projection.md), [kasner-reduction.md](kasner-reduction.md), and [thermal-winding-test.md](thermal-winding-test.md) are complete and integrated into the report.

The completed follow-up results are:

* [The canonical spatial-current sum rule](current-fsum.md) avoids a scalar curvature-mass denominator, but its positive bare moment has ultraviolet divergences. [The continuum filtered identity](current-signed-moment.md) instead uses three Euclidean frequencies and a positive rational filter. Its signed limit is \(-4\epsilon/(45C_J)\) under the stated planar OPE conditions, with the [stress coefficient](current-stress-ope.md) independently protected. Restoring the finite vacuum window gives an \(O_\lambda(Q^4)\) positive low-energy bound. Uniformity in \(N\), the single-trace gap, and thermal factorization are not supplied by the original strip assumption. The finite-\(N\) near-dimension-four double trace cannot be discarded before an infinite-frequency moment.
* [The Gaussian local comparison](gaussian-local-comparison.md) proves that a common positive Källén–Lehmann mass representation allows zero-momentum strip data to bound separated local KK norms. A shifted-free-scalar counterexample fails because the actual spatial ball integral leaves \(1/(3\beta)\). [The general spatial screening decomposition](spatial-screening-tensor.md) isolates separate scalar and spin-one measures; only the latter is seen by the canonical zero-momentum spatial-current spectral part. Their cross-frequency contact and physical-time positivity constraints must be retained.
* [The transverse screening difference](transverse-screening-difference.md) gives a positive, contact-free combination at momenta \(0,Q,\sqrt2Q\) that bounds a partially integrated local transfer norm. Its ultraviolet-finite continuum vacuum first moment is \(\pi^2Q^4/12\), rather than zero; a naive subtraction of bare energy identities misses this term.

The latest interaction tests are in [current-reflection-comparison.md](current-reflection-comparison.md), [current-resolvent-obstruction.md](current-resolvent-obstruction.md), and [fermion-current-energy-obstruction.md](fermion-current-energy-obstruction.md). The positive observable has an exact reflection-norm smearing; ordinary Gaussian domination does not preserve it. An explicit Landau cut makes its physical-frequency combination signed. Color-singlet trial states have \(O(N^4)\) separated fermion-current covariance with \(O(N^2)\) energy, but are not Gibbs states or counterexamples to the stipulated strip input. A successful estimate must retain the resolvent and actual thermal weights.

[The actual N=4 descendant](current-susy-descendant.md) identifies a transverse current component as a supervariation of \(\chi\sim\operatorname{tr}(\phi\psi)\). Its CAR contact retains the positive scalar singlet. [The exact thermal pairing](thermal-susy-pairing.md) isolates a connected causal Ward defect \(\langle W\{\chi(t),\chi^\dagger\}\rangle\), \(W=[q,q^\dagger]\), with \(\{q,q^\dagger\}=2(H\pm P_3)\). If \([R,q]=rq\), the charge moment is \(\langle WR\rangle=r\langle h\rangle/2\); homogeneous stress insertions give zero under the stated insertion/limit hypotheses. The prior CPT claim for an individual directed finite-momentum channel was corrected: only simultaneous \((\omega,k)\) reversal holds there. The zero-momentum or momentum-even/opposite-helicity average remains imaginary and odd in time.

[The protected R-current exchange](current-protected-exchange.md) has now been evaluated, including its spatial pressure insertion. For the stated helicity and Fourier convention,

\[
G_{W,E}^{(R)}(\Omega,k)
=\frac{\epsilon(3k^2-\Omega^2-4i\Omega k)}{18(\Omega^2+k^2)^2}.
\]

The opposite helicity reverses the imaginary term. This is an unnormalized protected OPE resolvent contribution, not the full finite-frequency defect; divide by \(C_J\) for current normalization. [The spinor-stress match](spinor-current-stress.md) independently reproduces the known current stress coefficient, and the protected \(\Delta_Q(2G_W)\) begins at \(-2\epsilon Q^4/\Omega^6\). [Its lightcone distributions](protected-ward-distribution.md) describe Wilson coefficients, not isolated plasma excitations. The \(W\)-weighted functional is not generally KMS, so no compact Euclidean thermal transform is assumed. The dynamical remainder and uniform connected-resolvent bound remain open.

[A finite spacetime-smearing of the localized supercharge](local-thermal-susy-ward.md) preserves its exact local action when the support has a causal buffer. It avoids the sharp-time positive vacuum divergence, with finite cost controlled by temporal resolution and \(\int|\nabla f|^2\). Thermal localization flux and scalar-weighted composite covariances remain. No uniform continuum Gibbs bound has been obtained by these identities alone.

[Hagedorn counting](hagedorn-thermal-norm.md) has a favorable strong-coupling exponent, retained by ideal multi-trace counting, but does not supply the thermal matrix-element norm or signed inversion-measure variation. [The canonical heavy-current vertex](current-heavy-vertex.md) supplies an exact \(2^{-\Delta}\) scalar OPE factor; combining the two specified probe vertices gives the favorable exponent \(\log[\pi/(2\sqrt2)]\). Its inverse mixing sines, actual string couplings and thermal tower completion are not controlled.

[The Blaschke construction](blaschke-family-growth.md) shows that bounded moments can fail to control the actual continued beta-integrated kernel, not just its total variation: the kernel grows at rate \(\tfrac12\log(17/8)\) in the construction parameter. A diagonal twist sequence preserves local Euclidean and initial retarded convergence while its continued family terms fail to tend to zero. No physical CFT or nonresummability claim is made. A fixed negative Sobolev, finite-order distribution, or analytic functional norm suffices in place of total variation, with the same complete-family exponential margin.

The most specific next steps are a uniform bound on the connected supersymmetry Ward defect/fermionic resolvent or scalar screening sector, an invariant thermal IIB completion with a logarithmic complex-frequency remainder, or the full Green–Schwarz current connection beyond the quartic radial vertex. Repeating the finished local monodromy, vacuum component projections and coefficient checks is unnecessary without a new discrepancy. The complete-family distribution norm remains a separate quantitative target.

Keep all work within this research unit, preserve unrelated parallel changes, and commit completed natural batches. The exact yes-or-no target remains open.
