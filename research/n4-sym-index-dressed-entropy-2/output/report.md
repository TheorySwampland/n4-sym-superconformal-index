# Research report

Date: 2026-10-28. Status: **active; the universal dressed coefficient-window entropy equality remains unresolved**. Six analytic batches now give an exact collision/flavor remainder, complete scalar-pressure reductions, and signed trace and Bethe-current estimates. No new equality region or interior counterexample is established. The new derivations await independent review.

## Current continuation

The [sixth continuation](sixth-continuation.md) combines three restrictions in one actual subspace of the full signed cohomology. At the benchmark \(\alpha_*=(5,3,3,0)\), the retained subspace has:

* Support on a joint three-scalar eigenvalue point of multiplicity greater than \(\lfloor N/14\rfloor\), including arbitrary nilpotent thickness.
* Closed representatives with more than \(N^2/10\) off-block factors for every partition of Levi color dimension at most \(N^2/24\).
* Effective flavor determinant depth greater than \(\delta N^2\), for a sufficiently small fixed \(\delta>0\).

The [collision theorem](../work/macroscopic-collision-geometry.md) and [flavor projection](../work/signed-character-lower.md) control the exact common quotient. Its coefficient error is below \(6.071\), and its entire four-charge Gaussian error below \(6.082\) for \(\kappa\ge16\), both below

\[
S_*=\frac{\pi\sqrt{15}}2=6.0836680139\ldots.
\]

Thus the benchmark equality is equivalent to the corresponding assertion for this retained signed subspace. No entropy estimate for that subspace at the benchmark is known. A local rectangular-multiplicity lower bound does survive inside the corresponding supported sector at an inherited ordinary-core density; it neither moves that density nor extends the equality region.

The [full-pressure reduction](../work/giant-small-source-pressure.md) gives a second concrete advance. On the complete four-phase torus, replacing the scalar regulator \(e^{-\tau/N^2}\) by \(e^{-\tau_N/N^2}\), with \(1\ll\tau_N\ll N\), changes neither pressure limit. The complete wrapping kernel and stable contribution then have subquadratic norm. At the small-radius test points, taking \(\tau_N=\sqrt N\) and retaining fewer than \(4N^{7/4}\) wraps leaves an all-source tail with upper rate at most \(-8/3\). The retained trace still contains a same-rank defect term; the reduction does not evaluate it.

The [sharp gravitational optimization](../work/scalar-pressure-tolerance.md) determines the largest gap available to a scalar-boundary Cauchy estimate. If \(h=\alpha_2+\alpha_3+\alpha_4\) and \(0<\beta<\pi/2\), then

\[
\sup_{\alpha\in\mathscr D}
[\widehat s_{\rm dress}(\alpha)-\beta h]
=\frac{\beta}{2}(s_\beta-1)^2(s_\beta+1),
\qquad
s_\beta=\frac{\sqrt{4+3\pi^2/\beta^2}-1}{3}.
\]

For \(\beta\ge\pi/2\), the supremum is zero and unattained in the interior. In particular, complete signed pressure below \(0.027\) at \(t=1/4\), or below \(0.003056\) at \(t=2/9\), would refute the proposed equality at explicit fixed interior charges. These are conditional tests, not index bounds. The [phase-completion theorem](../work/scalar-uniformity-cover.md) specifies the uniform good-set estimate needed to use them; that estimate remains missing.

The [constructive trace](../work/constructive-scalar-pressure.md) keeps the full source in an exact boundary-commutator determinant. A physical moving-phase calculation rules out a rank-independent summable absolute cumulant majorant reaching the physical source. It does not rule out a rank-dependent subquadratic operator estimate or a signed resummation. The remaining Gaussian resolvent average is unevaluated.

The [Macdonald pressure estimate](../work/macdonald-product-pressure.md) controls a fixed phase tube: at \(t=2/9\), the full signed pressure is below \(0.0021\) whenever \(|\arg u+\arg v|_{\mathbb T}\le1/50\), with all other phases free. This portion lies below the small-charge comparison. The complete one-row trace also has subquadratic growth. The complementary transverse phases and multirow trace remain uncontrolled.

The [complex unit-root amplitude](../work/small-source-signed-saddle.md) evaluates \(D_N(e^{-z/N^2})I_N=1+z\mathcal H/N+O(N^{-2})\), uniformly on compact subsets of \(\operatorname{Re}z>0\) and over all transverse phases. This is an actual nonzero signed amplitude on a shrinking scalar-phase domain. Separately, [exact rational-root control](../work/rational-phase-pressure.md) reaches denominators \(d=o(N)\), with the rank-zero SU convention retained; the surrounding regulated arcs remain unbounded.

The [original cyclic-cap calculation](../work/cyclic-original-current.md) converts the moving-orbit simple caps with their conormal signs and zero-mode normalization. Their puncture and handle basis amplitudes have size \(\exp[O(N\log N)]\). Anchor-orbit excess currents, original winding coefficients, and the independent fourth-charge extraction still prevent a full component bound.

Earlier representations retain separate, useful controls. The [fourth continuation](fourth-continuation.md) gives one exact current with the retained phase region, an analytic gauge filter, complete source degree \(D>2N^2/5\), insertion count \(r>N^2/10\), and endpoint mass greater than \(N^2/16+2N\). Its coefficient error is below \(145/24\), and Gaussian error below \(6.065\) for \(\kappa\ge16\). No identification of this current with the cohomological remainder is assumed. The [fifth continuation](fifth-continuation.md) records the complete small-collision proof, regulated Bethe normal data, specified cyclic periods, and the limitations of Wick–Toda closure. Their original-contour and full signed-pressure gaps remain explicit.

The strongest evaluated upper bound for the complete benchmark coefficient array remains \(8.133312\); no matching benchmark window lower bound is established. The [sixth source map](../work/sixth-source.md) records current dependencies and scope. The [third continuation](third-continuation.md) preserves the shape, wrapping-edge, and gauge-sector exclusions; the [second continuation](second-continuation.md) preserves the earlier Gaussian, source, singlet, phase, and rank reductions.

## Exact coefficient target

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

Three specific directions remain available:

* Bound the complete signed scalar-phase pressure at a transverse radius above \(e^{-\pi/2}\). The sixth continuation gives sharp gravitational allowances, stronger legal scalar regulation, and a finite wrapping target; the required signed trace estimate is still missing.
* Estimate the completed common current or regulated Bethe component with its global incidence and contact terms. Boundary families and isolated residues do not yet give that contribution.
* Evaluate the retained collision/flavor Euler coefficients at a new intensive density. The surviving subspace now has simultaneous geometric support, normal-order, and flavor-depth constraints; the available positive bounds leave its even–odd cancellation unresolved.

The geometric majorization theorem gives an additional test of any proposed asymptotic. A proved violation by the actual coefficient envelope would refute the universal equality; no such violation has been found.

The [original source record](../work/source.md) fixes the input authority, and the [sixth source record](../work/sixth-source.md) records the current derivations and dependencies. The goal remains active because neither an affirmative proof throughout \(\mathscr D\) nor a controlled failure at one fixed interior point has been established.
