# Exact lattice periodization of the pure CS core

Date: 2026-10-20. The entire Gaussian–sine core admits an exact, normally convergent periodization along the physical gauge period. Its integral over one period cell unfolds to the complete Gaussian CS contour. On the trace-zero hyperplane the correct lattice is \(A_{N-1}\); removing the continuous center instead produces the weight lattice and a finite sum of \(N\) root-lattice cosets.

This construction produces a new theta density. There is a sharper obstruction to preserving the bare integrand: physical-period invariance is incompatible with its existing integer-root Gaussian automorphy. The incompatibility follows from the commutator of two translations and persists after imposing trace zero. Thus exact theta closure does not identify the bare compact core with the physical gauge integral. It specifies precisely what changes when one makes that closure.

The earlier [compact CS comparison](finite-beta-compact.md) distinguishes a lifted compact pure integral from an intrinsic torus density. The formulas here give the explicit periodizer, its trace decomposition, and the automorphy obstruction behind that distinction. They do not estimate the full physical correction or its capture currents.

## Physical period and pure core

Set

$$
L=-\frac{\pi}{\sqrt{15}}-\frac{\pi i}{5},\qquad
p=e^L,\qquad z=e^{Lu}.
\tag{1}
$$

The logarithmic lift of one counterclockwise physical gauge circle has period

$$
\boxed{
\omega=\frac{2\pi i}{L}
=-\frac{15}{4}-\frac{5i\sqrt{15}}4.}
\tag{2}
$$

The two relevant periods are different: multiplication of \(z\) by \(p\) shifts \(u\) by \(1\), while returning \(z\) to itself shifts \(u\) by \(\omega\).

Let

$$
H_{\mathbb C}
=\{\mathbf v\in\mathbb C^N:\ \sum_i v_i=0\},
\qquad
H_{\mathbb R}=H_{\mathbb C}\cap\mathbb R^N,
\qquad d=N-1,
$$
$$
D_N(\mathbf v)
=\prod_{i<j}(2\sin\pi(v_i-v_j))^2,
\qquad
G_N(\mathbf v)
=e^{\pi iN\,\mathbf v\cdot\mathbf v}D_N(\mathbf v).
\tag{3}
$$

Here \(\mathbf v\cdot\mathbf v=\sum_i v_i^2\) is the complex bilinear quadratic form. This is the pure trace-zero CS core with pair Gaussian coefficient \(+\pi i\), since

$$
\sum_{i<j}(u_i-u_j)^2
=N\sum_i(u_i-\bar u)^2,
\qquad \bar u=\frac1N\sum_i u_i.
\tag{4}
$$

It is entire on \(H_{\mathbb C}\). Its Gaussian decays along the physical real plane \(\omega H_{\mathbb R}\):

$$
\omega^2=-\frac{75}{8}+\frac{75i\sqrt{15}}8,\qquad
\left|e^{\pi iN\omega^2\,\mathbf x\cdot\mathbf x}\right|
=e^{-(75\pi\sqrt{15}/8)N|\mathbf x|^2}.
\tag{5}
$$

The sine product has only exponential growth along this plane, so the Gaussian dominates it.

## Entire theta periodizer

Let \(\Lambda\subset H_{\mathbb R}\) be either the root lattice or the weight lattice, defined explicitly below. Choose a real basis matrix \(B\) for \(\Lambda\), so \(\Lambda=B\mathbb Z^d\). Define

$$
\boxed{
\Theta_\Lambda(\mathbf v)
=\sum_{\lambda\in\Lambda}
G_N(\mathbf v+\omega\lambda).}
\tag{6}
$$

This series converges normally on every compact subset of \(H_{\mathbb C}\). Indeed, the leading logarithmic modulus of its summand is

$$
-\pi N\operatorname{Im}(\omega^2)|\lambda|^2+O_K(|\lambda|+1)
\tag{7}
$$

for \(\mathbf v\) in a fixed compact set \(K\). The linear term includes the finite exponential growth of \(D_N\). Equation (5) makes the quadratic term strictly negative. The same argument controls derivatives.

Consequently \(\Theta_\Lambda\) is entire and satisfies the physical-period identities

$$
\Theta_\Lambda(\mathbf v+\omega\lambda)
=\Theta_\Lambda(\mathbf v),
\qquad \lambda\in\Lambda.
\tag{8}
$$

It has an explicit finite sum of Riemann theta functions. Expand the sine product as the finite Fourier polynomial

$$
D_N(\mathbf v)
=\sum_{\mathbf m\in\mathcal M_N}
c_{\mathbf m}e^{2\pi i\mathbf m\cdot\mathbf v},
\qquad
\mathcal M_N\subset\{\mathbf m\in\mathbb Z^N:\ \sum_i m_i=0\}.
\tag{9}
$$

Define

$$
\vartheta(\mathbf z\mid T)
=\sum_{\mathbf n\in\mathbb Z^d}
\exp\!\left[\pi i\mathbf n^TT\mathbf n+2\pi i\mathbf n^T\mathbf z\right].
\tag{10}
$$

Substitution into (6) gives the exact identity

$$
\boxed{
\begin{aligned}
\Theta_\Lambda(\mathbf v)
={}&e^{\pi iN\,\mathbf v\cdot\mathbf v}
\sum_{\mathbf m\in\mathcal M_N}
c_{\mathbf m}e^{2\pi i\mathbf m\cdot\mathbf v}\\
&\times
\vartheta\!\left(
N\omega B^T\mathbf v+\omega B^T\mathbf m
\ \middle|\ N\omega^2B^TB
\right).
\end{aligned}}
\tag{11}
$$

The imaginary part of the theta matrix \(N\omega^2B^TB\) is positive definite, so (11) is a convergent theta representation rather than a formal sum.

## Exact unfolding

Let \(F_\Lambda\) be an oriented fundamental parallelotope for \(\omega\Lambda\) in \(\omega H_{\mathbb R}\), and let \(d\nu\) be any fixed translation-invariant holomorphic volume form on \(H_{\mathbb C}\). Absolute convergence and the lattice tiling give

$$
\boxed{
\int_{F_\Lambda}\Theta_\Lambda(\mathbf v)\,d\nu
=
\int_{\omega H_{\mathbb R}}G_N(\mathbf v)\,d\nu.}
\tag{12}
$$

This is an equality at every finite \(N\). The right side is also the complete Gaussian CS integral on a descending plane. For example, the direction \(\omega\) can be rotated within its Gaussian decay sector to \(-e^{i\pi/4}\), with orientation transported continuously. The integrand is entire, and the Gaussian dominates the finite Fourier polynomial on the closing arcs.

Equation (12) does not replace its left integrand by \(G_N\). The exact omitted term in such a replacement is

$$
\int_{F_\Lambda}[\Theta_\Lambda-G_N]\,d\nu
=
\sum_{\lambda\in\Lambda\setminus\{0\}}
\int_{F_\Lambda+\omega\lambda}G_N(\mathbf v)\,d\nu.
\tag{13}
$$

Thus an equality between a specified bare compact integral and the complete CS integral would still require a separate signed cancellation statement for the translated cells in (13). Periodization itself proves no such cancellation.

## Trace lattice and center quotient

The two lattices are

$$
Q=\{\mathbf n\in\mathbb Z^N:\ \sum_i n_i=0\},
\qquad
P=\left\{
\mathbf n-\frac{\sum_i n_i}{N}\mathbf1:\ \mathbf n\in\mathbb Z^N
\right\}.
\tag{14}
$$

They obey \(Q\subset P\) and \([P:Q]=N\).

For the physical \(SU(N)\) torus, \(\prod_i z_i=1\) means \(\sum_i u_i\in\omega\mathbb Z\). A choice of logarithmic lift can set that sum exactly to zero; the remaining lift ambiguity is \(\omega Q\). Thus its trace-zero torus is \(H_{\mathbb R}/Q\), multiplied by the common factor \(\omega\).

For the physical \(U(N)\) torus modulo its continuous central circle, orthogonal projection of its integer lattice onto \(H_{\mathbb R}\) gives \(P\). The relative torus is therefore \(\omega H_{\mathbb R}/\omega P\). The map from the \(SU(N)\) torus to this relative torus has kernel \(\mathbb Z_N\). A true physical pair density is invariant under that finite center. The bare core (3) is not automatically a function on either physical quotient.

A full period sum of the center-invariant pair core over \(\mathbb Z^N\) is divergent. If

$$
\widetilde G_N(\mathbf u)
=G_N(\mathbf u-\bar u\mathbf1),
\tag{15}
$$

then every translate indexed by \(\mathbf n+k\mathbf1\), \(k\in\mathbb Z\), gives the same summand. At a generic configuration these terms do not even tend to zero. One must remove the center or impose trace before forming a lattice sum of this pair core.

Choose representatives

$$
\mu_a=\sum_{i=1}^{a}e_i-\frac aN\mathbf1,
\qquad a=0,\ldots,N-1.
\tag{16}
$$

Then \(P=\bigsqcup_{a=0}^{N-1}(Q+\mu_a)\), and

$$
\boxed{
\Theta_P(\mathbf v)
=\sum_{a=0}^{N-1}
\Theta_Q(\mathbf v+\omega\mu_a).}
\tag{17}
$$

This is the finite coset sum that accompanies removal of the continuous center. With an unnormalized translation-invariant volume form, (12) gives

$$
\int_{F_Q}\Theta_Q\,d\nu
=\int_{F_P}\Theta_P\,d\nu
=\int_{\omega H_{\mathbb R}}G_N\,d\nu,
\qquad
\int_{F_Q}\Theta_P\,d\nu
=N\int_{\omega H_{\mathbb R}}G_N\,d\nu.
\tag{18}
$$

The factor \(N\) is a cell-index factor, not an additional exponential saddle weight. Normalized Haar measures must divide by the corresponding cell volumes.

## A Gaussian center introduces coset weights

One can instead add a one-body Gaussian in the central coordinate and periodize over all of \(\mathbb Z^N\). This is a different starting integrand. Its exact decomposition makes the trace issue explicit.

Write \(\mathbf u=\mathbf v+c\mathbf1\), \(\mathbf v\in H_{\mathbb C}\), and consider

$$
F_N(\mathbf u)=e^{\pi iN\sum_i u_i^2}D_N(\mathbf u).
\tag{19}
$$

For \(\mathbf n\in\mathbb Z^N\), write \(\sum_i n_i=a+Nk\), \(0\le a<N\), and project \(\lambda=\mathbf n-(\sum_i n_i)\mathbf1/N\in Q+\mu_a\). The quadratic form splits into its trace-zero and central parts. Therefore

$$
\boxed{
\sum_{\mathbf n\in\mathbb Z^N}
F_N(\mathbf u+\omega\mathbf n)
=
\sum_{a=0}^{N-1}
\theta_a(c)\,\Theta_Q(\mathbf v+\omega\mu_a),}
\tag{20}
$$

where

$$
\theta_a(c)
=\sum_{k\in\mathbb Z}
\exp\!\left[
\pi iN^2\left(c+\omega(k+a/N)\right)^2
\right].
\tag{21}
$$

Both sides converge normally. Formula (20) retains the \(N\) trace cosets and their central theta weights. Setting \(c=0\) does not by itself reduce it to the single root-lattice sum \(\Theta_Q\). Dividing an unconstrained Gaussian integral by its center integral and imposing a compact trace constraint are operations that must be matched through this finite coset structure.

## Incompatible automorphy

The bare core has exact integer-root transport. Since the sine product is unchanged by \(\mathbf r\in Q\),

$$
G_N(\mathbf v+\mathbf r)
=
e^{2\pi iN\mathbf r\cdot\mathbf v+\pi iN|\mathbf r|^2}
G_N(\mathbf v).
\tag{22}
$$

Suppose a nonzero function \(\Phi\) on \(H_{\mathbb C}\) retained (22) and were also periodic under the physical root lattice:

$$
\Phi(\mathbf v+\omega\mathbf q)=\Phi(\mathbf v),
\qquad \mathbf q\in Q.
\tag{23}
$$

Evaluate \(\Phi(\mathbf v+\mathbf r+\omega\mathbf q)\) in the two possible orders. Commutativity of translations requires

$$
e^{2\pi iN\omega\,\mathbf r\cdot\mathbf q}=1
\qquad\text{for every }\mathbf r,\mathbf q\in Q.
\tag{24}
$$

Taking \(\mathbf r=\mathbf q=e_1-e_2\) gives \(e^{4\pi iN\omega}=1\), which is impossible because \(\operatorname{Im}\omega\ne0\). Therefore:

$$
\boxed{\text{No nonzero function can satisfy both (22) and (23).}}
\tag{25}
$$

The argument applies to meromorphic functions as well as entire ones. It is already an obstruction on the trace-zero space; a center-of-mass choice cannot remove it. In particular, the theta density (6) necessarily changes the integer-root transport of the pure Gaussian core.

There is also a zero-divisor obstruction to repairing the bare core by a globally nonvanishing multiplier. Its zeros include \(v_i-v_j\in\mathbb Z\), and that divisor is not invariant under a generic physical shift \(\omega\mathbf q\). For example, a generic point on \(v_1=v_2\) is moved off every sine-zero divisor by \(\mathbf q=e_1-e_2\), after choosing the remaining coordinates generically. Multiplication by a nowhere-zero holomorphic factor preserves the zero divisor, so it cannot make this core physically periodic. A repair that adds or cancels divisors is part of a changed global factorization.

## One-dimensional theta model

The change of compatible period can be seen without the sine product. For \(\kappa>0\), define

$$
\Theta_{\kappa,\omega}(u)
=\sum_{n\in\mathbb Z}e^{\pi i\kappa(u+n\omega)^2}
=e^{\pi i\kappa u^2}
\vartheta(\kappa\omega u\mid\kappa\omega^2).
\tag{26}
$$

It is \(\omega\)-periodic. Its compatible Gaussian automorphy is

$$
\Theta_{\kappa,\omega}\!\left(u+\frac1{\kappa\omega}\right)
=
e^{2\pi i u/\omega+\pi i/(\kappa\omega^2)}
\Theta_{\kappa,\omega}(u),
\tag{27}
$$

with transverse step \(1/(\kappa\omega)\), rather than the original sine period \(1\). Gaussian Fourier integration gives the equivalent exact expansion

$$
\boxed{
\Theta_{\kappa,\omega}(u)
=\frac1{\sqrt{-i\kappa\omega^2}}
\sum_{m\in\mathbb Z}
\exp\!\left[
-\frac{\pi i m^2}{\kappa\omega^2}
+\frac{2\pi i m u}{\omega}
\right].}
\tag{28}
$$

The square root is fixed by \(\operatorname{Re}(-i\kappa\omega^2)>0\). The Fourier charges are \(m/\omega\). This is a different charge lattice from the integer charges in the finite sine polynomial (9).

## Scope

Equations (11)–(12) supply an exact theta representation and Gaussian unfolding for the pure core. Equations (17) and (20) specify the root/weight lattice and center corrections. Equation (25) shows why this closure cannot simultaneously preserve the pure core's integer-period Gaussian transport.

Applying a global contour construction to the original gauge integral must retain the factor that restores its physical periodicity and its associated continuation data. The complementary [corrected-cycle monodromy analysis](finite-beta-corrected-cycle-monodromy.md) addresses that full-source continuation. The periodized pure density is a precisely defined auxiliary model; its complete CS integral is not, by this construction alone, the original physical \(A\)-cycle integral.
