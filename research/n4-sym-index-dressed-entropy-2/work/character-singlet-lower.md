# The complete forbidden-character assembly

Date: 2026-10-28. Status: analytic reduction of the physical signed norm to a finite ordinary-Schur assembly; no positive gravitational lower rate is established. The root entry, current report, authoritative problem, and [singlet compression](singlet-compression.md) were read. This continuation uses no numerical calculation or independent review.

## Result

The exact SU(\(N\)) coefficient entropy is carried by the complete forbidden-partition tail of the ordinary Schur expansion. The rank-independent stable gas can be removed with subquadratic error in every original charge prefix and in the whole four-charge Gaussian norm. In that tail, every symmetric degree \(d=o(N^2)\) can also be removed with subquadratic error.

After truncating the original physical charge to \(j(a)\le HN^2\), the retained object is the explicit finite signed assembly

\[
\mathsf P_{j\le HN^2}\,E(X)
\sum_{d}\sum_{\substack{\lambda\vdash d\\\ell(\lambda)>N}}
\sum_{\nu\vdash d}
\frac{\chi^\lambda(\nu)^2}{z_\nu}
\prod_m f(X^m)^{\nu_m},
\tag{1}
\]

where the retained degrees are macroscopic and at most \(HN^2/2\), and the complete SU factor \(E=\operatorname{PE}[-f]\) remains inside the coefficient extraction. There are only \(\exp[O_H(N)]\) diagram/cycle pairs. The character-square weights are nonnegative and bounded after summation over diagrams; the physical source products in (1) still have signed coefficients.

Thus (1) is a concrete finite gauge-singlet calculation with the same original entropy rates. It gives an alternative to the growing-rank Hall–Littlewood trace and to a Casimir projection of the unintegrated gauge kernel. Its completed coefficient norm has not yet been evaluated. No isolated diagram or cycle term is asserted to survive the remaining physical cancellations.

## Exact character formula

Write \(X=(x_1,x_2,x_3,p)\), \(q=x_1x_2x_3/p\), and \(f_m=f(X^m)\). Define

\[
E(X)=\exp\!\left[-\sum_{m\ge1}\frac{f_m}{m}\right].
\tag{2}
\]

The original SU index is \(E(X)\mathcal Z_N(X)\), where

\[
\mathcal Z_N(X)=\int_{U(N)}
\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}
|\operatorname{Tr}U^m|^2\right]dU.
\tag{3}
\]

This is exact because the integrand depends only on eigenvalue ratios, so normalized SU and U Haar integration agree after the adjoint singlet is removed by (2).

For a cycle partition \(\nu=(1^{\nu_1}2^{\nu_2}\cdots)\), put

\[
|\nu|=\sum_m m\nu_m,
\qquad z_\nu=\prod_m m^{\nu_m}\nu_m!,
\qquad f_\nu=\prod_m f_m^{\nu_m}.
\]

Expanding the exponential in (3), then using the Frobenius expansion
\(p_\nu=\sum_{\lambda\vdash|\nu|}\chi^\lambda(\nu)s_\lambda\)
and U(\(N\)) Schur orthogonality, gives

\[
\boxed{
\mathcal Z_N
=\sum_{d\ge0}\sum_{\nu\vdash d}k_N(\nu)f_\nu,
\qquad
k_N(\nu)=\frac1{z_\nu}
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)\le N}}
\chi^\lambda(\nu)^2.}
\tag{4}
\]

All symmetric-group characters here are real integers. Column orthogonality gives

\[
\sum_{\lambda\vdash d}\chi^\lambda(\nu)^2=z_\nu,
\qquad 0\le k_N(\nu)\le1.
\tag{5}
\]

In particular, \(k_N(\nu)=1\) when \(d\le N\). Define

\[
\tau_N(\nu)=1-k_N(\nu)
=\frac1{z_\nu}
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)>N}}
\chi^\lambda(\nu)^2.
\tag{6}
\]

Then \(0\le\tau_N(\nu)\le1\). For every \(d>N\), the column partition \((1^d)\) is excluded and its character is a sign, so \(\tau_N(\nu)\ge1/z_\nu>0\). This is positivity of a gauge weight, not positivity of a physical index coefficient.

At fixed original physical grading, all sums in (4) are finite: every monomial of \(f_m\) has grading at least \(2m\). Hence (4) is a coefficientwise identity in exactly the original expansion chamber, independent of analytic continuation or convergence of an ungraded partition sum.

## Stable gas and exact difference

Summing all cycle partitions without the rank restriction gives

\[
\mathcal Z_\infty(X)
=\sum_\nu f_\nu
=\prod_{m\ge1}(1-f_m)^{-1}
=\frac{(p;p)_\infty(q;q)_\infty}
{(x_1;x_1)_\infty(x_2;x_2)_\infty(x_3;x_3)_\infty}.
\tag{7}
\]

The last equality uses the complete physical identity

\[
1-f_m=\frac{(1-x_1^m)(1-x_2^m)(1-x_3^m)}
{(1-p^m)(1-q^m)}.
\]

Define the stable SU gas and the full finite-rank defect by

\[
\mathcal S(X)=E(X)\mathcal Z_\infty(X),
\qquad
\mathcal T_N(X)=E(X)
\sum_{d\ge N+1}\sum_{\nu\vdash d}\tau_N(\nu)f_\nu(X).
\tag{8}
\]

Then

\[
\boxed{\mathcal I_N=\mathcal S-\mathcal T_N.}
\tag{9}
\]

No factor has been dropped. In particular, the SU convolution in \(E\) remains inside both terms of (9); a claim about its coefficient norm alone would not permit removal of its physical charge shifts.

## Full four-charge estimate for the stable gas

Let \(j(a)=2(a_1+a_2+a_3)+3a_4\), and let

\[
\|F\|_b=\sum_a|[X^a]F|e^{-bj(a)},\qquad b>0.
\]

All relevant series are supported in the original positively graded semigroup, so these absolute norms are submultiplicative. On the physical grading torus,

\[
|x_i|=e^{-2b},\qquad |p|=|q|=e^{-3b},
\]

the complete single-letter coefficient majorant is

\[
F_m(b)=
\frac{3e^{-2bm}+3e^{-4bm}+2e^{-3bm}+2e^{-6bm}}
{(1-e^{-3bm})^2}.
\tag{10}
\]

This follows by expanding the physical denominator and retaining every original monomial. Collisions after \(q=x_1x_2x_3/p\) can only reduce the coefficient norm. For \(s=bm>0\),

\[
F_m(b)\le\frac{10e^{-2s}}{(1-e^{-3s})^2}
\le\frac{10}{b^2m^2},
\tag{11}
\]

using \(1-e^{-3s}\ge3s/(1+3s)\) and \(1+3s\le3e^s\). Consequently,

\[
\log\|E\|_b\le\sum_m\frac{F_m(b)}m
\le\frac{10\zeta(3)}{b^2}.
\tag{12}
\]

For the Euler product in (7),

\[
\log\|\mathcal Z_\infty\|_b
\le2\sum_{m\ge1}e^{-3bm}
 +3\sum_{m\ge1}-\log(1-e^{-2bm})
\le\frac{2/3+\pi^2/4}{b}.
\tag{13}
\]

Thus, for \(0<b\le1\),

\[
\|\mathcal S\|_b\le e^{A/b^2},
\qquad A=10\zeta(3)+2/3+\pi^2/4.
\tag{14}
\]

For the complete physical prefix \(j(a)\le J\), optimization of
\(e^{bJ}\|\mathcal S\|_b\) therefore proves

\[
\boxed{\log\bigl(1+\|\mathcal S\|_{j\le J}\bigr)
=O\bigl((J+1)^{2/3}\bigr).}
\tag{15}
\]

The bound is rank-independent. At \(J=O(N^2)\), it is subquadratic in rank and covers every four-charge point of that prefix.

For the whole Gaussian norm, write \(\beta=b(2,2,2,3)\). Since
\(|[X^a]\mathcal S|\le\|\mathcal S\|_b e^{\beta\cdot a}\), completing the square gives

\[
\begin{aligned}
\|\mathcal S\|_{N,\kappa,\alpha}
\le{}&\|\mathcal S\|_b
\left(1+\sqrt{\frac{\pi N^2}{2\kappa}}\right)^2\\
&\times\exp\left[N^2\left(
bj(\alpha)+\frac{21b^2}{4\kappa}\right)\right].
\end{aligned}
\tag{16}
\]

Here the norm is the square root of the four-charge weighted coefficient sum. Take \(N\to\infty\) at fixed \(b>0\), then let \(b\downarrow0\). Equation (16) proves

\[
\boxed{
N^{-2}\log\bigl(1+\|\mathcal S\|_{N,\kappa,\alpha}\bigr)
\longrightarrow0.}
\tag{17}
\]

The conclusion is locally uniform in \(\alpha\) and uniform for \(\kappa\ge\kappa_0>0\). It controls the entire charge tail. Combining (9), (15), and (17) with the added-one triangle inequality proves that \(\mathcal T_N\) has exactly the same two local-window rates and the same two positive Gaussian pressure envelopes as the original index. The overall minus sign in (9) has no effect on these norms.

## Subquadratic symmetric degree is removable

Let \(\mathcal T_N^{\le D}\) denote (8) with only \(d\le D\) retained. Any selection of forbidden diagrams or cycle types obeys the following majorant, because the weights in (6) lie in \([0,1]\):

\[
\boxed{
\|\mathcal T_N^{\le D}\|_b
\le e^{10\zeta(3)/b^2}
(D+1)e^{\pi\sqrt{2D/3}}
\left(\frac{10}{b^2}\right)^D,
\qquad0<b\le1.}
\tag{18}
\]

Indeed, (11) bounds each cycle product by
\((10/b^2)^{\ell(\nu)}\le(10/b^2)^D\), while the number of partitions through degree \(D\) is at most \((D+1)e^{\pi\sqrt{2D/3}}\). The factor in (12) retains the full SU convolution.

Put \(n=N^2\), let \(D_N=o(n)\), and choose

\[
b_N=\max\{n^{-1/3},D_N/n\}.
\tag{19}
\]

Then \(b_N\to0\), and every term in the logarithm of the right side of (18) is \(o(n)\). If \(D_N\ge n^{2/3}\), the only potentially large term is
\(D_N\log(10n^2/D_N^2)=o(n)\); if \(D_N<n^{2/3}\), it is at most \(O(n^{2/3}\log n)=o(n)\). The same square completion as (16), now with \(b_N\), adds only

\[
n b_Nj(\alpha)+\frac{21n b_N^2}{4\kappa}=o(n)
\]

on compact centers and \(\kappa\ge\kappa_0\). Therefore

\[
\boxed{
\log\bigl(1+\|\mathcal T_N^{\le D_N}\|_{j\le HN^2}\bigr)=o(N^2),
\qquad
\log\bigl(1+\|\mathcal T_N^{\le D_N}\|_{N,\kappa,\alpha}\bigr)=o(N^2).}
\tag{20}
\]

The degree cutoff counts the ordinary symmetric-function degree \(d=|\nu|\). It is neither the Hall–Littlewood partition length nor the regular-source insertion count used elsewhere in this unit.

There is also a fixed-fraction statement. For \(D_N=\lfloor\varepsilon n\rfloor\), use \(b=\varepsilon\), \(0<\varepsilon\le1\). The normalized Gaussian error is bounded above by

\[
\varepsilon\log\frac{10}{\varepsilon^2}
 +\varepsilon\max\{0,\sup_{\alpha\in\mathcal K}j(\alpha)\}
 +\frac{21\varepsilon^2}{4\kappa_0},
\tag{21}
\]

which tends to zero as \(\varepsilon\downarrow0\). The rank limit is taken before this last fraction limit. No monotonicity of a signed partial sum is assumed.

## Finite physical assembly

At a charge prefix \(j\le M\), the minimum grading of \(f_\nu\) is \(2|\nu|\), and \(E\) has nonnegative grading. Thus the exact defect is

\[
\boxed{
\mathsf P_{j\le M}\mathcal T_N
=\mathsf P_{j\le M}E(X)
\sum_{d=N+1}^{\lfloor M/2\rfloor}
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)>N}}
\sum_{\nu\vdash d}
\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu(X).}
\tag{22}
\]

The number of diagram/cycle pairs in (22) is at most

\[
\sum_{d\le\lfloor M/2\rfloor}p(d)^2
\le(\lfloor M/2\rfloor+1)
\exp\left(2\pi\sqrt{M/3}\right).
\tag{23}
\]

At \(M=HN^2\), this is \(\exp[O_H(N)]\). Each physical coefficient of the source products and of \(E\) is a finite exact rational or integer convolution. Gauge integration has already been completed into the explicitly known symmetric-group characters.

The full Gaussian-tail argument in [singlet-compression.md](singlet-compression.md) applies to the original index; (16) supplies its stable-gas counterpart. Thus, on compact centers and \(\kappa\ge\kappa_0\), increasing a fixed \(H\) makes the Gaussian norm of the omitted physical charge tail arbitrarily exponentially small. Equations (17) and (20) then permit removal of the stable gas and any degree range \(d\le D_N=o(N^2)\). The remaining finite sum (22), with those low degrees removed, has exactly the original positive Gaussian pressure envelopes. The strong-localization limit recovers the original two local rates.

This reduction uses a physical charge truncation, not an unqualified truncation in an auxiliary fugacity. The coefficient projection in (22) stays outside the complete SU factor and source assembly, so all original scalar and transverse shifts are retained.

## Sign and normalization

The first forbidden degree is explicit. At \(d=N+1\), only the column diagram \((1^{N+1})\) is forbidden, so

\[
\sum_{\nu\vdash N+1}\tau_N(\nu)f_\nu
=\sum_{\nu\vdash N+1}\frac{f_\nu}{z_\nu}
=h_{N+1}[f].
\tag{24}
\]

At its minimum physical grading \(2N+2\), only scalar letters contribute. Hence the first finite-rank correction to the stable SU gas is exactly

\[
[j=2N+2]\,(\mathcal I_N-\mathcal S)
=-h_{N+1}(x_1,x_2,x_3).
\tag{25}
\]

Equation (25) is a nonzero fully assembled physical correction, including all three scalar flavors. Its charge is only linear in \(N\), so it does not supply a positive quadratic entropy or an interior counterexample.

Positivity does not extend from the gauge weights to the physical source blocks. On the exact two-scalar coefficient specialization \(f=x+u-xu\), one has \(E=(1-x)(1-u)/(1-xu)\), and

\[
[x^2u^2]\,E f_1^2=9,
\qquad
[x^2u^2]\,E f_2=-1.
\tag{26}
\]

These follow by direct multiplication. Thus the source vectors entering a squared coefficient norm can have negative cross terms even after the complete SU factor is restored. A diagonal sum of their squares would still be a different observable.

## Remaining lower-bound problem

No full original coefficient lower rate greater than zero has been obtained here. The result isolates the following exact target: evaluate the completed four-charge coefficient norm of (22) in the regime \(d=O(N^2)\), \(\ell(\lambda)>N\), with the complete signed physical source and SU convolution retained. Subexponentially many character blocks do not prevent their cancellation.

The ordinary Schur formula (4) follows directly from Frobenius expansion and Haar orthogonality and is standard background; the general matrix-integral setting is also discussed in [Huang, arXiv:2610.18452v1](https://arxiv.org/html/2610.18452v1#S2.SS3). The stable product (7) is likewise an established formal large-rank expression. The continuation proved here is the complete four-charge and whole-Gaussian negligible-error transfer, the removal of subquadratic ordinary symmetric degree, and the resulting finite physical assembly with an explicit retained sign structure. These deductions await separately commissioned review.
