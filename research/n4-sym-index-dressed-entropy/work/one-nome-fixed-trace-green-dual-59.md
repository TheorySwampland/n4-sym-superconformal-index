# Fixed-trace Green kernel and a finite signed upper certificate

Date: 2026-10-27. Batch 59, baseline `d809b33`. The exploration entry was read in full. This note treats the complete physical pair factor on the first-mode cycle from the [adaptive signed-cycle construction](one-nome-adaptive-signed-cycle-58.md). It proves exact conditional negative definiteness of the vector sector, gives a finite test for concavity of the complete constrained energy, and supplies a finite-dimensional upper certificate that remains valid when that test fails. No numerical phase bound is claimed here.

## Fixed-trace curve

After rotating the original first moment to be real, fix

\[
\gamma(t)=t+iy(t),\qquad y(t)=-ar\sin t,\qquad
0\le r\le1,\quad b=|a|r<\frac12,
\]
\[
\mathcal P_r=\left\{\rho\in\mathcal P(\mathbb T):
\int\cos t\,d\rho=r,\quad\int\sin t\,d\rho=0\right\}.
\tag{1}
\]

In the first-mode descent, \(a=2\epsilon\operatorname{Im}f_1\). The rotation and \(r\) are those of the original real eigenangles. The identity \(\int y\,d\rho=0\) therefore holds exactly, including for empirical measures. The complete unordered-pair factor is

\[
W(z)=-z^{-1}\theta(z;p)\theta(z;q)
\prod_{j=1}^3\Gamma_e(x_jz;p,q)\Gamma_e(x_j/z;p,q).
\tag{2}
\]

For the strict modulus of the current task, \(|p|=e^{-1/17}\), \(|q|=e^{-50/17}\), and \(|x_j|=e^{-1}\). Every pair on (1) stays inside the pole-free annulus \(e^{-1}<|z|<e\). Vector zeros are retained throughout the argument.

Set

\[
h_m=\frac{\sum_jx_j^m-\sum_{j<k}(x_jx_k)^m}
{(1-p^m)(1-q^m)},\qquad
A_m(\rho)=\int e^{im\gamma(t)}d\rho(t),\quad
B_m(\rho)=\int e^{-im\gamma(t)}d\rho(t).
\tag{3}
\]

The chiral energy is exactly \(\operatorname{Re}\sum_{m\ge1}h_mA_mB_m/m\). The elementary bounds \(|p|<19/20\), \(|q|<1/16\), and \(|x_j|=e^{-1}\) imply

\[
|h_m|\le128e^{-m},\qquad
\left|\sum_{m>M}\frac{h_m}{m}A_mB_m\right|
\le T_M(b):=\frac{128z^{M+1}}{(M+1)(1-z)},\qquad
z=e^{-1+2b}<1.
\tag{4}
\]

This expansion concerns only the chiral factor; it does not expand the slow vector logarithm outside its annulus of convergence.

## Exact vector Green representation

For \(s\in\{p,q\}\), write \(s=e^{-\ell_s+i\alpha_s}\), with \(\ell_s>0\), and use the flat torus with periods \(2\pi\) and \(\alpha_s+i\ell_s\). Its zero-mean Green function in the normalization used here is

\[
G_s(x+iy)=\sum_{(m,n)\in\mathbb Z^2\setminus\{0\}}
c^s_{mn}e^{i[mx+k^s_{mn}y]},\qquad
k^s_{mn}=\frac{2\pi n-m\alpha_s}{\ell_s},
\]
\[
\lambda^s_{mn}=m^2+(k^s_{mn})^2,\qquad
c^s_{mn}=\frac1{\ell_s\lambda^s_{mn}}>0.
\tag{5}
\]

The series is interpreted by heat regularization or as a distribution. It satisfies \(-\Delta G_s=2\pi(\delta_0-1/(2\pi\ell_s))\). The theta representation of a torus Green function is standard; see [Lin and Wang, *Annals of Mathematics* 172 (2010), equation at the beginning of the introduction](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p03-p.pdf). In the multiplicative convention of (2), the exact constant is

\[
\log|\theta(e^{i(x+iy)};s)|+\frac y2
=-G_s(x+iy)+\frac{y^2}{2\ell_s}+\frac{\ell_s}{12}.
\tag{6}
\]

For completeness, both sides have the same Laplacian, singularity, and quasiperiodicity. In the strip \(0\le y\le\ell_s\), the average over \(x\) of the logarithm of the multiplicative theta product is zero by its convergent product and Jensen's formula. Averaging \(-y/2+y^2/(2\ell_s)\) over the strip gives \(-\ell_s/12\), proving the constant in (6). This also fixes every factor in (5).

For a real signed measure \(\nu\) of total mass zero and finite pulled-back Green energy,

\[
\frac12\iint\log|W_{\rm vec}(e^{i(\gamma(t)-\gamma(u))})|
d\nu(t)d\nu(u)
=-\frac12\sum_{s=p,q}\sum_{(m,n)\ne0}
c^s_{mn}\left|\int e^{i[m t+k^s_{mn}y(t)]}d\nu(t)\right|^2
-\kappa\left(\int y\,d\nu\right)^2\le0,
\]
\[
\kappa=\frac12\left(\frac1{\ell_p}+\frac1{\ell_q}\right),
\qquad W_{\rm vec}(z)=-z^{-1}\theta(z;p)\theta(z;q).
\tag{7}
\]

Thus the entire vector sector is conditionally negative definite on every fixed curve (1). It need not be treated as a perturbation of the undeformed circle. Additional coincidences modulo the \(p\)-torus create negative logarithmic singularities and do not reverse (7). The \(q\)-torus map is injective on this curve because \(2b<1<\ell_q\).

For \(\rho\in\mathcal P_r\), the complete energy has the exact form

\[
\mathscr E_r(\rho)=C_{\rm vec}+\kappa\int y^2d\rho
-\frac12\sum_{s=p,q}\sum_{(m,n)\ne0}
c^s_{mn}\left|\int e^{i[m t+k^s_{mn}y(t)]}d\rho(t)\right|^2
+\operatorname{Re}\sum_{m\ge1}\frac{h_m}{m}A_m(\rho)B_m(\rho),
\qquad C_{\rm vec}=\frac{\ell_p+\ell_q}{24}.
\tag{8}
\]

The positive term containing \(y^2\) is linear in the measure because its sine moment is fixed. At \(a=0\), the constant in (8) cancels the \(m=0\) Green modes, recovering the usual circle energy.

## Finite test for complete constrained concavity

Let \(\nu\) satisfy the three homogeneous constraints
\(\int d\nu=\int\cos t\,d\nu=\int\sin t\,d\nu=0\), and define

\[
\mathcal V(\nu)^2=
\frac12\sum_{s=p,q}\sum_{(m,n)\ne0}
c^s_{mn}\left|\int e^{i[m t+k^s_{mn}y(t)]}d\nu(t)\right|^2.
\tag{9}
\]

The vector part of the quadratic energy of \(\nu\) is exactly \(-\mathcal V(\nu)^2\). Choose one representative of each pair \((m,n),(-m,-n)\). The real features
\(\sqrt{c^s_{mn}}\cos(m t+k^s_{mn}y(t))\) and
\(\sqrt{c^s_{mn}}\sin(m t+k^s_{mn}y(t))\) are whitened: the sum of squares of any finite collection of their \(\nu\)-moments is at most \(\mathcal V(\nu)^2\). Denote a chosen finite column by \(g(t)\).

For \(m\le M\), collect the four real functions
\(\operatorname{Re}e^{im\gamma}\), \(\operatorname{Im}e^{im\gamma}\),
\(\operatorname{Re}e^{-im\gamma}\), and \(\operatorname{Im}e^{-im\gamma}\)
in a column \(\phi(t)\). The chiral head energy equals \(z_\phi^{\mathsf T}Hz_\phi\), where \(z_\phi=\int\phi d\nu\). If \(h_m=c_m+id_m\), its \(4\times4\) block is

\[
H_m=\frac1{2m}
\begin{pmatrix}
0&0&c_m&-d_m\\
0&0&-d_m&-c_m\\
c_m&-d_m&0&0\\
-d_m&-c_m&0&0
\end{pmatrix}.
\tag{10}
\]

Fit these functions on the real parameter circle by

\[
\phi(t)=B g(t)+L(1,\cos t,\sin t)^{\mathsf T}+R(t).
\tag{11}
\]

The matrices \(B,L\) may be obtained by any numerical fit; only the final residual and matrix bounds require certification. There is no restriction on their origin. The constraint term integrates to zero against \(\nu\).

An explicit residual estimate follows from Green/Dirichlet duality on the \(q\)-torus. Choose \(0<d<\ell_q/2-b\), and extend a scalar residual by
\(\widetilde R(t,y)=\max(1-|y-y(t)|/d,0)R(t)\). This extension is supported inside a fundamental strip. Its Dirichlet energy is exactly

\[
\int|\nabla\widetilde R|^2dA
=\int_0^{2\pi}\left[
\frac{2d}{3}|R'(t)|^2+
\frac2d(1+y'(t)^2)|R(t)|^2\right]dt.
\tag{12}
\]

The cross term vanishes after integration in the transverse variable. Fourier Cauchy--Schwarz and (5) give
\(|\int R\,d\nu|^2\le\mathcal V(\nu)^2\int|\nabla\widetilde R|^2dA/\pi\).
Consequently

\[
\left\|\int R\,d\nu\right\|_2\le\eta\mathcal V(\nu),\qquad
\eta^2=\sum_j\left[
\frac{4d}{3}\|R_j'\|_\infty^2+
\frac4d(1+b^2)\|R_j\|_\infty^2\right].
\tag{13}
\]

The same extension applied directly to \(e^{\pm im\gamma}\) controls the entire chiral tail relative to the vector norm:

\[
\left|\operatorname{Re}\sum_{m>M}\frac{h_m}{m}A_m(\nu)B_m(\nu)\right|
\le\mathfrak t_M\mathcal V(\nu)^2,
\]
\[
\mathfrak t_M=128(1+b^2)\left[
\frac{4d}{3}\frac{z^{M+1}[(M+1)-Mz]}{(1-z)^2}
+\frac4d\frac{z^{M+1}}{(M+1)(1-z)}\right],\qquad z=e^{-1+2b}.
\tag{14}
\]

All quantities in the following sufficient test are therefore finite and explicitly certifiable:

\[
\boxed{\quad
\beta:=\max\{0,\lambda_{\max}(B^{\mathsf T}HB)\}
+2\|HB\|\eta+\|H\|\eta^2+\mathfrak t_M<1.
\quad}
\tag{15}
\]

Indeed, (11)--(14) imply
\(\mathscr E_r(\nu)\le-(1-\beta)\mathcal V(\nu)^2\).
The complete energy is then strictly concave on \(\mathcal P_r\). A smooth positive trial density with the required first moment can be optimized by a convex quadratic program after fixing its representation. This conclusion requires (15); negative definiteness of the vector sector alone does not imply it.

The test remains valid if interval bounds are taken uniformly over an \(r\)-panel or a physical-phase panel. It retains all imaginary chiral coefficients through (10). At zero deformation, exact trigonometric fits plus increasingly many Green modes recover the known higher-mode gap on the constraint-null space. No assertion is made that a particular nonzero step already passes (15).

## Tangent dual after a concavity certificate

Suppose (15) holds. Choose any finite-energy \(\rho_*\in\mathcal P_r\), and put

\[
U_*(t)=\int\log|W(e^{i(\gamma(t)-\gamma(u))})|d\rho_*(u),
\qquad E_*=\frac12\int U_*d\rho_*.
\]
\[
\boxed{\quad
\sup_{\rho\in\mathcal P_r}\mathscr E_r(\rho)
\le-E_*+\lambda r+
\sup_{t\in\mathbb T}[U_*(t)-\lambda\cos t-\mu\sin t]
\quad}
\tag{16}
\]

for every pair of real multipliers \(\lambda,\mu\). This follows by expanding around \(\rho_*\) and dropping the nonpositive quadratic variation. It reduces the final upper certificate to a one-dimensional potential bound and a scalar energy bound. A smooth density or a cellwise constant density has finite self-energy; an atomic trial measure cannot be substituted into (16). Both collision logarithms and any off-diagonal vector zero must be included in the potential integration. Truncating the fast chiral tail in \(U_*\) costs at most \(2T_M(b)\), and truncating it in \(E_*\) costs at most \(T_M(b)\).

## Finite upper certificate without a concavity assumption

There is also a rigorous finite construction that does not require (15). For \(u>0\), let

\[
G_{s,u}(z)=\sum_{(m,n)\ne0}c^s_{mn}e^{-u\lambda^s_{mn}}
e^{i[m\operatorname{Re}z+k^s_{mn}\operatorname{Im}z]}.
\tag{17}
\]

The torus heat kernel is nonnegative. Integrating it from zero to \(u\) gives the pointwise inequality, including at every zero,

\[
G_s(z)-G_{s,u}(z)
=\frac1{\ell_s}\int_0^u(\Theta_{s,v}(z)-1)dv
\ge-\frac u{\ell_s}.
\tag{18}
\]

Choose finitely many frequency pairs, and retain the heat-weighted whitened real features \(g_u\). Dropping every omitted negative square in the measure energy gives

\[
\mathscr E_r(\rho)\le
C_{\rm vec}+\kappa u+T_M(b)
+\int\kappa y(t)^2d\rho(t)
-\left\|\int g_u(t)d\rho(t)\right\|_2^2
+z_\phi^{\mathsf T}Hz_\phi.
\tag{19}
\]

No tail in the two-dimensional Green lattice is added to the rate: the omitted terms have the favorable sign. Equation (19) also directly controls the actual off-diagonal finite-rank product. Applying (18) before summing pairs produces the correction
\(N[G_{p,u}(0)+G_{q,u}(0)]/2\), while the constant and chiral self-terms are of order \(N\). Thus (19), combined with the joint-cycle Jacobian bound, yields

\[
\log|\mathcal I_N|\le
N^2\sup_{0\le r\le1}\mathcal U_r+O(N),
\tag{20}
\]

whenever \(\mathcal U_r\) is a certified upper bound for the right side of (19), uniformly over the relevant \(r\)-panels. All parameters of the finite construction are fixed as \(N\to\infty\). The factor \(|\mathcal C|^{N-1}/N!\), the exact chiral self-term, and the Jacobian are retained in the explicit linear-rank correction; omitting their favorable pieces only weakens this upper bound.

For an elementary finite bound on the diagonal in (20), let \(c_s>0\) be the least eigenvalue of
\(\begin{psmallmatrix}1&0\\-\alpha_s/\ell_s&2\pi/\ell_s\end{psmallmatrix}^{\mathsf T}
\begin{psmallmatrix}1&0\\-\alpha_s/\ell_s&2\pi/\ell_s\end{psmallmatrix}\).
Counting integer points on square shells gives

\[
G_{s,u}(0)\le\frac8{\ell_sc_s}\sum_{k\ge1}\frac{e^{-uc_sk^2}}k
\le\frac8{\ell_sc_s(e^{uc_s}-1)}.
\tag{21}
\]

The bound is deliberately conservative but finite. In particular, the logarithmic diagonal is not replaced by an unexplained grid cutoff.

To obtain an implementable scalar dual from (19), collect the retained real features in \(F=(g_u,\phi)\), and write its quadratic matrix as \(A=\operatorname{diag}(-I,H)\). Choose any real positive semidefinite matrices \(Q,S\) satisfying \(A=Q-S\). For any trial vector \(w\), Jensen's inequality and completion of the negative square give

\[
z^{\mathsf T}Az\le\int F(t)^{\mathsf T}QF(t)d\rho(t)
-2w^{\mathsf T}S\int Fd\rho+w^{\mathsf T}Sw.
\tag{22}
\]

Consequently the fully finite dual

\[
\boxed{\begin{aligned}
\mathcal U_r={}&C_{\rm vec}+\kappa u+T_M(b)+w^{\mathsf T}Sw+\lambda r\\
&+\sup_{t\in\mathbb T}\bigl[
\kappa y(t)^2+F(t)^{\mathsf T}QF(t)-2w^{\mathsf T}SF(t)
-\lambda\cos t-\mu\sin t\bigr]
\end{aligned}}
\tag{23}
\]

is valid for arbitrary real \(w,\lambda,\mu\) and arbitrary certified \(Q,S\succeq0\) with \(A=Q-S\). The matrix conditions are finite PSD tests; the remaining supremum is a smooth one-variable interval calculation. Taking the spectral positive and negative parts of \(A\) always supplies a feasible, though possibly weak, choice.

The fixed constraints can materially improve (23). Replace \(F(t)\) by
\(\widetilde F(t)=F(t)-L(1,\cos t,\sin t)^{\mathsf T}\), with any chosen matrix \(L\), and set \(c=L(1,r,0)^{\mathsf T}\). Then the quadratic energy is exactly

\[
z^{\mathsf T}Az=c^{\mathsf T}Ac+
\int2c^{\mathsf T}A\widetilde F(t)d\rho(t)
+\widetilde z^{\mathsf T}A\widetilde z.
\tag{24}
\]

Apply (23) to \(\widetilde F\), adding the displayed constant and linear term. Fitting the potentially positive features by the three fixed constraint functions reduces the Jensen loss without making any unproved assertion of concavity.

Equations (15)--(16) and (19)--(24) are complementary routes. The first can prove that the constrained measure optimization is a convex quadratic problem. The second gives a finite upper certificate for the actual signed cycle even when complete concavity has not been established. Both retain the full vector factor, the complete chiral source with an explicit tail, the exact first-moment constraints, and the diagonal contribution required at finite rank. A numerical upper rate below the gravitational comparison value remains to be certified.

## Exact joint cycle for a shaped drive

The same construction allows a shaped real periodic drive \(H(r,t)\), including a finite odd Fourier sum. Assume \(H\) is smooth on \([0,1]\times\mathbb T\), vanishes for \(r\le r_0\) with a fixed \(r_0>0\), and satisfies

\[
\sup_{0\le r\le1}\operatorname{osc}_{t}H(r,t)\le\omega<1,
\qquad T=\|H_t\|_\infty<\infty,\qquad R=\|H_r\|_\infty<\infty.
\tag{25}
\]

For original real eigenangles define
\(u_1=N^{-1}\sum_j e^{i\theta_j}=re^{i\psi}\) and \(t_j=\theta_j-\psi\). On \(r>r_0\), put

\[
\widehat h_j=H(r,t_j),\qquad
h_j=\widehat h_j-\frac1N\sum_k\widehat h_k,\qquad
\zeta_j^{(s)}=\theta_j+is h_j,\quad 0\le s\le1.
\tag{26}
\]

On \(r\le r_0\), set \(h=0\). This defines a smooth global map: the phase of \(u_1\) is used only away from zero, and periodicity of \(H\) makes the definition independent of its branch. Smooth vanishing at the cutoff makes the two definitions agree to every required order. The shape need not be odd for this construction.

The sum of the imaginary displacements is exactly zero, so the determinant and the SU constraint are preserved. A common real translation of all angles leaves \(h\) unchanged; the center direction is unchanged. Every difference satisfies

\[
\operatorname{Im}(\zeta_j^{(s)}-\zeta_k^{(s)})
=s[H(r,t_j)-H(r,t_k)],\qquad
\left|\operatorname{Im}(\zeta_j^{(s)}-\zeta_k^{(s)})\right|\le\omega<1.
\tag{27}
\]

Thus the complete homotopy lies in the matter-pole-free domain of (2). Vector zeros are allowed. Its real part is the original angle configuration, hence each map is an embedding of the real torus and has real differential of rank \(N\). Applying Stokes to the full holomorphic top form proves equality of the original integral and its pullback under (26). This argument does not require the holomorphic determinant \(\det(I+isDh)\) to be nonzero: a zero of that determinant simply makes the pulled-back top form vanish there. It neither creates a pole nor destroys the real embedded graph.

## Rank-uniform shaped Jacobian

For \(r>r_0\), define real vectors

\[
v_j=H_t(r,t_j),\quad w_j=H_r(r,t_j),\quad
\alpha_j=-\frac{\sin t_j}{N},\quad
\beta_j=\frac{\cos t_j}{Nr},\quad
P=I-\frac{\mathbf1\mathbf1^{\mathsf T}}N.
\]
\[
Dh=P\left[\operatorname{diag}(v)+w\alpha^{\mathsf T}-v\beta^{\mathsf T}\right],
\qquad
\|Dh\|_2\le T+R+\frac T{r_0}=:D.
\tag{28}
\]

Here \(dr=\alpha^{\mathsf T}d\theta\) and \(d\psi=\beta^{\mathsf T}d\theta\). The bounds \(\|\alpha\|_2\le N^{-1/2}\), \(\|\beta\|_2\le N^{-1/2}/r_0\), \(\|v\|_2\le\sqrt N T\), and \(\|w\|_2\le\sqrt N R\) prove the estimate. It remains valid on the cutoff region, where \(Dh=0\). Both \(Dh\mathbf1=0\) and \(\mathbf1^{\mathsf T}Dh=0\) hold exactly.

A useful sharper determinant estimate retains the diagonal part:

\[
Dh=\operatorname{diag}(v)
-\frac1N\mathbf1v^{\mathsf T}
+(Pw)\alpha^{\mathsf T}-(Pv)\beta^{\mathsf T}.
\tag{29}
\]

The remainder has rank at most three and norm at most \(D\). Since the inverse of \(I+is\operatorname{diag}(v)\) has norm at most one, the determinant lemma gives

\[
\boxed{\quad
|\det(I+isDh)|
\le(1+s^2T^2)^{N/2}(1+sD)^3,
\qquad0\le s\le1.
\quad}
\tag{30}
\]

Indeed, a rank-three perturbation has at most three nonzero eigenvalues, each bounded in modulus by its operator norm. No symmetry of \(Dh\) is assumed. The same bound applies to the trace-zero restriction because the center eigenvalue of \(I+isDh\) is one. In particular, the full shaped drive costs only \(O(N)\) in the logarithm of the Jacobian, uniformly in rank.

For \(H(r,t)=\chi(r)\sum_{k=1}^K a_k(r)\sin kt\), simple sufficient derivative bounds are
\(T\le\sup_r\sum_k k|\chi a_k|\) and
\(R\le\sup_r\sum_k|\chi'a_k+\chi a_k'|\).
The actual oscillation in (25) can be certified directly and need not be replaced by the more conservative coefficient sum. Choosing \(\chi=0\) on \([0,r_0]\) and switching smoothly above \(r_0\) supplies the required global regularity.

## Nonperturbative shaped Green upper bound

For fixed \(r\), use the raw curve \(\gamma_r(t)=t+iH(r,t)\). Subtracting the empirical mean in (26) is a common imaginary translation, so it changes neither a pair factor nor the energy. Put
\(A_m=\int e^{im\gamma_r}d\rho\), \(B_m=\int e^{-im\gamma_r}d\rho\).
For every \(\rho\in\mathcal P_r\), the exact replacement for (8) is

\[
\mathscr E_{r,H}(\rho)=C_{\rm vec}+\kappa\operatorname{Var}_{\rho}(H)
-\frac12\sum_{s=p,q}\sum_{(m,n)\ne0}c^s_{mn}
\left|\int e^{i[m t+k^s_{mn}H(r,t)]}d\rho(t)\right|^2
+\operatorname{Re}\sum_{m\ge1}\frac{h_m}{m}A_mB_m.
\tag{31}
\]

The variance is \(\int H^2d\rho-(\int H d\rho)^2\). Its second term is another favorable square; no additional constraint on \(\int H d\rho\) is needed. For the chiral tail,

\[
|A_mB_m|\le e^{m\operatorname{osc}H(r,\cdot)},\qquad
T_M^{H}=\frac{128z_H^{M+1}}{(M+1)(1-z_H)},\quad
z_H=e^{-1+\operatorname{osc}H(r,\cdot)}<1.
\tag{32}
\]

Heat regularization and finite truncation therefore give the complete finite upper functional

\[
\mathscr E_{r,H}(\rho)\le
C_{\rm vec}+\kappa u+T_M^H
+\int\kappa H(r,t)^2d\rho(t)
-\left\|\int\bigl(g_{u,H}(t),\sqrt\kappa H(r,t)\bigr)d\rho(t)\right\|_2^2
+z_{\phi,H}^{\mathsf T}Hz_{\phi,H}.
\tag{33}
\]

Here \(g_{u,H}\) consists of any retained heat-weighted Green features on the raw curve, and \(z_{\phi,H}\) uses the chiral functions on that same curve. The matrix \(H\) in the last term is the chiral matrix (10), distinguished from the scalar drive by its matrix arguments. All omitted Green squares retain the favorable sign. Equation (23), with the appended negative feature \(\sqrt\kappa H\) and linear potential \(\kappa H^2\), applies immediately.

The entire construction is invariant under adding any function of \(r\) alone to the drive. For estimates on a fixed panel, one may center its range vertically and take \(b=\operatorname{osc}H/2<1/2\). The full concavity test (11)--(15) also extends: use the extra negative feature \(\sqrt\kappa H\), replace \(1+b^2\) in the extension estimates by \(1+\|H_t\|_\infty^2\), and use \(z_H\) in the exponential tail. The triangular extension only requires \(d<\ell_q/2-b\). Consequently the shaped drive has the same explicit CND test, including after it crosses vector zeros.

For clarity, the exact finite-rank accounting behind (33) can be written explicitly. Let \(\mathcal U\) bound its right side uniformly in \(r\), let
\(S_{\rm chi}=\sum_{m\ge1}h_m/m\), and use the same heat parameter for both vector factors. Equations (18), (30), and the exact chiral diagonal identity give

\[
\begin{aligned}
\log|\mathcal I_N|\le{}&N^2\mathcal U
+N\left[-C_{\rm vec}-\kappa u+
\frac{G_{p,u}(0)+G_{q,u}(0)}2-\operatorname{Re}S_{\rm chi}
+\frac12\log(1+T^2)\right]\\
&+(N-1)\log|\mathcal C|-\log N!+3\log(1+D).
\end{aligned}
\tag{34}
\]

The constants in (34) are independent of rank. Formula (21) bounds the only infinite heat diagonal, and (4) bounds the complete chiral self-sum tail. Thus a certificate for (33) gives an upper pressure for the actual whole integration cycle, without a small-step expansion, a zero-free vector assumption, a logarithmic-force Taylor remainder, or a condition on the holomorphic Jacobian determinant.
