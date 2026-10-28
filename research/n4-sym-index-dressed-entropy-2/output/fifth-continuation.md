# Fifth continuation

Date: 2026-10-28. Status: **the universal entropy equality and the full benchmark upper/lower rates at gravity remain unresolved**. The main new result excludes an actual signed cohomology contribution with only small scalar collisions. Further work evaluates normal Bethe data and specified periods, gives quantitative scalar-uniformity targets, and rules out several Wick–Toda closures. The derivations await independent review.

## Actual small-collision exclusion

The [collision-support theorem](../work/torsion-collision-entropy.md), with its [finite restriction proof](../work/torsion-finite-stratum.md), goes beyond the previous Cartan subtraction. Let \(H_N\) be the complete classical relative Chevalley–Eilenberg cohomology whose Euler coefficients are exactly \(c_N(a)\). For a scalar \(\Phi\), define \(K_{N,>M}\) as the cohomology supported where its characteristic polynomial has a root of algebraic multiplicity greater than \(M\).

The new exact identity is

\[
K_{N,>M}
=\bigcap_{\substack{\lambda\vdash N\\\max\lambda\le M}}
\ker\rho_\lambda,
\]

where \(\rho_\lambda\) is ordinary polynomial restriction to the full block-Levi complex. Arbitrary Jordan structure, every derivative, and all inter-block normal orders are retained. Spectral localization is used to prove detection; no localized Euler series is summed.

The complementary common image has dimension through physical grade \(KN^2\) at most

\[
\exp\!\left[O(N)+B_0K^{2/3}N^2(M/N)^{1/3}\right].
\]

Thus all submacroscopic collision blocks together have zero quadratic entropy when \(M=o(N)\). Removing their complete signed contribution preserves both original local rates and the entire Gaussian rate at every fixed localization strength. This is a proved contribution bound, not an assumption that a collision stratum behaves like its Levi algebra.

At \(\alpha_*=(5,3,3,0)\), take \(M_N=\lfloor N/180\rfloor\). The discarded local rate is at most

\[
E_{\rm coll}=4+\frac{121}{72}\zeta(3)<6.026,
\]

and its complete four-charge Gaussian rate is at most

\[
E_{\rm coll}+\frac{21}{121\kappa}<6.07
\qquad(\kappa\ge4).
\]

Both lie below \(S_*=\pi\sqrt{15}/2\). The benchmark assertion is therefore equivalent to the assertion for an actual signed torsion subspace supported on a collision block larger than \(N/180\). The kernel is also supported on such a multiplicity locus for each coordinate scalar separately. These statements keep all integer ranks, the added one, and the original order of limits; they assume no quantum survival of individual classical classes.

A separate [thickened block quotient](../work/torsion-sector-bound.md) controls representative complexity. It retains all normal couplings through order \(R\), with exact gluing between allowed partitions. At block color mass \(\sum_i n_i^2-1\le N^2/512\) and \(R\le N^2/50\), its complete coefficient rate is below \(132/25=5.28\), and its Gaussian cap is

\[
\frac{132}{25}+\frac1{8\kappa}<S_*
\qquad(\kappa\ge1).
\]

The long exact sequence gives an actual torsion subspace with high-normal-order representatives carrying any rate above this error. This finite quotient is not identified with the full geometric collision stratum. The remaining macroscopic supported Euler coefficients, including their even–odd cancellation, are still unevaluated.

## Conditional uniform-pressure test

The [scalar-uniformity route](../work/scalar-phase-uniformity.md) asks for a bound on the complete signed index after gauge integration:

\[
M_N(t)=\sup_{\mathbb T^4}
|I_N(e^{-\tau/N^2+i\theta_x},
te^{i\theta_u},te^{i\theta_v},te^{i\theta_p})|.
\]

A sufficiently small all-phase pressure at one fixed \(t>e^{-\pi/2}\) would decide the universal proposition negatively. The [explicit geometric test](../work/scalar-uniformity-lower.md) at \(t=1/4\) is

\[
\alpha_0=(1,33/125,33/125,0),\qquad
\widehat s_{\mathrm{dress}}(\alpha_0)=\frac{\pi\sqrt{143}}{50},
\]

whose gravitational value exceeds its Cauchy cost \((66/125)\log4\) by more than \(203/25000\). An actual full-phase upper pressure below that gap would be a counterexample. **That pressure bound is not proved.** The point is a conditional test, not a new index asymptotic.

The [completion theorem](../work/scalar-uniformity-cover.md) makes a sufficient missing estimate quantitative. The complete normalized index has an exterior scalar disk of radius \(e^{c/N}\), \(c=\tfrac14\log(1/t)\), and controlled quadratic growth. A signed bound with pressure error \(\epsilon_N\) on a scalar good set, uniform over the entire transverse phase torus, extends to all phases if its exceptional measure is \(o(1/N)\) and \(\epsilon_N\to0\). At \(t=1/4\), the concrete conditions

\[
\limsup\epsilon_N\le10^{-3},\qquad
\limsup N\mu_N\le10^{-8}
\]

would give pressure below \(79/10000<203/25000\). No such good-set estimate is available. Fixed-root and fixed-Diophantine bounds alone are insufficient; the note gives moving analytic peaks demonstrating that gap.

Full-transverse control now covers the cubic roots at \(t\le2-\sqrt3\), including \(t=1/4\). Together with the real scalar results, this handles root orders one, two, and three there. Quarter roots and a growing-denominator cover still need signed estimates. Positive real mode energy at a quarter root does not itself prove positive signed pressure.

The [actual-nome Macdonald reference](../work/scalar-uniform-projection.md) supplies another concrete formulation at \(t=2/9>e^{-\pi/2}\). Its residual activities obey \(|H_m|\le(58/63)^m\); its scalar/reference normalization and every rank multiplier have subquadratic logarithmic cost. The remaining completed product trace involves two different complex diagonalizations. These individual bounds do not control that trace, so no confinement theorem follows.

The [completed convergence test](../work/global-scalar-convergence.md) gives a charge adapted to that radius:

\[
\alpha_\dagger=(1,861/16000,861/16000,0),\qquad
\widehat s_{\mathrm{dress}}(\alpha_\dagger)
=\frac{\pi\sqrt{1763}}{800}.
\]

Its gravitational value exceeds the Cauchy cost by more than \(1555/800000\). A full-phase pressure below that number would therefore give another fixed interior counterexample; this antecedent is unproved.

The same note specifies a sufficient operator estimate. In the ordinary Hall norm, suppose

\[
\|C_{N,D}\|\le e^{a_N+\sigma_ND},\qquad
\Delta_N=\log(63/58)-\sigma_N>0,
\]

uniformly over all degrees and physical phases, with \(a_N\ge0\). Then the completed trace converges absolutely by degree and the actual pressure obeys

\[
\mathcal P_\tau(2/9)
\le\limsup_N\left[
\frac{a_N}{N^2}+\frac{\pi^2}{6N^2\Delta_N}\right].
\]

The deduction is proved; the operator bound is not. The available separate eigenvalue estimates do not imply it.

The inherited high-density coefficient lower theorem does prove positive actual torus-supremum pressure for \(t\) sufficiently close to one. Its range has no asserted numerical endpoint and cannot be extrapolated to either small-radius test.

## Regulated fifth-root current

The [normal-current calculation](../work/regulated-bethe-current.md) combines the full gamma numerator, normal Hessian, and coordinate volume on the rank-\(5K\) boundary family into

\[
\rho_0=C_N
\frac{\Omega_{\mathcal C}^{\otimes2}}
{\operatorname{Res}(A,B)^2},\qquad C_N\ne0.
\]

The ordinary discriminant cancels. This is a square-canonical density, not yet an assigned tangent period. At the positive physical regulator, all normal equations can be solved locally and the original twisted residue group reduces exactly to a tangent current.

Its leading shape Hamiltonian is explicit. The relative amplitude is absent through cubic regulator order, so the remaining amplitude equation starts later. Generic regular boundary points fail the leading shape condition at fixed rank. At rank ten, the twelve ordinary leading shape residues cancel exactly under a specified common residue orientation, with the base points accounted for.

These calculations do not determine the original contour's orientation multiplicities. Rank-uniform charts at \(\delta_N=\beta/N^2\), the normalization \(C_N\), the resultant boundary, and the full tangent current remain unbounded. Poles approaching the resultant boundary prevent simply making the local Taylor estimates uniform over the whole component.

## Specified cyclic period

For the regulated rank-\(3m\) family, the [complete spectrum theorem](../work/cyclic-bethe-spectrum.md) evaluates every nonzero cyclic normal block, including edge labels:

\[
\det L_r(\xi)=m^3d_{m,r}\frac{(\xi+1)^2}{\xi},
\qquad cm^{-16}\le|d_{m,r}|\le Cm^3.
\]

The [full numerator quotient](../work/cyclic-bethe-pressure.md) has the same fiber dependence, leaving one power of \((\xi+1)^2/\xi\) with only \(\exp[O(N\log N)]\) normalization cost. The [rational period formula](../work/cyclic-bethe-current.md) retains all ramification poles, including the exponentially close pair in the elliptic neck.

For a specified winding chain of norm \(W_m\), the complete period is bounded by

\[
|\mathcal A_m|CW_mm^Ke^{\beta m/2},
\qquad |\mathcal A_m|=\exp[O(m\log m)].
\]

Hence \(\log W_m=o(m^2)\) gives zero added-one quadratic rate for that period. This is not yet a bound for the original regulated component. The [incidence note](../work/cyclic-bethe-incidence.md) isolates what remains: original chain-difference pairings, winding coefficients, zero-mode conversion, and physical caps. The raw cubical coefficient norm and ordinary-root count do not bound their transport into the required relative-chain coordinates. The physical cleared base point remains present for every twist.

Both Bethe routes still use \(p=q\). Even a completed component estimate on that slice needs a transfer retaining independent spin-difference extraction and the original four-charge windows.

## Wick–Toda nonclosure

The [physical Wick calculation](../work/wick-toda-pressure.md) quantifies why the corrected bilinear equation does not close on finitely many derivatives or first-field data. An explicit retained profile has cross-factor rate

\[
q>603/49000>3/250,
\]

while even \(N^2/400\) cross contractions leave a relative upper rate below \(-1/500\). The gap survives the proved bath cutoff \(B\le4N^2\). Two legal orbit measures with identical first-field functions at every complex field have physical bath-response rates separated by more than \(39/4000\); the same issue persists for every fixed finite set of source flows.

These are operator tests on legal spectra, not asymptotics of the physical scalar Cauchy measure. Their cross factors do not lower-bound a signed Haar integral. Moreover, the exact canonical bilinear defect cancels after summing assignments at fixed union spectrum for arbitrary symmetric union weight. One such universal equation therefore does not select the physical leading density. The retained physical conditional pressure remains unknown.

## Correction and remaining target

The earlier [projected-amplitude note](../work/signed-projected-amplitude.md) now writes its nonnegative resonant difference in the correct direction,

\[
\frac1{25\delta j^2}
-\frac1{5j(e^{5\delta j}-1)}\ge0.
\]

The magnitude bound and resulting asymptotic are unchanged; no certificate was rerun in this synthesis.

The fifth batch's evaluated entropy exclusion is the complete small-collision contribution and the related finite normal-order quotient. The retained macroscopic signed torsion, original Bethe component current, all-phase scalar trace, and physical Wick amplitude remain open. The recorded complete benchmark coefficient cap is still below \(8.133312\), while the required value remains \(S_*=\pi\sqrt{15}/2\). No new benchmark lower rate or interior counterexample is established. The [source record](../work/fifth-source.md) preserves the exact assumptions, supporting artifacts, and scope of every included fifth-batch result.
