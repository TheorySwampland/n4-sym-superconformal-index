# Auxiliary AdS evaluation of the uniform vacuum score

The uniform marginal vacuum residual has a finite local BKM tangent norm, with an exact positive radial integral and an $O(c_N)$ bound at every fixed ball-to-temperature ratio. The calculation uses an auxiliary massless scalar on fixed AdS$_5$ to realize the protected dimension-four conformal module. It uses neither a Gaussian model for the full interacting SYM theory nor a semiclassical gravitational approximation.

The result evaluates the projected local-real-space variational norm left open in [uniform-marginal-local-representative.md](uniform-marginal-local-representative.md). It does not assert that the particular representative in that note has finite absolute modular-generator moment. The thermal conditional insertion, boundary connection, and unequal-state escort response remain separate.

## Protected module and canonical normalization

Let $M_s$ be the Hermitian conformal marginal primary in the coordinate $s=\log\lambda$, with

\[
C_M=\frac{12c_N}{\pi^4},\qquad
\mathcal A_M=\frac{\pi^2C_M}{192}.
\tag{1}
\]

Its actual SYM vacuum module has the mass-resolved norm

\[
\|F\|^2=\mathcal A_M\int_0^\infty d(m^2)\,m^4
\int\frac{d^3k}{(2\pi)^3\,2\sqrt{m^2+|k|^2}}|F_m(k)|^2.
\tag{2}
\]

This is the irreducible positive-energy scalar conformal representation of dimension four. Its scale is fixed by (1); no thermal correlator is used in defining the module.

Consider a canonical massless scalar $\phi$ on Poincaré AdS$_5$ of radius one,

\[
ds^2=z^{-2}(-dt^2+d\mathbf x^2+dz^2),\qquad
S_{\rm aux}=-\frac\eta2\int d^5x\sqrt{-g}\,g^{ab}\partial_a\phi\partial_b\phi,
\tag{3}
\]

with the normalizable $\Delta=4$ boundary condition. The canonical two-point function is

\[
\langle\phi(z,x)\phi(z',y)\rangle
=\frac{(zz')^2}{2\eta}\int_0^\infty d(m^2)
J_2(mz)J_2(mz')W_m(x-y),
\tag{4}
\]

where $W_m$ is the ordinary four-dimensional Klein–Gordon Wightman function with measure $d^3k/[(2\pi)^3\,2E_m(k)]$. This is the $d=4,\nu=2$ specialization of [Dütsch and Rehren, math-ph/0209035, equations (4.5)–(4.16)](https://arxiv.org/pdf/math-ph/0209035); section 4.3 identifies the AdS and boundary conformal representations on this same one-particle space.

Since $J_2(mz)=m^2z^2/8+O(z^4)$, choosing

\[
\boxed{\eta=8\mathcal A_M=\frac{\pi^2C_M}{24}=\frac{c_N}{2\pi^2},
\qquad M_{\rm aux}(x)=4\eta\lim_{z\downarrow0}z^{-4}\phi(z,x)}
\tag{5}
\]

makes the boundary two-point function exactly the protected one in (2). Indeed, the squared boundary factor multiplies $m^4/(128\eta)$ in (4), producing $\eta m^4/8=\mathcal A_Mm^4$. Thus (5) is a direct Hilbert-space normalization, not an assumed gravitational dictionary.

## Why the local real space is the AdS wedge space

Only a one-particle localization statement is needed. For the Poincaré AdS wedge

\[
W_\infty=\{(z,t,\mathbf x):z>0,\ x_1>|t|\},
\tag{6}
\]

the real Hankel transform in (4) resolves the normalizable scalar into ordinary massive four-dimensional fields without changing the condition $x_1>|t|$. The transform is complete, by

\[
\int_0^\infty zJ_2(mz)J_2(m'z)\,dz=\frac{\delta(m-m')}{m}.
\tag{7}
\]

In particular, factorized real tests in $z$ and in the Minkowski wedge are dense in the mass-resolved wedge space. Their Tomita operator is the direct integral of the massive wedge Tomita operators. All masses have the same Lorentz boost modular group and wedge reflection.

The Lorentz-covariant boundary generalized-free realization of (2) has those same wedge modular data. They can be obtained by the ordinary Bisognano–Wichmann argument or directly from [Gaier and Yngvason, math-ph/9910032, Theorem 3.1](https://arxiv.org/pdf/math-ph/9910032), specialized to a Lorentz-invariant spectral weight. Multiplication by the positive mass weight does not change the boost or reflection. A closed real standard subspace is the fixed real space of its Tomita operator, so the two wedge standard subspaces agree under (5).

The common positive-energy $SO(2,4)$ representation then transports (6) to the wedge associated with the boundary ball diamond,

\[
\boxed{W_R=\{(z,t,\mathbf x):z>0,\ \sqrt{z^2+|\mathbf x|^2}+|t|<R\}.}
\tag{8}
\]

This proves the boundary-ball/auxiliary-wedge equality of local real standard spaces. The same geometric region is the wedge in [Rehren, *Algebraic Holography*, hep-th/9905179](https://arxiv.org/abs/hep-th/9905179), but no identification of the full SYM algebra with an auxiliary free algebra is used.

There is a source distinction worth preserving. Dütsch–Rehren explicitly qualify their section 5 field-to-algebra discussion as not rigorous. The argument above uses their explicit section 4 Hilbert-space realization and common representation, then the wedge Tomita data and the real standard-space characterization. It does not promote that qualified discussion into a general algebra-isomorphism theorem.

For the actual SYM module, the geometric ball modular group and PCT conjugation preserve the module, as in the preceding local-representative note. Its orthogonal projection $P_M$ therefore commutes with the Tomita data. The projected real local space is exactly the fixed real space of the restricted Tomita operator, and hence is the same space established in (8).

## Quadratic metric and auxiliary coherent energy

Let $\delta$ be a real local vacuum tangent supported in this conformal module. The intrinsic BKM form has the dual expression

\[
I_B(\delta)=\sup_{A=A^*\in\mathcal A(B_R)}
\left\{2\delta(A)-\langle A\Omega,\ell(\Delta_B)A\Omega\rangle\right\},
\qquad \ell(x)=\frac{x-1}{\log x},
\tag{9}
\]

with centering understood. Because $P_M$ commutes with $\ell(\Delta_B)$, the covariance form splits into the primary-module and orthogonal parts. The tangent sees only the first. Consequently (9) equals the variational norm on the module's local real standard space.

For clarity, this reduction is also valid at the level of form domains. The closure of $\{A\Omega:A=A^*\}$ is the fixed space of Tomita. For real fixed vectors, $\|\Delta_B^{1/2}\xi\|=\|\xi\|$, and $0<\ell(x)\leq(1+x)/2$. Thus ordinary approximation by self-adjoint local vectors also approximates the covariance form. A primary-module vector in the real standard space can be used in the supremum without requiring that it itself be an exact bounded-field vector.

In the auxiliary free theory, a coherent curve with classical mean $t\phi$ has the same first-order real functional on this one-particle space. The coherent relative entropy is quadratic in $t$. The standard-subspace entropy formula and the massive wedge energy identity are proved in [Ciolli, Longo and Ruzzi, arXiv:1906.01707v2, Theorems 4.5 and 5.1](https://arxiv.org/pdf/1906.01707). Applying the latter to the direct integral in (4), and using (7), gives the canonical AdS boost charge on $W_\infty$. Transforming the charge by the same AdS isometry gives, on (8),

\[
D_{\rm aux}(t\phi\Vert0)=t^2E_{\xi_R}[\phi],
\qquad
\boxed{I_B(\delta_\phi)=2E_{\xi_R}[\phi].}
\tag{10}
\]

The factor two follows from the convention $D(t)=\frac12t^2I+o(t^2)$. Here

\[
\xi_R=\frac\pi R\left[(R^2-t^2-|\mathbf x|^2-z^2)\partial_t
-2t(\mathbf x\cdot\nabla_{\mathbf x}+z\partial_z)\right],
\tag{11}
\]

and $E_{\xi_R}$ is the canonical scalar charge in the half-ball Cauchy surface $t=0$, $z^2+|\mathbf x|^2<R^2$. The canonical scalar stress tensor is fixed by (3). No metric perturbation, gravitational canonical energy, or large-$N$ entropy formula enters (10).

One way to justify the integration step in (10) is to first use wave packets with compact spectral support. Coherent entropy and the one-particle entropy form add over orthogonal mass sectors. The $z$-gradient term becomes the mass term under the real Hankel transform, with the boundary terms absent for normalizable data. Positive quadratic-form closure then extends the formula to finite-energy data. This is a consequence of the massive wedge theorem, rather than an unsupported application of a flat-space formula to arbitrary curved regions.

## The uniform residual profile

The uniform source has spectral multiplier

\[
g_\beta(m)=-\frac\beta2\operatorname{csch}\frac{\beta m}{2}
=-\beta\sum_{n\geq0}e^{-(n+1/2)\beta m}.
\tag{12}
\]

Under (5), its real response is represented in the wedge by

\[
\boxed{
\phi_\beta(t,z)=\frac{z^2}{2}\int_0^\infty dm\,m^2g_\beta(m)J_2(mz)\cos(mt).
}
\tag{13}
\]

The factor is fixed by the boundary response: $4\eta\lim z^{-4}\phi_\beta=2\mathcal A_M\int dm\,m^4g_\beta(m)\cos(mt)$, exactly equation (5) of the local-representative note.

For $a>0$,

\[
\int_0^\infty m^2e^{-am}J_2(mz)\,dm
=\frac{3z^2}{(a^2+z^2)^{5/2}}.
\]

Thus

\[
\boxed{
\phi_\beta(t,z)=-\frac{3\beta z^4}{2}
\sum_{n\geq0}\operatorname{Re}
\left[\big((n+\tfrac12)\beta-it\big)^2+z^2\right]^{-5/2}.
}
\tag{14}
\]

At $t=0$, its time derivative is zero. Define the dimensionless profile

\[
\Phi(u)=-\frac32u^4\sum_{n\geq0}
\left[(n+\tfrac12)^2+u^2\right]^{-5/2},
\qquad \phi_\beta(0,z)=\Phi(z/\beta).
\tag{15}
\]

It is smooth for $u\geq0$, behaves as $u^4$ at zero, and tends to $-1$ at large $u$. The homogeneous response is not a global Hilbert vector because of the infinite transverse volume. That causes no wedge ambiguity: extend its $t=0$ data smoothly beyond the closed half-ball and cut them off outside a larger compact bulk spatial set. The resulting normalizable data are in the one-particle Hilbert space. They agree on the wedge by finite propagation, and (10) depends only on their half-ball data. The boundary behavior $z^4$ makes both the weighted $L^2$ and energy forms finite near $z=0$. Different extensions give the same local real functional.

This extension is equivalent, on the local real standard space, to the finite-norm representative already constructed in [uniform-marginal-local-representative.md](uniform-marginal-local-representative.md). It changes the representative while preserving the local tangent; the failed graph-domain estimate for that earlier representative is therefore not an obstruction.

## Exact score and all-radius bound

At $t=0$, the profile is spatially homogeneous and has zero time derivative. Its canonical energy density is $T_{tt}=\eta(\partial_z\phi_\beta)^2/2$. Integrating (11) over the transverse ball gives

\[
E_{\xi_R}[\phi_\beta]
=\frac{4\pi^2\eta}{15R}\int_0^R dz\,
z^{-3}(R^2-z^2)^{5/2}\,[\partial_z\phi_\beta(0,z)]^2.
\tag{16}
\]

The BKM tangent norm of the local uniform residual is therefore

\[
\boxed{
I_B(\delta_{\rm unif}^{B_R})
=\frac{4c_N}{15r}\int_0^rdu\,
u^{-3}(r^2-u^2)^{5/2}[\Phi'(u)]^2,
\qquad r=R/\beta.
}
\tag{17}
\]

The integral is finite at $u=0$ because $\Phi'(u)=O(u^3)$, and at $u=r$ because of the vanishing boost weight. It is manifestly nonnegative.

There are two useful explicit bounds. Differentiating (15) gives

\[
|\Phi'(u)|\leq186\zeta(5)u^3.
\tag{18}
\]

Using $\int_0^r u^3(r^2-u^2)^{5/2}du=2r^9/63$ in (17) gives the first bound below. For the second, differentiate $u^2J_2(mu)$ before applying Hankel orthogonality:

\[
\int_0^\infty u^{-3}[\Phi'(u)]^2du
=\frac14\int_0^\infty dm\,m^5g_1(m)^2
=30\zeta(5).
\tag{19}
\]

The resulting all-radius statement is

\[
\boxed{
I_B(\delta_{\rm unif}^{B_R})
\leq c_N\min\left\{
\frac{30752}{105}\zeta(5)^2r^8,\;8\zeta(5)r^4
\right\}.
}
\tag{20}
\]

Both asymptotic constants are attained in their respective limits:

\[
I_B=\frac{30752}{105}\zeta(5)^2c_Nr^8+O(c_Nr^{10})
\quad(r\downarrow0),
\]

\[
\frac{I_B}{c_Nr^4}\longrightarrow8\zeta(5)
\quad(r\to\infty).
\tag{21}
\]

The first follows from $\Phi(u)=-(93/2)\zeta(5)u^4+O(u^6)$; it agrees with the universal dimension-four scalar small-ball Hessian. The second follows from dominated convergence in (17) using (19).

## Scope of the closure

Equation (17) computes the actual interacting vacuum tangent's projected BKM form under the usual conformal modular and PCT hypotheses already used for its local representative. Equation (20) is uniform in rank and coupling and has no spectator volume. Every actual finite-dimensional ball restriction has a BKM Hessian no larger than this full local variational form.

The theorem concerns the local extension of the uniform residual distribution. It does not establish convergence of a particular finite-sphere coupling derivative in the flat limit. It does not compute the full signed form for an arbitrary fixed global representative, and it does not bound any finite thermal-vacuum relative entropy. The [uniform above-one score note](uniform-marginal-renyi-score.md) additionally controls the vacuum tangent Hessian on a fixed order interval through imaginary modular flow. The remaining interacting transfer still includes the conditional thermal midpoint insertion and the common near-boundary source, tested in the unequal-state escort norm. The auxiliary Gaussian calculation is confined to the protected module and its linear tangent geometry.
