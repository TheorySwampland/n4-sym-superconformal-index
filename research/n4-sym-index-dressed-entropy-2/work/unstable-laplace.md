# Full-source upper pressure and the Laplace contour barrier

Date: 2026-10-28. Status: a new evaluated upper bound and a limitation of the conditional-modulus method, awaiting independent review. The original dressed entropy proposition remains unresolved.

At the physical fifth-root center, the complete signed index has upper pressure strictly below \(7/4\), through all integer ranks on the balanced inward approach. The estimate retains the negative second mode and the complete stable higher-mode source. It remains above the comparison \(P_*=3\pi/(2\sqrt{15})\). Separately, arbitrary curved Laplace contours cannot improve the best real-moment envelope beyond the original modulus variational functional. An explicit degree-three density places that envelope above \(7/5>P_*\).

## Input and parameter

The unit [entry](../ENTRY.md) and [current report](../output/report.md) were read in full. The read-only inputs are the old unit's [complete stable remainder](../../n4-sym-index-dressed-entropy/work/finite-beta-stable-remainder.md) and [oriented scalar contour](../../n4-sym-index-dressed-entropy/work/finite-beta-oriented-contour.md), fixed by the unit input at commit \(\texttt{fa83ee2}\). Their recorded analytic estimates are adopted without rerunning their certificates.

Use the orientation

\[
 \beta=\frac{\pi}{\sqrt{15}},\quad
 \alpha=\frac{2\pi}{5},\quad \zeta=e^{i\alpha},\quad
 p=e^{-\beta-i\pi/5},\quad
 t_\delta=\zeta e^{-\delta},\quad
 v_\delta=p\zeta^2e^{\delta/2}.
 \tag{1}
\]

Thus \(t_\delta v_\delta^2=p^2\), and the physical variables are
\((x,u,v,p)=(t_\delta,v_\delta,v_\delta,p)\), with \(q=p\). Put

\[
 f_m(\delta)
 =1-\frac{(1-t_\delta^m)(1-v_\delta^m)^2}{(1-p^m)^2}
 =t_\delta^m+g_m(\delta),\qquad
 \delta_N=\frac{\beta}{N^2}.
 \tag{2}
\]

The conjugate convention gives the same upper bounds. No transverse flavor is deleted from the source. This note estimates the actual index on this physical center, rather than an independent coefficient in a first-mode model.

Let

\[
 \kappa=1-\cos\alpha,\qquad
 g=g_1(0),\qquad
 a=\operatorname{Re}g-\kappa
    =\operatorname{Re}(f_1(0)-1),\qquad
 b=-\frac12\operatorname{Re}(f_2(0)-1)>0.
 \tag{3}
\]

The small new interval calculation below certifies

\[
 a<\frac{342}{125},\qquad b>\frac{123}{100},
 \qquad
 a=2.7351529423372697\ldots,\quad
 b=1.2300555957568573\ldots.
 \tag{4}
\]

## Retaining the second moment

For normalized eigenvalue moments \(z_m=N^{-1}\operatorname{Tr}U^m\), one has the exact constraint

\[
 |z_2|\ge(2|z_1|^2-1)_+.
 \tag{5}
\]

To prove it, rotate \(z_1\) to a nonnegative real number \(y\). If \(Z=e^{i\theta}\) has the empirical eigenvalue distribution, then
\[
 |\mathbb E(Z-y)^2|
 \le\mathbb E|Z-y|^2=1-y^2.
\]
Thus \(\operatorname{Re}z_2\ge2y^2-1\), which implies (5).

Write \(r=e^{-\delta}\). The smoothed Weyl inequality from the stable-remainder input subtracts \(r^m\) from each real letter mode, with logarithmic prefactor

\[
 -\log N!-N\log(1-r)+\delta\binom N2.
 \tag{6}
\]

At the actual second mode, retain the coefficient

\[
 a_\delta=\operatorname{Re}f_1(\delta)-r,\qquad
 b_\delta=-\frac12(\operatorname{Re}f_2(\delta)-r^2).
 \tag{7}
\]

They converge to \(a,b\). Every remaining nonresonant mode \(m\ge3\), \(5\nmid m\), has nonpositive coefficient, by the full stable-remainder estimate. The complete resonant contribution is bounded above by \(0.611\,\delta^2N^2\). These are bounds for all modes, not a truncated Fourier approximation.

Consequently the logarithm of the actual modulus integrand, after its scalar Weyl prefactor, is at most

\[
 N^2\left[
 a_\delta |z_1|^2
 -b_\delta(2|z_1|^2-1)_+^2
 +0.611\,\delta^2\right].
 \tag{8}
\]

For \(0<a_\delta<4b_\delta\), the exact maximum on \(0\le |z_1|^2\le1\) is

\[
 V_{2,\delta}
 =\frac{a_\delta}{2}+\frac{a_\delta^2}{16b_\delta},
 \quad
 |z_1|^2_{\rm max}
 =\frac12+\frac{a_\delta}{8b_\delta}.
 \tag{9}
\]

Along \(\delta_N=\beta/N^2\), the entire prefactor (6) is \(O(N\log(N+1))\), and the resonant allowance has zero normalized rate. The exact \(SU(N)\) singlet factor is bounded above and below in modulus near this fifth root, as stated in the oriented-contour input. It follows that the full signed index satisfies

\[
 \boxed{
 \limsup_{N\to\infty}\frac1{N^2}
          \log(1+|I_N^{SU}(\delta_N)|)
 \le V_2:=\frac a2+\frac{a^2}{16b}
 <\frac74.}
 \tag{10}
\]

The comparison is entirely explicit:

\[
 V_2<
 \frac{171}{125}
 +\frac{(342/125)^2}{16(123/100)}
 =\frac{44802}{25625}
 <\frac74,
 \qquad
 \frac74-\frac{44802}{25625}
 =\frac{167}{102500}>0.
 \tag{11}
\]

The evaluated expression is
\[
 V_2=1.74769453472316783296\ldots.
\]
This improves the first-moment ceiling \(a=2.7351529423\ldots\), while still leaving a gap above \(P_*=1.2167336027\ldots\).

## Exact conditional Laplace input

Separate only the first regular mode, keeping the entire higher-mode measure

\[
 d\mathsf M_{N,\delta}
 =\exp\left[
 \sum_{m\ge1}\frac{t_\delta^m}{m}|\operatorname{Tr}U^m|^2
 +\sum_{m\ge2}\frac{g_m(\delta)}m|\operatorname{Tr}U^m|^2
 \right]dU.
 \tag{12}
\]

The exact conditional function and Laplace representation are

\[
 H_{N,\delta}(AB)
 =\int e^{A\operatorname{Tr}U+B\operatorname{Tr}U^{-1}}
                      d\mathsf M_{N,\delta},
\qquad
 I_N^U(\delta)=\int_0^\infty e^{-x}
                      H_{N,\delta}(g_1(\delta)x)\,dx.
 \tag{13}
\]

These are the complete finite-rank identities of the stable-remainder input. The conditional function is entire and grows at most like
\(\exp(O(N\sqrt{|w|}))\), permitting ordinary rotations and deformations with the same decaying Laplace ends.

Retaining (5) in its modulus argument improves the old conditional bound to

\[
 |H_{N,\delta}(N^2w)|
 \le\exp\{o(N^2)+N^2F_{2,\delta}(|\operatorname{Re}\sqrt w|)\},
\]
\[
 F_{2,\delta}(A)
 =\max_{0\le y\le1}
 \left\{2Ay-\kappa_\delta y^2
       -b_\delta(2y^2-1)_+^2\right\},
 \qquad \kappa_\delta=r(1-\cos\alpha).
 \tag{14}
\]

The \(o(N^2)\) includes the explicit Weyl prefactor and complete resonant allowance. This estimate concerns the actual fixed higher-mode source. It is not asserted uniformly in independently enlarged higher-mode couplings: replacing their phases by absolute coefficients would weaken the second-mode coefficient.

Optimizing the radial Laplace variable on the ray of angle \(\arg g_1(\delta)\) recovers (9). For example, completing the square in that radial variable leaves a polynomial integral prefactor, so no exponential estimate is hidden in passing from (14) to (10).

## Curved-contour minimax identity

The limitation of (14) is not confined to a poor choice of straight ray. Let \(\mathcal S\) be any set of real moment states with numbers \(r(s)\in[0,1]\) and real energies \(R(s)\le0\), and define

\[
 F(A)=\sup_{s\in\mathcal S}\{2Ar(s)+R(s)\},
 \qquad A\ge0.
 \tag{15}
\]

This includes the two-moment penalty in (14), or the complete real energy of the higher-mode measure. Fix a complex \(g\) with \(g_R=\operatorname{Re}g>0\), and consider the Laplace upper exponent

\[
 Q(z)=-\operatorname{Re}z+
             F(|\operatorname{Re}\sqrt{gz}|).
 \tag{16}
\]

An admissible path starts at zero and tends to infinity in a closed subsector of the right half-plane. It may curve and wind; a continuous square-root lift can be chosen along it, and the absolute real part is independent of the lift's sign.

Write \(\sqrt{gz}=a+ib\), \(g_I=\operatorname{Im}g\). Exact completion of the square gives

\[
 -\operatorname{Re}z
 =-\frac{a^2}{g_R}
   +\frac{g_R}{|g|^2}
            \left(b-\frac{g_I}{g_R}a\right)^2.
 \tag{17}
\]

Along any such path, \(|a|\) starts at zero and tends to infinity. It therefore crosses every nonnegative value, and

\[
 \sup_{z\in\Gamma}Q(z)
 \ge\sup_{A\ge0}\left\{-\frac{A^2}{g_R}+F(A)\right\}
 =\sup_{s\in\mathcal S}\{g_Rr(s)^2+R(s)\}.
 \tag{18}
\]

The last equality follows by taking the two suprema in either order and maximizing the scalar quadratic. Conversely, on the ray \(z=e^{i\arg g}t\), the square in (17) vanishes identically and \(A\) runs over the full nonnegative axis. Thus

\[
 \boxed{
 \inf_{\Gamma}\sup_{z\in\Gamma}Q(z)
 =\sup_{s\in\mathcal S}\{g_Rr(s)^2+R(s)\}.}
 \tag{19}
\]

This is a statement about the available conditional upper envelope. It does not constrain the actual signed function to attain that envelope.

For the complete moment state, take

\[
 r(\rho)=|\rho_1|,\qquad
 R(\rho)=-\kappa|\rho_1|^2+
 \sum_{m\ge2}\frac{\operatorname{Re}(f_m(0)-1)}m|\rho_m|^2,
 \tag{20}
\]

on probability measures of finite energy. The right side of (19) is then exactly the original complete gauge-modulus variational functional. Hence even perfect optimization of all real moments followed by arbitrary complex Laplace contour deformation cannot reduce this particular envelope below that functional.

## Explicit barrier above the target

The probability density

\[
 d\rho(\theta)=\frac{|1+e^{i\theta}|^6}{40\pi}\,d\theta
 \tag{21}
\]

has moments
\[
 \rho_1=\frac34,\qquad \rho_2=\frac3{10},
 \qquad \rho_3=\frac1{20},\qquad \rho_m=0\ (m>3).
\]

Its complete real energy therefore needs only three exact modes:

\[
 \mathcal V_{\rm trial}
 =\frac9{16}\operatorname{Re}(f_1(0)-1)
 +\frac9{200}\operatorname{Re}(f_2(0)-1)
 +\frac1{1200}\operatorname{Re}(f_3(0)-1).
 \tag{22}
\]

There is no omitted Fourier tail for this density. The new interval calculation proves

\[
 \mathcal V_{\rm trial}
 =1.42657067370515846387\ldots
 >\frac75>\frac54>P_*.
 \tag{23}
\]

Together with (19), this rules out reaching the comparison pressure by any admissible Laplace path using only the directional conditional-modulus envelope (15). The obstruction remains after retaining every real higher-mode moment. It is a lower bound on an upper estimator, not a lower bound on the signed index.

## Arithmetic record and remaining input

The small [certificate script](../script/unstable_laplace.py) uses 192-bit Arb balls to evaluate only \(g_1(0)\), three exact letter modes, \(V_2\), and \(P_*\), and checks the rational inequalities (4), (11), and (23). The [saved result](unstable-laplace-certificate.json) reports PASS. It performs no finite-rank integral, saddle search, or numerical variational optimization. The all-mode stability and regulator estimates remain the imported analytic input.

The new full-source upper rate is useful but does not cross the required pressure. A further improvement must use information about the phase of the conditional signed measure that is absent from (15), or change the gauge contour while retaining its scalar-pole and source geometry. The actual conditional Toeplitz-type asymptotic at the required order-\(N\) complex field has not been proved here.

These conclusions concern one fixed physical center. They do not bound its full four-charge coefficient window, establish a lower pressure, or resolve the universal entropy proposition.
