# Completed angular fiber at the small-charge witness

Date: 2026-10-28. Seventh analytic batch helper. Status: an actual signed angular-fiber asymptotic and a lower bound on the gauge total variation after that fiber is integrated. The full signed gauge integral and the original entropy proposition remain unresolved. The entry, sixth continuation, phase-tube estimate, gravitational tolerance and angular-radius comparison were read. No numerical scan or independent review was performed.

The complete angular constant term has a nonzero saddle amplitude at both charge-matched witnesses in [small-charge-radial-witness.md](small-charge-radial-witness.md). Its full period is evaluated before any modulus is taken. Consequently, arbitrary homologous deformations of the angular fiber, including gauge-dependent choices of that contour, cannot make a subsequent gauge-modulus estimate reach either proposed small-charge bound. The obstruction persists for every sequence of scalar radii \(r_N\to1\); it is not tied to the regulator \(e^{-\tau/N^2}\).

## Exact physical fiber

For \(0<t\le1/4\), set

\[
c_t=\frac{1-it}{1+it},\qquad
x_*=c_t^2,\qquad u=v=-it,\qquad p_*=itc_t.
\tag{1}
\]

Then \(p_*^2=x_*uv\), \(|p_*|=t\), and the electric phase sum is \(-\pi\). This is strictly outside the previously removed conjugate-electric tube.

Let \(r_N\to1\) be arbitrary, with \(0<r_N<1\), and put

\[
x_N=r_Nx_*,
\qquad p_N=\sqrt{r_N}\,p_*,
\qquad p=p_Ne^{i\chi},\quad q=p_Ne^{-i\chi}.
\tag{2}
\]

The relation \(q=x_Nuv/p\) holds exactly. The circle (2) lies in the original annulus \(|x_Nuv|<|p|<1\), and is homologous there to the usual \(|p|=t\) contour. All physical fugacities have modulus below one. Thus the complete original plethystic integrand is holomorphic throughout the radial homotopy, with every source mode and the SU subtraction retained.

Write \(n=N^2\),

\[
\chi_m(U)=|\operatorname{Tr}U^m|^2-1,\qquad
f_m=x_N^m+g_m,
\]
\[
S_N(U)=\sum_{m\ge1}\frac{x_N^m}{m}\chi_m(U),
\qquad
\Phi_N(U,\chi)=\frac1n\sum_{m\ge1}
\frac{g_m(x_N,u,v,p_Ne^{i\chi})}{m}\chi_m(U).
\tag{3}
\]

The actual angular fiber at fixed \(U\) is

\[
\mathcal P_N(U)=
\frac1{2\pi i}\oint
\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}\chi_m(U)\right]\frac{dp}{p}
=e^{S_N(U)}\frac1{2\pi}\int_{-\pi}^{\pi}e^{n\Phi_N(U,\chi)}\,d\chi.
\tag{4}
\]

Since the full letter is symmetric in \(p,q\),

\[
\Phi_N(U,-\chi)=\Phi_N(U,\chi),\qquad
\partial_\chi\Phi_N(U,0)=0
\tag{5}
\]

for every gauge configuration, every rank, and every retained mode. This is an exact finite-rank stationary point.

## Unique maximum of the first mode

At the scalar boundary write

\[
p_*=A+iB,\qquad
A=\frac{2t^2}{1+t^2},\qquad
B=\frac{t(1-t^2)}{1+t^2}.
\]

The numerator simplifies exactly:

\[
(1-x_*)(1+it)^2=4it.
\]

With \(c=\cos\chi\) and \(y=c-A\), the full first-mode energy is

\[
f_1(\chi)-1
=-\frac{4it}{1-2p_*\cos\chi+p_*^2},
\]
\[
\boxed{
\operatorname{Re}(f_1(\chi)-1)
=\frac{8tB\,y}
{(1-t^2)^2-4A(1-t^2)y+4t^2y^2}.
}
\tag{6}
\]

Its derivative with respect to \(c\) has the sign of

\[
(1-t^2)^2-4t^2y^2.
\]

For \(t\le1/4\), \(A\le1/8\), \(|y|\le1+A\), and

\[
2t(1+A)\le9/16<15/16\le1-t^2.
\]

The derivative is therefore strictly positive on the entire interval \(-1\le c\le1\). Hence \(\chi=0\) is the unique global maximum of the first-mode real part. At that point,

\[
f_1(0)-1=
\frac{8t^2}{(1-t^2)^2}
-i\frac{4t}{1-t^2},
\]
\[
\boxed{
\operatorname{Re}f_1''(0)
=-\frac{8t^2(1+t^2)}{(1-t^2)^3}<0.
}
\tag{7}
\]

Thus the saddle has a strictly negative real quadratic part, with its complete complex Hessian retained.

## Charge-matched witness at two ninths

Take

\[
t=\frac29,\qquad B_{\rm ch}=\frac{1035}{21296},
\qquad
w_1=\frac{39445}{373248}<\frac19,
\]
\[
d\rho=\left(1+2\sqrt{w_1}\cos\varphi\right)\frac{d\varphi}{2\pi}.
\tag{8}
\]

This is a positive smooth density. Its only nonzero positive Fourier moment is \(z_1=\sqrt{w_1}\). The companion radial calculation gives its exact transverse response \((B_{\rm ch},B_{\rm ch},0)\) and complete scalar/Haar energy

\[
E_{2/9}=\frac{805}{17424}.
\tag{9}
\]

Its limiting angular-dependent action is \(w_1g_1(\chi)\). Equations (6)–(7) therefore prove its unique global angular maximum and nondegenerate complex saddle. No source tail is deleted at finite rank.

## Charge-matched two-mode witness at one quarter

Take

\[
t=\frac14,\qquad B_{\rm ch}=\frac{544}{3375},\qquad
\sigma^2=\frac{6730007481}{11287577792},
\]
\[
d\rho=
\left(1-\sigma+\sigma\frac{|1+e^{i\varphi}|^4}{6}\right)
\frac{d\varphi}{2\pi}.
\tag{10}
\]

Its positive moments are \(z_1=2\sigma/3\), \(z_2=\sigma/6\), and zero thereafter. Put \(w_1=z_1^2\), \(w_2=z_2^2=w_1/16\). The exact response is again \((B_{\rm ch},B_{\rm ch},0)\), and the complete energy from the companion calculation is

\[
E_{1/4}=\frac{5539985177}{39682890675}.
\tag{11}
\]

The second mode does not destroy the angular saddle. At \(t=1/4\),

\[
A=\frac2{17},\qquad B=\frac{15}{68}.
\]

The derivative in (6) is uniformly greater than \(1/12\). Indeed, its prefactor \(8tB=15/34\) exceeds \(11/25\), its derivative numerator exceeds \(9/16\), and its denominator squared is at most

\[
|1+p_*|^8=\left(\frac{353}{272}\right)^4
<\left(\frac{13}{10}\right)^4.
\]

The resulting lower bound is \(2475/28561>1/12\). Therefore

\[
\operatorname{Re}(f_1(0)-f_1(\chi))
>\frac1{12}(1-\cos\chi).
\tag{12}
\]

For mode two, direct subtraction of its complete denominator gives

\[
|f_2(\chi)-f_2(0)|
\le
\frac{16t^2(1+t^2)^2}{(1-t^2)^4}(1-\cos\chi).
\tag{13}
\]

This uses \(|1-x_*^2|\le2\), \(|p_*^2|=t^2\), the lower bound \((1-t^2)^2\) for each denominator, and \(1-\cos2\chi\le4(1-\cos\chi)\). After including the actual mode weight \(w_2/2=w_1/32\), its adverse contribution relative to \(w_1\) is

\[
\frac{2312}{50625}<\frac1{20}.
\]

For the full limiting action

\[
\Phi(\chi)=w_1g_1(\chi)+\frac{w_2}{2}g_2(\chi),
\]

equations (12)–(13) prove

\[
\boxed{
\operatorname{Re}[\Phi(0)-\Phi(\chi)]
>\frac{w_1}{30}(1-\cos\chi)
\quad(0<|\chi|\le\pi).
}
\tag{14}
\]

In particular, the maximum is unique and \(\operatorname{Re}[-\Phi''(0)]\ge w_1/30>0\). This is a global analytic bound, not a sampled saddle check.

## Full finite-rank period

Choose quantile eigenangles for either positive density above. Their empirical measures converge to \(\rho\), and their spacing is bounded above and below by fixed multiples of \(1/N\). Allow each angle to vary in a box of width \(N^{-5}\).

The full regular-source bounds at strict transverse radii imply, for every fixed derivative order \(k\),

\[
\sup_\chi
\left|\partial_\chi^k\Phi_N(U,\chi)
-\partial_\chi^k\Phi(\chi)\right|\longrightarrow0
\tag{15}
\]

uniformly on these shrinking boxes. The strict saddle inequalities also persist on a sufficiently small fixed weak neighborhood of \(\rho\): first control finitely many moments, then use the exponentially decaying regular tail. This retains all source modes. The convergence in (15) holds for every sequence \(r_N\to1\), with no requirement on the size of \(1-r_N\).

By (5), the finite-rank stationary point remains exactly at zero. The strict global maximum, local negative real Hessian, and bounded higher derivatives persist uniformly. Standard one-dimensional complex Laplace expansion on the original real \(\chi\) circle gives the actual signed period

\[
\boxed{
\mathcal P_N(U)
=
\frac{
\exp[\sum_{m\ge1}f_m(x_N,u,v,p_N)\chi_m(U)/m]
}{
\sqrt{2\pi N^2\,\mathfrak d_N(U)}
}
\left[1+O(N^{-2})\right],
\qquad
\mathfrak d_N(U)=-\partial_\chi^2\Phi_N(U,0).
}
\tag{16}
\]

The square root is the continuous branch with positive real part; \(\operatorname{Re}\mathfrak d_N\) is uniformly bounded below. The error is relative and uniform on the specified gauge boxes. Evenness removes cubic terms, while bounded fourth and higher derivatives give the stated error. The complement of a fixed saddle neighborhood is exponentially smaller because of the global real-part gap.

Thus (16) includes actual cancellation around the entire angular fiber and proves its eventual nonvanishing there. It is not an estimate obtained by replacing that fiber integrand by its modulus.

## Scalar reference and original gauge norm

Define the completed-fiber gauge total variation

\[
\mathcal T_N(t)=\int_{SU(N)}dU\,|\mathcal P_N(U)|.
\tag{17}
\]

The original SU subtraction is already present in (3)–(4). Central-phase invariance permits the normalized U eigenvalue coordinates for estimating (17), with the original Weyl factor \(1/N!\).

The Haar logarithmic energy of the well-spaced quantiles converges to that of \(\rho\). Its logarithmic diagonal error is \(O(\log N/N)\) after division by \(N^2\), uniformly on the polynomial-width boxes. For the scalar denominator, exact logarithmic convergence is unnecessary. Each term

\[
-\log|1-r_Ne^{id}|
\]

is bounded below by \(-\log2\). Truncating it above at a fixed level gives a continuous kernel converging uniformly as \(r_N\to1\), including at the limiting contact. Its empirical pair averages therefore converge uniformly on the boxes. Remove the truncation by monotone convergence after taking the lower rank limit. This proves the needed lower bound even for approaches such as \(1-r_N=1/\log N\), or for much faster approaches.

All regular-source pair energies converge uniformly by (15). Cartan, SU and Weyl factors have subquadratic logarithmic cost at the fixed nontrivial scalar phase. The quantile boxes have volume \(\exp[-O(N\log N)]\). Applying (16) on them yields

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log\mathcal T_N(2/9)
\ge\frac{805}{17424},
\qquad
\liminf_{N\to\infty}\frac1{N^2}\log\mathcal T_N(1/4)
\ge\frac{5539985177}{39682890675}.
}
\tag{18}
\]

These are through all integer ranks and for arbitrary \(r_N\to1\). They are bounds on an upper estimator after angular integration, not lower bounds on the signed index.

For a simpler common density \(1+(2/3)\cos\varphi\), the same proof gives the alternative explicit bounds \(288/5929\) and \(128/2025\), respectively. The charge-matched choices above additionally align the angular period with the radial stationary witnesses.

## Consequence for the complementary coefficient contour

The strict saddle inequalities and energy gaps persist in a fixed open neighborhood of the displayed scalar and electric phases. The balanced angular contour still has \(p=q\) at its stationary point. That neighborhood remains in \(|\arg u+\arg v|_{\mathbb T}>1/50\), so the obstruction is not confined to a measure-zero phase set.

At angular charge zero, any estimate that performs the complete \(p\)-constant term and subsequently takes a gauge modulus, and then a modulus in the remaining Cauchy phases, has rate at least

\[
2B_{\rm ch}(-\log t)+E_t
\]

on the complementary phase region. The companion witness proves that this is strictly larger than the actual gravitational entropy at each target, not merely larger than the sufficient ceilings \(191/62500\) and \(27/1000\).

Changing the \(p\)-radius or using any homologous \(p\)-only contour leaves (4) unchanged. The contour may depend on the gauge configuration without changing this conclusion. If poles are crossed, retaining the complete required residue correction also leaves the same period. Taking a modulus before completing the fiber can only increase this estimator.

This closes a specific route: angular charge zero and \(p\leftrightarrow q\) symmetry do not supply a small completed-fiber gauge-modulus bound on the complement. It does not obstruct signed gauge integration, electric-phase cancellation, a genuinely coupled fugacity/gauge deformation, or the finite common-radius escape displayed in the companion radial note. No upper or lower coefficient rate for the full signed complement is inferred from (18).
