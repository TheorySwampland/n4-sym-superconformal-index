# Finite exposed source for cyclotomic normal coefficients

Date: 2026-10-23. The order-\(j\) normal coefficient of the completed cyclotomic current needs signed physical marginals with at most \(2dj\) exposed original roots. Every other original slot is retained inside an exact regular \(d\)-gon and its anchor is integrated before the remaining current is estimated. The normal operator costs only \(e^{C_dN}r^{-j}\) at a radius \(r\asymp N^{-1}\) when its supplied analytic source radii are fixed.

This gives a smaller source interface for low and sublinear normal orders. It does not bound those marginals by itself or close the actual scalar residue, whose required order is linear in rank. The deduction awaits independent review.

The full physical normalization, cycle prescription, and local divisor isolation are those of [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md). The highest polygon marginal is controlled in [the signed polygon asymptotic](double-scalar-polygon-complex-saddle.md).

## Completed current

Fix \(d\ge2\), a primitive \(d\)-th root \(\omega\), and \(N=dm\). Use

\[
\lambda(h)=\omega(1-h)^{1/d},\qquad
J_N(h)=h^m\mathcal I_N^{\rm cl}(h),\qquad
A_N(h)=\lambda(h)^{-\binom N2}(1-\lambda(h))^N.
\tag{1}
\]

Let \(F_N(Z;h)\) be the symmetric regular physical source after the forced \(Q_\lambda\) factor has been removed. It includes all original gamma factors, Cartan factors, and any original-slot insertion. No reduced-rank source is substituted below.

For a permutation \(\sigma\), let \(\mathcal R(\sigma)\) be its resonant cycles, whose lengths are divisible by \(d\). Write

\[
k=|\mathcal R(\sigma)|,\qquad e=m-k\ge0.
\tag{2}
\]

The regular scalar denominator is

\[
D_\sigma(h)=
\prod_{C\in\mathcal R(\sigma)}
\frac1{[|C|/d]_{1-h}}
\prod_{C\notin\mathcal R(\sigma)}
\frac1{1-\omega^{|C|}(1-h)^{|C|/d}},
\tag{3}
\]

where \([s]_x=1+x+\cdots+x^{s-1}\). The exact completed-current identity is

\[
J_N(h)=\frac{A_N(h)}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)h^eD_\sigma(h)
\left\langle\prod_{C\in\sigma}\mathcal P_C(h),F_N(h)\right\rangle.
\tag{4}
\]

Here \(\mathcal P_C(h)\) is the normalized cycle current from the preceding note. On a cycle-balanced Fourier monomial it acts by

\[
\lambda(h)^{L_C(\alpha)}
=\omega^{L_C(\alpha)}(1-h)^{L_C(\alpha)/d},
\qquad
0\le L_C(\alpha)\le\frac{|C|}{2}\|\alpha_C\|_1;
\tag{5}
\]

on a monomial not balanced on that cycle it vanishes. This specifies its analytic continuation through the wall from the original approach sheet.

## Exact exposure count

Call a cycle simple if its length is exactly \(d\). Let \(\mathcal G(\sigma)\) be that set, and let \(b\) be the number of resonant cycles longer than \(d\). Then

\[
|\mathcal G|=m-e-b.
\tag{6}
\]

If a long resonant cycle has length \(ds_C\), its excess is \(s_C-1\ge1\). Let \(L_{\rm nr}\) be the total length of nonresonant cycles. Counting all \(N\) original labels gives

\[
e=\sum_{\substack{C\in\mathcal R\\|C|>d}}(s_C-1)
+\frac{L_{\rm nr}}d.
\tag{7}
\]

In particular \(b\le e\). The number of roots outside simple cycles is therefore

\[
n_0=N-d|\mathcal G|=d(e+b)\le2de.
\tag{8}
\]

For a simple cycle define the analytic difference current

\[
\mathcal R_C(h)=\frac{\mathcal P_C(h)-\mathcal P_C(0)}h.
\tag{9}
\]

This current generally is nonlocal at \(h=0\); it is not replaced by a derivative of the polygon evaluation. The identity

\[
\prod_{C\in\mathcal G}\mathcal P_C(h)
=\sum_{S\subset\mathcal G}h^{|S|}
\left(\prod_{C\in S}\mathcal R_C(h)\right)
\left(\prod_{C\in\mathcal G\setminus S}\mathcal P_C(0)\right)
\tag{10}
\]

is exact. Put \(s=|S|\). Every unmarked simple cycle in (10) is the actual polygon current
\(\{v,\omega v,\ldots,\omega^{d-1}v\}\). All roots in the other cycles remain exposed. Their count is

\[
n=n_0+ds=d(e+b+s).
\tag{11}
\]

The explicit factor in (4), (10) is \(h^{e+s}\). Hence only \(e+s\le j\) can enter \([h^j]J_N\), and every contributing term satisfies

\[
\boxed{
n=d(e+b+s)\le d(2e+s)\le2dj.
}
\tag{12}
\]

Of course \(n\le N\), and \(n\) is divisible by \(d\). The bound permits an arbitrary number of derivatives of one marked current: its first power of \(h\) already pays for exposing that entire simple cycle.

## Literal signed marginal

For \(n\equiv0\pmod d\), let \(g=(N-n)/d\), and define

\[
M_{N,n}(X;h)=
\int_{\mathbb T^g}
F_N\!\left(
\bigsqcup_{a=1}^g\{v_a,\omega v_a,\ldots,\omega^{d-1}v_a\}
\sqcup X;h\right)d\mu(V).
\tag{13}
\]

The original physical source is paired before taking a norm. Its polygon–polygon interactions, interactions with the exposed roots, original-slot insertion, and original total rank all remain in (13). Symmetry of \(F_N\) makes this marginal independent of the labels and orientations used to describe the unmarked cycles. For a nonsymmetric analytic source one instead keeps the corresponding labeled marginal; the same estimate holds with a maximum over those labelings.

Let \(\mathcal L_{\sigma,S}(h)\) act on the \(n\) exposed roots by the product of \(\mathcal P_C(h)\) for nonsimple cycles and \(\mathcal R_C(h)\) for \(C\in S\). Equations (4), (10), and (13) give

\[
\boxed{
\begin{aligned}
[h^j]J_N(h)
={}&\frac1{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\sum_{\substack{S\subset\mathcal G(\sigma)\\e+|S|\le j}}
[h^{j-e-|S|}]\\
&\hspace{1cm}\times
\left\{A_N(h)D_\sigma(h)
\mathcal L_{\sigma,S}(h)[M_{N,n}(h)]\right\}.
\end{aligned}
}
\tag{14}
\]

This is a complete coefficient formula, with every permutation sign and nonresonant denominator retained. It is not a choice of contact histories. In particular, the roots on a long resonant cycle have been left in the source interface instead of being declared an independent polygon sector.

## Exposed-current norm

For the \(n\) exposed variables use the angular Wiener norm

\[
\|M\|_\rho=\sum_{\alpha\in\mathbb Z^n}
|\widehat M_\alpha|e^{\rho\|\alpha\|_1},
\qquad \rho_* =\min(1,\rho).
\tag{15}
\]

The same argument works for a Banach-valued analytic source. Put
\(g_d=\min_{1\le l<d}|1-\omega^l|>0\), and choose

\[
r\le c\min\left(1,\frac{d\rho_*}{N},\frac{dg_d}{N}\right)
\tag{16}
\]

with a sufficiently small universal \(c\). Then

\[
\boxed{
\sup_{|h|\le2r}
|\mathcal L_{\sigma,S}(h)[M]|
\le(C/\rho_*)^{|S|}\|M\|_\rho.
}
\tag{17}
\]

To prove this, the Fourier multiplier of a marked simple cycle is

\[
\omega^{L_C}
\frac{(1-h)^{L_C/d}-1}h.
\tag{18}
\]

For \(a\ge0\) and \(|h|\le1/4\), the integral of the derivative along the segment from zero to \(h\) gives

\[
\left|\frac{(1-h)^a-1}h\right|
\le Ca e^{C|h|(a+1)}.
\tag{19}
\]

For a marked cycle, \(a=L_C/d\le\|\alpha_C\|_1/2\). For every remaining exposed cycle, \(L_C/d\le N\|\alpha_C\|_1/(2d)\). Thus (16) lets the combined exponential multiplier consume at most half of the weight in (15). The remaining half absorbs each factor \(a\), separately on its disjoint marked cycle, with cost \(C/\rho_*\). This proves (17) without a pointwise gap at any forced contact divisor.

On the same disk,

\[
|[l/d]_{1-h}|\ge\frac l{2d}\quad(d\mid l),
\qquad
|1-\omega^l(1-h)^{l/d}|\ge g_d/2\quad(d\nmid l).
\tag{20}
\]

These follow from \(|h|l/d\le c\min(\rho_*,g_d)\). Consequently

\[
|D_\sigma(h)|\le e^{C_dN},\qquad
|A_N(h)|\le e^{C_dN}.
\tag{21}
\]

For the second estimate, the only rank-quadratic prefactor is bounded by
\(|\lambda|^{-\binom N2}\le e^{CN^2|h|/d}\le e^{CN}\).

## Normal coefficient estimate

Assume the marginals in (13) are holomorphic for \(|h|<r_h\), and reduce (16) further so \(2r<r_h\). Define

\[
\mathfrak M_{N,j}(r,\rho)=
\max_{\substack{0\le n\le\min(N,2dj)\\d\mid n}}
\sup_{|h|\le2r}\|M_{N,n}(h)\|_\rho.
\tag{22}
\]

Then

\[
\boxed{
|[h^j]J_N(h)|
\le e^{C_dN}r^{-j}\mathfrak M_{N,j}(r,\rho).
}
\tag{23}
\]

Indeed, Cauchy's estimate in (14) contributes \(r^{-j}r^{e+|S|}\). The marked-current factors in (17) give

\[
\sum_{S\subset\mathcal G}(Cr/\rho_*)^{|S|}
=(1+Cr/\rho_*)^{|\mathcal G|}
\le e^{CNr/(d\rho_*)}\le C'.
\tag{24}
\]

Also \(r^e\le1\). The canonical \(1/N!\) cancels the full crude permutation count, while (21) supplies the displayed exponential. Terms with \(e+|S|>j\) were already excluded by their exact normal order and need no marginal estimate.

If a marginal sup norm is supplied on the larger exposed-variable tube of logarithmic width \(2\rho\), Fourier coefficient extraction gives

\[
\|M_{N,n}\|_\rho
\le\left(\frac{1+e^{-\rho}}{1-e^{-\rho}}\right)^n
\sup_{|\log|X_i||\le2\rho}|M_{N,n}(X)|
\le(C/\rho_*)^n\sup_{2\rho}|M_{N,n}|.
\tag{25}
\]

Only the \(n\le2dj\) exposed variables incur this conversion. With fixed supplied radii and \(r\asymp N^{-1}\), the normal-operation logarithm in (23) is \(O_d(N+j\log N)\). The original full angular norm over all \(N\) roots has been replaced by the signed marginal family (22).

For the physical logarithmic residue, multiplication by \((1-h)^{-1}\) sums coefficients of orders at most \(m-1\). Formula (23) can be applied to all of them, but its exposed count at that endpoint permits the whole rank. Thus the exact reduction identifies why sublinear normal estimates need not determine the full scalar residue. It preserves the original closed-torus cycle and the original physical source; it does not discard the endpoint order or turn a selected marginal into the coupled Abel current.
