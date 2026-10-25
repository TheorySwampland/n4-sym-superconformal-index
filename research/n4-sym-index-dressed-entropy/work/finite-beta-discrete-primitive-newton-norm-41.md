# A cumulative-force norm for discrete microscopic Newton steps

Date: 2026-10-25. Pair-force antisymmetry gives a rank-uniform nonlinear estimate on the actual particle arrays when a microscopic displacement is measured by logarithmic pair increments. The output norm is the maximum force summed over a circular interval of mass labels. It retains cancellations that a maximum-force estimate does not see.

For a repeated frozen cell, the full nonzero-Bloch hypothesis gives a matching inverse in this norm: taking a discrete primitive of the forcing cancels the acoustic inverse pole. The resulting finite-ring Newton theorem has a radius independent of rank. The actual varying-cell nonlinear estimate is unconditional on an inverse, but an actual global inverse in this cumulative-force norm is not inferred from the frozen theorem. The new deductions await separate independent review.

## Actual geometry and the microscopic increment norm

Fix a stage and one of the guarded arrays constructed in the preceding batches, with its complete physical force and original regulator. Label particles in their circular mass order. Let

\[
m_{ij}=\min(|i-j|,N-|i-j|).
\tag{1}
\]

There is a convenient local logarithmic weight \(\Lambda_{ij}\ge1\). When the two labels lie in the same fixed endpoint neighborhood, including opposite sides of its wrapped seam, take

\[
\Lambda_{ij}
=1+\log\frac{N}{1+\max(j_i,j_j,m_{ij})},
\tag{2}
\]

where \(j_i,j_j\) are their distances in mass labels from that seam. Use \(\Lambda_{ij}=1\) for all remaining pairs. The fixed endpoint neighborhoods are chosen small and disjoint. Harmless fixed-stage factors in (2) are absorbed into the constants.

The endpoint chord estimates and compact-bulk cell clearance give

\[
\boxed{
\operatorname{dist}(r_i-r_j,\mathbb Z)
\ge c_M\frac{m_{ij}}{N\Lambda_{ij}}.
}
\tag{3}
\]

For pairs outside a common endpoint neighborhood, the compact-bulk or separated-chord bound supplies (3) with \(\Lambda=1\). Thus (3) is the local refinement of the previously established global logarithmic guard, not an assumption that every pair shares the minimum seam spacing.

For a displacement modulo common translation define

\[
\boxed{
\|w\|_{\mathcal I_N}
=\sup_{i\ne j}
\frac{N\Lambda_{ij}^{2}|w_i-w_j|}
{\log(2+m_{ij})}.
}
\tag{4}
\]

This is a microscopic space. A unit smooth macroscopic displacement generally has a growing norm in (4). The class is designed for optical and inner-lattice corrections whose anchored potentials grow at most logarithmically.

If \(\epsilon=\|w\|_{\mathcal I_N}\), (3) gives

\[
\|w\|_{\rm strain}\le C_M\epsilon,
\qquad
\|w\|_\infty\le C_M\epsilon\frac{\log(2+N)}N
\tag{5}
\]

after trace centering. The second bound follows by averaging the pair increments against the zero mean. For sufficiently small fixed \(\epsilon\), every nearest divisor is protected. The complete source tube is also preserved at large rank.

## Cumulative force

For a force vector with zero total sum, put

\[
\boxed{
\|f\|_{\mathcal P_N}
=\sup_{I\text{ circular interval}}
\left|\sum_{i\in I}f_i\right|.
}
\tag{6}
\]

Equivalently, if \(f_i=R_i-R_{i-1}\) on the periodic particle grid, this norm is the oscillation of a discrete primitive \(R\); in particular a primitive can be chosen with \(\|R\|_\infty\le\|f\|_{\mathcal P_N}\). The norm is not divided by \(N\).

A zero-mean color force supported on complete cells has a small norm in (6): if each cell sum vanishes, every interval contains only two incomplete boundary cells, so

\[
\|f\|_{\mathcal P_N}\le2l\|f\|_\infty.
\tag{7}
\]

Finite remainder sites can be included by their total absolute force. In contrast, a small scalar maximum force can have cumulative norm of order \(N\) times its maximum. No bound on (6) is inferred merely from the preceding maximum-force matching theorem.

## Actual nonlinear closure

Let

\[
Q_N(w)=f_N(r+w)-f_N(r)-J_Nw.
\tag{8}
\]

The complete force is pairwise odd. Its nonlinear pair remainder is therefore antisymmetric in \(i,j\). For any circular interval \(I\), the internal pairs cancel exactly:

\[
\sum_{i\in I}Q_{N,i}(w)
=\sum_{i\in I,\,j\notin I}q_{ij}(w).
\tag{9}
\]

For the nearest cotangent image, the exact rational remainder identity gives

\[
|q_{ij}(w)|
\le\frac{C}{N}
\frac{|w_i-w_j|^2}
{|r_i-r_j-n_{ij}|^3}
\le C_M\epsilon^2
\frac{\log^2(2+m_{ij})}{m_{ij}^{3}\Lambda_{ij}},
\tag{10}
\]

where \(n_{ij}\) is a nearest integer image. The denominator after displacement is comparable to the original one by (5). For a fixed label distance \(m\), at most \(2m\) pairs of a circular interval cross its two boundaries. Thus (9)–(10) imply

\[
\sum_{i\in I,j\notin I}|q_{ij}^{\rm nearest}(w)|
\le C_M\epsilon^2
\sum_{m\ge1}\frac{\log^2(2+m)}{m^2}
\le C_M\epsilon^2.
\tag{11}
\]

This is a cut-edge sum, not an absolute sum of all particle forces. The extra factor \(m\) is exactly compensated by the inverse-cube decay and the logarithmic increment bound.

All other cotangent images have a uniformly summable analytic second-derivative bound on the protected tube. The complete modular source has the same property, and the Gaussian is linear. Using (5), their total contribution across a cut is at most

\[
C_MN\|w\|_\infty^2
\le C_M\epsilon^2\frac{\log^2(2+N)}N
\le C_M\epsilon^2.
\tag{12}
\]

Every physical source mode is included in this bound by normal convergence. Consequently

\[
\boxed{
\|Q_N(w)\|_{\mathcal P_N}
\le C_M\|w\|_{\mathcal I_N}^{2}.
}
\tag{13}
\]

The same pair identity, polarized before the cut sum, gives

\[
\boxed{
\|Q_N(w)-Q_N(v)\|_{\mathcal P_N}
\le C_M
(\|w\|_{\mathcal I_N}+\|v\|_{\mathcal I_N})
\|w-v\|_{\mathcal I_N}.
}
\tag{14}
\]

The constants in (13)–(14) are independent of the rank at the selected stage. These are actual-array nonlinear estimates, including the exact finite remainder pattern and all integer images. They do not require a perfectly reflected seam grid.

## Frozen primitive inverse

Now freeze a regular cell of period \(l\), tangent \(a\ne0\), and the [complete coefficient-pencil symbol](finite-beta-quasipolynomial-bloch-pencil-38.md) \(J^{\rm fr}(\theta)\). Assume no nonzero-Bloch zero, exactly one translation zero at \(\theta=0\), and the nonzero universal acoustic slope. Repeat the cell on a reference ring of \(N=lK\) labels.

Let \(D(\theta)\) be the particle first-difference matrix in the cell Bloch basis:

\[
(D(\theta)R)_s=R_s-R_{s-1}\quad(1\le s<l),
\qquad
(D(\theta)R)_0=R_0-e^{-2\pi i\theta}R_{l-1}.
\tag{15}
\]

The physical frozen inverse applied to a primitive force is

\[
\widehat u(\theta)
=\frac{a^2}{N}
[J^{\rm fr}(\theta)]^{-1}D(\theta)\widehat R(\theta).
\tag{16}
\]

With \(P=l^{-1}\mathbf1\mathbf1^T\), one has \(PD(0)=0\), and \(PD(\theta)=O(\theta)\). The acoustic pole in \([J^{\rm fr}]^{-1}\) is therefore canceled. The multiplier

\[
M(\theta)=[J^{\rm fr}(\theta)]^{-1}D(\theta)
\tag{17}
\]

has bounded one-sided limits and bounded one-sided derivatives of fixed finite order at the acoustic point. It is smooth elsewhere, with constants depending on the actual frozen margin and cell conditioning.

Any jump of \(M\) at the acoustic point has range contained in the translation direction. The optical part has a common limit because its zero-frequency equation is solved by the fixed invertible optical cell matrix. Thus a difference of two output rows removes that jump.

The corresponding periodic convolution kernel has the decomposition of a bounded jump multiplier plus an absolutely summable remainder. Two integrations by parts give a remainder bounded by \(C/(1+|c|)^2\). The jump part is the discrete Hilbert kernel, bounded by \(C/(1+\operatorname{dist}(c,K\mathbb Z))\), with first differences bounded by the corresponding inverse-square sequence. Hence its shifted difference obeys

\[
\sum_c|K(c+h)-K(c)|\le C\log(2+|h|),
\tag{18}
\]

while a difference of two output rows has kernel \(\ell^1\) norm bounded by \(C\). The finitely sampled zero-frequency choice changes only the common translation term, which disappears from pair increments. The same kernel bounds follow by periodic aliasing of the inverse-square remainder and principal-value aliasing of the jump kernel, uniformly in \(K\).

Combining (16)–(18), and fixing the common translation by zero trace,

\[
\boxed{
|u_i-u_j|
\le C_{l,\lambda}\frac{|a|^2}{N}
\log(2+m_{ij})\,\|f\|_{\mathcal P_N}.
}
\tag{19}
\]

Thus the frozen inverse maps cumulative force to the logarithmic increment scale, uniformly in rank. Its constant retains the Bloch margin; ordinary cell nondegeneracy alone is not substituted for the full symbol assumption.

## Frozen nonlinear consequence and actual scope

For the frozen reference model use

\[
\|u\|_{\mathcal I_N^{\rm fr}}
=\sup_{i\ne j}
\frac{N|u_i-u_j|}{|a|^2\log(2+m_{ij})}.
\tag{20}
\]

The same cut-edge proof, now with gaps of size \(|a|m/N\), gives

\[
\|Q_N^{\rm fr}(u)-Q_N^{\rm fr}(v)\|_{\mathcal P_N}
\le C_{l,\lambda}|a|
(\|u\|_{\mathcal I_N^{\rm fr}}+\|v\|_{\mathcal I_N^{\rm fr}})
\|u-v\|_{\mathcal I_N^{\rm fr}}.
\tag{21}
\]

Here the reference force is the periodized rational force at the chosen tangent, with its constant cell forcing included so that the base cell is stationary. Equation (21) is not an assertion that a complex tangent changes the physical cotangent period of the actual array.

Equations (19) and (21) give an exact finite-ring contraction for sufficiently small cumulative residual, with a threshold depending on the selected cell and \(|a|\), but independent of \(N\). For a bounded-primitive optical or local defect forcing, the physical endpoint factor \(|a|\asymp1/\log N\) improves the nonlinear small parameter. The normalized microscopic coordinate size alone would not reveal this improvement.

For the actual varying array, (13)–(14) are already proved, but (19) has only been established here for a frozen repeated cell. Extending the primitive inverse through changing cells, the acoustic coarse sector, and seam joins is a separate operator problem. The [finite inner inverse](finite-beta-inner-seam-primitive-inverse-41.md) supplies an actual Dirichlet component for supported \(\ell^1\) forcing. Its nonlinear condition is verified on every bounded-force array for \(R=o(\log N/\log\log N)\), and on optical-only joined arrays over the exact coarse contour for \(R=o((\log N)^2/(\log\log N)^3)\), including \(R=(\log N)^{3/2}\). In the second case the inverse-label anomaly is summed in \(\ell^1\), avoiding an unproved acoustic maximum-rate upgrade. These are exact supported solves with their exterior force retained; the theorem does not claim an actual global bounded-primitive inverse.

The [discrete optical-defect calculation](finite-beta-discrete-seam-optical-defect-41.md) explains why this microscopic channel is needed: an optical spike has vanishing relative strain and cumulative quadratic force, yet its scalar log-squared annular force norm diverges even after exact seam elimination. The scalar Dini norm must therefore be attached to the acoustic cell component, with optical and inner defects retained separately.

At the continuum level, arbitrary physical forcing transfer is now handled by the [native mass inverse](finite-beta-native-contour-mass-inverse-41.md) and [native Dini contraction](finite-beta-native-contour-dini-newton-41.md). Those results do not identify a finite particle residual with a small continuum force. A complete finite-rank construction must still assemble an actual inverse across the acoustic-Dini, optical, and inner-defect components and show that the matched residual is small in that combined norm. Neither small maximum force nor slow stage growth implies the missing estimate. No global exact critical array is asserted here.
