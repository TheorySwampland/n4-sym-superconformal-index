# Replica source coupling and gauge projection

This exploration studies the exact squared-coefficient Gaussian ensemble. The Gaussian equivalence to the requested windows and the failure of canonical Legendre inversion are already established in [the envelope note](envelope.md) and [the small-charge note](small-charge.md); they are not new results here. The new conclusions are an exact two-copy source formula, its saddle coupling and finite-rank Hessian structure, and a strict exponential counterexample to locking the gauge replicas. Nothing here evaluates the exact index at `(5,3,3,0)`.

## Exact source formula

Put `n=N²`, let `β` belong to the convergence cone `K` in [the envelope note](envelope.md), and take `λ>0`. Use a factor convention convenient for the Fourier transform:

\[
Q_{N,\lambda}(\alpha;\beta)
=\sum_a c_N(a)^2e^{-2\beta\cdot a}
 e^{-\lambda\|a-n\alpha\|^2/n}.
\tag{1}
\]

The exact coefficients are real. With normalized torus measure and `d=4`,

\[
\begin{aligned}
Q_{N,\lambda}
={}&\left(\frac n{4\pi\lambda}\right)^{d/2}
\int_{\mathbb R^d}dt\,
e^{-n\|t\|^2/(4\lambda)-in\alpha\cdot t}\\
&\qquad\times\int_{\mathbb T^d}d\theta\,
I_N(e^{-\beta+i\theta+it/2})
I_N(e^{-\beta-i\theta+it/2}).
\end{aligned}
\tag{2}
\]

Indeed the `θ` integral imposes equality of the two four-charge vectors, after which the ordinary Gaussian Fourier integral gives (1). The uniform absolute majorant justifies all interchanges. This identity uses the original exact index, including both original gauge projections. At `t=0` the product of the already-integrated indices is a modulus square. For general real `t` it is not pointwise positive.

Writing the original integrand as

\[
F_N(U;z)=\exp\left[\sum_{m\ge1}\frac{f(z^m)}m
 (\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1)\right],
\]

equation (2) contains independent `U_+` and `U_-` Haar integrals. No direct interaction between their eigenvalues is introduced. The only coupling is through `θ,t`.

## Stationary source equation

Consider any legitimate pair of large-rank saddle branches with source actions `\mathcal F_+(\ell_+)` and `\mathcal F_-(\ell_-)`, where

\[
\ell_+=-\beta+i\theta+it/2,
\qquad \ell_-=-\beta-i\theta+it/2,
\qquad q_\pm=\partial_{\ell_\pm}\mathcal F_\pm.
\]

The replica exponent is

\[
\mathcal F_+(\ell_+)+\mathcal F_-(\ell_-)
-\|t\|^2/(4\lambda)-i\alpha\cdot t.
\tag{3}
\]

Its two source equations are exactly

\[
q_+=q_-=q,\qquad t=2i\lambda(q-\alpha).
\tag{4}
\]

For a real charge saddle, put `t=i\tau` and

\[
\gamma=\beta+\tau/2=\beta+\lambda(q-\alpha).
\tag{5}
\]

The two fugacity sources become `e^{-\gamma\pm i\theta}`. A conjugate pair of original saddles is therefore a possible replica saddle, but it must still solve the original gauge saddle equation at radius `\gamma`. Formula (4) is charge locking, not eigenvalue locking.

For a continuum density in either copy, the formal original action is

\[
\mathcal S_\pm[\rho_\pm;z_\pm]
=\sum_{m\ge1}\frac{f(z_\pm^m)-1}{m}
 (\rho_\pm)_m(\rho_\pm)_{-m}.
\tag{6}
\]

The `-1` is the Haar contribution. Source differentiation gives

\[
(q_\pm)_j=\sum_{m\ge1}(D_jf)(z_\pm^m)
 (\rho_\pm)_m(\rho_\pm)_{-m},
\tag{7}
\]

because the chain-rule factor `m` cancels `1/m`. Equation (6) is a saddle description, not an assertion that the needed contour deformation or large-rank limit is justified.

There is also an exact finite-dimensional Hessian observation. In local holonomy coordinates `u_+,u_-`, the holonomy block before eliminating the eight source variables `(θ,t)` is block diagonal. Eliminating a nonsingular source block changes it by a matrix of rank at most eight. In particular, on the kernel of the two four-charge differentials, the replica coupling adds no quadratic form at all. Gaussian localization cannot independently cure a growing family of transverse holonomy modes.

## Scalar wall forced by the benchmark

For a smooth local entropy branch, the formal charge objective associated with (1) is

\[
2s(q)-2\beta\cdot q-\lambda\|q-\alpha\|^2.
\tag{8}
\]

Its critical equation agrees with (5):

\[
\nabla s(q)=\beta+\lambda(q-\alpha)=\gamma.
\tag{9}
\]

Consequently an interior scalar plateau, `\partial_1s=0`, forces `\gamma_1=0`, independently of how large `λ` is. At fixed transverse charge `(3,3,0)`, the established geometric plateau begins at scalar charge four. For the target scalar charge five, its plateau critical point is

\[
q_1=5-\beta_1/\lambda,\qquad \gamma_1=0,
\]

whenever `λ>β₁`. This is conditional on the proposed entropy and saddle interpretation; it is not an index theorem. It identifies precisely why the Gaussian ensemble does not avoid the scalar-wall asymptotic. Any smooth localization penalty has the same conclusion: the effective source equals the entropy gradient.

The positive scalar factor `D_N(x)=\prod_{k=2}^N(1-x^k)^{-1}` suggests a sharper scale. A fixed surplus `m\sim rN²` has scalar chemical potential `t(r)/N`, where

\[
r=\int_0^1\frac{u\,du}{e^{t(r)u}-1}.
\tag{10}
\]

For surplus `r=1`, `t(r)=0.814651136747611...`. Thus the unweighted scalar model at the benchmark surplus approaches the wall from inside at `x_1=\exp[-0.814651\ldots/N]`. At fixed canonical tilt and finite `λ`, the formal surplus is instead `r=1-\beta_1/\lambda`; the value one is recovered as `λ` tends to infinity. The companion [scalar calculation](replica-scalar-wall-30.md) records the coefficient justification. Applying that model to the signed exact index still requires control of its non-scalar factor and all interfering contributions.

## Strict loss from eigenvalue locking

The shortcut

\[
\left|\int F_N(U;z)dU\right|^2
\rightsquigarrow\int |F_N(U;z)|^2dU
\tag{11}
\]

can change the `N²` exponential rate. This already happens in the exact single-scalar specialization `f(z^m)=r^m`, with fixed `0<r<1`. Let

\[
F_{N,r}(U)=\exp\left[\sum_{m\ge1}\frac{r^m}{m}
(|\operatorname{Tr}U^m|^2-1)\right].
\]

The exact scalar index is

\[
\int_{SU(N)}F_{N,r}(U)dU=\prod_{k=2}^N(1-r^k)^{-1}.
\tag{12}
\]

Its logarithm is bounded uniformly in `N` at fixed `r`, so the square in (11) has zero `N²` pressure. In contrast,

\[
\liminf_{N\to\infty}\frac1{N²}
\log\int_{SU(N)}F_{N,r}(U)^2dU
\ge\frac{2r-1}{4}>0\qquad(r>1/2).
\tag{13}
\]

Proof: the integrand is invariant under overall `U(1)`, so the `SU(N)` and `U(N)` integrals agree. The Haar empirical eigenvalue large-deviation principle has rate

\[
\mathcal E(\rho)=\sum_{m\ge1}\frac{|\rho_m|²}{m}.
\]

This is the zero-potential case of [Hiai–Petz, *A large deviation theorem for the empirical eigenvalue distribution of random unitary matrices*, Ann. IHP 36 (2000), 71–85](https://www.numdam.org/item/AIHPB_2000__36_1_71_0.pdf). For fixed `r`, the added potential `2\sum r^m|\rho_m|²/m` is bounded and continuous. Its variational value at

\[
d\rho(\theta)=\frac{1+\cos\theta}{2\pi}d\theta,
\quad \rho_1=1/2,\quad \rho_{m\ge2}=0,
\]

is `(2r-1)/4`. The large-deviation lower bound gives (13); the `-1` in the adjoint character contributes only `O_r(1)`. Thus this is a strict asymptotic gap, not merely a finite-rank discrepancy.

The representation-theoretic meaning is exact. The true square counts two independently gauged scalar matrices. The locked integral gauges the two matrices only diagonally and includes mixed traces. At degree two, for example, the latter has the additional invariant `Tr(XY)`. The exponential gap shows that those extra channels cannot be treated as a harmless prefactor.

Equivalently, expand the class function in normalized irreducible characters, `F=\sum_R A_R\chi_R`. Then

\[
\left|\int F\right|²=|A_{\mathrm{triv}}|²,
\qquad \int|F|²=\sum_R|A_R|².
\tag{14}
\]

A controlled locking argument would therefore need an exponential estimate on all nontrivial gauge representations relative to the trivial one. Positivity of the sum supplies no such estimate.

## Pointwise positive filter obstruction

A translation-invariant quadratic filter on the fugacity torus has kernel `k(θ−φ)` and Fourier weights `w(a)=\widehat k(a)`. Positivity as an operator is equivalent to `w(a)\ge0`, but this does not imply pointwise positivity of `k`. If `k\ge0` pointwise, then

\[
|w(a)|\le w(0).
\tag{15}
\]

Hence an exact nonzero charge-window projector, whose weights vanish at the vacuum but are nonzero in the target window, cannot have a pointwise nonnegative stationary kernel. Its total quadratic form can still be positive. This elementary obstruction distinguishes the useful positivity of the coefficient norm from a positive matrix-integral measure.

## Remaining analytic target

The useful new scale is the `1/N` scalar collar selected by the positive dressing model inside the exact two-copy source formula. The genuine problem is to evaluate both original gauge projections uniformly in that collar, with four independent source directions, before replacing them by a conjugate saddle pair. The source formula is exact, while replica dominance and its connection to the dressed comparison remain open.
