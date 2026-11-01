# Current research handoff

The scientific proposition remains undecided. The main report is [research-status.md](../output/research-status.md). This handoff records the completed current-connection and Gevrey batch, together with the next calculations in progress.

## Current calculation

The corrected Maxwell/five-form system has an exact first-order decoupling. With \(f=u^2-1\), its strict equations have the form

\[
LA_1=S_A+\frac{4C}{u^2f},\qquad
\left(L+\frac6{u^2f}\right)C=S_C.
\]

Therefore \(B_1=A_1+2C/3\) obeys \(LB_1=S_A+2S_C/3\). Since \(C=O(u^3)\) at the AdS boundary, this combination preserves the current source and response coefficients. Both fields have the infalling horizon condition.

The completed calculation in [current-core-perturbation.md](current-core-perturbation.md) uses this boundary-preserving combination. Its leading normal-form inner potential has coefficients \(5951/81\) at \(\varepsilon z^{-4}\) and \(396340/2187\) at \(\varepsilon z^{-6}\), where \(\varepsilon=\gamma w^4\). The first logarithmic coefficients are \(\pm65/2\). The earlier \(\pm85/4\) coefficients concern the unmixed Maxwell block and must not be promoted to boundary-current data.

The rational differential transformation with \(\mathcal D=-65/(6z)-2831/(486z^3)\) reduces the inner equation to a Bessel index \(1/3+(65/2)\varepsilon\). It fixes the canonical half-turn coefficient \(S_\varepsilon=i[1-(65\pi\sqrt3/2)\varepsilon]+O(\varepsilon^2)\). Thus the separate five-form matching obstacle and the leading inner Stokes problem have both been removed at first order. Exterior matching with errors controlled in the exponentially small sector, and the full string completion, remain open.

## Quantitative growth result

[The Gevrey theorem](gevrey-growth-obstruction.md) proves that a strip remainder bounded by \(C A^q(q!)^s h^q\), together with common-domain growth \(\log^+\|F_h\|_K=o(h^{-1/s})\), forces the leading strip coefficient to extend. Therefore smoothing a singular classical coefficient requires \(\exp(c h^{-1/s})\) growth on some compact set along a sequence. The hypothetical order \(s=4/3\), for \(h=\lambda^{-1/2}\), selects \(\exp(c\lambda^{3/8})\). An explicit entire approximation of a third-order pole proves sharpness and shows that the value at the old pole can remain polynomial. The actual string Gevrey remainder has not been established.

## Current research direction

The notes [nonstatic-current-projection.md](nonstatic-current-projection.md), [kasner-reduction.md](kasner-reduction.md), and [thermal-winding-test.md](thermal-winding-test.md) are complete and integrated into the report.

Three calculations are in progress:

* A direct first-order global monodromy or hypergeometric perturbation calculation may identify the boundary oscillatory coefficient without inferring it solely from local Stokes data.
* [The canonical spatial-current sum rule](current-fsum.md) reduces the double commutator to energy components without a scalar curvature-mass denominator. Its bare positive sum rule has ultraviolet divergences; a Gaussian frequency filter gives a finite positive measure but loses the equal-time local identity. General localization produces scalar-amplitude terms, with a useful exception for transverse plane waves. The next calculation concerns a continuum signed first moment, using the protected stress-tensor OPE and a careful census of other low-dimension singlets.
* [The Gaussian local comparison](gaussian-local-comparison.md) proves that a common positive Källén–Lehmann mass representation allows zero-momentum strip data to bound separated local KK norms. It does not give a uniform short-distance power bound. The massless atom is treated separately. A proposed shifted-free-scalar counterexample failed: the actual spatial ball integral of the thermal gradient term leaves \(1/(3\beta)\), so its zero-momentum response grows with the local norm. It must not be cited as an independence counterexample. The next calculation concerns the more general spatial \(SO(3)\) screening representation in each Matsubara sector, including scalar and vector polarizations and their contact terms.

Keep all work within this research unit, preserve unrelated parallel changes, and commit completed natural batches. The exact yes-or-no target remains open.
