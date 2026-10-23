# Replica rare-mode localization

This note combines the exact representation in [the thermal source gauge](finite-beta-thermal-source-gauge-30.md) with the original canonical determinant bound. Its result is an absolute signed truncation of the rare-source integration region. It does not replace high source modes by zero.

## Canonical bound

Retain the physical \(q=q_N\), \(c_m=c_{m,N}\), source \(X\), and
\[
F_N(\boldsymbol\xi)=[s^N]\det(I+sD_qT(e^X)).
\]
For \(r_N=|q_N|=e^{-\beta/N^2}\), exterior-power norm bounds give
\[
|F_N(\boldsymbol\xi)|
\leq E_N\exp\{N\sup_\theta\operatorname{Re}X(e^{i\theta})\},
\qquad
E_N=e_N(D_{r_N})
 =\frac{r_N^{N(N-1)/2}}{(r_N;r_N)_N}.
\tag{1}
\]
Indeed the singular values of \(D_q\) are those of \(D_{r_N}\), while
\(\|T(e^X)\|\leq\exp(\sup\operatorname{Re}X)\). Moreover
\[
\log E_N=N\log N+O(N)=o(N^2).
\tag{2}
\]

For a simple weighted source norm take
\[
b_{m,N}=2\sqrt{|c_{m,N}|},\quad
Z_N=\sum_m b_{m,N}|\xi_m|,\quad
B_N^2=\sum_m b_{m,N}^2.
\tag{3}
\]
Then \(\sup\operatorname{Re}X\leq Z_N\), and the original thermal note gives a deterministic exponential majorant for \(b_{m,N}\), uniform in \(N\).

For sharper bounds one can instead use
\[
b^{\rm re}_{m,N}
=\left|\sqrt{|c_{m,N}|}+\frac{\overline{c_{m,N}}}{\sqrt{|c_{m,N}|}}\right|
=\sqrt{2(|c_{m,N}|+\operatorname{Re}c_{m,N})}.
\tag{4}
\]
This follows by writing the real part of the paired \(m,-m\) term as
\(\operatorname{Re}[(\sqrt{|c_m|}+\overline c_m/\sqrt{|c_m|})\xi_m e^{im\theta}]\).
Zero coefficients contribute zero. Equations below apply to either choice of \(b\). The simple choice additionally controls the full source norm, whereas (4) controls its real part.

## Gaussian moment and full tail

For a standard circular Gaussian \(\xi\), elementary radial integration gives, for \(a\geq0\),
\[
\mathbb E e^{a|\xi|}
=1+\frac{\sqrt\pi a}{2}e^{a^2/4}(1+\operatorname{erf}(a/2))
\leq e^{a^2/4}(1+\sqrt\pi a).
\tag{5}
\]
Independence and exponential decay of \(b_m\) therefore imply
\[
\log\mathbb E e^{tZ_N}
\leq\frac{t^2B_N^2}{4}+O(\log^2(2+t)),\qquad t\geq0,
\tag{6}
\]
with a uniform error constant. The logarithmic estimate follows by splitting
\(\sum_m\log(1+\sqrt\pi t b_{m,N})\) at \(m\asymp\log(2+t)\).

Let \(B_*^2\) be any uniform upper bound on \(B_N^2\). For \(R>B_*^2/2\), Chernoff's inequality, optimized at \(t=N(2R/B_*^2-1)\), gives
\[
\limsup_{N\to\infty}\frac1{N^2}
\log\mathbb E[|F_N|;Z_N>RN]
\leq R-\frac{R^2}{B_*^2}.
\tag{7}
\]
The right side tends to minus infinity as \(R\to\infty\). Thus the canonical signed expectation is exponentially tight at speed \(N^2\) in the source scale \(\xi\asymp N\). This avoids the nonintegrable bound on the gauge correction \(R-I\); only the original canonical determinant is bounded.

## High-mode rare tail

Fix \(M\), and split
\[
Z_N=H_{M,N}+T_{M,N},\quad
H_{M,N}=\sum_{m\leq M}b_{m,N}|\xi_m|,\quad
T_{M,N}=\sum_{m>M}b_{m,N}|\xi_m|.
\]
Write
\[
B_{H,M,N}^2=\sum_{m\leq M}b_{m,N}^2,\qquad
B_{T,M,N}^2=\sum_{m>M}b_{m,N}^2.
\]
Suppose \(B_H^2,B_T^2\) are uniform upper bounds for these quantities. Head-tail independence and (6) imply, whenever \(\varepsilon>B_T^2/2\),
\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\mathbb E[|F_N|;T_{M,N}>\varepsilon N]
\leq\frac{B_H^2}{4}+\varepsilon-\frac{\varepsilon^2}{B_T^2}.
}
\tag{8}
\]
The optimization uses \(t=N(2\varepsilon/B_T^2-1)\) only on the tail. The head contributes its ordinary annealed bound \(B_H^2/4\).

Because \(B_T^2\to0\) exponentially with \(M\), the right side tends to minus infinity for every fixed \(\varepsilon>0\). Hence, for every desired \(K>0\) and \(\varepsilon>0\), one can choose a finite \(M\), independent of \(N\), such that
\[
\left|\mathbb E F_N-
\mathbb E[F_N\,\mathbf1_{T_{M,N}\leq\varepsilon N}]\right|
\leq e^{-KN^2+o(N^2)}.
\tag{9}
\]
This is a valid signed approximation because the discarded integral has been bounded in absolute value. No lower bound or no-cancellation assumption is used. The original full source remains in the retained integrand.

Combining (7) and (8), one can additionally restrict the first \(M\) scaled variables \(\xi_m/N\) to a fixed compact set, with any desired negative exponential error. At the level of possible positive pressure, the nonuniform-integrability issue in the thermal gauge is thus localized to a bounded region of finitely many rare Gaussian coordinates, together with a tail whose weighted source size is arbitrarily small relative to \(N\).

For completeness, a Euclidean cutoff also handles prefix weights that vanish with the regulator. Since \(H_{M,N}\leq B_H\|\xi_{\leq M}\|_2\), direct radial Gaussian integration gives, for \(R>B_H/2\),
\[
\limsup N^{-2}\log\mathbb E[|F_N|;
 \|\xi_{\leq M}\|_2>RN]
\leq B_H R-R^2+B_T^2/4.
\]
The fixed finite dimension only contributes logarithmic prefactors.

## Explicit uniform certificate

A crude elementary constant already gives a concrete finite cutoff. Put
\(s=e^{-\beta}\), \(r=e^{-7\beta/8}\). For \(0\leq\delta\leq\beta/4\),
\[
|a_m|\leq\frac{4(1+r)}{(1-s)^2}r^m,
\qquad
b_{m,N}^2=4|c_{m,N}|
\leq\frac{32(1+r)}{(1-s)^2}\frac{r^m}{m}.
\tag{10}
\]
The first inequality follows directly from
\(a_m=(v^m-p^m)(2-v^m-p^m)/(1-p^m)^2\); the second uses \(|1-q^m|\leq2\).

Since \(\beta=\pi/\sqrt{15}>0.8\), one has \(s<0.45\), \(r<1/2\), and
\[
b_{m,N}^2\leq\frac{19200}{121}\frac{2^{-m}}m,
\quad
B_N^2\leq\frac{13440}{121},
\quad
B_{T,M,N}^2\leq\frac{19200}{121\,2^M(M+1)}.
\tag{11}
\]
Here \(\log2<0.7\) was used. Set \(M=15\), \(\varepsilon=1/10\). Then
\(B_T^2\leq75/247808\), and (8) gives the entirely rational certificate
\[
\boxed{
\limsup\frac1{N^2}\log
\mathbb E[|F_N|;T_{15,N}>N/10]
\leq-\frac{2347009}{453750}
<-5.1724.
}
\tag{12}
\]
For \(M=16\), the same bound is below \(-42.3436\), and for \(M=20\) it is below \(-1359.85\). The [reproducible arithmetic](replica_rare_mode_localization_30.py) evaluates these bounds. These are intentionally loose uniform estimates; no numerical optimization of the physical coefficients is needed.

At the limiting physical coefficients \(\delta=0\), illustrative direct sums give
\(\sum b_m^2/4\approx4.3886620089\) for (3), and the sharper real-part choice gives \(\sum (b_m^{\rm re})^2/4\approx3.7909349096\). These illustrative decimals are not used in certificate (12).

## Replica consequence and limitation

For the two-replica expression
\(\mathbb E_{\xi,\eta}[F_N(\xi)\overline{F_N(\eta)}]\), applying the same estimates to both independent sources bounds the discarded contribution whenever either source violates its cutoff. The unrestricted other source contributes at most \(B_*^2/4\) to the exponent. Choosing \(M\) larger makes the total error arbitrarily negative. The same argument is uniform over any fugacity family for which the coefficient decay and subquadratic prefactor bounds are uniform.

An exact finite-dimensional conditional formulation is
\[
\mathbb EF_N
=\frac{N^{2M}}{\pi^M}\int_{\mathbb C^M}
 e^{-N^2\sum_{m\leq M}|h_m|^2}
 G_{N,M}(Nh)\,d^{2M}h,
\qquad
G_{N,M}(z)=\mathbb E_{m>M}F_N(z,\xi_{>M}).
\tag{13}
\]
Equations (7)--(9) allow compact restriction of this rare-mode integral while retaining the full signed conditional amplitude. They do not evaluate that amplitude.

## Exact integration of the high mode

The conditional amplitude in (13) has a useful deterministic matrix-integral expression. Set

\[
P_m(U)=\operatorname{Tr}U^m,\qquad
A_m=\sqrt{|c_m|},\qquad B_m=c_m/\sqrt{|c_m|},
\]

with zero terms omitted. The Cauchy determinant identity gives the exact relation

\[
F_N(\xi)=q^{N(N-1)/2}\int_{U(N)}dU\,
\exp\left\{\sum_{m\ge1}\frac{q^m}{m}P_mP_{-m}
+\sum_{m\ge1}(A_m\xi_mP_m+B_m\overline\xi_mP_{-m})\right\}.
\tag{14}
\]

The normalization can be checked at zero source: the integral is the scalar `U(N)` index `(q;q)_N^{-1}`. Averaging every mode above `M` uses `\mathbb E e^{a\xi+b\bar\xi}=e^{ab}` and gives

\[
\begin{aligned}
G_{N,M}(Nh)=q^{N(N-1)/2}\int_{U(N)}dU\,
\exp\bigg\{&\sum_{m\ge1}\frac{q^m}{m}P_mP_{-m}
+\sum_{m>M}c_mP_mP_{-m}\\
&+N\sum_{m\le M}(A_mh_mP_m+B_m\overline h_mP_{-m})\bigg\}.
\end{aligned}
\tag{15}
\]

Every Gaussian mode above `M` has now been integrated exactly. Its contribution is a deterministic quadratic interaction, with the uniform bound

\[
\left|\sum_{m>M}c_mP_mP_{-m}\right|
\le N^2\sum_{m>M}|c_m|.
\tag{16}
\]

Thus the remaining conditional problem is a scalar `q` matrix measure with finitely many macroscopic one-body sources and an explicit analytic quadratic interaction whose norm decays exponentially in `M`. Setting that interaction to zero is still not justified at relative signed precision. Retaining it exactly avoids the uncontrolled step altogether and supplies a concrete target for a uniform saddle estimate.

It is essential that (14)--(15) use `U(N)`. Conditioning on the source breaks invariance under an overall scalar phase of `U`; replacement by `SU(N)` is legitimate only after the source average restores that invariance.

There is also a useful normalization simplification. Since `f(z^m)=q^m+mc_m`,

\[
I_1=\operatorname{PE}[f]=(1-q)^{-1}e^G.
\]

The prefactor in equation (7) of the thermal gauge note therefore reduces exactly to `I_1^{-1}q^{-N(N-1)/2}`. Inserting (15) into (13) produces the full `SU(N)` index as a finite-dimensional Gaussian integral of the explicit conditional `U(N)` integral, with overall factor `I_1^{-1}`. No decoupled `U(1)` remains in the fully averaged observable.

For two replicas, (15) applies independently to each copy. The Gaussian source measure is positive, but the two conditional matrix integrals retain their phases. Their four-charge equality does not imply equality of every `P_mP_{-m}`. Therefore this reduction supplies a finite source problem, not a positive variational action for the full signed index.

## Four-source extension

The compact rare-source reduction and (14)--(16) do not require the special thermal-gauge cancellation at fifth-divisible modes. For the original four fugacities, put `Q=x_1`, `p=y`, and `q_{\rm ang}=x_1x_2x_3/y`. The exact identity

\[
f=Q+(1-Q)a,\qquad
a=1-\frac{(1-x_2)(1-x_3)}{(1-p)(1-q_{\rm ang})}
\tag{17}
\]

gives `c_m=(1-Q^m)a(z^m)/m` and the same scalar Cauchy kernel with parameter `Q`. Suppose the moduli of `x_2,x_3,p,q_{\rm ang}` remain below a fixed `r_0<1`, while `|Q|\le1`. Then

\[
|a(z^m)|\le C_{r_0}r_0^m,\qquad
|c_m|\le 2C_{r_0}r_0^m/m,
\tag{18}
\]

uniformly in all four phases. The first bound follows by expanding the numerator of `a`; every term contains at least one of the four strictly damped fugacities. Thus the Gaussian moment, tail, and conditional-integral arguments remain uniform throughout this full source family. If `-\log|Q|` has inverse-polynomial rank scale, the scalar canonical prefactor is still `e^{O(N\log N)}`, as required.

The bounded thermal similarity in the earlier gauge note uses the stronger cancellation `a_{5k}=O(1-Q^{5k})`. That relation generally disappears under independent source variations. Equations (17)--(18) show that the present finite-source reduction survives nevertheless: no division by `1-Q^m` is used. This makes it directly compatible with the four-charge replica formulation, although it still leaves the signed conditional matrix asymptotic open.

One can also choose a pointwise holomorphic Gaussian decoupling throughout this source family, including zeros of `c_m`. Choose fixed positive `d_m=r_0^{m/2}/\sqrt m`, enlarging the constant in (18) as necessary, and replace the balanced coefficients by

\[
u_m=(c_m/d_m)\xi_m,\qquad w_m=d_m\overline\xi_m.
\tag{19}
\]

Their contraction is still `c_mP_mP_{-m}`, both source sequences retain exponential decay, and every source realization is holomorphic in the original fugacities. This avoids choosing square-root branches or differentiating `|c_m|`. The tail estimates use the deterministic weights `|c_m|/d_m+d_m` and remain uniform. The conditional integral (15) then has the same form with `A_m=c_m/d_m`, `B_m=d_m`. Its signed high-mode interaction is unchanged. This is useful when applying complex contour deformations or holomorphic pressure arguments to the finite-source problem.

In particular, replacing \(X\) by its first \(M\) modes is not justified by (9). Even when \(T_{M,N}\leq\varepsilon N\), pointwise perturbation bounds allow an \(e^{\varepsilon N^2}\) change of a determinant's absolute majorant. Such a bound is not a relative estimate for a signed expectation that may already have exponential cancellation. The direct difference estimate obtained by differentiating the original \(N\)-fold integrand retains the full annealed modulus exponent. Establishing continuity of the signed pressure under zeroing the high modes requires additional structure.

The rigorous gain is therefore precise: the full signed rare-source problem can be confined to finitely many macroscopic Gaussian coordinates and an arbitrarily small weighted high-mode field, with arbitrarily small absolute exponential error. The next task is a signed finite-mode saddle or a uniform estimate of the conditional amplitude in (13), not another bound on typical fixed sources.
