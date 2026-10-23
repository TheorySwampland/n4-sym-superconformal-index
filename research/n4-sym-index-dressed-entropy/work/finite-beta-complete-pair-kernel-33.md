# Complete benchmark pair kernel for continuation

The benchmark and Gaussian normalization are those in the [physical head domain](finite-beta-physical-head-domain-32.md). This note supplies the exact product kernel and an omitted-factor bound valid beyond the original Fourier strip. The [one-cut continuation](finite-beta-one-cut-continuation-33.py) uses this meromorphic structure; its branch geometry is a separate numerical result.

## Physical parameter

\[
 \beta=\frac{\pi}{\sqrt{15}},\quad
 \alpha=\frac{2\pi}{5},\quad
 \zeta=e^{i\alpha},\quad
 p=e^{-\beta-i\pi/5},\quad
 Q=\zeta e^{-\delta},\quad
 v=p\zeta^2e^{\delta/2}.
\tag{1}
\]

The scalar channel is \(Q=x_1\), the two other scalar fugacities are \(x_2=x_3=v\), and both angular nomes equal \(p\). The exact balance is \(Qv^2=p^2\). The original regulator is \(\delta=\beta/N^2\).

The Gaussian covariance already includes \(1/m\):

\[
 c_m=
 \frac{1-Q^m}{m}
 \left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right]
 =
 \frac{(1-Q^m)(v^m-p^m)(2-v^m-p^m)}
 {m(1-p^m)^2}.
\tag{2}
\]

At \(\delta=0\),

\[
 c_1=3.426135947962322+1.415266519319636i,\qquad
 c_2=-0.325547098569384+0.393241299164213i.
\tag{3}
\]

Neutral \(m\in5\mathbb Z\) coefficients vanish only at the limiting root. The helper retains them at finite regulator and evaluates the small factors using \(\operatorname{expm1}\).

## Head and pair bath

For a first-mode head, \(\phi_g(\theta)=2g\cos\theta\) is an independent leading source. With a general head cutoff \(M\), the complete conditional regular pair is

\[
 \begin{aligned}
 W_M(u)&=\log A_Q(u)+B_M(u),\\
 A_Q(u)&=
 \frac{4\sin^2(u/2)}{u^2}
 \frac{(1-Q)^2}{(1-Qe^{iu})(1-Qe^{-iu})},\\
 B_M(u)&=2\sum_{m>M}c_m\cos(mu).
 \end{aligned}
\tag{4}
\]

Every higher Gaussian mode is present in \(B_M\). The modes \(1,\ldots,M\) must instead be supplied as leading one-body source coefficients. For \(M=1\), the reflection-symmetric physical outer stationarity condition is

\[
 g=c_1\int\cos\theta\,d\mu_g(\theta).
\tag{5}
\]

Thus \(g=c_1-1/4\) is a reference target, not an exact self-consistency condition for the complete kernel.

## Product

Define \(F(z)=\exp(\sum_{m\ge1}c_mz^m)\) in its convergence disk. Expanding \((1-p^m)^{-2}\) and using \(Qv^2=p^2\) gives

\[
 \begin{aligned}
 F(z)={}&\prod_{k\ge1}(1-p^kz)^2\\
 &\times\prod_{k\ge0}
 \frac{(1-v^2p^kz)^{k+1}(1-Qvp^kz)^{2(k+1)}}
 {(1-vp^kz)^{2(k+1)}}\\
 &\times\prod_{k\ge1}(1-Qp^kz)^{-(k+1)}.
 \end{aligned}
\tag{6}
\]

This supplies meromorphic continuation beyond the Fourier strip. Set

\[
 G_a(u)=\log(1-ae^{iu})+\log(1-ae^{-iu}).
\tag{7}
\]

The exact bath is

\[
 \begin{aligned}
 B_M(u)={}&2\sum_{k\ge1}G_{p^k}(u)\\
 &+\sum_{k\ge0}(k+1)
 [G_{v^2p^k}(u)+2G_{Qvp^k}(u)-2G_{vp^k}(u)]\\
 &-\sum_{k\ge1}(k+1)G_{Qp^k}(u)
 -2\sum_{m=1}^M c_m\cos(mu).
 \end{aligned}
\tag{8}
\]

The force and its derivative are branch independent:

\[
 \begin{aligned}
 D_a(u)&=1-2a\cos u+a^2,\\
 G_a'(u)&=\frac{2a\sin u}{D_a(u)},\\
 G_a''(u)&=\frac{2a\cos u}{D_a(u)}
 -\frac{4a^2\sin^2u}{D_a(u)^2},\\
 (\log A_Q)'(u)&=
 \cot(u/2)-\frac2u-\frac{2Q\sin u}{D_Q(u)},\\
 (\log A_Q)''(u)&=
 -\frac12\csc^2(u/2)+\frac2{u^2}
 -\frac{2Q\cos u}{D_Q(u)}
 +\frac{4Q^2\sin^2u}{D_Q(u)^2}.
 \end{aligned}
\tag{9}
\]

The diagonal cancellations are removable; in particular \((\log A_Q)''(0)=-1/6-2Q/(1-Q)^2\). For an action value, factorwise principal logarithms must be replaced by homotopy continuation whenever a logarithm cut is crossed.

## Product tail

Let \(P=|p|=e^{-\beta}\), \(Z=e^T\), and truncate every product sum at \(k=K\). If \(X=ZP^{K+1}<1\), set

\[
 S_0=\frac{P^{K+1}}{1-P},\qquad
 S_1=\frac{P^{K+1}[(K+2)-(K+1)P]}{(1-P)^2}.
\tag{10}
\]

For \(0\le\delta<2\beta\) and \(|\Im u|\le T\), the omitted contribution to either \(B_M\) or \(B_M'\) is at most

\[
 E_K(T)=\frac{2Z}{1-X}(2S_0+6S_1).
\tag{11}
\]

For \(B_M''\), replace the denominator \(1-X\) by \((1-X)^2\). This controls all omitted factors. A retained factor approaching a divisor must still be tracked.

With \(K=64\), the conservative bound (11) is below \(6.4\times10^{-20}\) throughout \(|\Im u|\le1.24\). In particular the product tail remains controlled when the continued cut has imaginary difference span about \(1.232>\beta\). Crossing the Fourier convergence boundary does not invalidate the product evaluation.

For comparison, put \(r=|v|=e^{-\beta+\delta/2}\). The coefficient bound

\[
 |c_m|\le C\frac{r^m}{m},\qquad
 C=\frac{4(2+r+P)}{(1-P)^2}
\tag{12}
\]

gives, for \(\rho=re^T<1\), Fourier remainders after mode \(L\)

\[
 \begin{aligned}
 |R_L|&\le\frac{2C\rho^{L+1}}{(L+1)(1-\rho)},\\
 |R_L'|&\le\frac{2C\rho^{L+1}}{1-\rho},\\
 |R_L''|&\le
 \frac{2C\rho^{L+1}[(L+1)-L\rho]}{(1-\rho)^2}.
 \end{aligned}
\tag{13}
\]

A Fourier-only evaluator therefore requires \(|\Im u|<\beta-\delta/2\).

## Divisor

Representatives of the lowest divisors, together with their negatives and \(2\pi\) translates, are:

| Factor | Type | Difference \(u\) |
|---|---|---|
| \(Q\) | Scalar pole | \(\alpha+i\delta\) |
| \(Qp\) | Bath pole | \(\pi/5+i(\beta+\delta)\) |
| \(v\) | Bath pole | \(3\pi/5+i(\beta-\delta/2)\) |
| \(p\) | Bath zero | \(\pi/5-i\beta\) |
| \(v^2\) | Bath zero | \(4\pi/5-i(2\beta-\delta)\) |
| \(Qv\) | Bath zero | \(\pi-i(\beta+\delta/2)\) |

The full pole families are \(Qp^k\), \(k\ge0\), and \(vp^k\), \(k\ge0\). The full zero families are \(p^k\), \(k\ge1\), together with \(v^2p^k\) and \(Qvp^k\), \(k\ge0\). A zero can also produce a singular logarithmic force. The regular Haar factor additionally vanishes at nonzero multiples of \(2\pi\).

## Helper

The [Python helper](finite-beta-complete-pair-kernel-33.py) supplies BenchmarkPair, separate scalar and full-bath evaluators, their first two derivatives, and the tail bounds above. Its divisor method gives sampled clearance, not a continuous cut certificate.

The [saved arithmetic comparison](finite-beta-complete-pair-kernel-33.json) checks the product against an independent Fourier sum at \(\delta=0,0.21\), on sample differences with imaginary magnitude at most \(0.45\). First and second derivative discrepancies are at most \(1.2\times10^{-14}\). Floating-point rounding and cut geometry are not interval-certified by this comparison.
