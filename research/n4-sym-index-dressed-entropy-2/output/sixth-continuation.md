# Sixth continuation

Date: 2026-10-28. **The universal entropy equality and the complete benchmark rates at gravity remain unresolved.** The sixth batch strengthens an actual signed cohomology remainder, excludes a full-index phase tube at a small-charge target, and evaluates a signed amplitude near the unit scalar point. The new derivations await independent review.

## Joint collision and normal-order exclusion

The [macroscopic collision theorem](../work/macroscopic-collision-geometry.md) now gives one actual subspace of the complete signed cohomology that carries every benchmark rate above \(6.071\). With \(n=N^2\), it is

\[
\mathcal J_N=K_{N,>\lfloor N/14\rfloor}
\cap\operatorname{im}[H^\bullet(F_N)\longrightarrow H_N].
\]

The first factor is supported on a **joint three-scalar eigenvalue point** of multiplicity greater than \(\lfloor N/14\rfloor\). The second supplies closed representatives with more than \(n/10\) off-block factors for every partition whose Levi color dimension is at most \(n/24\). This is an existence statement about such representatives, not a claim that every equivalent representative has that complexity.

The exact quotient injection controls the intersection. At \(\alpha_*=(5,3,3,0)\), the discarded signed array has local upper rate below \(6.071\) and complete four-charge Gaussian rate below \(6.082\) for \(\kappa\ge16\). More precisely, the small-block image has caps

\[
\frac{27319}{4500},\qquad
\frac{27319}{4500}+\frac{21}{121\kappa},
\]

and the normal-order quotient has caps

\[
\frac{10851613}{1800000}<6.029,\qquad
\frac{10851613}{1800000}+\frac{21}{121\kappa}<6.073
\quad(\kappa\ge4).
\]

Thus the benchmark equality is equivalent to the corresponding equality for the signed coefficients of \(\mathcal J_N\). The proof keeps every integer rank, the added one, the original four charges, and the prescribed order of limits. It evaluates no lower rate for the retained subspace.

The improvement over the previous \(N/180\) cutoff comes from a sharp one-color alphabet estimate and the retained exterior-generator contribution. The [joint support theorem](../work/collision-rank-stratification.md) uses a finite set of \(N(N-1)+1\) scalar directions to identify an actual support condition on joint points, with arbitrary nilpotent thickness retained. It does not identify a color graph with an eigenvalue partition. No quantum survival of individual classical classes is assumed.

The [derived-critical description](../work/collision-dt-identification.md) identifies the full coherent double-jet complex and its gauge ghosts, but does not turn it into an ordinary vanishing-cycle or framed DT count. Explicit coefficient and character tests show that omitting derivatives or stabilizer directions changes the observable. The scalar base itself has subquadratic growth; the unresolved data are the multiplicity, normal thickness, and parity of its module generators.

## Flavor depth in the same remainder

The [complete character projection](../work/signed-character-lower.md) adds a compatible restriction. For a flavor partition \(\lambda\) and spin difference \(v\), define

\[
d_{\rm fl}(\lambda,v)=\min(\lambda_3,\lambda_3+v).
\]

The full flavor sector with \(d_{\rm fl}=o(N^2)\) has zero local and complete-Gaussian rate. The proof combines the exact six-term Weyl difference, polynomial representation dimension, and the pinned full-index facet-strip estimate. Individual weights of those representations can lie in interior charge windows, so this removes more than a boundary coefficient strip.

The collision/normal subspace is flavor equivariant. Its projection to \(d_{\rm fl}>\delta N^2\), for a sufficiently small fixed \(\delta>0\), therefore keeps the same discarded-error caps: \(<6.071\) locally and \(<6.082\) for \(\kappa\ge16\). The overlap is proved by an exact quotient sequence; no numerical value of \(\delta\) is claimed.

The [exterior filtration](../work/signed-parity-filter.md) and [BMN completion](../work/signed-bmn-character.md) leave the signed lower problem explicit. One selected undifferentiated pair-fermion has only exterior homology channels \(0,\ldots,N-1\), while a surviving flavor representation of macroscopic depth has a macroscopic interval of admissible derivative sectors. Their full alternating sum is required. The opposite-parity examples in the companion are Cartan visible, and do not prove mixed parity in the retained collision kernel.

There is an actual supported-sector lower theorem at a previously established equal-electric ordinary-core center. Choosing fixed positive collision and normal cutoffs with quotient dimension rate at most \(S_0/4\), the inherited two-neighbor rectangular estimate survives:

\[
\max_{q=0,1}|m_{\mathcal J_N}((k_N+q)^3,0)|
\ge\frac{c_0}{2}N^{-9}e^{(N^2-1)S_0}.
\]

The matching local rate is \(S_0\), also after a compatible high-depth projection. This identifies an entropy-carrying signed family in the supported sector at the same known charge. It uses center-dependent cutoffs and the inherited complete contour theorem; it does not extend the equality region or give a dressed benchmark lower bound.

## Regulator transfer and finite wrapping head

The [complete wrapping theorem](../work/giant-small-source-pressure.md) gives a useful freedom in the raw signed pressure. Replacing a fixed scalar regulator \(e^{-\tau/N^2}\) by

\[
\rho_N=e^{-\tau_N/N^2},\qquad
\tau_N\longrightarrow\infty,\qquad \tau_N=o(N),
\]

preserves both the lower and upper complete all-phase pressure. This follows from the full normalized index's exterior analytic disk, with normalized error bounded by

\[
A_N\frac{\tau_N-\tau}{cN+\tau_N}
+O_\tau(\log N/N),
\qquad c=\tfrac14\log(1/t).
\]

The scalar Cauchy weight remains subquadratic at every fixed intensive charge. The theorem concerns the full phase supremum, not pointwise invariance at a chosen phase.

At this stronger regulator, the entire wrapping transport and complete stable-source corrections have subquadratic variation. A finite wrapping sum suffices: for an explicit \(L_t\), the full-source tail beyond \(K_N=\lceil L_tN^2/\sqrt{\tau_N}\rceil\) has norm at most \(e^{-2N^2+o(N^2)}\). At both small-radius tests, one may take \(\tau_N=\sqrt N\), \(K_N=\lceil4N^{7/4}\rceil\), with tail rate at most \(-8/3\). The retained finite sum has both original pressure limits, but its signed value has not been estimated.

The [fixed-regulator calculation](../work/wrapping-rank-bootstrap.md) explains the distinction. On an exact full-source ray the complete index has zero rate, while a raw stable defect or a prematurely truncated wrapping sum has rate \(\pi^2/(6\tau)\), and the full total variation has rate \(\pi^2/(4\tau)\). This is a failed representation-level contraction, not an obstruction to zero pressure of the original signed index. Stronger radial damping removes those costs. The remaining same-rank defect still occurs with multiplier \((x;x)_\infty^{-1}\), so the transport identity alone is not a contraction.

## Constructive source cancellation

The [boundary-determinant construction](../work/constructive-scalar-pressure.md) keeps the factor \(1-x^m\) from every regular mode. It becomes an exact trace-class multiplicative commutator at the Hardy boundary, and the first-source Ward identity cancels the thermal denominator. The complete fixed-rank Gaussian recovery retains every source mode and the SU normalization.

The unresolved estimate is the Gaussian average of a resolvent-weighted boundary determinant. The resolvent is not a positive contraction at complex scalar phase, and the available bounded-field estimate does not control the large-field contribution. Canonical extraction is completed before averaging; a grand-rank/Gaussian interchange has not been justified.

The [connected-source test](../work/connected-scalar-pressure.md) excludes one possible shortcut. On a physical moving phase with \(x_N\to1\) and \(x_N^N\to-1\), the fixed-degree connected series has a limiting singularity before insertion marker one, even for the actual-\(p\) reference with residual activities below one. This prevents a rank-independent summable absolute connected majorant. The full original index on that same arc still has zero quadratic upper pressure. The result therefore leaves rank-dependent subquadratic estimates and signed resummations open; it does not prove deconfinement.

## Sharp conditional scalar-pressure test

The [gravitational optimization](../work/scalar-pressure-tolerance.md), with its [full-domain reduction](../work/scalar-pressure-global-core.md), determines the largest gap that a scalar-boundary Cauchy estimate can exploit. Set \(h(\alpha)=\alpha_2+\alpha_3+\alpha_4\). For \(0<\beta<\pi/2\),

\[
\sup_{\alpha\in\mathscr D}
[\widehat s_{\rm dress}(\alpha)-\beta h(\alpha)]
=\frac\beta2(s_\beta-1)^2(s_\beta+1),
\qquad
s_\beta=\frac{-1+\sqrt{4+3\pi^2/\beta^2}}3.
\]

The supremum is attained inside the first-electric dressed phase. Unequal electric charges, spin imbalance, and an arbitrarily large unpenalized first charge do not increase it. For \(\beta\ge\pi/2\), the supremum is zero and has no interior maximizer.

This yields stronger conditional tests for the completed signed all-phase pressure \(\mathcal P^+(t)\):

| Radius | Fixed interior charge | Sufficient pressure ceiling for a counterexample |
| --- | --- | --- |
| \(1/4\) | \((1,544/3375,544/3375,0)\) | \(\mathcal P^+(1/4)<27/1000\) |
| \(2/9\) | \((1,1035/21296,1035/21296,0)\) | \(\mathcal P^+(2/9)<191/62500\) |

These are exact gravitational allowances, not bounds on the index. Their rational certificates improve the previous tests to \(0.027\) and \(0.003056\), respectively. At radius \(1/4\), a full-transverse signed good-set estimate with \(\limsup\epsilon_N\le10^{-3}\) and \(\limsup N\mu_N\le10^{-7}\) would suffice through the existing analytic completion theorem. At \(2/9\), sufficient allowances are \(1/2000\) and \(2\cdot10^{-9}\). The missing signed estimates remain required.

The [angular-radius comparison](../work/angular-radius-convexity.md) also prevents confusing a better activity bound with a smaller physical pressure. Exact log-convexity and \(p\leftrightarrow q\) symmetry make the balanced radius \(|p|=\sqrt{|xuv|}\) a minimizer of the completed signed torus supremum. The anisotropic choice \(|u|=|v|=1/4\), \(|p|=4/5\) gives the smaller residual-activity bound \((41/59)^m\), but its actual supremum is at least that of the equal-radius torus. A proved anisotropic pressure below \(0.027\) would still suffice at the stated spin-zero target; the activity estimate alone does not prove it.

## An actual tube below the small-charge target

The [completed phase-tube estimate](../work/macdonald-product-resummation.md) now supplies part of the desired signed bound. At \(t=2/9\), the fixed tube

\[
|\arg u+\arg v|_{\mathbb T}\le1/50
\]

has complete signed-index upper pressure below \(21/10000\), with every other phase unrestricted. It covers the full scalar circle and has normalized phase volume \(1/(50\pi)\). The bound retains all modes and the original SU factor, and remains valid at the stronger regulators above.

At the table's charge \((1,1035/21296,1035/21296,0)\), this gives an actual original coefficient-sector gap greater than \(239/250000\) below the fixed gravitational value. The complete Gaussian error also stays below it for \(\kappa\ge2048\). The equality test is therefore unchanged if this tube is removed and its signed transverse complement retained.

That complement remains uncontrolled. A bound covering all scalar phases only on this transverse tube does not satisfy the scalar good-set theorem's full-transverse hypothesis. No uniform small-pressure theorem or counterexample follows.

The [final Macdonald synthesis](../work/macdonald-product-pressure.md) also removes the complete one-row sector on the entire phase torus. After summing every symmetric degree and source order, its diagonal trace is bounded by
\[
1+NM_t^2\bigl((1-58/63)^{-2/(1-t)}-1\bigr),
\qquad t=2/9,
\]
where \(M_t=\prod_{j\ge1}(1+t^j)/(1-t^j)\). Restoring the original normalization costs only a subquadratic logarithm, so this sector changes neither added-one pressure limit. The completed multirow trace remains unevaluated. The failed common-positive-metric construction on a physical quarter-root family is a method limitation; that family's full index is already covered by the stable tube.

## Nonzero complex unit-root amplitude

The [small-source amplitude theorem](../work/small-source-signed-saddle.md) evaluates the complete signed value, with its original contour and full source. For every compact set in \(\operatorname{Re}z>0\),

\[
D_N(e^{-z/N^2})I_N
=1+\frac zN\sum_{m\ge1}h_m(1)+O(N^{-2}),
\]

uniformly over all transverse phases and compact radius intervals in \((0,1)\). Here \(f_m=x^m+(1-x^m)h_m\) is the exact physical source and \(D_N=\prod_{j=2}^N(1-x^j)\). It follows that

\[
I_N(e^{-z/N^2},u,v,p)
=\frac{e^{z/4}}{N!}
\left(\frac{N^2}{z}\right)^{N-1}
[1+O(N^{-1})].
\]

The result includes the complex phase and eventual nonvanishing. Rare Gaussian fields are controlled after exact canonical extraction, so this is a relative signed amplitude rather than an upper estimate on a selected saddle.

A growing tube is also controlled: for \(x_N=e^{-(\tau_N-i\sigma_N)/N^2}\), sufficient conditions are \(\tau_N\to\infty\), \(\tau_N=o(N)\), \(|\sigma_N|\le\chi\tau_N\) with fixed \(0<\chi<1\), and \((\tau_N/N)e^{\sigma_N^2/\tau_N}\to0\). Then \(D_NI_N\to1\). These domains still shrink to the unit scalar point. A fixed nonzero phase requires \(|\operatorname{Im}z|\asymp N^2\), outside the theorem; full-supremum regulator invariance does not fill that gap.

## Rational centers and physical arcs

The [complete root theorem](../work/rational-phase-pressure.md) controls every rational center of the normalized function \(P_N=D_NI_N\). For a primitive root \(\zeta\) of order \(d\), with \(N=dL+s\),

\[
P_N(\zeta)=P_s(\zeta),\qquad
P_0=e^{-G_{\rm phys}},\qquad P_1=1,
\]

where \(G_{\rm phys}\) is the complete regular SU singlet exponent. Its center bound is \(O_t(d^2+d\log(d+1))\) in the logarithm, uniformly over all transverse phases; hence \(d=o(N)\) gives subquadratic center values. This is not a regulated root-arc estimate for the original index.

Macroscopic rank length reappears at normal jet order \(\Theta(N/d)\), and physical degree-\(N^2\) rank multipliers have only subquadratic logarithmic suppression there. An explicit [quarter-root calculation](../work/quarter-root-pressure.md) also invalidates naive multiplication of separate spectral bounds in the physical degree-two trace. Its complete index remains stable, so this does not show positive signed pressure. Root jets likewise do not bound the endpoint mass of individual crossing terms before their cancellations are assembled.

No full-transverse quarter-root arc bound or complete rational cover is obtained. A suitable full-phase bound along one infinite rank subsequence could refute the original lower-limit equality, but selecting divisible ranks does not control the phases between their exact root centers.

## Original cyclic cap and remaining incidence

The [original-current calculation](../work/cyclic-original-current.md) closes the zero-mode and conormal normalization of simple caps obtained by deleting a denominator in either moving cyclic orbit. Their six puncture residues and two specified elliptic-handle amplitudes are bounded by \(\exp[O(N\log N)]\), with the full physical normalization and degenerating neck pair retained.

The original current's coefficients in that basis are still unknown. Deleting an anchor-orbit denominator leaves an excess-current face rather than one of these simple caps. Global chain differences, anchor faces, and winding assignments remain, as does the independent fourth-charge transfer from \(p=q\). A finite-map example shows why transporting one primitive torus can require an additional regular seam; it is not a physical entropy counterexample. No original coefficient or Gaussian sector has yet been removed by these cap bounds.

## Remaining target

The full benchmark coefficient cap remains below \(8.133312\), while the required value is \(S_*=\pi\sqrt{15}/2\). The supported-sector ordinary-core lower stays at its inherited charge. The new tube, one-row, finite-wrapping, and unit-root results leave a completed signed complement whose pressure has not been evaluated. The geometric tolerances remain conditional tests; no new benchmark lower rate or interior counterexample is obtained.

The [source record](../work/sixth-source.md) maps all nine completed route packages, imported assumptions, exact error constants, and remaining original-current gaps. No proof review, numerical rerun, main-report edit, or commit was performed by this synthesis.
