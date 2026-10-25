# Complete action of the positive band limit

Date: 2026-10-25. The endpoint-protected positive band solutions of batch 45 have complete continuum action tending to the triangular value. They also admit trace-zero particle samples at every sufficiently large integer rank whose normalized complete action tends to the same value. The latter samples are quadrature arrays; this note does not assert that their particle forces vanish.

The proof keeps the contact logarithm, every physical source mode, and the original regulator. Its useful analytic input is bounded weak convergence of the two colored densities in \(L^2\), where the logarithmic and ordered contact kernels are compact operators. Weak convergence of probability measures alone would not justify the action limit. A final strain estimate also transfers this action to the exact particle arrays conditional on the native period-injectivity hypothesis in the parallel particle construction. The new deductions await separate independent review.

## Statement

Use the pattern, interface displacement, and positive contour from [the imaginary-interface construction](finite-beta-fast-mixture-imaginary-interface-45.md), [the complete filling construction](finite-beta-fast-mixture-complete-source-filling-45.md), and [the positive band contour](finite-beta-pure-band-positive-contour-45.md). Write \(h=M^{-1}\), and denote the positive lifted measure by

\[
 d\mu_{M,\delta}(r)=dt,
 \qquad r=z_{M,\delta}(t)-q_{M,\delta}(t),
 \qquad 0\le t<1.
 \tag{1}
\]

It has mass one and trace zero. Its folded contour is simple modulo period one; its true interfaces have logarithmic density singularities. Throughout this note, \(M\) is sufficiently large and \(0\le\delta\le\beta/4\), with \(\beta=\pi/\sqrt{15}\).

The continuum action associated with [the exact affine pair identity](finite-beta-affine-pair-normal-form.md) is

\[
\begin{aligned}
 \mathcal E_\delta[\mu]
 ={}&S_\delta-\frac{i\pi}{12}
 +i\pi\int r^2d\mu(r)
 +\frac12\iint\mathscr L(r,s)d\mu(r)d\mu(s)\\
 &+\sum_{n\ge1}\left[
 C_n(L_nP_{-n}-L_{-n}P_n)+V_nP_nP_{-n}\right],\\
 P_n={}&\int e^{2\pi inr}d\mu(r),
 \qquad L_n=\int r e^{2\pi inr}d\mu(r).
\end{aligned}
\tag{2}
\]

Here \(\mathscr L\) is the continued logarithm of \((2\sin\pi(r-s))^2\) specified below. Then

\[
 \boxed{\quad
 \sup_{0\le\delta\le\beta/4}
 |\mathcal E_\delta[\mu_{M,\delta}]-S_\delta|
 \longrightarrow0\qquad(M\longrightarrow\infty).
 \quad}
\tag{3}
\]

There is a sequence of stages \(M(N)\to\infty\), with no divisibility restriction on \(N\), and trace-zero arrays \(r_{1,N},\ldots,r_{N,N}\) sampled on the corresponding positive bands at \(\delta_N=\beta/N^2\), such that

\[
 \frac1{N^2}\operatorname{Log}
 \left[(\tau I_1)^{N-1}
 \prod_{i<j}W_{\delta_N}(p^{r_{i,N}-r_{j,N}})\right]
 \longrightarrow
 S_0=\frac{\pi\sqrt{15}}{10}+\frac{7\pi i}{10}.
\tag{4}
\]

The logarithm in (4) is the explicit sheet inherited from (2) and the exact rank identity. The corresponding real-part statement is independent of that sheet. The empirical measures tend weakly to \((1-|r|)\mathbf1_{[-1,1]}dr\). No pair factor vanishes at these samples.

## The contact sheet on the real reference

Let \(q=q_h\) be the real protected binary pattern, \(d(x)=x-q(x)\), and let \(\rho_h(x)dx\) be its complete stationary complex measure on the real folded circle. At distinct folded points define

\[
\begin{aligned}
 \mathscr L_0(x,s)
 ={}&2\log|2\sin\pi(x-s)|-2\pi i B_q(x,s),\\
 B_q(x,s)
 ={}&\mathbf1_{x>s}(1-q(x))q(s)
 +\mathbf1_{s>x}q(x)(1-q(s)).
\end{aligned}
\tag{5}
\]

This is precisely the positive-contact sheet. For a positive real lifted difference \(u\in(0,2)\), continue from \((1+i\epsilon)u\), \(\epsilon>0\), using

\[
 i\pi-2\pi i u+2\log(1-e^{2\pi i u}).
\tag{6}
\]

Its boundary value is \(2\log|2\sin\pi u|\) for \(0<u<1\), and that value minus \(2\pi i\) for \(1<u<2\). Use symmetry for negative differences. The event \(|d(x)-d(s)|>1\) is exactly the union of the two disjoint ordered color events in (5). Thus no contact phase is removed by folding.

On the reference graph \(z(x)=x+iy(x)\), continue from (5) along \(x+iuy(x)\), \(0\le u\le1\), while keeping the colors fixed. The additional logarithm is

\[
 2\operatorname{Log}
 \frac{\sin\pi(z(x)-z(s))}{\sin\pi(x-s)}.
\tag{7}
\]

Because \(y\) is periodic and \(\|y\|_{\mathrm{Lip}}=\kappa=o(1)\), the ratio in (7) is \(1+O(\kappa)\), uniformly off the periodic diagonal, including near its wrapped copy. The branch tending to zero in (7) is therefore unique and uniformly \(O(\kappa)\). The integer lifts change neither this ratio nor its square. Formula (5), followed by (7) and the endpoint-fixed band deformation, fixes the sheet in (2).

## Compact continuity on the real reference

The [complete coarse-equation calculation](finite-beta-fast-mixture-coarse-equation-44.md) gives, uniformly in the regulator,

\[
 \rho_h=1+iHd_h+e_h,
 \qquad \|e_h\|_2\le Ch,
 \qquad \|\rho_h\|_2\le C.
\tag{8}
\]

For clarity, the colored weak limits used here follow directly from its Fourier cancellation. The protected pattern has \((d_h)_0=0\) and \((d_h)_n\to0\) for each fixed \(n\). For \(n>0\),

\[
 (d_hHd_h)_n=-i\sum_{j=1}^{n-1}(d_h)_j(d_h)_{n-j},
 \qquad (d_hHd_h)_0=0,
\tag{9}
\]

with the opposite sign at negative modes. Since \(|d_h|\le1\), both \(\rho_h\) and \(d_h\rho_h\) are bounded in \(L^2\). Equations (8)–(9), first on trigonometric polynomials and then by density in \(L^2\), give

\[
 \rho_h\rightharpoonup1,
 \qquad d_h\rho_h\rightharpoonup0,
 \qquad q_h\rho_h=x\rho_h-d_h\rho_h\rightharpoonup x.
\tag{10}
\]

The endpoint protection changes the corresponding unprotected block estimates by only \(O(h^2)\). Thus, with

\[
 f_{0,h}=(1-q_h)\rho_h,
 \qquad f_{1,h}=q_h\rho_h,
\tag{11}
\]

both sequences are bounded in \(L^2\), and their weak limits are \(1-x\) and \(x\), respectively. These limits hold uniformly over the regulator interval: the nontrivial leading terms in (8)–(9) do not depend on \(\delta\), and the error bound is uniform.

If \(K(x,s)\in L^2([0,1]^2)\), its integral operator is compact. Consequently bounded weak limits \(a_h\rightharpoonup a\), \(b_h\rightharpoonup b\) imply

\[
 \iint K(x,s)a_h(x)b_h(s)dxds
 \longrightarrow\iint K(x,s)a(x)b(s)dxds.
\tag{12}
\]

This is a bilinear statement; no positivity or complex conjugation is required. Apply it to \(K=\log|2\sin\pi(x-s)|\), which is square integrable, and to the bounded Volterra kernel \(\mathbf1_{s<x}\). The periodic logarithmic contribution tends to zero because the average of \(\log|2\sin\pi x|\) is zero. The contact contribution in (5) tends to

\[
 -2\pi i\int_0^1(1-x)\int_0^x s\,ds\,dx
 =-\frac{i\pi}{12}.
\tag{13}
\]

The Gaussian term also follows from the colored weak limits, without a nonlinear weak-limit assertion. Indeed, \(q_h^2=q_h\), so

\[
 \int (x-q_h)^2\rho_h dx
 =\int\left[x^2\rho_h+(1-2x)q_h\rho_h\right]dx
 \longrightarrow\frac16.
\tag{14}
\]

Every fixed nonzero periodic and lifted source moment tends to zero by (10). Their absolute values are uniformly bounded on the real reference. The complete bounds

\[
 |C_n(\delta)|\le\frac{1.02}{n}400^{-n},
 \qquad |V_n(\delta)|\le\frac{3.3}{n}400^{-n}
\tag{15}
\]

therefore allow dominated summation over every source mode. The entire source contribution tends to zero, uniformly in \(\delta\). Combining (13)–(15) gives

\[
 \mathcal E_\delta[\rho_h dx]-S_\delta
 \longrightarrow -\frac{i\pi}{12}
 +\frac{i\pi}{6}-\frac{i\pi}{12}=0.
\tag{16}
\]

In particular the contact term supplies a nonzero part of the limiting action; assigning the principal real sine logarithm everywhere would give the wrong complex value.

## Transfer to the displaced graph

Let \(\widehat\rho_h(x)=\rho(z(x))z'(x)\) be the pulled-back complete density on the filling graph. The graph Cauchy estimate used in the complete filling construction, together with its uniform resolvent, gives

\[
 \|\widehat\rho_h-\rho_h\|_2\le C\kappa,
 \qquad \|\widehat\rho_h\|_2\le C.
\tag{17}
\]

To obtain (17), pull the full linear equation back to the real circle. Its Cauchy operator differs by \(O(\kappa)\) in \(L^2\) operator norm; the smooth convolution kernels and Jacobian do so as well. Its color multiplier changes from \(x-q_h\) to \(z(x)-q_h\) by \(O(\kappa)\). Both full resolvents remain uniformly bounded. This uses the actual graph estimate already required by the filling theorem, rather than a pointwise Fourier expansion on a complex curve.

For the logarithm, (5) is a bounded bilinear form on \(L^2\), while (7) is uniformly \(O(\kappa)\). Thus its energy changes by \(O(\kappa)\) under (17). The Gaussian changes by the same amount because all lifts remain bounded. The complete source kernels are analytic with uniformly summable derivative bounds on the common strict strip, so their energy also changes by \(O(\kappa)\). Since \(\kappa=O(h\log(2M))\), (16) holds on the displaced reference graph.

## Transfer to the positive arc

For fixed \(M\), deform each reference band to its positive arc with the endpoints fixed and the density germ continued as in the positive contour theorem. The deformation can first scale the preferred-side height of the affine rational-model graph, then use the small inverse-lens deformation to the complete arc. Adjacent bands retain opposite endpoint sectors. The nonadjacent separation estimate of that theorem controls the remaining perturbation, also relative to neighboring integer translates. Thus the full folded contour stays simple during the deformation; only the prescribed common endpoints meet. Every pair remains inside the complete-source strip.

Single-variable holomorphic integrals of the density are invariant under this deformation. The same holds for the double logarithmic integral on the sheet already fixed. One direct justification cuts off a small neighborhood of each true endpoint and excludes a narrow strip around the same-band diagonal. On the regular portion, differentiate the pulled-back double integral and integrate the transport derivatives by parts. Interior terms cancel. At the same-band diagonal, the two velocities occur as their difference; the logarithmic derivative has a removable transport quotient. This leaves no diagonal residue.

Near an endpoint \(z_j\), the density and its primitive have the forms

\[
 \rho(z)=A_j\Log(z-z_j)+O(1),
 \qquad
 \int_{z_j}^z\rho(w)dw
 =A_j(z-z_j)\Log(z-z_j)+O(z-z_j),
\tag{18}
\]

where \(A_j\ne0\). The fixed-endpoint deformation has vanishing endpoint displacement, with at most an additional logarithmic factor in a real graph coordinate. All remaining boundary terms are bounded by a constant times \(\epsilon|\log\epsilon|^k\), for a fixed finite \(k\), and tend to zero. The pair potential itself has a finite endpoint limit because logarithms are locally integrable against (18). The wrapped endpoint is regular. This proves invariance after removing the cutoffs, including interactions between two bands meeting at a color endpoint.

Consequently the positive measure has exactly the reference graph action on the continued sheet. This completes (3). This invariance argument concerns the value of an already constructed measure; it does not infer a finite-particle critical point from continuum stationarity.

## Quantile sampling at fixed stage

Fix \(M\). Write \(z(t)=z_{M,\delta}(t)\) with its period-one extension, and let \(d_{\mathbb T}(t,s)\) be circular mass distance. There are positive constants \(c_M,C_M\), uniform over the compact regulator interval, such that

\[
 c_M\frac{d_{\mathbb T}(t,s)}{1+|\log d_{\mathbb T}(t,s)|}
 \le |\sin\pi(z(t)-z(s))|
 \le C_M d_{\mathbb T}(t,s).
\tag{19}
\]

Away from true seams, this follows from the regular inverse mass map, its nonzero derivative, and global simplicity. Near a seam, (18) gives

\[
 z(t)-z(t_j)
 =\frac{t-t_j}{A_j\log|t-t_j|}
 \left[1+O_M\!\left(
 \frac{\log|\log|t-t_j||}{|\log|t-t_j||}\right)\right].
\tag{20}
\]

The derivative has the corresponding asymptotic. It stays in a fixed narrow cone on either side, with magnitude comparable to \((1+|\log|t-t_j||)^{-1}\). Integration proves the lower modulus in (19) for points on the same side. The two adjacent arcs approach from opposite sides of the common tangent, giving the same bound across the seam. A finite cover and separation away from that cover finish (19). These estimates are uniform in \(\delta\) because the finite-stage inverse family is continuous, its logarithmic coefficients stay nonzero, and its separation bounds are uniform.

On the chosen continued sheet, the logarithmic argument is bounded at fixed stage, including the tip limits. Hence (19) implies

\[
 |\mathscr L(t,s)|
 \le C_M\left(1+|\log d_{\mathbb T}(t,s)|\right).
\tag{21}
\]

For even \(N\), start with the mass grid \(t_j=(j+1/2)/N\), \(0\le j<N\). For odd \(N\), use \(t_j=j/N\), keeping the regular point zero. Both grids respect \(t\mapsto1-t\). Perturb reflected pairs by opposite amounts smaller than \(N^{-2}/10\), if needed, to avoid the finite set of true seam masses. Such choices always exist and leave circular mesh gaps comparable to \(N^{-1}\). Reflection of the density and colors gives exact trace zero; for odd rank the remaining sample is \(r=0\).

The off-diagonal Riemann sum for (2) converges at this grid. The same conclusion holds for any uniformly shifted mass grid avoiding the seams, including the largest-gap phase in [the quantile residual calculation](finite-beta-pure-band-quantile-residual-46.md). Its trace mean is \(O_M(N^{-1})\), because the lifted coordinate is of bounded variation at fixed stage. Subtracting that mean preserves pair differences and changes the uncentered quadratic moment by its squared mean. To treat the only unbounded term, the contribution of pairs at mass distance at most \(\eta\) is, by (21), bounded in absolute value by

\[
 \frac{C_M}{N}\sum_{k\le 2\eta N+2}
 \left[1+\log\frac{N}{k}\right]
 \le C_M\left[
 \eta(1+|\log\eta|)+\frac{\log N}{N}\right].
\tag{22}
\]

The same near-diagonal integral bound holds for the continuum measure. Away from the diagonal, only finitely many band boundaries interrupt continuity, so ordinary Riemann convergence applies. The Gaussian is bounded. All complete source modes are retained by their uniform analytic majorant. Thus the normalized logarithm in the exact rank identity converges to \(\mathcal E_\delta[\mu_{M,\delta}]\), uniformly in the regulator, at every fixed stage. The Cartan sign has logarithm \(i\pi(N-1)\), and the exact scalar and periodic-source corrections are \(O_M(N^{-2})\) after normalization; none affects this limit.

## Diagonal stage and scope

Choose increasing rank thresholds so that each fixed stage's action quadrature error and bounded-Lipschitz empirical-measure error are at most \(M^{-1}\) above its threshold, uniformly in \(\delta\). Increase the stage only after that threshold. This gives \(M(N)\to\infty\) for every integer rank, and combines (3) with fixed-stage quadrature. Since \(S_{\delta_N}\to S_0\), it proves (4) and the claimed empirical limit.

No quantitative stage growth is claimed. This proves the unconditional continuum and sampling statements. Exact criticality requires the native period hypothesis addressed next; signed local periods and original-cycle contributions remain additional requirements.

## Stability under the particle correction

At a fixed stage, use the trace-centered largest-gap quantiles and adjacent folded gaps \(g_i\) of [the particle inverse construction](finite-beta-pure-band-particle-inverse-46.md). Put

\[
 X_N(u)=\left(\sum_i
 \left|\frac{u_{i+1}-u_i}{g_i}\right|^2\right)^{1/2}.
\tag{23}
\]

Its fixed-stage geometry bounds the length of a shortest folded grid path by a constant times its chord. Therefore, summing adjacent increments and using \(\max_i|(u_{i+1}-u_i)/g_i|\le X_N(u)\), one obtains

\[
 |u_i-u_k|\le C_MX_N(u)|z_i-z_k-n_{ik}|,
\tag{24}
\]

for the relevant short periodic chord. Compact separation handles the remaining pairs. If \(X_N(u)\) is small, (24) gives

\[
 \left|
 \frac{\sin\pi(r_i-r_k+u_i-u_k)}
 {\sin\pi(r_i-r_k)}-1\right|
 \le C_MX_N(u).
\tag{25}
\]

The logarithm continued along \(r+su\), \(0\le s\le1\), thus changes by \(O_M(X_N(u))\) for every pair. No zero is crossed. Its total normalized change has the same bound. Trace-zero discrete Poincaré and the bounded fixed-stage dimensionless gaps give \(\|u\|_\infty\le C_MX_N(u)/\sqrt N\). Hence the Gaussian and the full analytic source change by at most \(C_MX_N(u)/\sqrt N\). In particular, for the normalized complete logarithm \(\mathcal A_{N,\delta}\),

\[
 \boxed{
 |\mathcal A_{N,\delta}(r+u)-\mathcal A_{N,\delta}(r)|
 \le C_MX_N(u).
 }
\tag{26}
\]

Under the native continuum injectivity hypothesis, the particle construction provides an exact complete critical array with \(X_N(u_N)\le C_M/(1+\log N)\). Equation (26) proves that its action has the same fixed-stage limit as the positive continuum. If native injectivity holds along an unbounded sequence of stages, the slow diagonal choice consequently supplies exact critical arrays at every sufficiently large integer rank, with both triangular weak limit and complete action limit (4).

This last critical-array statement is conditional on the actual complex filling-period determinant. The contraction solving the real filling-reality equation does not establish that determinant. Even if the determinant condition is proved, the signed local period, global incidence, and cancellation against the complementary cycle are not supplied by the action calculation.
