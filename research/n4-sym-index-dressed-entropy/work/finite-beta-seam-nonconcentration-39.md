# Seam nonconcentration for bounded-force vectors

Date: 2026-10-25. At every fixed coarse stage, a normalized vector whose complete Jacobian force remains bounded cannot concentrate in a shrinking logarithmic seam collar. The actual complex tangent phase gives a local accretive operator, a discrete cutoff estimate controls its half-derivative energy, and a finite Fourier estimate converts that energy bound into quantitative nonconcentration.

For a collar of mass width \(\rho\), the squared norm there is bounded by \(C_M(\rho+N^{-1})\log[e/(\rho+N^{-1})]\) times the squared norm and the force-norm product. The estimate includes the complete source and original regulator. It also yields a small graph-norm estimate for exact seam continuation. Conditionally on a uniformly bounded exterior Schur inverse, the full trace-zero inverse is uniformly bounded as well, under the existing sufficiently slow stage choice.

No frozen Bloch hypothesis is needed for the seam estimate. No exterior inverse or uniformity of the fixed-stage constants as \(M\to\infty\) is asserted. The new deductions await separate independent review.

## Actual seam sector

Use the arrays from [maximum-force matching](finite-beta-all-rank-max-force-matching-36.md), with the optional exact seam correction from [seam transfer](finite-beta-phase-seam-transfer-37.md). Fix the stage \(M\), its cell path, and the contour detour. The mass coordinates are the shifted uniform grid

\[
u_i=\frac{i+\alpha_M}{N}\pmod1.
\tag{1}
\]

At each of the \(M\) seams, choose a mass neighborhood of radius \(\delta\), with \(\delta<1/(16M)\). After decreasing this fixed \(\delta\), there are constants \(c_M,C_M>0\), a numerical sector constant \(\kappa>0\), and the common unit tangent phase \(\vartheta_N\) such that, for all sufficiently large ranks and all particles in the same such neighborhood,

\[
\operatorname{Re}\frac{\vartheta_N^2}{d_{ij}^2}
\ge\kappa|d_{ij}|^{-2},
\qquad
|d_{ij}|\le C_M|u_i-u_j|.
\tag{2}
\]

The mass and folded differences in (2) are unwrapped about that seam. The appropriate integer lift is included in \(d_{ij}\); its choice does not change the physical Jacobian. One may, for example, take \(\kappa=1/2\) after shrinking the neighborhood.

Here is the geometric justification for using (2) on the actual arrays. The endpoint contour tangent approaches the same nonzero complex direction on both sides of every seam. Its angular variation tends to zero with the fixed neighborhood width. The exact cell branch is analytic at \(\lambda=0\), with \(q(\lambda)-q(0)=O_M(\lambda)\), while \(\lambda=O_M(1/\log(1/\delta))\) in a sufficiently small endpoint neighborhood. Hence its adjacent physical chords differ from those of the endpoint quantiles by a small relative amount. The joined optical correction has vanishing relative strain on its shrinking inner window, and the acoustic and exact partial seam corrections have the same property there. These facts are established in [outer matching](finite-beta-uniform-outer-optical-force-36.md), [the growing optical join](finite-beta-growing-seam-optical-matching-36.md), and [the seam inverse](finite-beta-phase-seam-dirichlet-inverse-36.md). Summing the adjacent chords in their common cone gives the first assertion of (2). The bounded contour derivative and the bounded local cell displacement give the second. The order is to fix a sufficiently small neighborhood at the selected stage and then increase the rank.

We also use the complete global guard

\[
|r_i-r_j-n_*|
\ge\frac{c_M m}{N[1+\log(2N/m)]},
\qquad1\le m\le N/2,
\tag{3}
\]

where \(m\) is circular mass-index separation and \(n_*\) is the closest vector image. The nonnearest images have bounded aggregate row cost. The complete Gaussian and smooth-source Jacobians have bounded row and column sums on the established source tube.

## A larger Dirichlet collar

Before the concentration estimate, (2) gives an extension of the small-block energy inverse. Let \(I(\rho)\) consist of particles within mass distance \(\rho\) of any seam, with \(\rho\) sufficiently small and \(N\rho\to\infty\). Then, for sufficiently large ranks,

\[
\boxed{
\operatorname{Re}\langle v,-\vartheta_N^2J_{I(\rho),I(\rho)}v\rangle
\ge c_M\frac{[1+\log(1/\rho)]^2}{\rho}\|v\|_2^2.
}
\tag{4}
\]

The assertion also applies with a fixed sufficiently small positive \(\rho\) as \(N\to\infty\). Its inverse consequence is

\[
\|J_{I(\rho),I(\rho)}^{-1}\|_{2\to2}
\le C_M\frac{\rho}{[1+\log(1/\rho)]^2}.
\tag{5}
\]

To prove (4), extend \(v\) by zero outside \(I(\rho)\). For a complex symmetric Laplacian with edge weights \(a_{ij}\), the exact energy identity is

\[
\operatorname{Re}\langle v,Av\rangle
=\sum_{i<j}\operatorname{Re}a_{ij}|v_i-v_j|^2.
\tag{6}
\]

Thus every nearest-image edge whose endpoints lie in the same small seam sector has nonnegative real energy. In particular, the exterior mass annulus between \(2\rho\) and \(3\rho\) contributes at least the right side of (4): it has \(\asymp N\rho\) sites and its physical chords are at most \(C_M\rho/[1+\log(1/\rho)]\). Edges beyond a fixed buffer \(B\rho\) cost at most

\[
\frac{C_M}{B}\frac{[1+\log(1/\rho)]^2}{\rho}\|v\|_2^2
+C_M\|v\|_2^2
\tag{7}
\]

by (3). First choose \(B\) large and then \(\rho\) small enough that its buffered neighborhood remains in the sector. The bounded complete source and nonnearest-image terms are absorbed as well. This is an energy argument; it does not require row diagonal dominance or a small absolute off-diagonal sum. It consequently permits collars containing order \(N\rho\) particles.

Equation (5) alone does not prevent an unrestricted vector from concentrating at a seam, because the exterior coupling across the sharp collar boundary can be large. The smooth cutoff estimate below addresses that coupling.

## Complex cutoff inequality

Let \(\Omega\) be the union of the fixed seam neighborhoods used in (2). Choose a real mass cutoff \(\chi\), equal to one within radius \(\delta/4\) of every seam, zero outside radius \(\delta/2\), and with Lipschitz constant at most \(C/\delta\). It is sampled at the actual mass labels (1).

Put \(A=-\vartheta_N^2J\). Let \(L\) be the local Laplacian with nearest-image weights

\[
a_{ij}=\frac{2\vartheta_N^2}{Nd_{ij}^2}
\tag{8}
\]

when \(i,j\) lie in the same component of \(\Omega\), and zero weights otherwise. Then \(\operatorname{Re}a_{ij}\ge\kappa|a_{ij}|\) for every retained edge.

For any complex \(v_i,v_j\) and real \(\chi_i,\chi_j\), an elementary product estimate gives

\[
\begin{aligned}
\operatorname{Re}\left[
a_{ij}(\chi_i^2\overline v_i-\chi_j^2\overline v_j)(v_i-v_j)
\right]
\ge{}&\frac\kappa2|a_{ij}|
|\chi_iv_i-\chi_jv_j|^2\\
&-C_\kappa|a_{ij}|(\chi_i-\chi_j)^2
(|v_i|^2+|v_j|^2).
\end{aligned}
\tag{9}
\]

For example, subtract the expression multiplying \(a_{ij}\) from \(|\chi_iv_i-\chi_jv_j|^2\). The difference is bounded by

\[
2|\chi_i-\chi_j|\,|\chi_iv_i-\chi_jv_j|\,|v_j|
+(\chi_i-\chi_j)^2|v_i||v_j|.
\]

Young's inequality proves (9). This step is necessary for a complex coefficient: a real-coefficient localization identity cannot simply be transferred without its extra cross term.

The cutoff row cost is uniformly bounded in rank. Specifically, (3) and the mass Lipschitz bound imply

\[
\begin{aligned}
\sup_i\sum_j|a_{ij}|(\chi_i-\chi_j)^2
&\le C_M N\sum_{m=1}^{N/2}
\frac{[1+\log(2N/m)]^2}{m^2}
\min\left(\frac{m^2}{N^2\delta^2},1\right)\\
&\le\frac{C_M[1+\log(2/\delta)]^2}{\delta}
=:K_{M,\delta}.
\end{aligned}
\tag{10}
\]

For the last bound split at \(m=N\delta\). In the inner sum the cutoff difference cancels the inverse-square singularity, and
\(\sum_{m\le N\delta}[1+\log(2N/m)]^2\le C N\delta[1+\log(2/\delta)]^2\).
The outer sum is the guarded inverse-square tail. This avoids an artificial \(\log N\) loss.

On the support of \(\chi\), every edge omitted from \(L\) is either a bounded nonnearest image, a complete-source edge, or an interaction separated by a fixed mass distance from that support. Equations (3) and the source bounds give

\[
|\langle\chi^2v,(A-L)v\rangle|
\le C_{M,\delta}\|v\|_2^2.
\tag{11}
\]

For the separated interactions, both absolute row and column sums are bounded because their mass separation is bounded below. No control of the Jacobian entirely outside \(\Omega\) is needed in (11).

Summing (9), using (10)–(11), and writing \(w=\chi v\), gives the actual complex Caccioppoli estimate

\[
\boxed{
\sum_{\substack{i<j\\i,j\text{ in one }\Omega}}
|a_{ij}|\,|w_i-w_j|^2
\le C_{M,\delta}
\left(\|Jv\|_2\|v\|_2+\|v\|_2^2\right).
}
\tag{12}
\]

It holds for arbitrary complex vectors, without a trace condition and without a near-kernel hypothesis.

## A uniform half-derivative bound

Define the real uniform-grid comparison Laplacian by

\[
(L_0w)_i
=\frac{2\pi^2}{N}\sum_{j\ne i}
\csc^2\frac{\pi(i-j)}N\,(w_i-w_j),
\qquad E_0(w)=\langle w,L_0w\rangle.
\tag{13}
\]

By the upper chord bound in (2), the retained local absolute edge energy in (12) controls the portion of (13) inside each seam neighborhood. Since \(w\) vanishes a fixed mass distance before the neighborhood boundary, the remaining edges in (13) have row cost at most \(C_{M,\delta}\). Therefore

\[
\boxed{
E_0(\chi v)
\le C_{M,\delta}
\left(\|Jv\|_2\|v\|_2+\|v\|_2^2\right).
}
\tag{14}
\]

The finite discrete Fourier transform diagonalizes (13), with eigenvalues

\[
\lambda_k=\frac{4\pi^2 k(N-k)}N,
\qquad0\le k<N.
\tag{15}
\]

In particular \(E_0\) controls \(\sum_k\min(k,N-k)|\widehat w_k|^2\). This is an exact finite-grid statement, avoiding any issue with the infinite half-derivative energy of a piecewise constant interpolant.

For any subset \(S\) of \(q\ge1\) labels, put \(t=q/N\). A Fourier split gives

\[
\boxed{
\|P_Sw\|_2^2
\le C\,t\log(e/t)\,[\|w\|_2^2+E_0(w)].
}
\tag{16}
\]

Indeed, retain modes \(\min(k,N-k)\le K\). Weighted Cauchy–Schwarz gives a pointwise bound for this low-frequency part by

\[
\frac{C\log(e+K)}N
\sum_k[1+\min(k,N-k)]|\widehat w_k|^2.
\]

Summing over \(S\) costs \(q\). The discarded part has squared norm at most \(CE_0(w)/K\). Choose \(K\) comparable to \(\min(t^{-1},N/2)\); the cases with large \(t\) also follow from the trivial norm bound. This proves (16) with a numerical constant independent of rank.

## Quantitative nonconcentration

Let \(I(\rho)\) contain all labels within mass distance \(\rho\le\delta/4\) of any seam. Its cardinality is at most \(2M(N\rho+1)\). Since \(\chi=1\) there, (14)–(16) imply

\[
\boxed{
\begin{aligned}
\|P_{I(\rho)}v\|_2^2
\le{}&C_{M,\delta}(\rho+N^{-1})
\log\frac e{\rho+N^{-1}}\\
&\times\left(\|v\|_2^2+\|Jv\|_2\|v\|_2\right).
\end{aligned}
}
\tag{17}
\]

If the collar contains no label the left side is zero. Fixed-stage factors from the number of seams are absorbed in the constant.

Consequently, if \(\|v_N\|_2=1\) and \(\sup_N\|Jv_N\|_2<\infty\), then for every sequence \(\rho_N\to0\),

\[
\boxed{\|P_{I(\rho_N)}v_N\|_2\longrightarrow0.}
\tag{18}
\]

In particular this holds for normalized near-kernel vectors with \(\|Jv_N\|_2\to0\). It excludes concentration in shrinking seam neighborhoods, including at a single first particle or in a mesoscopic collar much wider than the previously eliminated block.

The conclusion is local. A near-kernel vector may still live in the bulk or converge to a nonzero macroscopic mode. Neither possibility is ruled out by (17).

## Graph estimate after exact elimination

Return to the small exact seam block \(I\), of cardinality \(s_N=O_M(R_N)\), with \(R_N\le(\log N)^{1/4}\). Write

\[
A_I=J_{II},\qquad
H=-A_I^{-1}J_{IE},\qquad
\mathcal S=J_{EE}-J_{EI}A_I^{-1}J_{IE}.
\tag{19}
\]

For exterior data \(z\), its exact linear continuation \(v=(Hz,z)\) satisfies

\[
Jv=(0,\mathcal Sz).
\tag{20}
\]

Set

\[
\tau_N=C_{M,\delta}\frac{s_N}{N}
\log\frac{eN}{s_N},
\tag{21}
\]

with a sufficiently large fixed-stage constant. Applying (16)–(17) directly to the subset \(I\), then using \(ab\le(a^2+b^2)/2\), gives, after absorption for sufficiently small \(\tau_N\),

\[
\boxed{
\|Hz\|_2^2
\le C\tau_N
\left(\|z\|_2^2+\|\mathcal Sz\|_2^2\right).
}
\tag{22}
\]

Thus a normalized exterior near-kernel vector has \(\|Hz\|_2=o(1)\). Its full lift has norm \(1+o(1)\), while its full Jacobian force is exactly the exterior Schur force. This is stronger on bounded-force vectors than the unrestricted estimate \(\|H\|_2\le2\sqrt{s_N}\).

## Conditional full inverse upgrade

Assume additionally that the actual exterior Schur operator has an inverse on its trace-zero section with

\[
\|\mathcal S^{-1}\|_{2\to2}\le K
\tag{23}
\]

uniformly in the ranks under consideration. Let \(P_E\) be the orthogonal projection to the exterior trace-zero section, put \(H_0=HP_E\), and extend \(\mathcal S^{-1}\) by zero on exterior constants. The zero row sums and complex symmetry of the full Jacobian imply that this extended inverse is complex symmetric.

Applying (22) to \(z=\mathcal S^{-1}b\) gives

\[
\|H_0\mathcal S^{-1}\|_2
\le C\sqrt{\tau_N}\sqrt{K^2+1}.
\tag{24}
\]

Transposition gives the same bound for \(\mathcal S^{-1}H_0^T\). The seam transfer estimate also gives \(\|H_0\|_2\le2\sqrt{s_N}\), so

\[
\|H_0\mathcal S^{-1}H_0^T\|_2
\le C\sqrt{\tau_Ns_N}\sqrt{K^2+1}.
\tag{25}
\]

For a full trace-zero forcing \(b\), the exact reconstruction in the exterior trace section is

\[
\begin{aligned}
h_E&=\mathcal S^{-1}(P_Eb_E+H_0^Tb_I),\\
h_I&=A_I^{-1}b_I+H_0h_E.
\end{aligned}
\tag{26}
\]

The unprojected exterior right side has zero sum because \(H\mathbf1_E=\mathbf1_I\) and \(\sum_i b_i=0\). Final common trace centering of \(h\) only decreases its Euclidean norm. Combining (24)–(26) with the seam inverse \(\|A_I^{-1}\|_2\le\kappa_N\) therefore gives

\[
\boxed{
\left\|\left.J\right|_{\mathbf1^\perp}^{-1}\right\|_2
\le K+\kappa_N
+C\bigl(\sqrt{\tau_N}+\sqrt{\tau_Ns_N}\bigr)\sqrt{K^2+1}.
}
\tag{27}
\]

Here \(\kappa_N\le C_MR_N/[N(\log N)^2]\). At a fixed stage, \(\tau_Ns_N\to0\). The same can be enforced in an all-rank construction by increasing each fixed-stage starting-rank threshold, since its factor \(s_N^2\log(eN/s_N)/N\) tends to zero. Thus a uniformly bounded exterior inverse would give a uniformly bounded full trace-zero inverse, improving the earlier dimension-dependent reconstruction loss.

The uniform bound (23) is a separate hypothesis. The seam theorem does not manufacture it from a pointwise frozen-cell or Bloch gap. In particular, constants depending on \(M\) in bulk compactness cannot be made harmless merely by slowing the rank if they multiply a stage-only error such as \(1/M\). The allowed diagonal step here concerns factors that actually tend to zero with \(N\) at each fixed stage.

Every estimate above uses the physical complex coordinates and the complete force. Global criticality, incidence with the original integration cycle, and the coefficient entropy proposition remain unresolved.
