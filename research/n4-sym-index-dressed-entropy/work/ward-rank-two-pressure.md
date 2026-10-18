# Rank-two hook saddle diagnostic

The exact signed rank-two contour has two local saddle pairs near a common small tangential phase. Their real action corrections have opposite signs at the rank-one threshold $C=3$. The calculation below therefore does not determine the rank-two threshold: selecting the contributing saddle pair requires a deformation that preserves the scalar pole rays. No trace lower bound or signed asymptotic is claimed. This is a bounded diagnostic supplement to [ward-hook-rank-one-pressure.md](ward-hook-rank-one-pressure.md), and awaits independent review.

## Exact contour

Fix $C>1$, set $h=e^{-CT}$ and $z=T>0$, and write

$$
A_m=h^m(1-(-T)^m),\qquad M_m=(1-q^m)(1-u^m),\qquad
I_2=\mathbb E_{U(2)}\exp\left[\sum_{m\ge1}\frac1m
\left(1-\frac{M_m}{1-A_m}\right)|\operatorname{Tr}U^m|^2\right].
$$

The complete normalized hook trace has $[\xi^2]F=Z_A I_2$. Thus the exponential pressure of $I_2$ is precisely the excess over the hook vacuum for this grand coefficient.

Let $(a;h)_\infty=\prod_{k\ge0}(1-ah^k)$ and define

$$
\begin{aligned}
s_h&=\frac{(h;h)_\infty(qu;h)_\infty}
{(q;h)_\infty(u;h)_\infty},\\
Q_h(x)&=\prod_{\sigma=\pm1}
\frac{(x^\sigma;h)_\infty(qux^\sigma;h)_\infty}
{(qx^\sigma;h)_\infty(ux^\sigma;h)_\infty},\\
\Delta_T(x)&=-\sum_{m\ge1}\frac{M_m}{m}
\left[\frac1{1-A_m}-\frac1{1-h^m}\right]
(2+x^m+x^{-m}).
\end{aligned}
\tag{1}
$$

The Weyl formula, with its Haar Vandermonde retained, gives the exact signed contour

$$
\boxed{I_2=\frac{s_h^2}{2}\oint_{|x|=1}
Q_h(x)e^{\Delta_T(x)}\frac{dx}{2\pi i x}.}
\tag{2}
$$

Indeed, $|\operatorname{Tr}U^m|^2=2+x^m+x^{-m}$, and the terms $1$ in the letter cancel the pairwise Haar factors when the remaining product is written as $Q_h$. The factor $1/2$ is the Weyl normalization. There is no absolute value inside (2).

On any fixed compact annulus in $\mathbb C^*$, the hook perturbation satisfies

$$
\begin{aligned}
\Delta_T(x)={}&-\frac{M_1(2+x+x^{-1})}{C(C-1)T}
+\frac{M_1(2+x+x^{-1})}{2(C-1)^2}\\
&+\frac{M_2(2+x^2+x^{-2})}{8C^2}+O_C(T).
\end{aligned}
\tag{3}
$$

The remainder is uniform for bounded $q,u$. This follows by expanding modes one and two; modes $m\ge3$ have a convergent bound of order $T^{m-2}$ on the compact annulus. In particular, for sufficiently small $T$, $e^{\Delta_T}$ is analytic and nonzero there. It does not remove the scalar poles of $Q_h$.

## Leading action

Put

$$
\begin{aligned}
D&=\frac{\pi^2}{6}-\operatorname{Li}_2(q)-\operatorname{Li}_2(u)
+\operatorname{Li}_2(qu),\\
d(x)&=\operatorname{Li}_2(x)-\operatorname{Li}_2(qx)
-\operatorname{Li}_2(ux)+\operatorname{Li}_2(qux),\qquad M=(1-q)(1-u).
\end{aligned}
$$

On a local domain avoiding the dilogarithm cuts, the product expansion of (2) has leading action

$$
\boxed{V_C(x)=-\frac{2D+d(x)+d(x^{-1})}{C}
-\frac{M(2+x+x^{-1})}{C(C-1)}.}
\tag{4}
$$

More precisely, the logarithm of the integrand before $dx/x$ is $V_C(x)/T+O(|\log T|)$, with an analytic nonzero local prefactor after the usual power of $T$ is extracted. This local expansion follows from Euler summation of the $h$-products and (3); it does not authorize a global contour replacement.

Define

$$
R(x)=\frac{(1-qx)(1-ux)}{(1-x)(1-qux)}.
$$

On the branches used in (4), $x\partial_xd(x)=\log R(x)$. The exact leading saddle equation is therefore

$$
\log R(x)-\log R(x^{-1})
=-\frac{M}{C-1}(x-x^{-1}).
\tag{5}
$$

At zero hook source, the right side is absent. The algebraic equation obtained by exponentiating then factors, after removal of the common factor $x-1$, as

$$
(1-qx)(1-ux)(x-qu)+(x-q)(x-u)(1-qux)
=x(1-q)(1-u)(x+1)(1-qu).
\tag{6}
$$

For strict nondegenerate parameters, the only ordinary finite saddle is $x=-1$; $x=0$ is outside the contour domain and $x=1$ is a branch/coincidence location. With the hook source present, $x=-1$ remains a saddle and its action is exactly

$$
V_C(-1)=-\frac{D(q^2,u^2)}{C},
\tag{7}
$$

by $\operatorname{Li}_2(v)+\operatorname{Li}_2(-v)=\tfrac12\operatorname{Li}_2(v^2)$. The hook term vanishes there.

## Small common phase

First set $q=u=e^{i\varepsilon}$ as a boundary device, with $0<\varepsilon\ll1$, and write $x=e^{i\theta}$. The final local statement below uses strict radii. In sectors where $|\theta|\asymp\varepsilon^{1/4}$, the dilogarithm finite difference gives

$$
d(e^{i\theta})+d(e^{-i\theta})
=\varepsilon^2+\frac{i\varepsilon^3}{2}\csc^2(\theta/2)
+O\left(\frac{\varepsilon^4}{|\theta|^4}\right).
\tag{8}
$$

For example, differentiate $f(t)=\operatorname{Li}_2(e^{it})$ in
$f(t)-2f(t+\varepsilon)+f(t+2\varepsilon)$ and pair $t=\theta,-\theta$. Also $\Re D=\varepsilon^2/2$ and $M=-\varepsilon^2-i\varepsilon^3+O(\varepsilon^4)$. Thus

$$
V_C(e^{i\theta})
=-\frac{2i\Im D}{C}
+\frac{2(3-C)\varepsilon^2}{C(C-1)}
-\frac{2i\varepsilon^3}{C\theta^2}
-\frac{\varepsilon^2\theta^2}{C(C-1)}
+O_C(\varepsilon^3).
\tag{9}
$$

Analytic differentiation in fixed scaled sectors is allowed. Setting $\theta=\varepsilon^{1/4}y$, the limiting critical equation is

$$
y^4=2i(C-1).
\tag{10}
$$

Each root is simple. Hence there are four local critical points, paired by $\theta\mapsto-\theta$. Choose representatives

$$
\begin{aligned}
\theta_+&=[2(C-1)\varepsilon]^{1/4}e^{i\pi/8}
+O_C(\varepsilon^{3/4}),\\
\theta_-&=[2(C-1)\varepsilon]^{1/4}e^{-3i\pi/8}
+O_C(\varepsilon^{3/4}).
\end{aligned}
\tag{11}
$$

The imaginary term of order $\varepsilon$ comes entirely from the self contribution. Its decomposition, at either saddle scale, is

$$
\begin{aligned}
-2D/C&=4i(\log2)\varepsilon/C-\varepsilon^2/C+O_C(\varepsilon^3),\\
-[d(e^{i\theta})+d(e^{-i\theta})]/C
&=-\varepsilon^2/C-2i\varepsilon^3/(C\theta^2)+O_C(\varepsilon^3),\\
-2M(1+\cos\theta)/[C(C-1)]
&=4\varepsilon^2/[C(C-1)]-\varepsilon^2\theta^2/[C(C-1)]
+O_C(\varepsilon^3).
\end{aligned}
\tag{11a}
$$

Consequently the full complex saddle values, with the upper/lower signs corresponding to $\theta_+,\theta_-$, are

$$
V_C(e^{i\theta_\pm})
=\frac{4i(\log2)\varepsilon}{C}
+\frac{2(3-C)\varepsilon^2}{C(C-1)}
\mp\frac{2(1+i)\varepsilon^{5/2}}{C\sqrt{C-1}}
+O_C(\varepsilon^3).
\tag{11b}
$$

The leading imaginary coefficient is twice the rank-one coefficient, rather than four times it. A coincident-angle substitution $\theta=0$ would incorrectly give four times that coefficient: the actual saddle scale obeys $|\theta|\asymp\varepsilon^{1/4}\gg\varepsilon$, and the cross dilogarithm then has no term of order $\varepsilon$.

Their real action values have opposite corrections:

$$
\boxed{
\begin{aligned}
\Re V_C(e^{i\theta_+})
&=\frac{2(3-C)\varepsilon^2}{C(C-1)}
-\frac{2\varepsilon^{5/2}}{C\sqrt{C-1}}+O_C(\varepsilon^3),\\
\Re V_C(e^{i\theta_-})
&=\frac{2(3-C)\varepsilon^2}{C(C-1)}
+\frac{2\varepsilon^{5/2}}{C\sqrt{C-1}}+O_C(\varepsilon^3).
\end{aligned}}
\tag{12}
$$

Both have $\partial_\theta^2V_C=-8\varepsilon^2/[C(C-1)]+o_C(\varepsilon^2)$. Their formal local Gaussian prefactors are nonzero. This says nothing about the coefficients with which their steepest contours occur in the original cycle.

All of (11)–(12) persist for the fixed strict specialization

$$
q=u=(1-\varepsilon^4)e^{i\varepsilon}.
\tag{13}
$$

Here $\varepsilon$ is chosen first and kept independent of $T$. On the saddle sectors, perturbing the radius by $\varepsilon^4$ changes the potential by at most $O_C(\varepsilon^4|\log\varepsilon|)$ and its first derivative by $O_C(\varepsilon^{15/4})$. The implicit-function theorem, using the displayed second derivative, preserves the expansion (12). Thus the appearance of both signs is not an artifact of using a boundary tangential parameter.

The local formula also continues analytically when $h=e^{-sT}$ with $s=C+ik\varepsilon$, for fixed real $k$. Replacing $C$ by $s$ in (4) and (11b) yields

$$
\Re V_s(e^{i\theta_\pm(s)})
=\left[\frac{2(3-C)}{C(C-1)}+\frac{4k\log2}{C^2}\right]\varepsilon^2
\mp\frac{2\varepsilon^{5/2}}{C\sqrt{C-1}}+O_{C,k}(\varepsilon^3).
\tag{13a}
$$

This is a local signed-action calculation. It does not prove either saddle contributes to the complex-$h$ contour, and it does not include the separate change of vacuum pressure when comparison is made with a vacuum evaluated at $|h|$.

That separate change can also be kept explicitly. Write $A_0=\pi^2/6$. Including $Z_A$, the formal excess over the real-radius vacuum has the expansion

$$
\begin{aligned}
\Re\left(\frac{A_0}{C+ik\varepsilon}-\frac{A_0}{C}\right)
+\Re V_s(e^{i\theta_\pm(s)})
={}&\varepsilon^2\left[
\frac{2(3-C)}{C(C-1)}+\frac{4k\log2}{C^2}
-\frac{A_0k^2}{C^3}\right]+o_{C,k}(\varepsilon^2).
\end{aligned}
\tag{13b}
$$

The quadratic coefficient is maximized at $k=2C\log2/A_0$. Its maximum is

$$
\frac4C\left[-\frac12+\frac1{C-1}+\frac{\log^22}{A_0}\right],
\qquad
C_{\rm formal}=1+\frac1{\frac12-\frac{\log^22}{A_0}}
=5.8095515769\ldots.
\tag{13c}
$$

This is the same formal critical slope obtained by optimizing the rank-one small-phase action, rather than an increased rank-two slope. Both local branches have this leading coefficient; their difference first occurs at order $\varepsilon^{5/2}$. The rank-two interpretation remains conditional on a nonzero coefficient of the corresponding steepest contour and control of the remaining cycle. Equations (13b)–(13c) alone are not an actual rank-two lower bound.

## Contour obstruction

The canonical reduced integral

$$
\int_0^\infty\exp(-a\theta^2-ib/\theta^2)\,d\theta,
\qquad a,b>0,
$$

selects the saddle in the sector of $\theta_+$: its decay factor contains $\exp(-2\sqrt{iab})$, with the square root having positive real part. It is tempting to transfer that selection directly to (2), but this would discard the scalar pole geometry.

For generic parameters, $Q_h$ has interior pole rays

$$
x=qh^k,\quad x=uh^k,\qquad k\ge0,
\tag{14}
$$

and reciprocal exterior rays. At $q=u$ the corresponding generic poles are double. For (13), the interior ray has argument $\varepsilon$ and its nearest pole approaches the unit circle as $\varepsilon\downarrow0$. An inward deformation toward $\theta_+$ must keep this ray enclosed. A contour segment or residue contribution around the ray remains to be analyzed; the analytic hook factor in (3) leaves the poles in place. Conversely, the positive value of the second line of (12) at $C=3$ is not a lower bound until the coefficient of that saddle in the signed cycle is proved nonzero and all competing contributions are controlled.

The exact Hardy-projection identity in [ward-rank-two-boundary.md](ward-rank-two-boundary.md) is compatible with (2), but its thermal insertion retains these pole rays. It does not by itself select one of the saddle pairs.

At zero hook source there is an independent cancellation check: $\Psi_h=h^L$, so the Ward trace is the partition sum $\sum_\lambda h^{|\lambda|}R_\lambda(\xi;q,u)$. At fixed strict $q,u$ and $|\xi|\le\rho<1$, the cell-product ratios $R_\lambda$ and $R_\infty^{-1}$ are uniformly bounded in $\lambda$. Cauchy extraction therefore bounds each fixed $I_N(h,0)$ uniformly as $h\uparrow1$. Any positive pressure suggested by an individual pole contribution at zero hook source must cancel in the complete signed expression. The hook insertion prevents immediate use of this diagonal trace argument.

The remaining task is therefore a pole-preserving deformation or an exact recombination of the ray contributions with the local saddle terms. The saddle inventory proves neither that the rank-two slope is three nor that it is larger than three.
