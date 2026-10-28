# Research report

Date: 2026-10-28. Status: **active; the universal dressed coefficient-window entropy equality remains unresolved**. Five analytic batches now give common signed-current remainders, shape and gauge-sector exclusions, a complete small-collision entropy bound, and signed trace and Bethe-current reductions. No new equality region or interior counterexample is established. The new derivations await independent review.

## Current continuation

The [fifth continuation](fifth-continuation.md) evaluates the complete contribution visible on scalar collision blocks of size \(M_N=o(N)\). Its total dimension through quadratic physical charge is \(\exp[o(N^2)]\), so removing it preserves both original local rates and every fixed-strength Gaussian rate. The [restriction theorem](../work/torsion-collision-entropy.md) includes all normal orders, internal nilpotent directions, and gluing contributions. It uses polynomial cohomology maps rather than Euler sums of localized patches.

At the benchmark, blocks of size at most \(\lfloor N/180\rfloor\) have local error

\[
4+\frac{121}{72}\zeta(3)<6.026
\]

and Gaussian error below \(6.07\) for \(\kappa\ge4\). The remaining original entropy is therefore carried by a signed cohomology subspace supported on a scalar collision of larger multiplicity. Its signed entropy is still unevaluated.

Two Bethe calculations keep the complete physical numerator. The [regulated fifth-root current](../work/regulated-bethe-current.md) has explicit normal density and tangent equations; its rank-ten leading shape-residue sum cancels with a specified common orientation. The [cyclic normal quotient](../work/cyclic-bethe-pressure.md) has size \(\exp[O(N\log N)]\), and all six ramification boundaries are controlled. Specified cyclic periods with subquadratic winding complexity have zero added-one quadratic rate. Neither calculation identifies those orientation or winding assignments with the original contour; incidence differences, caps, and zero-mode conversion remain.

The [uniform scalar-phase test](../work/scalar-phase-uniformity.md) gives a direct sufficient condition for a counterexample: at transverse radius \(t=1/4\), a complete signed pressure below \(203/25000\) would contradict the prescribed entropy at \(\alpha=(1,33/125,33/125,0)\). A quantitative phase-completion theorem can fill exceptional scalar sets of length \(o(1/N)\). The required signed estimate on the good set is not proved. The [actual-parameter Macdonald reduction](../work/scalar-uniform-projection.md) supplies another concrete small-radius operator target, whose complete nonnormal product trace remains unbounded by the argument.

The [physical Wick equation](../work/wick-toda-pressure.md) also has a quantitative limitation: its canonical bilinear identity cancels at fixed union spectrum for every symmetric bath. Two legal orbit measures with identical first-field data have different bath pressures, and a macroscopic cross-contraction section is exponentially insufficient. These are obstructions to the stated closures, not lower bounds for the signed Haar integral.

The [fourth continuation](fourth-continuation.md) constructs one exact signed current at \(\alpha_*=(5,3,3,0)\) with the retained phase region, a bounded analytic gauge filter, and

\[
D>2N^2/5,\qquad r>N^2/10,\qquad
\mathfrak c(\nu)>N^2/16+2N.
\]

Here \(D\) is the complete pair-source degree, \(r\) the regular-source insertion count, and \(\mathfrak c(\nu)=\sum_j(\nu'_j)^2\) the endpoint mass of a scalar-string partition. The [common-current proof](../work/phase-current-filter.md) controls every overlap: its coefficient error is below \(145/24\), and its entire Gaussian error below \(6.065\) for \(\kappa\ge16\), both below \(S_*=\pi\sqrt{15}/2=6.083668\ldots\). The remaining signed current is unevaluated.

The [restored contact estimate](../work/signed-contact-assembly.md) includes every partition containing a string of length at least \(3N/4\), with arbitrary spectators. A separate [shape/scalar remainder](../work/phase-shape-assembly.md) raises the globally removable complete degree to \(31N^2/40\), while retaining the small-\(M_\lambda\) and specified fifth-root-box cuts, where \(M_\lambda=|\lambda|!/\prod_i\lambda_i!\). Its coefficient error is below \(6.073442\). It is not identified with the analytic-filter current: the latter has no hard matching mask or individual permutation-dimension selection.

Two further exact targets now retain the full original observable:

* In the [cohomological reduction](../work/signed-cohomology-complex.md), the Cartan image has at most \(\exp[O_K(N^{5/3})]\) total dimension through grade \(KN^2\). Both original local rates therefore equal the signed Euler rates of the restriction kernel, with the same full-Gaussian transfer. The cited discriminant theorem identifies this kernel as collision torsion; no quantum survival of individual classical classes is assumed.
* The [scalar-localized Gram assembly](../work/scalar-green-pressure.md) sums the complete Green trace before scalar extraction. A scalar prefix \(a_1\le A\) uses only scalar Schur degrees at most \(A\), with controlled Gaussian tails. The physical source and complete character sums keep their signs.

On the balanced fifth-root box, the [full-bath theorem](../work/integrable-signed-trace.md) removes weighted bath degree \(B=\sum_{m\ge2}(m-1)k_m>4N^2\) with coefficient cap \(6.0030344111\ldots\), retaining the first mode and SU factor. It applies after the earlier intermediate-trace gauge restriction. Its radius differs from the common-current radius, so no further intersection is inferred.

The new [Bethe spectrum](../work/bethe-spectrum.md) and [cyclic lift](../work/residue-noncancellation.md) contain extensive continuous components. Their normal data and complete numerators are explicit, but global physical contour weights and four-charge extraction remain missing. The averaged physical bath also requires a Wick cross-contraction equation rather than the ordinary scalar Toda equation.

The strongest evaluated upper bound for the complete benchmark coefficient array remains \(8.133312\); no matching benchmark window lower bound is established. The [fifth source map](../work/fifth-source.md) and [fourth source map](../work/fourth-source.md) record the exact scope and dependencies. The [third continuation](third-continuation.md) preserves the complete shape, wrapping-edge, and gauge-sector bounds and the quantitative obstructions to several positive-estimator and contour methods. The [second continuation](second-continuation.md) records the earlier Gaussian, source, singlet, phase, and rank reductions.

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

Three specific directions remain available:

* Bound the complete signed scalar-phase pressure at a transverse radius above \(e^{-\pi/2}\). The fifth continuation gives fixed interior counterexample targets and the precise uniformity needed to use them.
* Estimate the completed common current or regulated Bethe component with its global incidence and contact terms. Boundary families and isolated residues do not yet give that contribution.
* Evaluate a finite-density signed amplitude in the scalar-localized Gram, singlet, or macroscopic collision-torsion representation. The complete small-collision contribution has now been removed; the available positive kernels and transport identities leave the surviving cancellation unresolved.

The geometric majorization theorem gives an additional test of any proposed asymptotic. A proved violation by the actual coefficient envelope would refute the universal equality; no such violation has been found.

The [source record](../work/source.md) fixes input authority, dependencies, and the scope of this batch. The goal remains active because neither an affirmative proof throughout \(\mathscr D\) nor a controlled failure at one fixed interior point has been established.
