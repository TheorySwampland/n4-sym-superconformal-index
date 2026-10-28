# Evaluated complex gauge neighborhood

Date: 2026-10-28. Tenth analytic batch. Status: the entire signed gauge integral with a fixed analytic quadratic trace filter has an explicit, nonzero, holomorphic large-rank amplitude. The physical source, SU subtraction, every auxiliary-field region, and exact filter complement are retained. At the completed four-charge witness, its first strong-filter correction is negative relative to the central action. No bound for the complete filter complement or the unfiltered index is proved. The new derivation awaits independent review.

The unit entry and ninth continuation were reread, together with the [global four-phase source](scalar-global-period.md) and [previous filtered debit](filtered-gauge-debit.md). The Markdown style skill is used. The only new signed auxiliary input is the complete [linear-Toeplitz annulus theorem](toeplitz-annulus-debit.md). The central determinant identity is the exact [Borodin–Okounkov formula](https://arxiv.org/abs/math/9907165), in the Hankel-product convention of [Basor–Widom](https://arxiv.org/abs/math/9909010). No parameter scan or numerical approximation is used.

## Result

Fix one sufficiently large \(M\) from the global source construction, before taking \(N\to\infty\). Let \(\rho=\rho_M\) be its even, analytic, strictly positive probability density. Its real moments satisfy

\[
z_m=\int e^{im\theta}\,d\rho(\theta),\qquad
|z_m|\le C_\rho r_\rho^m,\qquad
\rho(\theta)\ge a_*>0.
\tag{1}
\]

Retain the full physical letter

\[
f_m=x^m+(1-x^m)\left[
1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-(xuv/p)^m)}\right],
\qquad q=xuv/p.
\tag{2}
\]

Let \(\mathcal K\) be a compact holomorphic neighborhood of the fixed legal four-fugacity torus, with all five physical magnitudes strictly below one. There are \(C_f<\infty\) and \(R_f<1\) for which

\[
|f_m(X)|\le C_fR_f^m\qquad(X\in\mathcal K).
\tag{3}
\]

Choose a filter decay parameter

\[
\max(R_f,r_\rho)<\mathfrak q<1,\qquad
a_m=\Lambda\mathfrak q^m.
\tag{4}
\]

The strength \(\Lambda\) will be sufficiently large but fixed in rank. With \(p_m(U)=\operatorname{Tr}U^m\), define the rotation-averaged filter

\[
\boxed{
\Phi_N(U)=\int_0^{2\pi}
\exp\!\left[
-\sum_{m\ge1}\frac{a_m}{m}
\{p_m-Nz_me^{im\varphi}\}
\{p_{-m}-Nz_me^{-im\varphi}\}
\right]\frac{d\varphi}{2\pi}.}
\tag{5}
\]

On unitary matrices, \(0<\Phi_N\le1\). It is invariant under common gauge rotation and extends holomorphically to a fixed complex gauge annulus because \(a_m\) decays geometrically. It depends on the chosen density and filter parameters, not on the external fugacity \(X\).

Put

\[
I_N^\Phi(X)=\int_{SU(N)}
\Phi_N(U)
\exp\!\left[\sum_{m\ge1}\frac{f_m(X)}m
\{p_mp_{-m}-1\}\right]dU.
\tag{6}
\]

For later use define

\[
b_m=a_m-f_m,\qquad
d_m=\frac{a_mz_m}{1+b_m},\qquad
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m,
\]
\[
\boxed{
\mathcal P_\Lambda(X)=
\sum_{m\ge1}
\frac{a_mz_m^2(f_m(X)-1)}
{m(a_m+1-f_m(X))}.}
\tag{7}
\]

For all sufficiently large fixed \(\Lambda\), there is \(c>0\) such that

\[
\boxed{
I_N^\Phi(X)=
e^{-\Gamma(X)}
\prod_{m\ge1}(1+a_m-f_m(X))^{-1}
e^{N^2\mathcal P_\Lambda(X)}
\left[1+O(e^{-cN})\right].}
\tag{8}
\]

The estimate is uniform on a slightly smaller compact holomorphic neighborhood of the full fixed external torus. Every factor in the prefactor is retained, including the exact SU subtraction \(e^{-\Gamma}\). The product converges normally and never vanishes. In particular the complete signed filtered gauge integral is eventually nonzero and has ordinary quadratic logarithmic rate

\[
\lim_{N\to\infty}\frac1{N^2}\log|I_N^\Phi(X)|
=\operatorname{Re}\mathcal P_\Lambda(X).
\tag{9}
\]

The complementary current remains exactly

\[
\boxed{I_N=I_N^\Phi+I_N^{\,1-\Phi}.}
\tag{10}
\]

This identity also holds coefficientwise in all four original physical charges. Formula (8) evaluates one actual contribution; it does not estimate the second term of (10).

## Original SU integral and exact Fourier Gaussian

The common-rotation average in (5) is useful for normalization. Since the physical source is ratio invariant, the SU integral in (6) equals the normalized \(U(N)\) integral with the **unaveraged** filter centered at the real moments \(Nz_m\). This follows by integrating the common center rotation first. No extra abelian theory is introduced.

For \(\Lambda\ge2C_f\), (3)–(4) imply

\[
|f_m|\le a_m/2,\qquad
\operatorname{Re}b_m\ge a_m/2>0.
\tag{11}
\]

The unaveraged integrand is exactly

\[
e^{-\Gamma-N^2\sum_m a_mz_m^2/m}
\exp\!\left[
-\sum_m\frac{b_m}{m}p_mp_{-m}
+N\sum_m\frac{a_mz_m}{m}(p_m+p_{-m})
\right].
\tag{12}
\]

For one mode, the entire Fourier Gaussian identity is

\[
e^{-bpp_-/m}
=\frac{m}{\pi b}\int_{\mathbb C}
e^{-m|\xi|^2/b+i(\xi p+\overline\xi p_-)}\,d^2\xi,
\qquad \operatorname{Re}b>0.
\tag{13}
\]

Here \(\xi\) and \(\overline\xi\) denote the two real integration coordinates in the usual complex notation. During a contour translation they are analytically continued as independent linear combinations of those coordinates.

Let \(T_N(d,\xi)\) denote the complete linear-source unitary integral

\[
T_N(d,\xi)=\int_{U(N)}
\exp\!\left[
\sum_{m\ge1}\left\{
\frac{Nd_m}{m}(p_m+p_{-m})
+i(\xi_mp_m+\overline{\xi_m}p_{-m})
\right\}\right]dU.
\tag{14}
\]

In a finite mode section, translate the real part of each \(\xi_m\) by

\[
s_m=\frac{iNb_md_m}{m}.
\tag{15}
\]

Equivalently, both \(\xi_m\) and \(\overline{\xi_m}\) receive the same increment \(s_m\). This is an entire auxiliary-field translation, with no pole. The Gaussian decay justifies it first in a finite section. After the translation, the linear coefficients in the Toeplitz symbol are precisely \(Nd_m/m+i\xi_m\) and \(Nd_m/m+i\overline{\xi_m}\).

Define

\[
c_m=1+\frac1{b_m},
\]
\[
\mathcal R_N(d,\xi)=
T_N(d,\xi)\exp\!\left[
-N^2\sum_m\frac{d_m^2}{m}
-iN\sum_m d_m(\xi_m+\overline{\xi_m})
+\sum_m m|\xi_m|^2
\right].
\tag{16}
\]

Completing the exact Gaussian square gives

\[
\boxed{
I_N^\Phi=
e^{-\Gamma}
\prod_m(1+b_m)^{-1}
e^{N^2\mathcal P_\Lambda}
\int\mathcal R_N(d,\xi)\,d\nu_c(\xi),}
\tag{17}
\]

where the normalized complex Gaussian is

\[
d\nu_c(\xi)=
\prod_{m\ge1}\frac{mc_m}{\pi}
e^{-mc_m|\xi_m|^2}\,d^2\xi_m,
\qquad \int d\nu_c=1.
\tag{18}
\]

The task is therefore to prove that the **whole** integral in (17) is \(1+O(e^{-cN})\). A central Gaussian approximation alone would not do this.

The infinite-mode identity follows by taking finite sections in (12)–(18). The original source and filter converge uniformly on the unitary cycle. Moreover, \(\sum a_m/m<\infty\), and \(\sum |f_m|/a_m<\infty\). These bounds give a normally convergent product of the Gaussian density corrections relative to real Gaussian reference measures. The shift (15) has finite Gaussian square norm at each fixed \(N\). The complete modulus estimate (24) below supplies uniform integrability for the translated sections: before its real square is completed, the remaining density is bounded by a constant times the exponential of a Gaussian linear functional whose variances are summable. Its partial sums have uniform \(L^{1+\varepsilon}\) bounds for every fixed \(N\) and \(\varepsilon>0\). Thus no physical mode is removed in passing to (17).

## Central Toeplitz amplitude

Use the analytic Fourier norm

\[
\|\xi\|_\sigma^2=
\sum_{m\ge1}m e^{2\sigma m}|\xi_m|^2,
\qquad
\tau:=\mathfrak q e^{2\sigma}<1,
\tag{19}
\]

with \(\sigma>0\) fixed and small. It controls the linear potential and all fixed derivatives on every narrower complex strip.

As \(\Lambda\to\infty\), \(d_m\to z_m\) in such a narrower analytic norm, uniformly in \(X\in\mathcal K\). Indeed, \(|d_m|\le2|z_m|\), and each fixed mode converges uniformly; the geometric moment bound supplies the tail. Therefore the real potential

\[
V_d(\theta)=2\sum_{m\ge1}\frac{\operatorname{Re}d_m}{m}
\cos(m\theta)
\]

has equilibrium density \(1+2\sum_m\operatorname{Re}d_m\cos(m\theta)\ge a_*/2\) for large \(\Lambda\).

There are fixed \(\delta>0\) and \(c_1>0\) such that

\[
\boxed{
\mathcal R_N(d,\xi)=1+O(e^{-c_1N})
\qquad\text{when }\|\xi\|_\sigma\le\delta N.}
\tag{20}
\]

Here is a direct justification of the needed varying-symbol estimate. For a potential \(V=V_++V_-\) near
\(\sum_m z_m(z^m+z^{-m})/m\), set

\[
H(z)=\log z+V_+(z)-V_-(z).
\]

On the unit circle its outward radial derivative has real part \(\rho(\theta)\ge a_*\). Thus fixed nearby inner and outer circles have respectively negative and positive \(\operatorname{Re}H\), with a uniform strict margin. This remains true for a sufficiently small complex analytic perturbation of \(V\). In the exact Borodin–Okounkov identity, the two Hankel factors use the Fourier tails of \(e^{N(V_--V_+)}\) and its inverse. Cauchy estimates on those two circles bound their Hilbert–Schmidt norms by \(Ce^{-c_1N}\). Their product has exponentially small trace norm, and its Fredholm determinant is \(1+O(e^{-c_1N})\). The remaining factor is exactly \(\exp(N^2\sum_{m\ge1}mV_mV_{-m})\), which is the exponential divided out in (16).

This argument needs positivity of the full equilibrium density, not a small sum of absolute Fourier coefficients. It applies to the Poisson-modulated density even when that stronger small-potential condition fails.

## A complete Gaussian modulus comparison

The central estimate does not control the macroscopic auxiliary fields. The following exact comparison keeps their whole Gaussian weight.

For a real linear potential with Fourier coefficients \(v_m\), the finite-rank Schur expansion and Cauchy identity give

\[
\int_{U(N)}e^{N\sum_jV(\theta_j)}dU
\le\exp\!\left[N^2\sum_{m\ge1}m|v_m|^2\right]
\]

when its constant term is zero. Apply this to the real part of the symbol in (14). Because \(i(\xi_mp_m+\overline{\xi_m}p_{-m})\) is purely imaginary on the unitary cycle, that real part is independent of \(\xi\). Consequently

\[
|T_N(d,\xi)|
\le\exp\!\left[N^2\sum_m
\frac{(\operatorname{Re}d_m)^2}{m}\right].
\tag{21}
\]

Put

\[
\gamma_m=\operatorname{Re}(1/b_m),\qquad
u_m=\frac{\operatorname{Im}d_m}{m\gamma_m},
\]
\[
L_\Lambda=
\sum_m\frac{(\operatorname{Im}d_m)^2}{m}
\left(1+\frac1{\gamma_m}\right).
\tag{22}
\]

Let \(\mathbb P_{N,u,\gamma}\) be the positive product Gaussian with complex means \(Nu_m\), which here are real, and densities

\[
\prod_m\frac{m\gamma_m}{\pi}
\exp[-m\gamma_m|\xi_m-Nu_m|^2]\,d^2\xi_m.
\tag{23}
\]

Combining (16), (18), and (21), and completing the real square, gives the measure inequality

\[
\boxed{
|\mathcal R_N(d,\xi)\,d\nu_c(\xi)|
\le
B_\Lambda e^{N^2L_\Lambda}
\,d\mathbb P_{N,u,\gamma}(\xi),\qquad
B_\Lambda=\prod_m\frac{|c_m|}{\gamma_m}<\infty.}
\tag{24}
\]

The constant is uniform on the compact external neighborhood. Its logarithm has no rank dependence. The same inequality gains a factor \(e^{-dN^2+O(N\log N)}\) on every set where the complete signed Toeplitz theorem improves (21) by that factor.

The key shift cost is small:

\[
\boxed{L_\Lambda\le C_L/\Lambda.}
\tag{25}
\]

To check this quantitatively, (11) gives

\[
\frac{2}{9a_m}\le\gamma_m\le\frac2{a_m},
\qquad
|\operatorname{Im}d_m|
\le\frac{a_m|z_m||f_m|}{(1+a_m/2)^2}.
\]

For every \(a>0\),

\[
\frac{a^2(1+9a/2)}{(1+a/2)^4}\le\frac{80}{a}.
\]

Therefore one may use

\[
C_L=
80\sup_{X\in\mathcal K}
\sum_{m\ge1}\frac{z_m^2|f_m(X)|^2}{m\mathfrak q^m}
<\infty.
\tag{26}
\]

Also

\[
|u_m|\le\frac{18|z_m||f_m|}{m}.
\tag{27}
\]

Thus the means \(u\) have uniformly bounded \(\sigma\)-norm, and their tails tend uniformly to zero, independently of large \(\Lambda\). These estimates identify the actual shifted Gaussian baseline; no comparison with an unrelated central density is used.

## Gaussian exterior and large tail

Let \(U_*=\sup\|u\|_\sigma<\infty\), and set \(\kappa=1/18\). For \(\zeta=\xi-Nu\), (11) and (19) give

\[
\mathbb E_{N,u,\gamma}
\exp\left[\frac{\kappa}{\Lambda}\|\zeta\|_\sigma^2\right]
\le
\prod_{m\ge1}(1-\tau^m/4)^{-1}
=:C_\sigma<\infty.
\tag{28}
\]

The analogous tail estimate, starting after a fixed mode \(J\), is

\[
\mathbb E_{N,u,\gamma}
\exp\left[
\frac{\kappa}{\Lambda\tau^{J+1}}
\|\zeta_{>J}\|_\sigma^2\right]
\le
\prod_{j\ge0}(1-\tau^j/4)^{-1}.
\tag{29}
\]

Choose \(R_*>U_*\) so that

\[
\kappa(R_*-U_*)^2>C_L+2.
\]

Then (24)–(28) show that the entire exterior
\(\|\xi\|_\sigma>R_*N\) contributes at most \(C e^{-2N^2/\Lambda}\) to the integral in (17).

Next choose a fixed \(J\) sufficiently large that

\[
\sup\|u_{>J}\|_\sigma\le\delta/4,
\qquad
\frac{\kappa\delta^2}{16\tau^{J+1}}>C_L+2.
\tag{30}
\]

If \(\|\xi\|_\sigma\ge\delta N\) but
\(\|\xi_{\le J}\|_\sigma<\delta N/2\), its tail has norm at least \(\delta N/2\), and the centered tail in (29) has norm at least \(\delta N/4\). Equations (24), (25), and (29) again give a bound \(C e^{-2N^2/\Lambda}\).

The constants \(R_*\) and \(J\) can be fixed **before** increasing \(\Lambda\): the bounds \(C_L\), (27), and \(\tau\) are independent of it. This order is important for the next uniform annulus gap. The finite head is only an estimate partition; every mode remains in (17).

## Complete macroscopic annulus

It remains to control

\[
\mathcal A_N=
\{\delta N\le\|\xi\|_\sigma\le R_*N,\quad
\|\xi_{\le J}\|_\sigma\ge\delta N/2\}.
\tag{31}
\]

Set \(y_m=\xi_m/N\). The Toeplitz symbol divided by \(N\) is \(V_d+iW_{d,y}\), where

\[
W_{d,y}(\theta)=
2\sum_m\frac{\operatorname{Im}d_m}{m}\cos(m\theta)
+2\operatorname{Re}\sum_m y_me^{im\theta}.
\tag{32}
\]

The family \(\|y\|_\sigma\le R_*\) is compact in every weaker analytic norm. Its fixed head in (31) gives a uniform nonzero phase-force bound. More explicitly,

\[
\int|W_{d,y}'|^2\frac{d\theta}{2\pi}
=2\sum_m|\operatorname{Im}d_m+m y_m|^2.
\tag{33}
\]

On the first \(J\) modes, \(\sum m^2|y_m|^2\) is bounded below by a positive multiple of \(\delta^2\); \(\operatorname{Im}d_m=O(\Lambda^{-1})\) there. Thus (33) has a fixed positive lower bound for all sufficiently large \(\Lambda\). Higher modes cannot cancel this bound in flat \(L^2\).

The real equilibrium densities remain at least \(a_*/2\). The [complete linear-source annulus theorem](toeplitz-annulus-debit.md), applied to this compact family, therefore gives a fixed \(d_*>0\) such that

\[
|T_N(d,\xi)|
\le
\exp\!\left[
N^2\left\{
\sum_m\frac{(\operatorname{Re}d_m)^2}{m}-d_*
\right\}
+O(N\log(N+1))
\right]
\quad(\xi\in\mathcal A_N).
\tag{34}
\]

Its proof estimates the full unitary integral, including the complete gauge complement. It is not an absolute Toeplitz estimate or a local saddle assertion.

By (24), the whole annulus contribution to (17) is bounded by

\[
B_\Lambda
\exp\left[
N^2(L_\Lambda-d_*)+O(N\log(N+1))
\right].
\tag{35}
\]

Choose \(\Lambda\) large enough that \(C_L/\Lambda<d_*/2\), after all previous fixed choices. This makes (35) exponentially small. The central, exterior, large-tail, and annulus regions now cover the entire infinite Gaussian field space.

Finally, the normalized complex Gaussian \(\nu_c\) has bounded total variation and exponentially small mass outside \(\|\xi\|_\sigma\le\delta N\). This follows from its precision \(m\operatorname{Re}c_m=m(1+\gamma_m)\) and the same Gaussian exponential-moment argument. Its full mass is exactly one. Equation (20) on the central region, together with (28)–(35) on its complete complement, proves

\[
\int\mathcal R_N(d,\xi)\,d\nu_c(\xi)
=1+O(e^{-cN}).
\tag{36}
\]

This establishes (8). All estimates are uniform on the compact holomorphic external neighborhood. There is no unevaluated auxiliary annulus, omitted scalar contact, or separately discarded high-mode source.

## Evaluated modulus and signed debit

The same proof applies with each \(f_m\) replaced by \(\operatorname{Re}f_m\) for the positive modulus integral of this very filter. Consequently its exact quadratic rate is

\[
\mathcal P_\Lambda^{\rm abs}(X)=
\sum_m\frac{a_mz_m^2\,\operatorname{Re}(f_m-1)}
{m(a_m-\operatorname{Re}(f_m-1))}.
\tag{37}
\]

The difference from the signed rate (9) is explicit and nonnegative:

\[
\boxed{
\mathcal P_\Lambda^{\rm abs}
-\operatorname{Re}\mathcal P_\Lambda
=
\sum_m
\frac{a_m^2z_m^2\,(\operatorname{Im}f_m)^2}
{m A_m\{A_m^2+(\operatorname{Im}f_m)^2\}},
\qquad
A_m=a_m-\operatorname{Re}(f_m-1)>0.}
\tag{38}
\]

This is an evaluated cancellation debit relative to the same filter's evaluated modulus. It is strictly positive at the completed witness because \(z_1\ne0\) and \(\operatorname{Im}f_1\ne0\). Unlike the earlier plateau filter, neither side of (38) has an unknown neighborhood-modulus baseline.

More strongly, the signed rate can lie below the action at the exact central density. Write \(F_m=f_m-1\). Since \(\mathfrak q>r_\rho\), the exact identity

\[
\frac{a_mF_m}{a_m-F_m}
=F_m+\frac{F_m^2}{a_m}
+\frac{F_m^3}{a_m(a_m-F_m)}
\]

can be summed, using \(\operatorname{Re}(a_m-F_m)\ge1+a_m/2\). It gives

\[
\boxed{
\mathcal P_\Lambda(X)=
\sum_m\frac{z_m^2F_m(X)}m
+\frac1\Lambda
\sum_m\frac{z_m^2F_m(X)^2}{m\mathfrak q^m}
+O(\Lambda^{-2}).}
\tag{39}
\]

The error is uniform on the compact neighborhood; its bound uses
\(\sum z_m^2/(m\mathfrak q^{2m})<\infty\).

For the global rational base,

\[
f_1(X_0)-1=\frac{128-240i}{169},
\qquad
\operatorname{Re}\!\left[(f_1(X_0)-1)^2\right]
=-\frac{41216}{28561}.
\tag{40}
\]

Choose, for example, \(\mathfrak q=e^{-1/(20M)}\), after making the fixed external complex neighborhood small enough that (4) holds. At the completed witness \(X_M^\pm\), the first mode in the real part of the coefficient of \(\Lambda^{-1}\) in (39) is negative. Every other occupied mode starts at \(M-1\), and their complete sum is \(O(M^{-1})\). Indeed their weights are geometric in \(k\), while \(\mathfrak q^{-kM}=e^{k/20}\) and \(\eta_M^2<2/3\).

Thus

\[
-\operatorname{Re}\sum_m
\frac{z_m^2F_m(X_M^\pm)^2}{m\mathfrak q^m}
=
\frac{41216}{28561}w_0+O(M^{-1})
=\frac{5152}{3315}B+O(M^{-1})>0
\tag{41}
\]

for sufficiently large fixed \(M\). Equations (39)–(41) evaluate a strict signed reduction below the **central** Haar/source action for sufficiently large fixed \(\Lambda\). The available proof requires \(\Lambda\) large and does not show that this reduction exceeds the pre-existing gravitational margin.

## Rank-dependent pinning baseline

There is also a simpler limiting baseline that does not produce a fixed cancellation debit. Take \(L_N=C\log N\) so that
\(N^2\sum_{m>L_N}|f_m|/m=o(1)\) uniformly on the external neighborhood, and replace \(a_m\) in (5) by \(N^{12}\) for \(m\le L_N\) and zero otherwise.

On \(\sum_{m\le L_N}|p_m-Nz_m|^2/m\le N^{-6}\), the entire physical exponent differs from
\(\sum_m f_m(N^2z_m^2-1)/m\) by \(o(1)\). Outside this set the filter is at most \(e^{-N^6}\), which dominates every fixed \(e^{O(N^2)}\) source bound. Analytic quantile nodes approximate all moments through \(L_N\) exponentially accurately; boxes of width \(N^{-9}\) have filter value \(1-o(1)\) and Haar rate \(-\sum z_m^2/m\). The matching upper rate follows from finite linear-trace exponential bounds. Therefore this rank-dependent filter has an eventually nonzero complete signed amplitude with exactly the central quadratic rate.

This pinning observation gives an evaluated baseline and an exact complement, but its cancellation debit vanishes as the filter strength diverges. The fixed-strength theorem (8) and the explicit debit (38) are the substantive signed extension.

## Original coefficient and remaining gauge current

The filter is independent of the fugacity variables, and (8) is uniform on a holomorphic neighborhood of the whole fixed external torus. Hence it can be used inside the original four-charge Cauchy integral with its exact monomial and normalization. A coefficient asymptotic still has to use the saddle structure of the evaluated function \(\mathcal P_\Lambda\), rather than reuse the unfiltered central action without adjustment.

The original scalar series was never continued outside its strict physical chamber. The Fourier-Gaussian representation is exact there; its later Toeplitz gauge graphs are complete pole-free linear-source integrals. Consequently this calculation omits no original scalar contact term.

The complementary coefficient from \(I_N^{\,1-\Phi}\) in (10) remains unevaluated. The two pieces can cancel after coefficient extraction. No original singlet lower rate, below-gravity full upper rate, or entropy counterexample follows from the filtered amplitude alone.
