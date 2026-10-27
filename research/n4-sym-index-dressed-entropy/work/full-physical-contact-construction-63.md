# Positive-current continuation and cubic contact construction

Date: 2026-10-27. Batch 63, baseline `8597c34`. The exploration entry was read in full. The new numerical path resumes the saved accepted Batch 62 state at auxiliary boost \(\tau=128\); it does not rerun that state or the old rejected \(120\) step. Every calculation retains the original full bath and vector multiplicity one. The work was bounded to one CPU and three finite construction attempts, followed by finite author checks of the new Cauchy implementation.

The positive-contour numerical branch now reaches \(\tau=124\). The next value, \(122\), changes the physical contact current and is rejected. A new five-panel positive-measure construction then imposes the physical cubic junction exactly and evaluates its common Cauchy current by rational integration. This removes the observed narrow-pole quadrature instability, but the resulting contact force remains large: no contact saddle is obtained. The original source \(\tau=0\), its incidence, and its signed pressure remain unresolved.

## New continuation of the same physical source

The source is the one in [the confined continuation](full-physical-confined-continuation-62.md):

\[
p=e^{-1/17-i/10},\qquad x=e^{-1+17i/10},\qquad q=x^3/p,
\qquad K_\tau(z)=K(z)+\tau(z-z^{-1}).
\tag{1}
\]

Only the first harmonic is boosted. No vector residue or higher source mode is scaled down. The [new contour-feedback driver](full-physical-common-current-feedback-63.py), with [its saved record](full-physical-common-current-feedback-63.json), uses the complete degree-96 density and the actual positive inverse-cumulative contour. Its force check uses 128 positive-mass probes and one common polygonal winding for every shifted resolvent. A separate 768-node positive-mass integration checks the same force on the inherited 40-probe grid.

| Boost \(\tau\) | Maximum Cauchy force on 128 probes | Cauchy versus positive-mass quadrature on 40 probes | Smallest sampled \(p\)-contact diagnostic |
| ---: | ---: | ---: | ---: |
| 126 | \(7.84145\times10^{-7}\) | \(2.555\times10^{-11}\) | \(0.00198627\) |
| 124 | \(2.76431\times10^{-6}\) | \(4.541\times10^{-6}\) | \(0.000909662\) |

These are accepted discovery candidates at force tolerance \(2\times10^{-5}\). The second quadrature comparison is visibly less accurate near the translated pole and is reported at its actual precision. No whole-contour, interval-root, or rigorous continuation certificate is asserted. The existence theorem at \(\tau\ge65536\) has not been extended to these parameters.

At \(\tau=124\), the endpoint is

\[
d=0.002526262280802975-0.003049203491722984\,i.
\tag{2}
\]

Its endpoint residual is below \(3.86\times10^{-12}\), its last-four density coefficient maximum is below \(4.37\times10^{-11}\), and its sampled inverse-cumulative residual is below \(3.34\times10^{-16}\). All 16384 shifted probes in its 128-point force calculation have zero common winding. This is a computed property of that contour, not a prescribed sheet choice.

The next proposal at \(\tau=122\) has 13 nonzero common-winding probes and maximum physical force about \(28.8246\). Its sampled \(p\)-contact function ranges from \(-0.000202713\) to \(0.0141575\), detecting a contact. Feeding this actual contour back into the density solve lowers the force scale to about \(0.0987\), but the endpoint residual rises to \(0.00372\) and the soft-factorization change to \(0.00407\). That feedback step is also rejected. An endpoint equation on the previous analytic sheet is therefore not treated as a solution on the changed positive current.

The interval \((122,124)\) is not a certified bifurcation interval. The two values distinguish a resolved numerical proposal from a failed construction; they do not establish the location or topology of the exact first transition.

## Actual positive cubic-panel attempt

The accompanying [positive contact panel construction](full-physical-positive-contact-panel-63.md) supplies the coordinate used in the new computation. Put \(a=\log p\) and choose the straddling, inversion-paired contact topology

\[
C_-=-\frac a2-c,\qquad C_+=-\frac a2+c.
\tag{3}
\]

The independent panels run from \(-C_-\) to \(C_-\), from \(C_-\) to \(C_+\), and from \(C_+\) to the soft endpoint \(E\). The latter two have inverted copies, giving five physical panels. This topology is a construction hypothesis; the old contact-function range alone does not prove that it is the correct topology of a continued saddle.

The actual mass on each independent panel is fixed before its shape is solved:

\[
\begin{aligned}
d\mu_{\rm mid}&=140q_{\rm mid}r^3(1-r)^3\,dr,\\
d\mu_{\rm br}&=140q_{\rm br}r^3(1-r)^3\,dr,\\
d\mu_{\rm out}&=60q_{\rm out}r^3(1-r)^2\,dr,\\
q_{\rm mid}+2q_{\rm br}+2q_{\rm out}&=1,
\qquad q_{\rm mid},q_{\rm br},q_{\rm out}>0.
\end{aligned}
\tag{4}
\]

Polynomial Bernstein geometry imposes the common positive contact amplitude \(A\), cubic contact coordinates, perpendicular translated tangents, inversion symmetry, and the quadratic soft endpoint. Thus every iterate is a specified positive physical measure. In particular, its contact mass law is

\[
|U-C_\pm|\sim
\left(\frac{4|m-m_*|}{3A}\right)^{3/4},
\qquad U=\log z.
\tag{5}
\]

The force is solved directly against that one measure. There are no independent sheet integers. The finite chart has 32 real variables and 16 complex force equations: 14 interior probes and the two upper contact vertices. Its first implementation uses exact Haar self subtraction and ordinary panel quadrature. The [runner](full-physical-positive-cubic-panel-63.py) and [record](full-physical-positive-cubic-panel-63.json) preserve this attempt. Its final force is about \(21.4244\), and doubling the quadrature changes the force by about \(31.4510\). It is rejected without interpreting the solver's small parameter step as a stationary solution.

## Exact Cauchy evaluation of the same panel current

For polynomial panel geometry \(U_e(r)\) and the positive polynomial weight \(w_e(r)\), define

\[
C_e(Z)=\int_0^1\frac{w_e(r)}{Z-U_e(r)}\,dr.
\tag{6}
\]

Polynomial division and root residues evaluate (6) as a finite sum. For a simple root \(r_j\) of \(Z-U_e(r)\), its term is

\[
-\frac{w_e(r_j)}{U_e'(r_j)}
\operatorname{Log}\frac{1-r_j}{-r_j}.
\tag{7}
\]

The logarithm is fixed by integration along the actual real parameter interval. A known self root receives its Haar principal value; the imposed cubic endpoint factors cancel before root finding. All translated arguments use this same panel transform. The [analytic construction](full-physical-positive-contact-panel-63.md) gives the full branch, orientation, and repeated-root rules.

The [final finite solver](full-physical-positive-cubic-cauchy-63.py) extracts the Haar pole and both reciprocal pairs \(p^{\pm1},p^{\pm2}\) into (6). Six further vector factors remain in the regular quadrature, and every farther vector factor is summed geometrically into the analytic source. Source orders through 96 are evaluated; their complete remaining tail is bounded below. The [saved record](full-physical-positive-cubic-cauchy-63.json) gives:

| Quantity | Result |
| --- | ---: |
| Maximum force on 16 construction probes | \(21.4024\) |
| Change on doubling the regular quadrature | \(6.01\times10^{-13}\) |
| Maximum force on 38 additional-grid probes | \(94.9549\) |
| Constructed masses \((q_{\rm mid},q_{\rm br},q_{\rm out})\) | \((0.4328702,0.0495067,0.2340582)\) |
| Common imposed contact amplitude | \(32.4969\) |

The common-current evaluation is now stable under the displayed regular-quadrature change, but the actual contact equations remain far from solved. The larger additional-grid residual also rules out accepting this finite collocation fit. No claim is made that the positive contour has the required global embedding or only the assigned contacts; those acceptance checks would be necessary for a force-resolved candidate.

The three new solver timers were approximately 3.90 seconds, 2.58 seconds, and 34.97 seconds, each using one CPU. Each had a finite work limit. No further source scan or topology solve follows this rejected construction in the batch.

## Author check and complete tail

The [new author-check runner](full-physical-positive-cubic-author-check-63.py), with [its record](full-physical-positive-cubic-author-check-63.json), reads only the new panel candidate and does not rerun an endpoint or saddle solve. At nine separated probes, the rational panel Cauchy values agree with direct 256-node positive quadrature to \(1.79\times10^{-12}\). The inverted-panel identity \(C_{\rm inv}(Z)=-C(-Z)\) agrees at the displayed precision. The two-bank difference approaches the required current jump

\[
C_+(U(r))-C_-(U(r))=-2\pi i\,\frac{w(r)}{U'(r)}
\tag{8}
\]

linearly with the probe displacement; its largest relative discrepancy at displacement \(10^{-7}\) is below \(6.81\times10^{-7}\). The represented middle-panel inversion error is below \(5.63\times10^{-11}\), and the contact-position and mass-normalization identities are exact at the reported floating-point precision. These checks address the new current implementation and do not certify a root of the force equation.

For the omitted analytic orders, set \(B\ge\sup_C\max(|z|,|z|^{-1})\), \(S=B^2\), and
\(T(r)=r^{97}/(1-r)\). With \(P=|p|\), \(X=|x|\), and \(Q=|q|\), a complete force tail bound is

\[
2\left[
\frac{3\{T(XS)+T(X^2S)\}}{(1-P^{97})(1-Q^{97})}
+\frac{T(QS)}{1-Q^{97}}
+\frac{T(P^9S)}{1-P^{97}}
\right].
\tag{9}
\]

The last term is the full unretained vector source, not an omitted set of vector factors. Exact rational conversion of the represented binary-float polynomial coefficients to their Bernstein range bounds gives \(B<1.155510\). The four ratios in (9) are below \(0.491194\), \(0.180700\), \(0.070504\), and \(0.786369\), respectively. The numerically evaluated bound is below \(7.057\times10^{-10}\). The exponential and geometric evaluation here is ordinary floating point, not an outward certificate; its scale is nevertheless separated from the rejected force residual by many orders of magnitude.

## Finite endpoint of this construction

The durable numerical continuation point is the positive ordinary candidate at \(\tau=124\). The durable new contact method is the explicit five-panel positive mass chart and its common-current rational Cauchy evaluation. The attempted straddling cubic contact at \(122\) is not solved. A future construction must change or improve the global contact matching and show an actual force-resolved contour, rather than merely reducing the regular quadrature error or choosing shifted sheets independently. Continuation to the physical source and original-cycle incidence remain subsequent requirements.
