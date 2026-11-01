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

[The exact massive Euclidean model](massive-resolvent-scale.md) gives a competing, controlled large-order mechanism. The curvature source \(f=x^2\) and the positive scalar operator \(P=-x^2\partial_x[(1-x)\partial_x]\) yield an exact Mehler–Fock spectral measure for \(\langle f,(m^2+P)^{-1}f\rangle\). Its moments grow as \(8\pi^2\Gamma(2n+6)/(2\pi)^{2n+6}\), and the signed optimal error is \(4\pi^2m^{7/2}e^{-2\pi m}\). This is Gevrey-2 in \(m^{-2}\); at the first string mass, the exponential is \(e^{-\pi\lambda^{1/4}}\). Positive-axis Borel reconstruction fixes the error, with no free transseries parameter. Actual IIB current projection and cancellations remain unknown, so neither \(4/3\) nor \(2\) is an established Gevrey order of the target correlator.

## Exact Euclidean transfer

[The discrete-data theorem](euclidean-strip-transfer.md) shows that convergence of the exact contact-free divided differences at all fixed positive Matsubara frequencies to the classical data implies locally uniform convergence of \(C_h''\) on the physical strip. One positive weighted spectral moment gives normality; a divergent Blaschke sum gives uniqueness; the measure argument handles mass at zero and infinity. Static constants remain separate, and finite-order coefficients do not follow from qualitative convergence alone.

[The logarithmic real-spectral criterion](logarithmic-frequency-transfer.md) uses the positive window to bound the exact tail by \(C h^{-M}R^7e^{-\delta R}\), \(\delta=1/2-\sup_K|\operatorname{Im}z|\). A fixed-order EFT remainder up to \(R=A\log(1/h)\) therefore suffices when \(A\delta>M+p\).

[The vertical-frequency theorem](vertical-frequency-transfer.md) is the more direct analytic-response version. It reconstructs \(C_h''\) exactly from a contour of the divided response \(H_h(Q)\) on \(0<\operatorname{Re}Q=\sigma<2\pi\), with kernel \(Q^2(Q^2-s_1)(Q^2-s_2)\cosh(Qz)/\sin(Q/2)\). Affine contacts vanish. A polynomially controlled remainder on a logarithmic segment of this line transfers to the strip; no total-variation approximation of the real spectral density is needed. The exact SYM remainder on that growing segment is still unproved.

[The massive-current model](massive-current-remainder.md) proves a concrete version of the needed estimate for a specified \(\phi W^2\) source and \(\phi F^2\) insertion. Its mixed static resolvent has remainder \(|\mathcal R_{N,n}|\leq C_{N,\sigma}m^{-2N-2}(1+|n|)^{14}\) on \(1/2<\operatorname{Re}n=\sigma<1\). At positive real Matsubara frequency, the source norm is at most \(Cn^4\). Derivatives act on the fixed curvature source, so no \(P^Ng_n\) domain assumption is needed. The complex-line proof uses a boundary source lift, a positive exterior Schrödinger resolvent, and the decaying horizon Jost solution. It covers the required contour \(Q=2\pi n\). Its actual IIB projection and the complete string-field sum remain unproved.

## Current research direction

The notes [nonstatic-current-projection.md](nonstatic-current-projection.md), [kasner-reduction.md](kasner-reduction.md), and [thermal-winding-test.md](thermal-winding-test.md) are complete and integrated into the report.

The completed follow-up results are:

* [The canonical spatial-current sum rule](current-fsum.md) avoids a scalar curvature-mass denominator, but its positive bare moment has ultraviolet divergences. [The continuum filtered identity](current-signed-moment.md) instead uses three Euclidean frequencies and a positive rational filter. Its signed limit is \(-4\epsilon/(45C_J)\) under the stated planar OPE conditions, with the [stress coefficient](current-stress-ope.md) independently protected. Restoring the finite vacuum window gives an \(O_\lambda(Q^4)\) positive low-energy bound. Uniformity in \(N\), the single-trace gap, and thermal factorization are not supplied by the original strip assumption. The finite-\(N\) near-dimension-four double trace cannot be discarded before an infinite-frequency moment.
* [The Gaussian local comparison](gaussian-local-comparison.md) proves that a common positive Källén–Lehmann mass representation allows zero-momentum strip data to bound separated local KK norms. A shifted-free-scalar counterexample fails because the actual spatial ball integral leaves \(1/(3\beta)\). [The general spatial screening decomposition](spatial-screening-tensor.md) isolates separate scalar and spin-one measures; only the latter is seen by the canonical zero-momentum spatial-current spectral part. Their cross-frequency contact and physical-time positivity constraints must be retained.
* [The transverse screening difference](transverse-screening-difference.md) gives a positive, contact-free combination at momenta \(0,Q,\sqrt2Q\) that bounds a partially integrated local transfer norm. Its ultraviolet-finite continuum vacuum first moment is \(\pi^2Q^4/12\), rather than zero; a naive subtraction of bare energy identities misses this term.

The latest interaction tests are in [current-reflection-comparison.md](current-reflection-comparison.md), [current-resolvent-obstruction.md](current-resolvent-obstruction.md), and [fermion-current-energy-obstruction.md](fermion-current-energy-obstruction.md). The positive observable has an exact reflection-norm smearing; ordinary Gaussian domination does not preserve it. An explicit Landau cut makes its physical-frequency combination signed. Color-singlet trial states have \(O(N^4)\) separated fermion-current covariance with \(O(N^2)\) energy, but are not Gibbs states or counterexamples to the stipulated strip input. A successful estimate must retain the resolvent and actual thermal weights.

[Hagedorn counting](hagedorn-thermal-norm.md) has a favorable strong-coupling exponent, retained by ideal multi-trace counting, but does not supply the thermal matrix-element norm or signed inversion-measure variation. [The canonical heavy-current vertex](current-heavy-vertex.md) supplies an exact \(2^{-\Delta}\) scalar OPE factor; combining the two specified probe vertices gives the favorable exponent \(\log[\pi/(2\sqrt2)]\). Its inverse mixing sines, actual string couplings and thermal tower completion are not controlled.

The most specific next steps are a uniform bound on the positive three-momentum observable or scalar screening sector, an exact IIB logarithmic complex-frequency remainder, or an all-order current connection estimate. Repeating the finished local monodromy and coefficient checks is unnecessary without a new discrepancy. The existing spin-sum continuation and complete-family bottlenecks remain recorded in the main report.

Keep all work within this research unit, preserve unrelated parallel changes, and commit completed natural batches. The exact yes-or-no target remains open.
