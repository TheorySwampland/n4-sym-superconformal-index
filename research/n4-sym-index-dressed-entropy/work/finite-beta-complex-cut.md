# Complex scalar cut and the straight-contour obstruction

Date: 2026-10-20. An exact scalar critical measure with positive mass on a curved complex arc exists at the physical endpoint $y=16$. A convergent operator inverse, an Arb endpoint certificate, and an analytic transport construct it with explicit scalar-pole clearance. Its tangent makes the arc a radial graph that can be embedded in the pole-free global contour of [finite-beta-scalar-contour-rigidity.md](finite-beta-scalar-contour-rigidity.md). The construction persists on the balanced positive-regulator approach for all sufficiently large ranks.

The Gaussian-angle straight contour, by contrast, cannot carry a positive complex-critical scalar measure at any field magnitude on the physical ray when its diameter is smaller than the first pole spacing. The exact obstruction and the first necessary cubic bend are derived below before the constructive argument. Existence of the curved critical measure does not prove finite-rank dominance, noncancellation, or a complex scalar pressure. The construction is at $y=16$ only and does not locate the saddle of the complete higher-mode Gaussian average. These derivations have not received independent review.

## Kernel and stationary condition

Write

$$
\alpha=\frac{2\pi}{5},\qquad \zeta=e^{i\alpha},\qquad
c=Ce^{i\phi},\qquad C>0,\quad 0<\phi<\pi,
\qquad s=e^{-i\phi/2}.
\tag{1}
$$

The physical angle is $\phi=0.195865354\ldots$. The sign argument below applies more generally to any $0<\alpha<\pi$.

At $q=\zeta$, remove the Coulomb factor from the scalar pair interaction by defining the even analytic function

$$
g(z)=
2\log\frac{\sin(z/2)}{z/2}
-\log\frac{\cos z-\cos\alpha}{1-\cos\alpha},
\qquad g(0)=0,
\qquad |z|<\alpha.
\tag{2}
$$

Indeed the exact pair factor is

$$
\frac{2-2\cos z}{1-2\zeta\cos z+\zeta^2}
=\frac{z^2}{(1-\zeta)^2}e^{g(z)}.
\tag{3}
$$

Consider the straight contour $\theta=sx$, with $x\in[-a,a]$ and $2a<\alpha$. Its Vandermonde phase is configuration independent. For a real positive probability measure $\rho$ in the $x$ coordinate, the nonconstant imaginary part of the continuum first variation is therefore

$$
\Psi_\rho(x)=\operatorname{Im}\!\left[
2c\cos(sx)+\int g(s(x-y))\,d\rho(y)
\right].
\tag{4}
$$

A necessary condition for a complex-critical measure on this contour is that $\Psi_\rho$ be constant on its support. Differentiation gives the imaginary force

$$
\Psi_\rho'(x)
=\operatorname{Im}[-2cs\sin(sx)]
+\int h(x-y)\,d\rho(y),
\qquad h(u)=\operatorname{Im}[s g'(su)].
\tag{5}
$$

The ordinary Coulomb principal value is real and hence absent from (5). The full stationary equation, where the principal value is defined, is

$$
-2cs\sin(sx)
+2\operatorname{PV}\int\frac{d\rho(y)}{x-y}
+s\int g'(s(x-y))\,d\rho(y)=0.
\tag{6}
$$

## Sign of the regular pair force

The sine product gives the absolutely convergent expansion, locally uniformly for $|z|<\alpha$,

$$
g'(z)=2z\left[
\sum_{n\in\mathbb Z}\frac1{(\alpha+2\pi n)^2-z^2}
-2\sum_{n\ge1}\frac1{(2\pi n)^2-z^2}
\right].
\tag{7}
$$

Introduce the locally finite signed measure on the positive real axis

$$
\mu=\sum_{n\in\mathbb Z}\delta_{|\alpha+2\pi n|}
-2\sum_{n\ge1}\delta_{2\pi n}.
\tag{8}
$$

Its cumulative mass $M(b)=\mu((0,b])$ is nonnegative and bounded. More explicitly, in each period it is zero on $[2\pi j,2\pi j+\alpha)$, one on $[2\pi j+\alpha,2\pi(j+1)-\alpha)$, and two on $[2\pi(j+1)-\alpha,2\pi(j+1))$, for $j\ge0$, with the corresponding endpoint jumps.

Since $s^2=e^{-i\phi}$, equation (7) implies, for $0<u<\alpha$,

$$
h(u)=-2u\sin\phi\int K_u(b)\,d\mu(b),
\qquad
K_u(b)=\frac{b^2}{b^4-2b^2u^2\cos\phi+u^4}.
\tag{9}
$$

The kernel has derivative

$$
K_u'(b)=
-\frac{2b(b^4-u^4)}
{(b^4-2b^2u^2\cos\phi+u^4)^2}<0
\qquad(b\ge\alpha>u).
\tag{10}
$$

Abel integration against the bounded cumulative mass is justified by the decay $K_u(b)=O(b^{-2})$. It gives

$$
\int K_u\,d\mu=-\int_\alpha^\infty M(b)K_u'(b)\,db>0.
\tag{11}
$$

There is no lower-end boundary contribution because $M$ is zero immediately below $\alpha$. Therefore

$$
\boxed{h(u)<0\quad(0<u<\alpha),\qquad h(-u)=-h(u).}
\tag{12}
$$

For the fifth root and $\cos\phi\ge1/2$, there is a convenient quantitative version. Here $M=1$ on $[\alpha,4\alpha]$. For $0\le u\le\alpha$,

$$
K_u(\alpha)\ge\alpha^{-2},\qquad
K_u(4\alpha)\le\frac{16}{225\alpha^2}.
$$

The first inequality follows from $u^2\le2\alpha^2\cos\phi$; the second follows by bounding the denominator below by $(16\alpha^2-u^2)^2$. Hence

$$
\boxed{
h(u)\le-\kappa_\phi u,
\qquad
\kappa_\phi=\frac{418\sin\phi}{225\alpha^2}>0,
\qquad 0\le u\le\alpha.}
\tag{13}
$$

At the physical angle, $\kappa_\phi=0.2289556\ldots$.

## Sign of the external force

Put $\vartheta=\phi/2$. For $0<x\le a<\alpha/2<\pi/2$, set $U=x\cos\vartheta$ and $V=x\sin\vartheta$. Direct trigonometry gives

$$
\operatorname{Im}\!\left[e^{i\vartheta}\sin(e^{-i\vartheta}x)\right]
=\cos\vartheta\cos U\cosh V
\left[\tan\vartheta\tan U-\tanh V\right]>0.
\tag{14}
$$

All factors before the bracket are positive, and $\tan\vartheta\tan U>\tan\vartheta\,U=V>\tanh V$. It follows that

$$
\boxed{\operatorname{Im}[-2cs\sin(sx)]<0\qquad(x>0).}
\tag{15}
$$

This external imaginary force is odd in $x$.

## Exact obstruction

Let $\rho$ be any positive probability measure of finite logarithmic energy supported in $[-a,a]$, where $2a<\alpha$. Suppose first that the right endpoint $b$ of its support is positive. Every difference $b-y$ belongs to $[0,2a]\subset[0,\alpha)$. Equations (12) and (15) give

$$
\Psi_\rho'(b)<0.
\tag{16}
$$

The analytic regular kernel makes $\Psi_\rho'$ continuous, including at the endpoint; there is no Coulomb principal value in (5). On the other hand, if $\Psi_\rho$ were constant on the support, its derivative at a nonisolated support endpoint would be zero by difference quotients along that support. Finite logarithmic energy excludes atoms, so the endpoint is nonisolated. This is a contradiction.

If the right endpoint is nonpositive, the left endpoint is strictly negative, and oddness gives the opposite strict sign there, yielding the same contradiction. Thus no symmetry hypothesis on $\rho$ is needed:

$$
\boxed{
\text{No positive finite-energy probability measure on }
e^{-i\phi/2}[-a,a],\ 2a<\alpha,
\text{ satisfies the complex stationary condition.}}
\tag{17}
$$

The conclusion holds for every $C>0$. It therefore applies across the complete physical field interval whenever this short straight contour is proposed. It does not exclude a genuinely complex density on that segment, a curved contour carrying positive mass, or another contour topology.

At positive regulator define the normalized even analytic pair correction

$$
g_\delta(z)=
\log\frac{2-2\cos z}{z^2}
+2\log(1-\zeta e^{-\delta})
-\log(1-2\zeta e^{-\delta}\cos z+\zeta^2e^{-2\delta}),
\qquad g_\delta(0)=0.
\tag{18}
$$

For each fixed $2a<\alpha$, analyticity on a slightly larger compact disk gives

$$
g_\delta'(z)-g'(z)=O_a(\delta |z|)
\qquad(|z|\le2a).
\tag{19}
$$

Combining (19) with (13) preserves the strict endpoint sign for all sufficiently small $\delta$, uniformly over the candidate positive measure. In particular, the obstruction persists on $\delta_N=\beta/N^2$ at the physical angle.

A nonconstant first variation prevents direct use of an argument that retains only a bounded quadratic phase fluctuation. No exponential cancellation rate, zero location, or pressure follows from this obstruction alone.

## First curved transport coefficient

The obstruction identifies why a curved transport is needed. Its first coefficient can be computed directly. Let $\sigma$ be the semicircle probability measure on $[-\sqrt2,\sqrt2]$,

$$
d\sigma(x)=\frac1\pi\sqrt{2-x^2}\,dx,
\qquad
\operatorname{PV}\int\frac{d\sigma(y)}{x-y}=x.
\tag{20}
$$

Write the candidate angle map as

$$
\theta(x)=c^{-1/2}f(x),\qquad
f(x)=x+c^{-1}v(x)+O(c^{-2}).
\tag{21}
$$

The first regular force coefficient is

$$
\frac12g'(z)=b_1z+O(z^3),\qquad
b_1=\frac1{4\sin^2(\alpha/2)}-\frac1{12}.
\tag{22}
$$

Substituting the pushforward of $\sigma$ into the continuum force equation and matching $c^{-1}$ gives

$$
(I+\mathcal L)v=\frac{x^3}{6}+b_1x,
\qquad
(\mathcal Lv)(x)=\operatorname{PV}\int
\frac{v(x)-v(y)}{(x-y)^2}\,d\sigma(y).
\tag{23}
$$

The polynomial identities $\mathcal Lx=x$ and $\mathcal Lx^3=3x^3-2x$ imply

$$
\boxed{
\theta(x)=c^{-1/2}
\left[x+\frac1c\left(\frac{x^3}{24}
+\frac{x}{8\sin^2(\alpha/2)}\right)\right]
+O(c^{-5/2}).}
\tag{24}
$$

For the fifth root, the linear coefficient in the first correction is $1/[8\sin^2(\pi/5)]=0.361803398\ldots$. Relative to the initial Gaussian ray, the imaginary cubic correction is $-x^3\sin\phi/(24C)$ in the scaled coordinate. A uniform change of angle cannot supply this cubic term.

Equation (24) matches the continuum stationary equation through order $c^{-1}$. The subsequent construction supplies an actual critical curve at one physical field value without treating this expansion as a convergent approximation there.

## Positive-mass transport lemma

The following analytic construction turns a normalized complex density on a segment into a curved contour carrying positive mass. Let $f$ be even and holomorphic on the unit disk, with

$$
\frac2\pi\int_{-1}^1\sqrt{1-x^2}\,f(x)\,dx=1,
\qquad
\sup_{|z|<1}|f(z)-1|\le\epsilon<\frac12.
\tag{25}
$$

Use the square-root branch positive on $(-1,1)$ and put

$$
G(z)=\frac{\displaystyle\int_{-1}^z
\sqrt{1-u^2}\,[f(u)-1]\,du}{\sqrt{1-z^2}}.
\tag{26}
$$

Normalization and evenness imply that the numerator vanishes at both endpoints and at zero; $G$ is odd. The primitive is well defined by analytic continuation in the disk. A useful uniform bound is

$$
\boxed{\left|\frac{G(z)}{1-z^2}\right|
\le\frac{\pi\epsilon}{4}\qquad(|z|<1).}
\tag{27}
$$

To prove it when $\operatorname{Re}z\ge0$, replace the integral in (26) by minus the integral from $z$ to $1$, using normalization. Parameterize that segment by $u=1-t(1-z)$ and set $\chi=(1-z)/(1+z)$. Then $|\chi|\le1$ and $|1+z|\ge1$. Dividing by $(1-z^2)^{3/2}$ gives the bound

$$
\frac{\epsilon}{|1+z|}
\int_0^1\sqrt t\sqrt{|1+(1-t)\chi|}\,dt
\le\epsilon\int_0^1\sqrt{t(2-t)}\,dt
=\frac{\pi\epsilon}{4}.
$$

The other half of the disk follows by oddness. Define $f_t=1+t(f-1)$ and solve the complex ordinary differential equation

$$
\frac{dT_t(x)}{dt}=-\frac{G(T_t(x))}{f_t(T_t(x))},
\qquad T_0(x)=x,\qquad -1<x<1.
\tag{28}
$$

There is no zero of $f_t$ in the disk. With $w_t=\operatorname{arctanh}T_t$, equation (27) gives

$$
\left|\frac{dw_t}{dt}\right|
\le K_\epsilon:=\frac{\pi\epsilon}{4(1-\epsilon)}
<\frac\pi4.
\tag{29}
$$

The unit disk maps to $|\operatorname{Im}w|<\pi/4$. Since $w_0$ is real, (29) keeps the trajectory strictly inside that strip for $0\le t\le1$, and bounds its real displacement as well. Thus the flow exists for the entire time interval, stays in the unit disk, is injective by uniqueness of the holomorphic flow, and extends continuously to the fixed endpoints $T_t(\pm1)=\pm1$.

Differentiating the primitive along the flow yields the exact mass identity

$$
\int_{-1}^{T_t(x)}\sqrt{1-z^2}\,f_t(z)\,dz
=\int_{-1}^x\sqrt{1-u^2}\,du.
\tag{30}
$$

Consequently the curve $T_1([-1,1])$ carries the positive semicircle mass, even though $f$ is complex. The derivative at $t=1$ satisfies

$$
T_1'(x)=\frac{\sqrt{1-x^2}}
{\sqrt{1-T_1(x)^2}\,f(T_1(x))}.
\tag{31}
$$

Because $1-T_1^2=\operatorname{sech}^2w_1$ and $|\arg\cosh w_1|\le|\operatorname{Im}w_1|$, equations (29)--(31) give

$$
|\arg T_1'(x)|\le K_\epsilon+\arcsin\epsilon.
\tag{32}
$$

For an endpoint parameter $a_\star\in\mathbb C$, the angle curve $\theta(x)=a_\star T_1(x)$ is therefore a radial graph in the holonomy variable $u=e^{i\theta}$ whenever

$$
|\arg a_\star|+K_\epsilon+\arcsin\epsilon<\frac\pi2.
\tag{33}
$$

Indeed, $\operatorname{Re}\theta'(x)>0$ under this condition. If also $2|a_\star|<\alpha$, every pair difference stays strictly inside the scalar-pole disk. These are quantitative geometric conclusions; they do not by themselves establish that the underlying density $f$ solves the stationary equation.

## Convergent density inverse

The exact root force kernel is

$$
k(z)=\frac12\cot\frac z2+
\frac{\sin z}{2(\cos z-\cos\alpha)},
\qquad
r(z)=k(z)-\frac1z=\frac12g'(z).
\tag{34}
$$

For a complex endpoint parameter $a_\star$, put $\theta=a_\star x$ and seek a density $w(x)f(x)\,dx$ on the initial straight segment, where $w(x)=2\sqrt{1-x^2}/\pi$. At this stage the density is complex. The stationary equation becomes

$$
\operatorname{PV}\int_{-1}^1
\frac{w(v)f(v)}{x-v}\,dv
=ca_\star\sin(a_\star x)
-a_\star\int_{-1}^1
r(a_\star(x-v))w(v)f(v)\,dv.
\tag{35}
$$

For odd analytic functions $F$, define the finite Hilbert-transform inverse

$$
(\mathcal HF)(x)=\frac1{2\pi}
\int_{-1}^1\frac{F(x)-F(y)}{x-y}
\frac{dy}{\sqrt{1-y^2}}.
\tag{36}
$$

Its normalization follows directly from
$\mathcal H[T_{2j+1}]=U_{2j}/2$ and
$\operatorname{PV}\int w(v)U_{2j}(v)/(x-v)\,dv=2T_{2j+1}(x)$.
Thus (35) is equivalent to

$$
(I+\mathcal K_{a_\star})f=cG_{a_\star},
\qquad
G_a=\mathcal H[a\sin(ax)],
\qquad
\mathcal K_af=\mathcal H\!\left[
a\int_{-1}^1r(a(x-v))w(v)f(v)\,dv\right].
\tag{37}
$$

This inverse includes the square-root edge behavior. The remaining scalar equation is the mass normalization $\int wf=1$.

Write $r(z)=\sum_{m\ge1}b_mz^{2m-1}$. At the fifth root its coefficients are

$$
b_m=\frac{
\zeta(2m,1/5)+\zeta(2m,4/5)-2\zeta(2m)
}{(2\pi)^{2m}}>0.
\tag{38}
$$

Here the zeta functions in (38) are the Hurwitz and Riemann zeta functions. Positivity also has the elementary form

$$
b_m\alpha^{2m}
=1+\sum_{j\ge1}
\left[(5j-1)^{-2m}+(5j+1)^{-2m}-2(5j)^{-2m}\right]>1,
\tag{39}
$$

by convexity. Removing the negative summands and comparing higher powers with the second power gives

$$
b_m\le\mathcal B\alpha^{-2m},\qquad
\mathcal B=\frac{\pi^2}{25\sin^2(\pi/5)}<1.143.
\tag{40}
$$

The polynomial produced by each kernel term has nonnegative monomial coefficient majorants. The exact value of its majorant at $x=1$ is

$$
\mathcal H\!\left[
\int_{-1}^1(x-v)^{2m-1}w(v)\,dv\right](1)
=\frac{\binom{2m}{m}^2}{2\,4^m}.
\tag{41}
$$

This finite identity follows by expanding the binomial and using the semicircle moments; the same rational coefficients are implemented in the certificate. Therefore the operator estimate controls the complex unit disk as well as the real interval:

$$
\|\mathcal K_af\|_{|x|\le1}
\le\kappa(A)\|f\|_{[-1,1]},
\qquad |a|\le A<\frac\alpha2,
$$
$$
\kappa(A)
\le\sum_{m\ge1}
b_mA^{2m}\frac{\binom{2m}{m}^2}{2\,4^m}
\le-\frac{\mathcal B}{2\pi}
\log\left(1-\frac{4A^2}{\alpha^2}\right).
\tag{42}
$$

The last inequality uses $\binom{2m}{m}\le4^m/\sqrt{\pi m}$. Also, the divided-difference formula (36) gives

$$
\|G_a\|_{|x|\le1}\le g_A:=\frac{A^2\cosh A}{2}.
\tag{43}
$$

In particular, $\kappa(0.6)<0.442<1$. Equation (37) consequently has a unique even analytic solution throughout $|a|\le0.6$, depending holomorphically on $a$ and $c$. It extends holomorphically to a neighborhood of the closed unit disk in $x$ because the regular kernel remains analytic for $|a|(|x|+1)<\alpha$. For $|c|\le8$,

$$
\|f\|_{|x|\le1}\le\frac{8g_A}{1-\kappa(A)}.
\tag{44}
$$

Define the holomorphic endpoint equation

$$
F(a;c):=\int_{-1}^1w(x)f_{a,c}(x)\,dx-1=0.
\tag{45}
$$

The integral is exactly the $U_0$ coefficient of $f$ in the Chebyshev-$U$ basis.

## Physical endpoint certificate

Use the exact physical coupling

$$
p=e^{-\pi/\sqrt{15}-i\pi/5},\qquad
g_1=(1-\zeta)\left[1-
\left(\frac{1-p\zeta^2}{1-p}\right)^2\right],
\qquad c_\star=4\sqrt{g_1},
\tag{46}
$$

with the square root having positive real part. This is the upper endpoint $y=16$ of the original physical field interval $[1/4,16]$. The full-source estimate in [finite-beta-conditional-concentration.md](finite-beta-conditional-concentration.md) excludes $y\ge6.6$ from contributing at the proposed pressure, so the present construction proves a local method result outside that remaining band. Numerically,

$$
c_\star=7.5541107290217773\ldots
+1.4988041029183135\ldots i.
\tag{47}
$$

The reproducible certificate is [finite-beta-complex-cut-certificate.py](finite-beta-complex-cut-certificate.py), executed by

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-complex-cut-certificate.py
```

Its inline dependency metadata installs `python-flint`; all asserted numerical inequalities use 80-digit Arb balls. It truncates the regular kernel after $m=40$ and the forcing after $U_{78}$. The forcing coefficients are exactly

$$
G_a(x)=\sum_{j\ge0}a(-1)^jJ_{2j+1}(a)U_{2j}(x).
\tag{48}
$$

The finite kernel matrix is obtained by expanding (36)--(37) with exact rational arithmetic. The infinite tail is bounded explicitly. With $q_A=4A^2/\alpha^2$ and $t_A=A(1+\sqrt2)/2$, the discarded operator and forcing satisfy

$$
\tau_K(A)\le
\frac{\mathcal Bq_A^{41}}{2\pi\,41(1-q_A)},
\qquad
\tau_G(A)\le
\frac{Ae^{A^2/4}t_A^{81}}
{81!\,[1-t_A/82]}.
\tag{49}
$$

For the forcing tail, use $|J_n(a)|\le(A/2)^ne^{A^2/4}/n!$ and $|U_{n-1}(z)|\le(1+\sqrt2)^n$ on $|z|\le1$. The resolvent identity gives the uniform density truncation error

$$
E(A)\le
\frac{8\tau_G(A)
+\tau_K(A)\,8[g_A+\tau_G(A)]/[1-\kappa(A)]}
{1-\kappa(A)}.
\tag{50}
$$

The endpoint disk is centered at the exact decimal

$$
a_0=0.5475612181896424-0.0700987012403368i,
\qquad r_0=10^{-4}.
\tag{51}
$$

The certificate evaluates the finite inverse and its derivative at $a_0$. It uses $E(0.553)$ for the residual and $E(0.56)/0.0079$ for the derivative error. The larger Cauchy disk of radius $0.0479$ centered at $a_0$ lies within $|a|<0.6$, where (44) bounds the full function. If $B_F=1+8g_{0.6}/[1-\kappa(0.6)]$, the full Taylor remainder on the endpoint circle is at most

$$
B_F\frac{(r_0/0.0479)^2}{1-r_0/0.0479}.
\tag{52}
$$

The following strict comparisons passed:

| Quantity | Certified bound |
| --- | ---: |
| Full endpoint residual $|F(a_0;c_\star)|$ | $<1.497\times10^{-6}$ |
| Full Taylor remainder on $|a-a_0|=10^{-4}$ | $<1.773\times10^{-5}$ |
| Linear term $|F'(a_0;c_\star)|10^{-4}$ | $>2.838\times10^{-4}$ |
| Normalized density deviation on the complex unit disk | $<0.144955$ |
| Moser speed bound with $\epsilon=0.15$ | $<0.138600$ |
| Pair-pole clearance $\alpha-2(|a_0|+10^{-4})$ | $>0.152377$ |
| Tangent-angle bound | $<0.416698$ |

Rouché's theorem, comparing the full function with its linear term centered at $a_0$, proves that (45) has exactly one root $a_\star$ in this disk, counting multiplicity. In particular that root is simple.

For the density bound, the finite $U$ polynomial is first converted to monomials and its coefficient absolute values are summed. The parameter variation from $a_0$ to the root costs at most

$$
\frac{8g_{0.6}}{1-\kappa(0.6)}
\frac{r_0}{0.0479-r_0},
\tag{53}
$$

and the truncation costs $E(0.553)$. This bounds the full normalized solution by $\|f-1\|_{|x|\le1}<0.15$, as required in (25). The analytic transport lemma therefore gives a positive-mass curve

$$
\boxed{\Gamma_\star
=\{a_\star T_1(x):-1\le x\le1\},
\qquad
\theta_*\left[\frac2\pi\sqrt{1-x^2}\,dx\right]
\text{ is its probability measure}.}
\tag{54}
$$

Here $\theta_*$ denotes pushforward under $\theta(x)=a_\star T_1(x)$.

The force equation continues to this curved support. All regular-kernel moments are unchanged under the endpoint-fixed deformation because $|a_\star(z-v)|<2|a_\star|<\alpha$. If $\mathcal F(z)$ denotes the analytic right side of (35), the straight-cut Cauchy transform has the representation

$$
\mathcal W(z)=\mathcal F(z)-2\sqrt{z^2-1}\,f(z).
\tag{55}
$$

Continue the square root with its cut along $T_1([-1,1])$. Its jump is the transported density, and its average remains $\mathcal F$. The Cauchy jump relation consequently gives the same principal-value stationary equation on the curved arc. Thus (54) is an exact continuum critical measure, rather than only a normalized trial density.

The certified tangent bound proves $\operatorname{Re}\theta'(x)>0$. Moreover,

$$
\sup_x|\operatorname{Re}\theta(x)|
=\operatorname{Re}a_\star
<0.547662<\frac\alpha2.
\tag{56}
$$

It is therefore a radial graph fitting strictly inside one fifth-sector. The periodic radial embedding and global homotopy in [finite-beta-scalar-contour-rigidity.md](finite-beta-scalar-contour-rigidity.md) can include this entire critical arc without crossing scalar poles.

## Balanced continuation and scope

The contraction, endpoint simplicity, density deviation, tangent bound, and pole clearance all have strict margins. Replacing the root by $q=\zeta e^{-\delta}$ changes the regular analytic force by $O(\delta)$ on a slightly larger compact disk. The operator inverse remains invertible, and the holomorphic implicit-function theorem continues the endpoint root and its normalized density. The mass transport and geometric bounds then persist by their strict inequalities.

Consequently, for every sufficiently large $N$, the same construction produces a nearby critical arc for $q_N=\zeta e^{-\beta/N^2}$, including the simultaneous physical field variation $c_N=4\sqrt{g_1(\delta_N)}$. No explicit rank threshold is asserted. This continuation concerns the continuum critical problem at those parameters; it does not assume that finite-rank eigenvalues already concentrate on the arc.

The construction leaves two substantive analytic steps. One must show that the positive real part of the deformed action is dominated by this critical measure and control the remaining contour, and then prove that the signed finite-rank fluctuations do not cancel its leading contribution. The exact global homotopy establishes inclusion in an admissible cycle but does not establish either estimate. The higher-mode Gaussian average remains an additional operation. No scalar or physical pressure lower bound is claimed here.
