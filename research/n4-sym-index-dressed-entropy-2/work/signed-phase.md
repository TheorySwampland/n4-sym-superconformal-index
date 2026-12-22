# Logarithmic instability cutoff at a scalar boundary

Date: 2026-10-28. Status: analytic reduction with a complete elementary derivation; the coefficient-window proposition remains unresolved. The full entry and authoritative input have been read. No numerical calculation or independent review is used.

## Result

At the rank-dependent scalar radius

\[
x=r_Ne^{i\theta},\qquad r_N=e^{-\tau/N^2},\qquad \tau>0,
\]

with all four transverse quantities bounded by a fixed \(0<t<1\), every mode capable of overcoming the Haar quadratic penalty has index \(m=O(\log N)\), uniformly in all physical phases. The entire scalar source is retained. In particular, this is a cutoff on positive mode energies, not a replacement of the signed index by a finite-mode saddle.

The same cutoff allows the regular source after it to be removed from the integrand with a uniform logarithmic error \(O(N/\log N)\). This proves equality of the corresponding total-variation pressures. It does **not** prove equality of their signed pressures or local coefficient entropies: an explicit two-point example below shows that even a uniformly vanishing multiplicative perturbation can change a signed pressure by a fixed amount.

The reduction therefore isolates a finite, growing set of modes in which a useful signed contour argument must operate. It also gives an explicit phase localization for every unstable mode and an independent finite cutoff at each rational scalar phase.

## Exact physical factorization

Write the original fugacities as \((x,u,v,p)\), with

\[
q=xuv/p,
\qquad
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

The exact letter is

\[
f_m=1-(1-x^m)K_m=x^m+g_m,
\qquad
g_m=(1-x^m)(1-K_m).
\tag{1}
\]

Assume

\[
|u|,|v|,|p|,|q|\le t<1.
\tag{2}
\]

For the balanced scalar contour \(|u|=|v|=|p|=t\), the physical relation gives \(|q|=r_Nt\), so (2) holds without altering the balance condition. Put

\[
\delta_m=\frac{4t^m+2t^{2m}}{(1-t^m)^2},
\qquad
D=\frac6{(1-t)^2},
\qquad
\ell=-\log t.
\]

Direct subtraction in (1) gives

\[
|K_m-1|\le\delta_m\le Dt^m.
\tag{3}
\]

Indeed, the numerator of \(K_m-1\) is

\[
p^m+q^m-u^m-v^m+u^mv^m-p^mq^m.
\]

All subsequent estimates retain the dependence of \(K_m\) on the same physical phases; no modewise phase choices are made.

## Positive mode bound

Write \(K_m=A_m+iB_m\) and \(x^m=r^me^{i\phi_m}\), where \(r\le1\). If \(\delta_m<1\), then

\[
A_m\ge1-\delta_m>0,
\qquad
|K_m|-A_m
=\frac{B_m^2}{|K_m|+A_m}
\le\frac{\delta_m^2}{2(1-\delta_m)}.
\tag{4}
\]

Consequently

\[
\begin{aligned}
\operatorname{Re}(f_m-1)
&=r^m\operatorname{Re}(e^{i\phi_m}K_m)-A_m\\
&\le-(1-r^m)(1-\delta_m)
+r^m\frac{\delta_m^2}{2(1-\delta_m)}.
\end{aligned}
\tag{5}
\]

The excess is quadratic in the regular-source tail. In particular, whenever \(\delta_m\le1/2\),

\[
[\operatorname{Re}(f_m-1)]_+\le\delta_m^2\le D^2t^{2m}.
\tag{6}
\]

Thus, for any probability measure \(\rho\) on the eigenvalue circle and any \(M\) satisfying \(Dt^M\le1/2\),

\[
\sum_{m\ge M}
\frac{[\operatorname{Re}(f_m-1)]_+}{m}
|\widehat\rho_m|^2
\le\frac{D^2t^{2M}}{M(1-t^2)}.
\tag{7}
\]

This is an upper bound on the positive tail of the full common-measure energy. It does not remove the negative scalar tail or require that it converge. The exact negative term remains available, including for measures of infinite negative energy.

## Rank-dependent cutoff

Define

\[
M_N=
\max\left\{1,
\left\lceil
\frac{\log\left(2D\max\{1,N/\sqrt\tau\}\right)}{\ell}
\right\rceil\right\}.
\tag{8}
\]

For every \(m\ge M_N\),

\[
\delta_m\le\frac12,
\qquad
\delta_m^2\le\frac\tau{4N^2}
\le\frac{e^{\tau m/N^2}-1}{4}.
\]

The middle inequality also holds when \(N/\sqrt\tau<1\), because then \(1/4<\tau/(4N^2)\). Substituting these estimates into (5) yields the strict damping estimate

\[
\boxed{
\operatorname{Re}(f_m-1)
\le-\frac14(1-r_N^m)<0
\qquad(m\ge M_N).
}
\tag{9}
\]

Indeed, (5) is at most

\[
-\frac12(1-r_N^m)+r_N^m\delta_m^2,
\]

and the last summand is at most \((1-r_N^m)/4\). Since \(t,\tau\) are fixed,

\[
M_N=\frac{\log N}{|\log t|}+O_{t,\tau}(1).
\tag{10}
\]

No matter how the four physical phases depend on rank, every positive Haar-shifted mode occurs below this logarithmic cutoff. Modes above it still occur in the exact index and can affect cancellation; (9) describes only their real energy.

## Instability phase localization

At the scalar boundary \(r=1\), let \(T_m=\tan(\phi_m/2)\), taking the representative \(-\pi<\phi_m<\pi\). When \(A_m>0\),

\[
\operatorname{Re}(f_m-1)
=-\frac{2T_m(A_mT_m+B_m)}{1+T_m^2}.
\tag{11}
\]

It is positive exactly when \(T_m\) lies strictly between \(0\) and \(-B_m/A_m\). In particular, positivity requires

\[
\operatorname{dist}(m\theta,2\pi\mathbb Z)
<2\arctan\frac{\delta_m}{1-\delta_m}.
\tag{12}
\]

At an interior scalar radius,

\[
\operatorname{Re}(f_m-1)
=r^m\bigl[A_m(\cos\phi_m-1)-B_m\sin\phi_m\bigr]
-(1-r^m)A_m,
\]

so (12) remains necessary for positivity. The exact sign constraint in (11) uses the actual \(B_m\), which still depends on all physical phases. The symmetric arc cover (12) is only a necessary condition.

For \(\delta_m\le1/2\), the scalar-phase set in (12) is a union of \(m\) arcs with total length at most \(8\delta_m\). Hence all potentially unstable modes \(m\ge M\) occupy a scalar-phase set of total length at most

\[
\frac{8Dt^M}{1-t}.
\tag{13}
\]

This estimate is uniform in the transverse phases and in \(0<r\le1\). It is a statement about angular measure, with no exponential-in-\(N^2\) suppression implied by a fixed \(M\).

For a fixed rational scalar phase \(\theta=2\pi a/d\), modes divisible by \(d\) have \(\phi_m=0\) and satisfy

\[
\operatorname{Re}(f_m-1)=-(1-r^m)A_m\le0
\]

as soon as \(\delta_m<1\). All other modes have \(\operatorname{dist}(m\theta,2\pi\mathbb Z)\ge2\pi/d\). Equation (12) therefore excludes their instability for every sufficiently large \(m\), with a cutoff independent of \(N\), \(r\), and the transverse phases. For example, it suffices to choose \(M\) with

\[
Dt^M<\frac12,
\qquad
2\arctan\frac{Dt^M}{1-Dt^M}<\frac{2\pi}{d}.
\]

The same conclusion holds at any scalar phase whose distance from the \(m\)-th roots has a polynomial lower bound. More generally, (13) and the elementary Borel–Cantelli implication show that almost every scalar phase admits a finite instability cutoff independent of rank. This almost-everywhere conclusion is not uniform enough to discard rank-dependent resonant phase neighborhoods from the coefficient integral.

## Exact source-tail comparison and its limit

Define \(\mathcal I_N^{<M}\) by the original normalized SU Haar integral, replacing only the regular source by its head:

\[
f_m^{<M}=x^m+\mathbf1_{m<M}g_m.
\tag{14}
\]

This notation defines an auxiliary integral. It is not asserted to be the index of another physical theory or the Adams transform of one four-variable letter.

Since \(|\chi_{\mathrm{adj}}(U^m)|\le N^2-1\) and \(|g_m|\le2Dt^m\), the ratio of the exact and auxiliary integrands is \(e^{R_{N,M}(U)}\), with

\[
|R_{N,M}(U)|
\le\eta_{N,M}
:=\frac{2D(N^2-1)t^M}{M(1-t)}.
\tag{15}
\]

The full SU subtraction is included in this bound. At \(M=M_N\),

\[
\eta_{N,M_N}=O_{t,\tau}(N/\log N)=o(N^2).
\tag{16}
\]

Let \(\operatorname{TV}_N\) and \(\operatorname{TV}_N^{<M}\) denote the Haar integrals of the moduli of these two complete integrands. Then

\[
e^{-\eta_{N,M}}\operatorname{TV}_N^{<M}
\le\operatorname{TV}_N
\le e^{\eta_{N,M}}\operatorname{TV}_N^{<M},
\tag{17}
\]

whereas the corresponding signed statement is only

\[
|\mathcal I_N-\mathcal I_N^{<M}|
\le(e^{\eta_{N,M}}-1)\operatorname{TV}_N^{<M}.
\tag{18}
\]

Thus the complete modulus-pressure obstruction reported in the pinned cache is already present in an auxiliary model with \(O(\log N)\) regular modes and the exact scalar reference. Equation (18) does not improve the signed coefficient bound, because it pays the modulus pressure.

The failure of a stronger automatic comparison is genuine for signed integrals. On a two-point space, choose \(H>s\), put \(n=N^2\), and take the two signed weights

\[
w_{1,N}=e^{Hn},\qquad
w_{2,N}=-e^{Hn}+e^{sn}.
\]

Their integral is \(e^{sn}\). Multiply only the second weight by \(1+e^{-N}\). The new integral is

\[
e^{sn}+e^{-N}(-e^{Hn}+e^{sn}),
\]

whose absolute value has rate \(H\). The multiplicative perturbation tends uniformly to one and its logarithm is \(O(e^{-N})\), yet the signed rate changes from \(s\) to \(H\). Reversing the perturbation reverses the rate change. This example is not the physical index; it rules out deriving signed-tail stability from (15) alone.

## Holomorphic contour control

The source-tail estimate also holds on complex eigenvalue contours. Write the eigenvalues as \(z_i=e^{i\varphi_i}\), with

\[
|\operatorname{Im}(\varphi_i-\varphi_j)|\le a<\ell
\qquad\text{for all }i,j.
\tag{19}
\]

The exact scalar interaction is retained on both sides of (14), with whatever pole-avoidance prescription the common contour requires. The regular tail itself is holomorphic on (19), because \(te^a<1\). Its character bound is

\[
\left|\sum_{i,j}(z_i/z_j)^m-1\right|
\le N^2e^{am}+1.
\]

Thus (15) extends to

\[
|R_{N,M}|
\le\frac{2D(N^2+1)(te^a)^M}{M(1-te^a)}.
\tag{20}
\]

At the same logarithmic cutoff (8), this is

\[
O_{t,\tau,a}\left(\frac{N^{1+a/\ell}}{\log N}\right)
=o(N^2).
\tag{21}
\]

There is a corresponding normalized \(C^k\) statement for every fixed \(k\). Differentiate in any \(k\) particle directions whose coordinate sup norms are at most one. Each derivative of a pair exponential costs at most \(2m\). The resulting bound is a constant times

\[
N^2\sum_{m\ge M}m^{k-1}(te^a)^m.
\]

For \(k=0\), the right side is interpreted with \(m^{-1}\) as in (20). For \(k\ge1\), it is at most

\[
C_{k,t,a}N^2 M^{k-1}(te^a)^M.
\]

After division by \(N^2\) and insertion of \(M_N\), all of these errors tend to zero, at rate bounded by a constant times

\[
N^{-1+a/\ell}(\log N)^{k-1}
\quad(k\ge1).
\tag{22}
\]

This permits a prospective contour construction to treat the full regular tail as a uniformly small perturbation of the normalized action and its fixed-order derivatives on any tube strictly inside (19). It does not prove that an auxiliary saddle remains contributing, that its inverse Hessian is uniformly bounded, or that its period is not canceled by another part of the original cycle. Those are separate conditions for turning action control into a signed asymptotic.

## Consequence for continuation

The new finite restriction is precise: at the standard scalar regulator, a real-energy instability needs only \(O(\log N)\) regular modes, and a mode of large index is confined to an exponentially narrow neighborhood of scalar roots. The same head controls the normalized full action in every fixed \(C^k\) norm on a strict transverse analytic contour tube. The full signed contour still has to be controlled inside those regions. A proof based on a truncated regular source must additionally establish a signed remainder estimate, an actual noncancellation estimate, or a comparison of completed coefficient norms. Uniform integrand closeness and unchanged total-variation pressure do not provide that missing step.

The factorization (1) comes directly from the [specified integral](../input/81-n4-sym-index-dressed-entropy.md). The caution about the complete modulus estimator is consistent with the [pinned cache attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/ATTEMPT.md) and its linked report. No prior numerical certificate or independent review has been rerun.
