# Current sum rule and nonstatic bound

## Result

A nonzero Matsubara susceptibility has an exact positive double-commutator bound at a canonical cutoff. For the spatial R-current, its bosonic double commutator depends on gradient and commutator-potential energies, without an inverse scalar mass. The fermionic contribution can also be reduced, after the prescribed symmetry average, to fermionic kinetic and Yukawa energies.

The continuum obstacle is ultraviolet: the positive sum includes vacuum spectral weight and diverges. Vacuum subtraction gives a signed sum rule and removes the inequality. An exact positive finite-energy window is available through time smearing, but its thermal correction is a nonlocal commutator and is not fixed by the equal-time energy identity.

Generic spatial localization additionally introduces scalar-amplitude terms. There is an exception worth pursuing: a transverse plane-wave current has no such term. That exception may support a partially spatially integrated analysis, although it does not resolve the ultraviolet problem.

## Positive spectral inequality

For a Hermitian physical operator \(A\) at finite volume and cutoff, define

\[
\chi_A(i\omega_n)=\int_0^\beta d\tau\,e^{i\omega_n\tau}
\langle A(\tau)A(0)\rangle_c,
\qquad \omega_n=2\pi nT.
\]

Let \(\rho_A\) be the Fourier transform of its commutator, positive at positive frequency. The Lehmann representation gives, for \(n\neq0\),

\[
\chi_A(i\omega_n)=\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega\rho_A(\omega)}{\omega^2+\omega_n^2},
\qquad
D_A:=\langle[A,[H,A]]\rangle
=\int_0^\infty\frac{d\omega}{\pi}\,\omega\rho_A(\omega).
\]

Consequently

\[
0\leq\chi_A(i\omega_n)\leq\frac{D_A}{\omega_n^2}.
\tag{1}
\]

The same formulas apply to a complex momentum mode paired with its adjoint, or to its two real components. They refer to the un-subtracted positive correlator; contact extensions must be carried when the cutoff is removed.

## Bosonic current algebra

For one canonically normalized charged scalar pair, let

\[
A_B(f)=q\int d^3x\,f(XD_iY-YD_iX)
=qX^TB_fY,
\qquad B_f=fD_i+D_if=2fD_i+\partial_i f.
\tag{2}
\]

Boundary terms are assumed to vanish. The current is a multiplication operator in scalar and gauge coordinates. It commutes with the scalar potentials, Yukawa term, and fermion kinetic term. At a canonical coordinate cutoff, the identity

\[
[A,[\tfrac12\sum P^2,A]]=\sum\left(\frac{\partial A}{\partial X}\right)^2
\]

is exact. For compact lattice links the corresponding gauge contribution is the squared group gradient of \(A\). In continuum canonical notation it gives

\[
D_B(f)=q^2\bigl(\|B_fX\|^2+\|B_fY\|^2\bigr)
+4q^2g^2\int d^3x\,f^2\|[X,Y]\|_{\mathrm{adj}}^2.
\tag{3}
\]

The last term comes from the gauge electric kinetic energy, not from commuting \(A_B\) with the scalar potential. For \(f=1\),

\[
D_B(1)=4q^2\int d^3x\,
\left[\|D_iX\|^2+\|D_iY\|^2+g^2\|[X,Y]\|_{\mathrm{adj}}^2\right].
\tag{4}
\]

Thus the global spatial-current sum rule has no curvature-mass denominator.

Write \(V_{\mathrm{grad}}=\frac12\sum_{I,j}\int\|D_jX_I\|^2\) and \(V_4=\frac{g^2}{2}\sum_{I<J}\int\|[X_I,X_J]\|^2\). The selected R-generator rotates two scalar planes with charge \(q=1/2\). Spatial isotropy and \(SO(6)_R\) invariance remove the cross-plane gauge-electric expectation and give

\[
\langle D_B\rangle
=\frac49\langle V_{\mathrm{grad}}\rangle
+\frac4{15}\langle V_4\rangle.
\tag{5}
\]

The coefficients count four charged scalar directions out of six, one spatial direction out of three, and two commutator pairs out of fifteen.

## Fermionic current algebra

Use the Majorana conventions of [Yukawa force bound](yukawa-force-bound.md). A representative of the specified internal generator is

\[
R=\frac{\Gamma_{45}+\Gamma_{67}}4,
\qquad L_i=\Gamma_iR,
\qquad J_i^F=\frac i2\int\theta^TL_i\theta.
\]

For real antisymmetric matrices, \(q(M)=i\theta^TM\theta/2\) satisfies

\[
[q(L),[q(K),q(L)]]=q([L,[L,K]]).
\]

Put \(K_4=\Gamma_{4567}\). Clifford multiplication gives

\[
[L_i,[L_i,\Gamma_I]]=
\begin{cases}
-\Gamma_I/4,&I=4,5,6,7,\\
(K_4-1)\Gamma_I/2,&I=8,9,
\end{cases}
\]

and, for the three spatial kinetic matrices, zero at \(j=i\) and \((K_4-1)\Gamma_j/2\) at \(j\neq i\). R-symmetry removes the nonsinglet \(K_4\) insertions; spatial isotropy then gives

\[
\langle D_F\rangle
=-\frac13\langle H_{F,\mathrm{kin}}+H_Y\rangle.
\tag{6}
\]

For the local canonical currents, cross double commutators between their bosonic and fermionic pieces vanish: the pieces use disjoint canonical variables, and the mixed Hamiltonian terms contain bosonic coordinates but no conjugate momenta. Combining (5) and (6) yields the bare energy-component identity

\[
\boxed{D_J=
\frac49\langle V_{\mathrm{grad}}\rangle
+\frac4{15}\langle V_4\rangle
-\frac13\langle H_{F,\mathrm{kin}}+H_Y\rangle.}
\tag{7}
\]

Equations (3)–(7) are canonical algebra statements. A point-split conserved lattice current can contain additional link variables and contact terms; those must be included in its exact cutoff sum rule. The continuum limit cannot discard Schwinger terms. This issue is familiar in relativistic density sum rules; see [Kurasawa–Suzuki, arXiv:1301.2644](https://arxiv.org/abs/1301.2644). The negative bare fermion vacuum energy in (6) contributes positively to the ultraviolet sum. Replacing it by a vacuum-subtracted thermal energy while retaining (1) would be incorrect.

The Yukawa force Casimir estimate controls one interaction contribution with \(O(N^2)\) color scaling, but does not turn (7) into a bound by positive total thermal energy. The individual bare bosonic and fermionic terms include cancelling vacuum contributions.

## Spatial localization and the transverse exception

The exact matrix \(B_f\) in (2) shows what changes away from zero momentum. For real \(f\),

\[
\|B_fX\|^2
\leq8\int f^2\|D_iX\|^2
+2\int(\partial_i f)^2\|X\|^2.
\tag{8}
\]

A generic local smearing therefore restores scalar-amplitude dependence even though the global current identity (4) is mass free. The bound on a Lorentzian zero-spatial-momentum spectral moment is not automatically a bound on the local positive KK screening measure, which includes all compact frequencies and transverse momenta.

There is an exact exception. For a plane wave and transverse polarization, \(A=\int e^{i\mathbf k\cdot\mathbf x}\,\boldsymbol\epsilon\cdot\mathbf J\) with \(\boldsymbol\epsilon\cdot\mathbf k=0\), the derivative term \(\boldsymbol\epsilon\cdot\nabla f\) vanishes. In particular, \(J_1(\mathbf k)\) with \(k_1=0\) avoids the term in (8). Its bosonic double commutator retains the same gradient/potential structure, with the appropriate adjoint pairing. The formal fermionic first-derivative smearing terms have vanishing one-point functions in the prescribed invariant state; regulator contact terms still require retention.

This transverse sector may support an alternative analysis after integrating over \(x_1\), retaining the remaining spatial reflection-positive representation. It has not been shown to supply the full local trace or the required continuation. For this sector, ultraviolet positive renormalization is the immediate obstruction, rather than the scalar-amplitude term in (8).

## Ultraviolet obstruction and an exact positive window

For the vacuum-normalized current at zero spatial momentum, the exact vacuum spectral density is

\[
\rho_{\mathrm{vac}}(\omega)=\frac{\pi^3}{6}\omega^2,
\qquad \omega>0.
\]

This follows from \(\int d^3x\,G_{11,\mathrm{vac}}^E(\tau,\mathbf x)=\pi^2/(6\tau^3)\). Per unit volume for the integrated current, the positive sum rule with a sharp frequency cutoff therefore contains

\[
D_{J,\mathrm{vac}}/V=\frac{\pi^2}{24}\Lambda^4.
\tag{9}
\]

The time-descendant sum has an even higher ultraviolet moment. A finite vacuum-subtracted sum rule can be meaningful, but its spectral integrand \(\rho_T-\rho_{\mathrm{vac}}\) is signed and does not obey (1).

A positive finite-energy window can instead be defined within the exact theory, without setting its ultraviolet cutoff equal to the energy being probed. Put

\[
A_E=\int_{\mathbb R}dt\,
\frac{E}{2\sqrt\pi}e^{-E^2t^2/4}A(t).
\]

Then \(\rho_{A_E}(\omega)=e^{-2\omega^2/E^2}\rho_A(\omega)\), and

\[
D_E:=\langle[A_E,[H,A_E]]\rangle
=\int_0^\infty\frac{d\omega}{\pi}\,
\omega e^{-2\omega^2/E^2}\rho_A(\omega),
\qquad
\int_0^E\frac{d\omega}{\pi}\,\omega\rho_A(\omega)
\leq e^2D_E.
\tag{10}
\]

The normalized current vacuum contribution is exactly \(D_{E,\mathrm{vac}}/V=\pi^2E^4/48\). The thermal correction to \(D_E\), however, is a double commutator smeared over unequal times. It is not given by (7). Estimating it by \(O(T^4)\) would require a controlled short-time expansion or another dynamical estimate. The equality of the probe scale and a hypothetical Wilsonian cutoff is not such a derivation.

## Charge dipole route

For a smooth charge smearing \(Q_f=\int fJ_0\), conservation gives \(\dot Q_f=\int\nabla f\cdot\mathbf J=:I_f\), with boundary terms retained. The same positive spectral representation implies

\[
\chi_{I_f}(i\omega_n)=D_{Q_f}-\omega_n^2\chi_{Q_f}(i\omega_n),
\qquad 0\leq\chi_{I_f}(i\omega_n)\leq D_{Q_f}.
\tag{11}
\]

Local R-invariant potentials and Yukawa couplings commute with the total \(Q_f\). For one scalar pair, its canonical double commutator contains

\[
D_{Q_f}^{B}=q^2\int d^3x\,|\nabla f|^2(X^2+Y^2).
\]

Thus the charge-smearing route replaces gradient-energy control by scalar-amplitude control. The formally first-order fermion Hamiltonian must again be regulated: a naïvely vanishing continuum double commutator would omit the relativistic Schwinger term. Finally, taking \(f=x_i\) to obtain the total spatial current uses an unbounded dipole; a compact cutoff produces boundary-current terms that cannot be discarded before the thermodynamic limit.

The established improvement is the mass-free energy-component identity for the global or transverse spatial current. It does not yet yield a continuum, uniform-in-\(N\) positive KK residue bound. The transverse partially integrated sector and the genuinely positive window (10) identify more specific next calculations than a bound on all scalar amplitudes.

Two subsequent calculations sharpen these directions. [The signed-moment construction](current-signed-moment.md) replaces the Gaussian window by a positive rational filter accessible through three Euclidean frequencies, with a protected stress coefficient and a conditional positive energy-window bound. [The transverse screening difference](transverse-screening-difference.md) supplies a positive, contact-free three-momentum observable controlling the partially integrated transfer norm. Its exact continuum vacuum moment also exhibits a nonzero contact contribution missed by a naive cancellation of the bare identities above.
