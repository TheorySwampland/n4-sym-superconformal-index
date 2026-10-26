# Neutral Ward current at an exact critical period

Date: 2026-10-27. Batch 48. The global Newton correction in [the consecutive-grid critical-array theorem](finite-beta-consecutive-grid-critical-array-47.md) removes the order-\((\log N)/N\) Ward defect of the reference quantiles. At the exact array, the center-neutral Ward insertion is its trace divergence divided by \(2\pi N^2\), hence only \(O_M(N^{-1})\). The nonzero local Morse period also has an \(O_M(N^{-1})\) normalized insertion. It therefore does not satisfy the logarithmic core-concentration hypothesis used for the complementary-current bound in [batch 47](finite-beta-closed-cycle-seam-ward-47.md).

For a complete Gaussian saddle period, the linear force fluctuation cancels this divergence exactly, with the covariance on the trace fiber. The cancellation persists through every coefficient of the local saddle expansion. A truncated Morse disk has a different, explicit answer: its boundary retains the uncancelled fraction of the Ward current. These statements retain the full physical density and the original regulator.

## Exact critical insertion

Fix a sufficiently large stage \(M\), and let \(r_N^*\) be the actual nondegenerate trace-zero array of the consecutive-grid theorem. Put
\[
d=N-1,\qquad \delta_N=\frac{\beta}{N^2},\qquad
Z_i=p^{r_i},\qquad m_k=\frac1N\sum_i Z_i^k,\qquad m=m_{-1}.
\tag{1}
\]
The parameter \(p=e^{2\pi i\tau}\), the complete pair factor \(W_{\delta_N}\), and its physical Cartan normalization are those of the [exact affine pair identity](finite-beta-affine-pair-normal-form.md). On a nondivisor neighborhood choose one coherent action
\[
A_N(r)=\sum_{i<j}\log W_{\delta_N}(p^{r_i-r_j}).
\tag{2}
\]
No mode of its analytic source is omitted.

Let \(Q:\mathbb C^d\to\mathbf1^\perp\) be a real orthonormal trace embedding, with the orientation chosen as in the [local Morse construction](finite-beta-local-morse-period-43.md). In coordinates \(r=r_N^*+Qx\), the exact physical form is
\[
\omega_N=C_N e^{A_N(r_N^*+Qx)}\,d^dx,
\qquad
C_N=\frac{(\tau\kappa_{\delta_N})^d}{N!\sqrt N}.
\tag{3}
\]
The scalar factor, including its phase and the \(\sqrt N\) trace Jacobian, stays on both sides of every period identity below.

Use any of the physical neutral polynomial fields of batch 47:
\[
P(X)=\sum_{k=1}^{D}a_kX^k,
\qquad
U_i(r)=P(mZ_i)-\frac1N\sum_lP(mZ_l).
\tag{4}
\]
At fixed stage, the degree and coefficients may depend on \(M\) and \(\delta_N\), but are bounded uniformly in rank. This includes the seam-interpolating polynomial from that batch. The field is trace tangent, center neutral, and invariant under a common shift of all additive coordinates. Its divergence on the trace fiber is exactly
\[
b_N(r):=\operatorname{div}_{H_N}U
=2\pi i\tau\sum_{k=1}^{D}ka_k
\left[Nm^km_k-m^{k-1}m_{k-1}\right].
\tag{5}
\]
Define the physical Ward insertion by
\[
\Xi_{N,P}(r)=\frac{b_N(r)+U(r)\cdot\nabla A_N(r)}{2\pi N^2},
\qquad
\Xi_{N,P}\omega_N=\frac1{2\pi N^2}d(\iota_U\omega_N).
\tag{6}
\]
The contraction and gradient in (6) are on the trace fiber, or use any compatible ambient extension.

At the exact array, \(\nabla_{H_N}A_N(r_N^*)=0\). Consequently
\[
\boxed{
\Xi_{N,P}(r_N^*)
=\frac{i\tau}{N^2}\sum_{k=1}^{D}ka_k
\left[Nm_*^km_{k,*}-m_*^{k-1}m_{k-1,*}\right]
=O_M(N^{-1}).
}
\tag{7}
\]
This conclusion is exact before any integral or Gaussian approximation.

For the simplest neutral field, \(P(X)=X\),
\[
\Xi_{N,X}(r_N^*)
=\frac{i\tau}{N^2}(Nm_{-1,*}m_{1,*}-1).
\tag{8}
\]
Along the slow stage diagonal of the critical-array theorem, the triangular empirical limit gives
\[
m_{1,*},m_{-1,*}\longrightarrow
\left(\frac{\sin\pi\tau}{\pi\tau}\right)^2,
\qquad
\boxed{
N\Xi_{N,X}(r_N^*)\longrightarrow
i\tau\left(\frac{\sin\pi\tau}{\pi\tau}\right)^4\ne0.
}
\tag{9}
\]
Thus even an exact saddle can have a nonzero Ward insertion at its center. It is the force that vanishes there, not the divergence of an admissible test field.

For the selected seam polynomial \(P_N\) of batch 47, write its reference contact coefficient as \(c_N=\mathfrak c_{j_0,N}/(2\pi)\), separated from zero at fixed \(M\). The old reference estimate and (7) imply
\[
\boxed{
\Xi_{N,P_N}(r_N^*)-\Xi_{N,P_N}(r_N^0)
=-c_N\frac{\log N}{N}+o_M(\log N/N).
}
\tag{10}
\]
The global Newton correction therefore removes precisely the leading contact detected by that test. The fixed-window stability statement in batch 46 does not apply to this global correction.

## Gaussian cancellation on the trace fiber

Let
\[
\mathcal H_N=D_x^2A_N(r_N^*+Qx)\big|_{x=0},
\qquad
u(x)=Q^TU(r_N^*+Qx)=u_0+Bx+O(|x|^2).
\tag{11}
\]
The Hessian is a nonsingular complex symmetric \(d\times d\) matrix, and \(\operatorname{tr}B=b_N(r_N^*)\). Choose an oriented Takagi descent matrix \(T\) with
\[
T^T\mathcal H_NT=-I_d.
\]
The quadratic descending period, including its signed normalization, is
\[
I_N^{\rm G}=C_Ne^{A_N(r_N^*)}\det T\,(2\pi)^{d/2}.
\tag{12}
\]
The associated Gaussian covariance is bilinear, not Hermitian:
\[
\langle x_ax_b\rangle_{\rm G}=-(\mathcal H_N^{-1})_{ab}.
\tag{13}
\]
In particle coordinates it is \(-Q\mathcal H_N^{-1}Q^T\), which annihilates the center direction. An inverse of an unconstrained \(N\)-coordinate Hessian is neither needed nor available.

The constant-field force term is odd, and the linear-field term satisfies
\[
\left\langle u_0\cdot\mathcal H_Nx\right\rangle_{\rm G}=0,
\qquad
\left\langle (Bx)\cdot\mathcal H_Nx\right\rangle_{\rm G}
=-\operatorname{tr}B.
\tag{14}
\]
Therefore
\[
\boxed{
\left\langle
\operatorname{tr}B+(u_0+Bx)\cdot\mathcal H_Nx
\right\rangle_{\rm G}=0.
}
\tag{15}
\]
For (4), the cancelled quantity is the complete expression (5), including its \(-m^{k-1}m_{k-1}\) trace term. For \(P(X)=X\), the force fluctuation contributes exactly
\(-2\pi i\tau(Nm_{-1,*}m_{1,*}-1)\), cancelling the divergence in (8). No center average or cancellation between different saddles is involved.

## Exact current in Morse coordinate

The nonlinear action and the varying volume form can be retained simultaneously. On an actual local Morse chart write
\[
x=\chi(y),\qquad
\chi(0)=0,\qquad D\chi(0)=T,\qquad
A_N(r_N^*+Q\chi(y))=A_N(r_N^*)-\frac12y^Ty.
\tag{16}
\]
Set
\[
j(y)=\frac{\det D\chi(y)}{\det T},\qquad
v(y)=D\chi(y)^{-1}u(\chi(y)),\qquad
F(y)=j(y)v(y).
\tag{17}
\]
Thus \(j(0)=1\). The pulled-back density and current are
\[
\begin{aligned}
\omega_N&=C_Ne^{A_N(r_N^*)}\det T\,
e^{-y^Ty/2}j(y)\,d^dy,\\
\iota_U\omega_N&=C_Ne^{A_N(r_N^*)}\det T\,
e^{-y^Ty/2}\iota_{F(y)}d^dy.
\end{aligned}
\tag{18}
\]
The divergence transformation law gives
\[
\operatorname{div}_yF(y)=j(y)b_N(r_N^*+Q\chi(y)).
\tag{19}
\]
In particular, if \(F(y)=F_0+Ly+O(|y|^2)\), then
\(\operatorname{tr}L=b_N(r_N^*)\), even when \(u_0\ne0\) and the Morse chart is nonlinear. The derivative of the Jacobian and the derivative of the pulled-back vector field must be kept together to obtain this equality.

Equations (6), (18), and (19) yield the exact finite-radius identity
\[
\boxed{
\begin{aligned}
2\pi N^2\int_{\chi(B_\rho^{\mathbb R})}\Xi_{N,P}\omega_N
={}&C_Ne^{A_N(r_N^*)}\det T
\int_{|y|\le\rho}e^{-|y|^2/2}
\left[\operatorname{div}F-y\cdot F\right]d^dy\\
={}&C_Ne^{A_N(r_N^*)}\det T\,
e^{-\rho^2/2}\int_{|y|=\rho}F\cdot n\,d\sigma.
\end{aligned}
}
\tag{20}
\]
This evaluates the full local current, with the exact Jacobian, on its actual descending disk. There is no missing contribution from the neutral moment prefactor.

For its linear current jet \(F_0+Ly\), introduce
\[
Z_d(\rho)=\int_{|y|\le\rho}e^{-|y|^2/2}d^dy,
\qquad
q_d(\rho)=\frac1{dZ_d(\rho)}
\int_{|y|\le\rho}|y|^2e^{-|y|^2/2}d^dy.
\tag{21}
\]
Rotational symmetry and one radial integration by parts give the exact formulas
\[
\boxed{
\begin{aligned}
\frac1{Z_d(\rho)}\int_{|y|\le\rho}
e^{-|y|^2/2}\left[\operatorname{tr}L-y\cdot Ly\right]d^dy
&=b_N(r_N^*)[1-q_d(\rho)],\\
1-q_d(\rho)
&=\frac{|S^{d-1}|\rho^de^{-\rho^2/2}}{dZ_d(\rho)}.
\end{aligned}
}
\tag{22}
\]
The constant jet has zero flux. At fixed dimension,
\[
q_d(\rho)=\frac{\rho^2}{d+2}[1+O(\rho^2)]
\quad(\rho\to0),
\qquad q_d(\rho)\longrightarrow1\quad(\rho\to\infty).
\tag{23}
\]
The full Gaussian period cancels the complete divergence. A small disk retains almost all of it as boundary current. Formula (22) quantifies this distinction, including its dimension dependence.

## Cancellation through every local saddle coefficient

A quadratic truncation alone can hide terms when \(u_0\ne0\). To organize the actual local expansion, introduce a fixed-rank bookkeeping parameter \(\lambda\) and use \(e^{\lambda A_N}\) with Ward insertion
\[
W_\lambda=\operatorname{div}u+\lambda u\cdot\nabla A_N.
\tag{24}
\]
This is a local expansion parameter on the chosen logarithm, not a change of the physical regulator. The physical density corresponds to \(\lambda=1\).

Write \(A_{abc}=\partial_a\partial_b\partial_cA_N(r_N^*)\). Besides the cancellation in (14), the order-\(\lambda^0\) term from the constant field paired with the quadratic force is
\[
-\frac12u_0^aA_{abc}(\mathcal H_N^{-1})_{bc}.
\tag{25}
\]
The linear force paired with the cubic correction to the exponential contributes
\[
\frac{\lambda^2}{6}u_0^a(\mathcal H_N)_{ad}A_{bce}
\langle x_dx_bx_cx_e\rangle_{{\rm G},\lambda}
=+\frac12u_0^aA_{abc}(\mathcal H_N^{-1})_{bc},
\tag{26}
\]
where the covariance is \(-\lambda^{-1}\mathcal H_N^{-1}\). The two terms cancel. Dropping the cubic weight while retaining the quadratic force would give a spurious leading obstruction.

There is an exact proof for every order. In Morse coordinates, the numerator for (24) is
\[
C_Ne^{\lambda A_N(r_N^*)}\det T
\int_{|y|\le\rho}e^{-\lambda|y|^2/2}
[\operatorname{div}F-\lambda y\cdot F]d^dy.
\tag{27}
\]
It is exactly its boundary current. At fixed \(N\) and fixed admissible \(\rho>0\), the ratio to the local period is
\[
O_{N,\rho}(\lambda^{d/2}e^{-\lambda\rho^2/2})
\quad\text{as }\lambda\to+\infty.
\tag{28}
\]
Thus every algebraic coefficient of the normalized local Ward expansion vanishes. Equivalently, expand \(F\) into homogeneous polynomials, rescale \(y=\lambda^{-1/2}z\), and apply Gaussian integration by parts to each polynomial. This proves the cancellation without assuming a global continuation of the Morse chart to an entire Gaussian plane.

Equation (28) is a fixed-rank saddle statement. It is not a uniform large-\(N\) Gaussian approximation at \(\lambda=1\). In particular, a normalized ball with radius much smaller than \(\sqrt d\) does not capture a full \(d\)-dimensional Gaussian period.

## The actual small Morse period after Newton correction

The quantitative local construction can be applied with the consecutive-grid inverse. The needed estimates are the same finite-particle inputs used in [the complete Hessian calculation](finite-beta-complete-particle-hessian-43.md):
\[
\|\mathcal H_N^{-1}\|\le C_M/N,
\qquad
\|\mathcal H_N\|\le C_MN^2L_N^2,
\qquad
\|D^3A_N\|\le C_MN^3L_N^3,
\qquad L_N=1+\log N.
\tag{29}
\]
Their use here requires no old Bloch hypothesis. The actual inverse in the consecutive-grid theorem gives \(X_N(u)\le C_MY_N(J_Nu)\); boundedness of \(Ng_i\) and discrete Poincaré imply \(\|J_N^{-1}\|\le C_M\). The preserved logarithmic pair guard gives the absolute Hessian row sum \(C_MN^2L_N^2\) and the third-derivative bound by summing the second and third powers of reciprocal pair distances. Multiplying the force Jacobian by \(N\) gives the first bound in (29).

The quantitative Morse construction therefore provides a disk at a radius which may be chosen as
\[
\rho_N=c_MN^{-7/2}L_N^{-3},
\qquad
\|\chi(y)\|\le C_MN^{-1/2}\rho_N,
\qquad
j(y)=1+O_M(N^{-1}).
\tag{30}
\]
The nonzero signed period is
\[
I_N^{\rm loc}
=C_Ne^{A_N(r_N^*)}\det T\,Z_d(\rho_N)
[1+O_M(N^{-1})].
\tag{31}
\]
This keeps the complete physical normalization; it does not replace the finite disk by (12).

For the bounded polynomial class (4), direct differentiation gives
\[
\|U(r)\|_2\le C_M\sqrt N,
\qquad
|b_N(r)|\le C_MN,
\qquad
\|\nabla b_N(r)\|_2\le C_M\sqrt N
\tag{32}
\]
on the protected neighborhood. Using stationarity and (29), a point \(r=r_N^*+Q\chi(y)\) of the disk obeys
\[
|U(r)\cdot\nabla A_N(r)|
\le C_M\sqrt N\,(N^2L_N^2)\|\chi(y)\|
\le C_MN^2L_N^2\rho_N.
\]
The divergence variation is smaller. Hence
\[
\boxed{
\sup_{r\in\mathcal C_N^{\rm loc}}
|\Xi_{N,P}(r)-\Xi_{N,P}(r_N^*)|
\le C_ML_N^2\rho_N=o_M(N^{-1}).
}
\tag{33}
\]
After removal of the single fixed phase in (31), the density has relative error \(O_M(N^{-1})\) against a positive Gaussian weight. Its total variation divided by its signed period modulus is therefore bounded. Integrating (33) proves
\[
\boxed{
\frac{\int_{\mathcal C_N^{\rm loc}}\Xi_{N,P}\omega_N}
{I_N^{\rm loc}}
=\frac{b_N(r_N^*)}{2\pi N^2}
+O_M(L_N^2\rho_N)
=O_M(N^{-1}).
}
\tag{34}
\]
The same statement is the normalized boundary-current identity
\[
\frac{\int_{\partial\mathcal C_N^{\rm loc}}\iota_U\omega_N}
{I_N^{\rm loc}}
=b_N(r_N^*)+O_M(N^2L_N^2\rho_N).
\tag{35}
\]
For this disk, \(q_d(\rho_N)\) in (22) is of order \(\rho_N^2/N\). Its boundary is therefore expected to retain the divergence; it is not an error in Gaussian integration by parts.

## Consequence for the complementary-current bound

For the seam detector \(P_N\), equations (7), (31), and (34) establish that the actual nonzero critical period has insertion \(O_M(N^{-1})I_N^{\rm loc}\). It cannot satisfy
\[
\int_{\mathcal C_N^{\rm loc}}\Xi_{N,P_N}\omega_N
=c_N\frac{\log N}{N}I_N^{\rm loc}
+o_M\!\left(\frac{\log N}{N}|I_N^{\rm loc}|\right),
\qquad \inf_N|c_N|>0.
\tag{36}
\]
This disproves the required hypothesis for transferring the batch-47 logarithmic complementary-current bound to the corrected local period. The failure follows from the exact critical equation and a controlled local integral, not merely from the distinction between a local and a global cycle.

If an actual closed representative is decomposed into this disk and a complementary chain, the latter must instead carry the negative of (34), with every boundary and pole piece retained. For \(P(X)=X\), this can be a nonzero order-\(1/N\) current by (9). It is exactly the boundary current of the chosen small disk. Enlarging a quadratic descending disk changes its coefficient from one to \(1-q_d(\rho)\); its complete Gaussian period has zero coefficient. Thus it is not a fixed contact obstruction attached to the critical configuration.

More generally, any completed descending period for which the current \(\iota_U\omega_N\) has vanishing flux at all its ends satisfies its Ward identity individually. If an end meets a pole or fails that decay condition, its actual boundary current remains. The local expansion proves cancellation to every saddle order before any other saddle is invoked. The companion [critical lift-current calculation](finite-beta-critical-lift-current-48.md) retains the compulsory side period of an actual single-particle lift surgery. Neither the local Ward cancellation nor the small-disk boundary term determines an incidence coefficient or a scalar complementary index period.
