# Quartic action after finite Fourier relaxation

Date: 2026-10-25. The projected stationary family of [the relaxed cubic calculation](finite-beta-relaxed-triangular-dilation-42.md) has an explicit second density response and an exact regular quartic coefficient. The fourth-order logarithm retains coefficient one. The regular coefficient grows as \(\log M\), while every complete-source contribution to it is an exponentially small complementary mode tail.

The second response is essential: in the bare model its Schur correction supplies the entire change in the regular quartic coefficient. A separate, deliberately narrow joint estimate proves that ascent persists when the positive tilt is at most a constant times \(M^{-3}\). It does not settle the endpoint-layer regime \(M|t|\asymp1\), a full continuum stationary measure at nonzero tilt, or a physical integration cycle. The new derivation awaits separate independent review.

## Expansion

Use exactly the full physical kernel, regulator interval, density section, and projected stationary family of [the cubic theorem](finite-beta-relaxed-triangular-dilation-42.md). In particular,

\[
\ell_m=C_m-\frac1m,
\qquad
E_m=V_m-\frac1m-\frac{i}{2\pi m^2},
\qquad 0\le\delta\le\beta/4,
\tag{1}
\]

where \(C_m,V_m\) are the complete source coefficients. Let

\[
H_M=\sum_{j=1}^M\frac1j,
\qquad H_M^{(2)}=\sum_{j=1}^M\frac1{j^2},
\qquad
T_{m,M}=H_{m+M}-H_{m-M-1}\quad(m>M),
\tag{2}
\]

with \(H_0=H_0^{(2)}=0\). The symbol \(T_{m,M}\) is a finite harmonic interval, not the triangular density.

For every fixed cutoff \(M\ge1\), the reduced action satisfies

\[
\boxed{\begin{aligned}
\mathcal E^{\rm rel}_{M,\delta}(1+t)-S_\delta
={}&i\kappa_{M,\delta}t^3
+t^4\bigl[\log(-2\pi it)+d_{M,\delta}\bigr]\\
&+O_M\!\left(|t|^5[1+|\log|t||]\right),
\qquad \operatorname{Im}t>0,\\
\kappa_{M,\delta}
={}&-\frac2\pi\sum_{m>M}\frac{\ell_m}{m},\\
d_{M,\delta}
={}&-\frac{25}{12}+\frac43\log2-\frac{3\pi i}{4}
+H_M-\frac{7i}{2\pi}H_M^{(2)}\\
&+\sum_{m>M}V_m
+\frac{8i}{\pi}\sum_{m>M}C_mT_{m,M}.
\end{aligned}}
\tag{3}
\]

The logarithm has the same branch as the rigid dilation calculation. All sums in the last line are normally convergent, uniformly in the original regulator interval. The convention \(M=0\) gives \(T_{m,0}=1/m\) and recovers [the rigid quartic coefficient](finite-beta-triangular-dilation-action-40.md).

## Second response

Write the stationary reflected coordinates as

\[
A_m^*(t)=t^2 A_{2,m}+O_M(t^3),
\qquad
D_m^*(t)=\frac{2t}{\pi m}+t^2D_{2,m}+O_M(t^3).
\tag{4}
\]

The nonreflected coordinates vanish by the uniqueness and reflection argument in the cubic note. The second response is

\[
\boxed{\quad
A_{2,m}=2,
\qquad
D_{2,m}=\frac{2}{\pi m}
-\frac4\pi\bigl(H_{M+m}-H_{M-m}\bigr),
\qquad 1\le m\le M.
\quad}
\tag{5}
\]

Both jets in (4)–(5) are independent of the modular source. Their derivation retains that source in the invertible mixed Hessian.

Here is a distribution calculation of the second jet, used only against smooth finite section tangents. It can equivalently be obtained by differentiating the explicit characteristic functions below. Let \(D\mu=-(s\mu)'\) be the dilation generator, and set

\[
\nu_0(x)=2x-1,
\qquad
\nu_M(x)=\sum_{m=1}^M\frac{2}{\pi m}\sin2\pi mx.
\tag{6}
\]

Let \(\eta_1\) be the physical density tangent with folded mass zero and folded lift \(\nu_M\). Before adding the second section response, the second physical density jet is

\[
R_2=D\eta_1+\frac12D(D-1)T.
\tag{7}
\]

Its folded components are

\[
\boxed{\quad
f_{R_2}=\delta_0-1-\nu_M',
\qquad
\nu_{R_2}=-2\nu_0-\nu_M-\nu_0\nu_M'.
\quad}
\tag{8}
\]

The periodic delta in the first expression comes from the two moving outer endpoints. Their lift-weighted contributions cancel by reflection. Formula (8) follows by differentiating the two branch formulas; for a tangent \(\eta\) vanishing at the endpoints, its first folded mass derivative is
\(f_{D\eta}=-\nu_\eta'\). The second triangle derivative has interior density \(1-3|s|\) and endpoint atoms \((\delta_{-1}+\delta_1)/2\), giving the remaining terms in (8).

The first physical density jet has folded mass zero and lift
\(\nu_{>M}=\nu_0+\nu_M\). When the section gradient is expanded to order \(t^2\), its additional term is the Hessian pairing of this first jet with \(D\eta\). That pairing vanishes: the folded mass of \(D\eta\) is \(-\nu_\eta'\), whose Fourier support is at most \(M\), while \(\nu_{>M}\) has only higher modes. Consequently the second-order stationarity condition removes both low folded components of \(R_2\). The nonzero mixed coefficients \(\ell_m\) make this removal unique.

For \(1\le m\le M\), the cosine coefficient of \(f_{R_2}\) is \(-2\). The sine coefficient of \(\nu_{R_2}\) is

\[
\frac4\pi\bigl(H_{M+m}-H_{M-m}\bigr)-\frac2{\pi m}.
\tag{9}
\]

For example, multiply the sine series of \(\nu_0\) by the finite cosine sum \(\nu_M'=4\sum_{j\le M}\cos2\pi jx\). The required coefficient uses

\[
\sum_{j=1}^M
\left(\frac1{m+j}+\frac{\mathbf1_{j\ne m}}{m-j}\right)
=H_{M+m}-H_{M-m}-\frac1m.
\tag{10}
\]

Negating these low coefficients proves (5). The delta in (8) has not been paired with itself; that singular self-pairing will instead be evaluated by the convergent compression formula.

## Exact compression sum

Take a real compression \(t<0\), close to zero, and put \(a=1+t\). Let \(\theta^{[2]}(t)=t\theta_1+t^2\theta_2\), with the two jets above, and let
\(\Phi_t(\xi)=\int e^{2\pi i\xi s}\mu_{\theta^{[2]}(t)}(s)\,ds\).
The exact finite expression is

\[
\begin{aligned}
\Phi_t(\xi)={}&P_0(\xi)
+\frac12\sum_{j=1}^M A_j(t)
\bigl[P_0(\xi+j)+P_0(\xi-j)\bigr]\\
&+\sum_{j=1}^M D_j(t)
\frac{2j\sin^2\pi\xi}{\pi(j^2-\xi^2)},
\qquad
P_0(\xi)=\left(\frac{\sin\pi\xi}{\pi\xi}\right)^2,
\end{aligned}
\tag{11}
\]

with removable values at \(\xi=\pm j\). For the compressed measure, define

\[
P_m(t)=\Phi_t(ma),
\qquad
L_m(t)=\frac{a}{2\pi i}\Phi_t'(ma).
\tag{12}
\]

These are its ordinary and physical lift-weighted Fourier moments. Since the compressed support lies in \([-1,1]\), the complete folded identity applies exactly:

\[
\boxed{\quad
\mathcal E_{M,\delta}(a,\theta^{[2]}(t))-S_\delta
=\sum_{m\ge1}
\bigl[E_mP_m(t)^2+2\ell_mP_m(t)L_m(t)\bigr].
\quad}
\tag{13}
\]

The series converges at every fixed negative \(t\). This calculation keeps the moving endpoint layer before evaluating its singular logarithmic interaction.

For a fixed integer \(m>M\), expansion of (11) gives

\[
\begin{aligned}
P_m(t)&=t^2-2mT_{m,M}t^3+O_{m,M}(t^4),\\
L_m(t)&=-\frac{it}{\pi m}
+\frac{2i}{\pi}T_{m,M}t^2+O_{m,M}(t^3).
\end{aligned}
\tag{14}
\]

For \(m\le M\), both moments are \(O_M(t^3)\). The first of these vanishings is exactly the low mass cancellation in (8); the second uses the lift response (5). Hence the formal quartic contribution from each retained tail mode is

\[
E_m+\frac{8i}{\pi}\ell_mT_{m,M}.
\tag{15}
\]

Its \(-1/m\) part is not summable and must not be evaluated separately. Subtracting the already evaluated rigid action makes the coefficient difference well-defined:

\[
\boxed{\begin{aligned}
d_{M,\delta}-d_{0,\delta}
={}&-\sum_{m=1}^M
\left(E_m+\frac{8i\ell_m}{\pi m}\right)\\
&+\frac{8i}{\pi}\sum_{m>M}
\ell_m\left(T_{m,M}-\frac1m\right).
\end{aligned}}
\tag{16}
\]

The final series converges absolutely because, at fixed \(M\),
\(T_{m,M}=(2M+1)/m+O_M(m^{-3})\).

Here is justification of the coefficient subtraction, including the unbounded Fourier tail. For \(m>2M\) and \(a\) close to one on the compression side, (11) has the form

\[
\Phi_t(\xi)=P_0(\xi)R_t(\xi),
\qquad
R_t(\xi)=1+O_M(t),
\qquad
\partial_\xi R_t(\xi)=O_M(|t|\xi^{-3}),
\quad \xi=ma.
\tag{17}
\]

All denominators \(\xi^2-j^2\) are uniformly separated there. Moreover,

\[
|P_0(ma)|\le C\min\{t^2,m^{-2}\},
\qquad
|P_0'(ma)|\le C\min\{|t|/m,m^{-2}\}.
\tag{18}
\]

The mass-mass difference, divided by \(t^4\), is therefore
\(O_M(|t|(1+|\log|t||))\) after summation. It tends to zero. For the mixed difference, use

\[
\Phi_t\Phi_t'-P_0P_0'
=(R_t^2-1)P_0P_0'+R_tR_t'P_0^2.
\tag{19}
\]

After multiplication by \(\ell_m\) and division by \(t^4\), (17)–(18) bound this by \(C_M/m^2\), both below and above \(m=1/|t|\). Dominated convergence now gives the tail in (16). The remaining finitely many modes are expanded directly. The complete modular terms obey stronger geometric bounds. Thus no cutoff-dependent logarithmic counterterm has been lost.

## Quartic coefficient and Schur correction

The harmonic identity needed to simplify (16) is

\[
\boxed{\quad
\sum_{j=1}^M
\frac{H_{M+j}-H_{M-j}}j
=\frac32H_M^{(2)}.
\quad}
\tag{20}
\]

It follows by subtraction at consecutive cutoffs. The difference of the left sides at \(M\) and \(M-1\) is

\[
-\sum_{j=1}^{M-1}\frac2{M^2-j^2}
+\frac{H_{2M}}M
=\frac3{2M^2},
\tag{21}
\]

and both sides vanish at \(M=0\). Reordering an absolutely convergent positive series then gives

\[
\begin{aligned}
\sum_{m>M}\frac{T_{m,M}}m
&=\zeta(2)-H_M^{(2)}
+\sum_{j=1}^M\frac{H_{M+j}-H_{M-j}}j\\
&=\zeta(2)+\frac12H_M^{(2)}.
\end{aligned}
\tag{22}
\]

Substitution of (1), (22), and the known rigid coefficient into (16) yields exactly (3). In particular, the low source coefficients cancel: the surviving modular terms are precisely the two tails in (3).

To identify the role of the second response, let \(r_2\) be the coefficient of \(t^2\) in the section gradient along the first-jet path \(\theta=t\theta_1\). Then
\(\theta_2=-H_M(1)^{-1}r_2\). Completing the exact quadratic function of the section coordinates changes its regular quartic coefficient by

\[
-\frac12r_2^{\mathsf T}H_M(1)^{-1}r_2
=-q_M(\theta_2),
\quad
q_M(\theta_2)
=\sum_{m=1}^M\bigl[E_m+i\ell_mD_{2,m}\bigr].
\tag{23}
\]

In the bare case, (5) and (20) give

\[
q_M^{\rm bare}(\theta_2)
=-H_M+\frac{7i}{2\pi}H_M^{(2)}.
\tag{24}
\]

Thus the bare first-jet path has the same regular quartic coefficient as the rigid path; the entire change
\(H_M-7iH_M^{(2)}/(2\pi)\) comes from the second-response Schur correction. Omitting that correction would give the wrong reduced quartic coefficient.

The trial path \(\theta^{[2]}\) has residual gradient \(O_M(t^3)\). Its action differs from the exact projected stationary action by \(O_M(t^6)\), again by exact quadratic completion. Therefore (16) computes the reduced coefficient, not merely a coefficient along a selected density path.

The upper-half-plane expansion follows by the same local contact calculation as in the cubic note, now carried one order further. Each finite section density is continuous, vanishes at the outer endpoints, and is piecewise analytic. Its pair convolution is \(C^2\), with piecewise analytic third derivative. Local integration against a logarithmic contact therefore first produces a \(t^4\log t\) term. The coordinate-dependent coefficients \(g_M,H_M\) have no earlier logarithm; since \(g_M=O_M(t)\), the stationary subtraction \(-g_M^{\mathsf T}H_M^{-1}g_M/2\) cannot change the coefficient of \(t^4\log t\). Subtraction of one additional local Taylor term gives the remainder in (3). The real-compression calculation fixes its regular coefficient on the specified branch.

## Cutoff dependence

The modular part of \(d_{M,\delta}\) is uniformly bounded by

\[
\left|d_{M,\delta}-d_M^{\rm bare}\right|
\le
\frac{\frac{33}{10}+\frac8\pi\frac{51}{50}H_{2M+1}}
{(M+1)(1-1/400)}\,400^{-(M+1)}.
\tag{25}
\]

Indeed \(T_{m,M}\le H_{2M+1}\) for \(m>M\), and the complete coefficient bounds are
\(|C_m|\le51\,400^{-m}/(50m)\) and
\(|V_m|\le33\,400^{-m}/(10m)\).
Consequently

\[
\boxed{\quad
d_{M,\delta}
=\log M+\gamma-\frac{25}{12}+\frac43\log2
-\frac{4\pi i}{3}+O(M^{-1}),
\quad}
\tag{26}
\]

uniformly in the physical regulator interval. More precisely, the algebraic first correction is
\((1/2+7i/(2\pi))/M\), while the source correction is exponentially small.

The combination controlling the real quartic term at a positive tilt is therefore \(\log(M\epsilon)\) plus a bounded constant. Its comparison with the cubic scale \(\epsilon^3/M\) requires a joint cutoff/tilt estimate; the fixed-cutoff expansion alone does not justify taking \(M\epsilon\) fixed.

## A controlled joint regime

There are constants \(c,C>0\), independent of \(M\) and \(\delta\), such that the exact projected stationary family exists for

\[
0<|t|\le cM^{-3},\qquad \operatorname{Im}t>0,
\tag{27}
\]

and the remainder in (3) obeys the coarse bound

\[
\boxed{\quad
|\mathcal R_{M,\delta}(t)|
\le CM^4|t|^5(1+|\log|t||).
\quad}
\tag{28}
\]

The powers in this estimate can be obtained directly, as follows. Use Euclidean orthonormal coordinates on the reflected section. If \(q\) is a unit coordinate density, extended by zero outside \([-1,1]\), trigonometric differentiation gives

\[
\|q\|_2\le C,\quad \|q'\|_2\le CM,\quad
\|q'\|_\infty\le CM^{3/2},\quad
\|q''\|_\infty\le CM^{5/2},\quad
\|D_s^2q\|_{\rm TV}\le CM^2.
\tag{29}
\]

The derivatives in the first four norms are piecewise derivatives. The final distributional derivative includes the finitely many derivative jumps; the density itself is continuous and vanishes at the outer endpoints. The triangle has \(D_s^2T=\delta_{-1}-2\delta_0+\delta_1\).

For a pair convolution \(B\), differentiation of its dilated kernel integral can be written as

\[
\partial_a^k\int B(s)K_\delta(as)\,ds
=(-1)^ka^{-k}\int
D_s^k[s^kB(s)]\,K_\delta(as)\,ds.
\tag{30}
\]

The distributional derivative retains every endpoint term. At the diagonal, the factor \(s^k\) removes a potential point-supported ambiguity. The logarithmic kernel has a uniform local \(L^1\) bound. Its value at a nonzero contact atom is bounded by \(C(1+|\log|t||)\). The complete modular part has uniform bounded derivatives in the common strip.

For Hessian entries, the convolutions
\(q'*q\), \(q'*q'\), and \((D_s^2q)*q'\), together with (29), give the operator bounds

\[
\|H_M'\|\le CM,
\qquad \|H_M''\|\le CM^2,
\qquad \|H_M'''\|\le CM^4.
\tag{31}
\]

For gradient entries, use \((D_s^2T)*q'\) and \((D_s^2T)*(D_s^2q)\). The latter consists of a bounded density and finitely many contact atoms. This gives

\[
\|g_M'''\|\le CM^{3/2},
\qquad
\|g_M''''\|\le CM^{5/2}(1+|\log|t||).
\tag{32}
\]

These are operator bounds obtained by applying the convolution estimates to arbitrary unit coordinate vectors, so no additional matrix-dimension factor is needed. The first bound in (31), together with \(\|H_M(1)^{-1}\|\le14M\) from [the constrained Hessian theorem](finite-beta-fixed-population-folded-hessian-41.md), gives \(\|H_M(1+t)^{-1}\|\le CM\) on (27).

Finally, (5) implies

\[
\|\theta_1\|\le C,
\qquad \|\theta_2\|\le C\sqrt M.
\tag{33}
\]

For the second inequality, bound
\(H_{M+m}-H_{M-m}\) by
\(C[1+\log(M/(M-m+1))]\), whose squares sum to \(O(M)\).
Taylor expansion of the exact quadratic expression
\(\mathcal E_\delta+g_M^{\mathsf T}\theta+\theta^{\mathsf T}H_M\theta/2\)
at \(\theta^{[2]}\), using (31)–(33), leaves at most the bound in (28). Its residual gradient is \(O(M^2|t|^3)\): the leading terms are \(g_3+H_1\theta_2+H_2\theta_1\), and (27) absorbs the higher terms. Exact quadratic completion changes the trial action by at most \(CM^5|t|^6\), which is also within (28). This proves both existence of the projected stationary family and the stated uniform remainder, without a nonlinear density-space iteration.

For \(a=e^{i\epsilon}\), (3), (26), (28), and
\(\kappa_{M,\delta}=2/(\pi M)+O(M^{-2})\) now imply

\[
\boxed{\quad
\operatorname{Re}\left[
\mathcal E^{\rm rel}_{M,\delta}(e^{i\epsilon})-S_\delta
\right]
=\frac{2\epsilon^3}{\pi M}[1+o(1)]>0
\quad}
\tag{34}
\]

as \(M\to\infty\), uniformly for \(0<\epsilon\le c'M^{-3}\) and the original regulator interval. The quartic-to-cubic ratio is at most \(CM\epsilon(1+|\log(M\epsilon)|)\), and the remainder-to-cubic ratio is at most \(CM^5\epsilon^2(1+|\log\epsilon|)\); both tend to zero throughout this regime.

This narrow result does not control \(M\epsilon\asymp1\). That regime retains a finite endpoint layer and can receive contributions from every order of the relaxed action. The exact quartic coefficient identifies its first logarithmic dependence but does not determine its limiting sign or supply the physical cycle connection.
