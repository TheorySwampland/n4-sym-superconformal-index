# Exact trace fiber and local signed core

Date: 2026-10-25. Batch 41. The terminal local conditional cycle can be constructed on the exact finite-rank angular trace sheet \(\sum_i\theta_i=0\). A common angular centering gives an explicit holomorphic chart from the real traceless hyperplane. Its Jacobian is nonzero, it preserves every physical pair difference, and its action has an analytic quadratic reference with an \(O((1+R)^3/N)\) remainder. The certified trace-restricted Hessian is exactly the Hessian of this chart.

After the [finite-head descending-core construction](finite-beta-finite-head-descending-core-41.md) is applied on the traceless reference space, the existing ambient positive-gas and quadratic-phase estimates imply a signed nonzero trace-fiber asymptotic. The reduction uses exact Gaussian trace separation and a uniform small-translation estimate; it does not condition a weak central limit theorem at one point. This is a local chain in the trace sheet, without an assertion about its incidence in the original full physical cycle.

## Exact trace-preserving flow

First, the statistic-fiber construction of [batch 38](finite-beta-collective-flow-jacobian-38.md) applies directly to

\[
T_N(X)=\sum_i\chi(x_i),\qquad \mu[\chi]=0.
\tag{1}
\]

The terminal transport has nonzero derivative on a common complex neighborhood. For a holomorphic scalar velocity \(h\) with \(\mu[\chi'h]=0\), set

\[
A_N(X)=\frac1N\sum_i\chi'(x_i)h(x_i),
\qquad
\dot x_i=\frac{\ell(X)}N
\left[h(x_i)-\frac{A_N(X)}{\chi'(x_i)}\right].
\tag{2}
\]

Here \(\ell\) is an analytic linear statistic of size \(O(R)\). Then \(\dot T_N=0\) exactly. The correcting velocity \(1/\chi'\) has pointwise normalization \(\chi'(1/\chi')=1\), so no empirical denominator is needed. On the analytic fluctuation tube, \(A_N=O(R/N)\), and the correction in (2) is \(O(R^2/N^2)\) per particle. A fixed finite sum of such fields has the same properties.

This is a common time-dependent analytic scalar field for all particles. ODE uniqueness gives an injective flow, collision preservation follows from the scalar divided-difference equation, and the \(O(R/N)\) displacement preserves the established noncoincidence-divisor clearance. Since the flow fixes \(T_N\), its ambient Jacobian also gives its Jacobian on the holomorphic fiber when volume is written as \(dT_N\wedge\Omega_N\). Thus exact trace preservation is not the obstruction. A suitable real middle-dimensional reference chain in that complex fiber still has to be supplied.

## Common-centering chart

Let

\[
\mathcal V_N=\{X\in\mathbb C^N:\sum_i x_i=0\},
\qquad
m_\chi(X)=\frac1N\sum_i\chi(x_i),
\]

\[
\boxed{\qquad
F_N(X)_i=\chi(x_i)-m_\chi(X),\qquad X\in\mathcal V_N.
\qquad}
\tag{3}
\]

The real part \(\mathcal V_N\cap I^N\), for a sufficiently small enlarged interval \(I\supset[-1,1]\), has the required real dimension \(N-1\). Its image satisfies \(\sum_iF_N(X)_i=0\) exactly. Moreover,

\[
F_N(X)_i-F_N(X)_j=\chi(x_i)-\chi(x_j).
\tag{4}
\]

Every complete physical pair factor, including the original regulator, is therefore unchanged by the centering itself. On an analytic fluctuation region of radius \(R\), \(m_\chi=O(R/N)\).

Use the holomorphic fiber forms determined by \(d(\sum x_i)\wedge\Omega_x=d^NX\) and \(d(\sum\theta_i)\wedge\Omega_\theta=d^N\theta\), with compatible orientations. Extend (3) off \(\mathcal V_N\) by adding \(N^{-1}\sum_i x_i\) to every output coordinate. This extension preserves the total trace, and the determinant lemma gives the exact restricted Jacobian

\[
\boxed{\quad
F_N^*\Omega_\theta
=B_N(X)\prod_i\chi'(x_i)\,\Omega_x,
\qquad
B_N(X)=\frac1N\sum_i\frac1{\chi'(x_i)}.
\quad}
\tag{5}
\]

The [terminal transport certificate](finite-beta-terminal-contour-transfer-40.md) gives constants \(m,M>0\) with \(\operatorname{Re}\chi'>m\) and \(|\chi'|<M\) on the chosen complex neighborhood. Hence

\[
\operatorname{Re}B_N>m/M^2,
\qquad
B_0:=\mu[1/\chi']\ne0,
\qquad
B_N=B_0+O(R/N).
\tag{6}
\]

This proves local nonsingularity. It also gives injectivity on the moderate tube. If two configurations have the same image, their uncentered angular coordinates differ by one common shift \(c=O(R/N)\). Their preimages satisfy the scalar equation \(\sum_i\chi^{-1}(\chi(x_i)+c)=0\). On the common small shift disk its derivative has strictly positive real part, by (6), so it has at most one solution. That solution is \(c=0\). No particle-spacing lower bound is used.

## Action and reduced Hessian

Put \(L_f=\sum_i f(\chi(x_i))-N\mu[f\circ\chi]\) for a physical observable \(f\), and write \(L_\theta=\sum_i\chi(x_i)\). The pair interaction is unchanged by (4). The change of the first-mode source is exactly

\[
2Ng\sum_i\left[\cos(\chi(x_i)-m_\chi)-\cos\chi(x_i)\right].
\tag{7}
\]

Taylor expansion, with \(\mu[\sin\theta]=\mu[\theta]=0\), yields

\[
2gL_\theta L_{\sin\theta}-g\mu_1L_\theta^2
+O\!\left(\frac{(1+R)^3}{N}\right).
\tag{8}
\]

All tests are analytic on the existing common domain. The logarithm of \(B_N/B_0\) contributes only \(O(R/N)\). Thus the exact centered form of the physical conditional integrand becomes, on \(\mathcal V_N\),

\[
F_N^*\omega_N^{\rm tr}
=\mathcal D_N B_0\Delta(X)^2
\exp\left[-2N\sum_i x_i^2+\frac12\nu_X^{\otimes2}[K_{\rm c}]
+\mathcal R_N(X)\right]\Omega_x,
\quad
|\mathcal R_N|\le C\frac{(1+R)^3}{N},
\tag{9}
\]

\[
K_{\rm c}(x,y)=K_\chi(x,y)
+2g\bigl[\chi(x)\sin\chi(y)+\sin\chi(x)\chi(y)\bigr]
-2g\mu_1\chi(x)\chi(y).
\tag{10}
\]

The deterministic factor \(\mathcal D_N\) includes the same physical normalization as the ambient core. Other fixed conventions for the angular trace measure only change a known nonzero deterministic factor.

For the Hilbert-space statement, let \(t=\ell_\theta\), let \(u=y_{\rm tr}\) be the translation response, and put

\[
P=I-ut^T,
\qquad
\mathscr V=e_1^\perp,
\qquad
W=\ker t^T.
\tag{11}
\]

The [Ward identity](finite-beta-terminal-odd-ward-41.md) gives \(t^Tu=1\), \(Hu=2g\ell_{\sin\theta}\), and

\[
e_1^Tu=2\mu[1/\chi']=2B_0\ne0.
\tag{12}
\]

Consequently \(P|_{\mathscr V}:\mathscr V\to W\) is a bounded isomorphism; its inverse sends \(y\in W\) to \(y-u(e_1^Ty)/(e_1^Tu)\). The Hessian represented by (10) on \(\mathscr V\) is exactly

\[
H_{\rm c}=(P|_{\mathscr V})^T H(P|_{\mathscr V}).
\tag{13}
\]

It is boundedly nondegenerate because the terminal restriction to \(W\) was certified in the Ward note. It is identity plus an analytic trace-class perturbation. At finite rank, \(\nu_X[T_1]=0\) exactly on \(\mathcal V_N\), so deleting the first positive-index Chebyshev row and column of \(K_{\rm c}\) leaves (9) unchanged. This supplies an ambient analytic kernel with precisely zero first row and column.

The finite-head construction can therefore be applied on \(\mathscr V\), extending the final operator by the identity on \(\mathbb Ce_1\). Its particle flow can preserve \(\sum_i x_i=0\) exactly: for each velocity with \(\mu[h]=0\), replace \(h(x_i)\) by \(h(x_i)-N^{-1}\sum_jh(x_j)\). This is (2) with \(\chi(x)=x\). Composing that flow with (3) gives a literal trace-zero physical chain. The companion finite-head theorem supplies the full Jacobian and the same \(O((1+R)^3/N)\) action error, with an accretive analytic reference kernel.

## Trace separation lemma

Here is the needed asymptotic reduction. Let \(K_*\) be a symmetric analytic reference kernel whose first positive-index Chebyshev row and column vanish, and suppose its real Hessian has a strict positive gap. The ambient centered model is

\[
q_N(X)=\Delta(X)^2\exp\left[-2N\sum_i x_i^2+\frac12\nu_X^{\otimes2}[K_*]\right].
\tag{14}
\]

The real part of \(K_*\) gives the positive reference. Its exact semicircle equilibrium, exterior gap, analytic fluctuation bound, and Gaussian quadratic-phase limit are the existing [batch-34 inputs](finite-beta-quadratic-gaussian-continuation-34.md). The finite-head rotation of (13) supplies these hypotheses after a sufficiently small core enlargement.

Decompose real configurations uniquely as

\[
X=Y+\frac TN\mathbf1,
\qquad \sum_iY_i=0,
\qquad T=\sum_iX_i.
\tag{15}
\]

The Vandermonde and the Gaussian factor obey the exact identities

\[
\Delta(X)=\Delta(Y),
\qquad
e^{-2N\sum_iX_i^2}=e^{-2N\sum_iY_i^2}e^{-2T^2}.
\tag{16}
\]

With the fiber convention of (5), the volume also factors as \(dT\wedge\Omega_Y\). For the pure Gaussian model this is exact independence of the traceless configuration and the trace, with \(\xi_1=2T\) a standard normal variable.

For \(f_k=2T_k/\sqrt{k}\), semicircle orthogonality gives \(\mu[f_k']=0\) for \(k\ge2\). Thus, uniformly when the analytic fluctuation size of \(Y\) and \(|T|\) are at most \(R\),

\[
\xi_k(X)-\xi_k(Y)
=O_k\!\left(\frac{|T|R+T^2}{N}\right),\quad k\ge2.
\tag{17}
\]

Nested analytic norms sum these errors against the exponentially decaying kernel coefficients. The absent first row and column remove the otherwise order-one trace contribution. Hence

\[
\boxed{\quad
q_N(Y+T\mathbf1/N)
=q_N(Y)e^{-2T^2}
\exp O\!\left(\frac{(1+R)^3}{N}\right),
\quad}
\tag{18}
\]

for both the signed weight and its positive reference, on the same product tube.

Choose \(R_N=N^a\), \(0<a<1/3\), and nested enlarged real cores \(I_0\Subset I_1\Subset I_2\), all containing the semicircle support. The product tube has \(Y\in\mathcal V_N\cap I_1^N\), analytic fluctuation size at most \(R_N\), and \(|T|\le R_N\). Its image lies in \(I_2^N\) for large \(N\). It contains every configuration in a smaller ambient moderate tube inside \(I_0^N\), after adjusting the fixed norm constants. The uniform analytic second-moment bound controls the fluctuation complement. The remaining endpoint localization is supplied by the speed-\(N\) support large-deviation estimate in [Borot--Guionnet--Kozlowski, Lemma 3.1 and its following core-restriction consequence](https://arxiv.org/html/1312.6664#S3.SS1): the fixed exterior effective-potential gap gives \(\mathbb P_N^{\rm R}(\exists i:X_i\notin I_0)\le e^{-cN}\) eventually for some \(c>0\), uniformly on a sufficiently small compact regular family. Thus the product tube has ambient positive mass tending to one. This uses ordinary probabilities of growing tubes, not a local limit theorem for a density at \(T=0\).

Let \(Z_{N,0}^{\rm R}(R_N)\) and \(Z_{N,0}(R_N)\) be the positive and signed integrals over the traceless part of this product tube. Integration of (18) gives

\[
Z_{N,\rm tube}^{\rm R}
=c_NZ_{N,0}^{\rm R}(R_N)(1+o(1)),
\qquad
Z_{N,\rm tube}
=c_N\bigl[Z_{N,0}(R_N)+o(Z_{N,0}^{\rm R}(R_N))\bigr],
\tag{19}
\]

\[
c_N=\int_{-R_N}^{R_N}e^{-2T^2}\,dT
\longrightarrow\sqrt{\pi/2}>0.
\tag{20}
\]

The ambient positive mass outside the tube is \(o(1)\), and the signed/positive ratio of the reference integrand has modulus one. The existing ambient quadratic-phase theorem therefore passes through (19) and gives

\[
\boxed{\quad
\frac{Z_{N,0}(R_N)}{Z_{N,0}^{\rm R}(R_N)}
\longrightarrow G_{\rm tr},
\qquad G_{\rm tr}\ne0.
\quad}
\tag{21}
\]

The decoupled first Gaussian coordinate contributes no quadratic phase; \(G_{\rm tr}\) is the remaining Gaussian determinant factor. The argument is uniform on compact parameter families with the stated analytic and real-gap margins. It proves the needed fiber normalization directly from existing ambient estimates and exact trace separation.

The same thickening also transfers the analytic second-moment bound to the positive reference on the growing traceless tube:

\[
\mathbb E_{N,0}^{\rm R}\mathfrak L_N(Y)^2\le C.
\tag{21a}
\]

Indeed, (17) and \(T=\xi_1(X)/2\) bound \(\mathfrak L_N(Y)\) by a fixed multiple of a nested ambient analytic fluctuation norm on the product tube. Integrate its square using (18), then divide by the positive normalization in (19). This is a bound on the truncated fiber reference actually used here; no untruncated fixed-trace tail theorem is assumed. It supplies the fluctuation input for the companion note's radius-averaged boundary argument.

## Terminal local chain

Apply the finite-head rotation and its exact traceless particle flow \(\Psi_N\) to (13), and set

\[
\Gamma_N^{\rm tr,loc}
=F_N\!\left(\Psi_N\{Y\in\mathcal V_N\cap I_1^N:
\mathfrak L_N(Y)<R_N\}\right).
\tag{22}
\]

This is an injective, permutation-equivariant, real \((N-1)\)-dimensional local chain lying exactly in \(\sum_i\theta_i=0\). Its complete product remains regular, with the ordinary coincidence zeros preserved. Combining (9), the companion finite-head expansion, and (21) gives

\[
\frac{\displaystyle\int_{\Gamma_N^{\rm tr,loc}}\omega_N^{\rm tr}}
{\mathcal D_N B_0\det(S)\,Z_{N,0}^{\rm R}(R_N)}
\longrightarrow G_{\rm tr}\ne0,
\tag{23}
\]

where \(S\) is the fixed finite-rank fluctuation congruence and its nonzero determinant is the collective Jacobian factor. Thus the local trace-fiber integral is eventually nonzero. No numerical inverse norm, finite-rank threshold, or new numerical quadrature is required for this qualitative conclusion.

The trace-fiber construction is separate from the unrestricted local-cycle theorem and does not weaken it. The present chain still has its core and fluctuation boundaries. Equation (23) does not identify its coefficient in the original \(SU(N)\) cycle, remove the complementary physical chains, solve the nonzero outer residual, or prove the full-index asymptotic. It establishes the exact trace constraint and signed local noncancellation that a subsequent physical-cycle argument would need.
