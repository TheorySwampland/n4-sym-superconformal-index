# Compact source decoupling

Date: 2026-10-17. This note gives the quantitative Hubbard–Stratonovich step needed to pass from a compact one-body insertion estimate to the full quadratic modular source. It is conditional on the stated one-body estimate. It does not prove that estimate, identify a compact contour, or discard any contour component.

## Linear functional and source

Let \(\mathcal K_N\) be a complex linear functional represented by a finite complex measure on a compact contour. Its normalization may be the exact completed pure Chern–Simons integral; positivity is not assumed. Let \(p_j^+,p_j^-\) be pairs of continuous functions on that contour, with \(j\) indexing Fourier mode and modular species. Consider
\[
\mathcal R_N=\sum_j a_j(p_j^+p_j^--1).
\tag{1}
\]
The functions \(p_j^+\) and \(p_j^-\) need not be complex conjugates.

Suppose a one-body norm \(X\) satisfies
\[
X\left(\sum_j(u_jp_j^++v_jp_j^-)\right)
\le\sum_jW_j(|u_j|+|v_j|),
\tag{2}
\]
where \(W_j\ge0\). Assume constants \(C_0,C_1,A,B,\delta>0\), independent of \(N\), such that
\[
\left|\mathcal K_N(e^F)\right|
\le e^{C_0+C_1X(F)^2},\qquad X(F)\le\delta N,
\tag{3}
\]
and the global compact bound
\[
\left|\mathcal K_N(e^F)\right|
\le e^{AN^2+BNX(F)}.
\tag{4}
\]
For example, (4) follows from a total-variation bound \(\|\mathcal K_N\|\le e^{AN^2}\) and a contour supremum bound \(|F|\le BNX(F)\). Neither bound is asserted here for a particular physical contour.

Define
\[
c_j=2W_j\sqrt{|a_j|},\qquad
s=\sum_jc_j,\qquad a_*=\sum_j|a_j|.
\tag{5}
\]
Suppose \(s<\infty\), \(a_*<\infty\), and \(C_1s^2<1\). Then
\[
\boxed{
\begin{aligned}
\left|\mathcal K_N(e^{\mathcal R_N})\right|
\le e^{a_*}\bigg[&\frac{e^{C_0}}{1-C_1s^2}\\
&+2\exp\left\{\left(A+B^2s^2-\frac{\delta^2}{4s^2}\right)N^2\right\}\bigg].
\end{aligned}
}
\tag{6}
\]
The case \(s=0\) is interpreted directly. If (3) holds without the amplitude restriction, the second term in (6) is unnecessary.

For sufficiently small \(s\), (6) is a rank-independent bound plus an exponentially decaying term. Thus a one-body estimate valid only up to norm \(\delta N\) suffices; one does not need a uniform estimate at arbitrarily large auxiliary amplitude.

## Gaussian argument

For a standard complex Gaussian \(Z\), normalized by \(\pi^{-1}e^{-|Z|^2}d^2Z\), the identity
\[
\mathbf E e^{uZ+v\overline Z}=e^{uv}
\tag{7}
\]
holds for arbitrary complex \(u,v\). It follows by completing the two real Gaussian squares, or by their entire moment-generating functions. Choose any square root of each \(a_j\). For a finite mode set and independent standard complex Gaussians,
\[
e^{\mathcal R_N}
=e^{-\sum_ja_j}\mathbf E\exp F_Z,\qquad
F_Z=\sum_j\sqrt{a_j}
(Z_jp_j^++\overline Z_jp_j^-).
\tag{8}
\]
Complex phases in the coefficients do not require a positive-source replacement. In particular, no conjugation of \(a_j\) appears in (8).

Equation (2) gives
\[
X(F_Z)\le Y:=\sum_jc_j|Z_j|.
\tag{9}
\]
Put \(\lambda_j=c_j/s\). Weighted Cauchy–Schwarz followed by convexity gives, for \(ts^2<1\),
\[
Y^2\le s^2\sum_j\lambda_j|Z_j|^2,
\qquad
\mathbf E e^{tY^2}
\le\sum_j\lambda_j\mathbf E e^{ts^2|Z_j|^2}
=\frac1{1-ts^2}.
\tag{10}
\]
The estimate is independent of the number of modes. The weighted \(\ell^1\) norm in (5), rather than merely \(\sum_jW_j^2|a_j|\), directly supplies this uniform Gaussian domination.

On \(Y\le\delta N\), apply (3) and then (10). On its complement, Young's inequality gives
\[
BNY\le\frac{Y^2}{4s^2}+B^2s^2N^2.
\]
Using (10) with \(t=1/(2s^2)\),
\[
\begin{aligned}
\mathbf E\big[e^{AN^2+BNY};Y>\delta N\big]
&\le e^{(A+B^2s^2)N^2}
\mathbf E\big[e^{Y^2/(4s^2)};Y>\delta N\big]\\
&\le2\exp\left[\left(A+B^2s^2-\frac{\delta^2}{4s^2}\right)N^2\right].
\end{aligned}
\tag{11}
\]
Equations (8)–(11), including \(|e^{-\sum a_j}|\le e^{a_*}\), prove (6).

For infinitely many modes, \(s<\infty\) implies \(\sum_jc_j|Z_j|<\infty\) almost surely and gives the common majorant (10). Uniform convergence of the source on the compact contour permits passage from finite mode sets in (8). This must be checked for the chosen physical coefficient weights; it does not follow from a formal completed-contour Fourier expansion.

## Size of the physical allowance

If the one-body weights grow as \(W_{\omega,m}\le C e^{\rho m}\), while the finite-circle modular coefficients obey
\[
|a_{\omega,m}|\le C_\beta m^q e^{-\kappa_\beta m},
\qquad \kappa_\beta>2\rho,
\tag{12}
\]
then
\[
s\le C\sqrt{C_\beta}\sum_{m\ge1}
m^{q/2}e^{-(\kappa_\beta/2-\rho)m}.
\tag{13}
\]
With fixed annular slack, an exponentially small modular coefficient scale therefore makes \(s^2\) exponentially small. Polynomial small-divisor losses are harmless in (13). There are only two modular species, so their contributions simply add in (5).

The constants in (3)–(4), the allowed amplitude \(\delta\), and the weights in (12) must be uniform on the parameter contour used for any maximum-modulus argument. A proof of (6) cannot replace those hypotheses. In particular, completing an exponential Fourier insertion on an unbounded contour is not justified by this compact calculation.
