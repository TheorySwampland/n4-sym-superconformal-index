# Research report

Date: 2026-10-28. Status: **active; the universal dressed coefficient-window entropy equality remains unresolved**. Three analytic batches now give complete shape and gauge-sector exclusions at the dressed benchmark, signed source and singlet reductions, complete trace bounds, and necessary macroscopic cancellation. No new equality region or interior counterexample is established. The new derivations await independent review.

## Current continuation

The [third continuation](third-continuation.md) gives a new complete-source reduction at \(\alpha_*=(5,3,3,0)\). For a Hall–Littlewood shape \(\lambda\), set \(D=|\lambda|\) and \(M_\lambda=D!/\prod_i\lambda_i!\). The [shape theorem](../work/fifth-root-nonresonant.md) removes

\[
D\le73N^2/100,\qquad\text{or}\qquad M_\lambda\le e^{3N^2},
\]

and additionally removes \(D\le7N^2/5\) inside its specified fixed fifth-root phase box. The complete coefficient error is below \(6.06\), and its full Gaussian error is below \(6.0787\) for \(\kappa\ge2\), both below the comparison \(\pi\sqrt{15}/2=6.083668\ldots\). The overlap is controlled for this combined construction. Its remaining signed array has not been evaluated.

Several further reductions concern actual parts of the original coefficient problem:

* The [projected-wrapping edge](../work/projected-wrapping-pressure.md) has local rate \(O_\alpha(\sqrt\eta)\). Removing it recovers both original rates as \(\eta\downarrow0\), with a complete Gaussian estimate as well.
* The [phase and matching analysis](../work/retained-phase-pressure.md) extends the earlier phase cover by excluding eigenvalue configurations close to scalar-translation invariance and by requiring \(\mathcal E_1|z_1|^2>3/2\) in its remainder.
* In a separate fixed four-phase neighborhood of the formal fifth-root point, the [first-trace theorem](../work/unstable-mode-trace.md) excludes both \(|\operatorname{Tr}U|/N\le2/3\) and \(|\operatorname{Tr}U|/N\ge49/50\), with coefficient cap \(6.0830344111\ldots\). Its intermediate gauge sector remains.

These constructions are not automatically one common remainder. In particular, the global shape bound does not control its array on an arbitrary restricted phase contour. The new shape theorem justifies its own phase-box overlap; the old [phase-cover remainder](../work/phase-cover.md) and the wrapping-edge remainder retain their separate transfers.

The batch also resolves several candidate estimates. [Complete scalar/Haar action bounds](../work/contact-action.md) remove the previous uncontrolled singular cost, but microscopic orbit configurations still freeze the specified repaired graph and leave its total variation above gravity. The published [quadratic charge-response estimator](../work/radius-response.md) remains above \(6.10327079\) over every radius and allowed step on the full phase torus; exact path-integrated flow and estimates restricted to the retained region are not excluded. Small root-equivariant product graphs have a separate surviving local-minimum witness.

On the lower-bound side, the [actual localized singlet norm](../work/singlet-pressure.md) has a positive bound at weak localization from remote established charges, but that bound becomes zero before the required strong-localization limit. Complete character transport, determinant towers, isolated large blocks, and zero-free continuation have quantified limitations recorded in the third report. The earlier [macroscopic flavor-singlet lower bound](../work/flavor-asymptotic.md) stays inside the inherited ordinary-core region.

The strongest evaluated upper bound for the complete benchmark coefficient array remains \(8.133312\); no matching benchmark lower bound is established. The [third source map](../work/third-source.md) records the new proof dependencies, scope, and finite arithmetic certificates. The [second continuation](second-continuation.md) and [its source record](../work/continuation-source.md) retain the preceding exact Gaussian, source, singlet, phase, and rank reductions.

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

None of these batches improves the evaluated upper bound for the complete benchmark coefficient array, supplies a benchmark window lower bound, or extends the established equality region. The new bounds concern precisely specified contributions or equivalent remainders.

## Continuation

The most direct remaining target is a complete signed remainder in one of the controlled phase, shape, wrapping, or singlet representations. It must retain the original four-charge extraction and the cancellations still present in that representation.

Two specific directions remain available:

* Obtain a signed estimate that handles microscopic scalar contacts and the intermediate gauge sector. The available one-step charge penalties, specified repaired graph, and small equivariant product graphs have explicit obstructions; complete residue assembly or another contour mechanism remains open.
* Establish a lower amplitude at finite intensive charge in the completed low-mode, shape, or singlet assembly. The remote-charge Gaussian anchor and the presently controlled flavor transport do not reach that lower rate.

The geometric majorization theorem gives an additional test of any proposed asymptotic. A proved violation by the actual coefficient envelope would refute the universal equality; no such violation has been found.

The [source record](../work/source.md) fixes input authority, dependencies, and the scope of this batch. The goal remains active because neither an affirmative proof throughout \(\mathscr D\) nor a controlled failure at one fixed interior point has been established.
