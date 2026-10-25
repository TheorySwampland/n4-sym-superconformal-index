# Complete action on a regularized Chern–Simons density

Date: 2026-10-25. An explicit complex density approaches the triangular boundary from its positive-contact side and strictly lowers the real part of the complete physical continuum action. Uniformly over the original regulator interval, the decrease is at least $d^2/40$ for $0<d\le1/20$. All periodic and affine-periodic source modes are retained.

This is a continuum action theorem. The density solves a bare Chern–Simons equation with a slightly changed quadratic coefficient; it is not claimed to solve the complete physical equation. Its weight on a straight complex support is complex. A positive-mass contour realization, finite-rank eigenvalue realization, and incidence in the original integration cycle remain separate tasks. The new derivation awaits separate independent review.

## Definition

Use the physical parameters, source coefficients, and positive-contact logarithm of [the complete affine pair identity](finite-beta-affine-pair-normal-form.md) and [the triangular action](finite-beta-triangular-dilation-action-40.md). In particular,

\begin{equation}
\beta=\frac{\pi}{\sqrt{15}},\qquad
0\le\delta\le\frac{\beta}{4},\qquad
|C_m(\delta)|\le\frac{51}{50m}400^{-m},\qquad
|V_m(\delta)|\le\frac{33}{10m}400^{-m}.
\tag{1}
\end{equation}

Set

\begin{equation}
t_0=-2\pi i,\qquad t=t_0+d,\qquad
B_d=2\operatorname{arcosh}(e^{d/2}),\qquad
b_d=B_d-2\pi i,\qquad
a_d=\frac{b_d}{-2\pi i}=1+\frac{iB_d}{2\pi}.
\tag{2}
\end{equation}

For real $0<d\le1/20$, define an even complex measure on $r=a_dx$, $-1\le x\le1$, by

\begin{equation}
d\mu_d(r)=q_d(x)\,dx,\qquad
q_d(x)=\frac{b_d}{\pi t}
\arccos\!\left[-e^{-d/2}\cosh\left(\frac{b_d|x|}{2}\right)\right].
\tag{3}
\end{equation}

For $0<x<1$ the argument of $\arccos$ lies in the upper half-plane; take its principal value, continued to the endpoints. The measure has mass one, zero first moment, and square-root vanishing at its two outer endpoints. Its support has positive imaginary slope. Distinct points on this straight support cannot differ by a nonzero real integer.

The bare planar resolvent and free energy used below are the standard one-cut formulas recorded in [González Lezcano, Hong, Liu and Pando Zayas, Appendix C.1, equations (188), (191) and (192)](https://arxiv.org/html/2007.12604v3#A3.SS1). Their continuation toward $t=\pm2\pi i$ winds twice in the exponentiated coordinate. We use these formulas as the starting point, then derive the fixed-physical-action difference, complete-source estimate, and explicit uniform decrease below.

## Measure and boundary limit

Put $u=-2\pi i r$ and $X=e^u$. The quadratic resolvent relation is

\begin{equation}
Y+\frac{X}{Y}=e^{-t/2}(X+1),\qquad
Y=e^{\omega(X)/2},\qquad
\omega(\infty)=t,\quad\omega(0)=-t.
\tag{4}
\end{equation}

Continue from positive real $t$ along $t=d-is$, $0\le s\le2\pi$. The endpoint $b(t)=2\operatorname{arcosh}(e^{t/2})$ continues to $b_d$ and has positive real part throughout. Consequently the straight logarithmic cut $u=b(t)x$ has an injective exponentiation and no nonzero $2\pi i$ pair difference. The only branch points on that cut are its two endpoints: the solutions of $\cosh(u/2)=\pm e^{t/2}$ are the two endpoint families translated by $2\pi i$, and positive $\Re b(t)$ excludes an additional intersection. The endpoint discriminant remains nonzero because $e^t\ne1$ on this path.

The jump of (4), with its logarithms continued along that path, is the continuation of
$\rho_t(u)=(\pi t)^{-1}\arccos(e^{-t/2}\cosh(u/2))$.
Pulling it back to $x$ gives exactly (3). The asymptotic values in (4) preserve its mass one. Reflection preserves its evenness. The jump equation gives

\begin{equation}
i c_d r+\operatorname{PV}\int\cot\bigl(\pi(r-r')\bigr)\,d\mu_d(r')=0,
\qquad c_d=\frac{t_0}{t}.
\tag{5}
\end{equation}

The actual physical Gaussian coefficient is one, while (5) uses $c_d$. This distinction is retained in the action calculation.

There is also a direct controlled boundary limit. The arguments in (3) remain in a fixed compact subset of the closed upper half-plane. The principal $\arccos$ is bounded there, including at $\pm1$. The prefactor $b_d/(\pi t)$ is bounded. For every $0\le x\le1$,

\begin{equation}
-e^{-d/2}\cosh(b_dx/2)\longrightarrow-\cos(\pi x),\qquad
q_d(x)\longrightarrow1-x.
\tag{6}
\end{equation}

Dominated convergence proves $q_d\to T$, $T(x)=1-|x|$, in every finite $L^p[-1,1]$. This includes the internal and outer endpoint layers; no uniform bulk expansion at those layers is assumed. Also

\begin{equation}
a_d=1+\frac{i\sqrt d}{\pi}+O(d^{3/2}).
\tag{7}
\end{equation}

## Fixed physical Gaussian coefficient

Define the bare action with coefficient $c$ by

\begin{equation}
E_c[\mu]=i\pi c\int r^2\,d\mu(r)
+\frac12\iint\log\bigl(2\sin\pi(r-r')\bigr)^2\,d\mu(r)\,d\mu(r').
\tag{8}
\end{equation}

On a positive ordered difference the sine logarithm is continued as
$i\pi-2\pi i(r-r')+2\log(1-e^{2\pi i(r-r')})$.
This is the same contact sheet as the preceding triangular calculation. Along the continuation used above, it differs from the continued hyperbolic-sine logarithm by the constant $i\pi$. Thus the corresponding actions differ by $i\pi/2$.

Let

\begin{equation}
F(t)=\frac{\zeta(3)-\operatorname{Li}_3(e^{-t})}{t^2}
+\frac{t}{6}-\frac{\pi^2}{6t}.
\tag{9}
\end{equation}

Stationarity and differentiation of the quadratic potential give

\begin{equation}
E_{c_d}[\mu_d]=F(t)+\frac{i\pi}{2},\qquad
\int r^2\,d\mu_d(r)=-\frac{t^2}{2\pi^2}F'(t).
\tag{10}
\end{equation}

The derivative is at fixed normalized mass; moving endpoints contribute no boundary term because the density vanishes there. Substituting (10) into $E_1=E_{c_d}+i\pi(1-c_d)\int r^2d\mu_d$ yields

\begin{equation}
G(d):=E_1[\mu_d]-E_1[\mu_0]
=F(t)-F(t_0)-\frac{td}{t_0}F'(t).
\tag{11}
\end{equation}

Here $F(t_0)=-5\pi i/12$ and $E_1[\mu_0]=i\pi/12$. In particular (11) compares every member of the family using the same physical quadratic coefficient.

For real $d>0$, write

\begin{equation}
A(d)=\zeta(3)-\operatorname{Li}_3(e^{-d}),\qquad
B(d)=\operatorname{Li}_2(e^{-d}),\qquad a=2\pi.
\tag{12}
\end{equation}

An exact rearrangement gives

\begin{equation}
G(d)=\frac{A(d)(t_0+2d)}{t_0(t_0+d)^2}
-\frac{dB(d)}{t_0(t_0+d)}-\frac{d^2}{6t_0},
\tag{13}
\end{equation}

\begin{equation}
\boxed{\quad
\Re G(d)=-\frac{A(d)-dB(d)}{a^2+d^2}
-\frac{2d^2A(d)}{(a^2+d^2)^2}<0.
\quad}
\tag{14}
\end{equation}

Indeed, $A'=B>0$, $B'=\log(1-e^{-d})<0$, and

\begin{equation}
A(d)-dB(d)
=-\int_0^d v\log(1-e^{-v})\,dv
\ge d^2\left(\frac12\log\frac1d+\frac14\right).
\tag{15}
\end{equation}

For $0<d\le1/20$, use $\log20>2$ and $4\pi^2+d^2<41$ to obtain

\begin{equation}
\Re G(d)\le-\frac5{164}d^2.
\tag{16}
\end{equation}

The strict sign in (14) holds for every positive $d$ for the bare expression; the complete physical theorem below uses only the stated small interval.

## Complete source moment

Let

\begin{equation}
P_m(d)=\int e^{2\pi imr}\,d\mu_d(r),\qquad
L_m(d)=\int r e^{2\pi imr}\,d\mu_d(r).
\tag{17}
\end{equation}

Evenness gives $P_{-m}=P_m$ and $L_{-m}=-L_m$. Expanding (4) at infinity, and using this reflection symmetry to identify the inverse-exponential moments, gives the exact generating function

\begin{equation}
\sum_{m\ge1}P_m(d)z^m=-\frac1t\log v(z,d),\qquad
v(z,d)=\frac{1+z+\sqrt{(1-z)^2-4(e^d-1)z}}2.
\tag{18}
\end{equation}

Choose the square root tending to $1-z$ at $d=0$, and the logarithm vanishing there. In particular $P_m(d)=d/t_0+O_m(d^2)$.

Multiply (5) by $e^{2\pi imr}$ and symmetrize its cotangent integral. If $z=e^{2\pi ir}$ and $w=e^{2\pi ir'}$, then $\cot\pi(r-r')=i(z+w)/(z-w)$. Expanding $(z^m-w^m)/(z-w)$ gives

\begin{equation}
\boxed{\quad
c_dL_m=-P_m-\sum_{j=1}^{m-1}P_jP_{m-j}.
\quad}
\tag{19}
\end{equation}

The singular diagonal cancels under this symmetrization. Hence $L_m=-d/t_0+O_m(d^2)$, and every integer periodic and lifted moment is holomorphic in $d$ through zero despite the endpoint square root.

For this support, $|e^{2\pi i(r-r')}|$ lies between $e^{-2B_d}$ and $e^{2B_d}$, inside the normally convergent modular annulus in (1). For the full physical pair action, the exact modular identity therefore gives

\begin{equation}
\mathcal E_\delta[\mu_d]-S_\delta=G(d)+J_\delta(d),\qquad
J_\delta(d)=\sum_{m\ge1}\left(2C_mP_mL_m+V_mP_m^2\right).
\tag{20}
\end{equation}

For example the affine term equals $C_m(P_{-m}L_m-P_mL_{-m})=2C_mP_mL_m$, so its sign and factor of two are fixed by the complete pair source. The scalar term $S_\delta-i\pi/12$ cancels the bare boundary value in (10). There is no omission of a source constant, seam contribution, or higher mode.

## Uniform bound

The moment formulas extend holomorphically to the complex disk $|d|\le1/20$. On $|z|=1/4$, put

\begin{equation}
w=\frac{4(e^d-1)z}{(1-z)^2}.
\tag{21}
\end{equation}

Then

\begin{equation}
|w|\le\frac{320}{171}|d|\le\frac{16}{171},\qquad
\Re\sqrt{1-w}\ge\sqrt{1-|w|}>\frac{19}{20}.
\tag{22}
\end{equation}

Consequently

\begin{equation}
|v-1|\le\frac58\frac{|w|}{1+\Re\sqrt{1-w}}
<\frac35|d|,\qquad
|\log v|\le\frac{60}{97}|d|.
\tag{23}
\end{equation}

As $|t|>6$, Cauchy's estimate in (18), followed by (19) and $|c_d^{-1}|<2$, proves

\begin{equation}
|P_m(d)|\le\frac{|d|4^m}{8},\qquad
|L_m(d)|\le\frac{|d|4^m}{4}
\left(1+\frac{m|d|}{8}\right).
\tag{24}
\end{equation}

Equations (1) and (24) imply normal convergence of the entire physical source on that disk, with

\begin{equation}
\begin{aligned}
\frac{|J_\delta(d)|}{|d|^2}
&\le\sum_{m\ge1}\left(\frac1{25}\right)^m
\left(\frac{369}{3200m}+\frac{51}{128000}\right)\\
&\le\frac{14811}{3072000}<\frac1{200}.
\end{aligned}
\tag{25}
\end{equation}

This bound is uniform over all original regulators, including $\delta_N=\beta/N^2$ whenever it lies in (1). Combining (16), (20), and (25) proves the announced result:

\begin{equation}
\boxed{\quad
\Re\left(\mathcal E_\delta[\mu_d]-S_\delta\right)
\le-\left(\frac5{164}-\frac1{200}\right)d^2
<-\frac{d^2}{40},\qquad 0<d\le\frac1{20}.
\quad}
\tag{26}
\end{equation}

## Endpoint expansion and scope

The exact scalar formula and the holomorphic moment identities also give

\begin{equation}
\begin{aligned}
\mathcal E_\delta[\mu_d]-S_\delta
=d^2\biggl[&\frac{\log d}{8\pi^2}-\frac1{16\pi^2}
-\frac{5i}{48\pi}\\
&+\frac{2\sum_{m\ge1}C_m-\sum_{m\ge1}V_m}{4\pi^2}\biggr]
+O(d^3|\log d|).
\end{aligned}
\tag{27}
\end{equation}

The remainder is uniform in $\delta$. In the endpoint scale $\epsilon=\sqrt d$, the leading real term is $\epsilon^4\log\epsilon/(4\pi^2)$. Thus there is no fixed positive cubic term along this particular fully resolved density family. The first-order periodic and lifted moments are all $O(d)=O(\epsilon^2)$.

This does not exchange limits in [the finite Fourier relaxation](finite-beta-relaxed-triangular-dilation-42.md) or [its quartic correction](finite-beta-relaxed-quartic-dilation-42.md). Those families are stationary in a fixed density section, while (3) solves a different bare equation and develops nonuniform endpoint and central layers. The new result establishes an actual descending continuum family with the complete physical action; it supplies neither the missing full-source saddle nor its signed finite-rank period. In particular a complex density cannot be treated as an empirical eigenvalue distribution without constructing a suitable positive-mass contour.

## Reproduction

[The focused reproducer](finite-beta-cs-regularized-descent-43.py) checks the exact rational constants and the real-part identity symbolically. Its separately labeled high-precision diagnostics compare the explicit density's mass, first periodic moment, first lifted moment, and quadratic moment with (10), (18), and (19), and evaluate the full-source series with a rigorous analytic truncation bound from (25). [The saved output](finite-beta-cs-regularized-descent-43.json) records those results. Numerical quadrature is a diagnostic, not the proof of (26).
