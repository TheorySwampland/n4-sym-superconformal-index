# Angle-uniform boundary and normalization

Date: 2026-10-17. This note extends the physical action, actual compact boundary estimates, diffuse estimate, and exact normalization from the fixed Cardy ray to a fixed angle neighborhood. The bounds are uniform in rank and angle; no fixed-rank continuity argument is used. They supply the geometric and scalar input for extending [cardy-global.md](cardy-global.md) to the optimized phase in [cardy-phase-localization.md](cardy-phase-localization.md). The selected-root and completed semilinear input is treated separately.

## Angle and physical bracket

Fix a compact interval \(\Theta=[\theta_-,\theta_+]\Subset(0,\pi/2)\) containing \(\pi/6\) in its interior. Write

$$
\tau=a+ib=i\rho e^{i\theta},\qquad
\rho=|\tau|,\qquad
b=\rho\cos\theta=\frac{\beta}{2\pi},\qquad
a=-\rho\sin\theta,\qquad \sigma=e^{-i\theta}.
\tag{1}
$$

Constants may depend on \(\Theta\) and fixed geometric ratios, but not on \(\theta\), rank, or individual flavor separation. The exact physical bracket and transformed Fourier scale are

$$
\begin{aligned}
\mathscr B_\theta(u)&=\operatorname{Re}u+\tan\theta\,\operatorname{Im}u,\\
\mathscr B_\theta(-i\tau x)&=\frac{\rho}{\cos\theta}\operatorname{Re}x,\\
H_\theta&=\frac{2\pi\cos\theta}{\rho}
=\frac{4\pi^2\cos^2\theta}{\beta},\qquad
|e^{-2\pi i/\tau}|=e^{-H_\theta}.
\end{aligned}
\tag{2}
$$

The equal-angular potential \(\Delta=(1+2\tau)/3\) still has bracket \(1/3\). Therefore all classifications by physical distances \(d_e\), offsets \(r_e=d_e-1/3\), and widths \(D\) in cardy-global.md remain exactly the same.

The physical light mass and auxiliary endpoint are

$$
\begin{aligned}
\mu_e&=\frac{2i}{3}-\frac{ir_e}{\tau}
=-\alpha_e+i\left(\frac23+\alpha_e\tan\theta\right),
&\alpha_e&=\frac{r_e\cos\theta}{\rho},\\
A_\delta&=\frac{\delta\cos\theta}{\rho},
&A_0&=\frac{D\cos\theta}{8\rho}
=\frac{\pi D\cos^2\theta}{4\beta}.
\end{aligned}
\tag{3}
$$

The symbol \(\alpha_e\) here is a real mass displacement, not an exponential flavor letter. Its ratio to a cutoff is exactly \(|\alpha_e|/A_\delta=|r_e|/\delta\). Thus the range \(|r_e|\le4D\), \(\delta\in[D/8,D/4]\), still gives \(|\alpha_e|\le32A_0\). The physical normal coordinate remains
\(\operatorname{Im}\mu_e+\tan\theta\,\operatorname{Re}\mu_e=2/3\).

A bracket strip of width \(\delta'\) has Fourier radius \(e^{H_\theta\delta'}\). The core-pair and external-heavy Fourier weights consume exactly the same fractions of \(H_\theta\) as at \(\theta=\pi/6\). All fixed physical chamber margins therefore give

$$
\epsilon_{\rm eff}
\le C_\Theta\beta^{-P}e^{-c_\Theta D/\beta}.
\tag{4}
$$

The polynomial prefactor includes physical external coordinates of size \(O(\beta^{-1})\), finitely many derivatives, and fixed extra annular margins. Vertical tails change Fourier phases only. This proves the angle-uniform direct source bounds used below, without an additional exponential constant depending on \(1/\beta\).

## Infinite boundary

Let \(n=N-h\), \(M=N-3h_{\rm far}\), \(f=3w\), and \(K=M-f/2\asymp N\), as in clipped-boundary.md. Keep the same original density, center, physical masses, and fixed actual segment throughout an adaptive history. Set \(L=e^{i\theta}\ell\).

The finite-height gamma estimate now reads

$$
\log\left|\Gamma_h\!\left(u+i(t-u\tan\theta);i,i\right)\right|
\le C_\Theta(1+u^2)+\lambda(u),
\quad
-\frac13\le t\le\frac53,\quad u\ne0.
\tag{5}
$$

Here \(\lambda(u)=-\log(1-e^{-2\pi|u|})\). To prove uniformity, choose \(u_*>0\) with \(u_*\tan\theta_+\le1/6\). On \(|u|\le u_*\), the finite parallelogram stays between imaginary heights \(-1/2\) and \(11/6\), with only the simple pole at zero; boundedness of \(z\Gamma_h(z)\) gives the \(\lambda\) loss. On either half-plane \(|u|\ge u_*\), integrate the exact derivative
\(\Gamma_h'/\Gamma_h=-\pi(1+iz)\coth(\pi z)\). Both \(\coth(\pi z)\) and the slope of the slanted line are uniformly bounded. On the physical line \(t=2/3\), there is no pole and the \(\lambda\) term is unnecessary.

For a selected cutoff \(A\in[A_0,2A_0]\), use

$$
\begin{aligned}
X_\delta(v)&=\delta[A-i(A\tan\theta+v)],\quad v\ge0,\\
\operatorname{Re}[-\pi iKX_\delta(v)^2]
&=-2\pi K\tan\theta\,A^2-2\pi KAv,\\
\operatorname{Im}[LX_\delta(v)]&=-\delta\ell\cos\theta\,v.
\end{aligned}
\tag{6}
$$

Suppose the selected cutoff has the strict holonomy margin and logarithmic distance budget of wall-chamber.md, equations (10) and (34), with uniform constants. Write \(v=k+s\), \(0\le s<1\). At the base, (5) costs at most
\(C_\Theta fA^2+C_\Theta Q_\alpha+\mathcal E(A)\), where
\(Q_\alpha=\sum_e(1+\alpha_e^2)\).
The Gaussian and low-FI term retain
\(-c_\Theta NA^2-c_\Theta NA_0s\) for small \(f/N\) and \(|\ell|\le qNA_0\).
The exact recurrence
\(w_L(X_\delta(k+s))=w_L(X_\delta(s))\mathscr H(e^{2\pi X_\delta(s)})^{-\delta k}\)
adds \(-c_\Theta NA_0k\). Consequently

$$
\begin{aligned}
\log|w_L(X_\delta(v))|
&\le-c_\Theta NA^2-c_\Theta NA_0v+C_\Theta Q_\alpha,\\
\log|w_L(r-ir\tan\theta)|
&\le-c_\Theta Nr^2+C_\Theta Q_\alpha.
\end{aligned}
\tag{7}
$$

The first bound remains valid arbitrarily close to a flavor-pole real part: the selected sum \(\mathcal E(A)\le Cf\) pays its finite-height loss once. No individual distance lower bound or repeated near-pole factor is introduced.

With \(g=r^2\) on compact segments and bridges, and \(g=A^2+A_0v\) on tails, the original full density has the same direct bound as clipped-boundary.md:

$$
|\mathcal L_n\mathcal F_L(x)|
\le\exp\left[
C_\Theta NQ_\alpha+C_\Theta N^2(1+\epsilon_{\rm eff})
+\frac{C_\Theta Nh}{\beta}
-c_\Theta N\sum_i g(x_i)
\right].
\tag{8}
$$

Here the exact light scalar \(\mathcal L_n\) is optional but included only once. In fact
\(\log|\mathcal L_n|=\pi n\sum_e(\alpha_e^2\tan\theta-\alpha_e/3)\).
The full physical vector costs \(CNh/\beta+Ch\sum|\operatorname{Re}x_i|\), the Vandermonde costs \(CN^2+CN\sum|\operatorname{Re}x_i|\), and the full original semilinear source costs \(CN^2\epsilon_{\rm eff}+CN\epsilon\sum v_i\). The same square and tail-slope absorptions apply uniformly on \(\Theta\).

Every exterior half-Gaussian kernel is at most
\(C_\Theta(NA_0)^{-1}e^{-c_\Theta NA_0^2}\), uniformly in all preceding parameters. The exact history coefficient remains \([z^j](2-e^z)^{-1}\le C^j\). Therefore the adaptive stopped term at total release count \(j\ge\kappa_1N\), including the low-FI integral, obeys

$$
|\mathfrak D_j|
\le
\exp\left[
C_\Theta NQ_\alpha+C_\Theta N^2
+\frac{C_\Theta Nh}{\beta}
-c_\Theta NjA_0^2
\right].
\tag{9}
$$

This proof is pointwise in FI before integrating any FI-dependent chain. All selector, history, Weyl, and trace facts are unchanged by the angle. Since \(A_0\asymp_\Theta D/\beta\), the physical vector cost is absorbed for small \(\beta\) under the same parameter hierarchy as before.

## Finite boundary

For \(x=e^{-i\theta}(u+it)\), \(|t|\le\eta_0\), and either chirality \(\varepsilon_e\),

$$
\operatorname{Im}(\varepsilon_ex+\mu_e)
+\tan\theta\,\operatorname{Re}(\varepsilon_ex+\mu_e)
=\frac23+\frac{\varepsilon_et}{\cos\theta}.
\tag{10}
$$

Take \(\eta_0\le\cos\theta_+/6\). The normal coordinate is then in \([1/2,5/6]\), uniformly in all physical masses. The gamma product is pole-free on every finite rectangle, including when \(|\alpha_e|\) exceeds a cutoff. Its logarithm is at most
\(C_\Theta\sum_{i,e}(1+u_i^2+\alpha_e^2)\). Meanwhile

$$
\operatorname{Re}[-\pi iK e^{-2i\theta}(u+it)^2]
=-\pi K\sin(2\theta)(u^2-t^2)
+2\pi K\cos(2\theta)ut
\le-c_\Theta Nu^2+C_\Theta N.
\tag{11}
$$

Small \(f/N\) absorbs the gamma quadratic term. Shift the actual finite intervals by \(-i\eta_0\operatorname{sgn}\ell\) and retain both endpoint curtains. The FI factor is still exactly
\(\exp[-\pi|\ell|(\eta_0(n-j)+\sum_{i=1}^jv_i)]\) for a prescribed \(j\)-curtain term.
The shifted-interval and curtain integrals used in clipped-boundary.md, including the all-curtain integral proportional to \(\Lambda^{1-n}/(n-1)\), are angle independent.
With \(\Lambda=qNA_0\), summing all \(3^n\) terms gives

$$
\begin{aligned}
\frac{\sqrt n}{2}\int_{|\ell|\ge\Lambda}
|\mathcal L_nZ_{\mathcal S}^{e^{i\theta}\ell}|\,d\ell
\le{}&
\exp\left[C_\Theta NQ_\alpha+C_\Theta N^2
+\frac{C_\Theta Nh}{\beta}\right]\\
&\times
\left(e^{-c_\Theta N^2A_0}+e^{-c_\Theta N^2A_0^2}\right).
\end{aligned}
\tag{12}
$$

The actual endpoints have the same fixed ratio to \(A_0\). All finite rectangles stay in the spare physical bracket strip for sufficiently small \(\beta/D\). This is a bound on the actual compact Fourier integral, not on a substituted completion.

## Weighted physical action

Put \(Q=\sum_e d_e^2\), \(U=\sum_eD_e\), \(r_e=d_e-1/3\), and
\(\mathcal A_H=NQ-U^2-3n\sum_e(r_e)_+^2\).
The real-distance inequality of chamber-action.md is angle independent:
\(\mathcal A_H\ge(1/2-h/N)NQ\ge(2/5)NQ\).
Define

$$
g_\theta=4\pi^3\cos^2\theta\sin(2\theta),\qquad
c_H(\theta)=\frac25g_\theta,\qquad
c_*=\min_{\theta\in\Theta}c_H(\theta)>0.
\tag{13}
$$

The exact all-heavy scalar satisfies

$$
\operatorname{Re}E_H
=-\frac{g_\theta}{\beta^2}\mathcal A_H
-\frac{4\pi^2n\cos^2\theta}{\beta}\sum_e(r_e)_+
\le-\frac{c_*NQ}{\beta^2}.
\tag{14}
$$

The heavy-far linear term remains favorable. Adding the exact light extraction to the mixed polynomial gives the exact comparison

$$
\boxed{
\begin{aligned}
\operatorname{Re}(E_{\rm mix,pol}+E_{\rm light}-E_H)
={}&\frac{3g_\theta n}{2\beta^2}
\sum_{e\in W}\bigl[(r_e)_-^2-(r_e)_+^2\bigr]\\
&+\frac{2\pi^2n\cos^2\theta}{\beta}\sum_{e\in W}|r_e|.
\end{aligned}}
\tag{15}
$$

For example, the quadratic extraction per physical light label is
\(3g_\theta nr_e^2/(2\beta^2)\), while replacing its far branch changes the polynomial by \(-3g_\theta n(r_e)_+^2/\beta^2\). Their sum gives the first line. The two linear contributions give the absolute value in the second line.

Consequently every light-dependent positive quadratic allowance still carries the original count \(w\). The exact physical gap
\(Q\ge(h-w)d_0^2+w/16\) is unchanged. Once the completed compact input has its angle-uniform bound proportional to \(NwD^2/\beta^2\), the same order of choices proves

$$
|\rho_h|
\le\frac{|\tau|^{-h}}{h!}
\exp\left[
-\frac{c_*}{32}\frac N{\beta^2}
\bigl((h-w)d_0^2+w\bigr)
\right].
\tag{16}
$$

Indeed choose the positive constants uniformly on \(\Theta\), then \(D\) small, then the external fraction small compared with \(d_0^2\), and finally \(\beta\) small. The external–external pair allowance remains \(C_\Theta h^2/\beta^2+C_\Theta h^2/\beta\): the Bernoulli factors and transformed remainders have the same finite set of physical brackets and the uniformly comparable scale \(H_\theta\).

## Exact chart normalization

For fixed physical external lifts \(y_e\) and trace lift \(\ell_0\), the core mean is
\(c=(\ell_0-\sum_ey_e)/n\). Writing \(q_i=v_i-c\), physical coarea gives
\(d_{H_N}v=\sqrt{N/n}\,d^hy\,d_{H_n}q\).
Equivalently, the independent SU measure is \(d^hy\,d_{H_n}q/\sqrt n\).
The holomorphic scaling \(q=-i\tau x\) contributes \((-i\tau)^{n-1}\), with its transported orientation, while the common modular measure factor is \((-i\tau)^{-(N-1)}\). The exact Weyl and unordered-label conversion therefore leaves

$$
\frac{(-i\tau)^{-h}}{h!\sqrt n}\,\mathcal J_n,
\qquad
\left|\frac{(-i\tau)^{-h}}{h!}\right|
=\frac1{h!}\left(\frac{2\pi\cos\theta}{\beta}\right)^h.
\tag{17}
$$

No additional angle-dependent positive normalization appears. The external variables remain the physical lifts \(y_e\). Changing them to \(D_e=y_e-c\) would separately require \(d^hy=(n/N)d^hD\).

The central scalar cancellation of clump-contour.md, equations (34)–(37), is algebraic in \(\tau\), so it holds throughout this angle neighborhood. Its pure Chern–Simons phase can also be fixed explicitly. Put \(\varrho_j=(N+1-2j)/2\) and \(g_N=e^{-\pi i/4}/\sqrt N\). The Weyl determinant and Gaussian integration give

$$
\begin{aligned}
\mathcal Z^-_{U(N),N}[1]
&=\det\!\left[g_N
e^{-\pi i(\varrho_i+\varrho_j)^2/N}\right]
=e^{-\pi i(5N^2-2)/12},\\
\mathcal Z^-_{SU(N),N}[1]
&=\sqrt N\,e^{-5\pi i(N^2-1)/12}.
\end{aligned}
\tag{18}
$$

To evaluate the determinant, use
\(\sum_j\varrho_j^2=N(N^2-1)/12\) and
\(\det[e^{-2\pi i\varrho_i\varrho_j/N}]
=(-i)^{N(N-1)/2}N^{N/2}\).
The latter follows by writing it as the root Vandermonde; all midpoint phases cancel since \(\sum_j\varrho_j=0\). Dividing the full integral by the orthogonal center Gaussian \(g_N\) gives the second line. Deforming a Gaussian decay ray within \(0<\theta<\pi/2\) preserves this phase.

With the directly transported convention \(\chi_N=1\) of clump-contour.md, the phase in (18) cancels its constant modular phase exactly. Thus

$$
I_{N,\rm an}^{(1)}(\tau)
=e^{(N^2-1)F(\tau)}F_N(\tau),
\qquad
F(\tau)=-\frac{\pi i(1+2\tau)^3}{27\tau^2}.
\tag{19}
$$

All \(N\) center sectors still have the same phase and coefficient one, because common real translation leaves the original difference-density and the oriented measure invariant. The cover predicates and their combinatorial coefficients do not involve \(\theta\).

## Central compact comparison

The central projection proof is also uniform in this angle interval. For a physical central width \(\delta\), write

$$
A=\frac{\delta\cos\theta}{\rho},\qquad
B=\frac{\delta\sin\theta}{\rho},\qquad
AB=\frac{\delta^2\sin(2\theta)}{2\rho^2}.
\tag{20}
$$

The compact contour is \((A-iB)P_N\), with the transported orientation. The projected completion in clump-contour.md uses \(\lambda=-Av+iy\), \(y=Bv+w\), and has exact Gaussian
\(-2\pi NA(B|v|^2+v\cdot w)\).
For a further release, its exact Schur increment is

$$
-2\pi NA\left[
B\left(\sum_jc_j^2+\frac{C^2}{n'}\right)
+\sum_j\left(1+\frac{\varepsilon_j S}{n}\right)t_j
\right].
\tag{21}
$$

Here \(S\) is the signed count of preceding saturated coordinates and \(C=\sum_jc_j\), as in that proof. The fixed interior box and sparse stopping fraction give the same positive lower bounds on the two brackets. Only \(A,B>0\) enter this identity. Since \(A/B\) and \(AB\rho^2/\delta^2\) are uniformly bounded away from zero and infinity, every release still loses \(c_\Theta N\delta^2/\rho^2\), with normal slope \(c_\Theta N\delta/\rho\).

The conditional quadrature, normal-form hole estimate, exact coarea, and history factorials have no angle parameter except the Fourier norm already bounded in (4). Their positive cost is \(C_\Theta hN(1+\delta/\rho)\). The dense stopping loss is \(c_\Theta N^2\delta^2/\rho^2\). Thus the actual compact comparison is

$$
|J_{N,\delta}-J_{N,\rm an}|
\le C_\Theta\sqrt N\,e^{-c_\Theta N\delta^2/\rho^2}.
\tag{22}
$$

The same proof applies to the actual asymmetric central cubes in clump-decomposition.md, using their fixed ratio of inner to outer widths. No signed domain is enlarged. The analytic coefficient estimate in cardy-lower.md is uniform on the fixed Cardy chamber, because \(H_\theta\asymp_\Theta\beta^{-1}\):

$$
F_N(\tau)=1+O_\Theta(\beta^{-P}e^{-c_\Theta/\beta}),
\qquad N\ge2.
\tag{23}
$$

In particular it is bounded away from zero uniformly in rank and angle for sufficiently small \(\beta\). Equations (19), (22), and (23) give an actual central lower bound and its complex phase throughout \(\Theta\).

## Diffuse gap

Write \(c_\theta=1+i\tan\theta\), so \(p=q=e^{-c_\theta\beta}\). The exact letter is the expression in clump-gap.md with its ray parameter replaced by \(c_\theta\). Uniform Taylor expansion for \(\beta m\le1\), and the uniformly decaying exact expression for \(\beta m\ge1\), give

$$
\operatorname{Re}f_m
=\frac{6\cos^2\theta\sin(2\theta)}{\beta^2m^2}
\sin\frac{2\pi m}{3}+r_m,
\qquad
\sum_{m\ge1}\frac{|r_m|}{m}\le\frac{C_\Theta}{\beta}.
\tag{24}
$$

The same real-distance deficit
\(g(d)=3d^2/2-9(d-1/3)_+^2/2\ge d^2\)
therefore gives the actual original-contour bound

$$
\log|W_N|
\le\frac{\pi\sin(2\theta)}{27\rho^2}(N^2-1)
-\frac{\pi\sin(2\theta)}{3\rho^2}
\sum_{i,j}g(d_{ij})
+\frac{C_\Theta(N^2+1)}{\rho}.
\tag{25}
$$

The Haar probability measure is retained. If no radius-\(\delta\) ball contains at least \((1-\kappa)N\) particles, then
\(\sum_{i,j}g(d_{ij})\ge\kappa\delta^2N^2\).
The exact central real scalar is

$$
\operatorname{Re}F(\tau)
=\frac{\pi\sin(2\theta)}{27\rho^2}
-\frac{2\pi\cos\theta}{9\rho}
+\frac{8\pi\rho\cos\theta}{27}.
\tag{26}
$$

After choosing \(\rho\) sufficiently small relative to the fixed geometry, (23), (25), and (26) prove a relative diffuse bound \(C_\Theta e^{-c_\Theta\kappa\delta^2N^2/\rho^2}\). Thus the macroscopic part of the exact cover is controlled uniformly on the same angle interval.

## Optimized phase application

The optimized branch satisfies

$$
\theta_*(b)=\arctan[-a_*(b)/b]
=\frac\pi6+b+\sqrt3b^2+O(b^3).
\tag{27}
$$

Hence it lies in the fixed interval \(\Theta\) for all sufficiently small \(b\), independently of rank. The original chart decomposition, the scalar absorption (16), the boundary estimates (9) and (12), the central comparison (22), and the diffuse bound (25) are all available there with uniform constants.

The only additional analytic component needed for the full signed assembly is the angle-uniform selected-root estimate for the sparse completed semilinear source. Its FI contact has exact real dependence
\(-\pi\sin(2\theta)\ell^2/4+\pi\chi\cos\theta\,\ell/6\); the physical mass-linear term cancels because \(e^{i\theta}(1-i\tan\theta)=1/\cos\theta\) is real. With that completed input, the unchanged exact global summation yields

$$
I_{SU(N)}(\tau)
=N e^{(N^2-1)F(\tau)}F_N(\tau)
\left[1+O_{\beta,\Theta}(e^{-c_{\beta,\Theta}N})\right].
\tag{28}
$$

This last assembly uses the completed sparse theorem as a separate input, rather than deriving it from a boundary estimate. At \(\tau=\tau_*(b)\), its real action is the exact \(P_*(b)\) in cardy-phase-localization.md. In a fixed-\(\beta\), large-rank statement that exact value must be retained: a truncated small-\(\beta\) error in \(P_*\) would be multiplied by \(N^2-1\).
