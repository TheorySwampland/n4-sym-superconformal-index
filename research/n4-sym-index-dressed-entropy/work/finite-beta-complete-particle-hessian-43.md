# Complete particle Hessian at the exact critical array

Date: 2026-10-25. The conditional exact arrays of batch 42 have a nondegenerate complete action Hessian in their actual particle coordinates. At each fixed stage, its singular values lie between polynomial bounds, and its determinant has the sharper size

\[
 \boxed{|\det H_N|=N^{2N-1}e^{O_M(N)}}
\tag{1}
\]

in real orthonormal coordinates on the complex trace-zero space. The independent-coordinate chart obtained by eliminating the last particle has determinant exactly \(N\det H_N\). These statements retain the original regulator and every source mode. They concern the complete finite-particle Hessian, rather than a density-mode Hessian.

The [actual weighted inverse](finite-beta-actual-weighted-strain-inverse-42.md), [weighted nonlinear bound](finite-beta-weighted-strain-residual-42.md), and [conditional exact-array theorem](finite-beta-conditional-all-rank-critical-array-42.md) are inputs. Their exact-path full-Bloch hypothesis is retained. No new spectral hypothesis, original-cycle incidence statement, or independent review is supplied here.

## Action and normalization

Keep the [complete pair factor and additive coordinate](finite-beta-affine-pair-normal-form.md)

\[
 z_i=p^{r_i}=e^{2\pi i\tau r_i},\qquad
 \tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
 \delta_N=\frac{\beta}{N^2},\qquad
 \beta=\frac\pi{\sqrt{15}}.
\tag{2}
\]

On any simply connected neighborhood of a nondivisor array, choose the local logarithmic integrand action

\[
 \mathcal L_N(r)
 =\log\left[
 \frac{(\tau I_1)^{N-1}}{N!}
 \prod_{i<j}W_{\delta_N}(p^{r_i-r_j})\right].
\tag{3}
\]

The scalar prefactor, including its exact Cartan and coordinate normalization, is independent of \(r\). A different local branch changes only an additive constant. The [physical force definition](finite-beta-triangular-boundary-force-26.md) and its normalized version are

\[
 F_\delta(s)=\partial_s\log W_\delta(p^s)
 =2\pi\cot\pi s+2\pi is+S_\delta(s),
 \qquad
 f_{N,i}(r)=\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j).
\tag{4}
\]

The complete source is \(S_\delta=h_\delta+s h_\delta'+v_\delta'\), with additive-argument derivatives and all modes retained. Since \(F_\delta\) is odd,

\[
 \boxed{\nabla_r\mathcal L_N=Nf_N,\qquad
 D_r^2\mathcal L_N=NJ_N,\qquad J_N=D_rf_N.}
\tag{5}
\]

There is no additional factor \(N\) or \(2\pi\) in (5). Explicitly,

\[
 D_r^2\mathcal L_N
 =\sum_{i<j}F_{\delta_N}'(r_i-r_j)
 (e_i-e_j)(e_i-e_j)^T,
\tag{6}
\]

\[
 F_\delta'(s)
 =-2\pi^2\csc^2\pi s+2\pi i
   +2h_\delta'(s)+s h_\delta''(s)+v_\delta''(s).
\tag{7}
\]

This is a complex symmetric holomorphic Hessian. Singular values below use the usual Euclidean Hermitian norm; no positivity of its real part or statement about its eigenvalue phases is inferred. If the action convention is \(-\mathcal L_N\), all Hessians change sign and every singular-value or absolute-determinant statement is unchanged. For the density action \(N^{-2}\mathcal L_N\), divide the Hessian by \(N^2\).

## Inverse at the corrected array

Fix a stage and let \(r_N^*=r_N^0+w_N\) be the exact array from batch 42. Use the base array's logarithmic weights \(b_i\), with \(b_i=1\) in the compact bulk and

\[
 b_i\asymp_M\left[1+\log\frac{N}{1+j_i}\right]^{-1}
\tag{8}
\]

near a seam, where \(j_i\) is the mass-label distance from that seam. The norms are

\[
 X_N(u)=\left\|\frac{N(u_{i+1}-u_i)}{b_i}\right\|_2,
 \qquad Y_N(f)=\|b_if_i\|_2.
\tag{9}
\]

Their equivalence to the actual adjacent-gap norms persists at \(r_N^*\), since \(X_N(w_N)\to0\). The polarized nonlinear estimate, differentiated in an arbitrary direction, gives

\[
 Y_N([J_N(r_N^*)-J_N(r_N^0)]u)
 \le C_M X_N(w_N)X_N(u).
\tag{10}
\]

The inverse at \(r_N^0\) therefore transfers by a Neumann series. After increasing the rank threshold,

\[
 \boxed{X_N(u)\le C_MY_N(J_N^*u),
 \qquad J_N^*=J_N(r_N^*),\qquad \sum_i u_i=0.}
\tag{11}
\]

This is a direct consequence of the established nonlinear bound; it does not require reconstructing the inverse proof on the corrected array. Both the residual and the correction have their previously proved bounds

\[
 X_N(w_N)\le C_M\epsilon_N\to0,
 \qquad
 \|w_N\|_\infty\le C_M\epsilon_N/\sqrt N,
\tag{12}
\]

where \(\epsilon_N=Y_N(f_N(r_N^0))\). Every statement below holds for all sufficiently large integer ranks at this fixed stage.

## Singular-value bound

Let \(\Delta u_i=u_{i+1}-u_i\) be the cyclic particle difference. Boundedness of the weights and periodic Poincaré give, on trace zero,

\[
 \|u\|_2\le C\|N\Delta u\|_2\le C_M X_N(u),
 \qquad Y_N(f)\le C_M\|f\|_2.
\tag{13}
\]

Consequently

\[
 \|N\Delta u\|_2\le C_M\|J_N^*u\|_2,
 \qquad \|(J_N^*|_{\mathbf1^\perp})^{-1}\|_{2\to2}\le C_M.
\tag{14}
\]

Put \(L=1+\log N\), and let \(L_i=b_i^{-1}\), changing comparable fixed-stage constants if necessary. The retained pair guard gives, for circular label separation \(m=m_{ij}\),

\[
 \operatorname{dist}(r_{N,i}^*-r_{N,j}^*,\mathbb Z)
 \ge\frac{c_Mm}{N\Lambda_{ij}},
 \qquad \Lambda_{ij}\le C_ML_i,
 \qquad L_i\le C_ML.
\tag{15}
\]

The complete source derivative is uniformly bounded on the protected fixed-stage tube. The exact cotangent partial fractions and \(\sum_{m\ge1}m^{-2}<\infty\) therefore give

\[
 \sum_j|(J_N^*)_{ij}|\le C_MNL_i^2,
 \qquad \|J_N^*\|_{2\to2}\le C_MNL^2.
\tag{16}
\]

For the second estimate use symmetry and the same absolute column bound. The Gaussian and complete smooth-source terms contribute only \(O_M(1)\) to each row. Integer lift colors are retained in those terms; only the cotangent pole distance is folded.

Choose a real \(N\times d\) matrix \(Q\), \(d=N-1\), with \(Q^TQ=I_d\) and \(Q^T\mathbf1=0\). In its orthonormal coordinates put

\[
 J_Q=Q^TJ_N^*Q,\qquad H_N=Q^TD_r^2\mathcal L_N(r_N^*)Q=NJ_Q.
\tag{17}
\]

Equations (14)–(16) imply

\[
 \boxed{c_MN\le\sigma_{\min}(H_N)
 \le\sigma_{\max}(H_N)\le C_MN^2L^2,
 \qquad \|H_N^{-1}\|\le C_M/N.}
\tag{18}
\]

There is also a lower bound for every singular value. Order singular values increasingly. The nonzero singular values of \(N\Delta\) are \(2N\sin(\pi m/N)\), \(1\le m<N\), and their increasing rearrangement is comparable to \(k\), \(1\le k<N\). The Gram-form comparison in (14) and the min–max principle give

\[
 \sigma_k(H_N)\ge c_MNk,\qquad 1\le k<N.
\tag{19}
\]

No normality of \(J_N^*\) is used: the comparison concerns its positive Gram matrix.

## Determinant bound without a logarithmic loss

Take determinants of the Gram comparison in (14). The exact cyclic product is

\[
 \prod_{m=1}^{N-1}2N\sin(\pi m/N)=N^N.
\tag{20}
\]

Hence

\[
 |\det J_Q|\ge c_M^{N-1}N^N.
\tag{21}
\]

For the upper bound, let \(P=N^{-1}\mathbf1\mathbf1^T\). Pair symmetry and translation invariance imply that \(J_N^*+P\), in the orthonormal decomposition \(\mathbb C\mathbf1\oplus\mathbf1^\perp\), is \(1\oplus J_Q\). Therefore its determinant is \(\det J_Q\). By (16), the Euclidean norm of row \(i\) is at most \(C_MNL_i^2\). Hadamard's inequality gives

\[
 |\det J_Q|\le(C_MN)^N\prod_iL_i^2.
\tag{22}
\]

The endpoint logarithm has an integrable logarithm of its own:

\[
 \sum_i\log L_i\le C_MN.
\tag{23}
\]

For example, decompose each endpoint collar into label annuli with \(j_i/N\asymp2^{-n}\). There are \(O_M(N2^{-n})\) labels and \(L_i\le C_M(n+1)\) on that annulus; \(\sum_n2^{-n}\log(n+1)<\infty\). The bounded number of first labels contributes only \(O_M(\log\log N)\), which is absorbed in (23). This retains the small seam fraction instead of using the maximum weight at every row.

Combining (21)–(23) and (17),

\[
 \boxed{
 e^{-C_MN}N^N\le|\det J_Q|\le e^{C_MN}N^N,
 \qquad
 e^{-C_MN}N^{2N-1}\le|\det H_N|
 \le e^{C_MN}N^{2N-1}.
 }
\tag{24}
\]

In particular

\[
 \log|\det H_N|=(2N-1)\log N+O_M(N),
 \qquad
 |\det H_N|^{-1/2}=N^{-N+1/2}e^{O_M(N)}.
\tag{25}
\]

This is an absolute determinant estimate; it does not determine its complex phase. A formal Gaussian normalization has no \(N^2\)-scale logarithmic cost from this determinant, but evaluating a signed local integral still requires its specified chain and volume form.

## Independent trace coordinate

For the actual independent coordinates \(y=(r_1,\ldots,r_d)\), with \(r_N=-\sum_{i=1}^d y_i\), let

\[
 B=(e_1-e_N,\ldots,e_d-e_N),
 \qquad B^TB=I_d+\mathbf1_d\mathbf1_d^T.
\tag{26}
\]

Its smallest singular value is at least one, its largest is \(\sqrt N\), and \(\det(B^TB)=N\). Writing \(B=QR\), with \(R\) real, gives

\[
 H_B=B^T(NJ_N^*)B=R^TH_NR,
 \qquad
 \boxed{\det H_B=N\det H_N.}
\tag{27}
\]

Thus

\[
 c_MN\le\sigma_{\min}(H_B),\qquad
 \sigma_{\max}(H_B)\le C_MN^3L^2,
 \qquad
 |\det H_B|=N^{2N}e^{O_M(N)}.
\tag{28}
\]

More generally, each ordered singular value is between \(\sigma_k(H_N)\) and \(N\sigma_k(H_N)\). The chart volume satisfies
\(d^dy=N^{-1/2}d\mathrm{vol}_Q\); its factor agrees exactly with the square root of (27).

The normalized force Jacobian obtained by keeping only the first \(d\) force components is a different matrix. If \(E=(e_1,\ldots,e_d)\) and \(M_N=E^TJ_N^*B\), then \(M_N\) is similar to \(J_Q\), whereas

\[
 \nabla_y\mathcal L_N=N(f_i-f_N)_{i\le d},
 \qquad H_B=N(I_d+\mathbf1_d\mathbf1_d^T)M_N.
\tag{29}
\]

Consequently \(\det H_B=N^N\det M_N\). Equating the chart action Hessian to \(NM_N\) would miss the factor \(N\) in (27).

The physical holonomy coordinate is \(u=\tau r\). In corresponding trace charts, the exact scalar transformations are

\[
 H_u=\tau^{-2}H_r,\qquad
 H_{2\pi u}=(2\pi\tau)^{-2}H_r,\qquad
 H_{\log z}=(2\pi i\tau)^{-2}H_r.
\tag{30}
\]

Here \(|\tau|^2=2/75\), so the singular-value factors are fixed constants independent of rank. The [equal-period Chern–Simons coordinate](finite-beta-compact.md) is \(x=ir\), giving \(H_x=-H_r\). All additive-coordinate volume Jacobians are constant and add no Hessian term.

For completeness, in independent multiplicative coordinates \(z_1,\ldots,z_d\), with \(z_N=(\prod_{i\le d}z_i)^{-1}\), stationarity removes the second-derivative term in the coordinate chain rule. With \(D_z=\operatorname{diag}(z_1,\ldots,z_d)\),

\[
 H_z=(2\pi i\tau)^{-2}D_z^{-1}H_BD_z^{-1},
 \qquad
 \det H_z=(2\pi i\tau)^{-2d}z_N^2N\det H_N.
\tag{31}
\]

The actual positions remain in a fixed bounded set at a fixed stage, so \(D_z\) and its inverse have bounded norms. These transformations preserve the polynomial singular-value bounds and the \(N\log N\) determinant scale. Equation (31) treats the same scalar action with the invariant holonomy measure kept separately. Absorbing \(\prod dz_i/z_i\) into a scalar density relative to \(\prod dz_i\) changes that scalar function and is a distinct convention.

## Derivative bound and protected radius

There is a fixed-stage \(c_M>0\) such that the Euclidean trace-zero ball

\[
 \|h\|_2\le\frac{c_M}{NL}
\tag{32}
\]

around \(r_N^*\) contains no vector divisor and remains in the complete source tube. Indeed, every pair displacement changes by at most \(\sqrt2\|h\|_2\), while (15) gives minimum divisor distance \(c_M/(NL)\). The complete action therefore has one holomorphic branch on this ball.

For any integer \(p\ge2\), its \(p\)-linear derivative is the sum of the pair derivatives multiplied by \(p\) particle differences. The pole part obeys

\[
 |K_{\delta_N}^{(p)}(s)|
 \le C^p(p-1)!\sum_{n\in\mathbb Z}|s-n|^{-p}
\tag{33}
\]

up to the complete analytic source, where \(K_\delta'=F_\delta\). Uniform Cauchy estimates on a slightly larger fixed source tube bound the latter derivatives by \(C_M^p p!\). All constants remain uniform in \(\delta_N\).

To avoid an unnecessary factor from counting all pairs, bound \(p-2\) directional differences by \(\sqrt2\) times their Euclidean vector norms. Apply weighted Cauchy–Schwarz to the remaining two, using the maximum weighted row sum. The pair guard and \(\sum_{m\ge1}m^{-p}<\infty\) give that row sum at most \(C_M^p(p-1)!(NL)^p\); the complete analytic part contributes only \(C_M^pp!N\). Thus, on a smaller fixed fraction of (32),

\[
 \boxed{
 \|D^p\mathcal L_N\|\le C_M^pp!(NL)^p\quad(p\ge2),
 \qquad
 \|D^3\mathcal L_N\|\le C_MN^3L^3.
 }
\tag{34}
\]

These are Euclidean multilinear operator norms, also valid after the orthonormal trace restriction. In particular

\[
 \|H_N(h)-H_N(0)\|\le C_MN^3L^3\|h\|_2,
\tag{35}
\]

and a radius

\[
 \boxed{R_N=\frac{c_M}{N^2L^3}}
\tag{36}
\]

can be chosen so that \(\sigma_{\min}(H_N(h))\ge c_MN/2\) throughout the ball of radius \(R_N\). The action Taylor remainder there is bounded by \(C_MN^3L^3\|h\|_2^3\). These bounds provide polynomial scales for a quantitative holomorphic Morse construction; they do not choose its integration chain.

In particular, no assertion about the Hessian of a real-part energy is needed, no coordinate-chain-rule residual survives at the exact critical point, and the complete action's constant normalization is retained separately from its derivatives. The new conclusion is a polynomially controlled, nondegenerate finite-particle critical point, conditional on the same exact-path Bloch input as batch 42. Its participation in the original integral remains a separate problem.
