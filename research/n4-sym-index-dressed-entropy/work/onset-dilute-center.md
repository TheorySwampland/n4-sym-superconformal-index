# A compatible onset-family background

Date: 2026-10-18. The signed dilute-center theorem extends from five-strings to every fixed odd string length in the even-$s$ onset family. This supplies a background estimate at arbitrarily small fixed onset temperature without changing the retained core's scalar phase. The canonical-cycle argument is reused from [finite-beta-dilute-center.md](finite-beta-dilute-center.md); the new points are the parameter match, the general string kernel, and its full-mode estimate. The retained signed integral and internal residue prefactors remain outside the conclusion.

## Fixed onset parameter

Fix an even integer $s\ge2$ and put

$$
d=3s-1,\qquad \beta_s=\frac{\pi}{\sqrt{(s+1)d}},\qquad
\zeta=\exp\!\left[\frac{2\pi i(s-1)}d\right],
\qquad p=e^{-\beta_s-i\pi/d}.
\tag{1}
$$

Since $\gcd(s-1,d)=\gcd(s-1,2)=1$, $\zeta$ is primitive of odd order $d$. For $0<r<1$, set

$$
a=\zeta r,\qquad
b=p\exp(2\pi is/d)r^{-1/2},\qquad
A=r^d,\quad\delta=1-A.
\tag{2}
$$

These parameters obey

$$
ab^2=p^2,\qquad b^d=p^dA^{-1/2},\qquad
P=p^d=-e^{-d\beta_s},\quad |P|<1/50.
\tag{3}
$$

The pair kernel is $W_r(U)=\Gamma_e(aU^{\pm1};p,p)\Gamma_e(bU^{\pm1};p,p)^2/\Gamma_e(U^{\pm1};p,p)$. A decomposition into $M$ complete strings $v_j a^l$, $0\le l<d$, and $k$ retained particles has $N=dM+k$. The retained rank-$k$ pair kernel has exactly the same $(a,b,p)$ and $\beta_s$. No scalar phase or temperature rescaling occurs. If $r=e^{-\beta_s/N^2}$, the retained regulator is this same $r$, not a newly substituted $e^{-\beta_s/k^2}$.

## General string estimate

Define

$$
h_m=1-\frac{(1-b^m)^2}{(1-p^m)^2},\qquad
H_{A,d}(u)=\prod_{l=0}^{d-1}W_r(u/a^l).
\tag{4}
$$

Scalar and regular telescoping give

$$
H_{A,d}(u)=\frac{(1-a^{-(d-1)}u)(1-u^{-1})}
{(1-au)(1-A/u)}\exp\mathcal L_{A,d}(u),
\quad
\mathcal L_{A,d}(u)=\sum_{m\ge1}\frac{h_m(1-A^m)}m
\left[(a^{-(d-1)}u)^m+u^{-m}\right].
\tag{5}
$$

On the centered circle $u=r^{(d-1)/2}z$, its scalar factor is $f(\zeta z)f(z^{-1})$, where

$$
f(z)=\frac{1-r^{-(d-1)/2}z}{1-r^{(d+1)/2}z},\qquad
|f(z)|\le A^{-1/2}\quad(|z|=1).
\tag{6}
$$

After squaring, the last inequality is precisely $(1-r)(1-A)\ge0$. For $A\ge0.9$, the same elementary circle integral as in the fifth-root case gives

$$
\|f(\zeta\cdot)f((\cdot)^{-1})-1\|_1
\le3\delta\log(8/\delta).
\tag{7}
$$

The constant three can be used for every $d\ge5$: $r^{(d+1)/2}\ge A$, $1-r^{(d+1)/2}\ge\delta/2$, and $r^{-(d-1)/2}\le A^{-1/2}$.

The regular-source margin must depend on the fixed onset parameter. Impose

$$
A\ge A_s:=\max(0.9,e^{-\beta_s/4}).
\tag{8}
$$

This condition holds eventually whenever $\delta N^2$ is bounded. Let $q_0=e^{-7\beta_s/8}$. On the centered circle,

$$
|h_m|r^{-(d-1)m/2}
\le\frac{6q_0^m}{(1-|p|)^2},\qquad
\|\mathcal L_{A,d}\|_\infty\le C_s\delta,
\quad C_s=\frac{12q_0}{(1-|p|)^2(1-q_0)}.
\tag{9}
$$

This bounds the full mode sum. Consequently, with $L_s=C_s+2$,

$$
\|H_{A,d}\|_\infty\le e^{L_s\delta},\qquad
\|H_{A,d}-1\|_1
\le3\delta\log(8/\delta)+A^{-1}(e^{C_s\delta}-1).
\tag{10}
$$

For two complete strings, the exact scalar and regular cross interaction is

$$
\prod_{i,j=0}^{d-1}W_r(xa^{i-j})
=A^{-(d-1)}S_A(x)
\exp\!\left[\sum_{m\ge1}\frac{c_m}{m}(x^m+x^{-m})\right],
\quad
c_m=\frac{h_m a^{-(d-1)m}(1-A^m)^2}{1-a^m}.
\tag{11}
$$

The scalar prefactor follows from $a^{-d^2}(1-x)^2/[(1-Ax)(1-A^{-1}x)]=A^{-(d-1)}S_A(x)$. For $d\nmid m$, $|1-a^m|\ge\eta_d:=\sin(2\pi/d)>0$. For $d\mid m$, setting $t=r^{m/2}$ and $z=p^m$ gives the exact cancellation

$$
\frac{h_m}{1-a^m}
=\frac{z}{t(1+t)(1-z)^2}
\left(2-\frac{z(1+t)}t\right).
\tag{12}
$$

Thus, with $q_*=e^{-3\beta_s/4}<1$,

$$
\left|\frac{h_m a^{-(d-1)m}}{1-a^m}\right|
\le\frac{6q_*^m}{\eta_d(1-|p|)^2},\qquad
\sum_{m\ge1}\frac{|c_m|}{m}\le D_s\delta^2,
\quad
D_s=\frac{6q_*}{\eta_d(1-|p|)^2(1-q_*)^2}.
\tag{13}
$$

All constants are finite for each fixed $s$; no uniformity as $s$ grows with $N$ is asserted.

## Signed background theorem

Allow $dM+k\le N$ and fix arbitrary retained particles $u_i\in\mathbb T$. Move all center circles together to $|v|=r^{-(d-1)/2}$. The endpoint poles in $v$ are $au_i$ and $u_i/A$, so this move crosses none. Center ratios remain unchanged. Define

$$
B(z)=\prod_{i=1}^kH_{A,d}(r^{(d-1)/2}u_i/z),\qquad
b_0=\int B\,d\mu.
\tag{14}
$$

The scalar center integral and normalized positive center measure are

$$
\mathcal J_{M,d}^{(0)}
=A^{-(d-1)\binom M2}\frac{M!\delta^M}{(A;A)_M},\qquad
d\nu_{A,M}\ \propto\ \prod_{i<j}S_A(z_i/z_j)\,d\mu^M.
\tag{15}
$$

With the full $U(N)$ diagonal convention, the regular source of the background is $\mathcal R_{\rm bg}=\sum_m c_mV_mV_{-m}/m$, so $|\mathcal R_{\rm bg}|\le D_s\delta^2M^2$. The normalized mixed multiplier is

$$
\widetilde{\mathcal E}_{M,k}^{(s)}(u)
=\int e^{\mathcal R_{\rm bg}(z)}\prod_{j=1}^MB(z_j)\,d\nu_{A,M}(z).
\tag{16}
$$

Fix $c>0$ and assume $0<\delta N^2\le c$. Equation (10) gives $\|B\|_\infty=1+O_{s,c}(N^{-1})$ and $\|B-1\|_1=O_{s,c}(\log N/N)$. The full canonical-cycle proof in equations (7)--(16) of [finite-beta-dilute-center.md](finite-beta-dilute-center.md) therefore applies without alteration. Since $Mk\le N^2/(4d)$, its mean satisfies

$$
C_{s,c}^{-1}N^{-3c/(2d)}\le|b_0|^M\le e^{L_sc/(4d)}.
\tag{17}
$$

The background regular source has absolute effect $O_{s,c}(N^{-2})$. Dividing by the lower bound in (17) gives the signed relative theorem

$$
\boxed{
\widetilde{\mathcal E}_{M,k}^{(s)}(u)
=b_0(u)^M\left[1+O_{s,c}\!\left(
\frac{\log N}{N}+N^{-2+3c/(2d)}\right)\right],
\qquad 0<c<\frac{4d}{3}.}
\tag{18}
$$

This is uniform in every retained position and proves a nonzero multiplier for sufficiently large $N$. For the physical radial choice $r=e^{-\beta_s/N^2}$, take $c=d\beta_s$; then $3c/(2d)=3\beta_s/2<2$ for every even $s\ge2$. In the $SU(N)$ convention, retain the rank-independent regular factor $e^{-G}$, $G=\sum_m(1-a^m)h_m/m$, as in the fifth-root note.

For reference, the scalar center normalization obeys $\log\mathcal J_{M,d}^{(0)}=(2d-1)\delta M(M-1)/4+O_d(\delta^2M^3)$ when $M\delta\to0$. It therefore has bounded logarithm in the scaling used here.

The family $\beta_s\to0$ along even $s$ is compatible with a fixed-parameter small-temperature ordinary-core theorem: choose $s$ first, then take $N\to\infty$. The retained core has the required same onset phase by (1)--(3). This parameter match does not by itself prove coefficient embedding or prevent cancellation after integration over retained eigenvalues. The factor $b_0(u)^M$ varies with those eigenvalues, and their mutual poles, internal string residues, and Weyl combinatorics still require their own estimates.
