# Fixed-neighborhood complex equilibrium transport

This note supplies quantitative constants for the transport step in the [complex core phase lemma](finite-beta-complex-core-noncancellation-31.md). It concerns the local equilibrium contour. It does not control the exterior unitary integral or endpoint connector contributions.

The main construction transports a fixed regular real equilibrium measure through a small complex perturbation on the entire fixed core interval. The allowed perturbation radius can depend on the fixed real source \(g_*\). In particular, no estimate uniform as the core interval grows with \(g_*\) is asserted.

## Endpoint contraction near the Gaussian model

Let \(\mathcal A_R\) be the Banach space of functions holomorphic in \(D_R=\{|z|<R\}\) and continuous on its closure, with the sup norm. Consider

\[
 V(z)=2z^2+v(z),\qquad
 \|v\|_{\mathcal A_8}\le\epsilon,\qquad
 \|W\|_{\mathcal A_8\widehat\otimes\mathcal A_4}\le\epsilon,
 \qquad 0<\epsilon\le10^{-12}.
\tag{1}
\]

The tensor notation here means the ordinary sup norm on the indicated polydisk. Symmetry of \(W\) is imposed on the common domain. Take candidate analytic functionals \(\mu\in\mathcal A_4^*\) with \(\mu[1]=1\) and \(\|\mu\|\le2\). Their effective potentials obey

\[
 U_\mu=V-W[\mu]=2z^2+u_\mu,\qquad
 \|u_\mu\|_{\mathcal A_8}\le3\epsilon=:\eta.
\tag{2}
\]

Write \(\langle f\rangle=(1/\pi)\int_{-1}^{1}f(s)\,ds/\sqrt{1-s^2}\). The endpoint equations are equivalently the fixed-point equations

\[
 c=-\frac14\langle u_\mu'(c+ds)\rangle,\qquad
 d=\left(1-\frac d2\langle s\,u_\mu'(c+ds)\rangle\right)^{1/2},
\tag{3}
\]

using the square root near \(1\). On

\[
 |c|\le\eta,\qquad |d-1|\le\eta,
\tag{4}
\]

the arguments \(c+ds\) lie in \(D_{1.01}\). Cauchy estimates with a margin of \(6\) give

\[
 \|u_\mu'\|\le\eta/6,\qquad
 \|u_\mu''\|\le\eta/18.
\tag{5}
\]

The map (3) sends (4) into the concentric ball of radius \(\eta/4\), and its Lipschitz constant in the maximum norm is at most \(\eta\). For two effective potentials with sup-norm distance \(\delta\), the resulting endpoints satisfy the deliberately loose bound

\[
 \max(|c-\widehat c|,|d-\widehat d|)\le\delta.
\tag{6}
\]

Define the Tricomi density factor

\[
 H_U(z)=\left\langle
 \frac{U'(z)-U'(c+ds)}{z-c-ds}
 \right\rangle
 =4+\left\langle\int_0^1
 u''(c+ds+t(z-c-ds))\,dt\right\rangle.
\tag{7}
\]

On \(D_4\), the second expression shows

\[
 \|H_U-4\|_{\mathcal A_4}\le\eta/8.
\tag{8}
\]

The associated mass-one functional is

\[
 \mathcal T_U[f]
 =\frac{d^2}{2\pi}\int_{-1}^{1}
 f(c+ds)H_U(c+ds)\sqrt{1-s^2}\,ds.
\tag{9}
\]

The endpoint identities give \(\mathcal T_U[1]=1\). Cauchy bounds for \(f'\) on \(D_{1.01}\), together with (6)–(8), give

\[
 \|\mathcal T_U-\mathcal T_{\widehat U}\|_{\mathcal A_4^*}
 \le5\|U-\widehat U\|_{\mathcal A_8}.
\tag{10}
\]

For clarity, the three terms in this estimate are the change of \(d^2\), the change of the test-function argument, and the change of \(H_U\). They are bounded respectively by \(3.1\delta\), \(0.9\delta\), and \(0.2\delta\); the constant \(5\) leaves slack. Also \(\|\mathcal T_U\|\le2\).

Consequently, \(\mu\mapsto\mathcal T_{V-W[\mu]}\) is a contraction with constant \(5\epsilon\). It has a unique mass-one fixed point in this ball, and

\[
 \|\mu-\mu_{\mathrm{sc}}\|_{\mathcal A_4^*}\le15\epsilon.
\tag{11}
\]

Uniform iteration of holomorphic maps proves holomorphic dependence on \(v,W\). The physical perturbation between two admissible parameter points obeys

\[
 \|\mu-\widehat\mu\|
 \le
 \frac{5}{1-5\epsilon}
 \big(\|V-\widehat V\|_{\mathcal A_8}
       +2\|W-\widehat W\|_{\mathcal A_8\widehat\otimes\mathcal A_4}\big).
\tag{12}
\]

Thus a real large-source equilibrium can be constructed once on a fixed neighborhood of its cut, and the same fixed-point equation gives its small complex deformation.

## Fixed real reference

Let the real reference equilibrium have support \([c_*-d_*,c_*+d_*]\), with \(d_*>0\). In the normalized coordinate \(x=(z-c_*)/d_*\), write

\[
 d\mu_*(x)=\frac2\pi\sqrt{1-x^2}\,m_*(x)\,dx,
 \qquad
 \int_{-1}^{1}\frac2\pi\sqrt{1-x^2}\,m_*(x)\,dx=1.
\tag{13}
\]

For the perturbed endpoints \(c_\varepsilon,d_\varepsilon\), define \(m_\varepsilon\) by the same formula in their own affine coordinate. In particular,

\[
 m_\varepsilon(x)
 =\frac{d_\varepsilon^2}{4}
 H_\varepsilon(c_\varepsilon+d_\varepsilon x).
\tag{14}
\]

Fix the full normalized core interval \(J=[-L,L]\), \(L>1\). Put

\[
 \Omega_s=\{z:\operatorname{dist}(z,J)<s\},\qquad
 r=L+s,\qquad H=1+r^2.
\tag{15}
\]

The following constants are measured only on the fixed reference:

\[
 m_0=\inf_{\Omega_{2s}}|m_*|>0,\qquad
 M_0=\sup_{\Omega_{2s}}|m_*|,\qquad
 M_1=\sup_{\Omega_{2s}}|m_*'|.
\tag{16}
\]

Assume the density factors are holomorphic on a disk \(D_R\), with \(R\ge L+3s\), and that an ellipse parameter \(\rho>1\) can be chosen such that

\[
 \frac{\rho+\rho^{-1}}2<R,\qquad
 \alpha:=r+\sqrt{r^2+1}<\rho.
\tag{17}
\]

For example, \(R=r+1\) permits such a \(\rho\) when \(s\le1/2\). These disk hypotheses are convenient sufficient conditions for the explicit primitive bound below; they do not require \(m_*\) to have no zeros throughout the disk. The margin \(R\ge L+3s\) also supplies the derivative bound \(\|f'\|\le e/s\) at every shifted argument used below.

## Primitive with both endpoint singularities removed

Put \(f=m_\varepsilon-m_*\) and

\[
 e=\|f\|_{\mathcal A_R}.
\tag{18}
\]

The normalization of both measures implies \(\mu_{\rm sc}[f]=0\). There is therefore a unique analytic function \(k_f\) for which

\[
 \int_{-1}^{x}\sqrt{1-s^2}\,f(s)\,ds
 =(1-x^2)^{3/2}k_f(x).
\tag{19}
\]

The two sides use compatible continuations; the right side makes the removable endpoint structure explicit. One direct proof expands

\[
 f(x)=\sum_{n\ge1}a_n U_n(x),\qquad
 k_f(x)=-\sum_{n\ge1}
 \frac{a_n U_n'(x)}{n(n+2)}.
\tag{20}
\]

The \(n=0\) coefficient vanishes by mass normalization. On the ellipse in (17), the Joukowski Laurent expansion gives \(|a_n|\le2e\rho^{-n}\). On \(|x|\le r\),

\[
 |U_n'(x)|\le\frac nr\,\alpha^n.
\tag{21}
\]

The polynomial bound follows by taking absolute values of the coefficients in the recurrence for \(U_n\). Hence, with \(q=\alpha/\rho<1\),

\[
 \|k_f\|_{\mathcal A_r}\le K e,\qquad
 K=\frac{2q}{3r(1-q)}.
\tag{22}
\]

This is an explicit bounded inverse for the normalized primitive, including both soft edges.

## Uniform cumulative-density inversion

Seek

\[
 \psi(x)=x+(1-x^2)u(x).
\tag{23}
\]

The cumulative-density matching equation

\[
 \int_{-1}^{\psi(x)}\sqrt{1-s^2}\,m_\varepsilon(s)\,ds
 =
 \int_{-1}^{x}\sqrt{1-s^2}\,m_*(s)\,ds
\tag{24}
\]

is exactly equivalent to

\[
 u(x)\,\mathcal J_\varepsilon(x,u(x))+k_f(x)=0,
\tag{25}
\]

where

\[
 \mathcal J_\varepsilon(x,u)=
 \int_0^1
 \sqrt{1-2xuv-(1-x^2)u^2v^2}\,
 m_\varepsilon(x+(1-x^2)uv)\,dv.
\tag{26}
\]

The square root is chosen near \(1\). Unlike (24), equation (25) is an ordinary analytic equation at \(x=\pm1\). Its unperturbed derivative in \(u\) is \(m_*(x)\), which is bounded away from zero over the entire fixed tube.

Here is one conservative quantitative choice. Define

\[
 \begin{aligned}
 C_J&=M_0(2r+H)+2M_1H,\\
 D_J&=2(r+H)(M_0+1)+2H(M_1+s^{-1}),\\
 D_\psi&=2r+2H/s,\\
 d_0&=\min\left\{
 1,\frac{s}{2H},\frac1{16r},
 \frac1{4\sqrt H},\frac{m_0}{4C_J},
 \frac1{4D_\psi}\right\}.
 \end{aligned}
\tag{27}
\]

When a displayed denominator vanishes, its corresponding restriction is omitted. It is enough to require

\[
 e\le e_0:=
 \min\left\{1,\frac{m_0}{8},
 \frac{m_0d_0}{4K},
 \frac{m_0^2}{8KD_J}\right\}.
\tag{28}
\]

On the ball \(\|u\|_{\Omega_s}\le d:=4Ke/m_0\), the argument in (26) stays inside \(\Omega_{2s}\), and

\[
 |\mathcal J_\varepsilon-m_*|\le C_Jd+2e\le m_0/2,
 \qquad
 |\partial_u\mathcal J_\varepsilon|\le D_J.
\tag{29}
\]

The map \(u\mapsto-k_f/\mathcal J_\varepsilon(x,u)\) sends that ball into its half-sized ball and has Lipschitz constant at most \(1/2\). Thus it has a unique holomorphic fixed point, uniformly for \(x\in\Omega_s\) and for parameters in (28). In particular,

\[
 \|\psi-\mathrm{id}\|_{\Omega_s}\le Hd,\qquad
 \|\psi'-1\|_{\Omega_{s/2}}\le D_\psi d\le\frac14.
\tag{30}
\]

The derivative estimate uses Cauchy's estimate for \(u'\). Since the stadium \(\Omega_{s/2}\) is convex, the second inequality proves injectivity there by integration along a straight segment.

The physical transport is

\[
 T_\varepsilon(z)=
 c_\varepsilon+d_\varepsilon
 \psi\!\left(\frac{z-c_*}{d_*}\right).
\tag{31}
\]

It pushes \(\mu_*\) to the perturbed complex equilibrium measure, is holomorphic in the perturbation parameters, and is uniformly close to the identity over the full fixed core interval. More explicitly,

\[
 \|T_\varepsilon-\mathrm{id}\|
 \le |c_\varepsilon-c_*|
 +r|d_\varepsilon-d_*|
 +|d_\varepsilon|Hd.
\tag{32}
\]

Its derivative is \((d_\varepsilon/d_*)\psi'\). Consequently, a further fixed restriction on \(|d_\varepsilon/d_*-1|\) keeps this derivative within \(1/2\) of \(1\). In particular, the original core endpoints move by \(O(e)\) plus the explicitly controlled endpoint displacement; they are not held fixed by (31).

## Obtaining the nonzero reference tube

For the real source model, positivity of the density factor on the whole real core follows from strict convexity of the effective one-body potential. Indeed, formula (7) is an average of \(U_*''\) along real segments. If

\[
 U_*''(\theta)\ge\kappa>0
\tag{33}
\]

on a real interval slightly larger than the core, then \(H_*\ge\kappa\) there, and (14) gives

\[
 m_*(x)\ge d_*^2\kappa/4.
\tag{34}
\]

An analytic derivative bound then supplies an actual complex tube: choose \(s\) below the available analytic margin and sufficiently small that

\[
 2s\sup_{\Omega_{2s}}|m_*'|
 \le d_*^2\kappa/8.
\tag{35}
\]

Then (16) holds with \(m_0\ge d_*^2\kappa/8\). A noncircular implementation first bounds the derivative on a larger predetermined tube and uses that bound on the right side when selecting \(s\).

For the fifth-root scalar kernel on a fixed angle interval \([-\!a,a]\), \(a<\pi/10\), its regular part and its first few derivatives are uniformly bounded on a slightly larger fixed complex domain. Thus

\[
 U_*''(\theta)\ge
 2g_*\cos(a+\delta)-C_W
\tag{36}
\]

for a fixed analytic margin \(\delta>0\) and a finite constant \(C_W\) obtained from the complete kernel. Choosing the fixed real \(g_*\) large makes (33) hold. The same analytic domain remains available for \(q\) in a fixed disk about \(\zeta_5\), so the construction applies uniformly to \(q_N=\zeta_5e^{-\beta/N^2}\) once it lies in that disk.

## Explicit fifth-root specialization

The constants can be closed for one fixed real source without estimating an unspecified derivative of the density map. Put

\[
 \alpha=\frac{2\pi}{5},\qquad
 0<a\le\alpha/8,\qquad
 \varrho=a/16,\qquad
 \sigma=\sqrt{2/g_*}.
\tag{37}
\]

Choose \(a\) small enough that \(D_{2a}\) and its pair polydisk lie inside the analytic domains of the complete leading potential and pair kernel. When those functions are given on strips of width \(s_{\rm an}\), impose the strict condition \(2a<s_{\rm an}\); the closed disk then has a positive margin inside the strip. All bounds below use only the upper bound in (37).

Write the physical regular pair kernel as \(W_*(\theta,\omega)=w_*(\theta-\omega)\), with \(w_*(0)=w_*'(0)=0\), and set

\[
 B_W=\sup_{|\theta|,|\omega|\le2a}|W_*(\theta,\omega)|,\qquad
 C_j=\sup_{|u|\le3\alpha/4}|w_*^{(j)}(u)|
 \quad(j=2,3).
\tag{38}
\]

These are finite constants of the complete fifth-root kernel, not truncated Taylor coefficients. Choose the real \(g_*\) so large that

\[
 \begin{gathered}
 8\sigma\le1,\qquad 12\sigma\le\alpha/4,\qquad
 2\sigma\le a/4,\\
 \frac{4096\cosh(1)}{3g_*}\le\frac{10^{-12}}4,\qquad
 \frac{144C_2}{g_*}\le\frac{10^{-12}}4,\qquad
 C_2\le g_*/4.
 \end{gathered}
\tag{39}
\]

These conditions are intentionally very conservative. The fourth bound is the cosine Taylor remainder on the rescaled \(D_8\); the fifth follows from \(w_*(0)=w_*'(0)=0\) and \(|\sigma(z-w)|\le12\sigma\). Thus the Gaussian construction above applies to the real reference. Its physical half-width \(d_*\) lies in \([\sigma/2,2\sigma]\) and its center is \(0\).

Allow perturbations of the physical leading potential and the physical regular pair kernel, holomorphic on \(D_{2a}\) and \(D_{2a}^2\), respectively, with

\[
 \delta=
 \max\left\{
 \|\Delta V\|_{\mathcal A_{2a}},
 \|\Delta W\|_{\mathcal A_{2a}\widehat\otimes\mathcal A_{2a}}
 \right\}
 \le\min(10^{-12}/4,1/100).
\tag{40}
\]

The rescaled fixed-point estimate gives

\[
 \|\mu_\varepsilon-\mu_*\|_{\mathcal A_4^*}\le30\delta,\qquad
 |c_\varepsilon|,\ |d_\varepsilon-d_*|\le4\sigma\delta.
\tag{41}
\]

The same small endpoint ball gives \(d_*,|d_\varepsilon|\le3\sigma/2\), a stronger upper bound than the one used in (39). In the functional norm, the test functions are expressed in the rescaled variable. Every physical test function bounded on \(D_{2a}\) restricts to such a test function with no increase in norm.

Use the fixed normalized domains

\[
 L=a/d_*,\qquad s=\varrho/d_*,\qquad
 R=(a+8\varrho)/d_*,\qquad
 R_{\rm ell}=(a+6\varrho)/d_*,
\quad
 \rho=R_{\rm ell}+\sqrt{R_{\rm ell}^2-1}.
\tag{42}
\]

Then (17) holds, \(R\ge L+3s\), and the physical tube corresponding to \(\Omega_s\) has radius \(\varrho\), independent of \(N\).

For later bounds define

\[
 \begin{aligned}
 C_U&=3+30B_W,\\
 B_U&=2g_*(\cosh(2a)-1)+B_W,\\
 M_2^U&=32B_U/a^2,\qquad
 M_3^U=384B_U/a^3,\\
 H_{\max}&=M_2^U+32C_U/a^2,\\
 C_H&=32C_U/a^2+8\sigma M_3^U,\\
 C_m&=4\sigma^2H_{\max}
 +\sigma^2\big(C_H+4\sigma(1+R)M_3^U\big).
 \end{aligned}
\tag{43}
\]

Here \(B_U\) bounds the reference effective potential on \(D_{2a}\). The \(a/4\) Cauchy margin to \(D_{7a/4}\) gives \(M_2^U,M_3^U\). In particular, (41) implies

\[
 \|U_\varepsilon-U_*\|_{\mathcal A_{2a}}\le C_U\delta,
 \qquad
 \|m_\varepsilon-m_*\|_{\mathcal A_R}\le C_m\delta.
\tag{44}
\]

To check the second estimate, split the change in \(m=d^2H(c+dx)/4\) into its prefactor, the change of \(H\) at a fixed argument, and the change of its argument. The three resulting bounds are exactly the three terms recorded in \(C_m\). The small domain (40) keeps all arguments inside \(D_{7a/4}\).

The reference bounds (16) may be replaced by the explicit choices

\[
 m_0=\frac18,\qquad M_0=6,\qquad
 M_1=
 \frac{(2\sigma)^3}{4}
 \big(2g_*\sinh(a+2\varrho)+C_3\big).
\tag{45}
\]

Indeed, on the physical disk of radius \(a+2\varrho\), the divided-difference formula yields

\[
 |H_*(z)-2g_*|
 \le2g_*(\cosh(a+2\varrho)-1)+C_2
 \le g_*/2.
\tag{46}
\]

Together with \(d_*\in[\sigma/2,2\sigma]\), this implies \(|m_*|\ge3/16\) and \(|m_*|\le5\). The slack choices in (45) cover both inequalities. The derivative estimate follows by differentiating (7).

Compute \(e_0,K,D_\psi\) from (22), (27), (28), using (42) and (45). Define

\[
 \begin{aligned}
 C_\chi&=
 4\sigma(1+r)+\frac{8\sigma HK C_m}{m_0},\\
 C_{\chi'}&=
 8+\frac{8KD_\psi C_m}{m_0},\\
 \epsilon_{\rm tr}&=
 \min\left\{
 10^{-12}/4,\frac1{100},
 \frac{e_0}{C_m},
 \frac1{2C_{\chi'}}
 \right\}.
 \end{aligned}
\tag{47}
\]

For \(\delta\le\epsilon_{\rm tr}\), (31) is a holomorphic transport on the physical tube of radius \(\varrho/2\) around \([-\!a,a]\), and

\[
 \|T_\varepsilon-\mathrm{id}\|\le C_\chi\delta,\qquad
 \|T_\varepsilon'-1\|\le C_{\chi'}\delta\le\frac12.
\tag{48}
\]

These constants depend on the fixed reference \(g_*\) and on explicit norms of the complete kernel; they do not depend on \(N\). In particular, both core endpoints move by at most \(C_\chi\delta\). This is the concrete fixed-neighborhood transport input needed by the complex core phase argument.

## Collar parameter

The kernel norms in (38) and the above construction can be made uniform on an explicit \(q\)-disk. Put \(r_q=3\alpha/4\) and

\[
 d_q=2e^{-r_q/2}\sin(\alpha/8),\qquad
 \delta_q=
 \min\left\{
 |1-\zeta_5|/4,\ d_qe^{-r_q}/4
 \right\}.
\tag{49}
\]

For \(|u|\le r_q\) and \(|q-\zeta_5|\le\delta_q\), both factors \(1-qe^{\pm iu}\) have modulus at least \(d_q/2\). The logarithm continued from \(q=\zeta_5,u=0\) is therefore holomorphic. Its \(q\)-derivative obeys

\[
 \|\partial_q w_q\|_{|u|\le r_q}
 \le
 C_q:=\frac{4e^{r_q}}{d_q}
       +\frac4{|1-\zeta_5|}.
\tag{50}
\]

Hence a collar variation can be included in (40) by charging \(C_q|q-\zeta_5|\) to the pair-kernel perturbation budget. For \(q_N=\zeta_5e^{-\beta/N^2}\), it suffices that

\[
 \frac{\beta}{N^2}\le
 \min\{\delta_q,\epsilon_{\rm tr}/C_q\},
\tag{51}
\]

with a smaller allotted fraction of \(\epsilon_{\rm tr}\) when other leading sources are varied simultaneously.
