# Completed four-charge period before gauge integration

Date: 2026-10-28. Ninth analytic batch. Status: the complete four-fugacity period and its original bounded charge window are controlled on explicit positive-density gauge boxes. Their subsequent gauge total variation exceeds the gravitational entropy at both small-charge targets. A legal gauge deformation also gives a positive quadratic-rate debit for an actual analytic neighborhood contribution. The full signed gauge integral remains unresolved. The new derivation awaits independent review.

The full unit entry, current report, and [eighth-batch proposal](../tmp/scalar-response-proposal.md) were reread. Two analytic specialists developed the [global scalar-phase construction](scalar-global-period.md) and the [complete coefficient filter](scalar-window-filter.md). The constructive branch supplied the [filtered gauge debit](filtered-gauge-debit.md) after coordination on the complete witness. The proposal remains a historical local calculation; the global construction below is a different, completed argument. No numerical optimization, independent proof review, report edit, or commit was performed by this branch.

## Result

The scalar-response repair can be completed, but the earlier nonglobal transverse witness is not the appropriate starting point. Its scalar action has a fixed-size competitor that a high-frequency correction of size \(O(M^{-1})\) cannot remove. The successful construction begins at an explicit **global** four-phase maximum and aligns an auxiliary fast phase with the physical scalar phase.

For either

\[
\alpha_B=(1,B,B,0),\qquad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\tag{1}
\]

there is a sufficiently large fixed integer \(M\), a strict physical fugacity torus with

\[
|x|=e^{-1/(10M)}<1,
\tag{2}
\]

and a smooth strictly positive gauge density for which the entire mean-field coefficient action has exactly two nondegenerate conjugate global saddles. Both satisfy all four complex charge equations. The complete finite-rank coefficient is the sum of both saddle amplitudes with a controlled remainder; no scalar phase arc or competing saddle is omitted.

Two adjacent **original scalar charges** prevent cancellation of that conjugate pair through every integer rank. With the full Haar energy included, the resulting pre-gauge coefficient-window rate is

\[
\mathfrak A_{B,M}
=B\left[\log\frac{225}{17}+\frac{208}{255}\right]
+O(M^{-1})
>\widehat s_{\rm dress}(\alpha_B).
\tag{3}
\]

This removes the scalar-extraction gap in the preceding transverse-only obstruction. It excludes all fugacity-only contour representations that take gauge total variation after completing the four original coefficients. It is **not** a lower bound on the signed gauge-integrated index.

## Original coefficient and window

Always impose \(q=xuv/p\). Define the exact gauge-integrand coefficient by

\[
C_N(U;a)=[x^{a_1}u^{a_2}v^{a_3}p^{a_4}]
\exp\left[
\sum_{m\ge1}\frac{f_m(x,u,v,p)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right].
\tag{4}
\]

The original coefficient is

\[
c_N(a)=\int_{SU(N)}C_N(U;a)\,dU.
\tag{5}
\]

For the original charge window \(W_{N,\epsilon}(\alpha_B)\), put

\[
\mathcal V_{N,\epsilon}(\alpha_B)
=1+\int_{SU(N)}dU
\sum_{a\in W_{N,\epsilon}(\alpha_B)}|C_N(U;a)|.
\tag{6}
\]

The precise consequence of the construction is

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log\mathcal V_{N,\epsilon}(\alpha_B)
\ge\mathfrak A_{B,M}
>\widehat s_{\rm dress}(\alpha_B).}
\tag{7}
\]

Only the two charges

\[
a_N=(N^2,L_N,L_N,0),\qquad a_N+e_x,
\qquad L_N=\operatorname{round}(BN^2),
\tag{8}
\]

are needed for (7). Both lie in every prescribed intensive window for all sufficiently large ranks. There is no special rank subsequence and no fixed-width replacement for the shrinking window.

The triangle inequality gives the original coefficient window an upper bound by (6), not a lower bound. This direction is essential.

## Exact global base

The global first-mode phase calculation supplies a convenient rational point. Set

\[
\lambda_0=\frac14,\qquad t_0=\frac{\sqrt{17}}{15},
\]
\[
x_0=\frac{161-240i}{289},\qquad
u_0=v_0=-\frac{1+4i}{15},\qquad
p_0=q_0=\frac{47+52i}{255}.
\tag{9}
\]

All four transverse magnitudes are \(t_0\), \(|x_0|=1\), and \(p_0q_0=x_0u_0v_0\). The point and its conjugate are the only global maximizers of \(\operatorname{Re}f_1\) on this complete physical four-phase torus. Their real phase Hessians are strictly negative definite. This boundary point is used only to construct the limiting parameters; no original finite-rank scalar contour is placed on \(|x|=1\).

Direct physical differentiation gives

\[
D_uf_1=D_vf_1=\frac{2040}{2197},\qquad
D_pf_1=0,\qquad
D_xf_1=\frac{4913}{2197},
\]
\[
f_1-1=\frac{128-240i}{169}.
\tag{10}
\]

Choose

\[
w_0=B\frac{2197}{2040}<\frac15,
\qquad
R_0=w_0D_xf_1=B\frac{4913}{2040}<\frac12.
\tag{11}
\]

Then the two transverse electric responses equal \(B\), the angular response vanishes, and the missing scalar response \(1-R_0\) is positive real. Set

\[
C_0=1+\frac{322}{289}w_0>1,
\qquad
Q_0=\frac{1-R_0}{C_0+1-R_0}\in(0,1/2),
\]
\[
\eta_0^2=e^{1/10}Q_0<\frac59.
\tag{12}
\]

These strict inequalities leave room for all subsequent \(O(M^{-1})\) adjustments.

## Positive density and complete fast phase

Use the actual positive probability density

\[
\boxed{
d\rho_M(\varphi)=
\bigl(1+2\sqrt{w_M}\cos\varphi\bigr)
P_{\eta_M}(M\varphi)\frac{d\varphi}{2\pi},
\qquad
P_\eta(s)=\frac{1-\eta^2}{1-2\eta\cos s+\eta^2},}
\tag{13}
\]

where \(w_M=w_0+O(M^{-1})\) and \(\eta_M^2=\eta_0^2+O(M^{-1})\). Its nonzero positive moments are

\[
z_1=\sqrt{w_M},\qquad
z_{kM}=\eta_M^k,\qquad
z_{kM\pm1}=\sqrt{w_M}\,\eta_M^k.
\tag{14}
\]

For large fixed \(M\), the density stays bounded above and below by positive constants. Its full mean-field source is

\[
\mathcal S_M(X)=\sum_{m\ge1}\frac{|z_m|^2}{m}f_m(X).
\tag{15}
\]

The occupied high modes are not dropped. Introduce an auxiliary variable \(Y\) by replacing \(x^{kM+j}\) with \(x^jY^k\) for \(j=0,\pm1\) in each such physical mode, including its occurrence inside \(q^{kM+j}\). Call the resulting full source \(\widehat{\mathcal S}_M(X;Y)\). Its exact physical restriction is

\[
\widehat{\mathcal S}_M(X;x^M)=\mathcal S_M(X).
\tag{16}
\]

The auxiliary torus has \(|Y|=e^{-1/10}\) and five independent phases. The complete high scalar source has the uniform expansion

\[
\widehat{\mathcal S}_M
=w_Mf_1(X)
-\frac{1+w_M(x+x^{-1})}{M}
\log(1-\eta_M^2Y)
+O(M^{-2})+O(T_1^M),
\tag{17}
\]

on a fixed strict transverse neighborhood, for some \(T_1<1\). The exponentially small term includes every high regular mode. The logarithm is its analytic branch from \(Y=0\). The global proof controls the needed derivatives as well as the value in (17).

The extended torus has exactly two conjugate global maxima: the slow phases stay near (9), and the fast phase stays near \(\arg Y=0\). Their slow Hessian is positive definite after changing the sign of the phase Hessian; their fast curvature is positive of order \(M^{-1}\). The original first-mode global gap and the complete fast-phase maximum exclude every other phase sector.

## Charge match and exact alignment

At an extended phase maximum, all phase derivatives vanish. Hence the original physical charge responses are real, with scalar derivative

\[
D_x^{\rm phys}=D_x+M D_Y.
\tag{18}
\]

The three transverse radii and \(\eta_M^2\) solve the four real charge equations, leaving \(w_M\) free. The transverse radius map is nondegenerate. More generally, if the holomorphic slow Hessian is \(A+iB\) with \(A>0\), the radius Hessian of its phase-maximized real action is

\[
A+B A^{-1}B>0.
\tag{19}
\]

The limiting scalar derivative with respect to \(\eta^2\) is also strictly positive, by (12). The real implicit-function theorem therefore gives the complete charge match near the rational base.

Let \(\theta_x(w,M)\) and \(\phi(w,M)\) be the slow scalar and fast phases on this charge-matched extended family. The limiting first-mode formulas give a nonzero derivative of \(\theta_x\) with respect to \(w\), whereas \(\phi=O(M^{-1})\). Varying \(w\) by \(O(M^{-1})\) thus solves

\[
\boxed{M\theta_x(w_M,M)-\phi(w_M,M)\in2\pi\mathbb Z.}
\tag{20}
\]

This is exact alignment, for every sufficiently large fixed \(M\). It does not assume that a preselected nearby root is dominant or rely on an irrational scalar phase.

Both extended global maxima now belong to the actual physical torus \(Y=x^M\). Every physical point is an extended-torus point, so no other physical point can have larger real action. The physical maximizers are exactly this conjugate pair. Pullback of the positive extended Hessian gives a positive physical Hessian; its scalar curvature is of order \(M\).

This proves the full global saddle hypothesis needed for the original coefficient integral. All four complex responses equal \((1,B,B,0)\), and the complete complement has a strict real-action gap at each fixed \(M\).

## Complete finite-rank scalar period

Choose well-spaced quantile gauge configurations for (13), with boxes of width \(N^{-5}\). Since \(M\) is fixed and all physical radii are strictly below one, the normalized complete finite-rank source converges to (15), with every fixed derivative, uniformly on these boxes and on a fixed complex neighborhood of the entire four-torus.

The finite-rank source retains \(|\operatorname{Tr}U^m|^2-1\) exactly. The holomorphic implicit-function theorem supplies two exact nearby critical points for the rounded charges (8). Reality of these original gauge-integrand coefficients implies

\[
\theta_{-,N}=-\overline{\theta_{+,N}}.
\tag{21}
\]

Their imaginary displacements agree. One constant imaginary translation of the entire physical four-torus therefore passes through both saddles. At sufficiently large rank this homotopy stays inside the original strict chamber and crosses no scalar or regular-source pole.

Let \(\mathcal A_N(U)\) denote the full four-dimensional Gaussian amplitude at the positive member of the pair, including the Cauchy monomial and the exact finite-rank source. The entire signed periods satisfy

\[
\boxed{
\begin{aligned}
C_N(U;a_N)
&=2\operatorname{Re}\mathcal A_N(U)
+O(N^{-2})|\mathcal A_N(U)|,\\
C_N(U;a_N+e_x)
&=2\operatorname{Re}\bigl(\mathcal A_N(U)/x_{+,N}(U)\bigr)
+O(N^{-2})|\mathcal A_N(U)|.
\end{aligned}}
\tag{22}
\]

Every complementary phase is exponentially smaller. These are complete original four-charge coefficients, not restricted scalar-arc integrals. The local amplitude contains the factor \((2\pi N^2)^{-2}(\det H_N)^{-1/2}\), with a nonzero Gaussian branch and a uniform relative expansion.

If \(x_{+,N}=r_{+,N}e^{i\vartheta_N}\), the elementary two-offset inequality gives

\[
\boxed{
|C_N(U;a_N)|^2+r_{+,N}^2|C_N(U;a_N+e_x)|^2
\ge\{4(1-|\cos\vartheta_N|)+o(1)\}|\mathcal A_N(U)|^2.}
\tag{23}
\]

At the rational base the constant is \(512/289\), and it remains bounded away from zero. Thus a rank-dependent cosine zero cannot cancel both neighboring original scalar coefficients. The general finite-packet filter in the helper uses the same argument with a finite interpolation matrix; no potentially dominant saddle is deleted.

## Haar energy and separation

The quantile boxes have Haar logarithmic rate

\[
-\mathcal H(\rho_M),\qquad
\mathcal H(\rho_M)=\sum_{m\ge1}\frac{|z_m|^2}{m}<\infty.
\]

Their volume, Vandermonde diagonal correction, and Weyl normalization cost only \(O_M(N\log N)\) in the logarithm. Integrating (23) over these boxes yields (7), with

\[
\mathfrak A_{B,M}
=\operatorname{Re}\sum_{m\ge1}
\frac{|z_m|^2}{m}\{f_m(X_{+,M})-1\}
-\alpha_B\cdot\log R_M.
\tag{24}
\]

Every mode in this expression is retained. The original SU subtraction already belongs to the finite-rank amplitude; the common center circle in the usual U-eigenvalue lift integrates to one and adds no U(1) theory.

The high scalar and Haar action, scalar Cauchy cost, and parameter displacement are \(O(M^{-1})\), while the high regular source is exponentially small. Equations (9)–(11) therefore give precisely (3). The comparison can be made without decimal optimization:

\[
\log\frac{225}{17}+\frac{208}{255}
>\frac{12}{5}+\frac{208}{255}
=\frac{164}{51}.
\tag{25}
\]

Here \(225/17>12\), and the first two positive atanh terms give \(\log12>12/5\). The two fixed gravitational ratios satisfy

\[
\frac{\widehat s_{\rm dress}(1,B,B,0)}B
<\begin{cases}31/10,&B=1035/21296,\\3,&B=544/3375.\end{cases}
\tag{26}
\]

The limiting gaps are thus greater than \(59B/510\) and \(11B/51\), respectively. In particular, after choosing sufficiently large fixed \(M\), one may retain the common strict margin

\[
\mathfrak A_{B,M}>\widehat s_{\rm dress}(\alpha_B)+\frac B{20}.
\tag{27}
\]

The construction fixes \(M\), the density, and the interior radii before taking \(N\to\infty\). Taking a larger fixed \(M\) controls the displayed approximation error; no growing-frequency rank limit is hidden in (7).

## Exact scalar identity retained

The scalar helper also gives an independent finite identity for every unitary gauge configuration. The complete regular-source transverse coefficient

\[
P_{N,L}(U;x)=[u^Lv^Lp^0]
\exp\left[\sum_{m\ge1}\frac{g_m(X)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right]
\]

is a scalar polynomial of degree at most \(3L\). With

\[
E_N(U;x)=\exp\left[\sum_{m\ge1}
\frac{|\operatorname{Tr}U^m|^2}{m}x^m\right],
\]

the exact original four-charge coefficient is

\[
\boxed{
C_N(U;(K,L,L,0))=[x^K](1-x)E_N(U;x)P_{N,L}(U;x).}
\tag{28}
\]

The factor \(1-x\) is the scalar SU subtraction. The scalar coefficients of \(E_N\) are positive, but the polynomial coefficients are signed, so (28) alone gives no lower bound. The global contour and two-offset assembly above control that signed convolution.

For the limiting Poisson density, \(E_N\)'s mean-field factor is an exact product over all \(M\) auxiliary roots. The helper keeps its complete finite-rank correction and distinguishes those roots outside the unit disk from the original gauge-dependent scalar poles. No original scalar contour is moved across its unit-circle pole set in this proof.

## Necessary signed gauge calculation

The remaining difference between (7) and the original entropy is the signed gauge integration (5). For each fixed \(U\), any complete homologous four-fugacity representation equals (4). Its total variation is at least \(|C_N(U;a)|\). Consequently finite fugacity-radius changes, gauge-dependent fugacity graphs, or complete auxiliary-variable fibers cannot remove (7) if gauge modulus is subsequently taken on the same original gauge cycle. A deformation crossing fugacity poles must restore its complete oriented residue current and has the same limitation.

There is also an explicit force reason not to treat these gauge boxes as an index saddle. For a positive density, the full imaginary gauge force is

\[
v(\varphi)=-2\sum_{m\ge1}\operatorname{Im}f_m(X)
\operatorname{Im}(e^{im\varphi}\overline{z_m}).
\tag{29}
\]

At the fixed interior scalar radius, this series converges smoothly. If \(\rho_M\ge a>0\), Fourier orthogonality gives

\[
\int v^2\,d\rho_M
\ge2a\sum_{m\ge1}(\operatorname{Im}f_m)^2|z_m|^2
\ge2a\,w_M(\operatorname{Im}f_1)^2>0.
\tag{30}
\]

The limiting first-mode imaginary part is \(-240/169\). Thus matching all four fugacity equations does not restore gauge stationarity. The known full-support criterion in [stationary-gauge-moment.md](stationary-gauge-moment.md) reaches the same conclusion.

A genuinely coupled change of the gauge cycle, or cancellation in the original signed gauge integral, remains available. At this fixed interior scalar radius, the constructive companion now quantifies one actual such contribution.

## Actual filtered gauge debit

The [filtered-gauge proof](filtered-gauge-debit.md) constructs a common-scaling-invariant holomorphic trace-polynomial filter \(\Phi_N\). On the original unitary cycle, \(0\le\Phi_N\le1\); it is exponentially close to one near the rotation orbit of (13) and exponentially small outside a larger fixed finite-moment neighborhood. It is independent of fugacity, so the original coefficients split exactly as

\[
\boxed{
c_N(a)=c_N^\Phi(a)+c_N^{\,1-\Phi}(a),
\qquad
c_N^\Phi(a)=[X^a]\int_{SU(N)}
\Phi_N(U)e^{S_N(X,U)}\,dU.}
\tag{31}
\]

Here \(S_N\) is the entire original source in (4), including the SU subtraction. Define the same-filter Cauchy modulus by

\[
\mathfrak M_N^\Phi=
\int_{\mathbb T^4}\int_{SU(N)}
\Phi_N(U)|e^{S_N(R_Me^{i\theta},U)}|
\,dU\,\frac{d^4\theta}{(2\pi)^4}.
\tag{32}
\]

There are explicitly constructed constants \(d_M>0\) and \(C_M<\infty\), independent of rank, such that every original integer four-charge coefficient satisfies

\[
\boxed{
|c_N^\Phi(a)|
\le R_M^{-a}\mathfrak M_N^\Phi
\exp\{-d_MN^2+C_MN\log(N+1)\}.}
\tag{33}
\]

The proof uses the complete phase-force graph

\[
\varphi_i\longmapsto\varphi_i+i s_M v_i,
\qquad
v_i=\frac1N\operatorname{Im}\partial_{\varphi_i}S_N,
\tag{34}
\]

with a fixed positive step at the chosen interior radius. Its sum is zero, so SU is preserved. A uniform Lipschitz bound keeps coincident eigenvalues on their Haar zeros; strict radius clearance excludes every scalar and regular-source pole. The entire source action decreases by \(-s_MN^2Q_N+O_M(s_M^2N^2)\), where \(Q_N=N^{-1}\sum_i v_i^2\). The holomorphic Bernstein filter has only quadratic transport cost in \(s_M\), and its leakage is retained and bounded. The full original four-phase Cauchy integral is completed using the global external gap already proved above.

Equation (33) is a genuine signed estimate for the actual filtered coefficient in (31), relative to its **own** full phase-and-gauge modulus (32). It is not a statement that the completed-period witness rate \(\mathfrak A_{B,M}\) drops by \(d_M\). The rate of (32) has not been identified with the central density's rate, and its maximum can be larger. Neither the debit size nor the remaining coefficient \(c_N^{\,1-\Phi}\) has been bounded sufficiently to obtain a below-gravity result.

## Scope

The complete scalar period and original bounded charge filter are now evaluated: the obstruction is no longer conditional on an unextracted scalar fugacity, a selected scalar root, or an unverified global saddle. All physical source modes, the full SU subtraction, the actual four charges, and the prescribed rank/window order remain present.

The main theorem is a lower bound on the gauge total variation of complete pre-gauge coefficients. The separate filtered theorem gives an actual positive signed debit relative to a precisely retained Cauchy modulus, with its complement still present. The original full signed gauge integral remains unevaluated. No original coefficient lower bound, new equality region, or counterexample to the universal entropy proposition follows from these results.
