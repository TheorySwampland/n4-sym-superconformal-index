# A finite-rank Euclidean bound between free theory and tree-level gravity

Use the vacuum superconformal inputs, normalizations and established [positive moment identity](diagonal.md) at $c=(N^2-1)/4$. Write $\mathcal H(x,x)=F(x)-F^0(x)$ on the real vacuum diagonal $0<x<1$, in the convention of [Caron-Huot et al., (2.4)–(2.11)](https://arxiv.org/pdf/2207.01615#page=6). Then
$$
 \boxed{\qquad
 -\overline D_{2,4,2,2}\big(x^2,(1-x)^2\big)
 \ \le\ \mathcal H(x,x)\ \le\ 0 .
 \qquad}
 \tag{1}
$$
This concerns the **dynamical function in that normalization**. The free value is zero, and the lower bound is the planar tree-level supergravity value. The comparison is at every finite rank without a planar expansion, a gap above threshold, a localization input or a Regge assumption. It is a paper derivation requiring independent review. [An exact algebra check](check_kernel.py) verifies the polynomial identities and the comparison with the published $\overline D$ formula.

A consequence used here is a uniform **unfiltered** vacuum bound for the current and curl pairs, including all exactly even exchanges. It removes a vacuum assumption in [the small-radius approach](fusion.md#application-to-the-moving-cutoff). There is no thermal Ward identity equating the two-point function in the question with this vacuum four-point function.

## Notation for the positive moment

Use $z$ as a vacuum cross ratio. Recall $y(z)=(1-\sqrt{1-z})/(1+\sqrt{1-z})$,
$$
 F(z)=z^{-8}\sum_{\nu\ge6} b_\nu y(z)^\nu,\qquad
 f(z)=F(z)-F^0(z)=f(1-z),\qquad b_\nu\ge0 .
$$
Define
$$
 u=z(1-z),\quad d=1-u,\quad I(z)=d^3/u^2,\qquad
 P=-ud,\qquad Q=u(2+u)(1-2z)/2.
$$
Use $\mathcal C B(z)=B(1-z)$, $\mathcal U B(z)=(1-z)^6 B(-z/(1-z))$. The positive kernel in the previous calculation is $K_0(z)=\mathcal U P(z)-Q(z)\log z$ on $0<z<1$. Its moment is
$$
 m_0(\nu)=(1-\cos\pi\nu)\int_0^1 K_0(z)z^{-8}y(z)^\nu\,dz,\qquad
 m_0(6)=\pi^2/(2\cdot4^6).
$$
The endpoint uses the removable value. By [the diagonal sum rule (7)](diagonal.md#contour-identity-and-endpoint),
$$
 \mathbb P_N(\nu)=6 b_\nu m_0(\nu)/\pi^2
 \tag{2}
$$
is a probability distribution. Only $\nu=6$ and non-even $\nu>6$ can have weight.

## A kernel with a pole at the evaluation point

Fix $x\in(0,1)$ and put
$$
 D=\frac1{x(1-x)}\ge4,\quad
 p=\frac{(1-x)^2}{x},\quad q=\frac{x^2}{1-x}.
$$
Here $D$ is a scalar, unrelated to the dilatation generator. For $t>0$ define
$$
 h(t)=t^2+\tfrac72 t,\qquad
 H(t)=\frac{2t-1}{t+1}\sqrt{1+4/t}\operatorname{arsinh}(\sqrt t/2).
$$
Let $\ell(t)$ be affine in $h(t)$, interpolating $H$ at $p,q$. For $x=1/2$ use value and derivative at $p=q=1/2$. Introduce
$$
 P_x(z)=-\frac{P(z)\ell(-1/u)}{I(z)-I(x)},\qquad
 Q_x(z)=\frac{Q(z)}{I(z)-I(x)},\qquad
 w_x(z)=P_x(z)+Q_x(z)\log\frac z{z-1},
 \tag{3}
$$
with the same branch vanishing at infinity. The subscript $x$ designates the evaluation point and the subscript zero the original kernel.

The rational function $I$ is invariant under both substitutions. Direct multiplication gives $\mathcal C Q_x=\mathcal U Q_x=-Q_x$, $\mathcal C P_x=P_x$ and
$$
 P_x+\mathcal U P_x+\mathcal C\mathcal U P_x=0 .
$$
For the last identity check the two numerators $P$ and $P h(-1/u)$ separately. At zero $P_x=O(z)$ and $Q_x=O(z^3)$. At infinity $w_x=O(z^2)$. For real $z<0$ put $t=-1/u>0$. Then
$$
 \frac{Q(z)}{P(z)}\log\frac z{z-1}=H(t),\qquad
 I(z)-I(x)=\frac{(t-p)(t-q)(t+D)}t .
 \tag{4}
$$
Indeed $p+q=D-3$ and $pq=1/D$. Interpolation removes every pole on the negative exterior interval, including the possible double zero at $p=q$. Reflection removes those on $(1,\infty)$. These and $x,1-x$ exhaust the zeros of $I(z)-I(x)$ since $t=-D$ corresponds precisely to $z=x,1-x$.

Put $K_x(z)=\mathcal U P_x(z)-Q_x(z)\log z$ on $(0,1)$, taking removable values. In particular
$$
 \begin{aligned}
 K_x(z)&=(1-z)^6w_x(-z/(1-z)),\\
 \Re w_x(z+i0)&=-K_x(z)-K_x(1-z) \quad(z\ne x,1-x).
 \end{aligned}
 \tag{5}
$$
The first identity shows regularity in the interior. The second shows that the real principal part of the weight on the interval vanishes. The upper logarithm has imaginary part $-\pi$, so the remaining pole residues of $w_x$ are $-i\pi$ times those of $Q_x$. At a simple zero $\xi$ of the denominator,
$$
 \operatorname{Res}_{\xi} Q_x=\frac{Q(\xi)}{I'(\xi)}
       =-\frac{[\xi(1-\xi)]^4}{2[1-\xi(1-\xi)]^2}.
$$
For $x=1/2$ the denominator has a double zero and $Q$ a simple zero, giving twice the displayed simple-zero limit at one pole. In both cases the sum of the interior residues of $Q_x$ equals $-1/[D^2(D-1)^2]$.

## Evaluation identity

Use the contour of [the positive moment proof](diagonal.md#contour-identity-and-endpoint) for $w_x f$, with additional upper semicircle detours at the interior poles. Let $m_x$ be defined by the same integral as $m_0$ with $K_x$ substituted. At zero $K_x=O(z)+O(z^3\log z)$, so the pole in the integral at $\nu=6$ is at most simple and $m_x(6)=0$. At one the kernel is $O((1-z)^4)$. The same endpoint argument applies and every free term gives zero. In using (5), split into the two interior terms only after taking the real part of the combined weight.

The two exterior and interior integrations excluding the detours give $-2\sum_\nu b_\nu m_x(\nu)$. Each extra upper detour contributes the real part of $-i\pi$ times the residue of $w_x f$, namely $-\pi^2 f(\xi)\operatorname{Res}_{\xi}Q_x$. Since $f(x)=f(1-x)$, the vanishing of the full integral gives
$$
 f(x)=\frac{2D^2(D-1)^2}{\pi^2}\sum_\nu b_\nu m_x(\nu).
 \tag{6}
$$
This is linear in an unexpanded positive spectrum, with a kernel whose sign will now be determined.

## Kernel comparison

For $0<z<1$ put $t=(1-z)^2/z$. By (4)–(5),
$$
 B_x(t):=-\frac{K_x(z)}{K_0(z)}
 =-\frac{H(t)-\ell(t)}{[(1+t)^3/t-I(x)]\,[1+H(t)]}.
 \tag{7}
$$
We show $B_x(t)$ is strictly positive and decreasing, including through $p,q$. First,
$$
 H(t)=\int_0^1
   \frac{(2t-1)(t+4)}{(t+1)[4+(1-s^2)t]}\,ds .
$$
This follows by integrating the elementary inverse hyperbolic tangent. For fixed $a=1-s^2\in(0,1]$ the integrand has value $-1$ at zero and only poles at $-1,-4/a$. Its partial fractions are
$$
 \frac2a-\frac9{(4-a)(t+1)}
   -\frac{4(1-a)(a+8)}{a(4-a)(a t+4)} .
$$
Thus $1+H(t)$ is a positive mixture of $J_b(t)=t/(t+b)$ with $b=1$ or $b\ge4$. This integral representation is pointwise finite even though the total mass of the mixing measure need not be finite.

For a single $J_b$ subtract its linear interpolant in $h$. Dividing its negative residual by $[(1+t)^3/t-I(x)]J_b(t)$ gives exactly
$$
 r_b(t)=\frac{1+(b+1/2)/(t+D)}
                 {(D+1/2)\,[b+D-3+1/(D b)]}.
 \tag{8}
$$
Indeed the residual numerator after multiplication by $t+b$ has roots $p,q,-(p+q+b+7/2)$, and the slope of the interpolant is $b/[(p+b)(q+b)(p+q+7/2)]$. The formula holds at the double node by continuity. Consequently (7) is the average of $r_b(t)$ with weights proportional to $J_b(t)$ times the mixing measure. This proves positivity and justifies the removable values.

Each $r_b(t)$ is strictly decreasing in $t$ and decreasing in $b\ge1$. For the latter derivative the sign is that of
$$
 -t-7/2+2/(D b)+(t+D+1/2)/(D b^2)<0\qquad (D\ge4).
$$
For $t_2>t_1>0$ the likelihood ratio $J_b(t_2)/J_b(t_1)$ is increasing in $b$. Reweighting therefore decreases the mean of a decreasing function, by the elementary opposite-order covariance inequality. Together these facts prove strict decrease of $B_x(t)$. Since $H(0)=-1$ and $1+H(t)=(35/12)t+O(t^2)$,
$$
 0<B_x(t)<B_x(0)=\frac{12}{35}[1+\ell(0)] .
 \tag{9}
$$
The limit at infinity is zero by (7), using logarithmic growth of $H$.

## The two extremal values

For $\nu>6$ let $\overline B_x(\nu)$ be the average of $B_x((1-z)^2/z)$ with positive weight $K_0(z)z^{-8}y(z)^\nu dz$. Set $\overline B_x(6)=0$. Then (2), (6) and (7) give
$$
 \boxed{\displaystyle
 \mathcal H(x,x)=-\frac{D^2(D-1)^2}3
            \sum_\nu \mathbb P_N(\nu)\,\overline B_x(\nu).}
 \tag{10}
$$
The averaged kernel is strictly increasing for $\nu>6$, by reweighting with the increasing function $y^{\nu_2-\nu_1}$. It tends to $B_x(0)$ at infinity as the probability concentrates at $z=1$. Thus the upper comparison follows and the lower comparison is strict at finite rank. The value zero requires all the weight of (2) at six. The lower extremal value can only be approached with the weight escaping every bounded energy interval. Conversely such escape suffices for convergence to that value at every interior diagonal point.

The lower endpoint equals
$$
 \begin{aligned}
 -\frac{4D^2(D-1)^2}{35}[1+\ell(0)]
   ={}&-\frac{4(x^2-x+1)^2}{35x^4(1-x)^4}\\
     &+\frac{2(2x^2-7x+7)}{35(x-1)^5}\log x
        -\frac{2(2x^2+3x+2)}{35x^5}\log(1-x).
 \end{aligned}
 \tag{11}
$$
For this substitution use $\operatorname{arsinh}(\sqrt p/2)=-(\log x)/2$ and the analogous expression for $q$. Equation (11) is $-\overline D_{2,4,2,2}$ of the cited convention. To check directly, put $z=x+\sqrt g,\ \bar z=x-\sqrt g$, $U=x^2-g,\ V=(1-x)^2-g$. Apply $-\partial_U\partial_V(1+U\partial_U+V\partial_V)$ to the scalar box (2.9) of the cited paper. The two operators are $\partial_U=\partial_x/2+(x-1)\partial_g$ and $\partial_V=-\partial_x/2-x\partial_g$. Only the first four Taylor coefficients in $g$ of the box enter. The [script](check_kernel.py) gives their explicit expressions and checks (11) symbolically, including the kernel algebra. For instance at the midpoint the lower value is $(-576+512\log 2)/35$.

## An unfiltered current bound

On compact subsets of $0<x<1$ we now have $F(x)/c\le F^0(x)/c=O(1)$. The last bound follows from free Wick contraction and positivity of the long subsector in the full reflected norm near one, then the positive radial series for smaller radii. The bound transfers to compact complex radial sets away from the axes. Indeed the ordinary shifted blocks have positive radial weights with rotation labels bounded by the energy, so at radial variables of modulus at most $r<1$ their sums in absolute value are bounded by the ordinary positive diagonal at radius $r$, up to the explicit fixed external powers. This applies to both $F$ and $F^0$. The separated Ward differential reconstruction of [the vacuum current calculation](vacuum.md#transfer-to-the-whole-traced-pair) and Cauchy estimates give uniform bounds for any fixed separated vacuum current or curl four-point configuration in this domain. At a removable kinematic degeneracy take a small transverse circle as in [the diagonal proof](diagonal.md#a-polynomially-weighted-bound-for-the-vacuum-curl-pair). Free rational terms have uniform bounds in the unit normalization.

In particular for every fixed $0<r_*<1$,
$$
 \sup_{N,\lambda,\varphi}\|V_N(r_*,\varphi)\|^2<\infty
$$
for the actual vacuum curl pair. No sine factor occurs in this estimate. Its thermal use through [the fusion inequality](fusion.md) still requires a separate vacuum three-point bound for the exchanged fields and a thermal normalization at one scale.
