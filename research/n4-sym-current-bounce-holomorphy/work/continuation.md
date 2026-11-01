# Current research handoff

The scientific proposition remains undecided. The main report is [research-status.md](../output/research-status.md). This handoff records the completed global current-connection, sum-rule, screening, and Gevrey calculations. No exact finite-coupling verdict has been obtained.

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

## Current research direction

The notes [nonstatic-current-projection.md](nonstatic-current-projection.md), [kasner-reduction.md](kasner-reduction.md), and [thermal-winding-test.md](thermal-winding-test.md) are complete and integrated into the report.

The completed follow-up results are:

* [The canonical spatial-current sum rule](current-fsum.md) avoids a scalar curvature-mass denominator, but its positive bare moment has ultraviolet divergences. [The continuum filtered identity](current-signed-moment.md) instead uses three Euclidean frequencies and a positive rational filter. Its signed limit is \(-4\epsilon/(45C_J)\) under the stated planar OPE conditions, with the [stress coefficient](current-stress-ope.md) independently protected. Restoring the finite vacuum window gives an \(O_\lambda(Q^4)\) positive low-energy bound. Uniformity in \(N\), the single-trace gap, and thermal factorization are not supplied by the original strip assumption. The finite-\(N\) near-dimension-four double trace cannot be discarded before an infinite-frequency moment.
* [The Gaussian local comparison](gaussian-local-comparison.md) proves that a common positive Källén–Lehmann mass representation allows zero-momentum strip data to bound separated local KK norms. A shifted-free-scalar counterexample fails because the actual spatial ball integral leaves \(1/(3\beta)\). [The general spatial screening decomposition](spatial-screening-tensor.md) isolates separate scalar and spin-one measures; only the latter is seen by the canonical zero-momentum spatial-current spectral part. Their cross-frequency contact and physical-time positivity constraints must be retained.
* [The transverse screening difference](transverse-screening-difference.md) gives a positive, contact-free combination at momenta \(0,Q,\sqrt2Q\) that bounds a partially integrated local transfer norm. Its ultraviolet-finite continuum vacuum first moment is \(\pi^2Q^4/12\), rather than zero; a naive subtraction of bare energy identities misses this term.

The most specific next steps are a uniform bound on that three-momentum observable or on the scalar screening sector, an exact-theory remainder for the now-known formal current correction, or an all-order current connection estimate. Repeating the finished local monodromy and coefficient checks is unnecessary without a new discrepancy. The existing spin-sum continuation and complete-family bottlenecks remain recorded in the main report.

Keep all work within this research unit, preserve unrelated parallel changes, and commit completed natural batches. The exact yes-or-no target remains open.
