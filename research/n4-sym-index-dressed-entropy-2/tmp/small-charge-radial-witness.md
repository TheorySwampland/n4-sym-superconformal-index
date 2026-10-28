# Local radial obstruction at the small-charge targets

Date: 2026-10-28. Exact analytic helper. The entry was reread in full, together with the sixth continuation, complete phase-tube estimate, gravitational tolerance and angular-radius comparison. No numerical optimization or independent review was performed.

## Scope

Both small-charge tests have an explicit positive eigenvalue density with exact transverse response \((B,B,0)\). At the stated radius its coefficient action is a strict local minimum in all three independent transverse radial directions, and lies strictly above the fixed gravitational entropy. This obstructs the charge-residual estimator and its stationary radial evolution.

The estimator is the finite-rank original-coefficient contour bound in [contour-flow.md](../work/contour-flow.md), with the scalar pole and the complete SU subtraction retained. The target charges and gravitational values are those of [scalar-pressure-tolerance.md](../work/scalar-pressure-tolerance.md).

It is not a lower bound on the completed signed index. A finite outward move of the common transverse radius to \(3/4\), with phases and density fixed, lowers each witness's coefficient action below gravity. Thus general large phase-dependent radial adjustments remain available.

## Full physical phase and radial coordinate

Fix \(0<t<1\) and put
\[
c=\frac{1-it}{1+it},\qquad
x=c^2,\quad u=v=-it,\quad p=q=itc.
\tag{1}
\]
All modes use these physical phases and \(q=xuv/p\). The electric phase sum is \(-\pi\), so this lies in the complement of the tube already removed at \(t=2/9\).

Use independent logarithmic radial coordinates
\[
u\mapsto ue^{-a-b},\quad v\mapsto ve^{-a+b},\quad
p\mapsto pe^{-a-c_r},\quad q\mapsto qe^{-a+c_r}.
\tag{2}
\]
The scalar stays fixed; \(c_r\) is distinct from the phase factor \(c\).

For a measure with real moments \(z_m\), put \(w_m=z_m^2\). Its coefficient action is
\[
\Phi(a,b,c_r)
=-2B\log t+2Ba+
\sum_{m\ge1}\frac{w_m}{m}\operatorname{Re}(f_m(a,b,c_r)-1).
\tag{3}
\]
The Haar term is included. The measures below have exactly finite Fourier support, so no source tail is omitted.

Write \(U=u^m,\ P=p^m,\ X=x^m\), and
\[
A_m=\frac{(1-X)(1-U)^2}{(1-P)^2},\qquad
C_m=\frac{U}{1-U}-\frac{P}{1-P}.
\]
The unshifted energy and electric response are
\[
E=\sum_m\frac{w_m}{m}(-\operatorname{Re}A_m),\qquad
R=\sum_m w_m\operatorname{Re}(A_mC_m).
\tag{4}
\]
The complete response is \((R,R,0)\). Hence \(R=B\) is exactly the stationary equation for (3).

The dependence on \(b,c_r\) is even separately. Define
\[
\begin{aligned}
q_{aa,m}&=\operatorname{Re}\left[
-4A_mC_m^2+2A_m\left(\frac{U}{(1-U)^2}-\frac{P}{(1-P)^2}\right)\right],\\
q_{bb,m}&=\operatorname{Re}\frac{2(1-X)U}{(1-P)^2},\\
q_{cc,m}&=\operatorname{Re}\frac{-2A_mP}{(1-P)^2}.
\end{aligned}
\tag{5}
\]
The complete Hessian is diagonal, with entries \(\sum_m m w_m q_{jj,m}\). These formulas follow by differentiating
\[
f_m-1=-(1-X)
\frac{1-2Ue^{-ma}\cosh(mb)+U^2e^{-2ma}}
{1-2Pe^{-ma}\cosh(mc_r)+P^2e^{-2ma}}.
\tag{6}
\]

## Radius two ninths

Take \(t=2/9,\ B=1035/21296,\ \alpha=(1,B,B,0)\). For mode one,
\[
a_1=\frac{8t^2}{(1-t^2)^2},\qquad
d_1=\frac{8t^2}{(1-t^2)^3},
\]
\[
(q_{aa,1},q_{bb,1},q_{cc,1})
=(2d_1,a_1,(1+t^2)d_1).
\tag{7}
\]
Choose
\[
w_1=\frac{B}{d_1}=\frac{39445}{373248}<\frac19,\qquad
d\rho=\left(1+2\sqrt{w_1}\cos\varphi\right)\frac{d\varphi}{2\pi}.
\tag{8}
\]
This density is greater than \(1/3\); every higher moment vanishes. Its response is \((B,B,0)\), and
\[
E=B(1-t^2)=\frac{805}{17424},
\]
\[
\boxed{\operatorname{Hess}\Phi(0)
=\operatorname{diag}\left(2B,\frac{77B}{81},\frac{85B}{81}\right)>0.}
\tag{9}
\]
The exact phase is
\[
x=\frac{4633-5544i}{7225},\qquad
p=q=\frac8{85}+\frac{154i}{765}.
\]

The target's gravitational entropy is \(S=\pi\sqrt{2115}/968\). The scalar-dressed family satisfies \(S<\pi B\): its derivative with respect to \(2B\) is less than \(\pi/2\), and its entropy vanishes at \(B=0\). Since \(\log(9/2)>\log4>4/3\) and \(\pi<22/7\),
\[
\boxed{\Phi(0)-S>
B\left(\frac83+\frac{77}{81}-\frac{22}{7}\right)
=\frac{269B}{567}>0.}
\tag{10}
\]
This compares with the actual gravitational value, rather than only its sufficient pressure allowance.

## Radius one quarter

Take \(t=1/4,\ B=544/3375,\ \alpha=(1,B,B,0)\). Start with the density \(|1+e^{i\varphi}|^4/6\), relative to \(d\varphi/(2\pi)\). Its nonzero positive moments are \(z_1=2/3,\ z_2=1/6\). Equations (4) give
\[
R=\frac{361202489344}{1336104426375},\qquad
E_0=\frac{59083328}{252333225}.
\tag{11}
\]
Mix with the uniform density by
\[
\sigma^2=\frac BR=\frac{6730007481}{11287577792}<\frac35,
\qquad
d\rho_*=\left(1-\sigma+\sigma\frac{|1+e^{i\varphi}|^4}{6}\right)
\frac{d\varphi}{2\pi}.
\tag{12}
\]
This density is greater than \(1/5\). Its response is \((B,B,0)\), and
\[
E_*=\frac{5539985177}{39682890675},\qquad
\frac{E_*}{B}=\frac{4888222215}{5643788896}>\frac45.
\tag{13}
\]
Its full Hessian is
\[
\boxed{\frac1B\operatorname{Hess}\Phi(0)=
\operatorname{diag}\left(
\frac{125119123148}{62258046259},
\frac{638201055}{705473612},
\frac{274188819377}{249032185036}
\right)
>\operatorname{diag}\left(2,\frac9{10},\frac{11}{10}\right).}
\tag{14}
\]
For exact reproduction, the first-mode tuple
\((a_m,d_m,q_{aa,m},q_{bb,m},q_{cc,m})\) is
\[
\left(\frac{128}{225},\frac{2048}{3375},
\frac{4096}{3375},\frac{128}{225},\frac{2176}{3375}\right),
\]
and the second-mode tuple is
\[
\left(
-\frac{2515456}{1869135},\frac{229646336}{9897069825},
\frac{16382181376}{232911043215},
-\frac{278528}{1869135},
\frac{46525874176}{232911043215}
\right).
\tag{15}
\]
The target has \(S=8\pi\sqrt2/75<\pi B\). Therefore
\[
\boxed{\Phi(0)-S>
B\left(\frac83+\frac45-\frac{22}{7}\right)
=\frac{34B}{105}>0.}
\tag{16}
\]

## Local contour consequence

The squared charge penalty in the established contour bound is zero at both witnesses. The exact path-integrated transverse gradient flow is stationary there. Equations (9), (14) additionally prove that every sufficiently small nonzero radial displacement raises the pointwise coefficient action.

These local minima persist in fixed open phase neighborhoods. The implicit-function theorem supplies nearby charge-matched radial critical points; their Hessians stay positive and their strict gravitational gaps persist. This concerns the radial action. Any full contour estimate must also retain the Jacobian and all other phase and gauge configurations.

At \(x_N=e^{-\tau_N/N^2}x\), with \(\tau_N=o(N)\), the response differs by \(O(\tau_N/N^2+N^{-2})\), including the SU subtraction. The local critical point moves by that order and gives no quadratic-rank action loss. Strict transverse convergence controls every regular mode in this correction.

The gauge imaginary force remains nonzero: its first sine coefficient is \(-2\operatorname{Im}f_1z_1\), with \(\operatorname{Im}f_1=-4t/(1-t^2)\). These are radial minima, not gauge stationary points or signed-index lower bounds.

## A finite radial escape

Keep the phases and density fixed, but change the common transverse modulus:
\[
u=v=-ir,\qquad p=q=irc,\qquad 0<r<1.
\tag{17}
\]
Every intermediate radius stays in the physical chamber. At \(r=3/4\), exact substitution gives
\[
\begin{array}{c|c|c}
\text{original }t&E(r)/B&\text{strict upper bound}\\ \hline
2/9&265245673/128799801&21/10\\
1/4&221052552314436966375/116641455649032056416&19/10
\end{array}
\tag{18}
\]
Since \(-2\log(3/4)<2/3\), the endpoint actions satisfy
\[
\Phi_{2/9}(r)/B<83/30,\qquad
\Phi_{1/4}(r)/B<77/30.
\tag{19}
\]
The actual gravitational values obey
\[
S_{2/9}/B=22\pi\sqrt{2115}/1035>66/23>83/30,
\]
\[
S_{1/4}/B=45\pi\sqrt2/68>189/68>77/30,
\tag{20}
\]
using \(\pi>3,\sqrt{2115}>45,\sqrt2>7/5\). Thus the finite endpoint lowers each witness below gravity despite the initial local minimum.

The common radius can be chosen on the entire transverse Cauchy fiber at the relevant scalar phase, whose exact inner coefficient is radius independent. This calculation does not bound the other measures and phases on that fiber, or an adaptive graph's transition region. The legal finite escape therefore does not prove a global pressure bound, just as the local minimum does not obstruct every radial contour.
