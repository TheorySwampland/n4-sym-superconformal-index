# Cleared contour core

Date: 2026-10-20. A signed compact core can be estimated on a displaced interval together with both of its endpoint curtains, even when the strip between this path and the original interval contains light poles. Finite pole clearing makes every analytic bulk moment identical to its original-interval moment. Only \(O(f)\) boundary rows retain the uncleared displaced path. The low-Fourier source cost consequently remains \(O(f)X\), while the direct roof-and-curtain expansion has the quadratic endpoint degree \(\lceil m^2/2\rceil\). These statements require uniform pole clearance on the actual path, rather than in the crossed strip. They do not establish that clearance at a mixed external endpoint contact or justify an arbitrary two-sided broad exceptional contour after Fourier inversion. The deduction has not undergone a separate review.

The finite-matrix proof and the original real Fourier lift are [compact light core](squashed-geronimus.md). The endpoint cluster integral is [quadratic endpoint Fourier tail](double-scalar-quadratic-endpoint-tail.md). The actual product-current reassembly and its continued inverse-node loops are [mixed branch reassembly](double-scalar-mixed-branch-reassembly.md). The argument below supplies a core estimate for that construction when its explicit contour guards hold.

## Same-endpoint path

Use the scaled real coordinate \(u\), the physical coordinate \(x=\zeta u\), and
\[
\zeta=e^{-i\theta},\qquad
\theta\in\Theta\Subset(0,\pi/2),\qquad
I=[-R_-,R_+],\qquad
m\asymp M,\qquad m\ge2.
\tag{1}
\]
Write \(A=I\), with its orientation from left to right. For a fixed small \(a>0\), a real Fourier parameter \(\ell\), and \(\sigma=\operatorname{sgn}\ell\), let
\[
\begin{aligned}
C_\sigma&=I-i\sigma a,\\
E_{\pm,\sigma}&=\{\pm R_\pm-i\sigma t:0\le t\le a\},\\
B_\sigma&=E_{-,\sigma}+C_\sigma-E_{+,\sigma}.
\end{aligned}
\tag{2}
\]
The notation \(-R_-\) is used at the left endpoint. Both \(E_{\pm,\sigma}\) are directed from the real endpoint to the shifted one, while \(C_\sigma\) is directed from left to right. At \(\ell=0\), either sign may be selected. Thus
\[
\partial B_\sigma=\partial A,\qquad
\left|e^{-\pi i\ell u}\right|\le1\quad(u\in B_\sigma).
\tag{3}
\]
The endpoint curtains are part of the core path throughout.

Let
\[
W(x)=\prod_{e=1}^{f}\Psi_b(\mu_e+\varepsilon_ex),
\qquad \varepsilon_e\in\{+1,-1\},
\tag{4}
\]
with the same \(\Psi_b\), period neighborhood, analytic field \(g(z)+k(w)\), and field norms \(F,G,X=F+G\) as in the compact light-core theorem. The tangential mass displacements are \(a_e\). Their normal parts range over a fixed compact set. Unlike the original positive-strip hypothesis, light poles may lie between \(A\) and \(B_\sigma\).

The following guards are needed for each sign actually used.

* \(W\) has no pole on a fixed neighborhood of the actual path \(\zeta B_\sigma\), with a lower bound on the scaled pole distance independent of the scalar regulators. The contour may enclose poles. This condition includes both endpoint curtains.
* A fixed number \(L_0\) of gamma layers clears every pole in the strip between \(\zeta A\) and \(\zeta B_\sigma\), and in the enlarged saddle box required at the chosen fixed Fourier threshold. The constant \(L_0\) is independent of \(f,m,M\), the tangential displacements, and the scalar regulators.
* The actual analytic numerator \(V\), the source fields, and their neighborhoods contain the paths, crossed strips, and enlarged saddle box required below. Their widths are those of the original physical source.

The second guard follows from the usual period-normal pole count when the path height and the mass-normal range are fixed: the pole equation bounds the two nonnegative lattice indices by a fixed constant. This bound is independent of the long tangential interval. It is the first guard that can fail when an external node meets an endpoint curtain.

Choose the two clearing polynomials \(P_+,P_-\) exactly as in Geronimus (10), enlarging their fixed clearing length if the crossed strip requires it. Set
\[
H(x)=P_+(e^{2\pi bx})P_-(e^{-2\pi bx})W(x),\qquad
d=\deg P_++\deg P_-=L_0f.
\tag{5}
\]
Their constant terms are one. The shift identity proves that \(H\) is holomorphic on the crossed strip and enlarged saddle box, including at coalescing masses and periods.

Let
\[
B_*=
C\sum_{e=1}^{f}(1+|a_e|^2)+B_V,
\qquad B_V\ge0,
\tag{6}
\]
where \(B_V\) is the inherited analytic-numerator allowance. The same gamma shift and quadratic asymptotics as in the original theorem give
\[
\begin{aligned}
|HV|&\le e^{B_*}\quad\text{on the enlarged fixed saddle box},\\
|WV|,\ |HV|
&\le
\exp[B_*+Cf|\Re u|^2+Cd|\Re u|]
\quad\text{on the required actual paths}.
\end{aligned}
\tag{7}
\]
Fixed-height contributions are included in \(B_*\) by enlarging \(C\). The uncleared bound in (7) uses the boundary pole guard. No bound for uncleared \(W\) in the pole-containing interior of the strip is asserted.

## Exact analytic moment

For the retained rank \(m\), put \(\rho_j=(m+1-2j)/2\). At fixed real \(\ell\), use \(L=\zeta^{-1}\ell\) and form the actual moment matrix
\[
\mathsf X^{B}_{jk}(L)=
\int_{\zeta B_\sigma}
e^{-\pi iMx^2-\pi iLx}
W(x)V(x)e^{g(z)+k(w)}
e^{2\pi(b\rho_j+b^{-1}\rho_k)x}\,dx.
\tag{8}
\]
Andréief applies to this signed path, including its curtains. Multiplication by \(P_+\) and \(P_-\) is the same finite row operation as on the original interval. Consequently
\[
T_-T_+\mathsf X^B=\mathsf Y^B+\mathsf E^B,\qquad
\det\mathsf X^B=\det(\mathsf Y^B+\mathsf E^B),\qquad
\operatorname{rank}\mathsf E^B\le d.
\tag{9}
\]
More precisely, the correction is supported in the first \(d_+\) and last \(d_-\) rows. Both triangular determinants are exactly one. No inverse moment matrix or inverse clearing polynomial is used.

Every entry of \(\mathsf Y^B\) has \(W\) replaced by \(H\). Its complete integrand is holomorphic in the crossed strip. The paths have the same endpoints, so Cauchy's theorem gives the exact matrix identity
\[
\boxed{\mathsf Y^B(L)=\mathsf Y^A(L).}
\tag{10}
\]
This holds for all extended moment indices and the actual fields. It also holds with every admissible analytic numerator retained. The large core therefore uses the original analytic compact symbol without any common displacement estimate. In particular, estimating a displaced Gaussian separately by \(e^{CM^2}\) is unnecessary in the low-Fourier argument.

Only the \(d=O(f)\) boundary rows in (9) involve the uncleared path. On its horizontal part and endpoint curtains, (3), (7), and \(f/M\) sufficiently small give the usual Gaussian majorant
\[
e^{B_*+X+CM}
e^{-cM(\Re u)^2+CM|\Re u|}.
\tag{11}
\]
The required extended indices still lie between \(1-d_+\) and \(m+d_-\). Horizontal integration and the fixed-height endpoint integrals give a bound \(CM^{-1/2}e^{B_*+CM+X}\) after enlarging \(C\). The factor \(\sqrt m\) in a row norm is harmless because \(m\asymp M\).

For a fixed Fourier threshold \(|\ell|\le\Lambda M\), stripping the original low-Fourier Gaussian and row/column factors costs at most \(e^{C_\Lambda M}\) per boundary row. Hence
\[
\|\widehat{\mathsf E}^B_{j\bullet}\|_2
\le e^{B_*+C_\Lambda M+X}.
\tag{12}
\]
The threshold is fixed before the local saddle box and the source-width reserve, as in the original theorem.

## Signed low-Fourier bound

Let \(U_{m,M,B_\sigma}^{L}\) denote the product-path core with \(1/m!\), both vector Vandermondes, the Gaussian, and the complete integrand in (8). Combining (10), the original analytic-symbol exterior estimate, and the \(d\) rows in (12) yields
\[
\boxed{
\begin{aligned}
\frac{|U_{m,M,B_\sigma}^{\zeta^{-1}\ell}|}
{|Z_{U,M,b}^{\infty}|}
\le{}&
\exp\!\left[-\frac{\pi m}{4M}\sin(2\theta)\ell^2\right]\\
&\times
\exp\!\left[
mB_*+C\delta_b M|m-M|+C|m-M|
C_\Lambda Mf
C(1+F^2+G^2)+CfX
\right],
\end{aligned}
}
\tag{13}
\]
for \(|\ell|\le\Lambda M\). Constants may depend on the fixed path guard and fixed \(\Lambda\). The subset sum over the boundary rows is at most \(2^d\), already included in \(C_\Lambda Mf\).

Equation (13) has the original Gaussian Fourier factor. Its low-Fourier integral has the same bounded normalization as Geronimus (25). The deterministic light cost is still linear in \(m\sum_e(1+|a_e|^2)\), and the field coefficient is \(O(f)\), rather than \(O(m)\).

This conclusion does not require \(W\) to be holomorphic between the two paths. Poles there are precisely why the original and displaced **uncleared** moments can differ. Finite clearing confines that difference to the displayed finite boundary-row correction.

## Direct quadratic curtain tail

For high \(|\ell|\), use \(B_\sigma^m\) directly. No additional deformation through its interior is needed. A product term has \(s\) horizontal coordinates, \(k\) left-curtain coordinates, and \(l\) right-curtain coordinates, with
\[
s+k+l=m.
\tag{14}
\]
The FI factor supplies \(e^{-\pi a|\ell|s}\) on the roof and \(e^{-\pi|\ell|\sum t_i}\) on the curtains. Two coordinates on the same curtain retain the exact double vector zero
\[
\left|
2\sinh[\pi b\zeta(-i\sigma(t_i-t_j))]
\,2\sinh[\pi\zeta(-i\sigma(t_i-t_j))/b]
\right|
\le C|t_i-t_j|^2.
\tag{15}
\]
The physical Gaussian and light/source bounds on the actual boundary give, at fixed original source fields,
\[
|H_m(u)|\le
\exp[mB_*+mX+CMm]\,
\exp[-cM\sum_i(\Re u_i)^2].
\tag{16}
\]
Here \(H_m\) includes the Gaussian and actual one-body factors, but not the two vector Vandermondes. Completing the remaining vector growth against the Gaussian costs \(CM^2\) when \(m\asymp M\); horizontal integration then costs at most \(C/\sqrt M\) per coordinate. These constants are independent of the interval length and temperature when \(a\) is fixed in scaled coordinates and the boundary guards are uniform.

The original \(1/m!\) cancels the contour-assignment multinomial. For a curtain group of size \(j\), the exact integral is
\[
\int_{[0,\infty)^j}e^{-\lambda\sum t_i}\Delta(t)^2\,d^jt
=j!\prod_{r=0}^{j-1}(r!)^2\lambda^{-j^2}.
\tag{17}
\]
Thus the normalized product-path core obeys
\[
\frac{|U_{m,M,B_\sigma}^{\zeta^{-1}\ell}|}
{|Z_{U,M,b}^{\infty}|}
\le
e^{mB_*+mX+CM^2}
\sum_{s+k+l=m}
\frac{C^s}{s!}e^{-\pi a|\ell|s}
\frac{
\prod_{r=0}^{k-1}(r!)^2
\prod_{r=0}^{l-1}(r!)^2
}{(\pi|\ell|)^{k^2+l^2}}.
\tag{18}
\]
All terms, including the all-curtain term, are retained.

Set \(K_m=\lceil m^2/2\rceil\). The elementary inequalities
\[
k^2+l^2\ge K_{m-s},\qquad
K_m-K_{m-s}\le ms,\qquad
\prod_{r=0}^{j-1}(r!)^2\le m^{j^2}
\tag{19}
\]
turn (18) into
\[
\boxed{
\frac{|U_{m,M,B_\sigma}^{\zeta^{-1}\ell}|}
{|Z_{U,M,b}^{\infty}|}
\le
\exp[mB_*+mX+CM^2]
\left(\frac{CM}{|\ell|}\right)^{K_m},
\qquad |\ell|\ge CM.
}
\tag{20}
\]
The proof uses only the boundary amplitude (16), because \(B_\sigma\) already is the required roof-and-curtain path. It therefore tolerates the first-layer poles enclosed between \(A\) and \(B_\sigma\). The missing endpoint guard cannot be replaced by this observation: a pole **on a curtain** invalidates (16).

The original Gaussian source expectation absorbs \(mX\) into \(CM^2\) in this high-Fourier estimate. A fixed sufficiently large cutoff \(\Lambda M\) then makes the integral outside that cutoff at most \(e^{mB_*-cM^2}\), with any prescribed fixed quadratic loss after increasing \(\Lambda\). The deterministic allowance \(mB_*\) remains explicit and does not determine the cutoff.

## Original source and exceptional current

Start from the exact physical modular factorization on the original real trace. Retain its affine scalar and contact once, and use the same real Fourier extension as the compact theorem. Decouple the original quadratic source before the finite current reassembly or any row exposure. If \(q=O(D)\) original slots become exceptional and \(f=O(D)\), their actual field values add \(qX\) to (13); Gaussian integration consequently costs
\[
C\bigl(1+(f+q)^2\epsilon_\beta\bigr).
\tag{21}
\]
No new rank-\(m\) source is constructed. Analytic monomials, affine factors, and heavy numerators left by the physical factorization remain in the integrand with their original bounds.

The same argument admits the collective-moment probes used in [collective core filter](double-scalar-collective-core-filter.md). On a compact physical configuration with only \(O(D)\) exceptional slots, the original filter has its uniform complex plateau bound. Its low-Fourier estimate follows from (13) with the same analytic probes, and its high-Fourier estimate follows by inserting that pointwise plateau bound in (16). Thus the degree of the original filter introduces no additional loss. The filter-removal difference retains its exponentially small factor on the stated physical tube.

For Fourier inversion in the presence of an exceptional contour, a useful explicit sufficient condition is an actual raw-current estimate of the form
\[
\mathfrak A_{\rm raw}(\ell)
\le
e^{A_{\rm raw}+C\Gamma M}
(1+|\ell|/M)^P,
\qquad
\Gamma=O(D),\qquad P\le\vartheta K_m-2,\quad\vartheta<1.
\tag{22}
\]
This must include the raw FI phases, all true coefficients, and the actual full exceptional kernel. Combining (20) and (22), and setting \(t=|\ell|/M\), gives a tail bounded by
\[
\exp[mB_*+A_{\rm raw}+C\Gamma M+CM^2]\,
C^{K_m}2^P
\frac{M\Lambda^{P-K_m+1}}{K_m-P-1}.
\tag{23}
\]
A fixed sufficiently large \(\Lambda\) absorbs the \(CM^2\) term and leaves a quadratic loss. No \(P\log M\) appears. This permits \(P=O(D^2)\) when \(D/M\) is sufficiently small.

The original finite \(A/B_\sigma\) polynomial has every raw path on the damping side of the real FI phase. That fact removes exponential raw FI growth, but it does not bound its mixed pole denominators. Those still require the actual joint pole geometry. Conversely, a two-sided broad raw loop may have
\[
|e^{-\pi i\ell\sum u_{\rm raw}}|
\asymp e^{c q|\ell|},
\tag{24}
\]
in scaled coordinates. Such growth cannot be absorbed by the polynomial all-curtain tail (20), regardless of how large \(m\) is. An unweighted broad-kernel estimate therefore does not establish (22). One must retain a convergent grouped Fourier prescription, prove an exact trace-compatible completion, or construct Fourier-dependent contours whose full FI growth and pole cost satisfy (22).

For the explicit coherent outward stems of mixed branch reassembly, the forward and continued inverse loop sum is exactly \(\Gamma_{\rm out}-2\Gamma_x\), with a uniform temperature-scale boundary separation and only \(O(D)\) exceptional slots. This is a completed local continuation branch. Matching the actual inherited mean current to those stems, including external side chains and all cut intersections, is a separate remaining requirement. The estimate here does not remove that requirement or the FI qualification (24).

## Scope

The signed low-Fourier estimate (13) and direct high-Fourier estimate (20) extend the compact core proof to a same-endpoint displaced path with poles in its interior strip. Their mechanism is exact: cleared bulk moments return to the original interval, only \(O(f)\) uncleared boundary rows remain, and the two vector zeros supply the quadratic curtain degree. The physical source and filter can be retained with their original sparse allowances.

The remaining input is a completed exceptional current whose actual contour has the stated boundary pole guards and whose raw Fourier growth satisfies (22), together with an equality to the inherited mean-current class. Endpoint pole contacts, opposite-side continued nodes, and omitted external connector chains cannot be inferred away from the finite capture count.
