# Fixed-temperature horizon Robin variation

## Result

The complete first-order eight-derivative scalar kernel admits an exact horizon Robin insertion formula on the inherited dissipative contour. At the wall, set

\[
\Omega=e^{i\pi/4}W,\qquad k=e^{-i\pi/4}K,\qquad
\kappa=K W^{-1/3},\qquad s=K/W,
\qquad d=r_t(s)=\left(\frac{s^2}{1+s^2}\right)^{1/4}.
\tag{1}
\]

For $W\geq1$ and $\kappa\geq2$, keep this classical anchor fixed while varying the effective coupling at fixed physical temperature. Let $z$ be the classical passive Robin parameter, and let $\dot z$ denote the first variation of its corrected canonical kinetic flux. Then

\[
\boxed{
\frac{|\dot z|}{W^4}
\leq C|z|+C(1+\kappa^{11/2})\operatorname{Re}z
\leq C(1+\kappa^6)|z|.}
\tag{2}
\]

The constants are independent of $W,K$ in this tail. Equivalently, (2) bounds the derivative with respect to $\Gamma=\gamma\Omega^4$ in magnitude. It is an actual insertion estimate using the classical incoming solution, not a derivative of an assumed finite-$\gamma$ positive origin family.

For positive real outer transfer coefficients $\mathsf a,\mathsf b$, the same proof gives

\[
\boxed{
\frac{|\dot z|}{W^4|\mathsf a+\mathsf b z|^2}
\leq\frac{C(1+\kappa^6)}{\mathsf a\mathsf b}.}
\tag{3}
\]

Thus the inner horizon insertion preserves the outer-barrier exponential with a polynomial scaled-momentum loss. The outer transfer variation and the full paired response must retain the same field, flux, and temperature conventions.

## Actual fixed-temperature operator

Use the coefficient functions $a=a_r$, $b=a_t$, $c=a_x$, and $d_0=a_0$ from [kk-lower-kernel.md](kk-lower-kernel.md), with $w=r^{-4}$:

\[
\begin{aligned}
a&=-75w-165w^2+501w^3,\\
b&=75w+129w^2+27w^3,\\
c&=1014w^2-1720w^3,\\
d_0&=-4050w^2+3816w^3+\frac{135}{4}w^4.
\end{aligned}
\tag{4}
\]

The horizon stays at $r=1$ in dimensionless coordinates. Holding physical temperature fixed requires

\[
\Omega_\gamma=(1+15\gamma)\Omega+O(\gamma^2),\qquad
k_\gamma=(1+15\gamma)k+O(\gamma^2).
\tag{5}
\]

Set $g=r\phi$ and retain the classical coordinate

\[
\eta=\frac14\log\frac{r^2-1}{r^2+1},\qquad
\frac{d\eta}{dr}=\frac{r}{r^4-1}.
\tag{6}
\]

The full radial equation through first order becomes

\[
-\partial_\eta[(1+\gamma a)g_\eta]
+[Q+\gamma B]g=O(\gamma^2),
\qquad
Q=1-w+k^2r^2(1-w)-\Omega^2r^2,
\tag{7}
\]

where direct transformation of the actual kernel gives

\[
\begin{aligned}
B={}&P(w)-(b+30)\Omega^2r^2
+(c+30)k^2r^2(1-w)-48k^4w^2(1-w),\\
P(w)={}&75-3675w+1422w^2
+\frac{34899}{4}w^3-\frac{26187}{4}w^4.
\end{aligned}
\tag{8}
\]

The two $+30$ terms come from (5). The $k^4$ vertex is already first order, so rescaling its momentum would only affect the next effective order. No kernel coefficient has been dropped.

The ground transformation has the action boundary term

\[
-\left[(r^2-r^{-2})(1+\gamma a)g^2\right]_{\rm endpoints}.
\tag{9}
\]

It vanishes at the horizon, and its first-order part vanishes at the AdS boundary for a fixed source. At an artificial matching surface it must be retained or canceled against the adjoining interval. The canonical $g$ flux used below is defined after this term has been treated consistently.

## Exact insertion and endpoint normalization

Take the inherited horizontal contour of [kk-horizon-passive-impedance.md](kk-horizon-passive-impedance.md):

\[
\eta=t-i\alpha,\quad -\infty<t\leq0,\qquad
\alpha=\frac12\arctan(d^{-2}),\qquad r(0)=e^{-i\pi/4}d.
\tag{10}
\]

Write $g_d=g(0)$ and $u=g/g_d$. The classical solution has no zero on the contour, and

\[
z=i\frac{g_t(0)}{g(0)},\qquad
\operatorname{Re}z=\int_{-\infty}^0H(t)|u(t)|^2dt>0,
\qquad H=-\operatorname{Im}Q.
\tag{11}
\]

For the perturbed equation define the corrected canonical flux

\[
z_\gamma=i[1+\gamma a_d]\frac{g_{\gamma,t}(0)}{g_\gamma(0)}.
\tag{12}
\]

Lagrange's identity, including the kinetic variation, gives exactly

\[
\boxed{
\dot z=i\int_{-\infty}^0
\left[a(u_t)^2+B u^2\right]dt.}
\tag{13}
\]

There is no complex conjugation in this analytic Born bilinear. To derive it, differentiate (7), form $g\dot g_t-g_t\dot g$, and observe

\[
\partial_t\left[g\dot g_t-g_t\dot g+a g g_t\right]
=a(g_t)^2+B g^2.
\]

The horizon boundary term vanishes because the incoming solution decays there. Division by $g_d^2$ automatically includes the variation of the endpoint normalization. Multiplying the incoming solution by an arbitrary coupling-dependent scalar changes neither side of (13).

The fixed-temperature index is unchanged: $a(1)=261$, $b(1)=231$, and $b(1)+30=a(1)$. Thus $B(1)=a(1)Q(1)=-261\Omega^2$. The incoming exponent in (6) is $-i\Omega$ through this order. There is no hidden horizon-index variation to add to (13).

Integrating its kinetic term by parts gives a form better suited to an absolute estimate:

\[
\boxed{
\dot z-a_dz+\frac i2a_{\eta,d}
=i\int_{-\infty}^0 E(t)u(t)^2dt,
\qquad E=B-aQ+\frac12a_{\eta\eta}.}
\tag{14}
\]

The explicit Schrödinger insertion is

\[
\begin{aligned}
E=(1-w)\Big[&-225-6585w+34647w^2-\frac{144153}{4}w^3\\
&-6\Omega^2r^2(5+30w+79w^2)\\
&+k^2r^2(30+75w+1179w^2-2221w^3)
-48k^4w^2\Big].
\end{aligned}
\tag{15}
\]

In particular $E$ vanishes at the horizon, as does
$a_\eta=-4r^{-2}(1-w)a_w$.
The factor $1-w$ is important for the contour estimate below. For an impedance defined with the uncorrected kinetic coefficient, omit $a_dz$ from the left side of (14). At the central endpoint $a_d$ is real and $a_{\eta,d}$ is purely imaginary, so the two explicit endpoint corrections in (14) have their indicated, definite phases.

## Contour geometry and scaled coefficient

Write $q=r^2=A-iB_c$, with $A,B_c>0$ in the contour interior, and $R=|q|$. Put $\rho=e^{4t}$ and $v=d^4$. The exact geometry gives

\[
A=\frac{1-\rho^2}{D},\qquad
B_c=\frac{2\rho\sin(4\alpha)}D,\qquad
D=1-2\rho\cos(4\alpha)+\rho^2,
\]

\[
\sin(4\alpha)=\frac{2d^2}{1+d^4},\qquad
d^2\leq R\leq1,\qquad
A\geq c\min(1,-t).
\tag{16}
\]

The passive identity has a positive geometric part

\[
H\geq H_g:=\frac{2AB_c}{R^4}.
\tag{17}
\]

This uses $d\geq r_t$, so the frequency and momentum part of $H$ is nonnegative. A useful exact cancellation is

\[
|1-w|=\frac{|q^2-1|}{R^2}
=\frac{(1+d^4)B_c}{d^2R^2}.
\tag{18}
\]

Consequently (15), including its horizon factor, obeys

\[
\frac{|E|}{W^4H}
\leq\frac C{A d^2}
\left[\frac{R^{-4}}{W^4}
+\frac{R^{-1}}{W^2}
+\frac{K^2R^{-3}}{W^4}
+\frac{K^4R^{-2}}{W^4}\right].
\tag{19}
\]

The tail variables impose useful identities rather than an extra frequency loss. Since $s\leq\kappa$ for $W\geq1$,

\[
\begin{aligned}
\frac{d^{-12}}{W^4}&=\frac{(1+s^2)^3}{\kappa^6}\leq C,\\
\frac{d^{-6}}{W^2}&\leq C,\\
\frac{K^2d^{-10}}{W^4}&=\frac{(1+s^2)^{5/2}}{\kappa^3}\leq C\kappa^2,\\
\frac{K^4d^{-8}}{W^4}&=(1+s^2)^2\leq C\kappa^4.
\end{aligned}
\tag{20}
\]

Using $R\geq d^2$, (19) therefore reduces to

\[
\boxed{\frac{|E|}{W^4H}\leq C(1+\kappa^4)\frac{d^2}{A}.}
\tag{21}
\]

This bound is uniform near the horizon; the factors $B_c$ have canceled. Its apparent divergence at the central endpoint is real: $H$ vanishes there while $E$ is generally nonzero. A pointwise supremum of $|E|/H$ would not prove the desired estimate.

## Endpoint layer without frequency loss

Define

\[
\Lambda=1+Wd^3+Kd\leq C(1+\kappa^{3/2}),\qquad
\varepsilon=c_0\frac{d^2}{\Lambda},
\tag{22}
\]

where $c_0>0$ is a sufficiently small absolute constant. On $-2\varepsilon\leq t\leq0$, the exact equation $q_t=2(q^2-1)$ gives

\[
R\asymp d^2,\qquad B_c\asymp d^2,\qquad A\asymp -t,
\qquad |Q|\leq C d^{-4}\Lambda^2.
\tag{23}
\]

Thus the rescaled classical equation for $v(y)=u(-\varepsilon y)$ on $0\leq y\leq2$ is $v''=\varepsilon^2Q(-\varepsilon y)v$, with coefficient norm as small as needed by choosing $c_0$. Elementary Volterra comparison with the affine function $v(0)+yv'(0)$ gives the two uniform estimates

\[
\int_{-\varepsilon}^0|u|^2dt
\leq C\int_{-2\varepsilon}^{-\varepsilon}|u|^2dt,
\qquad
\int_{-2\varepsilon}^{-\varepsilon}|u|^2dt\geq c\varepsilon.
\tag{24}
\]

The second estimate uses $u(0)=1$. For clarity, the affine Gram matrix on $1\leq y\leq2$ is strictly positive; a sufficiently small Volterra perturbation preserves its lower eigenvalue. Both estimates hold for arbitrary complex initial derivative, so no upper bound on the unknown impedance has been assumed.

On the shell $-2\varepsilon\leq t\leq-\varepsilon$, equations (17) and (23) give $H\geq c\varepsilon d^{-6}$. On the whole layer, (15) and (20) give $|E|/W^4\leq C(1+\kappa^4)d^{-4}$. Consequently (24) proves

\[
\int_{-\varepsilon}^0\frac{|E|}{W^4}|u|^2dt
\leq C(1+\kappa^4)\frac{d^2}{\varepsilon}
\int_{-2\varepsilon}^{-\varepsilon}H|u|^2dt.
\tag{25}
\]

Outside that layer, (16) and (21) give the same bound pointwise. Combining the two regions yields the normalized insertion estimate

\[
\boxed{
\frac1{W^4}\left|\int_{-\infty}^0 E u^2dt\right|
\leq C(1+\kappa^4)\Lambda\operatorname{Re}z.}
\tag{26}
\]

The second inequality in (24) additionally proves a useful actual impedance lower bound:

\[
\boxed{\operatorname{Re}z\geq c\varepsilon^2d^{-6}
=c\frac{d^{-2}}{\Lambda^2}.}
\tag{27}
\]

This absorbs the explicit endpoint term in (14), since

\[
\frac{|a_d|}{W^4}\leq C,\qquad
\frac{|a_{\eta,d}|}{W^4}\leq C d^{-2}
\leq C\Lambda^2\operatorname{Re}z.
\tag{28}
\]

Equations (14), (22), (26), and (28) prove (2). The estimate uses a local layer whose width is determined by the actual endpoint scales. Replacing it by a layer based on $\sup|Q|$ over the whole horizon contour would introduce unnecessary positive powers of $W$ and would not give the normalized tail result.

## Outer matching and scope

For $\operatorname{Re}z\geq0$ and $\mathsf a,\mathsf b>0$,

\[
\frac{|z|}{|\mathsf a+\mathsf b z|^2}\leq\frac1{2\mathsf a\mathsf b},\qquad
\frac{\operatorname{Re}z}{|\mathsf a+\mathsf b z|^2}\leq\frac1{4\mathsf a\mathsf b}.
\tag{29}
\]

These follow from the same exact passive fractional-linear map used in [kk-horizon-current-bound.md](kk-horizon-current-bound.md). They turn (2) into (3), with no estimate of the unnormalized horizon amplitude. Artificial-interface contributions from (9) cancel when the outer insertion is written in the same canonical convention.

The derivation is confined to the first derivative at $\gamma=0$ of the complete displayed kernel. The contour stays away from the singular origin, and every energy estimate uses the classical solution and its exact passive current. No positive family at finite correction, no new boundary condition at the irregular effective origin, and no truncation of the quartic spatial term are assumed. The fixed-temperature scaling in (5) is included; the usual overall dimensional conversion of the final boundary response remains part of the outer response assembly. The result supplies the inner insertion estimate for a normalized-$\Gamma$ momentum tail. It does not alone identify the compact-core limit or prove an all-order continued remainder. This new derivation is pending separate review.
