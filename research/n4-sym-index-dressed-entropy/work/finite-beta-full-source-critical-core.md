# A full-source critical core and its radial phase

Date: 2026-10-20. Continuum continuation with every physical higher mode produces a smooth conditional critical branch on five checkpoints of the retained physical field interval. Its resolved modulus maximum has real radial action approximately $1.53737657$, above $P_*=3\beta/2$, but its complex radial derivative is approximately $0.31354967i$. It is therefore not a stationary point of the signed radial integral. Direct attempts to impose the actual radial equation approach a cut containing internal vector zeros and fail independent force convergence. The distinction is structural: maximizing the modulus of this conditional branch does not identify the contributing full saddle.

The [script](finite_beta_full_source_critical_core.py) and [data](finite_beta_full_source_critical_core.json) retain the full product evaluator, the continuation, the independently probed force, and the failed stationary attempts. This is floating-point continuum evidence, not an interval proof, a classification of all critical measures, or a thimble-participation theorem. No finite-rank extrapolation is used.

## Continuum equation

Use the limiting benchmark $\delta=0$, $t=\zeta=e^{2\pi i/5}$, $p=e^{-\beta-i\pi/5}$, $v=p\zeta^2$, and the physical $g_m$ of [finite-beta-conditional-concentration.md](finite-beta-conditional-concentration.md). At field $c=\sqrt{g_1y}$ the reflection-symmetric continuum equation is

$$
2c\sin\theta
=\operatorname{PV}\int\left[
2k_\zeta(\theta-\eta)
-2\sum_{m\ge2}g_m\sin m(\theta-\eta)
\right]d\mu(\eta),
\tag{1}
$$
$$
k_\zeta(d)=\frac12\cot\frac d2
+\frac{\sin d}{2(\cos d-\cos(2\pi/5))}.
\tag{2}
$$

The Fourier series in (1) is used as a definition only in its convergence annulus. Elsewhere its entire higher-mode content is evaluated by the meromorphic product of [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md).

Parameterize the straight reference cut by $\theta=bx$ and write

$$
d\mu=\frac{\sqrt{1-x^2}}\pi
\left[\sum_{j\ge0}a_jU_{2j}(x)\right]dx,
\qquad a_0=2.
\tag{3}
$$

At fixed complex endpoint $b$, equation (1) is linear in $c$ and the remaining density coefficients. Thus a collocation solve gives $c(b)$ and a normalized conditional measure. The physical-ray condition is $c(b)=\sqrt{g_1y}$, whereas the actual complex radial stationarity condition is

$$
\boxed{c(b)=g_1m_1(b),\qquad
m_1(b)=\int\cos\theta\,d\mu(\theta).}
\tag{4}
$$

The scalar branch supplies the starting endpoint at $y=6.6$. Nine coupling values multiply the complete higher source from zero to one. Subsequent checkpoints are $y=6.6,4,2,1,0.6$. Cumulative-mass inversion produces the positive-mass contour used in the action quadrature. Its numerical invertibility and force probes are recorded; a global contour identity for these critical measures is not inferred.

## Complete source and vector-zero subtraction

Put

$$
\begin{aligned}
(A_r)&=(v,p,p^2,v^2,tv,tp,tp^2),\\
(C_r)&=(2,-2,2,-1,-2,2,-1).
\end{aligned}
$$

The exact one-sided regular logarithm and its logarithmic derivative are

$$
\mathcal L(d)=-\sum_{r}\sum_{k\ge0}C_r(k+1)
\log(1-A_rp^ke^d),
$$
$$
\mathcal D(d)=\sum_r\sum_{k\ge0}C_r(k+1)
\frac{A_rp^ke^d}{1-A_rp^ke^d}.
\tag{5}
$$

The added conditional force is

$$
i[\mathcal D(id)-\mathcal D(-id)]+2g_1\sin d.
\tag{6}
$$

The last term removes mode one exactly. Only the auxiliary product index $k$ is truncated, at $64$; no physical Fourier mode is omitted. If $|\operatorname{Re}d|\le S$, put $r=|p|$, $\rho=\max_r|A_r|e^S$, and $K=65$. A bound for the omitted difference of logarithmic derivatives is

$$
\frac{2\sum_r|C_r|\,\rho}{1-\rho r^K}
\frac{r^K[(K+1)-Kr]}{(1-r)^2}.
\tag{7}
$$

The density force becomes difficult near a collinear cut because the full vector factor has order-two zeros at ratios $p^k$, $k\ne0$. These are zeros of the integrand, but poles of its logarithmic force. Define

$$
b_{\mathrm v}=\frac\pi5-i\beta.
\tag{8}
$$

The four force poles at $d=\pm b_{\mathrm v},\pm2b_{\mathrm v}$ have residue two. The script subtracts $2/(d-d_0)$ for each of them before quadrature and integrates those pieces exactly, using

$$
\int_{-1}^1\frac{\sqrt{1-v^2}}\pi
\frac{U_n(v)}{z-v}\,dv
=q(z)^{n+1},\qquad
q(z)=z-\sqrt{z^2-1},\quad |q(z)|<1.
\tag{9}
$$

Consequently their contributions to column $j$ at a probe $x$ are $(2/b)q(x-d_0/b)^{2j+1}$. This removes quadrature failure caused by an unresolved nearby Cauchy pole. It does not make the density analytic when the pole actually lies on the cut; the limiting branch must retain its boundary prescription.

## Resolved modulus maximum

For the continued full-source conditional action $\mathcal S(c)$, the envelope derivative gives

$$
\frac{d}{dy}[\mathcal S(\sqrt{g_1y})-y]
=\frac{cm_1}{y}-1
=\frac{g_1m_1}{c}-1.
\tag{10}
$$

The maximum of its real part along the original positive $y$ ray is numerically

$$
\begin{aligned}
y_{\max}&=2.8901883650583,\\
c&=3.2106016853727+0.6370125023963i,\\
b&=0.9514739138912-0.4059318401944i,\\
m_1&=0.9199876154003+0.0997239822281i.
\end{aligned}
\tag{11}
$$

Here

$$
\operatorname{Re}(\mathcal S-y)=1.53737657\ldots,
\qquad P_*=1.2167336027921\ldots,
\tag{12}
$$

but the actual signed derivative is

$$
\boxed{\frac{g_1m_1}{c}-1
=0.3135496666686\,i+O(10^{-14}).}
\tag{13}
$$

Equivalently, $c-g_1m_1=0.1997350577901-1.0066830882541i$. The conditional modulus maximum therefore has radial phase variation of order $N^2$; it cannot be treated as a stationary contribution to the signed radial integral merely because (12) exceeds the target.

Increasing the even Chebyshev basis from $32$ to $48$ changes this endpoint by less than $8\times10^{-16}$. Independent force probes have relative residual below $2.4\times10^{-15}$. Mass quadratures of orders $128$ and $256$ give radial real actions $1.5373764625$ and $1.5373765709$. These are numerical consistency diagnostics, not rigorous error enclosures.

The radial span of the resulting positive-mass curve is $0.8118636804$, slightly greater than $\beta=0.8111557352$. A direct higher-mode Fourier series is therefore not a valid global source evaluator there. The product evaluator (5) remains applicable; (7) gives a force-tail bound below $3.7\times10^{-20}$ on this curve.

## Failed smooth radial stationarity

Solving (4) directly does not yield a resolved smooth critical measure. With the exact vector-pole treatment (9), basis sizes $24$, $32$, and $48$ produce endpoints approximately

$$
0.64175-0.82406i,\qquad
0.64208-0.82516i,\qquad
0.63420-0.81873i.
\tag{14}
$$

The imaginary parts of their ratios to $b_{\mathrm v}$ decrease from $0.00264$ and $0.00224$ to $1.3\times10^{-5}$. However, independent force residuals remain between $0.0038$ and $0.0053$, and the linear-system condition number grows from about $17$ to $34$. The middle solve satisfies its finite collocation equations to roundoff, illustrating why that residual alone is insufficient. All three attempts are explicitly marked unresolved in the saved data; no stationary action is assigned to them.

This behavior is consistent with approaching a nonsmooth vector-zero cut. At $b=b_{\mathrm v}$, differences of points inside $[-b,b]$ equal $\pm b_{\mathrm v}$, so the vector zero is internal to the pair domain. It is not merely an endpoint singularity or a small omitted Fourier correction.

For comparison, the explicit triangular trial measure

$$
\theta=b_{\mathrm v}s,\qquad d\mu=(1-|s|)ds,
\qquad -1\le s\le1
\tag{15}
$$

has first moment

$$
m_{1,\triangle}
=\left[\frac{2\sinh(\log p/2)}{\log p}\right]^2
=1.01919924733+0.08639185461i.
\tag{16}
$$

Its self-consistent field and radial coordinate would be

$$
c_\triangle=g_1m_{1,\triangle}
=3.36964768005+1.73842880994i,
$$
$$
y_\triangle=g_1m_{1,\triangle}^2
=3.28415629028+2.06291544708i.
\tag{17}
$$

The size-$48$ attempted field differs from $c_\triangle$ by approximately $4.65\times10^{-4}$. This moment comparison supports investigating the singular collinear limit. The present computation does not prove that (15) solves the boundary-value saddle equation or participates in the physical cycle; those are separate analytic questions treated in [finite-beta-triangular-core-obstruction.md](finite-beta-triangular-core-obstruction.md).

## Consequence

Retaining all higher modes changes the scalar critical branch substantially, but it does not repair the inference from a high conditional modulus to index pressure. The well-resolved physical-ray maximum is not radially stationary, while the attempt to enforce signed stationarity drives the smooth density representation toward an internal vector-zero limit with complex $y$. A suitable boundary-value treatment of that limit and a deformation of the signed radial integral are therefore more directly connected to the remaining problem than further smooth conditional maxima or finite-rank density-action tables.

Run the numerical exploration with:

```sh
uv run work/finite_beta_full_source_critical_core.py
```
