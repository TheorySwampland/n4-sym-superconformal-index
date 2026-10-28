# Research report

Date: 2026-10-28. Status: **active; the universal dressed coefficient-window entropy equality remains unresolved**. Two analytic batches now give exact phase exclusions at the dressed benchmark, signed source and singlet reductions, complete trace bounds, and necessary macroscopic cancellation. No new equality region or interior counterexample is established. The new derivations await independent review.

## Current continuation

The [second continuation](second-continuation.md) reduces the original benchmark \(\alpha_*=(5,3,3,0)\) to the explicit remaining phase region

\[
\mathcal E_1>3/2,\qquad
\operatorname{dist}(\theta,2\pi\mathbb Z)>1/6,\qquad
\operatorname{dist}(\theta,\pi+2\pi\mathbb Z)>1/100.
\]

Here \(\mathcal E_1=\operatorname{Re}(f_1-1)\) on the boundary scalar circle with transverse radius \(1/2\). The [phase-cover proof](../work/phase-cover.md) gives the exact mixed-radius coefficient decomposition and a discarded upper rate strictly below \(\pi\sqrt{15}/2\). Both original rates equal the proposed entropy if and only if both rates of the remaining signed array do. The remainder is nonempty and its rate is unevaluated.

The same batch provides several tools for that remaining problem:

* [A legal charge-response contour](../work/contour-flow.md) gives an upper functional with an explicit penalty for mismatch with the extracted transverse charges. An [exact surviving witness](../work/charge-residual-witness.md) has zero charge mismatch at transverse radius \(1/2\), so that functional still exceeds gravity there by more than \(109/5600\). Its gauge imaginary force is nonzero; other radii and combined deformations remain open.
* [A retained regular-source jet](../work/signed-remainder.md) has arbitrarily negative exponential error in the original windows and full four-charge Gaussian norm. Its normalized insertion family has a [fixed antipodal-arc bound](../work/inserted-head.md) uniform over every transverse phase.
* [Gauge heat compression](../work/singlet-compression.md) approximates the actual singlet norm with exponentially small leakage. The [remaining heat assembly](../work/heat-singlet-asymptotic.md) reduces to finitely many fixed Wilson-character degrees at each positive heat strength; its singlet branch still needs a lower estimate.
* [Exact wrapping resummation](../work/giant-graviton-assembly.md) retains only \(O(N)\) projected terms on a quadratic scalar prefix. [Rank transport](../work/rank-structure.md) proves actual exponential cancellation between macroscopic rank layers, using the pinned coefficient bounds.

A [macroscopic flavor-singlet lower bound](../work/flavor-asymptotic.md) is also obtained inside the previously proved ordinary-core region. It uses the inherited full-contour theorem and does not enlarge that region. Complex trace, cubic and fifth-root, flavor, cohomological, and noncancellation results are summarized with their scope in the continuation report and its [source map](../work/continuation-source.md).

The strongest evaluated complete benchmark coefficient upper bound remains \(8.133312\); there is still no matching benchmark lower bound. The present phase exclusions concern actual pieces of the original coefficient integral, while the unevaluated upper functionals and positive auxiliary norms remain distinct from a solution.

## Main result

The exact original local rates satisfy

\[
s_-(\alpha)=\lim_{\kappa\to\infty}\liminf_{N\to\infty}G_{N,\kappa}(\alpha),
\qquad
s_+(\alpha)=\lim_{\kappa\to\infty}\limsup_{N\to\infty}G_{N,\kappa}(\alpha),
\]
\[
G_{N,\kappa}(\alpha)
=\frac1{2N^2}\log\!\left(
1+\sum_{a\in\mathbb Z^4}|c_N(a)|^2
e^{-2\kappa|a-N^2\alpha|_2^2/N^2}\right).
\]

All four charges are localized, the rank limit is taken first, and no concavity or transverse derivative is assumed. An exact heat-kernel convolution evaluates this norm using the original index only on a legal fugacity torus. The finite-strength upper pressure is the quadratic sup-convolution of \(s_+\); at finite strength it should not be equated with the unsmoothed entropy.

The [full proof](../work/four-charge-localization.md) controls the entire charge tail by an explicit coefficient bound. It also transfers the pinned cache's negligible-error estimates to this norm: low Newton rank, the complete unit scalar principal part, and subextensive regular-source insertion count can still be removed. This transfer uses the imported estimates at their recorded evidence status; the local recovery theorem itself is independent of them.

This is an equivalent target for the original proposition. Its lower pressure has not yet been evaluated at the gravitational entropy.

## Removal of a scalar phase arc

Mark each occurrence of the complete regular source \(g_m=(1-x^m)h_m\) once, without an Adams substitution of the marker. Retain source order \(r\ge\lceil\varepsilon N^2\rceil\). On the physical torus

\[
|x|=e^{-\tau/N^2},\qquad |u|=|v|=|p|=t<1,\qquad q=xuv/p,
\]

the scalar arc \(|\arg x|\le\delta\) obeys

\[
\limsup_N N^{-2}\log
\sup_{\text{arc and transverse phases}}
|I_N^{\ge\lceil\varepsilon N^2\rceil}|
\le \varepsilon\log\frac{eC(t)\delta}{\varepsilon},
\qquad C(t)\le\frac{6t}{(1-t)^3}.
\]

Choosing a fixed nonzero arc after fixing \(\varepsilon\) makes its entire original quadratic-charge prefix exponentially negligible, including the Cauchy weight. The exterior integral then recovers both original local rates as \(\varepsilon\downarrow0\). The same conclusion holds for the fully localized Gaussian norm at each fixed strength.

The [source trace proof](../work/extensive-trace.md) retains all regular modes and the full SU factor. The removed arc depends on the source fraction; no fixed arc is discarded uniformly as that fraction vanishes. This controls an actual portion of the signed coefficient integral, beyond the earlier subtraction of a pole's principal part.

The same note gives a positive Hall–Littlewood rank operator and an exact occupation representation of the complete source trace. At positive real scalar parameter it is a contraction. The argument also reaches the negative real interval:

\[
0\le C_N(-r)\le(1+r)I<2I,\qquad 0<r<1,
\]

uniformly in rank. Consecutive even/odd factors in its exact eigenvalues prove this bound.

At the antipodal regulator \(x=-e^{-\tau/N^2}\), an explicit open domain of three independent complex transverse variables then has raw signed upper pressure at most zero. The complete source terms of order at least \(\varepsilon N^2\) have upper rate at most \(-\varepsilon\log w_0<0\), including arbitrary selections of macroscopic rank layers. The domain is centered on a Schur specialization but includes independent perturbations away from it. This first-batch estimate fixes the scalar phase. The second batch adds fixed-arc bounds and [uniform nonzero antipodal limits](../work/cohomological-assembly.md) for the complete normalized index on a larger stated transverse domain, establishing raw pressure zero there through both rank parities.

## Geometric restriction

Every entropy-maximizing core for the prescribed gravitational functional has

\[
q_1,q_2,q_3>0,\qquad j_1,j_2\ge A/(q_1+q_2+q_3+1/2)>0.
\]

At a maximizer, dressing can occupy one angular component or at most two electric components; electric and angular dressing cannot coexist. Two positively dressed electric directions have equal core charges.

More substantially, at fixed \(\alpha_4\), equalizing any two electric index charges while keeping their sum fixed cannot decrease \(\widehat s_{\mathrm{dress}}\). Thus the comparison is Schur concave in the three electric charges, including phase interfaces. At fixed electric sum and spin difference, its unique maximum occurs at equal electric charges.

The [geometric proof](../work/geometry-structure.md) uses the exact local projection of the sheet, feasible variations at every global maximizer, and one-sided derivatives of the continuous envelope. It does not assume a unique maximizing core or a smooth phase assignment. The index has not been shown to satisfy the corresponding majorization inequality.

## Replica obstruction

The exact squared-coefficient norm is a positive gauge kernel's **singlet matrix element**. The integral obtained by setting the two gauge replicas equal is its **trace**, which also sums every nontrivial gauge representation.

These quantities have an exponential separation on the original pure-scalar slice. For every fixed \(1/2<r<1\), the singlet norm stays bounded uniformly in rank, whereas the diagonal replica trace satisfies

\[
\liminf_N N^{-2}\log Q_N^{\mathrm{sc}}(r)
\ge(2r-1)/4>0.
\]

The [complete derivation](../work/localized-norm.md) uses exact scalar integration and a positive one-mode trial density with Jensen's inequality. It retains the SU subtraction and all integer ranks. This rules out a general lower-bound argument that replaces singlet projection by the diagonal replica trace at subquadratic cost. The scalar slice is outside the claimed interior domain, so this is not a counterexample to the entropy proposition.

## Logarithmic mode restriction

At the scalar radius \(e^{-\tau/N^2}\), with strict transverse radii bounded by \(t<1\), every Haar-shifted mode with positive real energy has

\[
m<M_N,\qquad
M_N=\frac{\log N}{|\log t|}+O_{t,\tau}(1).
\]

All higher modes have an explicit strictly negative real-energy bound. An unstable high mode must also lie in an exponentially narrow scalar-phase neighborhood of an \(m\)-th root of unity. The regular source after \(M_N\) changes the normalized action and every fixed-order directional derivative by \(o(1)\) on a strict complex contour tube, while the whole scalar source is retained.

The [mode proof](../work/signed-phase.md) also records the limitation: uniform multiplicative closeness of integrands can change a signed exponential rate. The tail estimate therefore does not establish a signed finite-mode reduction or a coefficient entropy bound.

## Relation to the inherited benchmark

At \(\alpha_*=(5,3,3,0)\), the fixed comparison is

\[
\widehat s_{\mathrm{dress}}(\alpha_*)=\pi\sqrt{15}/2
=6.0836680139\ldots.
\]

The old unit records a complete original coefficient upper rate below \(8.133312\), together with ordinary-core and high-density scalar-dressed equality regions. Those results are inherited, not re-established in this batch. The pinned cache proves that even the optimized original-integrand modulus estimator remains above \(6.15327079\) at this benchmark. That is a lower bound on an upper estimator, not a lower bound on the index.

No result in this batch improves the numerical coefficient upper bound, supplies a benchmark lower bound, or extends the established equality region. The new tools keep the signed operation explicit rather than identifying an auxiliary positive quantity with the desired rate.

## Continuation

The most direct remaining target is the fully localized norm of the complete extensive-source trace on nonreal scalar phases, after the controlled unit arc is removed. It must retain the singlet projection, every macroscopic rank contribution, and the original four-charge extraction. A contributing saddle with a large action, a large occupation term, or a positive replica trace alone does not suffice.

Two specific directions remain available:

* Control the remaining phase region using gauge-force information, a different transverse radius, or a signed trace estimate. The exact zero-charge-response witness excludes relying on the transverse charge penalty alone at radius \(1/2\).
* Evaluate the completed low-mode insertion or singlet assembly with its proved signed remainder, retaining the necessary macroscopic rank and wrapping cancellations.

The geometric majorization theorem gives an additional test of any proposed asymptotic. A proved violation by the actual coefficient envelope would refute the universal equality; no such violation has been found.

The [source record](../work/source.md) fixes input authority, dependencies, and the scope of this batch. The goal remains active because neither an affirmative proof throughout \(\mathscr D\) nor a controlled failure at one fixed interior point has been established.
