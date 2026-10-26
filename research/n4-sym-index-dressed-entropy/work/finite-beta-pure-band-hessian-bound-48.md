# Hessian bound at the pure-band critical array

Date: 2026-10-27. The exact consecutive-grid critical arrays have a polynomially controlled complete particle Hessian and a protected complex neighborhood at every sufficiently large integer rank. In real orthonormal coordinates on the trace-zero space, the bounds are

\[
 c_MN\le\sigma_{\min}(H_N),\qquad
 \|H_N\|\le C_MN^2(1+\log N)^2,\qquad
 \|H_N^{-1}\|\le C_M/N,
\tag{1}
\]

and the sharper absolute determinant estimate is

\[
 \boxed{\log|\det H_N|=(2N-1)\log N+O_M(N).}
\tag{2}
\]

The original regulator, actual logarithmic seams, and complete analytic source are retained. The [exact critical-array theorem](finite-beta-consecutive-grid-critical-array-47.md) has already supplied the required complex period nondegeneracy; no optical-cell or unresolved spectral hypothesis is added here. The purpose is to verify the quantitative local hypotheses for the [explicit saddle-period construction](finite-beta-unconditional-local-saddle-period-48.md).

## Exact action and trace coordinate

Fix a sufficiently large consecutive-grid stage \(M\), and let \(r_N^*=r_N^0+w_N\) be its exact trace-zero critical array. Retain

\[
 \delta_N=\frac{\beta}{N^2},\qquad
 \tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
 p=e^{2\pi i\tau},\qquad \beta=\frac{\pi}{\sqrt{15}}.
\tag{3}
\]

The local pair action is

\[
 A_N(r)=\sum_{i<j}\log W_{\delta_N}(p^{r_i-r_j}),
\tag{4}
\]

where \(W_\delta\) is the complete physical pair factor from [the affine pair identity](finite-beta-affine-pair-normal-form.md). Every pair scalar is retained in (4). The Cartan factor, Weyl factor, and additive-coordinate volume normalization are independent of \(r\), so adding their logarithms changes none of the derivatives below.

Write the complete normalized force and its Jacobian as

\[
 f_{N,i}(r)=\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j),
 \qquad J_N(r)=Df_N(r),
\]
\[
 F_\delta(s)=2\pi\cot\pi s+2\pi is+S_\delta(s).
\tag{5}
\]

Pair antisymmetry and the exact pair identity give

\[
 \nabla_r A_N=Nf_N,\qquad D_r^2A_N=NJ_N.
\tag{6}
\]

The smooth source \(S_\delta\) includes all physical modes. Its derivatives are uniformly bounded on a strict protected source tube, uniformly in the original regulator family. For example, if \(S_\delta=h_\delta+s h_\delta'+v_\delta'\), then

\[
 F_\delta'(s)=-2\pi^2\csc^2\pi s+2\pi i
 +2h_\delta'(s)+s h_\delta''(s)+v_\delta''(s).
\tag{7}
\]

Let \(d=N-1\), and choose a real orthonormal trace embedding

\[
 Q:\mathbb C^d\longrightarrow\mathbf1^\perp,\qquad
 Q^TQ=Q^*Q=I_d.
\tag{8}
\]

The matrix used throughout is the holomorphic, complex symmetric Hessian

\[
 H_N=Q^TD_r^2A_N(r_N^*)Q=NJ_Q,\qquad
 J_Q=Q^TJ_N(r_N^*)Q.
\tag{9}
\]

Operator norms and singular values use the Euclidean Hermitian norm. No assertion of real positivity or normality of \(H_N\) is required.

## Weighted inverse at the exact array

Use the raw quantile gaps and logarithmic weights of [the actual particle inverse](finite-beta-pure-band-particle-inverse-46.md). If \(j_i\) is distance in mass labels from the nearest true seam, let

\[
 b_i\asymp_M
 \left[1+\log_+\frac{N}{1+j_i}\right]^{-1},
 \qquad L_i=b_i^{-1},\qquad L=1+\log N.
\tag{10}
\]

In the compact band interiors \(b_i\) can be replaced by one after changing fixed-stage constants. The actual adjacent folded gap has modulus comparable to \(b_i/N\). The norms

\[
 X_N(u)=\left\|\frac{N\Delta u_i}{b_i}\right\|_2,
 \qquad Y_N(f)=\|b_if_i\|_2
\tag{11}
\]

are equivalent to the actual gap norms, with unnormalized square sums and cyclic \(\Delta u_i=u_{i+1}-u_i\).

The established array satisfies \(X_N(w_N)\le C_M/L\). The polarized [weighted nonlinear bound](finite-beta-weighted-strain-residual-42.md) implies

\[
 Y_N\bigl([J_N(r_N^*)-J_N(r_N^0)]u\bigr)
 \le C_MX_N(w_N)X_N(u).
\tag{12}
\]

Thus the raw-array inverse transfers to \(r_N^*\) by a Neumann series. For all sufficiently large integer \(N\),

\[
 X_N(u)\le C_MY_N(J_N(r_N^*)u),
 \qquad \sum_i u_i=0.
\tag{13}
\]

This uses the now-established native injectivity in the critical-array theorem. The correction does not need to be smaller than the minimum gap in supremum norm: its small relative strain controls every pair increment through the actual chord/path bound.

Since \(b_i\le C_M\), periodic Poincaré gives

\[
 \|u\|_2\le C\|N\Delta u\|_2
 \le C_MX_N(u)
 \le C_M\|J_N(r_N^*)u\|_2.
\tag{14}
\]

In particular the normalized force Jacobian on the trace fiber has inverse norm bounded independently of rank in the unnormalized Euclidean norm.

## Pair clearance and Hessian row bound

The corrected array retains the quantile chord guard. For circular label distance \(m_{ij}\le N/2\),

\[
 \operatorname{dist}(r_{N,i}^*-r_{N,j}^*,\mathbb Z)
 \ge\frac{c_Mm_{ij}}{N\Lambda_{ij}},
 \qquad \Lambda_{ij}\le C_ML_i,\qquad L_i\le C_ML.
\tag{15}
\]

The rowwise refinement \(\Lambda_{ij}\le C_ML_i\) follows from the same local logarithmic inverse geometry: the mean gap along an interval ending at the seam is comparable to the gap at its farther endpoint, since the integral of \(1/\log(1/s)\) over \((0,t)\) is comparable to \(t/\log(1/t)\). Intervals staying on one side are easier; intervals outside a common seam collar are controlled by compact separation. The finite number of alternating seam signs changes the local tangent rotation, not this absolute estimate.

The small-strain correction preserves (15), because its pair increment is bounded by \(C_MX_N(w_N)\) times the original folded chord. Consequently

\[
 \min_{i\ne j}\operatorname{dist}
 (r_{N,i}^*-r_{N,j}^*,\mathbb Z)\ge\frac{c_M}{NL}.
\tag{16}
\]

All nonvector zeros and poles of the complete pair factor remain outside the fixed protected tube. A complex displacement \(u\) changes each pair argument by at most \(\sqrt2\|u\|_2\). Hence the trace ball

\[
 \boxed{\|u\|_2<r_{\mathrm{an},N},\qquad
 r_{\mathrm{an},N}=\frac{c_M}{NL}}
\tag{17}
\]

can be chosen to contain no zero or pole of any complete pair factor. Taking its radius to be a fixed small fraction of (16) also retains half of every original pair clearance throughout the ball. The ball is simply connected, so every pair factor has a holomorphic logarithm there. This supplies the branch in (4).

The partial-fraction identity for \(\csc^2\), (15), and \(\sum_{m\ge1}m^{-2}<\infty\) give

\[
 \sum_j|(J_N(r_N^*))_{ij}|\le C_MNL_i^2.
\tag{18}
\]

The complete smooth source and Gaussian terms contribute \(O_M(1)\) to each normalized row. Bilinear symmetry gives the same absolute column bound, and therefore

\[
 \|J_N(r_N^*)\|_{2\to2}\le C_MNL^2.
\tag{19}
\]

Together with (9) and (14), this proves (1). The source estimate uses the physical lifted arguments; only the vector-pole distance is folded.

There is also a lower bound on every ordered singular value. The strengthened part of (14),
\(\|N\Delta u\|_2\le C_M\|J_N(r_N^*)u\|_2\), is a positive Gram-form inequality. The nonzero singular values of \(N\Delta\) are \(2N\sin(\pi k/N)\), whose increasing rearrangement is comparable to \(k\). Thus

\[
 \sigma_k(H_N)\ge c_MNk,\qquad 1\le k<N,
\tag{20}
\]

when the singular values are ordered increasingly.

## Determinant entropy

The exact cyclic product is

\[
 \prod_{k=1}^{N-1}2N\sin(\pi k/N)=N^N.
\tag{21}
\]

Taking determinants of the Gram inequality proves

\[
 |\det J_Q|\ge c_M^{N-1}N^N.
\tag{22}
\]

For the upper bound, put \(P=N^{-1}\mathbf1\mathbf1^T\). Translation invariance and pair symmetry make \(J_N(r_N^*)+P\) equal to \(1\oplus J_Q\) in the orthonormal translation/trace decomposition. Its determinant is therefore \(\det J_Q\). By (18) its \(i\)-th row has Euclidean norm at most \(C_MNL_i^2\), so Hadamard's inequality gives

\[
 |\det J_Q|\le(C_MN)^N\prod_iL_i^2.
\tag{23}
\]

The seam weights satisfy

\[
 \sum_i\log L_i\le C_MN.
\tag{24}
\]

For a direct proof, sum over dyadic label annuli about each of the finitely many seams. An annulus at relative distance \(2^{-k}\) contains \(O_M(N2^{-k})\) labels and has \(L_i\le C_M(k+1)\). The series \(\sum_k2^{-k}\log(k+1)\) converges. The bounded number of central labels contributes \(O_M(\log\log N)\), which is absorbed in (24).

Consequently

\[
 \boxed{
 e^{-C_MN}N^N\le|\det J_Q|\le e^{C_MN}N^N,\qquad
 e^{-C_MN}N^{2N-1}\le|\det H_N|
 \le e^{C_MN}N^{2N-1}.
 }
\tag{25}
\]

This proves (2) and, in particular, an \(O_M(N\log N)\) determinant entropy. It determines the modulus, not the phase of the complex determinant.

For the independent coordinates \(r_1,\ldots,r_{N-1}\), with the last coordinate eliminated, let \(B=(e_1-e_N,\ldots,e_{N-1}-e_N)\). Since \(\det(B^TB)=N\), the actual chart Hessian satisfies

\[
 H_B=B^T(NJ_N(r_N^*))B,\qquad
 \det H_B=N\det H_N.
\tag{26}
\]

Thus its absolute determinant is \(N^{2N}e^{O_M(N)}\), its minimum singular value is at least \(c_MN\), and its maximum is at most \(C_MN^3L^2\). The chart volume relative to the orthonormal trace volume is \(N^{-1/2}\), consistently with (26). Fixed additive-coordinate changes such as \(u=\tau r\) only multiply the Hessian by a rank-independent scalar.

## Higher derivative and local radius

On a fixed smaller fraction of the protected ball (17), the \(p\)-th derivative of one pair logarithm, for \(p\ge2\), obeys

\[
 |K_{\delta_N}^{(p)}(s)|
 \le C^p(p-1)!\sum_{n\in\mathbb Z}|s-n|^{-p}
 +C_M^pp!,
 \qquad K_\delta'=F_\delta.
\tag{27}
\]

The analytic source term follows from Cauchy estimates in the strict source tube; its constants are uniform in the original regulator. By (15), the maximum absolute row sum of the pair weights in (27) is at most

\[
 C_M^pp!(NL)^p.
\tag{28}
\]

No factor \(N^2\) from counting all pairs is needed. In the multilinear derivative, bound \(p-2\) directional pair differences by \(\sqrt2\) times their Euclidean norms. Weighted Cauchy–Schwarz on the last two differences reduces the pair sum to its maximum weighted row sum. Therefore

\[
 \boxed{
 \sup_{\|u\|_2<r_{\mathrm{an},N}/2}
 \|D^pA_N(r_N^*+u)\|
 \le C_M^pp!(NL)^p,\qquad
 \sup\|D^3A_N\|\le C_MN^3L^3.
 }
\tag{29}
\]

These are Euclidean multilinear operator norms, also after orthonormal trace restriction. In particular,

\[
 \|H_N(u)-H_N(0)\|\le C_MN^3L^3\|u\|_2.
\tag{30}
\]

After reducing a fixed-stage constant, the radius

\[
 \boxed{r_{\mathrm{H},N}=\frac{c_M}{N^2L^3}}
\tag{31}
\]

lies in the protected ball and keeps the smallest singular value of the Hessian at least \(c_MN/2\). On that ball the cubic Taylor remainder is bounded by \(C_MN^3L^3\|u\|_2^3\).

For the quantitative holomorphic Morse construction, any Takagi normalization \(T_N\) satisfying \(T_N^TH_NT_N=-I\) has

\[
 \|T_N\|\le C_MN^{-1/2},\qquad
 \|T_N^{-1}\|\le C_MNL,\qquad
 |\det T_N|=N^{-N+1/2}e^{O_M(N)}.
\tag{32}
\]

Thus its normalized third-derivative constant is

\[
 \boxed{
 K_N=\|T_N\|^3\sup\|D^3A_N\|
 \le C_MN^{3/2}L^3.
 }
\tag{33}
\]

In particular a normalized radius \(\rho_N=\rho_MN^{-5/2}L^{-4}\), with a sufficiently small fixed-stage \(\rho_M>0\), satisfies

\[
 dK_N\rho_N\le C_M/L\longrightarrow0,\qquad
 \|T_N\|\rho_N\ll r_{\mathrm{an},N}.
\tag{34}
\]

These are the dimension-dependent smallness and protection estimates needed for the separate explicit Morse chart and its volume Jacobian. The present note does not choose the real integration chain or count its incidence in the original cycle.

## An all-integer stage diagonal

All constants above are fixed-stage constants. No quantitative growth law in \(M\) is needed to preserve the estimates on a sufficiently slow diagonal. Collect their values, the reciprocals of every positive stage radius, and the constants needed by the local chart into a finite number \(A_M\ge2\). Include \(|\log\rho_M|\), the coefficient in \(C_M/L\) in (34), and the error constant in (2).

Choose increasing integer thresholds \(N_M\) such that the fixed-stage critical-array, action, and measure estimates hold above \(N_M\), with their finite-rank errors relative to the fixed-stage limits at most \(M^{-1}\), and additionally impose

\[
 \log N_M\ge M A_M.
\tag{35}
\]

Let \(M(N)\) be the largest admitted stage with \(N\ge N_M\). It tends to infinity at every sufficiently large integer rank. Then

\[
 \frac{A_{M(N)}}{1+\log N}\le\frac1{M(N)}\longrightarrow0,\qquad
 \frac{|\log\rho_{M(N)}|}{\log N}\longrightarrow0.
\tag{36}
\]

This simultaneously controls the local chart's relative Jacobian error and its volume-radius cost. Every constant and inverse constant in (1), (17), (29), and (31) is \(N^{o(1)}\). For example, along this diagonal,

\[
 \|H_N\|\le N^{2+o(1)},\qquad
 \|H_N^{-1}\|\le N^{-1+o(1)},\qquad
 r_{\mathrm{an},N}\ge N^{-1-o(1)},\qquad
 r_{\mathrm{H},N}\ge N^{-2-o(1)},\qquad
 \|D^3A_N\|\le N^{3+o(1)}.
\tag{37}
\]

The sharp determinant estimate becomes

\[
 \log|\det H_N|=(2N-1)\log N+o(N\log N)=o(N^2).
\tag{38}
\]

The same diagonal retains the established triangular empirical law and complete critical-action limit \(N^{-2}\log(\text{complete critical density})\to S_0\). Equations (33)–(36) supply the additional local analytic input for a signed nonzero period with only \(o(N^2)\) normalization cost. Identifying that local period in the original compact cycle remains a separate global problem.
