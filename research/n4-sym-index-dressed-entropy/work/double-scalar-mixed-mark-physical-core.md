# Physical core with a marked subset

Date: 2026-10-22. Central remaining slots can be absorbed into the signed core without adding them to the original Fourier trace. The relevant Gaussian is the physical rank-one Gaussian, including its total-trace square. With that square retained, the two Fourier saddles have a common large translation and a difference controlled by the number of genuinely external slots. This removes the central-population cost from the finite-section source estimate.

The result below controls the complete central-positive nonterminal component at arbitrary central population \(h\le\kappa N\), including \(h\gg m+l_+\). Its suppression is proportional to the number of far slots, not to the total auxiliary count. It does not bound an arbitrary stopped capture family or silently close a relative angular cycle. The deduction awaits independent review.

The actual two-phase geometry is [nonterminal two-phase bound](double-scalar-nonterminal-two-phase-bound.md). The whole captured-family reduction is [central defect resummation](double-scalar-central-defect-resummation.md), and its exact moment difference is [finite-rank central defect](double-scalar-finite-rank-central-defect.md). The finite-section inputs are [compact light core](squashed-geronimus.md) and [cleared contour core](double-scalar-cleared-contour-core.md). The physical affine scalar used here is equation (27) of [light interface](squashed-light-interface.md).

## Enlarged core and exact scalar

Let \(r\) original coordinates carry the trace condition and let \(h\) central auxiliary coordinates remain unmarked. Put
\[
n=r+h,\qquad q=M-n,\qquad
r\asymp M,\quad M-h\asymp M,\quad |q|\le\kappa M.
\tag{1}
\]
The integer level \(M\) is the physical level after the exact light contact. It is not replaced by \(r\) or \(n\). In applications \(h\le\kappa M\), while \(|q|\) is bounded by the number of genuinely external slots.

Write \(A=(x_1,\ldots,x_r)\) for marked coordinates and \(B=(z_1,\ldots,z_h)\) for unmarked coordinates. The trace is literally
\[
\sum_{i=1}^r x_i=0.
\tag{2}
\]
The original coarea is \(\sqrt r\), and the unordered normalization is \(1/(r!h!)\). The latter is the coefficient normalization of a two-measure determinant; it is not replaced by \(1/n!\).

Let \(T=\sum A+\sum B\). The physical Gaussian before imposing (2) has the form
\[
\boxed{
\exp\!\left[-\pi iM\sum_{a=1}^n w_a^2+\pi iT^2+2\pi CT\right].
}
\tag{3}
\]
The inherited external scalar is kept outside this expression. In particular, the \(+\pi iT^2\) factor is the \(T^2\) term in the exact affine scalar of light-interface (27). On (2), \(T=\sum B\); it is not zero.

The deterministic linear factor can be included as the common analytic one-body numerator \(e^{2\pi Cw}\), since the marked contribution is one on (2). In the physical application \(|C|\le C_0 e/\beta\), where \(e\) counts genuinely external slots. Its bound on the actual central range \(|w|\le C L_1/\beta\) costs at most \(C eL_1/\beta^2\) per core coordinate. It introduces no pole-clearing direction. We retain this allowance below rather than shifting an unmarked variable or the original Fourier line by this linear field.

Deleting the trace square in (3) would leave a spurious subset phase of order \(h^2\). The cancellation below depends on the exact physical scalar.

## Pure Gaussian contraction

Use the centered moment indices
\[
\rho_a=\frac{n+1-2a}{2},\qquad
P_{ab}=M^{-1/2}e^{-2\pi i\rho_a\rho_b/M}.
\tag{4}
\]
The two Weyl determinants supply the row and column linear terms \(b\rho_a\) and \(b^{-1}\rho_b\). For subsets \(I,J\subseteq\{1,\ldots,n\}\) with \(|I|=|J|=r\), put
\[
R_I=\sum_{a\in I}\rho_a,\qquad
R_J=\sum_{b\in J}\rho_b,\qquad
S_{I,J}=bR_I+b^{-1}R_J.
\tag{5}
\]
Since the total centered sum is zero, \(|R_I|,|R_J|\le Cnh\).

Introduce the original marked Fourier variable and an auxiliary Fresnel variable only for the exact square in (3). If \(L_A,L_B\) are the resulting one-body Fourier parameters of the marked and unmarked moments, their scalar Gaussian is
\[
\exp\!\left[
\frac{\pi i}{4M}\{rL_A^2-(M-h)L_B^2\}
-\frac{\pi}{M}S_{I,J}(L_A-L_B)
\right].
\tag{6}
\]
The two saddles are
\[
L_A^*=-\frac{2iS_{I,J}}r,\qquad
L_B^*=-\frac{2iS_{I,J}}{M-h},\qquad
L_A^*-L_B^*
=-\frac{2iqS_{I,J}}{r(M-h)}.
\tag{7}
\]
Their common translation can be \(O(h)\), but their difference is \(O(|q|h/M)\), hence \(O(|q|)\). Both scaled saddles \(L_A^*/M,L_B^*/M\) lie in one fixed small complex box when \(h/M\) is small.

Completing the two Gaussian squares gives the exact subset multiplier
\[
\boxed{
\exp\!\left[
\frac{\pi iqS_{I,J}^2}{M r(M-h)}
\right].
}
\tag{8}
\]
At \(n=M\), it is exactly one. For real \(b\), it has modulus one for every permitted \(n\). On the fixed complex period disk, with
\(
\delta_b=|\operatorname{Im}b^2|+|\operatorname{Im}b^{-2}|
\), its logarithmic modulus is bounded by
\[
C\delta_b |q|h^2/M\le C\delta_b M|q|.
\tag{9}
\]
The cross term \(2R_IR_J\) is real, so it introduces no additional imaginary-period allowance.

Apart from the explicit Gaussian and coarea scalar, the exact answer is a signed Laplace sum of
\[
\det P_{I,J}\,\det P_{I^c,J^c}
\exp\!\left[\frac{\pi iqS_{I,J}^2}{M r(M-h)}\right].
\tag{10}
\]
It involves no inverse of \(P\) and no smaller-rank determinant denominator. Cauchy--Schwarz and the elementary-symmetric-mean bound give
\[
\begin{aligned}
\sum_{I,J}|\det P_{I,J}\det P_{I^c,J^c}|
&\le \|\wedge^rP\|_{\rm F}\,\|\wedge^hP\|_{\rm F}\\
&\le \binom nh\left(\frac nM\right)^{n/2}
\le \binom nh e^{C|q|}.
\end{aligned}
\tag{11}
\]
Indeed \(\|P\|_{\rm F}^2=n^2/M\), and each exterior Frobenius norm is the appropriate elementary symmetric function of the squared singular values. This works on either side of \(n=M\).

The factorial entropy in (11) is the actual choice of unmarked labels. It is at most \(2^n\), rather than \(e^{Cnh}\). For the exact scalar, set \(R_n=n(n^2-1)/12\) and \(E_n=\exp[-\pi i(b^2+b^{-2})R_n/M]\), and let \(\mathscr L\) denote the signed sum (10). With the original coarea and factorials, the pure Gaussian is
\[
\mathcal J^{\rm Gauss}_{r,h}
=e^{-\pi i(n-1)/4}E_n\frac{M}{\sqrt{M-h}}\,\mathscr L.
\tag{11a}
\]
Consequently its ratio to the same full-\(M\) reference is
\[
\sqrt{\frac{M}{M-h}}\,
e^{-\pi i(n-M)/4}\frac{E_n}{E_M}
\frac{\mathscr L}{\det P_M},
\qquad
\det P_M=e^{-\pi iM(M-1)/4}.
\tag{11b}
\]
There is no \(\det P_n\) denominator. The coarea factor in (11b) is uniformly bounded under (1), and the quadratic diagonal ratio costs \(C\delta_b M|q|\). At \(n=M\), Laplace expansion gives the exact value
\[
\frac{\mathcal J^{\rm Gauss}_{M-h,h}}{Z_{SU,M,b}^{\infty}}
=\binom Mh\sqrt{\frac{M}{M-h}}.
\tag{11c}
\]
Thus the pure Gaussian already has a central-population estimate with no \(Nh\) or \(h^2\) action cost.

## Two actual contour measures

Let \(\mathcal S_A\) be the actual original compact path and \(\mathcal S_B\) the completed central auxiliary path. The latter includes its roof and both endpoint connectors. They need not coincide, and genuine light poles may lie between them. Assume the actual paths and their narrow high-Fourier curtains are pole-free with a fixed scaled margin.

The one-body weight is
\[
W(w)V(w)e^{g(e^{2\pi bw})+k(e^{2\pi w/b})},
\tag{12}
\]
with the original light factors \(W\), the full analytic numerator \(V\), and the two source fields of the compact theorem. Let \(f\) be the light-flavor count, \(d=O(f)\) the common clearing degree, and \(X=F+G\) the weighted source norm. Let \(B\) bound the cleared deterministic symbol and the actual-path numerator, in the precise sense of Geronimus (12)--(13). All poles in the fixed enlarged saddle box are cleared together.

At fixed \(L_A,L_B\), the normalized two-measure integral is the coefficient
\[
[z^r]\det\{\mathsf X_B(L_B)+z\mathsf X_A(L_A)\}.
\tag{13}
\]
The same triangular clearing matrices act on both moment matrices. Their determinants are one, and their incomplete sums use the same first and last \(d\) rows. Consequently
\[
T_-T_+\mathsf X_C(L)=\mathsf Y_C(L)+\mathsf E_C(L),
\qquad C=A,B,
\tag{14}
\]
with a common \(O(d)\) boundary-row support. The actual uncleared path remains in \(\mathsf E_C\). No reciprocal clearing polynomial is inserted.

After clearing, both paths have the same central Gaussian symbol. Cauchy deformation supplies exact equality when their endpoints agree. If their fixed endpoints differ outside the common saddle box, the outer segments supply the usual exponentially small full-rank remainder. This is the same finite compact truncation used in the cited source theorem. A roof connector is not discarded to assert equality.

The fixed imaginary translations (7) stay within the enlarged symbol box. The two low-Fourier Gaussian paths can be rotated in opposite directions in (6); the product of their normalized absolute Gaussian integrals is uniformly bounded. This is done only for the cleared bulk symbol. Uncleared boundary rows are bounded on their actual paths and cost \(CMd\), as in cleared-contour-core (12).

## Common source before the marked split

The source matrices must be factored from the entire pencil (13) before taking the coefficient or its Laplace minors. Factoring source matrices separately from marked and unmarked minors and bounding their norms would reintroduce an erroneous rank-sized field cost.

First strip the common Fourier translation \(L_B\) from both measures. Its row and column diagonal determinants are one because the indices (4) are centered. In this frame the marked matrix carries only the relative parameter
\[
\Delta L=L_A-L_B.
\tag{15}
\]
The same two cyclic source matrices then factor from both terms of the pencil. They use the common shifted fields \(g_{L_B},k_{L_B}\). Since \(L_B/M\) stays in a fixed box, the reserved analytic width absorbs this field shift uniformly.

For a source truncation at mode \(a\), the mismatch is supported in \(O(a)\) end rows or columns, exactly as in the periodic-corner argument of Geronimus. The two path measures only double a fixed rank constant. After the common translation has been stripped, the wrapped-index exponential depends on \(\Delta L\), not on \(L_B\) separately. At (7), \(|\Delta L|\le C|q|\); residual Gaussian variables contribute their usual linear exponential allowance.

The corner singular values therefore obey the same estimate as Geronimus (20), with \(X\) replaced in that intermediate estimate by \(C(X+|q|+1)\). Its determinant summation costs
\[
C(1+F^2+G^2+q^2)+C|q|X.
\tag{16}
\]
The true clearing boundary contributes \(CdX\), and still has only \(O(d)\) expensive directions. In particular, neither the common Fourier saddle nor the unmarked population produces \(hX\).

One must also control the dependence of the cleared symbol on the subset means in (7). Treat \(R_I/(Mr)\) and \(R_J/(Mr)\) as two variables in a fixed real square. The exterior-matrix families are holomorphic on a fixed complex neighborhood, with the same uniform deterministic and source bounds. A fixed smooth extension has absolutely summable two-variable Fourier coefficients in the exterior Frobenius norm. Cauchy's estimates supply that norm bound without a rank-dependent derivative constant.

Evaluating a Fourier term at these subset means multiplies rows and columns indexed by subsets by diagonal unitary matrices. It does not change their Frobenius norms. The extra multiplier (8) preserves entry magnitudes on the real-squashing slice and costs (9) on the complex disk. Applying (11) term by term therefore keeps the factor \(\binom nh\) and the common \(nB\) cost. There is no entrywise permutation bound and no hidden \(n!\).

## Original Fourier tail and boundary

The preceding two-field computation is a low-Fourier estimate for the actual marked trace. Outside the fixed original Fourier window, use the original physical density, including (3), on its finite paths. Shift all core paths by the same small amount in the damping direction. Only the marked group supplies the Fourier damping; \(r\asymp M\) is sufficient. The rank-one Gaussian is kept intact during this displacement.

Its relative quadratic form controls all differences of core coordinates. The possible common-mean growth when \(M-n\ne0\) costs at most
\[
C n|q|R^2,
\tag{17}
\]
where \(R\) bounds the actual scaled compact range. Vector growth completes against the relative Gaussian with cost \(CM^2\). The actual-path light and numerator allowance remains \(nB\).

All endpoint curtains remain. If at least half of the marked variables lie on the displaced roofs, the original Fourier damping integrates with a quadratic rank loss. Otherwise at least \(r/2\) marked variables lie on endpoint curtains. Their double vector zeros give a Laplace degree at least \(c r^2\), after splitting between the two endpoints. The exact Vandermonde-Laplace estimate of [quadratic endpoint Fourier tail](double-scalar-quadratic-endpoint-tail.md) then controls the all-curtain contribution as well. Choosing the fixed Fourier cutoff sufficiently large absorbs \(CM^2\). The \(nX\) bound used only in this tail is absorbed by completing \(nX-cM^2\), as in the original compact proof.

Matching internal angular faces must first be combined as full source-valued homotopy curtains. The exact matching condition is [circle transport](double-scalar-triangle-circle-transport.md), equation (7a). The estimate above retains any true boundary that survives that combination. It does not turn an unpaired cut or a noninteger original Fourier seam into a closed torus.

## Mixed marked source estimate

Let \(\mathcal J_{r,h}\) denote the actual current (2)--(3), with (12), both vector determinants, \(1/(r!h!)\), and the original coarea. Under the common actual-path and source hypotheses above, the preceding argument gives
\[
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal J_{r,h}}{Z_{SU,M,b}^{\infty}}\right|
\le{}&\log\binom nh+nB+CMd
+C\delta_b M|q|+C|q|+Cq^2\\
&+Cn|q|R^2
+C(1+F^2+G^2)+C(d+|q|)X.
\end{aligned}
}
\tag{18}
\]
The normalization is the original full-rank one; no nonzero rank-\(n\) determinant is used as a denominator. For \(q=0\), the rank-one Gaussian has removed the whole subset-phase allowance. The count \(h\) appears only in the genuine binomial entropy and the fixed admissibility conditions.

The original quadratic modular source is now decoupled before this estimate. If \(e\) actual physical slots remain external, they contribute \(eX\), while \(d+|q|=O(e)\). Thus Gaussian source integration costs
\[
C(1+e^2\epsilon_\beta).
\tag{19}
\]
There is no \(hX\), \(N X\), or replacement by a rank-\(n\) physical source. The analytic collective filter keeps its original \(N\) slots and \(N^2\) denominator.

## Arbitrary central population in the two-phase current

Apply (18) to the complete current of nonterminal-two-phase-bound (12). Retain its notation \(m,j,l_0,l_+\), but absorb all \(h=l_0\) central remaining slots into the core. Put
\[
Q=m+l_+,\qquad e=m+j+l_+,\qquad
n=N-e,\qquad r=n-h.
\tag{20}
\]
The exact capacity \(j\le m\) gives \(e\le2Q\). The external light count, clearing rank, and integer-level difference are all \(O(Q)\). The \(j\) captured central inverse slots remain external analytic vector numerators; they are not assigned original marks.

The already established joint contours exclude the forward providers of the unmarked central slots from the positive capture region. Absorption takes place in the full physical density on those actual contours. It does not redefine the old positive primitive as a cloud rooted at every member of the enlarged core.

There are \(Q\) far positive slots and hence the same action \(-cNQ/\beta^2\). The light and mean allowances in (18) cost \(CNQ L_1^2/\beta^2\); the affine linear numerator discussed after (3) can be bounded conservatively by \(CNQ L_1/\beta^2\). The other numerator, normal-continuation, finite-row, and external-pair costs have their original \(CNQ/\beta\), \(CNQ\), and \(CQ^2/\beta^2\) sizes. Consequently
\[
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal U_{m,j,h,l_+}}{\mathcal M_N}\right|
\le{}&-\frac{cNQ}{\beta^2}
+\frac{CNQ(L_1+L_1^2)}{\beta^2}
+\frac{CNQ}{\beta}+CNQ\\
&+\frac{CQ^2}{\beta^2}
+CQ\log(N/\beta)
+\log\binom{N-e}{h}.
\end{aligned}
}
\tag{21}
\]
There is no scalar-regulator loss. In particular \(h\) need not be bounded by a fixed multiple of \(Q\).

Choose the fixed phase width small, then the sparse fraction small, and then the temperature small. Since \(\binom{N-e}{h}\le2^N\) and \(Q\ge1\), (21) gives
\[
\boxed{
|\mathcal U_{m,j,h,l_+}/\mathcal M_N|
\le e^{-c' NQ/\beta^2},
\qquad m+j+h+l_+\le\kappa N.
}
\tag{22}
\]
Summing the central population and the permitted integer counts introduces only their genuine binomial entropy and polynomial count; these are absorbed by the same far-slot action. This closes the central-dominated population gap for the completed two-phase component.

The normalization and source in (21)--(22) are unchanged at every physical slot. The original affine trace remains the marked trace (2). The improvement comes from retaining its exact rank-one scalar and contracting the enlarged signed core, not from assigning marks to auxiliary coordinates.

## Scope of the captured-family interface

Central-defect-resummation removes all individual inward layers from the whole signed family. Finite-rank-central-defect then expresses its complete \(p/b\) moment difference with inverse-provider rank at most \(2m\), independent of the number of unmarked labels. These are the appropriate exact inputs for (18), once their remaining external contour products satisfy the actual-path and holomorphic-source hypotheses.

This note does not establish those hypotheses for every broad \(q/R\) product in that resummation, nor does it bound arbitrary fixed occupancy branches separately. Cross-component provider contacts and unmatched stopping faces still require their completed current. Equation (22) is an actual nonterminal component bound; equation (18) supplies the marked physical-core operator needed for the further whole-family application.
