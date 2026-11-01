# Regulated quantum source bound

## Result

Localized source control can be advanced beyond classical stability at a fixed ultraviolet regulator. Two useful statements are established below: the fermionic part of a local R-current source has a volume-local \(O(N^2)\) free-energy bound for an arbitrary interacting Hamiltonian, and an interacting bosonic matrix-scalar measure admits a conditional-Gaussian bound on a smeared current variance. Neither yet establishes the renormalized local bound required for the full thermal SYM correlator.

The remaining steps are explicit. For the regulated fermionic source, an \(N\)-independent zero-free complex-source disk would upgrade the free-energy bound to the desired \(O(N^2)\) connected Hessian. For the bosonic comparison, fermion/Yukawa effects and removal of ultraviolet contact contributions remain uncontrolled. The exact Gaussian fermion calculation below calibrates these missing steps; it is not substituted for the interacting target.

## Quantum scalar stability

Consider one charged pair of real adjoint scalar coordinates \(X,Y\), with conjugate momenta \(P_X,P_Y\), charge \(q\), and real localized chemical potential \(\mu\). At a canonical cutoff the momentum completion is an exact operator identity,

\[
\frac12(P_X^2+P_Y^2)-q\mu(XP_Y-YP_X)
=\frac12(P_X+q\mu Y)^2
+\frac12(P_Y-q\mu X)^2
-\frac12q^2\mu^2(X^2+Y^2).
\tag{1}
\]

There is no ordering remainder: each shifted coordinate commutes with the momentum in its cross term. Sum (1) over color and spatial sites. The covariant Sobolev estimate in [thermal source bound](thermal-source-bound.md) is a pointwise inequality on scalar configurations, hence also a multiplication-operator quadratic-form inequality. If

\[
q^2C_S\|\mu\|_{L^3}^2<1,
\]

the negative term is controlled by the scalar gradient energy, with the conformal curvature term included on the sphere. The classical commutator potential is nonnegative. Thus the regulated purely bosonic Hamiltonian remains semibounded under this source, with no color factor in the smallness criterion.

This does not prove the same lower bound for the full Hamiltonian by simply dropping fermions. The Yukawa operator is not positive on its own. Supersymmetry makes the complete undeformed Hamiltonian nonnegative, but that fact does not justify subtracting or discarding its fermionic part in (1). A localized R-source also need not be the charge appearing in a positive global supercharge anticommutator.

A subsequent [Yukawa force calculation](yukawa-force-bound.md) controls the actual local interaction force with an \(O(\lambda(N^2-1))\) operator-square bound. Completing scalar squares with that result avoids a spurious color-counting loss, but the direct bound still deteriorates with the inverse curvature mass. It does not supply the uniform thermal comparison needed below.

## Interacting bosonic variance

Here is a separate exact finite-cutoff inequality that retains the scalar commutator interaction. Use a finite Euclidean lattice with compact gauge links in the adjoint representation and six canonically normalized real scalar fields. Let \(d_A=N^2-1\). Consider the positive bosonic measure with action

\[
S_B=S_g[A]+\frac12\sum_I X_I^T K_A X_I
+\sum_{I<J}c\,\|[X_I,X_J]\|^2,
\qquad c\geq0,
\tag{2}
\]

where \(K_A>0\) is the common gauge-covariant lattice kinetic operator including an infrared regulator or the sphere curvature mass. This is a specified bosonic cutoff system, not the full fermionic thermal measure.

Conditional on the gauge field and all scalars except \(X_I\), the remaining field is a centered Gaussian. Its covariance satisfies

\[
C_I=(K_A+V_I)^{-1}\leq K_A^{-1},
\qquad V_I\geq0,
\tag{3}
\]

because each commutator term is a positive quadratic form in that one scalar. This does not require joint convexity of the quartic potential.

For a smeared current rotating two scalar species, write

\[
J_f=qX_1^T B_fX_2.
\]

For an antisymmetric covariant derivative, integration by parts gives \(B_f=fD+Df\); the chosen local lattice current supplies the corresponding finite matrix. It depends on the gauge links and the test function, not on the scalar fields. Conditional integration of \(X_1\) gives

\[
\begin{aligned}
\langle J_f^2\rangle_B
&=q^2\left\langle X_2^TB_f^TC_1B_fX_2\right\rangle_B\\
&\leq q^2\left\langle X_2^TB_f^TK_A^{-1}B_fX_2\right\rangle_B\\
&\leq q^2\left\langle
\operatorname{Tr}(B_f^TK_A^{-1}B_fK_A^{-1})
\right\rangle_B.
\end{aligned}
\tag{4}
\]

The last step conditionally integrates \(X_2\) in the original measure and uses (3) again. The matrix \(B_f^TK_A^{-1}B_f\) is positive and independent of the scalars, which is what makes the second inequality valid despite their interaction.

Unitary adjoint links imply the covariant lattice heat-kernel bound

\[
\|(K_A^{-1})_{xy}\|_{\mathrm{op}}\leq G_0(x,y),
\]

where \(G_0\) is the scalar Green function with the same kinetic coefficients and infrared regulator. This follows by expanding the heat kernel into lattice walks: each link product has operator norm at most one. If \(b_f(x,y)\) bounds the operator norm of the local matrix element \((B_f)_{xy}\), (4) implies

\[
\boxed{\langle J_f^2\rangle_B
\leq q^2d_A\,
\operatorname{Tr}_{\mathrm{site}}(b_f^TG_0b_fG_0).}
\tag{5}
\]

The scalar constant involves only sites adjacent to the source support. Its color dependence is exactly \(d_A\), and the bound holds for arbitrary nonnegative commutator coupling \(c\) and arbitrary gauge weight \(e^{-S_g}\). A finite sum of charged scalar pairs is handled by Cauchy–Schwarz, introducing only a fixed flavor multiplicity.

There are two limitations. First, the scalar constant can diverge when the cutoff is removed: a Euclidean self-variance includes current contact terms. A bound on the unrenormalized self-variance does not bound the separated correlator after subtracting these terms. Second, integrating out the physical fermions inserts a scalar-dependent determinant or Pfaffian. The centered positive conditional-Gaussian argument (3) then no longer applies. No domination of the full supersymmetric measure by (2) has been established.

## Fermionic source in the full Hamiltonian

Choose a canonical spatial cutoff with two spin modes for each of the four Weyl fermions at every site and adjoint color. A regulator with additional fixed multiplicity only changes the numerical constants below. For the selected generator,

\[
Q_x^F=\frac12\sum_{a=1}^{d_A}\sum_{\alpha=1}^2
(n_{1a\alpha,x}-n_{2a\alpha,x}),
\qquad \|Q_x^F\|=d_A.
\]

For a localized profile,

\[
V_F=\sum_x\mu_xQ_x^F,
\qquad
b_N:=\|V_F\|\leq d_A\sum_x|\mu_x|.
\tag{6}
\]

Gauge projection cannot increase the norm. The same type of bound holds for spatial fermion-current bilinears. In continuum units the right side is proportional to \(d_A a^{-3}\int|\mu|\), with lattice spacing \(a\): it is local in support and independent of the total spatial volume, but cutoff dependent.

Let \(H\) now be the full self-adjoint interacting regulated Hamiltonian, including gauge, scalar and Yukawa terms, with a finite thermal trace. Set

\[
Z_N(s)=\operatorname{Tr}_{\mathrm{phys}}e^{-\beta(H-sV_F)},
\qquad W_N(s)=\log[Z_N(s)/Z_N(0)].
\]

For real \(s\), bounded perturbation gives

\[
|W_N(s)|\leq\beta|s|b_N.
\tag{7}
\]

For complex \(s\), the Duhamel series and Schatten Hölder inequality bound each ordered insertion by \(Z_N(0)b_N^m\). The time simplex has volume \(\beta^m/m!\), so

\[
\left|\frac{Z_N(s)}{Z_N(0)}-1\right|
\leq e^{\beta|s|b_N}-1,
\qquad
\left|\frac{Z_N(s)}{Z_N(0)}\right|
\leq e^{\beta|s|b_N}.
\tag{8}
\]

This proves a local \(O(N^2)\) free-energy estimate despite arbitrary interactions. It guarantees a zero-free disk only for

\[
|s|<\frac{\log2}{\beta b_N}=O(N^{-2}).
\tag{9}
\]

The direct Kubo–Mori estimate is \(0\leq W_N''(0)\leq\beta^2b_N^2\), which is \(O(N^4)\). Division by \(C_J\) still leaves an unwanted \(O(N^2)\) factor.

There is a sharper reduction of the remaining problem. If a zero-free disk \(|s|<r\) with \(r\) independent of \(N\) were proved, choose the analytic logarithm with \(W_N(0)=0\). Equation (8) gives \(\operatorname{Re}W_N(s)\leq\beta b_Nr\). Carathéodory's coefficient estimate applied to \(\beta b_Nr-W_N(s)\) then gives

\[
\boxed{|W_N''(0)|\leq\frac{4\beta b_N}{r}=O(N^2).}
\tag{10}
\]

Thus, for this regulated fermionic source, an \(N\)-independent zero-free disk is the precise extra interaction estimate needed to recover connected color counting. The bounded-operator argument alone does not furnish it.

One possible way to establish the disk is an all-order connected-cumulant bound. Let \(c_{m,N}=\partial_s^mW_N(0)\), including the ordered imaginary-time integrations implicit in this derivative. If, for a fixed localized profile,

\[
|c_{m,N}|\leq C_J(N,\lambda)K_\lambda m!r_\lambda^{-m}
\qquad(m\geq1)
\]

holds uniformly in \(N\) and in the thermodynamic regulator, its Taylor series gives a common analytic logarithm for \(|s|<r_\lambda\). Exponentiating and using equality with the exact partition ratio near zero proves that this ratio has no zeros in that disk. Fixed-order color counting alone does not supply the required control as \(m\to\infty\); the dependence of its constants on insertion number is essential. This is an additional sufficient criterion, not a bound proved here for the interacting theory.

## Gaussian fermion calibration

An unprojected number-conserving quadratic fermion Hamiltonian permits an exact comparison. Let \(K\) be any Hermitian one-particle Hamiltonian and \(M\) the Hermitian source matrix. Then

\[
Z_F(s)=\det[1+e^{-\beta K+\beta sM}].
\tag{11}
\]

For real \(s\), the divided-difference formula for the Hessian of a trace function, together with the bound \(0\leq(d/dx)(1+e^{-x})^{-1}\leq1/4\), gives

\[
0\leq W_F''(s)\leq\frac{\beta^2}{4}\operatorname{Tr}M^2.
\]

For the chosen R-generator,

\[
\operatorname{Tr}M^2=d_A\sum_x\mu_x^2,
\qquad \|M\|=\frac12\|\mu\|_\infty.
\tag{12}
\]

The Hessian therefore has the desired color scaling without any restriction on the Hermitian background \(K\).

There is also an exact zero-free strip. Every eigenvalue of \(-\beta K+\beta sM\) has imaginary part bounded by \(\beta|\operatorname{Im}s|\|M\|\), as follows by taking its expectation in a normalized right eigenvector. A zero of (11) would require an eigenvalue equal to an odd multiple of \(i\pi\). Hence

\[
Z_F(s)\neq0
\quad\text{if}\quad
|\operatorname{Im}s|<\frac{\pi}{\beta\|M\|}
=\frac{2\pi}{\beta\|\mu\|_\infty}.
\tag{13}
\]

This strip is independent of \(N\) for a static arbitrary Hermitian one-particle \(K\). A dynamical Euclidean bosonic background instead produces time-ordered evolution with generally noncommuting \(K(\tau)\); Majorana pairing, gauge holonomy and Pfaffian phases also lie outside the single-Hermitian-matrix argument. Gauge-singlet projection and unrestricted bosonic dynamics therefore do not preserve (11) automatically. Even a positive mixture of individually zero-free determinants can develop zeros through cancellation of their complex phases. For a positive classical mixture on the real-source axis,

\[
W''=\langle W_F''\rangle+\operatorname{Var}(W_F'),
\]

so the background-induced fluctuation term needs a separate bound. The full Yukawa theory is more involved than such a mixture. Equation (13) is therefore a calibration of the needed mechanism, not a proof of (10)'s premise for full SYM.

## Imaginary-source slice

A related exact bound survives all interactions. At finite volume, a real time-dependent imaginary source produces unitary kicks \(U_j=e^{ia_j\Delta\tau Q_f}\) in a Trotter product. Schatten Hölder gives

\[
\left|\operatorname{Tr}\prod_{j=1}^m
e^{-\beta H/m}U_j\right|
\leq\prod_{j=1}^m\|e^{-\beta H/m}U_j\|_m
=Z_N(0).
\tag{14}
\]

The inequality passes to a well-defined Trotter limit. It can include unbounded self-adjoint bosonic charges through their unitary exponentials. This establishes boundedness on the imaginary-source slice, but neither a real-source exponential-moment bound nor a zero-free complex neighborhood. In particular, it cannot supply the Hessian bound by itself.

## Remaining full-theory step

The actual thermal-current target requires the sum of scalar and fermion currents, including their mixed correlator, and the continuum limit with separated-point control. The results above isolate three places where further physics is necessary:

* A uniform zero-free source neighborhood for the interacting fermionic perturbation, or a direct connected-fluctuation estimate replacing it.
* A comparison that controls the scalar current after the Yukawa and fermionic degrees of freedom are included, preserving the required color counting.
* Renormalized bounds at separated supports, with quantitative localization-scale dependence, so that finite-cutoff contact estimates become bounds on the positive KK measure.

No inference from supersymmetric positivity or from the Gaussian determinant closes these steps. The regulated inequalities are substantive partial controls on the actual interaction structure, but the common finite-coupling bounce neighborhood remains undetermined.
