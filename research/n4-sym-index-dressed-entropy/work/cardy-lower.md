# Cancellation-preserving Cardy sector

Date: 2026-10-16. This note derives an exact, rank-uniform evaluation of a particular analytic Chern–Simons sector of the elliptic index. It does **not** prove that this sector dominates, or even reconstructs a specified piece of, the original compact gauge contour. Consequently no actual-index canonical lower bound is claimed.

Subsequent development: [clump-contour.md](clump-contour.md) identifies this analytic sector with an actual compact central-clump region, up to an exponentially small relative error at fixed sufficiently small chemical potential. That later argument is separate from the evaluation here. Cancellation with the remainder of the original torus is still uncontrolled.

The new ingredient is a periodic change of integration variables. At supersymmetric level of magnitude equal to the rank, the normalized Chern–Simons functional is evaluation at the principal root configuration on symmetric Laurent functions. The change of variables extends this evaluation to the linear-eigenvalue terms in the modular elliptic-gamma remainder. The resulting finite-rank determinant has a nonzero limit with exponentially small relative rank error. A separate finite Gauss quadrature gives a contraction estimate when the rank is smaller than the level; it is a possible tool for controlling escaped eigenvalues without taking the modulus of the whole original integrand.

## Convention

Put

\[
\mathcal Z_{n,K}^{\eta}[F]
=\frac1{n!}\int_{\Gamma^n}
e^{\eta\pi iK\sum_i\lambda_i^2}
\prod_{i<j}\bigl(2\sinh\pi(\lambda_i-\lambda_j)\bigr)^2
F(\lambda)\,d^n\lambda,
\qquad \eta\in\{1,-1\}.
\tag{1}
\]

The orientation is fixed by continuation from the Gaussian decay ray. An overall phase from using an ordered-root Vandermonde instead of the square in (1) cancels in normalized expectations. Write \(\langle F\rangle_{N,\eta}=\mathcal Z_{N,N}^{\eta}[F]/\mathcal Z_{N,N}^{\eta}[1]\). For the functions used below, simultaneous translation of all \(\lambda_i\) leaves \(F\) unchanged. The center Gaussian therefore factors, and this normalized expectation agrees with its traceless counterpart.

Set \(z_i=e^{2\pi\lambda_i}\), \(\rho_j=(N+1-2j)/2\), \(q=e^{2\pi i\eta/N}\), and \(\zeta_j=q^{\rho_j}\). The set \(\{\zeta_j\}\) consists of equally spaced unit-circle points with product one. For a scale-invariant function only their ratios matter.

The exact Gaussian/Weyl-denominator evaluation gives

\[
|\mathcal Z_{n,K}^{\eta}[1]|
=K^{-n/2}\prod_{j=1}^{n-1}
\left(2\sin\frac{\pi j}{K}\right)^{n-j},
\qquad 1\le n\le K.
\tag{2}
\]

In particular \(|\mathcal Z_{N,N}^{\eta}[1]|=1\). The Chern–Simons normalization and its use in the Cardy reduction can be compared with [González Lezcano–Hong–Liu–Pando Zayas, Appendix D and §3.1.2](https://arxiv.org/html/2007.12604v3#A4). The arguments below keep the original-contour identification separate from this local evaluation.

## Principal-root evaluation

For every symmetric, scale-invariant Laurent polynomial \(P\),

\[
\boxed{\langle P(z)\rangle_{N,\eta}=P(\zeta).}
\tag{3}
\]

This is an algebra homomorphism, so it applies to products of insertions. It is stronger than a bound on each individual Wilson loop.

Here is a direct proof. Expand \(P\) into Laurent Schur characters \(s_\ell\), with decreasing integer highest weight \(\ell\) satisfying \(\sum_j\ell_j=0\). Gaussian integration and the two Weyl determinants give

\[
\langle s_\ell(z)\rangle_{N,\eta}
=q^{\frac12\sum_j[(\ell_j+\rho_j)^2-\rho_j^2]}
s_\ell(q^\rho).
\tag{4}
\]

The principal specialization vanishes unless \(\ell_j+\rho_j\) have distinct residues modulo \(N\). In the nonzero case write

\[
\ell_j+\rho_j=\rho_{\sigma(j)}+Nn_j,
\qquad \sum_jn_j=0.
\]

The exponent of the framing phase in (4), divided by \(N\), is

\[
\sum_j n_j\rho_{\sigma(j)}+\frac N2\sum_jn_j^2.
\]

It is an integer: the first term is integral because \(\sum n_j=0\), and \(\sum n_j^2\) is even. Thus the phase is one. This proves (3), including Laurent characters and all products.

## An analytic contour for the evaluation

Equation (3) has a useful ordinary-integral extension; it need not remain a purely formal identity. Fix \(a>0\) and use a bent vertical contour

\[
\Gamma_{\eta,a}:\quad
\lambda=\eta a\tanh t+it,\qquad t\in\mathbb R,
\tag{5}
\]

with the corresponding Gaussian orientation. Along this contour

\[
\operatorname{Re}(\eta\pi iK\lambda^2)
=-2\pi Ka\,t\tanh t.
\]

The hyperbolic Vandermonde is bounded for fixed rank because the real parts of all \(\lambda_i\) remain in \([-a,a]\). A Laurent function holomorphic on a slightly larger product annulus is bounded there as well. Thus (1) is absolutely convergent. For Laurent polynomials, deformation from the Gaussian decay ray proves the same Gaussian moments. Uniform Laurent approximation on the smaller annulus then extends (3) to every symmetric, scale-invariant holomorphic function on that annulus. The approximation argument is at each finite rank; it does not assert a rank-uniform bound for the continuous contour's total variation.

Equivalently, this extension can be defined by a Fresnel/Abel integral on \(\lambda\in i\mathbb R\). The finite Gauss quadrature below makes that version explicit. The bounded-strip contour (5) is convenient for the nonperiodic term treated next.

## Removing a linear-eigenvalue remainder

Let \(A(z)\) be symmetric and scale invariant. Let \(B(z)=(B_i(z))\) be permutation equivariant, scale invariant, and satisfy \(\sum_iB_i=0\). Assume these functions are holomorphic on a product annulus containing the contours and that

\[
B(\zeta)=0.
\tag{6}
\]

The vanishing is automatic for the pair vector field used below. More generally, cyclic symmetry of the principal root set makes all coordinates of \(B(\zeta)\) equal, and the zero-sum condition then gives (6).

For sufficiently small \(B/(2\pi N)\) and its first derivative on a slightly larger strip, there is the exact analytic identity

\[
\boxed{
\left\langle e^{A(z)+\lambda\cdot B(z)}\right\rangle_{N,\eta}
=\frac{e^{A(\zeta)}}
{\det_{\mathbf1^\perp}\left(I+\frac{DB(\zeta)}{2\eta\pi iN}\right)}.
}
\tag{7}
\]

Here \(DB\) is differentiation with respect to \(\lambda\), not \(z\). One explicit sufficient setup is to choose a larger strip, require the sup norm of \(B/(2\pi N)\) to be less than a quarter of its margin and less than \(a/4\), and require the induced sup norm of \(DB/(2\pi N)\) to be less than \(1/4\). These conditions give a periodic holomorphic inverse by contraction, preserve Gaussian decay at infinity, and justify the following deformation. They are only sufficient; they do not describe the maximal analytic domain of (7).

Make the change of variables

\[
\mu=\lambda+\frac{B(z)}{2\eta\pi iN}.
\tag{8}
\]

The inverse has the form \(\lambda=\mu+h(e^{2\pi\mu})\), with \(h\) periodic, equivariant, scale invariant, and zero-sum. Completing the square gives

\[
\eta\pi iN\lambda^2+\lambda\cdot B
=\eta\pi iN\mu^2-\frac{B^2}{4\eta\pi iN}.
\tag{9}
\]

Everything multiplying the new Gaussian and the original \(\mu\)-Vandermonde is now a symmetric, scale-invariant holomorphic Laurent function. The apparent collision denominators in the Vandermonde ratio are removable: equivariance makes each shifted difference vanish when the unshifted eigenvalues coincide. The transformed contour is a bounded periodic perturbation of (5). The smallness assumptions permit deformation back to (5), and Gaussian decay kills the boundary at infinity for each rank.

Apply (3) to the transformed periodic function. At \(z=\zeta\), condition (6) gives \(h=0\), so the exponential correction in (9) and the Vandermonde ratio are one. Only \(e^{A(\zeta)}\) and the inverse Jacobian survive. The center eigenvalue of that Jacobian is one; hence the determinant can be restricted to \(\mathbf1^\perp\). This proves (7).

The same proof coefficientwise gives a formal-series identity without analytic smallness assumptions. Analytic smallness is what additionally realizes the formal answer by the actual convergent contour (5). Neither version identifies this contour with the original compact unitary contour.

## Pair-mode determinant

Define

\[
v_{ij}=-i(\lambda_i-\lambda_j),\qquad
P_m=\sum_{i,j}e^{-2\pi imv_{ij}},\qquad
L_m=\sum_{i,j}v_{ij}e^{-2\pi imv_{ij}}.
\tag{10}
\]

Consider the remainder

\[
R_N=\sum_{m\ge1}\bigl[a_m(P_m-1)+b_mL_m\bigr],
\qquad C_m=mb_m.
\tag{11}
\]

It has the form in (7), with

\[
A=\sum_m a_m(P_m-1),\qquad
B_i=-i\sum_m b_m
\left(z_i^{-m}\sum_jz_j^m-z_i^m\sum_jz_j^{-m}\right).
\tag{12}
\]

Geometric decay of \(a_m,b_m\) makes these functions analytic on a product annulus. For example, on \(|\operatorname{Re}\lambda_i|\le a\),

\[
\frac{\|B\|_\infty}{2\pi N}
\le\frac1\pi\sum_m|b_m|e^{4\pi am},\qquad
\frac{\|DB\|_{\infty\to\infty}}{2\pi N}
\le4\sum_m m|b_m|e^{4\pi am}.
\tag{13}
\]

Thus the hypotheses for (7) hold uniformly in rank when the displayed sums are sufficiently small.

At the root set, \(P_m=N^2\mathbf1_{N\mid m}\). The Jacobian is circulant. On its noncentral Fourier channel \(s=1,\ldots,N-1\), its eigenvalue is

\[
J_{N,s}
=1+2\eta\sum_{k\ge1}C_{kN}
-\eta\sum_{m\ge1}
\left(\mathbf1_{m\equiv s\; (N)}+
\mathbf1_{m\equiv-s\; (N)}\right)C_m.
\tag{14}
\]

Both indicators are retained when \(s=N/2\). Therefore the analytic sector has the exact finite-rank value

\[
\boxed{
F_N:=\langle e^{R_N}\rangle_{N,\eta}
=\frac{\exp\left[\sum_{m\ge1}a_m
(N^2\mathbf1_{N\mid m}-1)\right]}
{\prod_{s=1}^{N-1}J_{N,s}}.
}
\tag{15}
\]

This determinant retains all aliases and all multiples of the rank. It is not obtained by dropping high Fourier modes.

For example, if only \(b_m=g\) is nonzero and \(N>2m\), then

\[
\langle e^{gL_m}\rangle_{N,\eta}=(1-\eta mg)^{-2}.
\tag{16}
\]

Hence \(\langle L_m\rangle=2\eta m\) and \(\langle L_m^r\rangle=(r+1)!(\eta m)^r\). For finitely many modes whose positive and negative residues are distinct modulo \(N\), the generating function is the product of these factors. More generally, (14) gives the aliases exactly. The apparent Gamma law is a moment identity for a complex functional, not a positive probability representation of the index.

## Elliptic modular remainder

Now restrict to equal angular potentials, \(p=q=e^{2\pi i\tau}\). In one fixed modular chamber write \(d_a=\{\Delta_a\}_\tau\), with

\[
\sum_a d_a=2\tau+\frac{3+\eta}{2},\qquad
h=e^{-2\pi i/\tau},\qquad
t_a=e^{-2\pi id_a/\tau},\qquad
r_a=h/t_a.
\tag{17}
\]

Assume \(|h|,|t_a|,|r_a|<1\). The exact transformed elliptic-gamma product, together with

\[
\log\psi(z)=-\sum_{m\ge1}e^{-2\pi imz}
\left(\frac z m+\frac1{2\pi im^2}\right),
\tag{18}
\]

gives the nonpolynomial remainder (11), after stripping the polynomial Cardy factor and the Gaussian/hyperbolic Chern–Simons integrand. Including the vector, Cartan, and Pochhammer factors gives

\[
b_m=\frac{\sum_a(r_a^m-t_a^m)}{m(1-h^m)},
\qquad
a_m=\frac{\sum_a(r_a^m+t_a^m)-2h^m}{m(1-h^m)}
-\frac1{2\pi i}\frac{d}{dm}b(m).
\tag{19}
\]

The derivative continues the displayed exponentials to real \(m\) using their logarithms from (17), before restricting to positive integers. The \(L_m\) term in (19) generally does not vanish.

For completeness, the coefficient of \(v_{ij}e^{-2\pi imv_{ij}}\) in one chiral factor comes from the difference of the two \(\psi\) products and is \((r_a^m-t_a^m)/(m(1-h^m))\). Their constant coefficient is \(-(2\pi i)^{-1}\partial_m b_m\). The transformed theta denominator adds \((r_a^m+t_a^m)/(m(1-h^m))\), and the vector adds \(-2h^m/(m(1-h^m))\). The adjoint subtraction accounts for \(P_m-1\). This derives (19) without discarding the linear-eigenvalue term. The exact special-function identities used here are listed in [González Lezcano–Hong–Liu–Pando Zayas, Appendix A.2–A.3](https://arxiv.org/html/2007.12604v3#A1.SS2).

Balancing in (17) gives

\[
\phi_m:=1-\eta C_m
=\frac{\prod_a(1-w_a^m)}{1-h^m},
\qquad
w_a=\begin{cases}t_a,&\eta=-1,\\r_a,&\eta=+1,\end{cases}
\qquad \prod_aw_a=h.
\tag{20}
\]

All these factors are nonzero. Define

\[
F_\infty=e^{-\sum_ma_m}
\prod_{m\ge1}\left[\frac{1-h^m}{\prod_a(1-w_a^m)}\right]^2.
\tag{21}
\]

The product converges to a nonzero number. Its form agrees with the transformed products in the standard-root prefactor discussed in [bethe-pressure.md](bethe-pressure.md); agreement of values does not settle contour participation.

## Uniform rank estimate

On a fixed compact modular subchamber put

\[
\rho=\max(|h|,|t_a|,|r_a|)<1.
\]

For the convergent-contour interpretation, retain the smallness assumptions of (7) and (13). The product estimates below also describe the continuation of the explicit formula (15) wherever its finite-rank denominators are nonzero; that continuation alone does not authorize a contour deformation outside the proved smallness region.

Equation (19) gives constants independent of rank such that

\[
|C_m|\le K\rho^m,\qquad |a_m|\le K_A\rho^m/m.
\tag{22}
\]

The logarithms in (17) are included in \(K_A\). From (14), uniformly in \(1\le s<N\),

\[
J_{N,s}-\phi_s\phi_{N-s}=O(\rho^N),
\qquad
|\phi_m|\ge\frac{(1-\rho)^3}{1+\rho}>0.
\tag{23}
\]

Indeed the discarded aliases start at exponent \(N+s\) or \(2N-s\), the resonant sum starts at \(N\), and the cross product \(C_sC_{N-s}\) is \(O(\rho^N)\). Summing logarithms over the \(N-1\) channels and using

\[
N^2\sum_{k\ge1}|a_{kN}|=O(N\rho^N)
\]

proves

\[
\boxed{F_N=F_\infty\bigl(1+O(N\rho^N)\bigr).}
\tag{24}
\]

In particular this sector has zero \(N^2\) correction to its polynomial Cardy action. Equation (24) is a relative, cancellation-preserving estimate for the analytic sector defined above.

There is also an all-rank small-Cardy estimate. If \(K\rho/(1-\rho)\) is sufficiently small, every \(J_{N,s}\) lies in a fixed disk around one. Summing channel deviations before taking their bound gives

\[
\sum_{s=1}^{N-1}|J_{N,s}-1|
\le2K\left[\frac{(N-1)\rho^N}{1-\rho^N}
+\frac{\rho}{1-\rho}\right].
\tag{25}
\]

Both the right side and the analogous numerator bound are \(O((K+K_A)\rho)\), uniformly for \(N\ge2\). On a fixed Cardy phase chamber, \(\rho\le e^{-c/|\tau|}\) and \(K_A=O(1+|\tau|^{-1})\). Equations (13) and (25) therefore give, simultaneously, the analytic contour construction and

\[
\boxed{
F_N=1+O\left(|\tau|^{-1}e^{-c/|\tau|}\right),
\qquad N\ge2.
}
\tag{26}
\]

The value of \(\tau\) can be fixed independently of \(N\) once it is sufficiently small. This resolves the local modular-remainder estimate for this branch. It supplies neither an estimate for a compact clump with a boundary nor a bound on the complementary original contour.

## A rank-below-level quadrature

There is an exact cancellation-preserving extension useful for a possible boundary analysis. For \(1\le n\le K\), the unnormalized functional (1), on symmetric periodic Laurent functions, has a finite Gauss quadrature over \(n\)-element subsets of \(K\) unit-circle points.

To see it, the one-variable Gaussian moment is

\[
\int_\Gamma e^{\eta\pi iK\lambda^2}e^{2\pi a\lambda}\,d\lambda
=\frac{e^{\eta i\pi/4}}{\sqrt K}
e^{\eta\pi ia^2/K},\qquad a\in\mathbb Z.
\tag{27}
\]

The multiplier on the right is periodic up to the sign \((-1)^K\) under \(a\mapsto a+K\). It has a finite discrete Fourier representation on

\[
z_r=\exp\left(\frac{2\pi i(r+\delta)}K\right),\quad
0\le r<K,\qquad
\delta=\begin{cases}0,&K\text{ even},\\1/2,&K\text{ odd}.
\end{cases}
\tag{28}
\]

Each Fourier weight for the normalized multiplier has modulus \(K^{-1/2}\); this follows by squaring the Gauss sum and summing first over the difference of its two indices. Including the Gaussian factor in (27), the one-coordinate quadrature weights have modulus \(K^{-1}\).

The Vandermonde kills repeated nodes. On an unordered subset \(S\), the resulting weight \(W_S\) therefore obeys

\[
|W_S|=K^{-n}|\Delta(z_S)|^2,
\qquad
\sum_{|S|=n}|W_S|=1.
\tag{29}
\]

The second equality is Cauchy–Binet applied to the first \(n\) rows of the \(K\)-point Fourier matrix. Consequently

\[
\boxed{\bigl|\mathcal Z_{n,K}^{\eta}[F]\bigr|
\le\max_{|S|=n}|F(z_S)|.}
\tag{30}
\]

This is an **unnormalized** contraction. No factor exponential in \(K^2\) appears. It extends to periodic functions analytic on an annulus by the same finite-rank contour/approximation argument used for (3).

The same quadrature also shows that \(\mathcal Z_{n,K}^{\eta}[F]=0\) for every such periodic insertion when \(n>K\): there are no subsets of the required size. This exact vanishing is relevant if a conditional holonomy chamber changes the quadratic Chern–Simons level. One must compute that level from the actual chamber before applying a rank-below-level estimate.

The periodic change of variables also extends to this setting. For a rank-\(n\) integral at level \(K\), set \(\mu=\lambda+B/(2\eta\pi iK)\), under the analogous analytic smallness assumptions. The resulting periodic insertion is

\[
\widetilde F(\mu)=
e^{A(\lambda)-B(\lambda)^2/(4\eta\pi iK)}
\frac{\Delta_h(\lambda)^2}{\Delta_h(\mu)^2}
\det\left(I+\frac{DB(\lambda)}{2\eta\pi iK}\right)^{-1},
\qquad \lambda=\lambda(\mu).
\tag{31}
\]

Here \(\Delta_h\) is the hyperbolic Vandermonde in (1); its ratio has the removable collision singularities already explained. Neither \(B(z_S)=0\) nor scale invariance nor a zero-sum condition on \(B\) is required for this full \(U(n)\) quadrature. Permutation equivariance, periodic analyticity, and invertibility of the change are sufficient. Thus (30) bounds the original integral by \(\max_S|\widetilde F(z_S)|\). External eigenvalues may enter as parameters. This gives a precise conditional-bulk estimate if their exact interaction has the required periodic-plus-linear form and satisfies the analytic bounds; those hypotheses still have to be established for an actual compact-contour decomposition.

For normalized expectations the exact quadrature norm is \(1/|\mathcal Z_{n,K}^{\eta}[1]|\). If \(n=K-k\), the complementary subset identity

\[
|\Delta(z_S)|^2=K^{K-2k}|\Delta(z_{S^c})|^2
\]

and (2) give \(|\mathcal Z_{K-k,K}^{\eta}[1]|=|\mathcal Z_{k,K}^{\eta}[1]|\). Its negative logarithm is \(O(k^2\log(K/k)+k^2+k\log K)\), and in particular \(O(kK)\), for \(1\le k\le K/2\). The unnormalized formulation (30) is stronger when integrating a conditional bulk before comparing to the full-rank sector.

## What remains for an actual-index lower bound

Taking the modulus on an ordinary Gaussian decay ray loses the mechanism above. Indeed

\[
\left|2\sinh(\pi e^{\eta i\pi/4}x)\right|^2\ge(2\pi x)^2
\]

and the Gaussian Vandermonde integral imply

\[
\liminf_{N\to\infty}\frac1{N^2}
\log\int\left|d\mathcal Z_{N,N}^{\eta}\right|
\ge\frac12\log(2\pi)-\frac34>0,
\tag{32}
\]

whereas the modulus of its signed integral is one. Thus a generic pointwise modular error cannot simply be integrated in absolute value. Equations (7), (15), and (30) avoid that loss for their specified analytic contours and insertion classes.

The missing step is now more specific. One must relate the original compact holonomy cycle to the noncompact analytic sector, with a uniform estimate of the deformation boundary and the remaining cycles. A clump complement can contain only one escaped eigenvalue; a macroscopic energy gap alone does not control this region relative to the signed bulk. Integrating the remaining \(N-k\) eigenvalues at fixed level \(N\) using (30) is a plausible way to retain their cancellation. To use it one still needs an analytic periodic description of the conditional bulk insertion, bounds after the periodic coordinate change when the root subset has holes, and a pole-free deformation valid for the actual compact contour. These estimates have not been established here.

This note is restricted to equal angular potentials. Even a complete canonical lower bound on that slice would leave the fourth charge direction aggregated, as explained in [bethe-pressure.md](bethe-pressure.md). Extending the contour argument and its localization to independent angular potentials remains necessary for the four-charge target.
