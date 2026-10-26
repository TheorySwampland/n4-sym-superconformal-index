# Gaussian support bound for the conformal-center tail

Date: 2026-10-27. Batch 53, baseline `83186bc`. The exact positive Haar conformal-center density admits a stronger outer-tail bound than the earlier cluster estimate. A scalar chord inequality uses the original first-moment constraint, while the actual centered Haar Gaussian comparison controls the remaining half of the logarithmic source. The resulting rate grows as one quarter of $\log[1/(1-r^2)]$ near the boundary. An explicit polynomial prefactor remains integrable for every integer rank $N\ge4$.

Combining this bound with the complete physical-factor comparison gives a larger, still explicitly defined, suppressed outer annulus for every admissible profile used here, including the new constant-height plateau. It does not estimate the remaining compact radial gaps or settle the original four-charge claim. The [entry](../ENTRY.md) was reread in full. The deductions below use the established coarea normalization and centered Gaussian theorem; no old numerical certificate is rerun. New deductions await separate independent review.

## Actual positive center density

Use the exact [conformal-center decomposition](one-nome-conformal-center-cycle-44.md), with

\[
d\sigma_N(w)=
(N^2-|P_2(w)|^2)\delta^{(2)}(P_1(w))\,d\mu_N(w).
\tag{1}
\]

The measure retains the original trace constraint and its coarea factor; it is not normalized to mass one. Rotational invariance gives the radial density

\[
\begin{aligned}
F_N(r)&=2\pi(1-r^2)^{N^2-2}
\int\prod_{j=1}^N|1+rw_j|^{-2N}\,d\sigma_N(w),\\
\mathbb P_{\mu_N}\{|a(U)|>1-\delta\}
&=\int_{1-\delta}^1rF_N(r)\,dr.
\end{aligned}
\tag{2}
\]

Here $a(U)$ is the actual conformal center of the original CUE configuration. The factor $2\pi$ in (2) is the angular integration of ordinary Lebesgue area in the center disk. The exceptional balanced antipodal configurations are handled by the same nonnegative limiting coarea identity as in the original decomposition.

Put

\[
L(r)=-\log(1-r^2),\qquad
\tau_k(r)=\frac{(-1)^kr^k}{\sqrt{k}},\quad k\ge2,
\qquad X_k=P_k/\sqrt{k}.
\tag{3}
\]

The logarithmic power series is absolutely convergent for every $r<1$. Since $P_1=0$, the product in (2) equals $\exp[2N\operatorname{Re}(\tau^*X)]$. Moreover

\[
\|\tau(r)\|^2=L(r)-r^2,
\qquad D_\tau(r):=\sum_{k\ge2}\sqrt{k}|\tau_k(r)|
=\frac{r^2}{1-r}.
\tag{4}
\]

Thus all source modes are kept, and their weighted norm is explicit up to the boundary.

## A pointwise chord inequality

For $|w|=1$, write $t=\operatorname{Re}w\in[-1,1]$. The function

\[
t\longmapsto\log|1+rw|
=\frac12\log(1+r^2+2rt)
\]

is concave. It therefore lies above its endpoint chord:

\[
\boxed{
\log|1+rw|
\ge\frac12\log(1-r^2)+\operatorname{arctanh}(r)\operatorname{Re}w.
}
\tag{5}
\]

For every actual centered empirical shape, summing (5) gives

\[
\sum_{j=1}^N\log|1+rw_j|
\ge\frac N2\log(1-r^2).
\tag{6}
\]

This uses the complete complex condition $P_1=0$ through its real part. It does not constrain higher moments or assume a smooth shape density. The equally weighted antipodal measure saturates (6), so that elementary positivity step is sharp.

## Split the full source before comparison

Let $0\le\alpha\le1$. Apply (6) only to the residual source $(1-\alpha)\tau$. It gives the pointwise bound

\[
e^{2N(1-\alpha)\operatorname{Re}(\tau^*X)}
\le e^{N^2(1-\alpha)L(r)}.
\tag{7}
\]

For the remaining source $\alpha\tau$, the actual [centered Haar comparison](one-nome-negative-quadratic-rate-47.md), equation (10) with $H=0$, gives

\[
\int e^{2N\alpha\operatorname{Re}(\tau^*X)}\,d\sigma_N
\le\frac{16e^3}{\pi}N^4
\left(1+\frac{2\alpha r^2}{1-r}\right)^2
e^{N^2\alpha^2(L(r)-r^2)}.
\tag{8}
\]

No determinant factor occurs when $H=0$. The weighted source norm in (4) makes the prefactor in (8) explicit; it is not hidden in a constant that might grow uncontrollably as $r\uparrow1$.

Combining (2), (7), and (8) proves, for $N\ge3$ and $0\le r<1$,

\[
\boxed{
F_N(r)\le32e^3N^4(1-r^2)^{-2}
\left(1+\frac{2\alpha r^2}{1-r}\right)^2
\exp\!\left[N^2\{-\alpha L(r)+\alpha^2(L(r)-r^2)\}\right].
}
\tag{9}
\]

Equation (9) is a bound for the actual finite-rank center density. The Gaussian inequality is used as an upper comparison for one part of the complete source, rather than as a replacement of the shape measure.

The optimal displayed rate is $-I(r)$, where

\[
I(r)=
\begin{cases}
r^2,&L(r)\le2r^2,\\[2pt]
\displaystyle\frac{L(r)^2}{4(L(r)-r^2)},&L(r)\ge2r^2,
\end{cases}
\qquad I(0)=0.
\tag{10}
\]

The minimizing parameter is $\alpha=1$ in the first case and $\alpha=L/[2(L-r^2)]$ in the second. In particular $I(r)\ge r^2$, and near the boundary

\[
I(r)=\frac14L(r)+\frac14r^2+O(L(r)^{-1}).
\tag{11}
\]

For direct integration it is enough to take $\alpha=1/2$. Since $1-r+r^2\le1$, its prefactor satisfies

\[
\boxed{
F_N(r)\le32e^3N^4(1-r)^{-4}
\exp\!\left[-\frac{N^2}{4}\{L(r)+r^2\}\right].
}
\tag{12}
\]

The power $(1-r)^{-4}$ includes both the original center Jacobian and the complete weighted-source prefactor.

## Integrable outer tail

Let $0<\delta\le1/8$. For $1-\delta<r<1$, use $1-r^2\le2(1-r)$ and $r^2\ge(1-\delta)^2$ in (12). For every integer $N\ge4$, direct integration gives

\[
\boxed{
\mathbb P\{|a(U)|>1-\delta\}
\le
\frac{32e^3N^4}{N^2/4-3}\,\delta^{-3}
\exp\!\left[
\frac{N^2}{4}\{\log(2\delta)-(1-\delta)^2\}
\right].
}
\tag{13}
\]

The denominator is positive already at $N=4$. The simpler prefactor $512e^3N^2\delta^{-3}$ is valid throughout that range. For each fixed $\delta$, the quadratic rate is therefore at most

\[
\frac14\log(2\delta)-\frac14(1-\delta)^2.
\tag{14}
\]

This improves the earlier cluster rate $3+\frac1{12}\log\delta$ while preserving the exact positive center distribution. Both statements remain valid; (13) is the stronger input for the present boundary estimate. No large-rank approximation of the coarea measure or restriction to a selected shape has been used.

## Transfer to the complete physical cycle

Use the [complete physical comparison](one-nome-center-boundary-suppression-46.md). Let the smooth admissible phase have image-circle height at most $Y=49/100$, $0\le\psi\le\psi_0$, and outer Jacobian bounded by $J_\sharp$. Define

\[
\eta_* =\operatorname{arsinh}\frac{Y}{2\cos(\psi_0/2)},
\qquad A_Y=e^{2\operatorname{arsinh}Y},
\qquad\mathcal C=\exp\left(\sum_{m\ge1}\frac{f_m}{m}\right),
\tag{15}
\]

and retain the entire convergent factor product

\[
V_Y=
\prod_{n\ge1}(1+A_Y|p|^n)^2(1+A_Y|q|^n)^2
\prod_{a,b\ge0}
\left[
\frac{1+A_Y|\xi|^2|p|^a|q|^b}
{1-A_Y|\xi||p|^a|q|^b}
\right]^6.
\tag{16}
\]

Every denominator is positive by the established physical pole clearance. Put

\[
B_Y=\frac12\log(1+Y^2)+2\eta_*+\frac12\log V_Y.
\tag{17}
\]

The exact comparison multiplies the Haar-center tail by $J_\sharp(1+Y^2)^{(N^2-2)/2}e^{2N^2\eta_*}|\mathcal C|^NV_Y^{N(N-1)/2}$. Combining it with (13), and using $V_Y^{-N/2}\le1$, proves

\[
\boxed{
\begin{aligned}
\operatorname{TV}_{\rm out}(\delta)
\le{}&\frac{32e^3J_\sharp}{1+Y^2}
\frac{N^4}{N^2/4-3}\,\delta^{-3}|\mathcal C|^N\\
&\times\exp\!\left[N^2\left\{
B_Y+\frac14\log(2\delta)-\frac14(1-\delta)^2
\right\}\right],\qquad N\ge4.
\end{aligned}
}
\tag{18}
\]

All physical factors, the original trace constraint, the center Jacobian, and every shape in the annulus are retained. A fixed rank-independent normalization does not change its quadratic rate; the explicit Cartan factor in (18) has only a linear-in-rank logarithm.

For any desired $\eta>0$, one constructive choice is

\[
\delta_\eta=
\min\left\{\frac18,\ \frac12e^{-4(B_Y+2\eta)}\right\}.
\tag{19}
\]

It makes the displayed quadratic exponent at most $-2\eta$. Consequently $\operatorname{TV}_{\rm out}(\delta_\eta)\le e^{-\eta N^2}$ for every sufficiently large integer $N$. Formula (18) is the explicit finite-rank bound before absorbing its prefactor. The new width has exponential dependence $e^{-4B_Y}$, whereas the previous cluster construction used $e^{-12(B_Y+3+\text{additional nonnegative terms})}$. The product majorant can still make either width small; no visibly broad outer annulus is asserted without evaluating (17).

## Compatibility with the constant-height plateau

The [new profile](one-nome-fixed-height-positive-moment-transfer-53.md) retains the old contour below its joining interval and has constant outer height $Y_{\rm ref}=Y(c(9/10))<49/100$ for $r\ge4/5$. On that plateau,

\[
\psi(r)=\arcsin\frac{Y_{\rm ref}(1-r^2)}{2r},
\qquad
|r\psi'(r)|=
\frac{Y_{\rm ref}(r+r^{-1})}{2\cos\psi(r)}<0.51.
\tag{20}
\]

Indeed $r+r^{-1}\le2.05$ and $\sin\psi(r)\le(49/100)(9/20)/2$ for $r\ge4/5$. Thus $J_\sharp=2$ is a simple valid outer bound, and the sharper value $1.13$ is also sufficient. The joining interval below $4/5$ does not enter the annulus $r>1-\delta$, $\delta\le1/8$. The same physical product (16) therefore applies to the changed profile.

This boundary result combines with the [connected certificate on $[0.85,0.95]$](one-nome-connected-outer-positive-moment-cover-53.md) on that one admissible cycle. It supplies no estimate for the joining interval or any other compact gap; those remain part of the full one-nome problem.
