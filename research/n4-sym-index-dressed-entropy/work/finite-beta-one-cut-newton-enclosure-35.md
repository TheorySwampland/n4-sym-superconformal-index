# Endpoint and density Newton enclosure

Date: 2026-10-23. This note records one bounded attempt to turn the [certified complete-force residual](finite-beta-one-cut-residual-enclosure-35.md) into a nearby exact equilibrium. The test includes the endpoint, every density coefficient, and the full physical kernel. It does not pass. The precise failure is an overly large enclosure of the endpoint derivative column in the analytic sequence norm, as opposed to an uncontrolled infinite coefficient tail.

## Banach map

Use the exact reference \((b_0,a^0)\), source \(g\), and preconditioned force \(\mathcal R\) from the residual note. Put \(\rho=6/5\), fix \(a_0=2\), and define

\[
 X=\left\{(\eta,h_1,h_2,\ldots):
 |\eta|+\sum_{j\ge1}|h_j|\rho^{2j}<\infty\right\},
 \qquad
 Y=\left\{(f_j)_{j\ge0}:\sum_{j\ge0}|f_j|\rho^{2j}<\infty\right\}.
 \tag{1}
\]

The first component of \(X\) is the endpoint displacement \(\eta=b-b_0\), with unit weight. The map \(\mathcal F:X\to Y\) returns the odd Chebyshev coefficients of \(\mathcal R\). The tested neighborhood is

\[
 \|x-x_0\|_X\le r,\qquad r=10^{-5}.
 \tag{2}
\]

The diagonal Hilbert term contributes the exact identity from the density coefficients to their force coefficients. Everything else is an analytic compact operator in these spaces. In particular, the six explicit shifted Cauchy transforms are retained; a Fourier-strip estimate is not substituted for them.

Let \(K_j(b,x)\) be the nonprincipal force contribution of \(a_j\): the sum of the shifted Cauchy terms and the smooth integral in equation (8) of the residual note. Then

\[
 \mathcal R(x)=\sum_{j\ge0}a_jT_{2j+1}(x)
 +\sum_{j\ge0}a_jK_j(b,x)-bg\sin(bx).
 \tag{3}
\]

For a pole \(z_*\), write \(Q=Q(x-z_*/b)\). Its derivative is

\[
 \partial_bQ=-\frac{z_*Q}{b^2\sqrt{(x-z_*/b)^2-1}},
 \tag{4}
\]

on the branch selected in the residual certificate. The smooth integral derivative is evaluated exactly as

\[
 \partial_b\left\{\frac b2\int R(b(x-y))\,d\mu(y)\right\}
 =\frac12\int\{R(b(x-y))+b(x-y)R'(b(x-y))\}\,d\mu(y).
 \tag{5}
\]

Equations (4)–(5) supply the endpoint column. Its dependence on the unknown density is included below.

## Finite preconditioner

The first block has 48 input coordinates: the endpoint and \(a_1,\ldots,a_{47}\). Its output is \(r_0,\ldots,r_{47}\). Input and output coefficient weights from (1) are incorporated before inversion.

Evaluate this derivative with Arb over the rectangle

\[
 |\Re(b-b_0)|\le r,\qquad |\Im(b-b_0)|\le r,
 \tag{6}
\]

which contains the endpoint projection of the Banach ball. Take the exact dyadic midpoint matrix \(B\) of the resulting 48-by-48 enclosure, and let \(P=B^{-1}\). The actual inverse of this fixed rational matrix is enclosed using complex ball arithmetic. Define

\[
 A=P\oplus I_{j\ge48}:Y\longrightarrow X.
 \tag{7}
\]

Thus \(A\) is an invertible, explicitly specified bounded preconditioner. This statement is about the inverse of \(B\); it is not a certified inverse of \(D\mathcal F(x_0)\). The computed bound is

\[
 \|A\|\le2.381673.
 \tag{8}
\]

Using the residual bound \(\|\mathcal F(x_0)\|_Y<1.318\times10^{-6}\) gives

\[
 Y_0:=\|A\mathcal F(x_0)\|_X
 <3.139045\times10^{-6}.
 \tag{9}
\]

The test deliberately uses this norm product, without an additional evaluation of the preconditioned residual.

## Infinite operator enclosure

The derivative is evaluated at 512 points on \(\partial E_{6/5}\), with 96-node second-kind Gauss–Chebyshev quadrature and the product cutoff 48. The first 192 odd output coefficients are enclosed by the complex interval DFT. All omitted products, quadrature errors, DFT aliases and output coefficients use the analytic bounds from the residual certificate.

For derivative error bounds, extend the endpoint rectangle to radius

\[
 \varepsilon_b=10^{-3}.
 \tag{10}
\]

Interval inequalities verify that \(b(x-y)\) remains inside the previously certified domain \(2b_0E_{31/20}\) for \(x\in E_{13/10}\), \(y\in E_{3/2}\), throughout this rectangle. Each shifted Cauchy cut remains disjoint from \(E_{13/10}\). Cauchy's estimate therefore bounds derivatives of the analytic remainder and quadrature error by their uniform extension bounds divided by \(\varepsilon_b-r\).

There is no finite input cutoff in the conclusion. For every \(j\ge48\), the identity principal term is exact and the remaining column satisfies

\[
 \sup_{E_{13/10}}|K_j(b,x)|
 \le M_j:=5+\frac{B_*M_R(2j+1)}4,
 \tag{11}
\]

where \(B_*\) bounds \(|b|\) on the extension rectangle and \(M_R\) is the certified smooth-kernel bound. The constant five is half the sum of the absolute residues of the six subtracted poles. The smooth term uses \(|U_{2j}(y)|\le2j+1\) on the real interval.

For any odd function bounded by \(M\) on \(E_{R_o}\),

\[
 \sum_{k\ge0}|f_k|\rho^{2k}
 \le\frac{2M}{R_o\{1-(\rho/R_o)^2\}},\qquad R_o=13/10.
 \tag{12}
\]

The right side of (11), divided by \(\rho^{2j}\), decreases for \(j\ge48\). Thus (11)–(12) bound every unrepresented input column at once. Their contribution to the preconditioned defect is

\[
 Z_{\rm input\ tail}<0.012722.
 \tag{13}
\]

For the dependence of the endpoint column on the unknown density, the script also encloses the entire operator \(h\mapsto\sum_{j\ge1}h_j\partial_bK_j\). It obtains

\[
 \sup_b\left\|h\mapsto\sum_{j\ge1}h_j\partial_bK_j\right\|_{\ell^1_\rho\to Y}
 <8.311381.
 \tag{14}
\]

Consequently the additional endpoint-column error from the density displacement is less than

\[
 \|A\|\,8.311381\,r<0.000199.
 \tag{15}
\]

The tail control in (13) and the density dependence in (15) are both included in the final test.

## Failed contraction inequality

The computed bound for the full derivative defect on (2) is

\[
 Z:=\sup_{\|x-x_0\|_X\le r}\|I-A D\mathcal F(x)\|_{X\to X}
 \le13.450088.
 \tag{16}
\]

The endpoint column dominates (16). For comparison, the first two represented density-column bounds are approximately \(0.655565\) and \(0.375674\), and the unrepresented input bound is (13). These are upper bounds, not lower bounds on the true operator defect.

The Banach fixed-point conditions for \(x\mapsto x-A\mathcal F(x)\) would require \(Z<1\) and \(Y_0+Zr<r\). The actual enclosure gives

\[
 Y_0+Zr<1.376400\times10^{-4},\qquad r=10^{-5},
 \tag{17}
\]

so it does not prove either condition. With the current residual-image bound, the required derivative bound would be \(Z<0.6860955\).

The finite matrix is inverted at the midpoint of an endpoint-rectangle enclosure. The interval evaluation preserves a common endpoint rectangle but does not preserve its analytic correlation across different Fourier samples. Summing the resulting coefficient radii can greatly enlarge a weighted \(\ell^1\) bound. The removable cotangent derivative is also evaluated by subtracting its elementary terms. These are identifiable sources of interval overestimation. The present data do not quantify a sharper correlated bound, so neither observation repairs (16) by itself.

A concrete next closure would bound the endpoint column of \(I-A D\mathcal F\) in the same spaces using a centered analytic expansion in \(b-b_0\), retaining cancellations through the Fourier transform and bounding its remainder. This requires a new enclosure; it is not an inference from the small residual or the matrix condition number. No radius, block-size, parameter or precision sweep was performed.

## Consequence and boundary

The test specifies the remaining operator problem completely: the complex endpoint-plus-Chebyshev force map (1)–(3), its explicit preconditioner (7), and a contraction bound on the ball (2). The real transported energy-coercivity operator is a different object. Its positivity does not automatically supply an inverse in (1), particularly for a moving soft edge and a fixed analytic norm.

The successful residual and CDF transport certificates remain valid independently. If the ball (2) were later validated, its density correction would obey

\[
 \sup_{E_{6/5}}|A_{\rm true}-A_{\rm ref}|
 \le\frac{r}{1-(6/5)^{-2}}<3.273\times10^{-5},
 \qquad |b_{\rm true}-b_0|\le10^{-5},
 \tag{18}
\]

which lies inside the established transport perturbation allowance. Equation (18) is conditional because the current Newton test does not establish such a true solution. No exact equilibrium, nonzero core partition function, original-cycle dominance or pressure follows from this attempt.

The implementation is [the Newton enclosure script](finite-beta-one-cut-newton-enclosure-35.py), with [the complete result](finite-beta-one-cut-newton-enclosure-35.json). It ran once, on one thread, and ended normally with `passed: false`. The residual script was made importable to share its exact constants and analytic bounds; its completed certificate was not rerun.
