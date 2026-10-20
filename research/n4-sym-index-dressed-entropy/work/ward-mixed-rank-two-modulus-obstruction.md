# Rank-two obstruction to the sharp absolute thermal envelope

Date: 2026-10-20. At independent complex tangential parameters, taking the absolute value of the finite rank-two Haar integrand can produce a thermal pressure strictly larger than that of the partition function. This happens already with no source insertion and with a real thermal fugacity. Thus the complex rank-one dilogarithm gap cannot be applied pointwise to the rank-two eigenvalue ratio. The complete Haar integral retains cancellations that this absolute-value operation loses.

This is an obstruction to the sharp $\mathcal Z(h)$ envelope used in the marked-source argument. It does not exclude a larger subexponential degree bound, which is sufficient for the relaxed physical character criterion. The derivation is new and awaits review.

## Complete finite-rank kernel

Let

$$
\mathcal Z(h)=(h;h)_\infty^{-1},
\qquad
v_m=\frac{q^m+u^m-(qu)^m-h^m}{1-h^m},
\qquad
M_m=(1-q^m)(1-u^m).
\tag{1}
$$

The zero-source term $W_NK_{N,0}$ in [the retained generic bath](ward-generic-growing-tail.md), equations (4)--(8), has the original Haar representation

$$
W_NK_{N,0}
=\mathcal Z(h)
\left\langle
\exp\!\left(\sum_{m\ge1}\frac{v_m}{m}
p_m(Z)p_m(Z^{-1})\right)
\right\rangle_{U(N)}.
\tag{2}
$$

This includes the complete native bath. It is not the absolute value of a Macdonald spectral sum.

At $N=2$, put $x=z_1/z_2$. The normalized constant term is

$$
W_2K_{2,0}
=\operatorname{CT}_x\mathcal J_h(x;q,u),
\tag{3}
$$

where

$$
\boxed{
\mathcal J_h(x;q,u)=
\frac{(h;h)_\infty(qu;h)_\infty^2}
{2(q;h)_\infty^2(u;h)_\infty^2}
\frac{(x,x^{-1},qux,qu/x;h)_\infty}
{(qx,q/x,ux,u/x;h)_\infty}.
}
\tag{4}
$$

Here $(a_1,\ldots,a_k;h)_\infty$ denotes the product of the indicated Pochhammer symbols. To check (4), the two diagonal terms in $p_m(Z)p_m(Z^{-1})=2+x^m+x^{-m}$ each give

$$
\exp\!\left(\sum_{m\ge1}\frac{v_m}{m}\right)
=\frac{(qu;h)_\infty(h;h)_\infty}
{(q;h)_\infty(u;h)_\infty}.
$$

Each off-diagonal term gives the analogous ratio with $x$ or $x^{-1}$. The two Haar factors $1-x$ and $1-x^{-1}$ change $(hx;h)_\infty(h/x;h)_\infty$ into $(x;h)_\infty(x^{-1};h)_\infty$. Finally, the factor $\mathcal Z(h)$ cancels one diagonal $(h;h)_\infty$.

## Thermal pressure

Write

$$
A_0=\frac{\pi^2}{6},
\qquad
D_z(q,u)=\operatorname{Li}_2(z)
-\operatorname{Li}_2(qz)
-\operatorname{Li}_2(uz)
+\operatorname{Li}_2(quz).
\tag{5}
$$

For fixed strict $q,u$ and $x$ on a compact arc of the unit circle avoiding $1$, set $h=e^{-\varepsilon}$. The logarithm of (4) has the asymptotic

$$
\boxed{
\log|\mathcal J_{e^{-\varepsilon}}(x;q,u)|
=
\frac{
A_0-\operatorname{Re}\!\left(
2D_1(q,u)+D_x(q,u)+D_{x^{-1}}(q,u)
\right)}
{\varepsilon}
+o(\varepsilon^{-1}).
}
\tag{6}
$$

The error is uniform on a sufficiently small compact arc. This follows by applying
$\varepsilon\log(z;e^{-\varepsilon})_\infty\to-\operatorname{Li}_2(z)$ to the factors in (4), together with
$\varepsilon\log(h;h)_\infty\to-A_0$. For the unit-modulus factors $x,x^{-1}\ne1$, the same limit follows by a Riemann-sum integral of $\log(1-ze^{-t})$; its contour has no zero. Equivalently, the deficit in (6) is

$$
2D_1+D_x+D_{x^{-1}}
=
\sum_{m\ge1}
\frac{M_m(2+x^m+x^{-m})}{m^2}.
\tag{7}
$$

The scalar rank-one gap concerns only $D_1$. Formula (7) shows the additional torus-dependent terms that must be retained at rank two.

## Strict counterexample to the sharp envelope

First calculate the continuous boundary value

$$
q=u=e^{i\theta},
\qquad
x=e^{i\theta},
\qquad
0<\theta<\frac{\pi}{2}.
\tag{8}
$$

For $0\le t\le2\pi$,

$$
\operatorname{Re}\operatorname{Li}_2(e^{it})
=A_0-\frac{\pi t}{2}+\frac{t^2}{4}.
\tag{9}
$$

It follows directly that

$$
\operatorname{Re}D_1=\frac{\theta^2}{2},
\qquad
\operatorname{Re}D_x=\frac{\theta^2}{2},
\qquad
\operatorname{Re}D_{x^{-1}}
=-\pi\theta+\frac{\theta^2}{2}.
$$

Consequently,

$$
\boxed{
\operatorname{Re}\!\left(2D_1+D_x+D_{x^{-1}}\right)
=2\theta^2-\pi\theta<0.
}
\tag{10}
$$

For example, $\theta=\pi/4$ gives a deficit $-\pi^2/8$ and therefore an integrand pressure $A_0+\pi^2/8$ in (6).

The dilogarithm is continuous at all boundary arguments used here, including $1$. Hence there exist fixed strict radii $0<r<1$, a nonempty arc $I$ about $e^{i\pi/4}$, and $c>0$ such that, with

$$
q=u=re^{i\pi/4},
$$

the deficit in (6) is at most $-2c$ throughout $I$. Uniformity of the asymptotic then gives, for all sufficiently small $\varepsilon$,

$$
\frac1{2\pi}\int_{|x|=1}
|\mathcal J_{e^{-\varepsilon}}(x;q,u)|
\,|d\arg x|
\ge
\frac{|I|}{2\pi}
\exp\!\left(\frac{A_0+c}{\varepsilon}\right).
\tag{11}
$$

Since $\log\mathcal Z(e^{-\varepsilon})=A_0/\varepsilon+o(\varepsilon^{-1})$, no fixed prefactor and no fixed power of $(1-h)^{-1}$ can bound the absolute Haar integral in (11) by $\mathcal Z(h)$. This failure already occurs at source degree zero and at fixed strict tangential radii.

It does not imply the same growth for the signed constant term (3). In fact, the complete retained-bath estimate bounds that constant term by a pressure strictly below $A_0$ at every fixed strict pair of parameter radii. Equations (6)--(11) identify an exponential cancellation inside the rank-two contour integral.

## Scope for the physical target

The counterexample rules out applying the rank-one complex dilogarithm gap separately at each rank-two torus point. It also rules out obtaining the sharp $\mathcal Z(h)$ source envelope by taking this Haar absolute value first.

A larger thermal pressure at a fixed rank still corresponds to subexponential growth in external degree. Such growth is allowed by the relaxed physical target $a_d=\exp(o(d))$. Thus (11) does not disprove that target, a fixed-rank marked theorem with a larger background partition factor, or the desired complete character estimate. The remaining issue is to retain enough contour or grand-rank cancellation that the background cost is paid once, rather than separately for every source mark or with uncontrolled growth in rank.
