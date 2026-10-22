# Full-source Gaussian domain and retained-tail continuation

Date: 2026-10-23. The full physical auxiliary Gaussian average has a precise source-space domain. For a nonzero analytic soft edge at a symmetric endpoint $b=u-ih$, the natural stationary Gaussian shift and its absolute action converge exactly when $2h\le\beta$ at the limiting fifth-root source. If $2h>\beta$, the ordinary source-action terms do not even tend to zero. At the resolved two-mode saddle this exponent is $2h-\beta=0.2151085662\ldots$, and the Abel source-action series has radius $0.8064538818\ldots<1$.

The obstruction has a usable replacement. Shift finitely many auxiliary modes, and retain every remaining physical mode through its meromorphic product. On the two-mode critical measure this gives a finite full-tail action derivative

$$
\mathcal W_{>2}=-0.049704713637065+0.036857202789509i,
$$

whereas the uncompleted Fourier moment partial sum has modulus of order $10^{27}$ by mode $401$. Continuing the actual signed stationary equation with the complete tail gives a numerically resolved branch through tail coupling $\tau=0.95$, with real action approximately $1.22229$. The increasingly difficult endpoint approaches the already known vector-zero geometry. The computation does not reach full coupling or establish a signed canonical asymptotic.

The source-space theorem, moment asymptotic, and finite-mode identity below are analytic deductions. Endpoint locations, the tail response, and the stationary continuation are floating-point evidence, not interval enclosures or a proof of the continuum branch. The deductions await independent review. The [script](finite-beta-full-source-gaussian-domain.py) and [data](finite-beta-full-source-gaussian-domain.json) record the new calculations. The established [two-mode calculation](finite-beta-two-mode-resummation.md), [full product](finite-beta-coupled-regular-source.md), and [full-source critical-core calculation](finite-beta-full-source-critical-core.md) are inputs.

## Exact source-space statement

Use the original finite-rank parameters

$$
\beta=\pi/\sqrt{15},\qquad \zeta=e^{2\pi i/5},\qquad
\delta_N=\beta/N^2,\qquad
t=\zeta e^{-\delta},\qquad p=e^{-\beta-i\pi/5},\qquad
v=p\zeta^2e^{\delta/2},
$$
$$
a_m(\delta)=\frac{1-t^m}{m}
\frac{(v^m-p^m)(2-v^m-p^m)}{(1-p^m)^2}.
\tag{1}
$$

Here $a_m$ denotes the full coefficient $g_m/m$, rather than the coefficient named $a_m$ in the source-susceptibility note. For $\kappa_\delta=\beta-\delta/2>0$,

$$
|a_m(\delta)|\le C_\beta\frac{e^{-\kappa_\delta m}}m.
\tag{2}
$$

The constant is uniform on compact subintervals of $0\le\delta<2\beta$: use $|1-t^m|\le2$, $|v|=e^{-\kappa_\delta}$, $|p|\le|v|$, and $|1-p^m|\ge1-|p|$. At finite rank take $\delta=\delta_N>0$, so the normalized scalar canonical functional has finite variation $V_{N,t}$.

Let $s_m^2=a_m$ and let $u_m,v_m$ be independent real Gaussian coordinates of density $\pi^{-1/2}e^{-x^2}$. Modes with $a_m=0$ may be omitted. The random external fields are

$$
A_m=s_m(u_m+iv_m),\qquad B_m=s_m(u_m-iv_m).
$$

For every $0\le s<\kappa_\delta/2$, their weighted $\ell^1$ norm is almost surely finite and has exponential moments of every fixed positive order. Indeed, the norm is bounded by $2\sum_m e^{sm}|a_m|^{1/2}(|u_m|+|v_m|)$, and these deterministic weights are summable by (2). The Gaussian moment-generating estimate is a summable product.

On the original unit torus, the scalar conditional function

$$
H_N(A,B)=\left\langle
e^{\sum_m(A_mP_m+B_mP_{-m})}\right\rangle_{N,t}
$$

is entire on $\ell^1\oplus\ell^1$ and obeys

$$
|H_N(A,B)|\le V_{N,t}
\exp[N(\|A\|_1+\|B\|_1)].
\tag{3}
$$

The elementary finite-dimensional Gaussian identity and dominated convergence therefore give the exact all-mode statement

$$
\boxed{\quad
F_N=\left\langle e^{\sum_{m\ge1}a_mP_mP_{-m}}\right\rangle_{N,t}
=\mathbb E H_N(A,B).
\quad}
\tag{4}
$$

No large-rank bound on $V_{N,t}$ is needed for this fixed-rank identity.

For complex sequences $\eta,\xi\in\ell^2$, the same cutoff limit justifies the infinite Cartesian translation

$$
\begin{aligned}
F_N=\mathbb E\bigg[&
e^{-2\sum_m(\eta_mu_m+\xi_mv_m)-\sum_m(\eta_m^2+\xi_m^2)}\\
&\times H_N\bigl(s_m[u_m+\eta_m+i(v_m+\xi_m)],
s_m[u_m+\eta_m-i(v_m+\xi_m)]\bigr)\bigg].
\end{aligned}
\tag{5}
$$

For a finite number of coordinates, shift each Cartesian contour on a rectangle; (3) and Gaussian decay remove its remote sides. For the cutoff limit, the stochastic linear sums converge in every finite $L^p$, their exponentials have uniform finite $L^p$ bounds, and Cauchy–Schwarz bounds the deterministic field increments by

$$
\sum_m e^{sm}|s_m\eta_m|
\le\left(\sum_m e^{2sm}|a_m|\right)^{1/2}\|\eta\|_2.
$$

Hölder's inequality and the exponential-moment bound preceding (3) then justify (5). Thus this formula does not assume an unspecified infinite-dimensional contour theorem.

For a reflection-symmetric stationary target $c_m=a_mm_m$, with external fields $A_m=B_m=Nc_m$, the recentering is

$$
\eta_m=N\sqrt{a_m}\,m_m,\qquad \xi_m=0.
$$

Its natural sufficient domain and its absolutely convergent stationary Gaussian action are controlled by the same condition:

$$
\boxed{\quad \sum_m|a_m||m_m|^2<\infty.\quad}
\tag{6}
$$

For nonsymmetric moments the analogous condition is $\sum_m|a_m|(|m_m|^2+|m_{-m}|^2)<\infty$. Equation (6) is not asserted to characterize every conceivable regularized contour. In particular, a purely real translation leaves each real axis unchanged. It is the domain of the ordinary convergent Gaussian recentering (5).

## Sharp soft-edge criterion

Let $b=u-ih$, $u,h>0$, and suppose a reflection-symmetric reference measure has the form

$$
d\mu(x)=\frac{\sqrt{1-x^2}}\pi A(x)\,dx,
\qquad -1\le x\le1,\qquad \theta=bx,
\tag{7}
$$

where $A$ is even, analytic near the segment, and $A(1)\ne0$. This is the endpoint class used by the existing scalar and two-mode calculations. Since the measure is even,

$$
m_m=\int\cos(mbx)\,d\mu(x)=\int e^{imbx}\,d\mu(x).
$$

Set $x=1-r$ near the dominant endpoint. Then $\sqrt{1-x^2}A(x)=\sqrt2A(1)r^{1/2}[1+O(r)]$ and $\operatorname{Re}(ib)=h>0$. Integrating this local expansion against $e^{-imb r}$ gives

$$
\boxed{\quad
m_m=D(b,A)e^{imb}m^{-3/2}[1+O(m^{-1})],\qquad
D(b,A)=\frac{A(1)}{\sqrt{2\pi}(ib)^{3/2}}.
\quad}
\tag{8}
$$

The branch of $(ib)^{3/2}$ has $\operatorname{Re}(ib)>0$. The rest of the segment is exponentially smaller after a fixed endpoint neighborhood has been removed. This is a direct Laplace endpoint argument, not a numerical fit.

At $\delta=0$, write $m\equiv r\pmod5$. For $r=1,\ldots,4$,

$$
a_m(0)=\frac{A_r}{m}p^m[1+O(e^{-\beta m})],\qquad
A_r=2(1-\zeta^r)(\zeta^{2r}-1)\ne0;
\tag{9}
$$

for $r=0$ the coefficient vanishes exactly. Combining (8)–(9), on every nonzero residue class,

$$
|a_m||m_m|^2
=|A_rD^2|\frac{e^{(2h-\beta)m}}{m^4}[1+O(m^{-1})].
\tag{10}
$$

Consequently (6) holds if and only if $2h\le\beta$. Equality is included because the soft edge supplies the summable factor $m^{-4}$. When $2h>\beta$, $a_mm_m^2$ does not tend to zero, so even an ordinary conditionally convergent Gaussian action is impossible. At each fixed $\delta>0$, one instead has $a_m(\delta)\sim2v^m/m$ as $m\to\infty$, and the corresponding threshold is $2h\le\beta-\delta/2$.

There is also an actual imaginary-contour obstruction at the two-mode endpoint. Exactly,

$$
(\operatorname{Im}\eta_m)^2
=\frac{N^2}{2}\left(|a_m||m_m|^2-\operatorname{Re}(a_mm_m^2)\right).
\tag{11}
$$

On any fixed nonzero residue class the asymptotic phase increment of $a_mm_m^2$ is $10u-\pi$. If this is not in $2\pi\mathbb Z$, infinitely many terms stay a fixed angular distance from the positive real axis. Equations (10)–(11) then force $\sum_m(\operatorname{Im}\eta_m)^2=\infty$. The finite-cutoff shifted Gaussian density alone has total variation $\exp[\sum_{m\le M}(\operatorname{Im}\eta_m)^2]$, so its limit is not the usual finite-variation product-contour translation. The physical two-mode value $u\approx0.714608$ is away from the exceptional phase alignment.

These statements are stronger than observing a pointwise failure of a pair Fourier annulus: they identify the integrated moment-action radius, its soft-edge power, and the auxiliary translation domain. They still allow deterministic fields $c_m=a_mm_m$ to be summable when $h\le\beta$, since then $|c_m|$ is of order $e^{-(\beta-h)m}m^{-5/2}$. A finite conditional external field therefore need not have a finite stationary Gaussian action.

## Actual two-mode crossing

At the established full two-mode endpoint, the size-$48$ representation gives

$$
\begin{aligned}
b&=0.714608074390703-0.513132150712913i,\\
A(1)&=1.687032922010641-0.033158138183059i,\\
D&=0.104998527160844-0.808997734135801i.
\end{aligned}
\tag{12}
$$

The ordinary Abel action series $\sum_{m\ge3}a_mm_m^2\sigma^m$ has, by (10) and the root test, radius

$$
R=e^{\beta-2h}=0.806453881765968\ldots.
\tag{13}
$$

The same statement applies to the polynomial density representation exactly, with its displayed endpoint; the exact continuum density has not been interval-enclosed. Along the existing two-mode family, this boundary is crossed at the numerical coupling

$$
\lambda_2=0.632519173006867\ldots,\qquad
b=0.743189807903189-0.405577867597361i.
\tag{14}
$$

This is a source-domain crossing, not evidence of a zero in the two-field stationary Hessian. At equality the action is still convergent; it diverges after crossing. Enlarging a bare higher-mode cutoff at the full two-mode endpoint cannot approximate the complete stationary action.

The script evaluates moments through the exact identity for the represented density

$$
m_m=\sum_{j=0}^{L-1}a_j(2j+1)(-1)^j
\frac{J_{2j+1}(mb)}{mb}.
\tag{15}
$$

Here $a_j$ are the density's Chebyshev coefficients, unrelated to the physical $a_m$ in (1). At modes $41,81,161,321,481$, the ratio in (8) tends toward one; at mode $481$ it is $1.00086199-0.00039140i$. The divergence itself follows analytically from (8)–(10), not from these probes.

## Exact finite-mode replacement

The meromorphic one-sided product is

$$
K_\delta(x)=\prod_{\nu,k\ge0}(1-Q_\nu p^kx)^{-C_\nu(k+1)},
$$
$$
(Q_\nu)=(v,p,p^2,v^2,tv,tp,tp^2),\qquad
(C_\nu)=(2,-2,2,-1,-2,2,-1).
\tag{16}
$$

It equals $\exp(\sum_m a_mx^m)$ on the Taylor disk and continues normally on compact sets away from its poles. For any finite $M$ put

$$
K_{>M}(x)=K_\delta(x)\exp\left(-\sum_{m=1}^Ma_mx^m\right).
$$

Then, exactly on the original gauge torus,

$$
\boxed{\quad
e^{\sum_{m>M}a_mP_mP_{-m}}
=K_{>M}(1)^N
\prod_{i<j}K_{>M}(z_i/z_j)K_{>M}(z_j/z_i).
\quad}
\tag{17}
$$

Apply finite-dimensional Gaussian linearization and arbitrary finite Cartesian shifts to $m\le M$, leaving (17) in the conditional function. This is an exact finite-$N$ identity with all physical source modes retained. Rooted or pair normalization can be restored by the existing exact scalar exponential factors; no normalization has been inferred from a continuum action.

The product in (17) continues meromorphically beyond the source Fourier annulus. Any deformation of the gauge contour must still respect the full physical pole prescription. Equation (17) is not a gauge-contour deformation theorem, and $K_{>M}$ need not tend to one on a complex cut as $M\to\infty$. Dropping it in that limit would discard the completion needed in (13).

## Retained-tail action and signed stationary equation

Let $\mathcal L(d)=\log K_0(e^d)$ be continued from its Taylor germ on a consistent zero-free domain, and $\mathcal D=\partial_d\mathcal L$. The exact meromorphic tail kernel after mode two is

$$
\mathcal V_{>2}(d)
=\frac12[\mathcal L(id)+\mathcal L(-id)]
-a_1\cos d-a_2\cos2d.
\tag{18}
$$

For a normalized symmetric complex measure define its retained-tail functional by

$$
\mathcal W_{>2}(\mu)
=\iint\mathcal V_{>2}(\theta-\eta)\,d\mu(\theta)d\mu(\eta).
\tag{19}
$$

Where the Fourier series converges absolutely this is $\sum_{m\ge3}a_mm_m^2$. Equation (19) gives the continued product functional when that series fails. It is not the ordinary sum of the divergent series.

At the represented two-mode measure, quadrature orders $64,128,256$ give (19) within $1.1\times10^{-15}$ of the value displayed at the start of this note. The product uses $k\le64$ and includes every physical Fourier mode. The existing geometric product-tail formula at the endpoint span $2h$ bounds the omitted symmetrized kernel by $4.53\times10^{-20}$; an integrated bound multiplies this by the square of the measure's total variation. For the finite Chebyshev representation, that variation is bounded explicitly by $\frac12\sum_j(2j+1)|a_j|$, evaluated as $1.17039941$, so the corresponding integrated product-tail bound is below $6.3\times10^{-20}$. The quadrature and density approximation errors are not interval-bounded.

The represented straight segment also admits the principal logarithmic continuation used in this calculation. For $d=bs$, $-2\le s\le2$, a factor's logarithm can meet its branch cut only when $Q_\nu p^ke^{ibs}$ is positive real and at least one. For $k=0,1$, enumerate the finitely many real-positive crossings by $s=(2\pi l-\arg(Q_\nu p^k))/u$; the largest crossing radius is $0.69768698<1$. For every $k\ge2$, the uniform modulus bound is $e^{-3\beta+2h}=0.24482714<1$. These strict margins justify the logarithmic sheet for the represented endpoint and its neighborhood. They do not prove a deformation of the original gauge cycle onto this critical measure.

Scale every mode $m\ge3$ together by $\tau$ and retain mode two at its full physical value. With the scalar force $K_\alpha$ from the two-mode note, the exact continuum force expression is

$$
\begin{aligned}
K_\tau(d)={}&K_\alpha(d)-4a_2\sin2d\\
&+\tau\{i[\mathcal D(id)-\mathcal D(-id)]
+2a_1\sin d+4a_2\sin2d\}.
\end{aligned}
\tag{20}
$$

The actual signed stationary system along this family is

$$
\operatorname{PV}\int K_\tau(\theta-\eta)\,d\mu(\eta)
=2c\sin\theta,\qquad
\int d\mu=1,\qquad c=a_1m_1.
\tag{21}
$$

At $\tau=0$ it is precisely the full two-mode saddle. At $\tau=1$ it is the full-source stationary equation, without Fourier truncation. For any smooth stationary branch on a consistent logarithmic sheet, the envelope identity is

$$
\frac{d\mathcal A_*}{d\tau}=\mathcal W_{>2}(\mu_\tau).
\tag{22}
$$

Thus the finite quantity in (19), not a bare mode cutoff, is the initial slope of a full-tail stationary continuation.

The new continuation follows (21) from the signed two-mode point. At each fixed endpoint it solves a linear density problem with the complete product force, then imposes $c=a_1m_1$ as the complex endpoint equation. The previous full-source calculation instead followed a physical-ray conditional branch and attempted full stationarity directly. Representative new checkpoints are:

| Tail coupling $\tau$ | Endpoint $b$ | Real stationary action | Basis size | Independent force residual |
| --- | --- | --- | --- | --- |
| $0$ | $0.71460807-0.51313215i$ | $1.2867321$ | $32$ | $5.9\times10^{-15}$ |
| $0.4$ | $0.69542242-0.55549721i$ | $1.2646903$ | $32$ | $3.9\times10^{-11}$ |
| $0.8$ | $0.66637177-0.63642388i$ | $1.2362216$ | $48$ | $2.0\times10^{-10}$ |
| $0.9$ | $0.65451334-0.67813972i$ | $1.2272740$ | $64$ | $3.5\times10^{-10}$ |
| $0.95$ | $0.64629131-0.71199256i$ | $1.2222899$ | $96$ | $9.0\times10^{-11}$ |

The force probes use different nodes and double the construction quadrature. The real actions use mass quadrature order $128$ and are quoted only as numerical diagnostics. The logarithmic-sheet diagnostic described after (19) is saved separately at every homotopy endpoint: among all accepted points its largest real-positive crossing radius is $0.88784062$, and the largest uniform $k\ge2$ modulus bound is $0.36440767$. Thus no accepted endpoint requires a logarithmic branch correction on its straight reference segment. At $\tau=0.975$, even size $96$ leaves a force residual $1.28\times10^{-8}$, above the saved acceptance threshold; that checkpoint is marked unresolved and has no accepted action in the data. No $\tau=1$ computation repeats the already unresolved full-coupling attempt.

## Remaining gap

The full source cannot be replaced by a convergent ordinary all-mode Gaussian saddle expansion around the two-mode cut. Equations (5)–(13) identify why, and (17)–(22) give an exact finite-mode alternative with a viable stationary continuation. The continued real action decreases toward the known triangular candidate's scale $3\beta/2=1.2167336028\ldots$, but the saved resolved point still has $\tau<1$. Neither the limiting geometry nor the full-coupling action is inferred from that trend.

The remaining requirement is a boundary-value treatment of the full-coupling vector-zero limit, or another physical full-source critical configuration, together with a uniform signed connection estimate for the original canonical integral. The exact auxiliary representation does not prove participation or noncancellation. Even a physical pressure theorem would still leave the coefficient-envelope transfer required by Atlas #81. No conclusion about the proposition is obtained from the stationary table alone.

Reproduce the new calculation with

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-full-source-gaussian-domain.py
```
