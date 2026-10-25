# Cubic action along the triangular dilation

Date: 2026-10-25. The complete physical pair action of a rigidly dilated triangle has an exact fifth-polylogarithm expression. At the positive-contact boundary, its first and second dilation derivatives vanish, its third derivative is nonzero, and the first nonanalytic term is a universal fourth-order logarithm. The positive rigid tilt increases the real part of the action by a strictly positive cubic amount, uniformly over every original regulator.

This is a calculation on a specified one-parameter family of measures. It does not identify the limit of the certified conditional branch, make this family a descending integration cycle, or prove a soft eigenvector of the full complex Hessian. An isotropic direction of a complex quadratic form need not belong to its kernel. The new deduction awaits separate independent review.

## Complete action

Use the original parameters and the exact source of [the affine pair identity](finite-beta-affine-pair-normal-form.md):

\[
\beta=\pi/\sqrt{15},\qquad \gamma=\pi/5,\qquad
p=e^{-\beta-i\gamma},\qquad
0\le\delta\le\beta/4.
\tag{1}
\]

In the additive coordinate \(z=p^r\), that identity is

\[
W_\delta(p^r)
=e^{2S_\delta-i\pi/6}
e^{i\pi r^2+r h_\delta(r)+v_\delta(r)}
(2\sin\pi r)^2,
\tag{2}
\]

where

\[
h_\delta(r)=\sum_{m\ge1}C_m(\delta)
(e^{2\pi imr}-e^{-2\pi imr}),
\qquad
v_\delta(r)=\sum_{m\ge1}V_m(\delta)
(e^{2\pi imr}+e^{-2\pi imr}).
\tag{3}
\]

All modes are retained. In particular the uniform bounds established in [the complete-source calculation](finite-beta-balanced-fold-linear-step.md) give

\[
|C_m|\le\frac{51}{50m}400^{-m},\qquad
|V_m|\le\frac{33}{10m}400^{-m}.
\tag{4}
\]

Let \(T(x)=(1-|x|)_+\) and push this probability measure forward by \(r=ax\). For \(\operatorname{Im}a>0\) near \(1\), define

\[
\mathcal E_\delta(a)
=\frac12\int_{-1}^1\int_{-1}^1
T(x)T(y)\log W_\delta(p^{a(x-y)})\,dx\,dy.
\tag{5}
\]

The logarithm is continued from the positive-contact sheet of [the boundary-force theorem](finite-beta-triangular-boundary-force-26.md). The integrable diagonal logarithm is retained. For a positive difference \(s\), the vector branch is explicitly

\[
\log(2\sin\pi as)^2
=i\pi-2\pi ias+2\log(1-e^{2\pi ias}).
\tag{6}
\]

Since \(\operatorname{Im}a>0\), the final logarithm has its convergent power series. At \(a\to1\), equation (6) has zero imaginary part on \(0<s<1\) and imaginary part \(-2\pi\) on \(1<s<2\). It therefore retains exactly the required vector-zero seam. The action in (5) is a continuum pair action; no finite-rank quadrature or cycle incidence is being inferred from it.

## Exact scalar formula

The difference density \(B=T*T\) is even, and on the positive half-line it is

\[
B(s)=
\begin{cases}
\displaystyle \frac23-s^2+\frac{s^3}{2},&0\le s\le1,\\[4pt]
\displaystyle \frac{(2-s)^3}{6},&1\le s\le2,\\[4pt]
0,&s>2.
\end{cases}
\tag{7}
\]

Its elementary moments and Laplace transform are

\[
\int_0^2B(s)\,ds=\frac12,\qquad
\int_0^2sB(s)\,ds=\frac7{30},\qquad
\int_0^2s^2B(s)\,ds=\frac16,
\tag{8}
\]

\[
\boxed{\quad
\int_0^2B(s)e^{zs}\,ds
=-\frac2{3z}+\frac2{z^3}
+\frac{e^{2z}-4e^z+3}{z^4}.
\quad}
\tag{9}
\]

The apparent singularity at \(z=0\) is removable. Substituting (6), expanding its last term, and using (9) gives

\[
\begin{aligned}
\mathcal B(a)={}&
\frac{i\pi}{2}-\frac{7i\pi a}{15}+\frac{i\pi a^2}{6}
+\frac{4\zeta(2)}{3(2\pi ia)}
-\frac{4\zeta(4)}{(2\pi ia)^3}\\
&-\frac{2}{(2\pi ia)^4}
\left[\operatorname{Li}_5(e^{4\pi ia})
-4\operatorname{Li}_5(e^{2\pi ia})+3\zeta(5)\right].
\end{aligned}
\tag{10}
\]

Here \(\mathcal B\) includes the Gaussian and vector parts. The logarithmic power series may be integrated termwise: near \(s=0\), the sum of its absolute integrals is bounded by a constant times \(\sum m^{-2}\) for every fixed \(\operatorname{Im}a>0\). No expansion through an internal real pole is used.

For the complete source, put

\[
H(\xi,a)=\left[\frac{\sin(\pi\xi a)}{\pi\xi a}\right]^4.
\tag{11}
\]

This is the characteristic function of the difference of two dilated triangular variables. Thus

\[
\boxed{\begin{aligned}
\mathcal J_\delta(a)
&=\sum_{m\ge1}
\left[
\frac{C_m}{2\pi i}
\left.\partial_\xi H(\xi,a)\right|_{\xi=m}
+V_mH(m,a)\right],\\
\mathcal E_\delta(a)
&=S_\delta-\frac{i\pi}{12}+\mathcal B(a)+\mathcal J_\delta(a).
\end{aligned}}
\tag{12}
\]

To check the first term, differentiate \(\mathbb E e^{2\pi i\xi(r-r')}=H(\xi,a)\) in \(\xi\); evenness then supplies both exponentials in \(h_\delta\). The coefficient \(C_m\) is held fixed in this differentiation. The formula differentiates a characteristic function at an integer, rather than differentiating the physical sequence \(C_m\).

The series in (12) is holomorphic in a fixed neighborhood of \(a=1\), uniformly over (1). For example, on \(|a-1|\le1/50\), elementary sine and cosine estimates together with (4) bound the absolute contribution of mode \(m\) by

\[
4m^{-5}\left(\frac{e^{4\pi/50}}{400}\right)^m
<4m^{-5}300^{-m}.
\tag{13}
\]

This proves normal convergence, including each fixed derivative on a smaller disk. It also bounds the complete omitted tail after forty modes by
\(4\sum_{m\ge41}m^{-5}300^{-m}<10^{-108}\).

At \(a=1\), both \(H(m,1)\) and \(\partial_\xi H(m,1)\) vanish. Formula (10) gives \(\mathcal B(1)=i\pi/12\), and therefore

\[
\mathcal E_\delta(1)=S_\delta.
\tag{14}
\]

This agrees with the full-source triangular boundary action, including its logarithmic seam.

## Boundary expansion

Write \(t=a-1\), with \(\operatorname{Im}t>0\). Define the convergent complete-source constants

\[
c_\delta=\sum_{m\ge1}\frac{C_m(\delta)}m,
\qquad v_\delta=\sum_{m\ge1}V_m(\delta),
\qquad
\kappa_\delta=\frac\pi3-\frac{2c_\delta}{\pi}.
\tag{15}
\]

Then, uniformly over the original regulator interval,

\[
\boxed{\begin{aligned}
\mathcal E_\delta(1+t)-S_\delta
={}&i\kappa_\delta t^3
+t^4\bigl[\log(-2\pi it)+d_\delta\bigr]\\
&+O\!\left(|t|^5[1+|\log|t||]\right),\\
d_\delta={}&-\frac{25}{12}+\frac43\log2-\frac{3i\pi}{4}
+\frac{8i}{\pi}c_\delta+v_\delta.
\end{aligned}}
\tag{16}
\]

The logarithm is single-valued here because \(-it\) is in the right half-plane. In particular the universal fourth-order logarithm cannot be cancelled by the analytic modular source.

For a derivation of the vector term, repeated differentiation of the absolutely convergent polylogarithm series gives
\(\partial_\mu\operatorname{Li}_j(e^\mu)=\operatorname{Li}_{j-1}(e^\mu)\) in \(\operatorname{Re}\mu<0\), with \(\operatorname{Li}_1(e^\mu)=-\log(1-e^\mu)\). Integrating its local expansion and using the values \(\operatorname{Li}_j(1)=\zeta(j)\), \(j>1\), gives

\[
\operatorname{Li}_5(e^\mu)
=\zeta(5)+\zeta(4)\mu+\frac{\zeta(3)}2\mu^2
+\frac{\zeta(2)}6\mu^3
+\frac{\mu^4}{24}\left(\frac{25}{12}-\log(-\mu)\right)
+O(\mu^5).
\tag{17}
\]

Substituting \(\mu=2\pi it\) and \(2\mu\) into (10) cancels the linear and quadratic coefficients. Its cubic coefficient is \(i\pi/3\); its quartic coefficient is
\(\log(-2\pi it)-25/12+(4/3)\log2-3i\pi/4\).

For each integer \(m\ge1\), the source terms have the expansions

\[
H(m,1+t)=t^4+O_m(t^5),\qquad
\left.\partial_\xi H(\xi,1+t)\right|_{\xi=m}
=\frac4m t^3-\frac{16}m t^4+O_m(t^5).
\tag{18}
\]

Normal convergence from (13) justifies summing their derivatives; their coefficients combine with the vector result to give (16). This also proves the stated uniform remainder, rather than relying on a modewise expansion with an uncontrolled large-\(m\) error.

## Sign and directional force

The complete-source bound supplies an explicit margin:

\[
\left|\kappa_\delta-\frac\pi3\right|
\le\frac2\pi\frac{51}{50}\sum_{m\ge1}\frac{400^{-m}}{m^2}
<\frac{17}{9975}<\frac1{500}.
\tag{19}
\]

Thus \(\operatorname{Re}\kappa_\delta>1.04\) throughout (1). The first two derivatives of (16) extend to the boundary and vanish, while

\[
\mathcal E_\delta'''(1)=6i\kappa_\delta\ne0.
\tag{20}
\]

For the actual rigid tilt \(a=e^{i\epsilon}\), \(\epsilon\downarrow0\), equation (16) gives

\[
\boxed{\quad
\operatorname{Re}[\mathcal E_\delta(e^{i\epsilon})-S_\delta]
=\operatorname{Re}\kappa_\delta\,\epsilon^3
+O\!\left(\epsilon^4[1+|\log\epsilon|]\right)>0
\quad}
\tag{21}
\]

for all sufficiently small positive \(\epsilon\), uniformly in \(\delta\). The positive tilt selects the stationary contact prescription, but its one-parameter approach is an ascent of the real action.

The same identity gives the sharper integrated force cancellation

\[
\begin{aligned}
\mathcal E_\delta'(a)
&=\frac12\iint T(x)T(y)(x-y)
F_\delta(a(x-y))\,dx\,dy\\
&=3i\kappa_\delta(a-1)^2
+O\!\left(|a-1|^3[1+|\log|a-1||]\right).
\end{aligned}
\tag{22}
\]

The diagonal integral is understood by the same integrable limiting prescription as (5); the factor \(x-y\) cancels the diagonal force pole. This is a dilation-weighted force, not a bound on the maximum individual force. It is consistent with the weaker uniform force estimate in the boundary-force theorem.

The moment coordinates explain why the quadratic value vanishes without a Hessian kernel. For the dilated measure, let

\[
P_m(a)=\int e^{2\pi imr}\,d\mu_a(r)
=\left[\frac{\sin(\pi ma)}{\pi ma}\right]^2,
\qquad
L_m(a)=\int r e^{2\pi imr}\,d\mu_a(r)
=\frac1{2\pi i}\partial_mP_m(a).
\tag{23}
\]

For every fixed nonzero integer \(m\),

\[
P_m(1+t)=t^2+O_m(t^3),\qquad
L_m(1+t)=\frac{t}{\pi im}+O_m(t^2).
\tag{24}
\]

Thus the first-order folded mass variation vanishes, while the lift-weighted folded variation is nonzero. Its real-coordinate representative on \(0<x<1\) is \((2x-1)\,dx\), whose \(m\)-th Fourier coefficient is \(1/(\pi im)\). The exact folded quadratic form has a zero lift-lift block and an invertible mixed block, as proved in [the completed folded-action calculation](finite-beta-complex-folded-action-27.md). This dilation tangent is therefore a concrete isotropic direction. The mode orders in (24) also explain why the affine source first enters at cubic order, through \(2C_mP_mL_m\), while the periodic source \(V_mP_m^2\) starts at fourth order.

More generally, for fixed \(0<\varphi<\pi\), the leading real variation along \(t=\epsilon e^{i\varphi}\) is
\(\operatorname{Re}(i\kappa_\delta e^{3i\varphi})\epsilon^3\). The upper half-plane contains both ascent and descent directions for this specified family. The action variation becomes order one after multiplication by \(N^2\) at dilation scale \(N^{-2/3}\), but this observation alone is not an Airy reduction: coupling to all other density directions has not been eliminated.

## Reproduction and scope

The [arithmetic program](finite-beta-triangular-dilation-action-40.py) verifies the exact spline transform and the cancellations through cubic order symbolically. Its [saved result](finite-beta-triangular-dilation-action-40.json) also evaluates the complete-source formula with forty modes at ninety-digit working precision. At \(\delta=0\), it gives
\(\kappa_0\approx1.04720499605+0.00145137935i\); at \(\delta=\beta/4\), it gives
\(\kappa_{\beta/4}\approx1.04777012831+0.00038132796i\). These decimals are diagnostics, while (19) is the rigorous uniform sign estimate and (13) controls the discarded mode tail.

Reproduce the saved calculation with

    uv run --with sympy --with mpmath python research/n4-sym-index-dressed-entropy/work/finite-beta-triangular-dilation-action-40.py --output <certificate.json>

The [completed folded density Hessian](finite-beta-complex-folded-action-27.md) concerns a different question: it has nondegenerate complex Fourier blocks after mass and trace are fixed. Vanishing of the quadratic form on the single dilation direction does not contradict that theorem or prove a Hessian zero mode. Likewise, (21) does not construct a physical cycle through a triangle of fixed nonzero tilt; the all-rank physical graph construction has additional endpoint and periodicity constraints. The remaining obligations are a justified local cycle, its coupling to the other fluctuation directions, and control of the complementary signed integral and coefficient window.
