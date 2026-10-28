# Research report

Date: 2026-10-28. Status: **active; the universal dressed coefficient-window entropy equality remains unresolved**. Nine analytic batches now give evaluated exponential cancellations, a complete small-target upper bound above gravity, and exact signed remainders whose final rates remain unknown. No new equality region or interior counterexample is established. The new derivations await independent review.

## Current continuation

The [ninth continuation](ninth-continuation.md) gives a complete original-index upper bound at

\[
\alpha_\star=(1,b,b,0),\qquad
b=544/3375,\qquad S_\star=\frac{8\pi\sqrt2}{75}.
\]

The [finite-singlet calculation](../work/finite-singlet-asymptotic.md) proves

\[
\limsup_N G_{N,\kappa}(\alpha_\star)\le
U_\kappa
=\frac{2403}{9800}+2b\log6+\frac{3\log^26}{4\kappa}
<\frac56,\qquad \kappa\ge4096.
\]

This bound is above \(S_\star\), so it does not decide the proposition.

The same calculation evaluates a large cancellation inside the original finite singlet array. The complete maximal-degree scalar packet has exact coefficient rate

\[
S_{\rm id}=(1+2b)\log(1+2b)-2b\log b>\frac{22}{25}.
\]

Its complete lower-degree complement has the same Gaussian exponent. Their sum is smaller by an exponential relative factor with rate gap greater than \(7/150\); at the target charge sequence, the coefficient ratio is \(-1+O(e^{-(7/150-o(1))N^2})\). This uses a proved complete index bound, not the gravitational prediction. The smaller signed residual remains unevaluated at gravity. A full cross-degree resummation is available, but taking absolute values in its remaining hook sum loses quadratic pressure.

The [complete four-charge period](../work/completed-scalar-period.md) now evaluates the earlier contour witness after all fugacity integrations. A positive gauge density supports two conjugate global saddles; a two-charge filter prevents their cancellation through all integer ranks. The resulting pre-gauge coefficient-window total variation is strictly above gravity at both small-charge targets. It does not lower-bound the index, because the remaining gauge phase is not stationary.

There is also an actual [filtered gauge cancellation](../work/filtered-gauge-debit.md): a holomorphic neighborhood contribution gains a factor \(e^{-d_MN^2+O_M(N\log N)}\), \(d_M>0\), relative to its own full filtered Cauchy modulus. That modulus has not been equated with the witness's action, and the complementary gauge contribution remains. No subgravity conclusion follows by subtracting this debit from the preceding total-variation lower bound.

The [assigned quartet current](../work/signed-joint-remainder.md) has a complete nonzero amplitude and zero quadratic rate on \(N=4K\), near the quarter root, uniformly over all transverse phases. Its original Gaussian annulus is exponentially suppressed. Every other matching face and the deformed bulk remain in the exact complementary current; this is not a full unstable-index amplitude.

The cohomological target is now one complex. The [Gauss-law theorem](../work/gauss-law-correction-entropy.md) proves

\[
C_N=\ker\mathsf D_1,\qquad
I_N=\mathcal E_N^{(1)}
+x^{-1}\operatorname{sch}H_Q
(\mathscr B_N/\mathsf D_1\mathscr B_N).
\]

Here \(\mathscr B_N\) is the full principal-slice complex and \(\mathsf D_1Y=[\Phi,Y]\). The explicit \(\mathcal E_N^{(1)}\) has zero original local and full Gaussian rate. Thus the shifted module cokernel carries the original rates exactly. Its reflected quotient and collision-supported torsion are both still unevaluated; ordinary invariants have not been moved through contraction.

A separate [local divisor transfer](../work/divisor-localized-entropy.md) retains the original complete \(E=\operatorname{Tr}(X^2Y)\) channel in a finite signed segment. At \(\alpha_\star\), the discarded local and complete Gaussian rates are below \(5/12\) for \(\kappa\ge2048\), with a gravity gap greater than \(1/20\). At \((5,3,3,0)\), its local error is below \(6.071\) and Gaussian error below \(6.072\) for \(\kappa\ge256\). Intermediate exceptional-plane terms cancel in the completed telescope. These are exact equality-test transfers, not pointwise entropy estimates of the retained channel.

The [finite Baxter inverse](../work/baxter-signed-pressure.md) and its complete residue sum now retain the finite-rank endpoint, coupled sources, and return correction. Even the actual kernel's trace norm exceeds the pressure allowance on a physical family whose signed trace has zero pressure. The remaining estimate must retain cancellations in the trace itself.

The two [unstable-family investigations](../work/unstable-canonical-amplitude.md) and [native source calculation](../work/unstable-root-pressure.md) do not yet evaluate the full signed index at

\[
x=ir_N,\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=r_Nte^{-i\pi/4}.
\]

The full higher-bath budget and canonical continuation criterion are explicit. A subquadratic bound on the remaining canonical growth would give zero slice pressure, but that bound is unproved. An ordinary one-mode saddle cannot replace the complete scalar bath.

At a different small-charge supporting point, the [complete basic Bethe residue](../work/supporting-point-index.md) has rate \(0.027007892\ldots\), and its optimized version reaches the sharp gravitational pressure allowance. This is not an original-index lower bound: competing contributions and their contour weights remain uncontrolled.

The [completed fifth-root assembly](../work/finite-density-signed-current.md) also has an exact marked normalized root value, with an exponentially thin controlled collar. That collar does not control the required growing normal jets or the restored original coefficient entropy. Physical examples with equal coarse fugacities but different signed pressures show why the omitted nonresonant data cannot be dropped.

The earlier joint Gaussian current, row/channel current, and finite singlet array remain separate controlled remainders. Their discarded contributions are below gravity, but the retained signed values are not evaluated. The complete benchmark cap at \((5,3,3,0)\) remains \(8.133312\), compared with \(\pi\sqrt{15}/2=6.083668\ldots\). No new full-index equality region, benchmark lower rate, or interior counterexample is established.

The [ninth source map](../work/ninth-source.md) records current dependencies and scope. The [eighth continuation](eighth-continuation.md) preserves the evaluated nonreal amplitudes and the earlier simultaneous restrictions.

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

* Bound the complete signed scalar-phase pressure at a transverse radius above \(e^{-\pi/2}\). The finite singlet calculation now proves substantial cross-degree cancellation, but its complete upper bound remains above gravity. The joint phase/field/gauge and row/channel currents retain separate unevaluated complements.
* Estimate the completed common current or regulated Bethe component with its global incidence and contact terms. Boundary families and isolated residues do not yet give that contribution.
* Evaluate the retained collision/flavor Euler coefficients at a new intensive density. A single Gauss-law cokernel and finite signed divisor segments now retain the original rates or equality tests. Their remaining signed values still need evaluation.

The geometric majorization theorem gives an additional test of any proposed asymptotic. A proved violation by the actual coefficient envelope would refute the universal equality; no such violation has been found.

The [original source record](../work/source.md) fixes the input authority, and the [ninth source record](../work/ninth-source.md) records the current derivations and dependencies. The goal remains active because neither an affirmative proof throughout \(\mathscr D\) nor a controlled failure at one fixed interior point has been established.
