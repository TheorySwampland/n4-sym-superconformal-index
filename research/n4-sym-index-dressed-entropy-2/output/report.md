# Research report

Date: 2026-10-28. Status: **active; the universal dressed coefficient-window entropy equality remains unresolved**. Seven analytic batches now isolate complete Gaussian/phase and multirow remainders, evaluate signed phase amplitudes, and constrain macroscopic collision cohomology. No new equality region or interior counterexample is established. The new derivations await independent review.

## Current continuation

The [seventh continuation](seventh-continuation.md) gives a more precise direct test at

\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
\widehat s_{\rm dress}(\alpha_\star)=\frac{8\pi\sqrt2}{75}.
\]

For a new coefficient upper bound, any scalar radius \(r_N\to1\) is legal. The seventh batch uses \(r_N=e^{-1/\log(N+e)}\) and transverse radius \(t=1/4\). Its scalar Cauchy cost vanishes, without requiring equality with the pressure on the old torus. The [sharp gravitational allowance](../work/scalar-pressure-tolerance.md) exceeds \(0.027\) after the transverse Cauchy cost. A complete signed upper pressure below this value would be a counterexample; no such bound has been established.

The [common Gaussian/phase remainder](../work/gaussian-phase-remainder.md) retains only fields

\[
N/200<W_0<10N,\qquad
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\]

outside three controlled phase regions: the flavor tube \(|\arg u+\arg v|_{\mathbb T}\le1/25\), the unit-root arc \(|\arg x|\le1/200\), and the antipodal arc \(|\arg x-\pi|_{\mathbb T}\le9/[1600\log(N+e)]\). Here \(f_m=x^m+(1-x^m)h_m\) is the complete physical source. Every overlap is accounted for in one exact signed integral.

Its discarded raw pressure is at most \(12/625\). After original four-charge extraction, the error lies below gravity by more than \(39/5000\); the entire Gaussian error has gap greater than \(621/320000\) for \(\kappa\ge256\). The equality test at \(\alpha_\star\) is therefore unchanged when restricted to this remainder. Its signed macroscopic-field contribution is still unevaluated.

A separate [multirow remainder](../work/multirow-signed-pressure.md) sums all source orders and symmetric degrees before discarding rows \(\ell(\lambda)\le N/14\). Their complete pressure is at most \(5/196\). Together with the flavor tube and the antipodal arc, this gives one retained high-row current with coefficient gap greater than \(73/49000\), including full Gaussian transfer for \(\kappa\ge1024\). No intersection of the row cutoff with the Gaussian-field cutoff has been proved or assumed.

The [complete antipodal amplitude](../work/quarter-root-signed-amplitude.md) is an evaluated signed result rather than a selected-saddle estimate. If \(x=-e^{-\delta_N+i\eta}\), \(\delta_N\to0\), \(N\delta_N^2\to\infty\), and \(|\eta|\le9\delta_N/1600\), then

\[
D_N(x)I_N
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}[1+o(1)]
\]

uniformly over every transverse phase at \(t\le1/4\). It retains all modes and rare Gaussian fields, and gives eventual nonvanishing and zero arc pressure. On the entire scalar circle, the [central Gaussian contribution](../work/gaussian-boundary-pressure.md) has the same nonzero stable amplitude. Outside the controlled arcs, its macroscopic-field complement can still dominate or cancel it.

The [rational-cycle source theorem](../work/rational-jet-pressure.md) controls a complete intermediate Gaussian expression uniformly over the scalar circle using cycle length \(O((\log N)^{1/3})\). The missing step is comparison with the original single canonical coefficient. The [physical comparison tests](../work/canonical-cycle-comparison.md) disprove two stronger pointwise envelopes on actual macroscopic fields. A larger Gaussian budget works at the antipodal scalar, but its generic complex-phase version remains open. These failures do not give a lower bound for the Gaussian-averaged index.

The cohomological route also becomes more restrictive. The [nilpotent theorem](../work/nilpotent-collision-pressure.md) removes the complete restriction image on slices of centralizer dimension \(o(N^2/\log N)\), with zero local and full Gaussian rate, retaining every normal order and the original charges. A separate fixed-fraction fibre image has a subgravity benchmark bound. Their exact intersection with the previous collision/normal/flavor remainder preserves the benchmark error caps \(6.071\) locally and \(6.082\) for \(\kappa\ge16\). A local slice Euler series is not identified with the original restriction-image character.

The [parity theorem](../work/collision-parity-pressure.md) proves that exponentially many even and odd classes survive at the same exact charge and rectangular flavor label in the retained collision subspace. Both populations survive the zero-rate, flavor-invariant nilpotent-slice intersection. This establishes exponential absolute cancellation, not a gap between unsigned and signed entropy exponents. Translation-generated subspaces at new angular-dressed densities still have uncontrolled complements.

Other routes give precise limitations and further signed amplitudes. The [full angular-fibre calculation](../work/small-charge-contour.md) rules out angular-only contour changes followed by gauge modulus at both small-charge targets. The [modular calculation](../work/modular-signed-pressure.md) evaluates complete deformed gauge cycles and their signed contact sum near the positive scalar root; the retained modular residual can have quadratic rate despite small dual nomes. The [unequal-flavor character theorem](../work/unequal-flavor-signed-asymptotic.md) evaluates long-row signed multiplicities within the inherited ordinary and high-density dressed region, without extending the original-index equality region.

The strongest evaluated upper bound for the complete benchmark array at \((5,3,3,0)\) remains \(8.133312\), compared with \(\pi\sqrt{15}/2=6.083668\ldots\). No new benchmark lower rate or interior counterexample is established. The [seventh source map](../work/seventh-source.md) records current dependencies and exact scope. The [sixth continuation](sixth-continuation.md) preserves the earlier collision/flavor, regulator, phase, and Bethe-cap results; the preceding continuation records retain the other exact currents and exclusions.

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

* Bound the complete signed scalar-phase pressure at a transverse radius above \(e^{-\pi/2}\). The seventh continuation reduces this to explicit signed macroscopic-field or high-row phase complements; the generic complex canonical comparison is still missing.
* Estimate the completed common current or regulated Bethe component with its global incidence and contact terms. Boundary families and isolated residues do not yet give that contribution.
* Evaluate the retained collision/flavor Euler coefficients at a new intensive density. The surviving subspace has collision, normal-order, flavor-depth, and nilpotent restriction constraints. Its demonstrated even–odd overlap prevents a general parity-purity shortcut.

The geometric majorization theorem gives an additional test of any proposed asymptotic. A proved violation by the actual coefficient envelope would refute the universal equality; no such violation has been found.

The [original source record](../work/source.md) fixes the input authority, and the [seventh source record](../work/seventh-source.md) records the current derivations and dependencies. The goal remains active because neither an affirmative proof throughout \(\mathscr D\) nor a controlled failure at one fixed interior point has been established.
