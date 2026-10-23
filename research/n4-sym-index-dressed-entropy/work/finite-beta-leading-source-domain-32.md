# Leading source domain and pressure variation

This note supplies an explicit parameter domain for the complex-core application at one fixed large real source \(g_*>0\). Every source perturbation below enters the exponent multiplied by \(N\), and every pair perturbation enters at order \(N^2\). The analytic tail is retained in full. The local nonvanishing and uniform real-correlation estimates are inputs from the [uniform complex-core construction](finite-beta-uniform-complex-core-32.md); the norm conversions and variation identities below identify exactly how that construction is used.

## Analytic parameter space

Fix

\[
 \gamma=\frac{2\pi}{5},\qquad
 \zeta=e^{i\gamma},\qquad
 0<a<\frac{\pi}{10},\qquad \rho>0.
\tag{1}
\]

The original real core interval is \(I_\theta=[-a,a]\). Let

\[
 \mathcal B_\rho=
 \left\{
 F(\theta)=
 \sum_{m\ge1}\left(u_m e^{im\theta}+w_m e^{-im\theta}\right):
 \|F\|_\rho:=
 \sum_{m\ge1}(|u_m|+|w_m|)e^{m\rho}<\infty
 \right\}.
\tag{2}
\]

The variables \(u_m,w_m\) are independent complex coordinates. The series defines a bounded holomorphic periodic function on \(|\operatorname{Im}\theta|<\rho\), with supremum at most \(\|F\|_\rho\). On a smaller strip,

\[
 \|F^{(k)}\|_{\rho'}
 \le \frac{k!}{(\rho-\rho')^k}\|F\|_\rho,
 \qquad 0\le\rho'<\rho.
\tag{3}
\]

Use the leading potential

\[
 \phi_F(\theta)=2g_*\cos\theta+F(\theta).
\tag{4}
\]

The source is \(N\sum_i\phi_F(\theta_i)\). Thus a fixed nonzero \(u_m\) or \(w_m\) is a macroscopic Gaussian source variable. It is not an \(O(1)\) linear-statistic insertion. Both even and non-even sources are included; the endpoint center in the equilibrium construction is allowed to move.

A constant \(c\) can be added freely to \(F\): it multiplies the integral by \(e^{N^2c}\), shifts the pressure by \(c\), and does not change the equilibrium or zero set. The first-mode perturbation \(g-g_*\) is obtained by taking \(u_1=w_1=g-g_*\); hence

\[
 2e^\rho|g-g_*|<\varepsilon_F
\tag{5}
\]

is contained in the source ball \(\|F\|_\rho<\varepsilon_F\).

Independently, allow a symmetric holomorphic pair perturbation \(H(\theta,\eta)=H(\eta,\theta)\), with the supremum norm on the product strip denoted by \(\|H\|_{\rho,\rho}\). A useful complete difference-kernel subspace is

\[
 H_b(\theta,\eta)
 =\sum_{m\ge1}b_m
 \left(e^{im(\theta-\eta)}+e^{-im(\theta-\eta)}\right),
 \qquad
 \|b\|_{2\rho}:=\sum_{m\ge1}2|b_m|e^{2m\rho}.
\tag{6}
\]

Then \(\|H_b\|_{\rho,\rho}\le\|b\|_{2\rho}\). The pair term in the exponent is \(\sum_{i<j}H_b(\theta_i,\theta_j)\), with no \(1/N\) factor.

## Fixed tube and collar

Put

\[
 \tau=\min\left\{\frac{\rho}{8},
 \frac{\gamma-2a}{16},\frac1{32}\right\},
 \qquad
 \mathcal K_s=
 \{\theta:|\operatorname{Re}\theta|\le a+s,\
 |\operatorname{Im}\theta|\le s\}.
\tag{7}
\]

The compact sets \(\mathcal K_\tau\Subset\mathcal K_{2\tau}\) are independent of \(N\). For \(\theta,\eta\in\mathcal K_{2\tau}\), the difference \(v=\theta-\eta\) satisfies

\[
 |\operatorname{Re}v|\le2a+4\tau,\qquad
 |\operatorname{Im}v|\le4\tau.
\tag{8}
\]

Define the positive constants

\[
 d_0=2e^{-2\tau}
 \sin\left(\frac{\gamma-2a-4\tau}{2}\right),
 \qquad
 \delta_{\rm pole}=\frac14d_0e^{-4\tau},
 \qquad
 d_1=|1-\zeta|-\delta_{\rm pole}.
\tag{9}
\]

For \(|q-\zeta|\le\delta_{\rm pole}\), both scalar denominators obey

\[
 |1-qe^{iv}|\ge\frac34d_0,\qquad
 |1-qe^{-iv}|\ge\frac34d_0,
 \qquad |1-q|\ge d_1>0.
\tag{10}
\]

Indeed, at \(q=\zeta\),
\[
 |1-e^{-y+i(\gamma+x)}|^2
 =(1-e^{-y})^2+
 4e^{-y}\sin^2\left(\frac{\gamma+x}{2}\right),
\]
and the angular range in (8) stays away from \(0\) and \(2\pi\). Moving \(q\) changes either denominator by at most \(e^{4\tau}|q-\zeta|\).

The complete regular scalar kernel

\[
 W_q(\theta,\eta)=
 \log\left[
 \frac{S_q(\theta-\eta)}
 {(\theta-\eta)^2/(1-q)^2}
 \right],
 \qquad
 S_q(v)=
 \frac{(1-e^{iv})(1-e^{-iv})}
 {(1-qe^{iv})(1-qe^{-iv})},
\tag{11}
\]

therefore has a joint holomorphic branch on these fixed neighborhoods, normalized by \(W_q(\theta,\theta)=0\). No Fourier or Taylor truncation is involved. Its \(q\)-derivative is

\[
 \partial_qW_q=
 \frac{e^{iv}}{1-qe^{iv}}
 +\frac{e^{-iv}}{1-qe^{-iv}}
 -\frac2{1-q}.
\tag{12}
\]

Consequently,

\[
 \|W_q-W_\zeta\|_{\mathcal K_{2\tau}^2}
 \le C_q|q-\zeta|,
 \qquad
 C_q=
 \frac{8e^{4\tau}}{3d_0}+\frac2{d_1}.
\tag{13}
\]

All required derivatives on \(\mathcal K_\tau^2\) follow by Cauchy's estimate with the fixed gap \(\tau\).

Let \(\varepsilon_{\rm core}>0\) be a fixed admissible perturbation threshold established by the equilibrium-transport and phase argument in the norm

\[
 \|\delta\phi\|_{\mathcal K_{2\tau}}
 +\|\delta W\|_{\mathcal K_{2\tau}^2}.
\tag{14}
\]

It must include the real coercivity, regular soft-edge, transport injectivity, uniform correlation, and phase-margin requirements of that argument. It is not an unspecified \(N\)-dependent error tolerance. A concrete coefficient domain subordinated to this threshold is

\[
 \begin{aligned}
 \|F\|_\rho&<\varepsilon_{\rm core}/4,\\
 \|H\|_{\rho,\rho}&<\varepsilon_{\rm core}/4,\\
 |q-\zeta|&<\delta_q,\qquad
 \delta_q=
 \min\left\{\delta_{\rm pole},
 \frac{\varepsilon_{\rm core}}{4C_q}\right\}.
 \end{aligned}
\tag{15}
\]

The total perturbation in (14) is then less than \(3\varepsilon_{\rm core}/4\). This leaves a fixed margin for a smaller domain and Cauchy differentiation. If the core theorem is formulated with finitely many derivative norms instead, (3) and the gap \(\tau\) give an explicit conversion factor before choosing \(\varepsilon_{\rm core}/4\).

For the physical collar,

\[
 q_N=\zeta e^{-\beta/N^2},\qquad
 |q_N-\zeta|\le\frac{\beta}{N^2}.
\tag{16}
\]

The physical sequence lies in the half-radius collar, uniformly for every

\[
 N\ge\max\left\{1,
 \left\lceil\sqrt{2\beta/\delta_q}\right\rceil\right\}.
\tag{17}
\]

The local analytic domain may contain \(|q|>1\); only the fixed pole clearance (10) is used locally. The physical sequence itself remains inside \(|q|<1\).

## Complete tail

Suppose the residual pair coefficients satisfy \(|b_m|\le C e^{-\alpha m}\), with \(2\rho<\alpha\). Then the entire tail starting after \(M\) obeys

\[
 \sum_{m>M}2|b_m|e^{2m\rho}
 \le
 \frac{2C\,e^{-(\alpha-2\rho)(M+1)}}
 {1-e^{-(\alpha-2\rho)}}.
\tag{18}
\]

Choosing \(M\) so that this quantity is below the pair radius in (15) places the full tail in the domain. If \(b_m=c_m/m\), the right side can additionally be divided by \(M+1\). The modes through \(M\) may be kept as leading Gaussian source coordinates in (2). Equation (18) controls the omitted-from-the-head tail without deleting it from the integral.

The bound assumes the stated decay after every leading singular scalar channel has been separated. It does not assert that an arbitrary physical parameter choice satisfies this decay with the required norm.

## Holomorphic pressure

Write the physical pair logarithm as

\[
 \mathscr K_q(\theta,\eta)
 =2\log(\theta-\eta)-2\Log(1-q)
 +W_q(\theta,\eta)+H(\theta,\eta),
\tag{19}
\]

with the homotopy branch fixed at the real reference core. Let \(\mu=\mu_{\phi_F,q,H}\) be the complex equilibrium functional supplied by the transport construction. Its mass is one.

One transparent pressure formula uses a fixed reference equilibrium \(\mu_*\) and its holomorphic transport \(t\), with \(\mu=t_*\mu_*\). Put

\[
 \begin{aligned}
 K_t(x,y)
 &=2\log\frac{t(x)-t(y)}{x-y}
 +W_q(t(x),t(y))+H(t(x),t(y)),\\
 C_*&=\iint\log|x-y|\,d\mu_*(x)d\mu_*(y).
 \end{aligned}
\tag{20}
\]

Let \(\mathcal J_N\) denote the raw determinant core and set \(M_N=N(N-1)/2\). The normalization used for the following pressure is exactly

\[
 Z_N=q^{-M_N}\mathcal J_N,\qquad
 \mathcal F_N=(q;q)_N Z_N
 =(q;q)_Nq^{-M_N}\mathcal J_N.
\]

Thus the core pressure below belongs to \(q^{-M_N}\mathcal J_N\), rather than to \(\mathcal J_N\):

\[
 P(\phi_F,q,H)
 =\mu_*[\phi_F\circ t]
 -\Log(1-q)+C_*
 +\frac12(\mu_*\otimes\mu_*)[K_t].
\tag{21}
\]

The diagonal and coordinate Jacobian terms are only \(O(N)\); they do not alter (21). A uniformly bounded \(O(1)\) one-body insertion likewise does not alter this pressure. Formula (21) is holomorphic because its singular logarithmic part has been isolated in the fixed constant \(C_*\), while \(t\) and the regular kernels are holomorphic in the parameters.

The finite-\(N\) noncancellation estimate is needed to identify this stationary expression with the logarithm of the integral. Here \(Z_N=q^{-M_N}\mathcal J_N\) is the regular core defined above, before multiplication by the canonical factor \((q;q)_N\). Once the real partition expansion and phase estimate hold uniformly on (15), compatible zero-free logarithms satisfy

\[
 P_N=N^{-2}\log Z_N\longrightarrow P
\tag{22}
\]

locally uniformly. This conclusion is not inferred from the existence of a formal stationary density alone.

The canonical multiplier \((q;q)_N=\prod_{j=1}^{N}(1-q^j)\) vanishes at \(\zeta\) when \(N\ge5\). Therefore the canonically normalized core is not finite-\(N\) zero-free on a \(q\)-disk containing \(\zeta\). At each physical \(q_N\) strictly inside the unit disk, this multiplier is nonzero and its logarithm is \(o(N^2)\); it is independent of the source variables, so the source-domain holomorphy and source derivatives survive canonical normalization. The limiting pressure in (21) is analytic in \(q\). Finite-\(N\) canonical \(q\)-derivative convergence is not asserted unless a zero-avoiding \(q\)-domain and uniform control of the normalization are separately supplied.

## First variation

For a leading source direction \(\psi\) and a symmetric pair direction \(J\), the envelope identity gives

\[
 D_\phi P[\psi]=\mu[\psi],\qquad
 D_H P[J]=\frac12(\mu\otimes\mu)[J].
\tag{23}
\]

In the Fourier coordinates,

\[
 \begin{aligned}
 \partial_{u_m}P&=\mu[e^{im\theta}],&
 \partial_{w_m}P&=\mu[e^{-im\theta}],\\
 \partial_{b_m}P&=
 \mu[e^{im\theta}]\,\mu[e^{-im\theta}].
 \end{aligned}
\tag{24}
\]

The \(q\)-derivative retains the complete scalar pair factor:

\[
 \partial_qP=
 \frac12\iint
 \left[
 \frac{e^{i(\theta-\eta)}}{1-qe^{i(\theta-\eta)}}
 +\frac{e^{-i(\theta-\eta)}}{1-qe^{-i(\theta-\eta)}}
 \right]d\mu(\theta)d\mu(\eta).
\tag{25}
\]

The last formula includes the derivative of \(-\Log(1-q)\) in (21); using only \(\partial_qW_q\) would miss it.

If the transported cut lies in \(\mathcal K_\tau\), then \(|\mu[e^{\pm im\theta}]|\le e^{m\tau}\). These derivatives therefore define bounded functionals on the weighted source and pair spaces in (2) and (6), not merely coordinatewise derivatives of a finite truncation.

## Response and outer saddle

For a joint linear direction \(A=(\psi,J)\), define its effective forcing

\[
 f_A(\theta)=\psi(\theta)+\int J(\theta,\eta)\,d\mu(\eta).
\tag{26}
\]

The derivative \(\nu_A=D_A\mu\) has zero total mass and solves the differentiated Euler–Lagrange equation

\[
 f_A(\theta)+
 \int \mathscr K_q(\theta,\eta)\,d\nu_A(\eta)
 =\text{constant}
\tag{27}
\]

on the cut, interpreted in the transported analytic-function dual space. Additive constants in \(f_A\) do not affect \(\nu_A\). The Hessian for two linear parameter directions is

\[
 D^2P[A,B]=\nu_B[f_A].
\tag{28}
\]

Equivalently, it is the inverse of the negative pair operator on the zero-mass tangent space, with test functions considered modulo constants. This Hessian is complex bilinear. A nonlinear parameter such as \(q\) adds the direct term \(\tfrac12\mu^{\otimes2}[\partial_q^2\mathscr K_q]\) to its second derivative.

Use the physical convention in which \(c_m\) already contains the original factor \(1/m\). For an outer Gaussian action

\[
 \mathcal A(u,w)=
 P(\phi_{u,w},q,H)
 -\sum_{m=1}^{M}\frac{u_mw_m}{c_m},
\tag{29}
\]

the stationary equations in this domain are

\[
 w_m=c_m\mu[e^{im\theta}],\qquad
 u_m=c_m\mu[e^{-im\theta}].
\tag{30}
\]

The domain and derivative formula do not establish that a solution of (30) lies in the domain, that its Hessian is nondegenerate, or that its outer integration-cycle coefficient is nonzero. Those are separate saddle questions.

## Derivative convergence and endpoint scope

If the uniform pressure error in (22) is bounded by \(e_N\) on a parameter ball, then on a smaller ball with norm margin \(\delta>0\), Cauchy's formula gives

\[
 \|DP_N-DP\|\le e_N/\delta,\qquad
 |D^2(P_N-P)[A,B]|
 \le4e_N/\delta^2
\tag{31}
\]

for unit directions \(A,B\). Every fixed higher derivative is treated in the same way. The statement applies to leading source and pair variables together. It avoids exchanging derivatives with an uncontrolled saddle approximation.

For a fixed-endpoint core integral, the exact finite-\(N\) source identities are

\[
 D_\phi P_N[\psi]
 =\frac1N\mathbb E\sum_i\psi(\theta_i),\qquad
 D_\phi^2P_N[\psi,\chi]
 =\operatorname{Cov}\left(
 \sum_i\psi(\theta_i),\sum_i\chi(\theta_i)\right).
\tag{32}
\]

If the transported integration endpoints move with the parameters, finite-\(N\) differentiation also has boundary terms. A uniform endpoint marginal gap makes those terms exponentially small; otherwise (32) must not be quoted as an exact identity for the moving-endpoint integral. The pressure derivative convergence (31) follows from holomorphy independently of such a finite-\(N\) moment identity.

Finally, (16), holomorphy, and the fixed collar margin imply that replacing \(q\) by \(q_N\) changes \(P\) and every fixed source derivative by \(O(N^{-2})\) on compact source subdomains. This is a uniform collar statement. It does not extend the local result to the full unitary cycle without the separate global complement estimate.
