# Complete physical pair bound on the outer annulus

Date: 2026-10-27. Batch 54, baseline `c04434d`. The [entry](../ENTRY.md) was reread in full. This note replaces the separate-factor majorant in the [boundary comparison](one-nome-center-boundary-suppression-46.md) by a certified bound for the complete physical pair product. Complex phases are retained before taking the modulus. The improved constant makes the outer annulus explicit:

\[
\boxed{
\operatorname{TV}_{\rm out}(2^{-74})\le e^{-N^2/8},
\qquad N\ge64.
}
\tag{1}
\]

Here total variation has exactly the complete trace-form normalization used in [the conformal-center Haar tail](one-nome-conformal-center-haar-tail-53.md), and the contour has image-circle height at most $49/100$ and outer Jacobian at most two. In particular, it includes the batch-53 constant-height plateau. The annulus width is approximately $5.294\times10^{-23}$, so this result does not itself bridge the compact gap above $0.95$. It does not settle the full one-nome integral or the four-charge proposition. New deductions await separate independent review.

## Complete pair product

Retain the physical parameters

\[
\vartheta=\frac{13}{10},\qquad
p=e^{-\vartheta/17-5\pi i/102},\qquad q=p^{50},\qquad
\xi=ie^{-\vartheta},\qquad
Y=\frac{49}{100},\quad A=e^{2\operatorname{arsinh}Y}.
\tag{2}
\]

Write $P=|p|$, $Q=|q|$, and $X=|\xi|$. The complete non-Haar pair insertion is

\[
\begin{aligned}
D(z)={}&\prod_{n\ge1}(1-p^nz)(1-p^n/z)(1-q^nz)(1-q^n/z)\\
&\times\prod_{a,b\ge0}
\left[
\frac{(1-\xi^2p^aq^bz)(1-\xi^2p^aq^b/z)}
{(1-\xi p^aq^bz)(1-\xi p^aq^b/z)}
\right]^3.
\end{aligned}
\tag{3}
\]

This is $W/H$ in the earlier exact center comparison. The denominator clearance $AX<1$ implies that (3) is holomorphic on a neighborhood of the closed annulus $A^{-1}\le|z|\le A$. Its numerator zeros are retained and cause no obstruction to the maximum-modulus principle. Since $D(z)=D(1/z)$,

\[
\sup_{A^{-1}\le|z|\le A}|D(z)|
=\sup_{t\in[0,2\pi]}|D(Ae^{it})|.
\tag{4}
\]

Every actual pair ratio on any common rotated image circle of height at most $Y$ lies in this annulus, by the exact span formula in [global center transport](one-nome-global-center-transport-45.md). Thus a bound from (4) applies simultaneously to every particle pair, every centered shape, and the entire plateau.

## Exact boundary Fourier series

Exactly twelve outer $p$ factors have modulus greater than one:

\[
AP^{12}>1>AP^{13},\qquad AQ<1,\qquad AX<1.
\tag{5}
\]

For $1\le n\le12$, factor their modulus as

\[
|1-Ap^ne^{it}|=AP^n\left|1-(Ap^n)^{-1}e^{-it}\right|.
\tag{6}
\]

Every factor remaining in (3), including the ones in (6), now has an argument of modulus strictly below one. Therefore its scalar logarithmic series is absolutely convergent. Only real logarithms of moduli are used; no branch of the logarithm of $D$ inside the annulus is required.

Define

\[
\begin{aligned}
u_m={}&-\frac{(Ap^{13})^m}{1-p^m}
-\frac{(Aq)^m}{1-q^m}
+\frac{3\{(A\xi)^m-(A\xi^2)^m\}}{(1-p^m)(1-q^m)},\\
v_m={}&-\sum_{n=1}^{12}(Ap^n)^{-m}
-\frac{(p/A)^m}{1-p^m}-\frac{(q/A)^m}{1-q^m}
+\frac{3\{(\xi/A)^m-(\xi^2/A)^m\}}{(1-p^m)(1-q^m)},\\
c_m={}&u_m+\overline{v_m},\qquad
c_0=12\log A+78\log P.
\end{aligned}
\tag{7}
\]

Summing the physical product indices geometrically gives the exact complete series

\[
\ell(t):=\log|D(Ae^{it})|
=c_0+\operatorname{Re}\sum_{m\ge1}\frac{c_m}{m}e^{imt}.
\tag{8}
\]

There is no cutoff in $n,a,b$ in (7). Both the slowly decaying vector product and the full transverse physical source are included.

## Outward circle certificate

For a Fourier cutoff $M$, let

\[
T_M(\rho)=\frac{\rho^{M+1}}{(M+1)(1-\rho)},\qquad0\le\rho<1.
\]

The elementary inequality $\sum_{m>M}\rho^m/m\le T_M(\rho)$ gives the complete uniform remainder bound

\[
\begin{aligned}
|\ell(t)-\ell_M(t)|\le R_M:={}&
\sum_{n=1}^{12}T_M((AP^n)^{-1})\\
&+\frac{T_M(AP^{13})+T_M(P/A)}{1-P}
+\frac{T_M(AQ)+T_M(Q/A)}{1-Q}\\
&+\frac{3\{T_M(AX)+T_M(AX^2)+T_M(X/A)+T_M(X^2/A)\}}
{(1-P)(1-Q)},
\end{aligned}
\tag{9}
\]

where $\ell_M$ is (8) truncated only in $m$. Put

\[
C_M=\sum_{m=1}^M m|c_m|,
\qquad |\ell_M''(t)|\le C_M.
\tag{10}
\]

Divide the circle into $K=4096$ closed arcs with midpoint $t_j=(2j+1)\pi/K$ and half-width $h=\pi/K$. Taylor's theorem bounds every point of the $j$th arc by

\[
\ell(t)\le
\ell_M(t_j)+h|\ell_M'(t_j)|+\frac{h^2C_M}{2}+R_M.
\tag{11}
\]

[The certificate script](one-nome-complete-pair-boundary-certificate-54.py) evaluates (5), (7), and (9)–(11) in 192-bit Arb arithmetic with $M=640$. Its [saved result](one-nome-complete-pair-boundary-certificate-54.json) contains all 4096 outward arc bounds. The certified values include

| Quantity | Outward upper bound |
| --- | ---: |
| Complete Fourier remainder $R_{640}$ | $1.971254\times10^{-9}$ |
| Retained second-derivative bound $C_{640}$ | $1362.466913$ |
| Quadratic arc error $h^2C_{640}/2$ | $0.000400753$ |
| Largest complete arc upper bound | $23.867961444307$ |

Consequently

\[
\boxed{
\sup_{A^{-1}\le|z|\le A}|D(z)|\le e^{239/10}.
}
\tag{12}
\]

The upper bound covers complete arcs rather than sampled values. Powers in (7) use binary exponentiation, and a two-level Horner scheme evaluates the finite Fourier polynomials; this prevents rectangular-ball wrapping from obscuring the enclosure. These implementation choices change no coefficient or error bound.

## Explicit physical tail

Set

\[
f_1=\frac{3\xi-3\xi^2-p-q+2pq}{(1-p)(1-q)},\qquad
\psi_0=-\frac12\arg(1-f_1),\qquad
\eta_* =\operatorname{arsinh}\frac{Y}{2\cos(\psi_0/2)}.
\tag{13}
\]

The same outward certificate proves

\[
\frac12\log(1+Y^2)+2\eta_*+\frac{239}{20}
<12.598749<\frac{63}{5}.
\tag{14}
\]

Thus the constant $B_Y$ in the full batch-53 comparison can be replaced by $63/5$. The complete Cartan factor remains

\[
\mathcal C=\exp\left(\sum_{m\ge1}\frac{f_m}{m}\right),\qquad
f_m=-\frac{p^m}{1-p^m}-\frac{q^m}{1-q^m}
+\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}.
\tag{15}
\]

The certificate also sums (15) through order 200 and bounds the entire tail geometrically. It proves $\log|\mathcal C|<2.282264<3$. Applying the exact batch-53 Haar bound, with (12) in place of the separate-factor product, gives

\[
\begin{aligned}
\operatorname{TV}_{\rm out}(\delta)
\le{}&\frac{32e^3J_\sharp}{1+Y^2}
\frac{N^4}{N^2/4-3}\,\delta^{-3}|\mathcal C|^N\\
&\times\exp\left[N^2\left\{
\frac{63}{5}+\frac14\log(2\delta)-\frac14(1-\delta)^2
\right\}\right],\qquad N\ge4.
\end{aligned}
\tag{16}
\]

No physical mode, source tail, original trace constraint, or coarea factor is omitted from (16). Take $\delta=2^{-74}$. Its displayed quadratic rate is less than $-0.299936$, and hence less than $-1/4$. For $J_\sharp\le2$, the prefactor in (16) is at most

\[
1024e^3N^2\,2^{222}e^{3N}.
\tag{17}
\]

Indeed $N^4/(N^2/4-3)\le16N^2$ for $N\ge4$. At $N=64$, the logarithm of (17) is less than $364.128<64^2/8$. Moreover

\[
\frac{d}{dN}\left\{\frac{N^2}{8}-3N-2\log N\right\}
=\frac N4-3-\frac2N>0\qquad(N\ge64).
\tag{18}
\]

Thus (17) is at most $e^{N^2/8}$ for every integer $N\ge64$, proving (1). A different fixed rank-independent normalization preserves the quadratic suppression, but its constant must be retained if one wants the same explicit rank threshold.

The batch-53 plateau has $J_\sharp<1.13<2$ and height below $49/100$, so (1) applies to that exact contour. It can be combined with any connected compact cover on the same plateau. The interval between such a cover and $1-2^{-74}$ remains a separate problem.

## Reproduction

Run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-complete-pair-boundary-certificate-54.py
```

The script asserts every arc inequality, the physical annulus clearance, the constant in (14), the complete Cartan bound, and the rank-64 prefactor comparison before writing the successful JSON. Its recorded run took about 2.2 seconds on one CPU. No earlier certificate was rerun.
