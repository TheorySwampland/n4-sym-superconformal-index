# The nonchiral matter Schur block

The mixed left-right seagull cancels the distributional mixed scalar contraction exactly on the closed capped genus-zero surface. The possible remainder is the projector onto holomorphic one-forms, not the scalar constant-mode projector. It therefore vanishes on the sphere for every smooth cap metric.

After the scalar field has been integrated out with this contact term retained, the joint spin Schur operator is exactly block diagonal in the two chiralities. The capped chiral high-mode determinant bound and the unnormalized low-mode Pfaffian bound consequently extend to the complete nonchiral quadratic matter action, in the same stated finite-trace prescription. Arbitrary linear scalar sources change the classical linear fermion source but do not change the connected covariance or the cancellation.

The result concerns the internal matter Gaussian. It retains its vacuum scalar factors and does not by itself bound the external oscillator-state map or identify distinct cap and cusp prescriptions.

## Component convention

Use

\[
d^2z=i\,dz\wedge d\bar z=2\,dx\,dy,\qquad
\kappa=\frac1{4\pi}.
\tag{1}
\]

Write the two independent gravitino components as \(\chi_L,\chi_R\), and define the **even** currents

\[
j_L=\chi_L\psi_+,\qquad j_R=\chi_R\psi_-.
\tag{2}
\]

All odd quantities anticommute, including left and right odd variables. In particular,

\[
j_Lj_R=-\chi_L\chi_R\psi_+\psi_-.
\tag{3}
\]

In this ordering the exact component action for one target coordinate is

\[
\begin{split}
I_{\rm m}
={}&I_\psi^0+
\kappa\int d^2z\left[
\partial X\,\bar\partial X
+j_L\partial X+j_R\bar\partial X
+\frac12j_Lj_R\right],\\
I_\psi^0
={}&-\kappa\int d^2z\left(
\psi_+\bar\partial\psi_+
+\psi_-\partial\psi_-\right).
\end{split}
\tag{4}
\]

This is [D'Hoker–Phong, equation (2.8)](https://arxiv.org/html/hep-th/0110283), using \(S_{\rm m}=-\psi_+\partial X/2\) and its right component. Equation (3) explains the sign of the seagull in (4). The calculation below uses this component ordering throughout; no sign is imported from a shorthand barred-gravitino expression with a different ordering.

Ten target coordinates give ten copies of the same quadratic computation. Their fixed multiplicity changes only the constants in the estimates.

## Scalar zero mode and mixed covariance

Let \(X\) be a closed smooth capped Riemann surface. Denote its nonnegative scalar Laplacian by

\[
\Delta_0=d^\dagger d,\qquad
P_0u=\frac1{\operatorname{Area}(X)}\int_Xu\,dV,\qquad
G_0=\Delta_0^{-1}(1-P_0).
\tag{5}
\]

The scalar kinetic term in (4) is \(\kappa\|dX\|^2/2\), so the constant-free covariance is \(\kappa^{-1}G_0\). Its normalization \((\det{}'\kappa\Delta_0)^{-1/2}\) and its scalar zero-mode integral are retained separately.

On \((1,0)\)-forms, the exact Hodge identity is

\[
\boxed{
\partial G_0\partial^\dagger
=\frac12(I-\Pi_{\rm hol}),}
\tag{6}
\]

where \(\Pi_{\rm hol}\) is the orthogonal projector onto \(H^0(X,K)\). To prove it, use \(\Delta_0=2\partial^\dagger\partial\) on scalars. The operator on the left acts as \(1/2\) on the range of \(\partial\), while \(\ker\partial^\dagger=H^0(X,K)\) is its orthogonal complement. The removed scalar constant lies in \(\ker\partial\); it creates no extra projector on the right side of (6).

Thus, with kernels interpreted against the measure in (1),

\[
\boxed{
C_{LR}(z,w)
:=\langle\partial X(z)\bar\partial X(w)\rangle_0
=\frac1{2\kappa}
\bigl[\delta(z,w)-\Pi_{\rm hol}(z,w)\bigr].}
\tag{7}
\]

For normalized holomorphic one-forms \(\omega_I\), \(Y=\operatorname{Im}\Omega\), the convention is

\[
\int d^2z\,\omega_I(z)\overline{\omega_J(z)}
=2Y_{IJ},
\qquad
\Pi_{\rm hol}(z,w)
=\frac12\omega_I(z)(Y^{-1})_{IJ}
\overline{\omega_J(w)}.
\tag{8}
\]

At \(\kappa=1/(4\pi)\), equation (7) is

\[
C_{LR}(z,w)
=2\pi\delta(z,w)
-\pi\omega_I(z)(Y^{-1})_{IJ}
\overline{\omega_J(w)}.
\tag{9}
\]

This is the mixed derivative Green identity displayed in [D'Hoker–Schlotterer, Appendix A.7, equations (A.38)–(A.43)](https://arxiv.org/pdf/2108.01104). Changes of scalar Green normalization by a function of \(z\) plus a function of \(w\) disappear under the mixed derivative. The identity therefore applies to the constant-free Green function of the chosen cap metric, even though other scalar Green conventions are useful in chiral splitting.

There is a relevant genus distinction. On a flat torus the harmonic one-form projector contains a constant coefficient, so a \(1/\operatorname{Area}\) term appears in (7). That term is a harmonic-one-form contribution. On a capped sphere \(H^0(X,K)=0\), and no such remainder exists.

## Exact Gaussian elimination

Define symmetric same-chirality kernels by

\[
E_L=2\kappa\,\langle\partial X\,\partial X\rangle_0,
\qquad
E_R=2\kappa\,\langle\bar\partial X\,\bar\partial X\rangle_0.
\tag{10}
\]

The currents (2) are even and commute, so ordinary Gaussian completion applies to their scalar source. After division only by the scalar fluctuation integral, the part involving \(j_L,j_R\), including the seagull, is exactly

\[
\begin{split}
&\exp\left[
-\frac\kappa2\langle j_L,j_R\rangle
+\frac\kappa4\left(
\langle j_L,E_Lj_L\rangle
+2\langle j_L,(I-\Pi_{\rm hol})j_R\rangle
+\langle j_R,E_Rj_R\rangle
\right)\right]\\
&\qquad=
\exp\left[
\frac\kappa4\langle j_L,E_Lj_L\rangle
+\frac\kappa4\langle j_R,E_Rj_R\rangle
-\frac\kappa2\langle j_L,\Pi_{\rm hol}j_R\rangle
\right].
\end{split}
\tag{11}
\]

All pairings are bilinear kernel pairings with the indicated tensor types. Equation (11) keeps the delta distribution in (7); omitting it would prevent the cancellation.

Equivalently, the effective mixed action is

\[
\boxed{
I_{{\rm eff},LR}
=\frac\kappa2\langle j_L,\Pi_{\rm hol}j_R\rangle
=\frac\kappa4
\left(\int j_L\omega_I\right)
(Y^{-1})_{IJ}
\left(\int\overline{\omega_J}j_R\right).}
\tag{12}
\]

The right side has harmonic rank \(g\) per target coordinate. In the target genus-zero construction it is identically zero, not merely lower order or small.

For an explicit joint spin matrix, put \(\Psi=(\psi_+,\psi_-)\) and write \(I_{\rm eff}=\Psi^T(F_0+C)\Psi/2\), where

\[
F_0=-2\kappa
\begin{pmatrix}\bar\partial&0\\0&\partial\end{pmatrix},
\tag{13}
\]

\[
\boxed{
C=\frac\kappa2
\begin{pmatrix}
M_{\chi_L}E_LM_{\chi_L}
&
-M_{\chi_L}\Pi_{\rm hol}M_{\chi_R}\\
-M_{\chi_R}\Pi_{\rm hol}^{T}M_{\chi_L}
&
M_{\chi_R}E_RM_{\chi_R}
\end{pmatrix}.}
\tag{14}
\]

The transpose includes the worldsheet pairing. The Grassmann coefficients make this matrix skew: for example, transposing the off-diagonal kernel reverses the order of \(\chi_L,\chi_R\). Equation (14) fixes the signs without relying on an informal complex conjugation of odd variables.

On the capped sphere,

\[
\boxed{
C=C_L\oplus C_R,\qquad
C_L=\frac\kappa2M_{\chi_L}E_LM_{\chi_L},
\quad
C_R=\frac\kappa2M_{\chi_R}E_RM_{\chi_R}.}
\tag{15}
\]

Both diagonal terms retain the exact commutator improvement

\[
M_{\chi_\pm}E_\pm M_{\chi_\pm}
=M_{\chi_\pm}[E_\pm,M_{\chi_\pm}],
\tag{16}
\]

interpreted covariantly as in the chiral theorem. No order-zero mixed symbol remains.

## Arbitrary scalar source

The cancellation is unchanged by an external linear scalar source. Include \(e^{\langle J,X\rangle}\), with its scalar constant-mode integral kept separate. For the fluctuation calculation assume \(\langle J,1\rangle=0\), and define

\[
h=\kappa^{-1}G_0J.
\tag{17}
\]

The exact scalar factor and mean-field contribution are

\[
\exp\left[\frac1{2\kappa}\langle J,G_0J\rangle\right],
\qquad
\exp\left[-\kappa\int d^2z
\left(j_L\partial h+j_R\bar\partial h\right)\right].
\tag{18}
\]

They multiply (11). The connected covariance remains (7), so there is no source-dependent mixed quadratic spin term. A nonneutral \(J\) must instead be treated by the original scalar zero-mode integral; it must not be passed through an inverse of \(P_0\).

Equation (18) applies to smooth sources and, by the specified external regularization, to linear annular sources whose Green pairings exist. It also describes a prescribed classical field harmonic on the support of the gravitini, with sources outside that support. Such a field need not be globally harmonic on the closed cap surface.

After moving the fermion to the left, (18) supplies the linear odd spin sources proportional to

\[
\mathcal J_L=\kappa\,\chi_L\partial h,\qquad
\mathcal J_R=\kappa\,\chi_R\bar\partial h.
\tag{19}
\]

For the collectively bounded profiles and one fixed odd scaling,

\[
\|\mathcal J_L\|_{L^2\otimes\Lambda}
+\|\mathcal J_R\|_{L^2\otimes\Lambda}
\le C_L\epsilon\,\|dh\|_{L^2}.
\tag{20}
\]

This uses the derivative field rather than a scalar Poincaré estimate. Its dependence on the external oscillator source and its free normal-ordering quadratic is part of the external map estimate, not a new scalar-gap assumption. Equations (17)–(20) remain exact algebraic input when that source map is constructed.

## Finite prescription and coefficient bound

There is a cutoff ordering in which the contact calculation is literal. Impose a finite spin-mode cutoff first. The currents \(j_L,j_R\) are then smooth finite Grassmann polynomials. Integrate the complete constant-free scalar Gaussian, differentiating its Green function distributionally. Combine the mixed contribution with the seagull as in (11) before removing the spin cutoff.

At genus zero, cancellation is exact at every such cutoff. Only the two diagonal relative Schur operators remain for the subsequent high-mode finite trace. If instead all scalar and spin fields are cut independently, the local seagull and scalar delta kernel must be regulated compatibly; a finite contact comparison cannot be omitted.

Let \(B_{L,H},B_{R,H}\) be the high relative spin operators of the two chiralities, with the same fixed spin threshold and the fixed heat finite trace used in [the diffuse chiral Gaussian theorem](string-diffuse-gaussian.md). The joint operator and regulator are direct sums:

\[
B_H=B_{L,H}\oplus B_{R,H},\qquad
\mathcal L=\mathcal L_L\oplus\mathcal L_R.
\tag{21}
\]

Hence both the higher trace terms and the retained linear finite trace split exactly:

\[
\begin{split}
\operatorname{Tr}_{\rm ws}B_H^m
&=\operatorname{Tr}_{\rm ws}B_{L,H}^m
+\operatorname{Tr}_{\rm ws}B_{R,H}^m,\\
\tau_{\mathcal L}(B_H)
&=\tau_{\mathcal L_L}(B_{L,H})
+\tau_{\mathcal L_R}(B_{R,H}).
\end{split}
\tag{22}
\]

Thus the complete row/column square estimates, the order-minus-three trace remainder, and the finite local terms are exactly the two already bounded chiral ones. There is no new multiplicative-anomaly assertion: a direct sum is being evaluated in its direct-sum prescription.

The relative high determinant coefficient family consequently obeys

\[
\sum_{I,J}
\left|
[\eta_I\bar\eta_J]\,
Z_{H,{\rm rel}}(\eta,\bar\eta)
\right|
\le A_L^n.
\tag{23}
\]

The [unnormalized spin Pfaffian theorem](string-spin-minor-bound.md) handles the finite low blocks and their low/high Schur terms without dividing by a small vacuum Pfaffian. Their block-diagonal factorization follows from (15). Combining the two results gives the same exponential bound for the finite odd coefficient factor of the complete internal nonchiral matter Gaussian, with the exact scalar and spin body factors retained as in those notes. Ten target coordinates and the two independent odd families only change the fixed exponential constant.

The finite same-chirality trace in (22) is not discarded, and total central charge is not invoked to bound it. The only new cancellation proved here is the exact mixed contact–seagull identity (11). The external classical source (18) remains available for the external Gaussian estimate, whose norm is not asserted by (23).

## Scope

The result applies to the actual quadratic nonchiral matter action on the closed capped genus-zero surface, for smooth overlapping gravitino profiles supported in the controlled core. It removes the mixed matter contact term as an independent analytic gap in that formulation.

The scalar covariance identity itself is insensitive to NS or Ramond spin monodromy. Identifying the full fermionic functional with the ordinary capped spin Gaussian, however, has so far been justified in the stated all-NS cap normalization. Ramond spin-field insertions and their zero-mode polarizations require their own identification; the scalar cancellation does not erase them.

The [ghost Gaussian](string-diffuse-ghost-boundary.md), [annular source map](string-external-source-map.md), [external matter norm](string-external-gaussian-bound.md), and [finite-prescription comparison](string-finite-prescription.md) are separate calculations now recorded in this batch. None is replaced by the contact cancellation. The physical sewing/rigging cycle remains open, and no conclusion about the planar thermal continuation follows from this matter calculation alone.
