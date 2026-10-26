# Fixed-height transfer of the actual positive moment bound

Date: 2026-10-27. Batch 53, baseline `83186bc`. The exploration entry and the complete batch-52 outer-band note were reread. A point certificate can be transported along a constant image-circle height by changing only one rational centering function. The physical scalar, complete operator, analytic source, and trial vector remain fixed in the reference coordinate. This avoids differentiating their separately large transported coefficients.

The first completed application is an actual center interval on an admissible modified profile:

$$
\boxed{
\operatorname{TV}\!\left(\frac{89953}{100000}\le r\le\frac{90047}{100000}\right)
\le C N^6e^{-N^2/10},\qquad N\ge3.
}
\tag{1}
$$

Its width is 4700 times that of the batch-52 interval. A new 256-bit scalar certificate uses the saved 37 point upper bounds and finite trial data; it does not rerun the old circle certificate or optimizer. The sharper rational transfer formula below is also suitable for direct interval bounds over much wider connected intervals. All bounds concern the complete physical insertion and the original centered coarea measure. A complete radial cover and the endpoint pressure are not established here.

## Actual fixed-reference inequality

Use the physical source, real Dirichlet unitary, and exact transport from [batch 50](one-nome-hyperbolic-covariance-transport-50.md). Write

$$
M_a(v)=\frac{v+a}{1+av},\qquad
c=M_a(d),\qquad a=\tanh s,
\qquad \beta_k(a)=\frac{a^k}{\sqrt{k}}.
\tag{2}
$$

The reference center $d$ is purely imaginary. For original centered shape moments $y_1=0$, the actual transported probability measure has moment vector

$$
z=\beta(a)+U_a^*y,\qquad
v_a^*z=a,
\qquad (v_a)_k=\sqrt{k}(1-a^2)a^{k-1}.
\tag{3}
$$

The last equality is exactly the original trace constraint. Equivalently, $\int M_{-a}(v)\,d\nu(v)=0$ for the transported positive probability measure $\nu$.

Keep the rational vector $u$ of [the full rank-one certificate](one-nome-chiral-rank-one-certificate-51.md). At every reference height in $[97/200,49/100]$, that certificate gives the complete operator inequality

$$
Q_d=H(d)-6uu^*,\qquad A_d=I-Q_d\ge\frac1{10}I.
\tag{4}
$$

For an analytic vector $\ell$, put

$$
h_\ell(v)=\sum_{k\ge1}\frac{\bar\ell_kv^k}{\sqrt{k}},
\qquad t_\zeta=\tau(d)+\sqrt6\,\zeta u.
$$

The [actual single-moment reduction](one-nome-single-moment-positive-shape-reduction-51.md), equations (23)–(24), bounds the positive fixed-auxiliary integral by $C N^4$ times the exponential of $N^2$ times

$$
\begin{aligned}
\operatorname{Re}S(d)-|\zeta|^2+t^*A_d^{-1}t
&+\max_{|v|=1}2\operatorname{Re}
\{h_{t_\zeta-t}(v)-\bar\gamma M_{-a}(v)\}\\
&-\frac{|a-v_a^*A_d^{-1}t|^2}{v_a^*A_d^{-1}v_a},
\end{aligned}
\tag{5}
$$

for every analytic trial source $t$ and every $\gamma\in\mathbb C$. The constant is uniform over compact center intervals and finitely many analytic trial sources. This is an upper bound for the actual centered Haar integral: positivity supplies the circle support inequality before the stable centered comparison is applied. The determinant in that comparison belongs to the actual trace-class operator $Q_d$ after transport and compression.

Fix a reference vector $w$, take $t=A_dw$, and drop the nonpositive last term in (5). The resulting valid rate is

$$
\boxed{
\mathcal R_{w,\gamma,\zeta}(a)
=\operatorname{Re}S(d)-|\zeta|^2+w^*A_dw
+\max_{|v|=1}2\operatorname{Re}
\{h_{t_\zeta-A_dw}(v)-\bar\gamma M_{-a}(v)\}.
}
\tag{6}
$$

Only $M_{-a}$ varies. If $v_{a_0}^*w=a_0$, the term dropped from (5) vanishes at the base point $a_0$. Thus this transfer loses no rate there.

One can retain the explicitly nonpositive penalty in (5) for a sharper bound. No inverse enclosure is needed for (6). Analyticity of $w$ and $A_dw$, rather than finite support in the moving coordinate, is the relevant admissibility requirement.

## Transfer of a saved centered vector

Let $c_0=M_{a_0}(d)$ be a certified base center and let $y_j$ be any saved finite trial vector with $(y_j)_1=0$. Define once and for all

$$
w_j=\beta(a_0)+U_{a_0}^*y_j.
\tag{7}
$$

Then $v_{a_0}^*w_j=a_0$. Although $w_j$ need not have finite monomial support, it is analytic beyond the unit circle. Explicitly,

$$
h_{w_j}(v)=-\log(1-a_0v)
+h_{y_j}(M_{-a_0}(v))-h_{y_j}(-a_0).
\tag{8}
$$

The full operator preserves the required local analytic coefficient bounds. Hence (6) applies on every compact $a$ interval in $(-1,1)$ with a common finite prefactor. There is no claim of a prefactor uniform up to $a=1$.

At the base point, substitute $v=M_{a_0}(w)$ in (6). Put $A_{c_0}=U_{a_0}A_dU_{a_0}^*$ and

$$
b_{c_0,\zeta}=U_{a_0}(t_\zeta-A_d\beta(a_0)),
\qquad
\sigma_{c_0,\zeta}=\operatorname{Re}S(d)-|\zeta|^2
+2\operatorname{Re}(t_\zeta^*\beta)-\beta^*A_d\beta.
\tag{9}
$$

The coefficient transport identities give

$$
\begin{aligned}
&\operatorname{Re}S(d)-|\zeta|^2+w_j^*A_dw_j
+2\operatorname{Re}h_{t_\zeta-A_dw_j}(a_0)
=\sigma_{c_0,\zeta}+y_j^*A_{c_0}y_j,\\
&h_{t_\zeta-A_dw_j}(M_{a_0}(w))
-h_{t_\zeta-A_dw_j}(a_0)
=h_{b_{c_0,\zeta}-A_{c_0}y_j}(w).
\end{aligned}
\tag{10}
$$

Thus the base rate in (6) is exactly the saved complete centered support rate, after its first-harmonic normalization is restored. Neither a new operator truncation nor a numerical inverse appears.

Let $F_j(w)$ denote that complete base circle rate, including its scalar and quadratic terms and the chosen centering term $-2\operatorname{Re}(\bar\gamma_jw)$. For $a=\tanh s$, put

$$
b=\tanh(s_0-s),\qquad a_0=\tanh s_0.
$$

The group law gives $M_{-a}\circ M_{a_0}=M_b$. Consequently the transported valid rate is bounded by the maximum of

$$
\boxed{
F_j(w)+2\operatorname{Re}\{\bar\gamma_j[w-M_b(w)]\},
\qquad |w|=1.
}
\tag{11}
$$

All physical functions in $F_j$ remain at the original certified point. Formula (11) preserves the cancellation between their transported scalar, linear, and quadratic parts exactly. It leaves a rational function of one real parameter and the circle variable for a whole-interval certificate.

For a quick scalar transfer, the exact elementary identity

$$
\sup_{|w|=1}|M_b(w)-w|=2|b|
\tag{12}
$$

implies

$$
\boxed{
\mathcal R_j(a)\le U_j+4|\gamma_j|\tanh|s-s_0|,
}
\tag{13}
$$

whenever $F_j(w)\le U_j$ on the full circle. To prove (12), write $w=e^{i\theta}$. The squared ratio after removing $4b^2$ is

$$
\frac{1-\cos^2\theta}{1+2b\cos\theta+b^2}\le1,
$$

because the difference between denominator and numerator is $(\cos\theta+b)^2$. Equality occurs at $\cos\theta=-b$. In particular, (13) has no factor growing like a negative power of $1-|c_0|$.

## First-harmonic normalization

The [batch-52 circle certificate](one-nome-positive-moment-band-certificate-52.py) subtracted fixed first harmonics from its analytic basis before choosing the saved slope $\lambda_j$. These fixed binary floating-point numbers are exact normalization choices, not assertions that they equal the physical first coefficients. They must be restored to identify the multiplier in (11).

Write these choices as $T$, $H_\ell$, and $U$, corresponding respectively to the first harmonics removed from $h_{\tau(c_0)}$, the complete operator column $\Phi_\ell$, and $h_{u_{c_0}}$. With

$$
u_{c_0}=U_{a_0}u,\qquad B=u^*\beta(a_0),
\qquad
\kappa_j=\sqrt6\,\bar\zeta_j-6B-6\overline{u_{c_0}^*y_j},
$$

the removed first-harmonic coefficient of the full residual is

$$
C_j=T+\sum_{\ell=2}^{24}\overline{(y_j)_\ell}H_\ell+\kappa_jU.
$$

Therefore the exact effective slope is

$$
\boxed{\gamma_j=\lambda_j+\overline{C_j}.}
\tag{14}
$$

Indeed the normalized expression is $h_{\rm full}(w)-C_jw-\bar\lambda_jw=h_{\rm full}(w)-\bar\gamma_jw$. Reusing $\lambda_j$ alone in (11) would change the transported constraint correction.

The new scalar certificate evaluates the finite entries of $u_{c_0}$ directly using

$$
(u_{c_0})_k=\sum_{m=1}^{15}u_m\sqrt{\frac{k}{m}}\,C_{mk}(a_0),
$$
$$
C_{mk}(a)=\sum_{j=0}^{\min(m,k)}
\binom mj\binom{m+k-j-1}{k-j}(-1)^{k-j}a^{m+k-2j}.
\tag{15}
$$

Only $k\le24$ is needed to evaluate $u_{c_0}^*y_j$. Equation (15) is exact, so this step introduces no unestimated operator or moment tail.

## One admissible global profile

The base point remains exactly the batch-52 center $c_0=c_{47}(9/10)$. Define

$$
Y_{\rm ref}=\frac{2\operatorname{Im}c_0}{1-|c_0|^2},\qquad
d_0=it_0,\qquad
t_0=\tan\!\left(\operatorname{Im}\operatorname{arctanh}c_0\right).
\tag{16}
$$

The outward values in the new certificate are

$$
\begin{aligned}
Y_{\rm ref}&=0.48897846576946202870\ldots,\\
t_0&=0.23139804356876373898\ldots,\\
s_0&=1.41829075908979040010\ldots.
\end{aligned}
\tag{17}
$$

In particular, $97/200<Y_{\rm ref}<49/100$, so the full reference gap (4) holds without a new spectral computation.

Let $\psi_{47}$ be the [established global phase](one-nome-origin-all-shape-bound-47.md), constant near the origin and equal to the batch-45 phase beyond $0.37$. Let $\mathfrak s$ be the smooth step used there, extended by zero and one outside $[0,1]$, with $|\mathfrak s'|\le8$. For $r\ge3/4$ set

$$
\psi_{\rm flat}(r)=\arcsin\!\left(\frac{Y_{\rm ref}(1-r^2)}{2r}\right),
\qquad
\chi(r)=\mathfrak s\!\left(\frac{r-3/4}{1/20}\right),
$$

and define the new single global profile by

$$
\boxed{
\psi_{53}(r)=
\begin{cases}
\psi_{47}(r),&0\le r\le3/4,\\
(1-\chi(r))\psi_{47}(r)+\chi(r)\psi_{\rm flat}(r),&3/4<r<4/5,\\
\psi_{\rm flat}(r),&4/5\le r<1.
\end{cases}}
\tag{18}
$$

The step is flat at its endpoints, so the profile is smooth. Both interpolated phases are between zero and the original local phase bound, and both have image-circle height below $49/100$. Since sine is increasing over this range, the interpolation has the same height bound. The zero-free nested physical transport theorem therefore applies to the complete homotopy to (18). All pieces with $r\le3/4$ are unchanged, including the actual origin result and the previously established band near $r=0.7$. The base point $r=9/10$ is unchanged as well. A previously certified point at another outer radius is not automatically a certificate on the new profile.

For $r\ge4/5$, the reference height is constant, $c(r)=M_{a(r)}(d_0)$, and

$$
a(r)=\sqrt{\frac{r^2-t_0^2}{1-r^2t_0^2}},\qquad
s(r)=\operatorname{arctanh}a(r),\qquad
r(s)=\sqrt{\frac{\tanh^2s+t_0^2}{1+t_0^2\tanh^2s}}.
\tag{19}
$$

These identities translate hyperbolic intervals directly to radial intervals.

The [actual boundary suppression](one-nome-center-boundary-suppression-46.md) also remains valid on this new cycle. Its physical product bound requires only the same phase and height caps. On the outer plateau,

$$
|r\psi_{\rm flat}'(r)|
=\frac{Y_{\rm ref}(r+r^{-1})}{2\cos\psi_{\rm flat}(r)}
\le\frac{(49/100)(41/20)}{2\sqrt{1-((49/100)(9/20)/2)^2}}
<\frac{51}{100}.
\tag{20}
$$

Thus the outer center-Jacobian factor is less than $1.13$, and the safe bound $J_\sharp=2$ can be used in the boundary theorem. The smooth joining interval is below $4/5$ and does not enter that outer-annulus estimate. In particular the same explicit cluster argument supplies, for every $\eta>0$, a fixed $\delta_\eta>0$ with boundary total variation at most $e^{-\eta N^2}$. Its constant is recomputed using $J_\sharp=2$ and, if desired, the fixed physical normalization. The width is not identified with any older profile's chosen width.

## A common auxiliary region on the entire plateau

The [exact centering localization](one-nome-auxiliary-convex-cover-52.md) places the conditional auxiliary mean in the disk with real center

$$
\mu_a=\sqrt6u_1\frac{a}{1+a^2}
$$

and radius $\mu_a+K$, where

$$
K=\sqrt6\sum_{k=2}^{15}\frac{|u_k|}{\sqrt{k}}.
$$

This is valid for every $0\le a<1$, not just near $a_0$. Write $U_1=\sqrt6u_1>121/50$ and $M=\sum_{k=1}^{15}|u_k|/\sqrt{k}$. Since $0\le\mu_a<U_1/2$,

$$
\sup_{0\le a<1}\left(\left|\mu_a-\frac{121}{100}\right|+\mu_a+K\right)
\le \sqrt6M-\frac{121}{100}.
\tag{21}
$$

For $\mu_a\le121/100$ the quantity on the left is $121/100+K$; above that point it increases to $U_1-121/100+K$. The latter is the larger endpoint because $U_1>121/50$.

Consequently the fixed disk

$$
D=\left\{\zeta:\left|\zeta-\frac{121}{100}\right|\le\frac{167}{100}\right\}
$$

contains every possible conditional mean disk with clearance at least

$$
\boxed{
\frac{72}{25}-\sqrt6M
>0.24397506307907014>\frac6{25}.
}
\tag{22}
$$

The scalar inequality is checked outward in the new certificate. Combine this disk with the previously certified disk $|\zeta|\le3$, and retain

$$
\Omega=D\cap\{|\zeta|\le3\}.
$$

For every actual centered shape and every plateau parameter, the omitted conditional Gaussian fraction is at most

$$
\epsilon_N=e^{-36N^2/625}+e^{-N^2/8}.
\tag{23}
$$

This gives the exact positive comparison $(1-\epsilon_N)\mathcal J_N(c)\le\mathcal J_N^{\Omega}(c)$. Its denominator is positive for $N\ge3$ and bounded away from zero over those ranks. The same 25 half-unit cells and 37 upper-half-plane vertices used in batch 52 cover $\Omega$ for the whole plateau. Exact reflection supplies the lower half-plane. Thus widening a radial interval does not require enlarging or moving this auxiliary grid.

## Completed scalar certificate

The [new script](one_nome_fixed_height_transfer_certificate_53.py) and [outward data](one_nome_fixed_height_transfer_certificate_53.json) read the saved [finite grid](one-nome-positive-moment-grid-52.json), [slopes](one-nome-positive-moment-circle-grid-52.json), and [complete point upper bounds](one-nome-positive-moment-band-certificate-52.json). The saved numbers in trial vectors and normalization choices are interpreted as their exact binary values; each saved vertex upper bound is already an outward upper bound. At 256-bit precision the new computation evaluates only (14)–(15), the scalar transfer (13), the endpoint map (19), and localization (22)–(23).

For the hyperbolic interval

$$
|s-s_0|\le\frac1{400},
\tag{24}
$$

every one of the 37 vertices satisfies

$$
\boxed{
U_j+4|\gamma_j|\tanh(1/400)+\frac18<-\frac1{10}.
}
\tag{25}
$$

The term $1/8$ is the exact Hölder interpolation cost for a half-unit square in the auxiliary plane. The largest left side is less than $-0.1107002178434$; its vertex is $\zeta=1/2+i$. The certificate does not replace the 37 different $U_j$ and $|\gamma_j|$ by separate global maxima.

The outward radial endpoints of (24) are

$$
r_-=0.89952456902582180232\ldots,\qquad
r_+=0.90047330552913746897\ldots.
\tag{26}
$$

It explicitly verifies that the clean rational interval in (1) lies inside these endpoints. Equations (5), (11), (25), the actual Hölder cell inequality, and (23) then prove uniformly on that interval

$$
\boxed{
\mathcal J_N(c(r))
\le\frac{C N^6e^{-N^2/10}}
{1-e^{-36N^2/625}-e^{-N^2/8}},\qquad N\ge3.
}
\tag{27}
$$

The bounded physical normalization, center Jacobian, factor $|1-c^2|^{-2}$, interval length, and denominator are absorbed in the constant of (1). All complete-source errors remain exactly the errors included in the saved point functions. The transfer introduces no additional physical cutoff.

Reproduce this new scalar calculation with

```sh
uv run research/n4-sym-index-dressed-entropy/work/one_nome_fixed_height_transfer_certificate_53.py
```

The script completed successfully. No old circle certificate was rerun. A direct outward enclosure of (11), retaining its angular dependence and rational parameter $b$, can give substantially wider intervals than the modulus estimate (13). That wider calculation is separate from the completed scalar claim (1). This note changes the actual global profile explicitly, preserves its established origin and boundary controls, and proves one new actual interval; the joining range and other radial gaps remain part of the unfinished center problem.
