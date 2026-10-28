# Completed center homotopy and a subgravity endpoint

Date: 2026-10-28. Eleventh analytic batch. Status: an exact center homotopy completes the known above-gravity filtered contribution to a different filtered current whose original four-charge coefficient ceiling is below half of gravity at both small targets. The complete homotopy difference itself has the same above-gravity local rate as the original filtered contribution. The exact remaining current has filter \(1-\Phi_N(0)\); its signed rate is unestimated. This is a quantitative completed cancellation, not a full-index lower bound or counterexample. The new derivation awaits independent review.

The unit entry, [evaluated gauge period](../work/gauge-completed-period.md), and [complex gauge neighborhood](../work/complex-gauge-neighborhood.md) were read in full. The Markdown style skill is used. No numerical scan, independent review of an unchanged proof, report edit, or commit is performed.

## Result

Write

\[
\alpha_B=(1,B,B,0),\qquad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad
S_{544/3375}=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

Fix a sufficiently large \(M\ge2\), and then a sufficiently large fixed \(\Lambda\), as specified below. Let \(\Phi_N(1)\) be the all-mode analytic filter of the evaluated gauge-period theorem. There are exact original signed coefficient arrays

\[
c_N=c_N^1+d_N+r_N,
\qquad
c_N^1+d_N=c_N^0,
\tag{2}
\]

with the following original-order local rates:

\[
\boxed{
s_-^{\,1}(\alpha_B)=s_+^{\,1}(\alpha_B)
=s_-^{\,d}(\alpha_B)=s_+^{\,d}(\alpha_B)
=\mathfrak A_{M,\Lambda}>S_B+\frac B{40},}
\tag{3}
\]
\[
\boxed{
s_+^{\,0}(\alpha_B)
\le h_{M,B}:=\frac{1+2B}{10M}
<\frac{S_B}{2}.}
\tag{4}
\]

Thus the complete sum of the two evaluated high-rate currents in (3) loses at least

\[
\boxed{
\mathfrak A_{M,\Lambda}-h_{M,B}
>\frac{S_B}{2}+\frac B{40}}
\tag{5}
\]

in the original local exponential rate. Every integer rank is retained before the charge window shrinks. The absolute value is taken after the signed coefficient of each current has been extracted.

The exact remaining current is

\[
\boxed{
R_N(X)=\int_{SU(N)}(1-\Phi_N(0;U))e^{S_N(X,U)}\,dU.}
\tag{6}
\]

Its filter is positive and at most one on the unitary cycle. Its signed coefficient rate is not evaluated here. Since (4) is strictly below gravity, the original target equality at either point is equivalent to the same equality for \(r_N\).

## Exact center family

Keep the complete physical source

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\left(p_m(U)p_{-m}(U)-1\right),
\qquad q=xuv/p,
\tag{7}
\]

where the physical \(q\) is substituted before evaluating the letter. Let \(z_m\) be the real moments of the positive analytic density in the gauge-period theorem, and put

\[
a_m=\Lambda\mathfrak q^m,
\qquad \mathfrak q=e^{-1/(20M)}.
\]

For complex \(t\), define

\[
\Phi_N(t;U)=\int_0^{2\pi}
\exp\left[
-\sum_{m\ge1}\frac{a_m}{m}
\left(p_m-Nt z_me^{im\psi}\right)
\left(p_{-m}-Nt z_me^{-im\psi}\right)
\right]\frac{d\psi}{2\pi},
\tag{8}
\]
\[
I_N(t;X)=\int_{SU(N)}\Phi_N(t;U)e^{S_N(X,U)}\,dU.
\tag{9}
\]

For complex \(t\), both center coordinates in (8) are multiplied by \(t\); the second one is not multiplied by \(\bar t\). This convention makes the family entire in \(t\). On every compact \(t\)-set the mode sum converges uniformly because the source and filter sequences decay geometrically, while \(|p_m|\le N\) on the original unitary cycle. Differentiation, the rotation integral, and the gauge integral therefore commute at each finite rank.

For real \(0\le t\le1\), \(0<\Phi_N(t;U)\le1\), and the center density is

\[
\rho_t=(1-t)\,1+t\rho,
\qquad \rho_t\ge\min(1,\inf\rho)>0.
\tag{10}
\]

The endpoint \(t=0\) is particularly simple:

\[
\boxed{
\Phi_N(0;U)=
\exp\left[-\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2\right].}
\tag{11}
\]

Define the exact marked insertion

\[
\begin{aligned}
\dot\Phi_N(t;U)
={}&N\int_0^{2\pi}
\left[\sum_{m\ge1}\frac{a_mz_m}{m}
\left(e^{-im\psi}p_m+e^{im\psi}p_{-m}-2Nt z_m\right)\right]\\
&\qquad\times
\exp\left[-\sum_{m\ge1}\frac{a_m}{m}
\left(p_m-Nt z_me^{im\psi}\right)
\left(p_{-m}-Nt z_me^{-im\psi}\right)\right]
\frac{d\psi}{2\pi}.
\end{aligned}
\tag{12}
\]

The completed center current is

\[
\boxed{
D_N(X):=-\int_0^1\!\!dt\int_{SU(N)}
\dot\Phi_N(t;U)e^{S_N(X,U)}\,dU
=I_N(0;X)-I_N(1;X).}
\tag{13}
\]

This is a signed marked current; its filter \(\Phi_N(0)-\Phi_N(1)\) need not have a fixed sign. It is an exact part of the original complementary current through

\[
\boxed{
1-\Phi_N(1)
=\left(\Phi_N(0)-\Phi_N(1)\right)
+\left(1-\Phi_N(0)\right).}
\tag{14}
\]

No claim that the first term in (14) is a positive state subspace is made.

There is also a complete holomorphic center-cycle representation. For any positively oriented closed contour \(\Gamma_t\) enclosing \(0\) and \(1\), and passing through neither point,

\[
\boxed{
D_N(X)=-\frac1{2\pi i}\oint_{\Gamma_t}
\frac{I_N(t;X)}{t(t-1)}\,dt.}
\tag{15}
\]

The residues are \(I_N(1)\) and \(-I_N(0)\). All of the contour, including both residues, is present. Formula (15) is exact because the center family is entire; it does not require extending the Gaussian asymptotic to arbitrary complex centers. There are no auxiliary center poles other than the two displayed rational ones. No original gauge or scalar contour is moved, so no scalar contact term is removed.

## Uniform real-center amplitude

The existing strong-filter proof extends uniformly over the real segment \(0\le t\le1\). The only center data entering its estimates are a common strict density lower bound, a common analytic moment bound, and bounds on the quadratic auxiliary shift. Equation (10) gives the first; \(|t z_m|\le|z_m|\) gives the second. In the source proof the shift cost and its controlling constant are quadratic in the center moments, and the auxiliary means are linear in those moments, so their bounds are uniform as well. Compactness then permits the same fixed head, annulus, and large-\(\Lambda\) choices for the entire segment.

Consequently, on a fixed holomorphic neighborhood of the complete original witness torus,

\[
\boxed{
I_N(t;X)=G_\Lambda(X)
e^{N^2t^2\mathcal P_\Lambda(X)}
\left[1+O(e^{-cN})\right]
\quad(0\le t\le1),}
\tag{16}
\]

uniformly in \(t\), where

\[
G_\Lambda(X)=
\exp\left[-\sum_{m\ge1}\frac{f_m(X)}m\right]
\prod_{m\ge1}(1+a_m-f_m(X))^{-1},
\]
\[
\mathcal P_\Lambda(X)=
\sum_{m\ge1}
\frac{a_m z_m^2(f_m(X)-1)}{m(a_m+1-f_m(X))}.
\tag{17}
\]

The exact SU factor remains in \(G_\Lambda\). Equation (13), rather than an unproved differentiation of the relative error in (16), completes the marked integral. In particular,

\[
D_N(X)=G_\Lambda(X)
\left(1-e^{N^2\mathcal P_\Lambda(X)}\right)
+O\left(e^{-cN}\left(1+e^{N^2\operatorname{Re}\mathcal P_\Lambda(X)}\right)\right).
\tag{18}
\]

The nonzero prefactor and fixed compactness constants can be absorbed in the displayed error. The added-one signed gauge pressure of the completed current is therefore

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log(1+|D_N(X)|)
=\max\{0,\operatorname{Re}\mathcal P_\Lambda(X)\}.}
\tag{19}
\]

At a point where \(\operatorname{Re}\mathcal P_\Lambda>0\), the endpoint \(I_N(0)\) is exponentially smaller, and \(D_N=-I_N(1)(1+o(1))\). On the zero-pressure locus (19) uses the added one and makes no assertion against finite-rank zeros. This signed pressure statement is independent of the later coefficient argument.

## Finite-rank endpoint bound on a second torus

The same fixed filter is evaluated on a different legal four-fugacity torus. Put

\[
r=e^{-1/(10M)},\qquad
|x|=|u|=|v|=r,
\qquad |p|=|q|=r^{3/2}.
\tag{20}
\]

The phases of \(x,u,v,p\) remain independent and \(q=xuv/p\). Every physical radius in (20) is strictly below \(\mathfrak q\).

The exact letter numerator, after physical balance, is

\[
f=\frac{x+u+v-xu-xv-uv-p-q+2xuv}{(1-p)(1-q)}.
\tag{21}
\]

Hence, uniformly on the entire torus,

\[
|f_m(X)|\le C_M r^m,
\qquad C_M=\frac{10}{(1-r^{3/2})^2}.
\tag{22}
\]

Choose the single fixed filter strength after both torus families have been fixed, so that it meets the original amplitude requirements and also

\[
\Lambda\ge2C_M.
\tag{23}
\]

This is compatible with the above-gravity conclusion of the gauge-period theorem, which holds for every sufficiently large fixed \(\Lambda\). Since \(r<\mathfrak q\), (22)–(23) give \(a_m\ge2|f_m|\) in every mode on (20).

Using (11), the endpoint is exactly

\[
I_N(0;X)=e^{-\sum_mf_m/m}
\int_{SU(N)}
\exp\left[\sum_{m\ge1}\frac{f_m-a_m}{m}|p_m(U)|^2\right]dU.
\tag{24}
\]

Every term in the real part of the gauge exponent in (24) is nonpositive. Normalized Haar measure therefore gives the finite-rank bound

\[
\boxed{
\sup_{X\text{ on }(20)}|I_N(0;X)|
\le \exp\left[\sum_{m\ge1}\frac{C_Mr^m}{m}\right]
=(1-r)^{-C_M}.}
\tag{25}
\]

The constant can be large in \(M\), but \(M\) is fixed before the all-rank limit. This estimate includes every mode and the SU subtraction. It requires neither a gauge saddle nor a Gaussian approximation. The established \(z_m=0\) case of (16) also evaluates its amplitude on a sufficiently small holomorphic neighborhood, but that stronger statement is unnecessary for (25).

Let \(c_N^0(a)\) denote the actual four-charge coefficients of (24). Cauchy's formula on the whole torus (20) gives

\[
|c_N^0(a)|\le(1-r)^{-C_M}
\exp\left[
\frac{a_1+a_2+a_3}{10M}+\frac{3a_4}{20M}
\right].
\tag{26}
\]

For \(a/N^2\) in an \(\epsilon\)-window about \(\alpha_B\), the normalized exponent is at most

\[
h_{M,B}+\frac{9\epsilon}{20M}.
\tag{27}
\]

There are only \(O_\epsilon(N^8)\) lattice points in that window. Taking all integer ranks first and then \(\epsilon\downarrow0\) proves (4).

For clarity, the two explicit ceilings are

\[
h_{M,1035/21296}=\frac{11683}{106480M},
\qquad
h_{M,544/3375}=\frac{4463}{33750M}.
\tag{28}
\]

For \(M\ge2\), both are below \(S_B/2\). This follows already from the elementary lower bounds \(\pi>3\), \(\sqrt{2115}>45\), and \(\sqrt2>7/5\); no numerical optimization is used.

## Original coefficient rate of the complete center current

The known gauge-period theorem supplies the coefficient rate of \(I_N(1)\), including the two adjacent scalar offsets that prevent conjugate cancellation through every integer rank. Increasing the fixed \(\Lambda\) to satisfy (23) preserves that theorem and its strict margin in (3).

For a fixed charge window \(W\), write

\[
A_N(W)=\sum_{a\in W}|c_N^1(a)|,\qquad
E_N(W)=\sum_{a\in W}|c_N^0(a)|,\qquad
H_N(W)=\sum_{a\in W}|d_N(a)|.
\]

The exact signed identity (13) gives

\[
A_N(W)-E_N(W)\le H_N(W)\le A_N(W)+E_N(W).
\tag{29}
\]

For all sufficiently small fixed windows, (27) bounds \(E_N\) with an exponent strictly below \(\mathfrak A_{M,\Lambda}\). The known adjacent-offset lower bound for \(A_N\) holds for every sufficiently large integer rank; its coefficient upper bound holds over the complete window. Equation (29) consequently proves the two equalities for \(d_N\) in (3). It does not take an absolute value before gauge integration or combine signed coefficients across different charges.

The subgravity completed sum is exactly \(c_N^1+d_N=c_N^0\). Equations (3)–(4) yield the explicit loss (5).

## Remaining current and target equivalence

Let \(r_N(a)=c_N(a)-c_N^0(a)\), with the exact current (6). The same window triangle inequalities give

\[
\boxed{
\max\{s_\pm(c;\alpha_B),h_{M,B}\}
=\max\{s_\pm(r;\alpha_B),h_{M,B}\}.}
\tag{30}
\]

One can prove (30) first at fixed \(\epsilon\), using the upper error exponent \(h_{M,B}+9\epsilon/(20M)\) from (27), and then take the original shrinking-window limit. It applies separately to the lower and upper all-rank rates. In particular, since \(S_B>h_{M,B}\),

\[
\boxed{
s_-(c;\alpha_B)=s_+(c;\alpha_B)=S_B
\quad\Longleftrightarrow\quad
s_-(r;\alpha_B)=s_+(r;\alpha_B)=S_B.}
\tag{31}
\]

The original complement \(1-\Phi_N(1)\) is therefore completed into an explicitly evaluated signed center difference and the one remaining positive-filter current \(1-\Phi_N(0)\). The latter retains every original gauge configuration and scalar interaction with that weight. Its density boundary, possible contacts under future contour changes, and complex cancellations are not estimated by (25), which controls only the zero-center endpoint.

The quantitative result is the completed cancellation (3)–(5), together with the exact target-equivalent residual (6). The formal center-cycle identity alone would not establish these rates. No estimate of the signed residual at gravity, full-index lower bound, or entropy counterexample is obtained.
