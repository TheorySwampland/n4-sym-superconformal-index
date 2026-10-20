# Exact critical Chern–Simons quadrature

Date: 2026-10-20.

The completed critical Gaussian–Vandermonde integral evaluates every symmetric periodic Wiener source at one complete set of \(N\) roots. This statement is an actual Gaussian Abel limit and therefore applies to full analytic periodic sources, with no Fourier cutoff. It also holds on bounded periodic contour graphs when the regulator is written in the completed Gaussian coordinates. The finite-polynomial identity is the equal-period specialization of [squashed-core.md](squashed-core.md); the analytic completion and its contour domain are established here.

This result evaluates a noncompact completion. Identifying that completion with the original compact index cycle, or bounding their signed difference, remains a separate problem.

## Definition

Fix a positive integer \(N\), put \(z_i=e^{2\pi i r_i}\), and write

\[
\mathcal V_N(z)
=\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i)
=\prod_{i<j}4\sin^2\!\bigl(\pi(r_i-r_j)\bigr).
\tag{1}
\]

For \(\epsilon>0\), define

\[
\mathcal Z_{N,\epsilon}[F]
=\frac1{N!}\int_{\mathbb R^N}
 e^{(i\pi N-\epsilon)\sum_i r_i^2}
 \mathcal V_N(e^{2\pi i r})F(e^{2\pi i r})\,d^Nr.
\tag{2}
\]

The Wiener algebra \(A(\mathbb T^N)\) consists of periodic functions with an absolutely summable multivariable Fourier series. For \(F\) in this algebra, (2) is absolutely convergent at every \(\epsilon>0\). Set

\[
\mathcal Z_N^{\mathrm{Ab}}[F]
=\lim_{\epsilon\downarrow0}\mathcal Z_{N,\epsilon}[F],
\qquad
\langle F\rangle_N^{\mathrm{Ab}}
=\frac{\mathcal Z_N^{\mathrm{Ab}}[F]}
       {\mathcal Z_N^{\mathrm{Ab}}[1]}.
\tag{3}
\]

Both limits and the nonvanishing denominator will follow from the calculation below. The superscript specifies this Abel prescription; no unregulated integral on \(\mathbb R^N\) is asserted to converge.

## Root quadrature

Let

\[
q=e^{2\pi i/N},
\qquad
\xi_j=-q^j,\quad 0\leq j<N.
\tag{4}
\]

For every symmetric \(F\in A(\mathbb T^N)\),

\[
\boxed{\displaystyle
\langle F\rangle_N^{\mathrm{Ab}}
=F(\xi_0,\ldots,\xi_{N-1}).}
\tag{5}
\]

In the normalization (1)–(2), the pure integral is the explicit nonzero phase

\[
\boxed{\displaystyle
\mathcal Z_N^{\mathrm{Ab}}[1]
=\exp\!\left(\frac{\pi i(N^2+2)}{12}\right).}
\tag{6}
\]

To prove these statements, first normalize each one-body Gaussian by its zeroth moment:

\[
c_{N,\epsilon}
=\left(\frac{\pi}{\epsilon-i\pi N}\right)^{1/2},
\qquad
\mu_k(\epsilon)
=\exp\!\left(-\frac{\pi^2k^2}{\epsilon-i\pi N}\right).
\tag{7}
\]

The square root is the continuous Gaussian branch for \(\epsilon>0\). For integer \(k\),

\[
|\mu_k(\epsilon)|\leq1,
\qquad
\mu_k(\epsilon)\longrightarrow
\mu_k=e^{-\pi i k^2/N},
\qquad
c_{N,\epsilon}\longrightarrow
c_N=\frac{e^{\pi i/4}}{\sqrt N}.
\tag{8}
\]

The limiting one-body moments obey

\[
\mu_{k+N}=(-1)^N\mu_k.
\tag{9}
\]

Consequently, the one-body Laurent functional has an exact quadrature on the \(N\) nodes (4):

\[
\mathcal L[z^k]=\mu_k
=\sum_{j=0}^{N-1}w_j\xi_j^k,
\qquad
w_j=\frac1N\sum_{k=0}^{N-1}\mu_k\xi_j^{-k}.
\tag{10}
\]

Fourier orthogonality proves (10) for \(0\leq k<N\), and (9) extends it to all integers. Applying this quadrature independently to the \(N\) variables gives a finite sum. Its Vandermonde vanishes whenever two variables occupy the same node. Every surviving assignment therefore occupies all \(N\) nodes. A symmetric Laurent polynomial \(F\) has the same value \(F(\xi)\) on every surviving assignment, proving the ratio (5) for polynomials once the pure denominator is known to be nonzero.

Andréief's determinant identity gives that denominator:

\[
\frac1{N!}\mathcal L^{\otimes N}[\mathcal V_N]
=D_N,
\qquad
D_N=\det[\mu_{j-k}]_{j,k=0}^{N-1}.
\tag{11}
\]

Since \(\mu_{j-k}=\mu_j\mu_kq^{jk}\), this is a finite Fourier determinant multiplied by two diagonal determinants. In particular,

\[
\begin{aligned}
\det[q^{jk}]_{j,k=0}^{N-1}
&=N^{N/2}
  \exp\!\left(\frac{\pi i(N-1)(3N-2)}4\right),\\
D_N
&=N^{N/2}
  \exp\!\left(\frac{\pi i(N-1)(N-2)}{12}\right).
\end{aligned}
\tag{12}
\]

For example, the first line follows directly by writing each factor of the Vandermonde \(\prod_{j<k}(q^k-q^j)\) as \(2i\,e^{\pi i(j+k)/N}\sin(\pi(k-j)/N)\). Multiplying \(D_N\) by \(c_N^N\) proves (6).

Finally, if \(F\in A(\mathbb T^N)\), then \(\mathcal V_NF\) has absolutely summable Fourier coefficients. After dividing by \(c_{N,\epsilon}^N\), its Fourier term with multi-index \(\mathbf k\) acquires the multiplier \(\prod_i\mu_{k_i}(\epsilon)\), whose modulus is at most one. Dominated convergence proves existence of (3) and permits passage from Laurent polynomials to the full Wiener algebra. This establishes (5) without an interchange of an uncontrolled source expansion and an oscillatory integral.

Every periodic function holomorphic on a neighborhood of a closed complex strip belongs to this algebra on the real torus. The bound needed for the preceding argument is at fixed \(N\); an exponentially large source norm as \(N\) grows does not invalidate the exact identity.

## Observable

Write \(p_m(z)=\sum_i z_i^m\). Equation (5) gives

\[
\langle p_m\rangle_N^{\mathrm{Ab}}
=N(-1)^m\mathbf1_{N\mid m},
\qquad
\boxed{\displaystyle
\langle p_mp_{-m}\rangle_N^{\mathrm{Ab}}
=N^2\mathbf1_{N\mid m}.}
\tag{13}
\]

The functional is multiplicative on symmetric Wiener observables. All connected correlations of symmetric Laurent-polynomial observables vanish. This conclusion concerns periodic observables: insertions containing an explicit \(r_i-r_j\) are outside the algebra and need a separate calculation or an exact change of coordinates.

For partitions \(\lambda,\nu\) of length at most \(N\), the opposite-orientation Schur insertion is

\[
\begin{aligned}
\left\langle s_\lambda(z)s_\nu(z^{-1})\right\rangle_N^{\mathrm{Ab}}
&=\frac{\det[\mu_{\lambda_i-\nu_j+j-i}]_{i,j=1}^N}{D_N}\\
&=s_\lambda(\xi)s_\nu(\xi).
\end{aligned}
\tag{14}
\]

Here the inverse node set equals the original node set. More explicitly, put \(a_i=\lambda_i+N-i\). If two residues \(a_i\bmod N\) coincide, then \(s_\lambda(\xi)=0\). Otherwise let \(\sigma\) be the permutation defined by \(a_i\bmod N=N-\sigma(i)\), with \(\sigma(i)\in\{1,\ldots,N\}\). Then

\[
s_\lambda(\xi)=(-1)^{|\lambda|}\operatorname{sgn}\sigma.
\tag{15}
\]

For observables invariant under common rescaling of all \(z_i\), the normalized trace-zero completion has the same expectation. Indeed, separating \(r_i=x_i+c\), \(\sum_i x_i=0\), factors out the same one-dimensional center Gaussian from numerator and denominator. Pair sources are invariant under this common rescaling.

## Full periodic source

An instructive case retains every Fourier mode. Suppose

\[
g(s)=c_0+\sum_{m\geq1}d_m\cos(2\pi ms),
\qquad
\sum_{m\geq1}|d_m|<\infty,
\qquad
F_N(z)=\exp\!\left(\sum_{i<j}g(r_i-r_j)\right).
\tag{16}
\]

The exponential belongs to the Wiener algebra at each fixed \(N\). Its completed expectation is exactly

\[
\boxed{\displaystyle
\langle F_N\rangle_N^{\mathrm{Ab}}
=\exp\!\left[
\frac{c_0N(N-1)}2
-\frac N2\sum_{m\geq1}d_m
+\frac{N^2}2\sum_{\ell\geq1}d_{\ell N}
\right].}
\tag{17}
\]

If \(|d_m|\leq C e^{-\kappa m}\) uniformly in \(N\), with \(\kappa>0\), the last term is \(O(N^2e^{-\kappa N})\). After the constant pair factor is removed, the logarithm in (17) is \(O(N)\). The full analytic periodic perturbation therefore has no additional \(N^2\) pressure in this completed model. This conclusion uses the exact signed quadrature, rather than an absolute source norm or a low-mode truncation.

Likewise, an absolutely summable source \(\exp[\sum_{m\geq1}b_m(p_mp_{-m}-N)]\) evaluates to

\[
\exp\!\left[-N\sum_{m\geq1}b_m
+N^2\sum_{\ell\geq1}b_{\ell N}\right].
\tag{18}
\]

For a general analytic source, including a Jacobian after a change of variables, (5) is the applicable formula; no pairwise factorization is required.

## Contour graph

The same quadrature applies after an exact Gaussian normal form, provided its remaining periodic source is analytic on the deformation domain. Let

\[
T_\rho=\{R\in\mathbb C^N:\ |\operatorname{Im}R_i|<\rho\},
\qquad
\Phi(R)=\mathcal V_N(e^{2\pi iR})F(e^{2\pi iR}),
\tag{19}
\]

where \(F\) is symmetric and periodic and is holomorphic on \(T_\rho\). Assume a bounded \(C^1\), \(\mathbb Z^N\)-periodic map \(a:\mathbb R^N\to\mathbb C^N\), with bounded derivative, gives a homotopy

\[
T_t(r)=r+t\,a(r),
\qquad 0\leq t\leq1,
\tag{20}
\]

whose images lie in one closed smaller tube \(T_{\rho'}\), \(\rho'<\rho\). Integrals over these graphs use their induced orientation, including the complex Jacobian.

For every fixed \(\epsilon>0\), holomorphic contour deformation gives

\[
\begin{aligned}
&\frac1{N!}\int_{\mathbb R^N}
 e^{(i\pi N-\epsilon)\sum_i T_1(r)_i^2}
 \Phi(T_1(r))\det DT_1(r)\,d^Nr\\
&\hspace{35mm}=\mathcal Z_{N,\epsilon}[F].
\end{aligned}
\tag{21}
\]

For completeness, apply Stokes' theorem to the homotopy of the box \([-L,L]^N\). The form is holomorphic throughout the homotopy. Periodicity bounds \(\Phi\) on the smaller tube, while boundedness of the displacement and its derivative bounds each side face by a polynomial in \(L\) times

\[
\exp[-\epsilon L^2+O_{\epsilon,N}(L)].
\tag{22}
\]

The side integrals vanish as \(L\to\infty\). Each integral in (21) is absolutely convergent at fixed \(\epsilon\), so this proves the equality before taking an oscillatory limit. Letting \(\epsilon\downarrow0\) then proves

\[
\boxed{\displaystyle
\frac1{N!}\lim_{\epsilon\downarrow0}
\int_{\mathbb R^N}
 e^{(i\pi N-\epsilon)\sum_i T_1(r)_i^2}
 \Phi(T_1(r))\det DT_1(r)\,d^Nr
=e^{\pi i(N^2+2)/12}F(\xi).}
\tag{23}
\]

In particular, if an original full-source completion is transformed exactly by \(R=T_1(r)\), its admissible regulator in this theorem is

\[
\exp\!\left[-\epsilon\sum_i R_i(r)^2\right].
\tag{24}
\]

This is coordinate-compatible Gaussian Abel damping. Replacing it by \(\exp[-\epsilon\sum_i r_i^2]\) is a different prescription, and equivalence is not claimed here.

For a physical normal form, analyticity of \(F\) must include the inverse Jacobian and any quotient of old and new Vandermonde factors. Apparent collision singularities must be shown removable. Once these hypotheses hold in a common tube, (23) evaluates the complete periodic source, including its Jacobian, exactly.

The theorem supplies a signed value for this specified noncompact completion. It neither identifies that completion with the compact physical \(A\)-cycle nor estimates the cap or capture current between them.
