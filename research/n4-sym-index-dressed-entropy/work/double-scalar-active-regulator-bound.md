# Active regulator kernel bound

Date: 2026-10-22. The whole root-only captured correction has a bounded-level representative before its active-degree expansion. On the common-band paths constructed in [active common band](double-scalar-active-common-band.md), the complete raw scalar kernel has clearance proportional to the scalar regulator on every auxiliary roof, connector and product face. Its direct absolute bound therefore costs \(O(K^2\log(1/\delta))\) for \(O(K)\) surviving raw coordinates.

At \(\delta_K=c_0\beta K/N\), that cost is \(O(NK)+O(K^2\log(1/\beta))\), while the source occupies a physical ratio tube of width \(O(\delta_K)\). There is no nested \(K\delta_K\) extent. This is a bound at the indicated regulator for the specified current. Transporting a physical graded coefficient to that regulator, and identifying the nonzero far grading and its signed source bound, remain separate inputs. The deduction awaits independent review.

## Whole-family representative

Write

$$
b=C_{-\delta/2},\qquad
B=C_{9\delta/8},\qquad
\beta_{\rm cyc}=b+\rho,
\tag{1}
$$

where \(\rho\) is the whole positive original-root primitive. The exact family identity in [central defect resummation](double-scalar-central-defect-resummation.md) gives

$$
\boxed{
\mathcal R_D
=\frac{B^D-(b+\rho)^D}{D!}
}
\tag{2}
$$

for the sum of the captured correction, with the same full physical density and the sign convention in which that correction is subtracted from \(B^D/D!\). Equation (2) is the reversal of the complete family resummation. It is not the canonical unrestricted attached \(P_D\) fiber.

After the actual common central moment operation, write the two circle colors as

$$
B=C+U_B,\qquad b=C+U_b,
\tag{3}
$$

where \(U_i\) retains its far current and its common-space central defect. Then the ordinary-power identity is

$$
\boxed{
\mathcal R_D
=\sum_{K=1}^D
\frac{C^{D-K}}{(D-K)!}
\frac{U_B^K-(U_b+\rho)^K}{K!}.
}
\tag{4}
$$

The identity is evaluated in the same source-preserving moment polarization as the common-bulk reduction. In particular, it never creates a product mixing a \(B\)-color active coordinate with a \(b\)-color active coordinate. The \(B\) branch contains only its own far and defect paths; the other branch contains only the \(b\)-color paths and \(\rho\).

Further row exposure can increase the number of explicit coordinates by a fixed multiple. Below \(K\) denotes an active size for which their total number is at most \(C_0K\), and their exact coefficient count is supplied by the common-row operation. All such normalizations remain outside the scalar-kernel estimate.

Equation (4) does not itself identify a regulator-independent physical grading. It also removes the old explicit positive-primitive count from the \(B\) branch. Any action estimate for that branch must use its actual far support and the proved cancellation, if applicable, of its zero-far coefficient. An old positive count is not assigned to that branch by notation.

## Bounded common-band paths

The companion construction uses the common central reference endpoints at logarithmic height

$$
r_*={5\delta\over16},
\tag{5}
$$

with angles \(\pm W\). Let \(\gamma_b,\gamma_B\) be the completed central arcs with these common endpoints, and put \(F_i=C_i-\gamma_i\). Their complete paths occupy the bands

$$
[b,r_*]=[-\delta/2,5\delta/16],
\qquad
[r_*,B]=[5\delta/16,9\delta/8].
\tag{6}
$$

Each band has width \(13\delta/16<\delta\). The same central reference path can be retained in the common bulk.

The positive primitive is the complete boundary

$$
\rho=\partial\left\{
\delta-\delta/32<\log|z|<\delta+\delta/32,
\quad |\theta-1/3|<L_0+E+\tau
\right\}.
\tag{7}
$$

Choose the central cut width \(W=L_0+2E+3\tau\), with all relevant central and positive phase arcs disjoint. The original roots stay on their real central interval, including any restrictions to its actual endpoints.

The companion proof establishes, for every pair of coordinates occurring in the same branch of (4),

$$
\boxed{
|1-tz_i/z_j|,\ |1-tz_j/z_i|,
|1-uz_i/z_j|,\ |1-uz_j/z_i|
\ge c\delta.
}
\tag{8}
$$

This includes connector intersections. Within a color, (8) follows from the band width in (6). Between \(\rho\) and a \(b\)-roof it follows from the radial separation. Between \(\rho\) and a \(b\)-connector, the fixed endpoint angle lies beyond the whole positive primitive's scalar images, giving angular clearance. The original-root factors are radially clear on the roofs and phase-separated on the relevant central connectors. The boundary of \(\rho\) has its original-root guard \(\delta/32\).

The union of all displayed heights has span \(13\delta/8<2\delta\). Hence any reciprocal product-wheel factor that is present in an exact determinant interface also has

$$
|1-tu z_i/z_j|,\quad |1-tu z_j/z_i|\ge c\delta.
\tag{9}
$$

The full physical kernel has wheel zeros rather than these reciprocal factors; (9) is available when a preceding exact interface has exposed a reciprocal wheel multiplier. No vector or wheel zero is spent twice.

All listed contours and connector lengths have uniform logarithmic total variation. Their product lengths are at most \(C^{C_0K}\). Original marked coordinates remain real, so their real-Fourier factors have modulus one. Their hard endpoint restrictions satisfy the same pair guards. A separately moved marked Fourier curtain, or an additional older stopping face outside the stated root-only geometry, would require its own actual guard; it is not silently added to (8).

There is an exact row-operation order that preserves this marked-path condition. Apply the common clearing matrix to the original marked moment on its unchanged real path \(A\), and write \(T\mathsf M_A=\mathsf Y_A+\mathsf E_A\). Retain the raw boundary-row moment \(\mathsf E_A\) on \(A\). Only the cleared analytic moment \(\mathsf Y_A\) enters the subsequent Gaussian and original-Fourier contour completion in the large signed core. Its curtains belong to the supplied source operation, rather than to a newly moved raw marked coordinate. The auxiliary completion (5)–(7) therefore introduces no marked Fourier curtain. This order keeps every original mark and coarea factor, and it does not discard an older face that was already part of a different starting current.

## Complete raw kernel

Keep the raw row determinants in their exact form. Their quotient by the two raw vector zero sets is a polynomial with the existing coefficient bound of [boundary row source](double-scalar-boundary-row-source.md). No reciprocal Vandermonde is introduced. Keep positive and central captures as their complete finite-regulator contours, rather than resolving them into separately singular color activities.

For \(L\le C_0K\) explicit coordinates, the full scalar pair product satisfies directly

$$
\left|\prod_{i<j}Q_{t,u}(z_i/z_j)\right|
\le
(C/\delta)^{4\binom L2}.
\tag{10}
$$

All numerator factors are bounded on the bounded-height paths. Equation (10) uses no cancellation or lower bound for a diagonal zero. It therefore applies at repeated coordinates as well, by continuity of the numerator.

More generally, an exact raw interface with total scalar and reciprocal-wheel pole degree at most \(C_1K^2\) obeys

$$
\boxed{
|\mathscr K_{\rm raw}|\le
\mathfrak B_{N,K}(C/\delta)^{C_2K^2}.
}
\tag{11}
$$

Here \(\mathfrak B_{N,K}\) is the supplied norm of its holomorphic row polynomials and regular coefficients, with every nonzero nome-layer factor treated by its original fixed-temperature guard. The pole degree is counted from the actual surviving pairs and fixed clearing degree. An interface with extra denominators is not included without that count. For the unexpanded physical pair kernel, (10) supplies the count immediately.

The normalized raw-row estimate keeps its original factorial and gives the usual active allowance for \(\mathfrak B_{N,K}\), of the form

$$
\log\mathfrak B_{N,K}
\le C\frac{NK}{\beta}
+C\frac{K^2}{\beta^2}
+CK\log(N/\beta),
\tag{12}
$$

when these regular coefficients have not already been included in the supplied signed-source norm. Their allowance must be counted once, not in both (12) and that source norm. The relevant point here is that this row-polynomial estimate introduces no additional quadratic regulator logarithm.

Let \(\mathcal H_{N,K}\) be the actual signed source, with an \(L^1\) or supremum norm on the stated parameter tube and original real-Fourier operation. The compact product lengths, (11), and the actual finite coefficient count give

$$
\boxed{
|\langle\mathcal J_{\rm active},\mathcal H_{N,K}\rangle|
\le
\mathfrak B_{N,K}
\exp\!\left[
CK^2\log(C/\delta)+CK\log(N+1)
\right]
\|\mathcal H_{N,K}\|.
}
\tag{13}
$$

The norm in (13) is taken only after the large signed core has been evaluated in the supplied source operation. The estimate does not undo that cancellation or put an absolute value into the original core integral. It also uses the entire connector current from (6), so no angular indicator has been declared holomorphic.

One may instead retain a supplied integrable source norm at the original real Fourier parameter and apply (13) before its final integration: the kernel constant is independent of that parameter, and the raw marked phase still has modulus one. This alternative requires the actual integrable norm; it is not obtained by replacing a conditionally contracted two-field Gaussian with two absolute Fourier integrals.

## Rank-dependent regulator

Set

$$
\boxed{
\delta_K=c_0\beta\frac KN,
\qquad 1\le K\le\kappa N,
}
\tag{14}
$$

with fixed small \(c_0\). The actual radial span is \(13\delta_K/8\), independent of the number of coordinates, and

$$
13\delta_K/8+2\delta_K<\beta
\tag{15}
$$

when \(c_0\kappa\) is sufficiently small. Thus the original regular source's ratio-annulus condition is satisfied with a fixed margin. The unscaled choice \(\delta_K\asymp K/N\) would additionally require \(K/N=O(\beta)\); (14) avoids that restriction.

The regulator contribution to (13) becomes

$$
\begin{aligned}
K^2\log(C/\delta_K)
&=K^2\log(N/K)
 +K^2\log\!\frac{C}{c_0\beta}\\
&\le\frac{NK}{e}
 +\kappa NK\log\!\frac{C}{c_0\beta}.
\end{aligned}
\tag{16}
$$

We used \(x\log(1/x)\le1/e\) for \(x=K/N\). In particular, the new kernel cost is proportional to \(NK\), up to a temperature-dependent sparse factor; it is not \(K^2\log N\) with an uncontrolled coefficient at \(K\asymp N\).

Suppose a separately proved physical source estimate supplies actual far action \(A\ge c_*K\), with

$$
\log\frac{\|\mathcal H_{N,K}\|}{|\mathcal M_N|}
\le-\frac{cNA}{\beta^2}
+\hbox{the controlled active allowances}.
\tag{17}
$$

Then (12), (16), and the coefficient allowance in (13) are absorbed by (17) after choosing the sparse fraction and temperature as in the source theorem, and taking \(N\) sufficiently large. This conclusion is conditional on the actual source and grading in (17). A formal active degree is not substituted for \(A\).

## Interface still required

The positive statement is geometric and analytic: the complete captured-family reversal has a fixed number of contour colors; their central/far completion has simultaneous scalar and product-wheel clearance on every listed face; and its direct raw kernel norm at (14) is compatible with the far-source budget inside the original physical source tube.

The fixed-radius fiber obstruction is not bypassed for a canonical unrestricted attached current. No claim is made that its long positive row has been compressed. Equation (2) concerns a different, already resummed whole-family current and starts inside an \(O(\delta_K)\) tube.

To use the estimate for the desired physical coefficient, one must still establish the appropriate whole grading or fixed-far block under scalar transport, including any mixing of exceptional degrees and every inner or cross pole of that transport. One must also keep the common-clearing source operation compatible with the branch-color representation (4), and verify the nonzero far action rather than inheriting an old positive-primitive count in the \(B\) branch. The present note does not infer those statements merely from choosing a larger regulator. It supplies the actual-path raw bound once those exact current inputs are in place.
