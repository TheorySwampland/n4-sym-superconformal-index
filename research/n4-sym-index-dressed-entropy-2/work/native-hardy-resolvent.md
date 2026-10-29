# Native Hardy resolvent

Date: 2026-10-28. Fourteenth analytic batch, baseline `937bbcf`. **The actual canonically weighted Hardy contact error has an exact all-hole resolvent and an equivalent complete four-gauge integral. The latter gives a full quadratic upper cap with every Gaussian field and contact included.** The cap does not evaluate a zero or positive limiting rate. The actual four-slot transfer also identifies the missing step in the proposed dual-activity contraction: its first oscillator is unbounded before the rank walls, so a dual contraction cannot retain those walls without a proved transformation. The full native pressure remains unresolved. New derivations await independent review.

The unit entry and fourteenth coordination record were reread in full. The [native loop record](native-gauge-loop.md) fixes the target \(\mathfrak E_n\), not only its determinant reference. The Markdown style skill remains in use. This calculation uses no field, degree, return, trace, or quartet cutoff. It does not edit a report or perform a numerical scan.

## Target and original order

Retain the complete physical family
\[
x=ir,\quad r=e^{-\delta},\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=rp,\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\quad
g_m=(1-x^m)h_m,\quad f_m=x^m+g_m.
\tag{1}
\]
For independent standard complex Gaussians \(Z_m\), let
\[
V(z)=\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
(Z_mz^m+\overline Z_mz^{-m}),\qquad
K_Z=D_xT(e^V),\qquad X=x^4=r^4.
\tag{2}
\]
The complete four-step identity is
\[
K_Z^4=D_X\mathcal C_4T(e^W),
\qquad W=\sum_{j=0}^3V(x^{-j}z),
\]
\[
\mathcal C_4=
T(e^{V(x^{-3}z)})T(e^{V(x^{-2}z)})
T(e^{V(x^{-1}z)})T(e^{V(z)})T(e^W)^{-1}.
\tag{3}
\]
Its contact determinant and bulk activity are
\[
\det\mathcal C_4=e^{\sum_m A_m|Z_m|^2},\quad
A_m=h_m(3-x^{-m}-x^{-2m}-x^{-3m}),
\]
\[
H_m=h_m(1+x^{-m}+x^{-2m}+x^{-3m}),\qquad A_m+H_m=4h_m.
\tag{4}
\]
Write \(\mathcal N_n=(X;X)_nX^{-n(n-1)/2}\). The target is exactly
\[
\boxed{
\begin{split}
\mathfrak E_n={}&\mathcal N_n\int
\left[e_n(K_Z^4)
-\det\mathcal C_4\,e_n(D_XT(e^W))\right]d\gamma(Z),\\
\mathfrak A_n^{(4)}={}&\mathcal N_n\int e_n(K_Z^4)d\gamma,
\qquad \mathfrak E_n=\mathfrak A_n^{(4)}-\mathfrak B_n.
\end{split}
}
\tag{5}
\]
The canonical coefficient is taken before the original Gaussian integral. The previously completed reference satisfies
\[
\mathfrak B_n
=\prod_m(1-4h_m)^{-1}
+O_t(\delta^{-1}e^{-2n\delta}+e^{-cn}),
\qquad c=\tfrac12\log(6/5).
\tag{6}
\]
No bound on \(\mathfrak E_n\) is inferred from (6). The original \(SU(N)\) subtraction is unchanged in the physical one-rank interface
\[
I_N=e^{-\sum_m f_m/m}\,
x^{-N(N-1)/2}\int e_N(K_Z)\,d\gamma.
\tag{7}
\]
In particular, \(\mathfrak A_n^{(4)}\) is the specified fourth-power canonical current, not an original index at rank \(4n\).

## Exact all-hole resolvent

At a fixed field, put
\[
Q_Z=T(e^W)D_X,\qquad L_Z=\mathcal C_4^{-1}-I,
\qquad D_Z(s)=\det(I+sQ_Z).
\]
Here \(Q_Z\) and \(L_Z\) are trace class. Cyclicity and Fredholm determinant multiplicativity give
\[
\boxed{
\det(I+sK_Z^4)
=\det\mathcal C_4\,
\det(I+L_Z+sQ_Z).
}
\tag{8}
\]
Where \(I+sQ_Z\) is invertible, this is equivalently
\[
\boxed{
\det(I+sK_Z^4)
=\det\mathcal C_4\,D_Z(s)
\det\left[I+L_Z(I+sQ_Z)^{-1}\right].
}
\tag{9}
\]
The last determinant contains every thermal-hole contact. The whole right-hand side extends through every zero of \(D_Z\), by (8). A zero-free common charge circle is not assumed.

The exact error is therefore
\[
\boxed{
\mathfrak E_n=\mathcal N_n\int[s^n]\,
\det\mathcal C_4
\left\{\det(I+L_Z+sQ_Z)-\det(I+sQ_Z)\right\}d\gamma.
}
\tag{10}
\]
One may first use a finite Hardy section, where (8) is an ordinary determinant identity and the hole determinant is a finite sum of inverse minors. The section limit is then taken at the fixed field and canonical coefficient. Formula (10) retains the full ordered quantity; no termwise Gaussian integral of the unrestricted hole series is asserted.

## Actual four-wall identity

There is a direct finite-rank completion of (10). Let \(\mathcal F\) be the ordinary bosonic Schur Fock space, and \(P_n\) its orthogonal projection onto partitions of length at most \(n\). Write
\[
V_m=a_m/m,\qquad V_{-m}=b_m/m,
\]
and use the ordinary creation and annihilation vertices \(\Gamma_-(a)\), \(\Gamma_+(b)\). Cauchy–Binet gives the exact finite-rank Toeplitz minor identity
\[
\bigwedge^nT(e^V)
\longleftrightarrow
\Gamma_+(b)P_n\Gamma_-(a)
\quad\text{on }P_n\mathcal F.
\tag{11}
\]
The middle wall cannot be omitted. Already for \(n=1\), its vacuum matrix element is \(I_0(2\sqrt{a_1b_1})\); omitting it gives \(e^{a_1b_1}\).

The thermal grading contributes \(x^{n(n-1)/2}x^{L_0}\). Consequently the actual fourth-power canonical coefficient is
\[
\boxed{
e_n(K_Z^4)
=X^{n(n-1)/2}
\operatorname{Tr}_{\mathcal F}
\left[(x^{L_0}\Gamma_+(b)P_n\Gamma_-(a))^4\right].
}
\tag{12}
\]
There are four actual Schur walls on one cyclic Fock trace, and one shared physical Gaussian field. They are not four independently averaged copies.

The Gaussian integral can be completed after the finite-rank coefficient, without expanding the hole determinant. Let \(U_a\in U(n)\), \(a=0,1,2,3\), with cyclic indices, and put \(P_{a,m}=\operatorname{Tr}U_a^m\). Then
\[
\boxed{
\begin{split}
\mathfrak A_n^{(4)}
={}&(X;X)_n\int_{U(n)^4}
\exp\left[\sum_{m\ge1}\frac1m
\left\{
x^m\sum_{a=0}^3P_{a,m}P_{a+1,-m}
+g_m\left|\sum_{a=0}^3P_{a,m}\right|^2
\right\}\right]\prod_{a=0}^3dU_a.
\end{split}
}
\tag{13}
\]
This is an exact integral for the actual weighted current in (5), with all contacts included.

A direct proof uses four copies of the scalar Cauchy kernel in \(\operatorname{Tr}(\bigwedge^nK_Z)^4\). Each Cauchy determinant contributes \(x^{n(n-1)/2}\) and two Vandermonde factors. Around the full cycle, the Vandermonde factors combine into the four normalized Haar measures. The four conditional sources then share the same Gaussian, whose exact contraction is the second term in (13). Every denominator is away from zero on these unitary contours because \(|x|<1\). This proves the identity at fixed canonical rank before the Gaussian integral and justifies the complete mode limit by the geometric physical source envelope.

At \(g_m=0\), the four scalar Cauchy factors give
\(\sum_{\ell(\lambda)\le n}X^{|\lambda|}=(X;X)_n^{-1}\), checking the normalization in (13).

## Complete quadratic cap

The full signed integral (13) admits a uniform quadratic upper cap. This is an estimate of the actual all-hole current, not a selected field or return family.

Let \(S\) be the cyclic permutation matrix on four colors, and let \(J\) be the all-ones matrix. The source in each mode has matrix
\[
B_m=x^mS+g_mJ.
\tag{14}
\]
Since \(S\) and \(J\) commute and are unitarily diagonalizable, its Hermitian part has common-color eigenvalue
\[
\mu_m=\operatorname{Re}x^m+4\operatorname{Re}g_m
\tag{15}
\]
and three other eigenvalues \(\operatorname{Re}(x^m\omega)\), \(\omega\in\{i,-1,-i\}\).

For \(r\ge999/1000\), every mode and color other than the common first color has upper eigenvalue at most \(r^{m/2}<1\). Here are the complete checks. The three other colors are bounded by \(r^m\). For \(4\nmid m\), \(m\ge3\), use \(\operatorname{Re}x^m\le0\) and
\[
4|g_m|\le\frac{2816}{75}t^m<r^{m/2}.
\tag{16}
\]
The last inequality follows already at \(m=3\) from \(tr^{-1/2}<251/1000\), and improves geometrically. For \(4\mid m\), the physical \(h_m\) is real positive and \(h_m\le8t^m\). Thus
\[
\mu_m=r^m+4(1-r^m)h_m\le r^{m/2},
\]
because \(64(tr^{-1/2})^m\le1\). Finally, the common second mode is strictly negative:
\[
\boxed{
\mu_2=4\operatorname{Re}f_2+3r^2\le-\frac53.
}
\tag{17}
\]
This follows from the inherited full physical estimate \(\operatorname{Re}f_2\le-7/6\). The common first eigenvalue is \(\mu_1=4\operatorname{Re}g_1\).

The required matrix-valued positive character estimate is
\[
\int_{U(n)^4}\exp\left[
\sum_m\frac1m\mathbf P_m^*R_m\mathbf P_m\right]dU^4
\le\prod_m\det(I-R_m)^{-1},
\tag{18}
\]
for positive Hermitian matrices \(0\le R_m<I\) with summable trace. To prove it, linearize each positive quadratic form with a four-component Gaussian. Each Haar integral is a finite-row Schur sum, bounded by its full Cauchy sum. The final Gaussian integral is exactly the determinant product in (18). Finite mode truncation and monotone convergence retain the full sequence.

In both the common first color and the common second color use the reference eigenvalue \(v=1-n^{-2}\), and retain the positive parts of the other eigenvalues. Thus the second-mode comparison also retains its Haar quadratic cost, in addition to the negative physical contribution (17). In all other modes retain the entire positive part. The right-hand side of (18) is then at most
\[
n^4\exp\left[\frac{4\pi^2}{3\delta}\right].
\tag{19}
\]
All scalar colors approaching the unit circle remain in this product.

Define the common trace magnitude
\[
u=\frac1{4n}\left|\sum_{a=0}^3P_{a,1}\right|\in[0,1].
\]
Applying the elementary unit-circle moment inequality to all \(4n\) eigenvalues gives
\[
\frac1{4n}\left|\sum_aP_{a,2}\right|
\ge(2u^2-1)_+.
\tag{20}
\]
After (18), the remaining exponent divided by \(n^2\) is bounded by
\[
\mathcal J_c(u)=4cu^2-\frac{16}{3}(2u^2-1)_+^2,
\qquad c=4\operatorname{Re}g_1-1,
\tag{21}
\]
apart from a factor \(e^6\) accounting for \(1-v=n^{-2}\) in both modes. Indeed, the two corrections are at most \(4\) and \(2\), respectively. No gauge subset is deleted in this maximization.

For both physical bounds used below, the maximum in (21) occurs at \(u^2=1/2+3c/32<1\), and its value is \(2c+3c^2/16\). For \(t=1/4\), use \(\operatorname{Re}g_1<51/40\), hence \(c<41/10\), to obtain
\[
\sup_u\mathcal J_c(u)\le\frac{18163}{1600}.
\tag{22}
\]
For \(t=2/9\), the sharper exact bound \(\operatorname{Re}g_1<131/125\) gives \(c<399/125\), and
\[
\sup_u\mathcal J_c(u)
\le2c+\frac3{16}c^2
\le\frac{2073603}{250000}.
\tag{23}
\]
Equations (13) and (18)–(23) prove the complete bound
\[
\boxed{
|\mathfrak A_n^{(4)}|
\le e^6 n^4
\exp\left[\frac{4\pi^2}{3\delta}+C_tn^2\right],
\qquad
C_{1/4}=\frac{18163}{1600},\quad
C_{2/9}=\frac{2073603}{250000}.
}
\tag{24}
\]
The factor \((X;X)_n\le1\) was retained until this last upper estimate. The canonical reference (6) is bounded, so the actual weighted error satisfies the same upper quadratic cap. In particular, at \(\delta_n=1/\log(n+e)\),
\[
\boxed{
\limsup_{n\to\infty}\frac1{n^2}
\log(1+|\mathfrak E_n|)\le C_t.
}
\tag{25}
\]
This completes every thermal-hole contact and every Gaussian field at the stated upper scale. It does not claim that either rational constant is the signed pressure, or that the actual error has positive pressure.

## Why the dual ratio is insufficient by itself

The attractive prospective activity after the determinant tilt is
\[
h_m^- =\frac{h_m}{1-A_m}.
\tag{26}
\]
At the exact root in a nonresonant mode, \(A_m=4h_m\), and
\[
\left|\frac{4h_m}{1-4h_m}\right|<1
\quad\Longleftrightarrow\quad
\operatorname{Re}h_m<\frac18.
\tag{27}
\]
The physical first mode satisfies this strict root inequality. It is useful evidence for a possible dual representation, but it is not a norm estimate for the actual four walls in (12).

The coefficientwise Gaussian-integrated four-slot transfer has the matrices (14), not \(4h_m^-J/4\). Its physical value is supplied by the ordered integral (13), rather than an unproved trace-class interchange. In the common first oscillator, its eigenvalue is
\[
\boxed{\lambda_1=x+4g_1,\qquad
\operatorname{Re}\lambda_1=4\operatorname{Re}g_1>4.}
\tag{28}
\]
The last physical inequality follows from the exact source bound \(\operatorname{Re}g_1>1\). Its bosonic second quantization is unbounded on the unrestricted common-mode number states. Thus ordinary trace-class domination with unchanged Schur walls cannot be read off from (27).

The formal all-wall-free trace has the determinant
\[
\det(I-B_m)
=(1-x^{4m})(1-4h_m).
\tag{29}
\]
Its analytic value reproduces the known stable reference, but the ordinary trace series is outside its convergence disk in the first common oscillator. The finite rank walls are essential to the actual continued current. A transformation to the dual activity must transport those walls, including their resulting weights or boundary currents. Neither a scalar Gaussian precision change nor the small modulus in (27) performs that transport.

## Remaining estimate

The exact resolvent (10), four-wall trace (12), and four-gauge integral (13) are three forms of the same weighted current. The complete upper estimate (24)–(25) is for that actual current. It is not a new cutoff or a separately assigned quartet packet.

The desired sharp signed estimate remains open. A possible next step is a proved wall transformation for (26), or a signed asymptotic for the full cyclic four-gauge model (13). Any such argument must retain the unstable common oscillator, all scalar colors, and the original correlated one-rank extraction. The quartic relation still mixes four ranks before the shared Gaussian average. No new original-index pressure, coefficient-window rate, equality region, or counterexample follows from the present cap.
