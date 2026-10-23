# All-rank maximum-force matching

Date: 2026-10-23. The coarse-corrected optical construction now admits seam corrections for which the complete maximum particle force tends to zero along every sufficiently large integer rank. The construction retains the original physical regulator, all modular modes, exact trace zero, a thin triangular limit, and vector-divisor clearance \(N^{-1-o(1)}\).

This is an approximate-stationarity theorem in maximum norm. It does not prove a global inverse, an exact critical point, or incidence with the original signed gauge cycle. A separate theorem solves the growing seam block exactly while holding its exterior fixed; its exterior backreaction is not silently included in the maximum-force conclusion here. The new deductions await separate independent review.

The proof combines the [outer optical estimate](finite-beta-uniform-outer-optical-force-36.md), [uniform optical seam match](finite-beta-growing-seam-optical-matching-36.md), [phase-dependent acoustic correction](finite-beta-phase-seam-max-correction-36.md), and [uniform quantile quadrature](finite-beta-uniform-seam-quadrature-36.md).

## Fixed-stage theorem

Fix \(M\ge8\), and choose the positive coarse contour detour from the [cell-continuation theorem](finite-beta-varying-coupling-cell-continuation-35.md), with complete conditional averaged force bounded by \(\zeta>0\). Keep its selected rational cell families and their original \(\delta_N\) dependence. Use the mass offset

\[
u_i=\frac{i+1/(2M)}N.
\tag{1}
\]

At every seam the signed indices belong to one of finitely many lattices \(\mathbb Z+\nu\), with \(\operatorname{dist}(\nu,\mathbb Z)\ge1/(2M)\). The color words and integer remainders likewise form a finite set at fixed stage.

There are actual configurations \(r^{(M,N)}\), defined for every sufficiently large integer \(N\), such that

\[
\boxed{
\limsup_{N\to\infty}\max_i
|f_{N,i}(r^{(M,N)})|\le\zeta.
}
\tag{2}
\]

They satisfy exact trace zero and, for constants depending on this fixed stage and detour,

\[
\begin{gathered}
\max_i|\operatorname{Im}r_i^{(M,N)}|
\le\frac2{M^2}+N^{-1+o(1)},\\
\min_{i\ne j,\,m\in\mathbb Z}
|r_i^{(M,N)}-r_j^{(M,N)}-m|
\ge\frac{c_M}{N[1+M^{-1}\log N]}.
\end{gathered}
\tag{3}
\]

Their empirical law converges to the chosen corrected coarse law. The constants in (2)–(3) are not asserted to be uniform in \(M\).

## Outer array and optical join

Start with the outer array using the exact analytic pullback placement in fixed endpoint neighborhoods, as described in the outer estimate. Use its original center-linearized placement in the compact interior, with a smooth transition between the two. The physical force and regulator are unchanged by this choice of approximate coordinates.

Put \(K=N/M\), which need not be an integer. Fix, for example, \(B=6\), and let

\[
J_N=\frac{K}{\log^6K}.
\tag{4}
\]

Apply the optical seam construction on \(|a|\le2J_N\) at every seam, leaving the outer array unchanged beyond that window. The construction uses the exact weak cell displacement \(Q(\lambda)\), its linear derivative \(U\), and the infinite optical join \(V\), with

\[
AV=2\pi i c,
\qquad
(AV)_a=2\sum_{b\ne a}\frac{V_a-V_b}{(a-b)^2}.
\tag{5}
\]

The forcing \(c\) consists of the two periodic zero-mean color words and finitely many exceptional remainder sites. Its bounded primitive gives the required joined solution. The common logarithmic tail of \(V-U\) permits the cutoff to the chosen bulk translation gauge.

All local optical coefficients are computed from the actual detoured coarse law. In particular the physical scales obey

\[
\lambda_a=N s_a\mathfrak a_a,
\qquad
\mathfrak a_a=1+\frac{\omega_a}{2\pi i}.
\tag{6}
\]

This identity is retained even though the detour can change \(\mathfrak a_a\). The universal endpoint coefficient obtained for the exact coarse contour is not substituted for it.

Let \(r^{\mathrm{opt}}\) denote the resulting trace-centered array. The optical theorem gives, uniformly throughout the seam windows,

\[
f_{N,a}(r^{\mathrm{opt}})
=\Delta_{N,\nu}^{\mathrm{quantile}}(a)
+\overline f_{M,N}(a)+o_M(1),
\tag{7}
\]

where the error is uniform in the finite set of phases, words, and remainders, and
\(\|\overline f_{M,N}\|_\infty\le\zeta\). Its quantitative optical error is bounded by

\[
C_M\left[
\frac{(\log\log K)^2}{\log K}
+\frac{\log^8K}{K}
\right].
\tag{8}
\]

Outside those windows, the outer estimate and \(J_N\to\infty\) give the same bound \(\zeta+o_M(1)\), except for the scalar quadrature term that is already small there. The optical displacement has vanishing relative strain in the endpoint windows, so the vector guard survives.

## Acoustic correction

For each phase \(\nu\), the acoustic note constructs an anchored profile \(h_\nu\) satisfying

\[
\mathcal L h_\nu=-H_\nu,
\qquad
(\mathcal L h)_a=\sum_{b\ne a}\frac{h_a-h_b}{(a-b)^2},
\tag{9}
\]

where \(H_\nu\) is the actual shifted-lattice endpoint anomaly. Its growth is at most logarithmic:

\[
h_\nu(a)
=(1/2-\nu)\log|a|
-\frac14\operatorname{sgn}(a)+C_\nu+o(1).
\tag{10}
\]

At each seam, choose the physical spacing scale \(s_{N,M}\) used in that note, and write \(C_M^{\rm end}=-i\pi/\gamma_M\) for the endpoint coefficient of the unchanged coarse contour. With a fixed smooth cutoff \(\chi\), equal to one on \([-1,1]\) and zero outside \([-2,2]\), add

\[
\delta r_a^{\rm ac}
=\frac{N s_{N,M}^2}{C_M^{\rm end}}
\chi(a/R)h_\nu(a).
\tag{11}
\]

The actual coefficient \(\gamma_M\) retains its \(\delta_N\) dependence. Equation (9) is equivalent to \(Ah_\nu=-2H_\nu\), matching the normalization in (5). Finally recenter the trace.

For each fixed \(R\), the acoustic theorem and the uniform quadrature bound give a complete scalar residual bounded by

\[
e_{M,N}(R)+C_M\frac{\log^2(2+R)}R,
\qquad e_{M,N}(R)\longrightarrow0
\quad(N\to\infty).
\tag{12}
\]

This estimate transfers from the quantile array to \(r^{\mathrm{opt}}\). On the finitely many labels \(|a|\le4R\), the optical relative gap strain tends to zero, so the acoustic linearized limit is unchanged; the mixed and quadratic errors enter \(e_{M,N}(R)\). Outside that window, the protected chord and compact support of (11) bound its force contribution by \(C_MR\log(2+R)/a^2\). This is within the cutoff error in (12). The complete smooth-source increment tends to zero uniformly because (11) has size \(O_M(\log(2+R)/(N\log^2N))\) at fixed \(R\).

Combining (7)–(12), and including the outer estimate, therefore gives

\[
\boxed{
\max_i|f_{N,i}|
\le\zeta+\widetilde e_{M,N}(R)
+C_M\frac{\log^2(2+R)}R,
\qquad
\widetilde e_{M,N}(R)\to0
\text{ for every fixed }R.
}
\tag{13}
\]

No unproved uniform interchange of \(N\) and \(R\) is used here.

## Diagonal window

Choose \(R=R_M(N)\) tending to infinity sufficiently slowly that

\[
R_M(N)\le(\log N)^{1/4},
\qquad
\widetilde e_{M,N}(R_M(N))\le R_M(N)^{-1}.
\tag{14}
\]

This is possible by the fixed-radius convergence in (13), uniformly over the finite phase and remainder catalog. A piecewise constant choice made at successively larger rank thresholds works for all integer ranks, rather than for a selected subsequence. Equations (13)–(14) prove (2).

The optical relative strain tends to zero by its growing-window theorem. The additional acoustic displacement has maximum size

\[
O_M\!\left(
\frac{\log(2+R_M(N))}{N\log^2N}
\right),
\]

which is smaller than the fixed-stage vector guard. Its trace centering does not change pair differences. The height and transport contributions tend to zero at microscopic scale, proving (3) and the coarse empirical limit.

## All-rank triangular sequence

Choose any tolerances \(\zeta_M\downarrow0\), and carry out the fixed-stage construction above. Every stage has a finite starting rank, finite geometric constants, and an eventual maximum-force bound approaching \(\zeta_M\). A second sufficiently slow diagonal stage function \(M=M(N)\to\infty\) consequently gives actual configurations at every sufficiently large integer rank with

\[
\boxed{
\begin{aligned}
&\sum_i r_i^{(N)}=0,
&&\max_i|f_{N,i}(r^{(N)})|\longrightarrow0,\\
&\max_i|\operatorname{Im}r_i^{(N)}|\longrightarrow0,
&&\mu_N\Longrightarrow(1-|r|)\mathbf1_{[-1,1]}\,dr,\\
&\min_{i\ne j,\,m\in\mathbb Z}|r_i^{(N)}-r_j^{(N)}-m|
\ge N^{-1-o(1)}.
\end{aligned}
}
\tag{15}
\]

The thresholds may also enforce that every previously chosen stage constant is \(N^{o(1)}\). This explains the last bound without asserting a uniform-in-stage estimate. The complete force in (15) always uses the original \(\delta_N\), including every modular mode.

## Relation to the seam inverse

The [phase-rotated seam-block theorem](finite-beta-phase-seam-dirichlet-inverse-36.md) applies to these joined configurations on any sufficiently slow growing seam window of radius at most \((\log N)^{1/4}\). It gives

\[
\|J_{II}^{-1}\|_{\infty\to\infty}
\le C_M\frac{R_M(N)}{N\log^2N}.
\tag{16}
\]

The complete residual is bounded by (13), so that theorem's Newton hypothesis is fulfilled at fixed stage. All seam equations can therefore be solved exactly with the exterior coordinates held fixed, at a displacement smaller than the vector guard.

This partial criticality does not replace (15): the resulting exterior-force change has only the stated bound \(O_M(R_M(N)g_N)\), where \(g_N\) is the pre-Newton seam residual, and it need not vanish under the estimates currently proved. The global bulk complement and its Schur coupling to the seam block remain uncontrolled. Exact all-rank criticality and participation in the original signed cycle remain open.
