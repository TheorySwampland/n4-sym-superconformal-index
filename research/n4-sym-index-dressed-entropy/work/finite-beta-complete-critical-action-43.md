# Complete action at the exact critical array

Date: 2026-10-25. The exact critical arrays from batch 42 have the complete benchmark action in the slow-stage limit. At a fixed stage, their pair action converges quantitatively to the exact coarse-contour action; that coarse action differs from the triangular benchmark by \(O(M^{-3})\). The original regulator, every modular source mode, and the physical scalar normalization are retained.

A logarithm is fixed explicitly below. Its exponential is the actual physical pair product. The branch construction does not assert that a local chain belongs to the original integration cycle. Existence of the critical arrays remains conditional on the exact-path full Bloch hypothesis in [the all-rank theorem](finite-beta-conditional-all-rank-critical-array-42.md). The new deductions await separate independent review.

## Physical pair action and branch

Use the exact [affine pair identity](finite-beta-affine-pair-normal-form.md), with additive periodic functions \(h_\delta,v_\delta\):
\[
W_\delta(p^s)
=\exp\!\left[
2S_\delta-\frac{i\pi}{6}+i\pi s^2
+s h_\delta(s)+v_\delta(s)
\right](2\sin\pi s)^2,
\qquad
S_\delta=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\tau^2}.
\tag{1}
\]
All coefficients are evaluated at \(\delta_N=\beta/N^2\). The complete series and every fixed derivative converge normally on the protected source tube. At the benchmark,
\[
S_0=\frac{3\beta}{2}+\frac{7\pi i}{10},
\qquad \beta=\frac{\pi}{\sqrt{15}}.
\tag{2}
\]

Let \(r_N^{q}\), \(r_N^{o}\), and \(r_N^*\) denote respectively the colored exact-coarse quantiles, the optical-only joined array, and its exact Newton correction. Common trace translations do not change pair factors.

At the real staged quantile array, anchor each pair logarithm by the positive-tilt even boundary value
\[
K_{\delta,+}(s)
=2S_\delta-\frac{i\pi}{6}+i\pi s^2+s h_\delta(s)+v_\delta(s)
+2\log|2\sin\pi s|-2\pi i\lfloor|s|\rfloor.
\tag{3}
\]
The [coarse density homotopy](finite-beta-coarse-density-homotopy-43.md) transports (3) to \(r_N^q\), avoiding every translated vector divisor and retaining the full source tube. Write the resulting pair logarithms as \(K^q_{ij}\).

At the optical array define
\[
K^o_{ij}
=K^q_{ij}
+\operatorname{Log}\!\left[
\frac{W_{\delta_N}(p^{r^o_i-r^o_j})}
     {W_{\delta_N}(p^{r^q_i-r^q_j})}
\right],
\qquad
A_N(r_N^o)=\sum_{i<j}K^o_{ij},
\tag{4}
\]
where \(\operatorname{Log}\) has imaginary part in \((-\pi,\pi]\). At each nonzero ratio this value fixes a local holomorphic logarithm, including when its value lies on the chosen cut. Formula (4) is a branch assignment at an actual particle configuration; it is not a claim of a configuration homotopy from the coarse quantiles through the optical cell deformation.

Finally transport this local logarithm along
\(r_N^o+t(r_N^*-r_N^o)\), \(0\le t\le1\), which is contained in the protected strain tube. Denote its endpoint value by \(A_N(r_N^*)\). Then exactly
\[
e^{A_N(r_N^*)}
=\prod_{i<j}W_{\delta_N}(p^{r^*_{N,i}-r^*_{N,j}}).
\tag{5}
\]
Other logarithms differ by integral multiples of \(2\pi i\); the product and every local integral are unaffected. The chosen branch is useful because its normalized action has the explicit limit below.

## Coarse action on a real reference interval

Let \(\rho=\rho_{M,\delta}\) be the analytic logarithmic density of [the exact coarse contour](finite-beta-exact-coarse-contour-correction-34.md), and \(y=(\int_0^\cdot\rho)^{-1}\). On the real folded interval \(x=(p+t)/M\), put
\[
\widehat\rho_M(x)=\rho(t),\qquad
f_M=\widehat\rho_M-1,\qquad
\nu_M(x)=\frac{t-\tfrac12}{M}\rho(t).
\tag{6}
\]
These are complex densities on a real reference interval, used only for evaluating the holomorphic coarse action. The actual coarse probability law is the positive law on the contour \(y(t)\).

Reflection and mass one give
\[
\int f_M=\int\nu_M=0,\qquad
\|f_M\|_2\le \frac{C}{M},\qquad
\|\nu_M\|_2\le\frac{C}{M}.
\tag{7}
\]
The first bound follows directly from
\(\rho=\rho_0+T\rho\),
\(\rho_0=1-i\log(2\sin\pi t)/(\pi M)\), and
\(\|T\|\le8\,400^{-M}/(1-400^{-M})\).
The second follows from \(|t-\tfrac12|\le1/2\) and the established \(\|\rho\|_2<2\).
Both functions in (6) are periodic with period \(1/M\), so their nonzero Fourier modes are multiples of \(M\).

The complete folded action formula from [the complex action calculation](finite-beta-complex-folded-action-27.md) is
\[
\mathcal S_\delta(\widehat\rho_M,\nu_M)-S_\delta
=\frac12\int f_M(P_\delta*f_M)
+\int\nu_M(L_\delta*f_M).
\tag{8}
\]
Its nonzero Fourier coefficients are
\[
\widehat P_\delta(\pm m)
=V_m-\frac1m-\frac{i}{2\pi m^2},
\qquad
\widehat L_\delta(m)=C_m-\frac1m,
\qquad
\widehat L_\delta(-m)=-\widehat L_\delta(m).
\tag{9}
\]
The constant Fourier coefficient of \(P_\delta\) is \(2S_\delta\). Every source coefficient in (9) is retained.

The coarse-contour action with the branch transported from (3) equals (8). To justify this for the logarithmic interaction, deform each reference stage interval to its contour while keeping the holomorphic one-form \(\rho(z)\,dz\), and the two constant color probabilities, on the moving interval. The density-homotopy construction supplies a simultaneous family of simple contours with fixed endpoints, a fixed increasing projection, and uniform logarithmic chord bounds. The intermediate integration measure may be complex; positivity is required only at the final coarse law.

Off the diagonal, the pair logarithm times the two holomorphic density one-forms is a closed holomorphic two-form. Apply Stokes' theorem after removing a strip of parameter width \(\eta\) about the coincidence diagonal and the wrapped seam diagonals. The endpoint faces do not move. On a diagonal face the two tangent vectors agree to first order, so its pullback has an extra factor \(O(\eta)\); the logarithm and the density supply only fixed powers of \(1+|\log\eta|\). Its contribution tends to zero. Endpoint boxes are controlled by the same integrable logarithmic bounds. Letting \(\eta\downarrow0\) therefore preserves the ordered pair integral and its transported branch. Piecewise constant color probabilities introduce only fixed stage endpoints, whose homotopy velocity is zero. This proves the required deformation identity, including the internal vector contacts.

Denote that exact coarse-contour action by \(\mathcal S_{M,\delta}^{c}\). On the subspace of nonzero frequencies \(kM\), (9) and the normally convergent source bounds give
\[
\|P_\delta\|_{2\to2}+\|L_\delta\|_{2\to2}\le\frac{C}{M}.
\tag{10}
\]
Together with (7)–(8),
\[
\boxed{
|\mathcal S_{M,\delta}^{c}-S_\delta|\le \frac{C}{M^3}.
}
\tag{11}
\]
The constant is uniform over the original regulator collar and \(M\ge8\). This is the complete complex action, with its positive-tilt branch anchor, rather than only its real part.

## Quantitative optical discretization

Fix \(M\), and write \(L_N=1+\log N\). The optical construction gives
\[
\max_i|r^o_i-r^q_i|\le C_M\frac{L_N}{N}.
\tag{12}
\]
Within every complete cell, its two color counts match the coarse probabilities exactly. The cell has fixed stage-dependent size; hence its colored empirical law couples to the corresponding coarse law with mass-parameter displacement \(O_M(N^{-1})\). The exceptional sites have total mass \(O_M(N^{-1})\). This handles every integer rank.

For circular label distance \(m\), both the quantile and optical arrays satisfy the established local or global guard
\[
\operatorname{dist}(r_i-r_j,\mathbb Z)
\ge c_M\frac{m/N}{1+\log(N/m)}.
\tag{13}
\]
The corresponding contour chord obeys the same bound with \(m/N\) replaced by circular mass distance. The Gaussian and full affine source in (1) stay bounded on the fixed pair tube. The transported coarse logarithm has bounded imaginary part there: the fixed increasing projection controls the ordered chord argument, the finite lift difference fixes the seam branch in (3), and the remaining analytic factors stay in one fixed zero-free domain. Equation (4) adds at most \(\pi\) to the imaginary part.

Choose a cutoff \(h_N=N^{-1/2}\). The actual pairs with \(m\le h_NN\) contribute, in normalized absolute logarithmic size, at most
\[
\frac{C_M}{N}\sum_{m\le h_NN}
\left[1+\log\frac Nm+\log\!\left(1+\log\frac Nm\right)\right]
\le C_M\left[h_N\log(e/h_N)+\frac{L_N}{N}\right].
\tag{14}
\]
The coarse near-diagonal integral has the same bound, without the last discrete term. This estimates the logarithmic singularity itself; it is not a bound on the force.

On pairs with mass separation at least \(h_N\), the derivative of the complete pair logarithm is bounded by
\(C_M\log(e/h_N)/h_N\). Equations (12)–(13) imply that the optical-to-quantile pair ratio is uniformly near one there. Its principal logarithm in (4) therefore equals the short holomorphic difference. The optical displacement costs
\[
C_M\frac{L_N}{N}\frac{\log(e/h_N)}{h_N}
\le C_M\frac{L_N^2}{\sqrt N}.
\tag{15}
\]
For the coarse quantile sum, use a smooth cutoff at mass distance \(h_N\). Its derivative has the same bound. Color-matched cell quadrature and the exceptional mass therefore cost at most the right side of (15). The missing diagonal is already contained in (14). Combining near and far estimates proves
\[
\boxed{
\left|\frac{A_N(r_N^o)}{N^2}-\mathcal S_{M,\delta_N}^{c}\right|
\le C_M\frac{(1+\log N)^2}{\sqrt N}.
}
\tag{16}
\]
The conservative rate suffices for the quadratic action scale. No mode cutoff, denominator subsequence, or unregulated pair product is used.

## Newton transport costs only \(N\epsilon_N^2\)

Let \(w_N=r_N^*-r_N^o\), and let
\[
\epsilon_N=Y_N(F_N(r_N^o)),\qquad X_N(w_N)\le C_M\epsilon_N.
\tag{17}
\]
Here \(X_N,Y_N\) are the unnormalized weighted norms of batch 42. With the short gaps \(g_i\) and \(a_i=Ng_i\),
\[
\sum_i|a_i|^{-2}\le C_MN,\qquad
\|w_N\|_\infty\le\frac{C_M}{\sqrt N}X_N(w_N).
\]
Consequently
\[
\left\|\frac{w_N}{a_i}\right\|_2\le C_MX_N(w_N).
\tag{18}
\]

The normalized force is \(N^{-1}\nabla A_N\). Write its nonlinear remainder at \(r_N^o\) as \(Q_N\). Since the endpoint is exactly critical,
\[
F_N(r_N^o+t w_N)
=(1-t)F_N(r_N^o)+Q_N(tw_N)-tQ_N(w_N).
\tag{19}
\]
The actual quadratic estimate gives
\(Y_N(F_N(r_N^o+t w_N))\le C_M\epsilon_N\) uniformly for \(0\le t\le1\). Weighted Cauchy–Schwarz, (18), and integration of the exact action derivative now yield
\[
\boxed{
|A_N(r_N^*)-A_N(r_N^o)|
=\left|N\int_0^1\sum_iF_{N,i}(r_N^o+t w_N)w_{N,i}\,dt\right|
\le C_MN\epsilon_N^2.
}
\tag{20}
\]
This controls both modulus and the branch transported on the protected Newton segment. In particular the critical correction changes the action by \(o_M(N)\), since \(\epsilon_N\to0\).

Equations (11), (16), and (20), together with
\(S_{\delta_N}=S_0+O(N^{-2})\), give the explicit bound
\[
\boxed{
\left|\frac{A_N(r_N^*)}{N^2}-S_0\right|
\le \frac{C}{M^3}
+C_M\frac{(1+\log N)^2}{\sqrt N}
+\frac{C_M\epsilon_N^2}{N}
+\frac{C}{N^2}.
}
\tag{21}
\]

## Physical normalization and local consequence

In a real orthonormal trace-zero particle chart, the unchanged physical top form has the constant measure factor
\[
\mu_{N,\delta_N}
=\frac{(\tau I_1(\delta_N))^{N-1}}{N!\sqrt N},
\tag{22}
\]
where \(I_1\) is the complete rank-one Cartan factor. It is nonzero and bounded above and below in the original regulator collar, as retained in [the local Morse-period theorem](finite-beta-local-morse-period-43.md). Thus a consistent logarithm has
\[
|\log\mu_{N,\delta_N}|\le C N\log(N+1).
\tag{23}
\]
The pair scalar in (1) is already in \(A_N\); it must not be inserted again in (22). Including the measure factor changes the normalized action bound (21) by only \(O(\log N/N)\).

The local Morse theorem supplies an actual nonzero signed particle-coordinate integral \(I_N^{\mathrm{loc}}\), and the [particle Hessian theorem](finite-beta-complete-particle-hessian-43.md) controls its determinant. Their normalization satisfies
\[
\log|I_N^{\mathrm{loc}}|
=\operatorname{Re}A_N(r_N^*)+O_M(N\log N).
\tag{24}
\]
Combining (21) and (24),
\[
\left|\frac1{N^2}\log|I_N^{\mathrm{loc}}|-\frac{3\beta}{2}\right|
\le \frac{C}{M^3}
+C_M\left[
\frac{(1+\log N)^2}{\sqrt N}
+\frac{\log(N+1)}N
+\frac{\epsilon_N^2}{N}
\right].
\tag{25}
\]
For an unbounded sequence of exact stages satisfying the spectral hypothesis, choose the stage sufficiently slowly that its fixed constants and thresholds are absorbed. Equation (25) then gives the benchmark quadratic rate for these local signed periods at every sufficiently large integer rank.

This is a local period with its explicitly specified boundary and orientation. The branch in (4), the coarse homotopy, and the protected Newton transport do not assert that its relative homology class occurs in the original compact gauge cycle. That incidence and possible cancellation with other contributions remain separate.
