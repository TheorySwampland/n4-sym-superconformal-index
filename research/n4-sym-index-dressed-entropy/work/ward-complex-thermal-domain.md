# Complete hook bound on a complex thermal disk

Date: 2026-10-20. The complete hook integral has a uniform rank bound on a complex polydisk that permits independent thermal, tangential, and hook phases. Its sufficient domain is

$$
H(1+Z)<\cos(\arcsin Q+\arcsin U).
\tag{1}
$$

After a strict radius reduction, this supplies the joint coefficient norm in all four variables, including the thermal degree. On equal tangential radii it becomes $H+HZ+2Q^2<1$. Thus as $H\uparrow1$ the tangential radii may have order $\sqrt{1-H}$ and the hook radius order $1-H$. This substantially enlarges the small domain of [ward-native-joint-summation.md](ward-native-joint-summation.md), but does not keep nonzero tangential radii fixed in that limit.

The method estimates the whole letter before taking the gauge modulus. It also gives exponential convergence to the exact stable source $\mathcal W_\infty=\prod_m[(1-q^m)(1-u^m)]^{-1}$ on every smaller polydisk. For the complete centered polydisk, (1) is the sharp strict condition for first-mode damping: beyond it, an allowed parameter point has positive modulus pressure. This is an obstruction to extending this modulus argument, not to a signed character estimate or the desired entropy statement. The derivation below awaits independent review.

## Exact activity

Use the full hook representation from [ward-complex-bidisk-hook.md](ward-complex-bidisk-hook.md):

$$
A_m=h^m(1-(-z)^m),\qquad M_m=(1-q^m)(1-u^m),
\qquad a_m=1-\frac{M_m}{1-A_m},
\tag{2}
$$
$$
I_N(h,q,u,z)=\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{a_m}{m}|P_m|^2\right]dH_N,
\qquad I_0=1.
\tag{3}
$$

The scalar-normalized source is

$$
\mathcal W_N=Z_A I_N,\qquad
Z_A=\prod_{m\ge1}(1-A_m)^{-1}.
\tag{4}
$$

Fix $0\le H,Q,U<1$ and $Z\ge0$, with $R=H(1+Z)<1$. The hook radius need not be less than one. On the corresponding closed polydisk,

$$
|A_m|\le R_m:=H^m+(HZ)^m\le R^m<1.
\tag{5}
$$

The complete source series therefore converges normally at every finite rank. In particular this treats $h$ as a complex variable throughout, unlike a bound obtained only on the real thermal interval.

## Damping of every mode

Assume $\theta=\arcsin Q+\arcsin U<\pi/2$, and put

$$
c_m=\cos(\arcsin Q^m+\arcsin U^m),\qquad c=c_1>0.
\tag{6}
$$

Disk geometry gives $|\arg M_m|\le\arcsin Q^m+\arcsin U^m$ and hence

$$
\operatorname{Re}M_m\ge c_m|M_m|,
\qquad |M_m|\ge(1-Q^m)(1-U^m).
\tag{7}
$$

For any $0\le r<1$, inversion maps the disk $|v|\le r$ to the disk of center $(1-r^2)^{-1}$ and radius $r/(1-r^2)$. Consequently

$$
\min_{|v|\le r}\operatorname{Re}\frac{M}{1-v}
=\frac{\operatorname{Re}M-r|M|}{1-r^2}.
\tag{8}
$$

If $R<c$, then $R_m\le R^m\le R<c\le c_m$. Applying (7)--(8) gives the all-mode lower bound

$$
\boxed{
\operatorname{Re}\frac{M_m}{1-A_m}\ge\kappa_m,
\qquad
\kappa_m:=\frac{(1-Q^m)(1-U^m)(c_m-R_m)}{1-R_m^2}>0.}
\tag{9}
$$

Also $\kappa_m\le1$, since $(c_m-R_m)/(1-R_m^2)\le1/(1+R_m)$. The difference $1-\kappa_m$ decays geometrically: $1-c_m=O(Q^{2m}+U^{2m}+(QU)^m)$ and $R_m\le R^m$. Thus

$$
\mathsf B(H,Q,U,Z):=\prod_{m\ge1}\kappa_m^{-1}<\infty.
\tag{10}
$$

The familiar Haar moment inequality follows directly by expanding positive double-trace activities into power sums and using $\int|p_\nu|^2dH_N\le z_\nu$. With $\gamma_m=1-\kappa_m\ge0$, it gives

$$
\boxed{
|I_N(h,q,u,z)|
\le\int_{U(N)}e^{\sum_m\gamma_m|P_m|^2/m}dH_N
\le\mathsf B(H,Q,U,Z),\qquad N\ge0.}
\tag{11}
$$

All physical hook modes are present in (11); no activity-degree expansion has been bounded separately.

The scalar factor has the independent estimate

$$
|Z_A|\le\mathsf A(H,Z):=
\prod_{m\ge1}(1-R_m)^{-1}<\infty.
\tag{12}
$$

Equations (11)--(12) prove a rank-uniform supremum bound $\mathsf A\mathsf B$ for $\mathcal W_N$ on the whole polydisk.

## Joint coefficient estimate

Choose inner radii $(H,Q,U,Z)$ and strictly larger positive outer radii $(H_+,Q_+,U_+,Z_+)$ satisfying (1). Define the four-variable Wiener norm as in ward-native-joint-summation.md. Multivariable Parseval on the outer torus and Cauchy--Schwarz for the inner coefficient sum give

$$
\boxed{
\sup_{N\ge0}\|\mathcal W_N\|_{H,Q,U,Z}
\le\mathsf A(H_+,Z_+)\mathsf B(H_+,Q_+,U_+,Z_+)
\prod_{r\in\{H,Q,U,Z\}}
\left(1-\frac{r^2}{r_+^2}\right)^{-1/2}.}
\tag{13}
$$

Every strict interior point of (1) admits such an enlargement. Vanishing inner radii cause no difficulty. This bounds the complete joint Taylor series in $h,q,u,z$, rather than merely a modulus at one thermal point. The same argument applies to $I_N$ without the factor $\mathsf A$.

The full grand source is

$$
\mathcal T(\xi;h,q,u,z)
=R_\infty(\xi;q,u)\sum_{N\ge0}\xi^N\mathcal W_N,
\qquad R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
\tag{14}
$$

For any $0\le\rho<1$, its joint coefficient norm is bounded by the right side of (13) times

$$
\frac{(-\rho;Q)_\infty(-\rho U;U)_\infty}{1-\rho}.
\tag{15}
$$

This retains the complete scalar and grand prefactors. Recovering the divided hook generator $(\mathcal T-1)/(1+z)$ by its Wiener series additionally requires inner $Z<1$; the bound on $\mathcal T$ itself does not.

## Size of the new domain

For $Q=U<1/\sqrt2$, the trigonometric identity $c=1-2Q^2$ makes (1) exactly

$$
\boxed{H+HZ+2Q^2<1.}
\tag{16}
$$

For example $H=1/2$, $Q=U=3/10$, $Z=1/10$ gives $R=11/20<41/50=c$. This point is outside the native small-activity domain, whose first condition would require $Q+U+QU=69/100<(1-H)/2=1/4$.

More generally, let $D=1-H$, choose $Q=U=\alpha\sqrt D$ and $HZ=\lambda D$, with fixed $\lambda\ge0$ and $2\alpha^2+\lambda<1$. Then (16) holds for every $H$ sufficiently close to one. This gives a square-root tangential reserve and a linear hook reserve in $D$.

The native domain is contained in this new domain. Indeed its conditions, with $T=Q+U+QU$ and $x=HZ$, imply

$$
T<D/2,\qquad
x<\frac{D(D-2T)}{D+2}<D-T.
$$

Thus $H+x<1-T$. Also

$$
\cos(\arcsin Q+\arcsin U)
=\sqrt{1-Q^2}\sqrt{1-U^2}-QU
\ge(1-Q)(1-U)-QU=1-Q-U\ge1-T.
$$

The angular sum is less than $\pi/2$ here, since $Q+U<1$. Therefore the strict damping condition (1) follows. The example above shows that the inclusion is strict.

The constants in (13) can diverge as $H\uparrow1$. No claim that they preserve the exact thermal partition pressure is made. In particular, these reserves do not prove the desired fixed-tangential-radius estimate, and cannot be substituted into it without controlling the remaining thermal growth.

## Sharp limitation of the modulus method

Assume $0<Q,U<1$, $\theta=\arcsin Q+\arcsin U<\pi/2$, and

$$
c=\cos\theta<R=H(1+Z)<1.
\tag{17}
$$

The bound on $\arg M_1$ is attained: choose $q,u$ so that the vectors $1-q,1-u$ are the respective tangent vectors from zero to their disks and their arguments have the same sign. Then $\operatorname{Re}M_1=c|M_1|$. The minimizer in (8) at radius $R$ is attainable by $A_1=h(1+z)$: set $z=Z$ and take the phase of $h$ freely with $|h|=H$. Hence there is a point in the full polydisk with

$$
\operatorname{Re}a_1-1
=-\min_{|v|\le R}\operatorname{Re}\frac{M_1}{1-v}
=\frac{(R-c)|M_1|}{1-R^2}>0.
\tag{18}
$$

If desired, strict positivity permits moving this point slightly inside every radius. At this fixed point use the probability density $1+2\varepsilon\cos\vartheta$, $0<\varepsilon<1/2$, on the gauge circle. Its only nonzero positive Fourier moment is $\mu_1=\varepsilon$. Gibbs' inequality applied to the flat eigenangle measure gives

$$
\liminf_{N\to\infty}N^{-2}
\log\int_{U(N)}
\left|e^{\sum_m a_m|P_m|^2/m}\right|dH_N
\ge (\operatorname{Re}a_1-1)\varepsilon^2>0.
\tag{19}
$$

Indeed the averaged logarithmic Vandermonde contributes $-N(N-1)\varepsilon^2$, the activity contributes $N\sum_m\operatorname{Re}a_m/m+N(N-1)\operatorname{Re}a_1\varepsilon^2$, and the product-density entropy and Weyl normalization cost only $O(N\log N)$. The series is absolutely convergent because all radii are strict and $R<1$.

Thus no rank-uniform direct modulus bound can cover the entire centered polydisk beyond (1). The equality boundary is not classified here. Equation (19) does not imply growth of the signed integral, since its phase may cancel. Passing beyond this domain while preserving a zero-pressure estimate requires such cancellation, or a different representation that retains it.

## Stable source and rank convergence

Grade a monomial $h^dq^au^cz^b$ by $d+a+c$, leaving the hook degree out. Each monomial in $a_m$ has grade at least $m$, and each nonconstant monomial of $Z_A$ has positive grade. Moreover $b\le d$, so only finitely many hook degrees occur at any fixed grade. The Haar power-sum identity is exactly stable when the total power-sum degree is at most $N$:

$$
\int_{U(N)}|p_\nu|^2\,dH_N=z_\nu
\qquad (|\nu|\le N).
$$

Consequently the coefficients of $I_N$ through grade $N$ agree with the formal unrestricted product. Multiplying by $Z_A$ preserves this range and yields

$$
\boxed{
\mathcal W_\infty(h,q,u,z)=
Z_A\prod_{m\ge1}(1-a_m)^{-1}
=\prod_{m\ge1}\frac1{(1-q^m)(1-u^m)},\qquad
[h^dq^au^cz^b](\mathcal W_N-\mathcal W_\infty)=0
\quad(d+a+c\le N).
}
\tag{20}
$$

The product identity is initially formal in this positive grade. The norm theorem proves that both sides define analytic functions throughout the stated domain.

Fix inner radii and larger radii $(H',Q',U',Z')$ strictly inside (1), with $Z'\ge Z$ and

$$
\tau=\max(H/H',Q/Q',U/U')<1.
$$

Use (13), with a further strict enlargement if needed, to bound the joint norm by a constant $C'$ on the primed polydisk. The stable product has coefficient norm $\mathsf P(Q')\mathsf P(U')$, where $\mathsf P(v)=\prod_{m\ge1}(1-v^m)^{-1}$. Every nonzero difference coefficient has grade at least $N+1$, so

$$
\boxed{
\|\mathcal W_N-\mathcal W_\infty\|_{H,Q,U,Z}
\le \bigl[C'+\mathsf P(Q')\mathsf P(U')\bigr]\tau^{N+1}.
}
\tag{21}
$$

This is simultaneous coefficient stability and exponential rank convergence on the enlarged thermal domain. Since $\mathcal W_\infty$ is nonzero, its minimum modulus on each compact polydisk is positive. Uniform convergence then gives upper and positive lower bounds for $|\mathcal W_N|$, independent of all sufficiently large ranks. Dividing by the fixed nonvanishing $Z_A$ proves the same statement for $I_N$, whose exact limit is

$$
I_\infty=\prod_{m\ge1}
\frac{1-h^m(1-(-z)^m)}{(1-q^m)(1-u^m)}.
\tag{22}
$$

In particular its normalized logarithmic modulus tends to zero uniformly on every compact subset of (1). This is a canonical zero-pressure statement within this domain; it does not identify an interior charge point at which the target entropy is different.
