# Caloron determinant on the residue cycle

The rank-independent triplet determinant is analytic and nonzero at the actual Harrington–Shepard residue saddle. It also continues along the entire inherited size-cycle deformation without an additional cut crossing. This closes the determinant-factor condition in the local one-caloron saddle calculation of [caloron-inserted-cycle.md](caloron-inserted-cycle.md). It does not control higher-loop corrections or the screened completion.

## Exact integral

Use dimensionless Euclidean coordinates with thermal period one, and write $y=(\pi\rho/\beta)^2$. Define

\[
u=2\pi r,\qquad
f(r,t)=\frac{2\sinh u}{u(\cosh u-\cos2\pi t)},\qquad
h(r)=\coth u-\frac1u,\qquad k(r,t)=h^2-1+f.
\tag{1}
\]

The determinant formulas of [Korthals Altes–Sastre, arXiv:1406.6911v2, equations (36)–(43)](https://arxiv.org/html/1406.6911v2#S3) express $B_\eta$ as an integral of $((\partial\Pi)^2)^2\Pi^{-4}H_\eta/(16\pi^2)$, with $\Pi=1+yf$. Their identity (43) gives the following useful combination, without a fit to the real-size determinant:

\[
\boxed{
\Delta B(y):=B_a(\sqrt y)-B_p(\sqrt y)
=\pi^2\int_{\mathbb R^3\times S^1}d^4x\,
\left(\frac{yf}{1+yf}\right)^4 k(r,t)D(u),
}
\tag{2}
\]

where direct algebra reduces the boundary-condition difference to

\[
\begin{aligned}
D(u)&=\left[\frac{\cosh u}{\sinh^2u}+\frac1{u^2}-\frac2{u\sinh u}\right]
-\left[\left(\coth u-\frac1u\right)^2-1\right]\\
&=\boxed{\frac1{\cosh u+1}+\frac2u\tanh\frac u2}>0.
\end{aligned}
\tag{3}
\]

The notation $B_\eta(\sqrt y)$ identifies the original size variable. Equation (2) depends on $y$ directly and requires no choice of its square root. The factor entering the measure is

\[
\mathcal D(y)=e^{4\Delta B(y)}.
\tag{4}
\]

For positive real $y$, $k\geq0$ by the source's squared-gradient identity, so $\Delta B(y)\geq0$. This sign on real size is not used as a sign assertion at complex size.

## Holomorphic domain

Let $\Omega=\mathbb C\setminus(-\infty,0]$. Since $f>0$ on real integration coordinates, $1+yf$ has no zero for $y\in\Omega$. For every compact $K\Subset\Omega$ there is a constant $C_K$ such that

\[
\left|\frac{yf}{1+yf}\right|
\leq C_K\min\{f,1\}\qquad(y\in K).
\tag{5}
\]

One way to prove (5) is to minimize $|1+yv|/(1+v)$ over $K$ and the compactified interval $0\leq v\leq\infty$. Its limiting value at infinity is $|y|$, and none of its finite values is zero.

The resulting majorant in (2) is integrable. Near the caloron center, with $s^2=r^2+t^2$ and the time coordinate chosen around zero,

\[
f=O(s^{-2}),\qquad k=O(s^{-2}),\qquad D(u)=\frac32+O(u^2).
\]

Thus the local majorant is $O(s^{-2})d^4x$. At large $r$, uniformly in $t$,

\[
f=\frac2u+O(e^{-u}/u),\qquad
k=\frac1{u^2}+O(e^{-u}/u),\qquad
D(u)=\frac2u+O(e^{-u}).
\tag{6}
\]

The radial majorant consequently decays as $u^{-5}du$. Away from the center and infinity all factors are smooth. Dominated holomorphic integration proves that $\Delta B$ is single-valued and holomorphic on $\Omega$. Therefore

\[
\boxed{\mathcal D\text{ is holomorphic and has no zero on }\Omega.}
\tag{7}
\]

This conclusion concerns the exact displayed one-loop determinant factor, fixed by continuation from its positive-real-size germ. It is not an assumption that a general non-self-adjoint determinant is automatically nonzero.

The limit $\Delta B(y)\to0$ also holds as $y\to0$ within any closed angular sector staying away from the negative axis. In that sector, $|1+yf|\geq c(1+|y|f)$; the bound $C\min\{Mf,1\}$ for $|y|\leq M$ gives the same integrable majorant, and the integrand tends pointwise to zero. The endpoint value in (4) is consequently one. No holomorphic extension through $y=0$ is needed.

For the finite normal derivatives in the actual residue, a stronger small-size estimate is available:

\[
\boxed{\Delta B(y)=\frac y2+O(y^2),\qquad
\mathcal D(y)=1+2y+O(y^2).}
\tag{7a}
\]

The bounds are uniform in closed sectors of the slit plane. Near the four-dimensional center, $f=(\pi^2s^2)^{-1}+O(1)$ and $kD=3/(2\pi^2s^2)+O(1)$. Extending the leading radial term to all of $\mathbb R^4$ gives exactly

\[
3\pi^2\int_0^\infty s\left(\frac y{\pi^2s^2+y}\right)^4ds=\frac y2.
\]

The $O(1)$ numerator correction is bounded by a constant times $|y|^4\int_0^{s_0}s^3(s^2+|y|)^{-4}ds=O(|y|^2)$. Changing $f$ from its leading singular term costs at most a constant times $|y|^4\int_0^{s_0}s^5(s^2+|y|)^{-5}ds=O(|y|^2)$. The exterior of the fixed ball contributes $O(|y|^4)$. Holomorphy and Cauchy estimates give corresponding derivative bounds in a slightly smaller sector. In particular, eight derivatives of $y^6\mathcal D(y)$ remain bounded after subtracting $y^6+2y^7$. The regular-gauge ADHM argument in [the inserted-cycle note](caloron-inserted-cycle.md) uses precisely this estimate to control its zero-size endpoint.

## Inherited deformation

After the Stieltjes crossing of the prescribed upper arc, the center-density cycle of [caloron-hs-contour.md](caloron-hs-contour.md) is

\[
A=-i\pi z,\qquad a=vA,\qquad
y_A(v)=\frac{vA}{2}\frac{\cosh A-\cosh(vA)}{\sinh(vA)},
\qquad0\leq v\leq1.
\tag{8}
\]

During this deformation $A=x+iy_0$ has $0\leq\arg A\leq\pi/4$, $x>0$, and $0\leq y_0\leq\pi/2$. The symbol $y_0$ here is the imaginary part of $A$, distinct from the size variable $y_A(v)$.

For $0<v<1$, an integral identity gives

\[
y_A(v)=\frac{A^2v}{2}\int_v^1
\frac{\sinh(Aw)}{\sinh(Av)}\,dw.
\tag{9}
\]

If $y_0>0$, each $\sinh(Aw)$ lies in the first quadrant. Its argument increases with $w$, since

\[
\frac{d}{dw}\arg\sinh(Aw)
=\frac{y_0\sinh(2xw)-x\sin(2y_0w)}
{\cosh(2xw)-\cos(2y_0w)}>0.
\tag{10}
\]

The strict inequality follows from $\sinh q>q$ and $\sin q\leq q$ for positive arguments in the indicated range. Thus the ratio in (9) has argument between zero and $\pi/2$, while $A^2$ has argument between zero and $\pi/2$. Their product has strictly positive imaginary part. Integrating proves

\[
\operatorname{Im}y_A(v)>0\quad(0\leq v<1),\qquad y_A(1)=0,
\tag{11}
\]

where the $v=0$ limit is $(\cosh A-1)/2$. At the initial crossing $A$ is positive real and the size cycle is nonnegative real; immediately afterward it enters the upper half-plane. The approach to $v=1$ is $y_A(v)=A^2(1-v)/2+O((1-v)^2)$, which stays away from the negative axis. Equations (7) and (11) therefore control the whole inherited deformation, including its limiting endpoint at zero.

At the selected bounce, set

\[
S=\sinh(\pi/2),\qquad A=\frac\pi2(1+i),\qquad
y_*=y_A(0)=\frac{-1+iS}{2}.
\tag{12}
\]

In particular $\mathcal D_*:=\mathcal D(y_*)$ is finite and nonzero. The elementary common factors $(1+2y)^{-4}$ and $(1+y/2)^{-4}$ are also regular and nonzero on this cycle: their only poles lie on the negative real axis. These facts remove an analytic-prefactor condition from the local residue calculation. They do not exclude unrelated singularities in a completed interacting or screened insertion.

## One-dimensional formula

The time integral in (2) can be performed exactly. At fixed $u>0$, set

\[
q=\cosh u,\quad a_u=\frac{2\sinh u}{u},\quad d=ya_u,\quad b=q+d,
\quad I_j(b)=\frac1{2\pi}\int_0^{2\pi}\frac{d\theta}{(b-\cos\theta)^j}.
\]

The inherited branches satisfy

\[
\begin{aligned}
I_1(b)&=(b^2-1)^{-1/2},&
I_2(b)&=b(b^2-1)^{-3/2},\\
I_3(b)&=\frac{2b^2+1}{2(b^2-1)^{5/2}},&
I_4(b)&=\frac{b(2b^2+3)}{2(b^2-1)^{7/2}}.
\end{aligned}
\tag{13}
\]

For $b$ in the upper half-plane the square root is $\sqrt{b-1}\sqrt{b+1}$, with principal roots in each factor. Partial fractions then give

\[
\boxed{
\begin{aligned}
\Delta B(y)&=\frac12\int_0^\infty u^2D(u)\mathcal J(u,y)\,du,\\
\mathcal J(u,y)&=(h^2-1)d^4I_4(b)\\
&\quad+a_u\left[\frac1{\sinh u}-I_1(b)-dI_2(b)-d^2I_3(b)-d^3I_4(b)\right].
\end{aligned}}
\tag{14}
\]

For fixed $y$, the radial integrand of (14) has leading large-$u$ form $16y^4/[u(u+2y)^4]$, with exponentially decaying corrections. Its tail above $U$ is exactly

\[
-\log(1-X)-X-\frac{X^2}{2}-\frac{X^3}{3},\qquad
X=\frac{2y}{U+2y}.
\tag{15}
\]

The [reproduction script](caloron-determinant-continuation.py) checks (3) and the differentiated angular integral exactly, and evaluates (14) using (15) for the leading tail. Increasing the cutoff from $20$ to $40$ to $60$ gives the illustrative values

\[
\Delta B(y_*)\simeq-0.0904752914640+0.6752919874369i,
\qquad
\mathcal D_*\simeq-0.6298988698278+0.2968709996291i.
\tag{16}
\]

These decimal values are not interval-certified and are not used to prove nonvanishing. The analytic argument (5)–(11) supplies that conclusion. The exact rank exponent and the remaining Wick hierarchy are treated in the linked residue note, separately from this rank-independent factor.
