# Cubic action after finite Fourier relaxation

Date: 2026-10-25. Relaxing the first \(M\) density modes changes the rigid triangle's cubic dilation coefficient into the exact complementary Fourier tail. This coefficient is nonzero for every fixed cutoff, but decreases as \(2/(\pi M)\). Thus the rigid cubic coefficient does not survive unrestricted density relaxation as a fixed positive constant.

The result concerns a stationary finite-dimensional continuum density section. It neither supplies a physical eigenvalue cycle nor allows an interchange of the cutoff and dilation limits. The new derivation awaits separate independent review.

## Section

Use the full source and original regulator interval of [the rigid dilation calculation](finite-beta-triangular-dilation-action-40.md):

\[
T(s)=(1-|s|)_+,
\qquad 0\le\delta\le\beta/4,
\qquad \beta=\pi/\sqrt{15},
\tag{1}
\]

\[
\ell_m=C_m-\frac1m,
\qquad E_m=V_m-\frac1m-\frac{i}{2\pi m^2},
\qquad
|C_m|\le\frac{51}{50m}400^{-m}.
\tag{2}
\]

The logarithm \(K_\delta\) is the positive-contact logarithm used in that calculation and in [the exact folded action](finite-beta-complex-folded-action-27.md). In particular, its integer seam is retained.

For a fixed integer \(M\ge1\), use [the section preserving branch population and endpoint](finite-beta-fixed-population-folded-hessian-41.md):

\[
\begin{aligned}
\rho(x)&=1+\sum_{m=1}^M(A_m\cos 2\pi mx+B_m\sin 2\pi mx),\\
\nu(x)&=\sum_{m=1}^M(C_m^{\rm amp}\cos 2\pi mx+D_m\sin 2\pi mx),\\
\mu_\theta(x)&=(1-x)\rho(x)+\nu(x),\\
\mu_\theta(x-1)&=x\rho(x)-\nu(x),\qquad 0<x<1,
\end{aligned}
\tag{3}
\]

\[
\sum_{m=1}^M\frac{B_m}{m}=0,
\qquad \sum_{m=1}^M C_m^{\rm amp}=0.
\tag{4}
\]

These linear constraints fix the two branch masses, the total mass, the physical first moment, and linear vanishing at the outer endpoints. The densities are continuous at the internal point. The symbols \(C_m^{\rm amp}\) are section coordinates, not the source coefficients \(C_m\) in (2).

Dilate the physical coordinate by \(a=1+t\), and define

\[
\mathcal E_{M,\delta}(a,\theta)
=\frac12\iint_{[-1,1]^2}
K_\delta(a(s-s'))\mu_\theta(s)\mu_\theta(s')\,ds\,ds',
\qquad \operatorname{Im}t>0.
\tag{5}
\]

In any fixed linear coordinates on (4), this has the exact form

\[
\mathcal E_{M,\delta}(a,\theta)
=\mathcal E_\delta(a)+g_M(a)^{\mathsf T}\theta
+\frac12\theta^{\mathsf T}H_M(a)\theta.
\tag{6}
\]

At \(a=1\), \(g_M=0\), while \(H_M\) is precisely the invertible constrained Hessian proved in the preceding section result. Therefore, for each fixed \(M\), there is a unique small projected stationary family

\[
\theta_*(t)=-H_M(1+t)^{-1}g_M(1+t).
\tag{7}
\]

The inversion and all estimates below are uniform in the original regulator interval at a fixed cutoff. Define its reduced action by

\[
\mathcal E^{\rm rel}_{M,\delta}(1+t)
=\mathcal E_{M,\delta}(1+t,\theta_*(t)).
\tag{8}
\]

Here stationarity is with respect to the density coordinates alone. No stationarity in \(a\), or in omitted particle directions, is asserted.

## First response

Let \(D\mu=-(s\mu)'\) denote the first derivative of a pushed-forward density under \(s\mapsto(1+t)s\). Its value on the triangle is

\[
DT(s)=2|s|-1,\qquad -1<s<1.
\tag{9}
\]

This signed density has folded mass zero and folded first-moment density

\[
\nu_0(x)=2x-1
=-\sum_{m\ge1}\frac{2}{\pi m}\sin 2\pi mx.
\tag{10}
\]

The series is understood in \(L^2(0,1)\). For the folded lift kernel

\[
L_\delta(x)=2i\sum_{m\ge1}\ell_m\sin 2\pi mx,
\tag{11}
\]

the mixed pairing of (9) with a section tangent is

\[
\int_0^1\nu_0(L_\delta*f_\theta)
=-\sum_{m=1}^M\frac{i\ell_m}{\pi m}A_m.
\tag{12}
\]

The reflected Hessian block is

\[
\frac12
\begin{pmatrix}E_m&i\ell_m\\i\ell_m&0\end{pmatrix}
\quad\hbox{in }(A_m,D_m).
\tag{13}
\]

Consequently (7) has first jet

\[
\boxed{\quad
A_m^*(t)=O_M(t^2),\qquad
D_m^*(t)=\frac{2t}{\pi m}+O_M(t^2),
\qquad B_m^*(t)=C_m^{{\rm amp},*}(t)=0.
\quad}
\tag{14}
\]

The last two equalities hold throughout the small family: reflection preserves the action and section, the triangle is reflection invariant, and uniqueness in (7) removes the odd sector.

Put

\[
\nu_M(x)=\sum_{m=1}^M\frac{2}{\pi m}\sin 2\pi mx,
\tag{15}
\]

and let \(\eta_M\) be its physical lift, namely
\(\eta_M(x)=\nu_M(x)\),
\(\eta_M(x-1)=-\nu_M(x)\).
The first physical density jet of the relaxed family is

\[
\zeta_M=DT+\eta_M,
\qquad f_{\zeta_M}=0,
\qquad
\nu_{\zeta_M}=\nu_{>M}
:=-\sum_{m>M}\frac{2}{\pi m}\sin 2\pi mx.
\tag{16}
\]

Thus the first response exactly removes the first \(M\) lift modes. This cancellation is independent of the source: the same \(\ell_m\) occurs in both (12) and the invertible mixed block (13).

## Compression calculation

The cubic coefficient can be computed without applying a singular kernel to an unsupported formal endpoint distribution. First take the upper boundary value at a real compression \(t=-h<0\), \(0<h<1/2\). The measure

\[
\lambda_t=(s\mapsto(1+t)s)_*(T+t\eta_M)
\tag{17}
\]

is supported in \([-1,1]\). It has mass one and zero first moment. The exact folded identity therefore applies:

\[
\mathcal S_\delta(\lambda_t)-S_\delta
=\frac12\int f_t(P_\delta*f_t)
+\int\nu_t(L_\delta*f_t),
\tag{18}
\]

where \(f_t\) is the folded mass minus one, and the nonconstant Fourier coefficients of \(P_\delta\) are \(E_m\).

Let \(\Psi_h\) be the periodic triangular approximate identity

\[
\Psi_h(x)=
\begin{cases}
(h-x)/h^2,&0<x<h,\\
0,&h\le x\le1-h,\\
(h-1+x)/h^2,&1-h<x<1.
\end{cases}
\qquad \int_0^1\Psi_h=1.
\tag{19}
\]

Folding the compressed triangle directly gives

\[
f_{T,t}=\frac{t^2}{(1+t)^2}(\Psi_h-1).
\tag{20}
\]

For the smooth finite lift, the folded mass of its dilation derivative is

\[
f_{D\eta_M}=-\nu_M'.
\tag{21}
\]

This identity follows by differentiating the two expressions in (3): the terms \(\nu_M\) cancel, while their coordinate weights differ by one. The endpoint value of \(\eta_M\) is zero, so its first derivative introduces no endpoint delta. Taylor expansion on the two branches, retaining the endpoint intervals of length \(h\), gives

\[
\begin{aligned}
f_t&=t^2(\Psi_h-1-\nu_M')+R_f,
&\|R_f\|_1&\le C_M|t|^3,\\
\nu_t&=t\nu_{>M}+R_\nu,
&\|R_\nu\|_1&\le C_M|t|^2.
\end{aligned}
\tag{22}
\]

Also \(\|\nu_t\|_\infty\le C_M|t|\),
\(\|f_t\|_1\le C_Mt^2\), and
\(\operatorname{Var}(f_t)\le C_M|t|\).
For example, the triangle's folded lift equals
\(t(2x-1)/(1+t)^2\) on \(h<x<1-h\); the discrepancy on each endpoint interval is \(O(h)\) in supremum norm and hence \(O(h^2)\) in \(L^1\). The finite lift has bounded derivatives at fixed \(M\); its endpoint values vanish, giving the remainder bounds in (22).

The mass-mass term in (18) is too small to affect the cubic coefficient. Indeed the preceding bounds imply, for \(m\ne0\),

\[
|\widehat f_t(m)|
\le C_M\min\{t^2,|t|/|m|\}.
\tag{23}
\]

Since \(|E_m|\le C/m\), splitting the Fourier sum at \(m=1/h\) gives

\[
\left|\frac12\int f_t(P_\delta*f_t)\right|
\le C_M|t|^4(1+|\log|t||).
\tag{24}
\]

The kernel \(L_\delta\) is bounded and of bounded variation, uniformly in \(\delta\). Thus (22) replaces the mixed term by

\[
t^3\int\nu_{>M}\,
L_\delta*(\Psi_h-1-\nu_M')+O_M(t^4).
\tag{25}
\]

The constant has zero convolution with \(L_\delta\), and the finite Fourier support of \(\nu_M'\) is orthogonal to \(\nu_{>M}\). Moreover,
\(\|L_\delta*\Psi_h-L_\delta\|_1=O(h)\).
Since \(\nu_{>M}=2x-1+\nu_M(x)\) is bounded at fixed cutoff, (25) becomes

\[
t^3\int_0^1\nu_{>M}(x)L_\delta(x)\,dx+O_M(t^4)
=-\frac{2it^3}{\pi}\sum_{m>M}\frac{\ell_m}{m}+O_M(t^4).
\tag{26}
\]

This also explains the distributional second mass jet sometimes used to compute the same coefficient: it is
\(\delta_0-1-\nu_M'\).
Here it has been realized by the actual approximate identity (19), with a quantitative remainder, before the singular interaction is evaluated.

## Boundary continuation and reduction

For completeness, the finite-section pair integrals in (6) have boundary expansions through cubic order with remainder
\(O_M(|t|^4[1+|\log|t||])\).
One can see this directly from their difference densities. Each section density is continuous, vanishes at the outer endpoints, and is analytic separately on the two half intervals. Its symmetrized pair convolution is piecewise analytic with breakpoints among \(0,\pm1,\pm2\), is \(C^2\), and vanishes to third order at the extreme endpoints. To verify \(C^2\), extend each density by zero: its first distributional derivative is an integrable piecewise analytic function, and its second derivative is a finite measure. The second derivative of the convolution is then a convolution of two integrable first derivatives and is continuous. Its third derivative may have the stated finite jumps.

Here the first derivatives are also bounded and compactly supported, so continuity of their convolution follows from translation continuity in \(L^1\) paired with the \(L^\infty\) bound. Near a logarithmic seam, subtract the Taylor polynomial through degree three on each side. Integrating those polynomials against the local logarithm gives powers of \(t\) and \(t^j\log t\). Continuity through the second derivative cancels every logarithmic term with \(j<4\); a third-derivative jump first contributes \(t^4\log t\). The analytic remainders give the same bound by one more local subtraction. The diagonal seam at zero contributes only an analytic \(\log a\), and the complete modular source is holomorphic in one common neighborhood. This proves the expansion in the upper half-plane, with the branch continued from (5), and identifies its cubic coefficient with the compression value (26). It does not infer a complex expansion from boundary continuity alone.

Finally, at the path \(\theta=t\eta_M\), the section gradient is \(O_M(t^2)\) by (14). For an exact quadratic function of \(\theta\), completing the square gives

\[
\mathcal E_{M,\delta}(1+t,\theta_*)
-\mathcal E_{M,\delta}(1+t,t\eta_M)
=-\frac12r_M(t)^{\mathsf T}H_M(1+t)^{-1}r_M(t)
=O_M(t^4),
\tag{27}
\]

where \(r_M(t)\) is the gradient on that path. Thus the unknown second response cannot change the cubic coefficient. It generally does change the regular quartic coefficient and must be included in any quartic calculation.

Combining (18)–(27) proves

\[
\boxed{\begin{aligned}
\mathcal E^{\rm rel}_{M,\delta}(1+t)-S_\delta
&=i\kappa_{M,\delta}t^3
+O_M\!\left(|t|^4[1+|\log|t||]\right),\\
\kappa_{M,\delta}
&=\frac2\pi\sum_{m>M}
\left(\frac1{m^2}-\frac{C_m(\delta)}m\right).
\end{aligned}}
\tag{28}
\]

The convention \(M=0\), with no section coordinates, gives
\(\kappa_{0,\delta}=\pi/3-(2/\pi)\sum_m C_m/m\), exactly the previously computed rigid coefficient.

## Cutoff dependence and scope

The source correction satisfies the uniform estimate

\[
\left|\kappa_{M,\delta}-\frac2\pi\sum_{m>M}\frac1{m^2}\right|
\le\frac2\pi\frac{51}{50}
\frac{400^{-(M+1)}}{(M+1)^2(1-1/400)}.
\tag{29}
\]

In particular, for \(M\ge1\),

\[
\operatorname{Re}\kappa_{M,\delta}
\ge\frac2\pi
\left(1-\frac{51}{50}400^{-(M+1)}\right)
\sum_{m>M}\frac1{m^2}>0,
\qquad
\kappa_{M,\delta}=\frac{2}{\pi M}+O(M^{-2}).
\tag{30}
\]

For each fixed cutoff, a positive tilt therefore remains an ascent:

\[
\operatorname{Re}\left[
\mathcal E^{\rm rel}_{M,\delta}(e^{i\epsilon})-S_\delta
\right]
=\operatorname{Re}\kappa_{M,\delta}\,\epsilon^3
+O_M\!\left(\epsilon^4[1+|\log\epsilon|]\right)>0
\tag{31}
\]

for sufficiently small \(\epsilon>0\). The neighborhood in this assertion depends on \(M\). In fact \(\nu_M'(0)=\nu_M'(1)=4M\), so even the first density response has an endpoint derivative growing linearly with the cutoff. Neither (28) nor its sign conclusion is uniform in a regime with \(M|t|\) of order one.

The mechanism is specific: stationarity removes the low lift modes responsible for most of the rigid cubic term, while the discontinuous lift remainder produces the surviving tail in (28). This weakens a proposed argument based on a fixed rigid cubic barrier. The [companion quartic theorem](finite-beta-relaxed-quartic-dilation-42.md) computes the second stationary response, proves that the regular quartic coefficient grows as \(\log M\), and gives a uniform ascent estimate in the narrower regime \(\epsilon\le cM^{-3}\). Neither result proves that the full relaxed action decreases, that a limit of these sections exists at nonzero tilt, or that any such limit contributes to the original signed integral. The joint regime \(M|t|\asymp1\) and the physical cycle connection remain unresolved.
