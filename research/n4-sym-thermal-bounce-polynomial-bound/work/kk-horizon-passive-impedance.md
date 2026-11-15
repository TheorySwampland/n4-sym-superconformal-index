# Passive horizon impedance on the central ray

The actual incoming horizon solution induces an exact passive Robin condition on the central ray. At $\omega=e^{i\pi/4}W$, $k=e^{-i\pi/4}K$, with $W>0$ and $K\ge0$, let $h$ be the incoming solution, continued clockwise below the physical horizon without winding another singular point. Set

\[
c=e^{-i\pi/4},\qquad U(x)=x h(cx),\qquad
p_c(x)=\frac{1+x^4}{x}.
\]

For every

\[
d\ge r_t:=\left(\frac{K^2}{K^2+W^2}\right)^{1/4},\qquad d>0,
\tag{1}
\]

the continued solution has $U(d)\ne0$, and its actual Robin impedance obeys

\[
\boxed{\operatorname{Re}z_d>0,\qquad
z_d=p_c(d)\frac{U'(d)}{U(d)}.}
\tag{2}
\]

Consequently, for every real $a>0$,

\[
|z_d+a|\ge a,\qquad
\left|\frac{z_d-a}{z_d+a}\right|<1.
\tag{3}
\]

No upper bound for $|z_d|$ is needed. This is a condition on the physical horizon column, obtained by an exact complex-contour energy identity. It is not inferred from an algebraic error estimate for the whole incoming solution. Its use in the exact reflection-odd response is given in [kk-horizon-current-bound.md](kk-horizon-current-bound.md).

## Ground transform and contour

Start from the actual classical $m^2=-3$ radial equation, in the convention of [kk-central-ray-connection.md](kk-central-ray-connection.md):

\[
\bigl((r^5-r)h_r\bigr)_r+
\left(\frac{\omega^2r^5}{r^4-1}-k^2r+3r^3\right)h=0.
\tag{4}
\]

The ground transform $g=rh$ gives

\[
-(p_g g_r)_r+V_g g=0,
\qquad p_g=\frac{r^4-1}{r},
\]

\[
V_g=r^{-3}+\frac{k^2}{r}-\frac{\omega^2r^3}{r^4-1}.
\tag{5}
\]

Introduce the exact coordinate

\[
\eta=\frac14\log\frac{r^2-1}{r^2+1},\qquad
\frac{d\eta}{dr}=\frac1{p_g}.
\tag{6}
\]

The transformed equation is

\[
-g_{\eta\eta}+Q(r)g=0,
\qquad
Q=1-r^{-4}+k^2(r^2-r^{-2})-\omega^2r^2.
\tag{7}
\]

For a chosen central endpoint $r=cd$, set

\[
\alpha=\frac12\arctan(d^{-2})\in(0,\pi/4)
\]

and use the horizontal contour

\[
\eta=t-i\alpha,\qquad -\infty<t\le0.
\tag{8}
\]

Writing $\rho=e^{4t}$ and $q=r^2$ gives

\[
q=\frac{1+\rho e^{-4i\alpha}}{1-\rho e^{-4i\alpha}},
\qquad q(0)=-i\cot(2\alpha)=-id^2.
\tag{9}
\]

For finite $t<0$, write $q=a-ib$; both $a$ and $b$ are strictly positive. The continuous square root then stays in $-\pi/4<\arg r<0$. The contour starts at $r=1$ with $\arg(r-1)=-4\alpha\in(-\pi,0)$ and ends at $cd$. It is therefore homotopic to the inherited continuation below the physical horizon within the fourth-quadrant wedge, and meets no other horizon or the origin. The normalization of $h$ is transported; it is not reset on this contour.

The modulus satisfies

\[
|q|^2=
\frac{1+2\rho\cos(4\alpha)+\rho^2}
{1-2\rho\cos(4\alpha)+\rho^2}.
\tag{10}
\]

It varies monotonically from $1$ to $d^4$: it increases for $d>1$, decreases for $d<1$, and is constant for $d=1$. In particular,

\[
|q|^2\ge\min(1,d^4).
\tag{11}
\]

## Dissipative identity

At the specified frequency and momentum angles, (7) becomes

\[
Q=1-q^{-2}-i\left[(K^2+W^2)q-\frac{K^2}{q}\right].
\tag{12}
\]

Its imaginary part on (8) is explicitly

\[
\boxed{
\operatorname{Im}Q
=-a\left[W^2+K^2\left(1-|q|^{-2}\right)
+\frac{2b}{|q|^4}\right].}
\tag{13}
\]

If $d\ge1$, every term in the bracket is nonnegative and the bracket is positive. If $r_t\le d<1$, equations (1) and (11) imply

\[
W^2+K^2(1-|q|^{-2})
\ge W^2+K^2(1-d^{-4})\ge0.
\tag{14}
\]

The last term in (13) is positive for finite $t$. Hence $\operatorname{Im}Q<0$ for every finite interior point of the contour in the entire range (1), including the endpoint choice $d=r_t>0$.

The incoming solution has the local behavior

\[
g\sim C(r-1)^{-i\omega/4}
\sim\widetilde C e^{-i\omega\eta}.
\tag{15}
\]

Since $\operatorname{Re}(-i\omega)=W/\sqrt2>0$, it decays as $t\to-\infty$, and $g_t\overline g\to0$. Define

\[
J(t)=\operatorname{Im}(g_t\overline g).
\]

Equation (7) gives the exact identity

\[
J'(t)=\operatorname{Im}Q\,|g|^2,
\qquad
J(t)=\int_{-\infty}^t\operatorname{Im}Q\,|g|^2d\tau<0.
\tag{16}
\]

The integral converges at the horizon by (15). The strict inequality also proves that $g$ has no zero on this contour: a zero would make $J$ vanish at that point.

At the central endpoint,

\[
\frac{d\eta}{dx}=\frac{ix}{1+x^4}=\frac i{p_c(x)},
\qquad g_t=-ip_c(d)g_x.
\tag{17}
\]

Since $g(cx)=cU(x)$, the constant $c$ cancels in the logarithmic derivative. Equations (16)–(17) yield

\[
\operatorname{Re}z_d
=\frac{-J(0)}{|g(cd)|^2}
=\frac{\displaystyle\int_{-\infty}^0
[-\operatorname{Im}Q(t)]|g(t)|^2dt}{|g(cd)|^2}>0.
\tag{18}
\]

This proves (2). Equation (3) is the elementary identity

\[
|z_d+a|^2-|z_d-a|^2=4a\operatorname{Re}z_d>0.
\]

The argument does not determine the sign of $\operatorname{Im}z_d$, and it need not do so for the passive reflection bound.

## Unit-arc form

For $d=1$, the contour (8) is the unit quarter-arc $r=e^{-i\theta}$, $0<\theta\le\pi/4$. Equation (5) simplifies to

\[
-(p_\theta g_\theta)_\theta+q_\theta g=0,
\qquad p_\theta=2\sin(2\theta),
\]

\[
q_\theta=\sin(2\theta)-K^2-\frac{W^2}{2}
-i\left[\cos(2\theta)+\frac{W^2}{2}\cot(2\theta)\right].
\tag{19}
\]

The principal coefficient is real positive and the displayed imaginary potential is strictly negative. Thus

\[
\operatorname{Re}z_1
=\frac{\displaystyle\int_0^{\pi/4}
\left[\cos(2\theta)+\frac{W^2}{2}\cot(2\theta)\right]
|g(\theta)|^2d\theta}{|g(\pi/4)|^2}>0,
\qquad z_1=2\frac{U'(1)}{U(1)}.
\tag{20}
\]

This elementary arc version already supplies an exact passive input at $x=1$. The coordinate (6) is what permits the stronger inward endpoint $d=r_t$.

## Positive outer transfer

On the central ray, the same ground-transformed physical solution satisfies

\[
-(p_c U')'+q_c U=0,
\qquad
q_c(x)=\frac{K^2}{x}+\frac{W^2x^3}{1+x^4}-x^{-3}.
\tag{21}
\]

The potential is nonnegative on $x\ge d$ whenever

\[
K^2d^2+\frac{W^2d^6}{1+d^4}\ge1,
\tag{22}
\]

because $x^3q_c(x)$ is increasing. For $K=sW$ and the inward passive endpoint $d=r_t(s)$, condition (22) is exactly

\[
\boxed{
W^2\ge\frac{1+2s^2}{2s^3\sqrt{1+s^2}}.}
\tag{23}
\]

It is a uniform large-frequency threshold on any compact positive $s$ interval. Thus the actual passive Robin datum can be fed directly into a positive outer central transfer problem starting at $r_t(s)$, without traversing the origin or identifying an exponentially small Stokes entry.

The transfer coefficients and the reflection-odd response require their own normalization, provided in [kk-horizon-current-bound.md](kk-horizon-current-bound.md). Sharp outer-barrier growth is separate from the exact cone proved here. In particular, (18) is not an asymptotic approximation to the full physical Green function, and it does not independently isolate a one-bounce transseries sector.

## Scope and calculation record

This proof is classical and uses the exact mass $-3$. It covers the wall itself, all $W>0$, and all $K\ge0$ with the endpoints (1); the positive outer-transfer condition (23) is additional. The full first-order higher-derivative operator is not substituted into this dissipative identity. Nor does the wall identity alone establish a uniform complex-neighborhood bound for frequency derivatives. Those extensions require an additional argument preserving the relevant cone or an equivalent analytic estimate.

The ground-transformed potential (12), its imaginary part (13), and the threshold (23) were simplified with SymPy through `uv run --no-project --with sympy python`; all three algebraic residuals were zero. The contour, current and zero-exclusion arguments above are analytic. No origin-monodromy identity or numerical matching was used.
