# Folded Hessian with fixed branch population and endpoint

Date: 2026-10-25. The full Fourier density section admits two exact linear constraints preserving both half-branch masses and linear endpoint vanishing. Its complex Hessian is nondegenerate in both reflection sectors, with a lower singular-value bound proportional to the reciprocal cutoff. Fixing branch population alone creates one null direction; the endpoint condition removes precisely that direction.

The constrained Gaussian ratio differs from the unconstrained folded ratio by one explicit scalar tending to one. This result concerns the continuum density action and its finite-dimensional Gaussian planes. It does not identify those planes with a physical eigenvalue cycle, locate a finite-rank critical configuration, or establish an index asymptotic. The new deduction awaits separate independent review.

## Constraint

Keep every physical source mode and the regulator interval \(0\le\delta\le\beta/4\) of [the complete folded action](finite-beta-complex-folded-action-27.md). Write

\[
\ell_m=C_m-\frac1m=-\frac{a_m}{m},\qquad
a_m=1-mC_m,\qquad
E_m=V_m-\frac1m-\frac{i}{2\pi m^2}.
\tag{1}
\]

The uniform bounds already proved there and in [the complete-source calculation](finite-beta-balanced-fold-linear-step.md) give

\[
b:=\sum_{m\ge1}|mC_m|<\frac{0.005063}{2},\qquad
|mV_m|\le\frac{33}{10}400^{-m}.
\tag{2}
\]

For a Fourier cutoff \(M\ge1\), set

\[
\begin{aligned}
\rho(x)&=1+\sum_{m=1}^M
\bigl(A_m\cos2\pi mx+B_m\sin2\pi mx\bigr),\\
\nu(x)&=\sum_{m=1}^M
\bigl(C_m^{\rm amp}\cos2\pi mx+D_m\sin2\pi mx\bigr).
\end{aligned}
\tag{3}
\]

The superscript distinguishes the lift amplitude from the physical source coefficient in (1). The two branch densities are

\[
\mu(x)=(1-x)\rho(x)+\nu(x),\qquad
\mu(x-1)=x\rho(x)-\nu(x),\qquad 0<x<1.
\tag{4}
\]

Their total mass is one and their physical first moment is zero, because \(\rho-1\) and \(\nu\) have zero mean. Define the real vectors

\[
w=(1,1/2,\ldots,1/M)^{\mathsf T},\qquad
e=(1,\ldots,1)^{\mathsf T}.
\tag{5}
\]

Direct integration gives

\[
\int_0^1\mu(x)\,dx
=\frac12+\frac1{2\pi}w^{\mathsf T}B,
\qquad
\int_0^1\mu(x-1)\,dx
=\frac12-\frac1{2\pi}w^{\mathsf T}B.
\tag{6}
\]

Also \(\mu(1)=\nu(1)=e^{\mathsf T}C^{\rm amp}\) and
\(\mu(-1)=-\nu(0)=-e^{\mathsf T}C^{\rm amp}\). Consequently the required constraints are exactly

\[
\boxed{\qquad
w^{\mathsf T}B=0,\qquad e^{\mathsf T}C^{\rm amp}=0.
\qquad}
\tag{7}
\]

The second condition makes \(\nu(x)/x\) and \(\nu(x)/(1-x)\) analytic at the relevant endpoints. Thus, for each fixed cutoff and sufficiently small real amplitudes satisfying (7), both densities in (4) are positive and vanish linearly at the outer endpoints, with fixed masses \(1/2\). They also agree at the internal point: the two one-sided values of \(\mu(0)\) equal \(\rho(0)\). No reflection symmetry is imposed on the density.

The section has complex dimension \(4M-2\). The reflected sector consists of the unrestricted \(A,D\), already realized in [the quantile collective Hessian](finite-beta-quantile-collective-hessian-27.md). The other sector consists of \(B\in w^\perp\) and \(C^{\rm amp}\in e^\perp\); all orthogonality conditions here are complex-linear extensions of the displayed real hyperplanes.

## Compressed mixed block

Choose real matrices \(U,V\) with orthonormal columns spanning \(w^\perp,e^\perp\), respectively, and write

\[
B=U\xi,\qquad C^{\rm amp}=V\zeta,
\qquad
L=\operatorname{diag}(\ell_1,\ldots,\ell_M),
\qquad
K=U^{\mathsf T}LV.
\tag{8}
\]

For \(M=1\), the matrices \(U,V,K\) are empty and \(\det K=1\). By the exact folded quadratic identity, the nonreflected sector has action

\[
q_-=\frac14\xi^{\mathsf T}E_U\xi
-\frac i2\xi^{\mathsf T}K\zeta,
\qquad
E_U=U^{\mathsf T}\operatorname{diag}(E_m)U.
\tag{9}
\]

Set

\[
\tau_M=\sum_{m=1}^M a_m^{-1},\qquad
d=\frac b{1-b}<0.002538.
\tag{10}
\]

Since \(|a_m^{-1}-1|\le |mC_m|/(1-b)\),

\[
\boxed{\qquad |\tau_M-M|\le d,\qquad |\tau_M|\ge M-d>0.\qquad}
\tag{11}
\]

This scalar supplies both invertibility and the exact determinant. Orient \(U,V\) so that the real orthogonal completions
\([U,w/\|w\|_2]\) and \([V,e/\sqrt M]\) have determinant one. The last cofactor of the matrix obtained by applying these two completions to \(L\) gives

\[
\begin{aligned}
\det K
&=\det L\,
\frac{e^{\mathsf T}L^{-1}w}{\sqrt M\,\|w\|_2}\\
&=(-1)^{M+1}
\frac{\tau_M}{M!\sqrt M\,\|w\|_2}
\prod_{m=1}^M a_m.
\end{aligned}
\tag{12}
\]

Indeed \(e^{\mathsf T}L^{-1}w=-\tau_M\), and
\(\det L=(-1)^M\prod_m a_m/M!\). In the bare case \(a_m=1\), this becomes

\[
\det K_{\rm bare}
=(-1)^{M+1}\frac{\sqrt M}{M!\|w\|_2},
\qquad
\boxed{\quad
\frac{\det K}{\det K_{\rm bare}}
=\frac{\tau_M}{M}\prod_{m=1}^M a_m.
\quad}
\tag{13}
\]

If only the first constraint in (7) were imposed, the vector
\(B=0\), \(C^{\rm amp}=L^{-1}w\) would lie in the kernel of the restricted complex Hessian. Its endpoint value is
\(e^{\mathsf T}L^{-1}w=-\tau_M\ne0\). Thus the endpoint condition removes that null direction. The bare zero lift-lift block does not produce a residual kernel after both geometric constraints are retained.

## Uniform inverse

The compression has an explicit inverse. For \(y\in w^\perp\), the solution \(c\in e^\perp\) of
\(P_{w^\perp}Lc=y\) is

\[
\boxed{\quad
c=L^{-1}y+
\frac{e^{\mathsf T}L^{-1}y}{\tau_M}L^{-1}w.
\quad}
\tag{14}
\]

The endpoint constraint follows from \(e^{\mathsf T}L^{-1}w=-\tau_M\), while projection removes the added multiple of \(w\). Equations (2), (11), and the elementary bounds

\[
\|L^{-1}\|\le\frac M{1-b},\quad
\|L^{-1}w\|_2\le\frac{\sqrt M}{1-b},\quad
\|e^{\mathsf T}L^{-1}\|_2\le\frac{M\sqrt M}{1-b}
\tag{15}
\]

give

\[
\|K^{-1}\|
\le\frac M{1-b}
+\frac{M^2}{(1-b)^2(M-d)}
<2.02M.
\tag{16}
\]

The quadratic block does not add another power of \(M\). Put
\(R=L^{-1}\operatorname{diag}(E_m)\). Its diagonal entries obey

\[
\|R\|
\le\frac{1+(33/10)/400+1/(2\pi)}{1-b}
<1.172.
\tag{17}
\]

For \(y\in w^\perp\), the solution of
\(P_{w^\perp}Lc=P_{w^\perp}\operatorname{diag}(E_m)y\)
is

\[
c=Ry+\frac{e^{\mathsf T}Ry}{\tau_M}L^{-1}w.
\tag{18}
\]

Therefore

\[
\boxed{\quad
\|K^{-1}E_U\|
\le1.172\left(1+\frac{M}{(1-b)(M-d)}\right)
<2.36.
\quad}
\tag{19}
\]

All norms in (15)–(19) are Euclidean operator norms, and the matrices \(U,V\) are isometries for those norms. Transpose and adjoint are not being identified in the bilinear action; transposition preserves the singular values used in the estimates.

The complex symmetric Hessian of (9) is

\[
H_-\;=\frac12
\begin{pmatrix}
E_U&-iK\\
-iK^{\mathsf T}&0
\end{pmatrix},
\qquad
\det H_-=4^{-(M-1)}(\det K)^2.
\tag{20}
\]

Solving its two block equations gives

\[
H_-^{-1}
=
\begin{pmatrix}
0&2iK^{-\mathsf T}\\
2iK^{-1}&2K^{-1}E_UK^{-\mathsf T}
\end{pmatrix}.
\tag{21}
\]

Equations (16), (19) imply
\(\|H_-^{-1}\|<2(2.02M)(1+2.36)<14M\).
The unrestricted reflected blocks are

\[
H_{+,m}=\frac12
\begin{pmatrix}E_m&i\ell_m\\i\ell_m&0\end{pmatrix},
\tag{22}
\]

whose inverse norms are below the same bound. The upper bounds in (2), together with orthogonal compression, give \(\|H_-\|<2\) and \(\|H_{+,m}\|<2\). Thus the full \((4M-2)\)-dimensional constrained Hessian \(H_M^{\rm fix}\) satisfies

\[
\boxed{\qquad
\frac1{14M}<\sigma_{\min}(H_M^{\rm fix})
\le\sigma_{\max}(H_M^{\rm fix})<2.
\qquad}
\tag{23}
\]

The lower bound is uniform in the original regulator interval. It concerns the full constrained density section, including both reflection sectors.

## Gaussian factor

The unit-determinant shear

\[
\zeta'=\zeta+\frac i2K^{-1}E_U\xi
\tag{24}
\]

reduces (9) exactly to
\(q_-=-i\xi^{\mathsf T}K\zeta'/2\).
Its norm and inverse norm are uniformly bounded by (19). A singular-value decomposition of \(K\), applied bilinearly with a conjugated left unitary matrix, reduces this mixed form to
\(-i\sum_j\sigma_j a_jb_j/2\).
The real plane

\[
a_j=\frac{u_j+iv_j}{\sqrt2},\qquad
b_j=-i\frac{u_j-iv_j}{\sqrt2},\qquad u_j,v_j\in\mathbb R,
\tag{25}
\]

has action \(-\sum_j\sigma_j(u_j^2+v_j^2)/4\). All unitary changes and (25) have Jacobian of modulus one. The resulting oriented Gaussian, with exponent \(N^2q_-\), is nonzero and has modulus

\[
|Z_{M,N,-}^{\rm fix}|
=\left(\frac{4\pi}{N^2}\right)^{M-1}|\det K|^{-1}.
\tag{26}
\]

Combining it with the reflected blocks gives, for the induced Euclidean volume form in the real orthonormal coordinates above,

\[
\boxed{\quad
|Z_{M,N}^{\rm fix}|
=\left(\frac{4\pi}{N^2}\right)^{2M-1}
\frac{(M!)^2\sqrt M\,\|w\|_2}{|\tau_M|}
\prod_{m=1}^M|a_m|^{-2}.
\quad}
\tag{27}
\]

Choose orientation by continuous source interpolation
\((C_m,V_m)\mapsto t(C_m,V_m)\), \(0\le t\le1\).
The bounds above prevent a determinant zero throughout that interpolation. The holomorphic Gaussian ratio is consequently

\[
\boxed{\quad
\frac{Z_{M,N}^{\rm fix}}{Z_{M,N}^{\rm fix,bare}}
=\frac M{\tau_M}\prod_{m=1}^M(1-mC_m)^{-2}.
\quad}
\tag{28}
\]

The \(V_m\) dependence cancels exactly through the unit-determinant shear. The ratio retains every source coefficient entering this Fourier section. In particular, when \(M=1\), the nonreflected sector is empty and (28) reduces to \(a_1^{-1}\), as the single reflected block requires.

The logarithm continued from the bare value satisfies

\[
\left|\log\frac{Z_{M,N}^{\rm fix}}{Z_{M,N}^{\rm fix,bare}}\right|
\le2d+\frac d{M-d}<0.00763.
\tag{29}
\]

Furthermore \(M/\tau_M=1+O(M^{-1})\), uniformly in the regulator. Hence (28) tends to the same nonzero complete-source factor

\[
\mathfrak G_\delta=\prod_{m\ge1}(1-mC_m)^{-2}
\tag{30}
\]

as the unconstrained folded Gaussian, with a uniform \(O(M^{-1})\) relative correction. Formula (27) also has logarithmic magnitude \(O(N\log N)\) when \(M=O(N)\). This last estimate is solely for the displayed Gaussian and its stated volume form.

## Physical scope

The endpoint constraint is needed to keep a regular triangular-type density on a fixed support. The branch-population constraint is needed for quantile transport preserving each half-branch mass. Together they preserve complex nondegeneracy, give a polynomial inverse bound, and change the complete modular Gaussian factor only by the scalar \(M/\tau_M\).

These statements supply the continuum block for [the growing collective quantile chart](finite-beta-growing-collective-quantile-chart-41.md). That construction separately proves exact discrete trace centering, immersion, pair-divisor clearance, and convergence of the full nonlinear pullback Hessian for a section of dimension \(4\lfloor N^{1/32}\rfloor-2\). The microscopic Hessian on all particle directions, a critical configuration, its contributing integration cycle, and the complementary signed integral remain separate obligations.
