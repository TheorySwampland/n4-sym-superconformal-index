# Exact critical arrays under the physical-path Bloch condition

Date: 2026-10-25. The actual discrete inverse and nonlinear correction now close at each fixed coarse stage, conditional on the full Bloch condition along its exact physical cell path. The conclusion holds for every sufficiently large integer rank, retains the original regulator and complete source, and does not require a separate acoustic, optical, or inner coupling hypothesis. The deduction awaits separate independent review. Original-cycle incidence remains a separate question.

## Spectral hypothesis

Fix a stage \(M\) and the exact corrected coarse contour, with its selected closed, guarded cell families and finite catalog of integer remainder patterns. Keep the original regulator \(\delta_N=\beta/N^2\). On each compact part of every actual physical coupling path assume:

* The frozen symbol \(J^{\mathrm{fr}}(t,\theta)\) is invertible for every \(0<\theta<1\).
* At \(\theta=0\), its only kernel is common translation and its optical block is invertible.
* The translation eigenvalue has the established nonzero linear acoustic coefficient.

The hypothesis concerns the actual selected path and every Bloch frequency. Cell nondegeneracy or a half-frequency certificate alone does not imply it. The logarithmic endpoint is controlled directly by its weak-cell geometry; no additional endpoint spectral hypothesis is inserted. All constants below may depend on the fixed stage, cell conditioning, and the actual spectral margin.

## Fixed-stage theorem

Let \(r_N^{\mathrm{opt}}\) be the trace-zero optical-only joined array on the exact coarse contour. Let \(g_i\) be its adjacent folded gap with the appropriate short integer lift, and put \(a_i=Ng_i\). Use unnormalized norms
\[
X_N(w)=\left(\sum_i\left|\frac{w_{i+1}-w_i}{g_i}\right|^2\right)^{1/2},
\qquad
Y_N(f)=\left(\sum_i|a_i f_i|^2\right)^{1/2}.
\tag{1}
\]

There are fixed-stage constants \(C_M,A_M,N_M\) such that, for every integer \(N\ge N_M\), a trace-zero correction \(w_N\) satisfies
\[
\boxed{
F_N(r_N^{\mathrm{opt}}+w_N)=0,\qquad
X_N(w_N)\le C_M\left[
\frac{(\log\log N)^2}{\log N}
+\frac{(\log N)^{A_M}}{\sqrt N}
\right]\longrightarrow0.
}
\tag{2}
\]
The correction is unique in a sufficiently small fixed \(X_N\)-ball. It obeys
\[
\|w_N\|_\infty\le \frac{C_M}{\sqrt N}X_N(w_N),\qquad
\sup_{i\ne j}\frac{|w_{N,i}-w_{N,j}|}
{\operatorname{dist}(r_{N,i}^{\mathrm{opt}}-r_{N,j}^{\mathrm{opt}},\mathbb Z)}
\le C_MX_N(w_N).
\tag{3}
\]
Thus the existing divisor guard survives with a relative factor tending to one, and the empirical coarse limit is unchanged. There is no divisibility subsequence.

## Proof chain

The [actual weighted inverse](finite-beta-actual-weighted-strain-inverse-42.md) proves
\[
X_N(J_N^{-1}f)\le B_MY_N(f),\qquad \sum_i f_i=0,
\tag{4}
\]
uniformly in rank. Its endpoint proof expresses weighted force in adjacent strains and compares the resulting kernel with the uniform-lattice multiplier. The comparison has a small operator norm by ordinary Schur bounds at comparable label scales and weighted Schur bounds at separated scales. The [slow background split](finite-beta-slow-background-optical-split-42.md) puts the common logarithmic join displacement into that background and leaves a bounded small optical position perturbation.

On the compact bulk, the [weighted Gårding proof](finite-beta-bulk-weighted-garding-42.md) uses all Bloch frequencies. Its variable row symbol splits into a Hilbert kernel and a summable remainder; the curvature error becomes an integrable strain kernel after telescoping displacement differences. Endpoint and bulk localization give
\[
X_N(u)\le C_M[Y_N(J_Nu)+\|u\|_2].
\tag{5}
\]
If (4) failed, the mass interpolants of \(\sqrt N\,u_N\) would be bounded in \(H^1\) and compact in \(C^0\). The symmetric pair form passes to the native weak equation: near-pair terms are bounded by \(C_M\sqrt\eta[1+\log(1/\eta)]^2\), and far-pair terms pass by ordinary cell quadrature. Native weak injectivity then removes the lower-order term in (5). This is an actual-array argument, with the full source and finite remainder pattern retained.

The [weighted residual and nonlinear estimate](finite-beta-weighted-strain-residual-42.md) supplies
\[
\begin{aligned}
\epsilon_N:=Y_N(F_N(r_N^{\mathrm{opt}}))
&\le C_M\frac{(\log\log N)^2}{\log N}
+\frac{C_M(\log N)^{A_M}}{\sqrt N},\\
Y_N(Q_N(w)-Q_N(v))
&\le C_M[X_N(w)+X_N(v)]X_N(w-v).
\end{aligned}
\tag{6}
\]
The first few endpoint forces may be \(O(1)\); their spacing weight is \(O(1/\log N)\). The outer endpoint error is square summable, and direct comparison of optical force increments improves the bulk error to a power of \(\log N\) divided by \(N\). The nonlinear estimate uses an absolute kernel \(1/(1+\text{label distance})\), whose square sum is uniform in rank.

Apply the contraction
\[
w\longmapsto-J_N^{-1}F_N(r_N^{\mathrm{opt}})-J_N^{-1}Q_N(w)
\tag{7}
\]
on \(X_N(w)\le2B_M\epsilon_N\). Pair antisymmetry supplies the zero-sum force condition. Equations (4) and (6) make (7) a contraction once \(N\) is sufficiently large, proving (2). The path-length guard and trace centering give (3).

The earlier exact inner correction is optional here. If it is retained with \(R=(\log N)^{3/2}\), [actual exterior transfer](finite-beta-actual-seam-primitive-transfer-42.md) gives \(Y_N(B_E)\le C_MS_R/\log N\to0\), so its backreaction is controlled in the same force norm.

## Detour and stage scope

A fixed cell-parameter detour \(\widetilde\lambda=\lambda+\Delta\) produces
\[
B_{c,s}=-\frac{2\pi i\Delta(t_c)}{a(t_c)}c_s,\qquad
Y_N(B)^2\asymp_M
N\int |\Delta(t)|^2\left(\frac1l\sum_s|c_s|^2\right)dt.
\tag{8}
\]
For a nonzero fixed interior detour, this force floor does not vanish. Its zero cell mean does not make (8) small. The theorem therefore uses the exact physical path; a detour would require its own quantitative residual and inverse analysis.

If the spectral hypothesis holds for an unbounded sequence of admissible exact stages, choose those stages sufficiently slowly with rank. The fixed-stage thresholds and constants can then be absorbed in the established diagonal construction. The resulting exact critical arrays exist at every sufficiently large integer rank and have the prior triangular limiting law. This does not assert the still-missing full spectral certification for every required stage fraction or the physical exterior portion of its coupling path, and it does not determine whether these critical arrays lie on the original integration cycle.
