# Radial transport of the canonical Gaussian contribution

Date: 2026-10-28. Eighth analytic batch. Status: exact transport of every radial Gaussian restriction between the asymmetric and balanced physical fields, with full-mode completion and the original fixed-rank coefficient retained. This supplies the transport needed by the evaluated quarter-root estimate in [integrated-canonical-average.md](integrated-canonical-average.md). The new derivation awaits independent review.

The full unit entry and current seven-batch report were reread. The Markdown style skill remains in use. No report edit, commit, deletion, numerical scan, or delegation was performed.

## Exact statement

Fix a physical fugacity point

\[
|x|=r<1,\qquad |u|=|v|=|p|=t<1,\qquad q=xuv/p,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

Let \(Z_m=R_me^{i\phi_m}\) be independent standard circular complex Gaussians. The radii have density \(2R_me^{-R_m^2}\,dR_m\), and the angles are independent uniform circle variables. Put

\[
W_0=\sum_{m\ge1}\sqrt{\frac{|h_m|}{m}}\,R_m.
\tag{2}
\]

Retain the asymmetric physical field used to define the current Gaussian remainder:

\[
V_{\rm a}(z)
=\sum_{m\ge1}\sqrt{\frac{h_m}{m}}
\left[(1-x^m)Z_mz^m+\overline{Z_m}z^{-m}\right].
\tag{3}
\]

The balanced field is

\[
V_{\rm b}(z)
=\sum_{m\ge1}\sqrt{\frac{g_m}{m}}
\left[Z_mz^m+\overline{Z_m}z^{-m}\right].
\tag{4}
\]

Either consistent square-root choice is allowed in each field. For \(j\in\{{\rm a},{\rm b}\}\), define the actual conditional \(SU(N)\) amplitude

\[
\begin{aligned}
\mathcal J_{N,j}(Z)
={}&(1-x)e^{-G}
\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{x^m}{m}
|P_m(U)|^2\right]\\
&\hspace{25mm}\times
\exp\left[\sum_{k=1}^N V_j(z_k)\right]dU,
\end{aligned}
\qquad P_m(U)=\operatorname{Tr}U^m.
\tag{5}
\]

The full Gaussian expectation of either expression is the original index. The stronger restricted statement is

\[
\boxed{
\mathbb E\!\left[\Psi(R_1,R_2,\ldots)\,
\mathcal J_{N,{\rm a}}(Z)\right]
=
\mathbb E\!\left[\Psi(R_1,R_2,\ldots)\,
\mathcal J_{N,{\rm b}}(Z)\right]}
\tag{6}
\]

for every bounded measurable radial function \(\Psi\). More generally, (6) holds whenever

\[
\mathbb E\left[|\Psi|e^{3NW_0}\right]<\infty.
\tag{7}
\]

In particular, (6) preserves the exact original restrictions

\[
\Psi=\mathbf1_{\{N/200<W_0<10N\}},\qquad
\Psi=\mathbf1_{\{W_0\ge R\}},
\tag{8}
\]

and arbitrary further bounded radial weights. The same \(W_0\), including its physical-phase dependence through \(h_m\), appears on both sides. The fields in (3) and (4) are not equal samplewise; their radial restricted signed averages are equal.

## Conditional angle calculation

Introduce the entire function

\[
\mathfrak B(z)=\sum_{k=0}^\infty\frac{z^k}{(k!)^2}.
\tag{9}
\]

For any complex \(a,b\) and \(R\ge0\), direct integration of the convergent exponential series gives

\[
\frac1{2\pi}\int_0^{2\pi}
\exp\left(aRe^{i\phi}+bRe^{-i\phi}\right)d\phi
=\mathfrak B(abR^2).
\tag{10}
\]

Thus this angle integral depends only on the product \(ab\), including its complex phase. No modulus of \(ab\) has been substituted.

At a fixed original-contour gauge matrix, the \(m\)-th coefficients in (3) are

\[
a_m^{\rm a}
=(1-x^m)\sqrt{h_m/m}\,P_m(U),
\qquad
b_m^{\rm a}
=\sqrt{h_m/m}\,P_{-m}(U).
\]

The corresponding coefficients in (4) are

\[
a_m^{\rm b}
=\sqrt{g_m/m}\,P_m(U),
\qquad
b_m^{\rm b}
=\sqrt{g_m/m}\,P_{-m}(U).
\]

Their products agree exactly:

\[
a_m^{\rm a}b_m^{\rm a}
=a_m^{\rm b}b_m^{\rm b}
=\frac{g_m}{m}|P_m(U)|^2.
\tag{11}
\]

Independent angle integration therefore gives the same complete conditional factor,

\[
\boxed{
\mathbb E_\phi
\exp\left[\sum_{k=1}^N V_j(z_k)\right]
=\prod_{m\ge1}
\mathfrak B\left(\frac{g_mR_m^2}{m}|P_m(U)|^2\right),
\qquad j\in\{{\rm a},{\rm b}\}.}
\tag{12}
\]

The radii remain unintegrated in (12). Consequently any measurable radial event can be kept in place throughout the argument.

## Full-mode completion

On a strict transverse torus, the physical coefficients satisfy an exponential envelope. For the range \(t\le1/4\) used in the current task, the established simple bound is

\[
|h_m|\le8t^m.
\tag{13}
\]

Hence \(W_0<\infty\) almost surely. At each such radial sample, the original-circle Fourier norms satisfy

\[
\|V_{\rm a}\|_{\mathcal W_0}
\le3W_0,\qquad
\|V_{\rm b}\|_{\mathcal W_0}
\le2\sqrt2\,W_0\le3W_0.
\tag{14}
\]

These bounds are uniform in all Gaussian angles and gauge eigenvalues. The full linear fields therefore converge uniformly on both circles before any integration is taken.

The product in (12) is also a genuine infinite product. Indeed,

\[
\sum_m\left|\frac{g_mR_m^2}{m}|P_m(U)|^2\right|
\le2N^2\sum_m\frac{|h_m|}{m}R_m^2
\le2N^2W_0^2<\infty.
\tag{15}
\]

Using either (10) or its nonnegative series majorant gives

\[
\left|
\prod_m\mathfrak B\left(\frac{g_mR_m^2}{m}|P_m(U)|^2\right)
\right|
\le
\exp\left[
2N\sum_m\sqrt{\frac{|g_m|}{m}}R_m
\right]
\le e^{2\sqrt2NW_0}.
\tag{16}
\]

Taking the modulus of only the scalar reference in (5) and then integrating it exactly gives the common fixed-rank envelope

\[
\boxed{
|\mathcal J_{N,j}|
\le B_N(t,r)e^{3NW_0},\qquad
B_N(t,r)=\frac{|1-x|e^{-\operatorname{Re}G}}{(r;r)_N},
\quad j\in\{{\rm a},{\rm b}\}.}
\tag{17}
\]

Every fixed positive exponential moment of \(W_0\) is finite. In the present range, the established Rayleigh bound is

\[
\log\mathbb E e^{sW_0}
\le s\mu+\frac{s^2\mathcal A}{4},
\qquad
\mathcal A=\sum_m\frac{|h_m|}{m}\le\frac83,\quad \mu<3.
\tag{18}
\]

Equations (14)–(18) justify finite-mode approximation, original gauge integration, angle integration, and the final radial integral at fixed rank. In a finite-mode approximation, the full \(\Psi(R_1,R_2,\ldots)\) is kept unchanged; the original event is not replaced by a truncated-field event. Dominated convergence then proves (6) without changing the cutoff.

This also proves the statement for any radial \(\Psi\) satisfying (7). In particular, linear radial Chernoff weights \(e^{sW_0}\), \(s\in\mathbb R\), may be retained. A quadratic radial tilt requires its own integrability margin; (6) does not create one.

## Fixed-rank exterior coefficient

The transport can be stated directly in the requested canonical notation. Let

\[
K_j=D_xT(e^{V_j}),\qquad
D_xe_\ell=x^\ell e_\ell,\qquad
E_N=\frac{N(N-1)}2.
\]

For each completed fixed field, the scalar Cauchy identity is

\[
[s^N]\det(I+sK_j)
=x^{E_N}
\int_{U(N)}
\exp\left[\sum_m\frac{x^m}{m}|P_m(U)|^2\right]
\exp\left[\sum_kV_j(z_k)\right]dU.
\tag{19}
\]

Thus (6) is equivalently the exact exterior-coefficient identity

\[
\boxed{
\mathbb E\!\left[
\Psi\,[s^N]\det(I+sK_{\rm a})\right]
=
\mathbb E\!\left[
\Psi\,[s^N]\det(I+sK_{\rm b})\right].}
\tag{20}
\]

The coefficient is extracted before Gaussian averaging. Equation (20) does not assert convergence or equality of the Gaussian-averaged grand-rank determinants. Its proof uses the fixed-rank original gauge integral (19), not a termwise exchange of an unbounded rank sum.

Multiplication by the original prefactor \((1-x)e^{-G}x^{-E_N}\) returns (6). Therefore the scalar normalization, canonical rank, complete physical source, and singlet subtraction are all preserved.

## Evaluated quarter-root consequence

The companion [integrated-canonical-average.md](integrated-canonical-average.md) proves an integrated balanced-field estimate on the physical region

\[
t\le\frac14,\quad 0<\delta\le\frac1{10},\quad
x=\pm i\,e^{-\delta+i\eta},\quad
|\eta|\le\frac{\delta}{4},\quad
\frac{|g_1|+\operatorname{Re}g_1}{2}\le\frac45,
\tag{21}
\]

with every physical transverse phase satisfying the displayed source condition allowed. Its complete Gaussian tilt supplies, for every radial \(|\Psi|\le\mathbf1_{\{W_0\ge R\}}\), the bound

\[
\left|\mathbb E[\Psi\,\mathcal J_{N,{\rm b}}]\right|
\le C_t\exp\left[A_t(\delta)-\frac{R^2}{32}\right],
\]
\[
A_t(\delta)
=16\sum_{m\ge1}
\frac{e^{-m\delta}+(128/7)t^m}{1-e^{-m\delta}}
=O_t\!\left(\delta^{-1}\log(1/\delta)\right).
\tag{22}
\]

The evaluated activity inequality and the Gaussian tilt are proved in that companion; they are not inferred from the formal product (12). Applying the exact identity (6) transfers (22) to the original asymmetric contribution defining the common remainder.

In particular, at \(\delta_N=1/\log(N+e)\) and the exact retained annulus in (8), take \(R=N/200\). The complete original annulus contribution on (21) then satisfies

\[
\boxed{
\limsup_N\frac1{N^2}
\log\sup_{\text{region }(21)}
\left|
\mathbb E\!\left[
\mathbf1_{\{N/200<W_0<10N\}}\mathcal J_{N,{\rm a}}
\right]\right|
\le-\frac1{1\,280\,000}.}
\tag{23}
\]

The equality (6) is pointwise in physical fugacities, including the dependence of \(W_0\) on their phases. It therefore also preserves every subsequent physical-phase restriction and the original four-charge Cauchy extraction. No intersection of independent, differently defined Gaussian events is introduced.

The same companion gives an entire-circle estimate on four Schur phase bands. At width \(1/20\), their full-index upper pressure is at most \(7/400\), and their original annulus upper rate is at most \(7/400-1/1280000\). The latter statement again uses (6), so it applies to the exact original asymmetric radial restriction. The complete finite-radius statement and the explicit \(q\)-radius correction are in equations (6) and (34)–(36) of that companion.

## Scope

The raw and clipped pointwise cycle envelopes remain false on the previously exhibited physical fields. Their failure is compatible with (6): conditional angle integration preserves complex products, while the subsequent radial integration can cancel macroscopic fixed-field growth.

The useful new input is exact transport of a radial restriction, which makes an evaluated balanced-field Gaussian estimate apply to the actual retained asymmetric current. It does not, by itself, bound the generic quarter-root transverse complement or the whole scalar phase torus. The full Gaussian-integrated canonical comparison outside the companion's evaluated region remains open.
