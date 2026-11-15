# KK core momentum growth and decay sector

## Result

The inherited unperturbed scalar multiplier grows on the positive real momentum ray and decays on a clockwise complex sector. Put

\[
A=\frac{\Gamma(1/4)^2}{6\sqrt\pi}=1.23604978486758\ldots.
\tag{1}
\]

For real $\kappa\to+\infty$,

\[
\log|\mathfrak R_0(\kappa)|=A\kappa^{3/2}+o(\kappa^{3/2}).
\tag{2}
\]

For every closed angular subsector of

\[
-\frac\pi2<\arg\kappa<-\frac\pi6,
\tag{3}
\]

the multiplier instead has an exponentially decaying bound. This bound extends uniformly to small complex constant-potential and core-index deformations. Consequently their finite parameter derivatives have the same type of decay. This extension is useful after the first-order projective reduction; it does not justify differentiating the singular raw $q^{-8}$ perturbation as a positive spectral operator.

All statements here concern the canonical scalar connection on the fixed inherited contour. They are not an all-order corrected core theorem or a finite-rank SYM estimate. The connection and its ray normalization are those of [recent-continuation-reference.md](recent-continuation-reference.md).

## Positive determinant and real momentum

[Jia–Rangamani, arXiv:2611.13261v1, Appendix C](https://arxiv.org/html/2611.13261v1#A3) gives

\[
\mathfrak R_0(\kappa)
=-\frac{D(-\kappa^2)+D(e^{i\pi/3}\kappa^2)}
{D(e^{-i\pi/3}\kappa^2)},
\qquad D(E)=\prod_{n\geq0}(1-E/E_n).
\tag{4}
\]

The positive eigenvalues $E_n$ arise from $L=-\partial_x^2+x/4-1/(4x^2)$ with weight $v=1/(4x)$ and the log-free Friedrichs endpoint. The determinant is $\det(1-Ev^{1/2}L^{-1}v^{1/2})$, normalized by $D(0)=1$.

The change $x=t^2$, $f(x)=\sqrt x\,\phi(t)$ identifies the eigenvalue problem exactly with

\[
-\phi''-t^{-1}\phi'+t^4\phi=E\phi,
\qquad \phi(0)\ \text{finite and log-free},
\tag{5}
\]

on $L^2(\mathbb R_+,t\,dt)$. Its leading Weyl count is

\[
N(E)\sim aE^{3/4},\qquad
a=\frac1\pi\int_0^1\sqrt{1-u^4}\,du
=\frac{\Gamma(1/4)^2}{6\pi\sqrt{2\pi}}.
\tag{6}
\]

One may obtain this count by bracketing away from the radial endpoint, applying the ordinary one-dimensional phase-volume estimate there, and bounding the omitted short interval by the radial Bessel kinetic problem. The latter contributes at most $O(\delta E^{3/4})+O(1)$ on $0<t<\delta E^{1/4}$; taking $\delta\to0$ preserves (6). The inverse-square term introduced by $u=\sqrt t\,\phi$ therefore does not alter the leading coefficient.

Integration by parts in the canonical product gives

\[
\log D(z)=-z\int_0^\infty\frac{N(t)}{t(t-z)}\,dt
=A(-z)^{3/4}+o(|z|^{3/4}),
\tag{7}
\]

uniformly in closed sectors away from the positive $z$ axis. The power uses $|\arg(-z)|<\pi$. The constant follows from $A=\pi a/\sin(3\pi/4)$.

For $s>0$, define the positive product

\[
J(s)=\frac{D(-s)}{|D(e^{-i\pi/3}s)|}
=\prod_n\frac{1+s/E_n}{\sqrt{1-s/E_n+(s/E_n)^2}}>1.
\tag{8}
\]

Conjugation of the real spectral determinant makes the second ratio in (4) have modulus one. Hence the exact inequalities

\[
J(\kappa^2)-1\leq|\mathfrak R_0(\kappa)|
\leq J(\kappa^2)+1
\tag{9}
\]

exclude a cancellation of its large real-momentum growth. Equation (7) gives $\log J(s)=As^{3/4}+o(s^{3/4})$, proving (2). With continuous logarithms the dominant complex exponent is $A(1-i)\kappa^{3/2}$.

On the special clockwise ray, (4) instead gives

\[
\mathfrak R_0(e^{-i\pi/3}t)
=-\frac{2\operatorname{Re}D(e^{i\pi/3}t^2)}{D(-t^2)},
\qquad
\boxed{|\mathfrak R_0(e^{-i\pi/3}t)|\leq\frac2{J(t^2)}.}
\tag{10}
\]

Thus this ray has an $e^{-At^{3/2}+o(t^{3/2})}$ upper envelope without a denominator zero. The numerator oscillates and may vanish; a uniform lower bound is not asserted.

## Uniform constant and index family

Consider the analytic canonical family

\[
\psi''+\left[\frac14\left(q+\frac zq+\frac{1-9\eta^2}{q^2}\right)+c\right]\psi=0,
\qquad z=\kappa^2.
\tag{11}
\]

The canonical infinity solutions and their fixed-contour connection are analytic in $c,z,\eta^2$. In particular their multiplier $\mathfrak R(c,\eta,z)$ is even in $\eta$. No origin boundary condition is part of its definition.

A Frobenius Wronskian nevertheless supplies a convenient auxiliary expression. Rotate $q=e^{-i\pi/3}x$, put $x=t^2$, and use the scalar Liouville transformation. The auxiliary equation is

\[
-u''+\left[t^4+b t^2+\frac{\ell^2-1/4}{t^2}\right]u=Eu,
\qquad
E=e^{-i\pi/3}z,\quad b=-4ce^{-2i\pi/3},\quad \ell=3\eta.
\tag{12}
\]

Let $F(E,b,\ell;t)\sim t^{1/2+\ell}$ at zero and let $G(E,b,\ell;t)$ be recessive at positive infinity with unit leading WKB coefficient and no additive phase constant. Define

\[
\mathcal W(E;b,\ell)=\operatorname{Wr}(F,G).
\tag{13}
\]

For $|\ell|<1/2$, the selected Frobenius series is analytic in $\ell$ through zero. This is an analytic exponent family, not the operation of differentiating the Friedrichs operator with respect to $\ell^2$. The Wronskian itself has no $1/\ell$ singularity.

Apply $\operatorname{Wr}(F,\cdot)$ to the exact scalar connection between its three canonical infinity solutions. Discrete rotations of $q$ send $(z,c)$ to $(e^{\pm2i\pi/3}z,e^{\mp2i\pi/3}c)$. Their Frobenius normalizations differ only by fixed powers of that phase. Consequently

\[
|\mathfrak R(c,\eta,z)|
\leq C_\eta\,
\frac{|\mathcal W(E_+;b_+,\ell)|+|\mathcal W(E_-;b_-,\ell)|}
{|\mathcal W(E;b,\ell)|},
\tag{14}
\]

where $E_\pm=e^{\pm2i\pi/3}E$, $b_\pm=e^{\pm4i\pi/3}b$ with corresponding paired signs, and $C_\eta$ is bounded on a fixed small complex $\eta$ disk. Possible fixed phase factors in the exact relation do not affect this bound. Using the $-\ell$ Frobenius solution gives the same canonical multiplier. Evenness in $\eta$ follows directly from (11), so it is retained through the resonant value $\eta=0$.

## Uniform large-energy estimate

Write $S=-E$, with $|\arg S|\leq\pi-\delta$ for a fixed $\delta>0$, and set

\[
p(t)=\sqrt{t^4+bt^2+S},\qquad
I(S,b)=\int_0^\infty\left[p(t)-t^2-\frac b2\right]dt.
\tag{15}
\]

The root has positive real part. For $b$ in a bounded complex disk and large $|S|$, the positive $t$ ray has no zero of $p$. Analytic continuation from positive $S$ gives

\[
I(S,0)=AS^{3/4},\qquad
I(S,b)-I(S,0)=O_b(|S|^{1/4}).
\tag{16}
\]

The second estimate follows by differentiating the convergent, subtracted integral with respect to $b$ and scaling $t$ by $|S|^{1/4}$. Constants are uniform on the stated closed sector and parameter disk.

For completeness, the matching proof of the needed Wronskian estimate can be made without extending WKB to the singular endpoint. Choose $t_m=|S|^{-1/2}\log|S|$. Up to $t_m$, the Frobenius solution is uniformly approximated by

\[
2^\ell\Gamma(1+\ell)S^{-\ell/2}\sqrt t\,
I_\ell(\sqrt S\,t).
\tag{17}
\]

The omitted local terms are $bt^2+t^4$; their Volterra errors tend uniformly to zero on this interval after scaling $v=\sqrt S\,t$. At $t_m$, the Bessel argument has positive real part bounded below by a constant times $\log|S|$, so its growing exponential is uniform for $\ell$ in a compact disk.

On $[t_m,\infty)$, the recessive WKB solution is

\[
p(t)^{-1/2}\exp\left[I(S,b)-\int_0^t p(v)dv\right]
\tag{18}
\]

times $1+o(1)$, uniformly in the parameters. The integrated inverse-square error is $O((|S|^{1/2}t_m)^{-1})=O(1/\log|S|)$; the ordinary WKB error from $p$ tends to zero as well. The positive real part of $p$ gives the usual convergent recessive Volterra kernel. Matching logarithmic derivatives in (17)–(18) therefore gives

\[
\mathcal W(E;b,\ell)
=-\sqrt{\frac2\pi}\,2^\ell\Gamma(1+\ell)
S^{-\ell/2}e^{I(S,b)}[1+o(1)].
\tag{19}
\]

The constant displayed corresponds to unit coefficient $t^{-1}e^{-t^3/3-bt/2}$ for $G$; other fixed canonical normalization factors cancel or stay bounded in (14). Uniformity makes (19) zero-free in the large-energy sectors under consideration and implies

\[
\log|\mathcal W(E;b,\ell)|
=\operatorname{Re}[A(-E)^{3/4}]
+O(|E|^{1/4}+\log|E|).
\tag{20}
\]

## Decaying sector and parameter derivative

Let $\kappa=re^{i\theta}$ with $-\pi/2<\theta<-\pi/6$. In (14) the three spectral arguments avoid the positive axis on each closed subsector. Tracking the powers gives the two relative leading exponents

\[
A(1-i)\kappa^{3/2},\qquad
A(-1-i)\kappa^{3/2}.
\tag{21}
\]

Both have negative real part. Define

\[
d(\theta)=-\sin(3\theta/2)-|\cos(3\theta/2)|>0.
\]

Equations (14) and (20) give the uniform bound

\[
\boxed{
|\mathfrak R(c,\eta,\kappa^2)|
\leq C\exp\left[-A d(\theta)r^{3/2}
+C r^{1/2}+C\log r\right].
}
\tag{22}
\]

Here $c,\eta$ range over fixed sufficiently small complex disks and $\theta$ over a fixed closed subsector. The estimate handles the two analytic index branches through their common canonical multiplier. Cauchy's formula in those disks gives the same exponential type for $\partial_c\mathfrak R$ and the coefficient $[\eta^2]\mathfrak R$. A fixed-radius complex $z$ disk preserves the sector at large $|z|$, and also gives this type of bound for $\partial_z\mathfrak R$. Finite polynomial factors in $z$ do not spoil its integrability against a fixed power of $r$.

Thus the constant/index/momentum derivatives produced by the first-order projective quotient admit an integrable complex-momentum envelope. A source-free continuation from the actual local observable still has to justify using this sector. In particular, real $k$ with $\pi/2<\arg\omega<3\pi/4$ gives $\arg\kappa=-\arg\omega/3\in(-\pi/4,-\pi/6)$, so a closed subwedge lies inside (3) without separately rotating the physical $k$ contour. This observation is about the correlated core variables; it does not provide the missing global Fourier-limit or finite-rank remainder estimate.

## Raw singular deformation and two scales

The original large-real-$\kappa$ equation has outer turning points at $q\sim\kappa$ and an inner Bessel transition at $q\sim\kappa^{-2}$. On the outer scale the leading quartic-momentum perturbation suggests a relative action correction of order $\Gamma\kappa^{-3/2}$. At the inner scale, however, the raw $q^{-8}$ term relative to the unperturbed potential is of order $\Gamma\kappa^{12}$. An outer-only scaling argument cannot determine the complete first variation.

Likewise, the raw insertion cannot simply differentiate the positive determinant in (4): its rotated $x^{-8}$ perturbation has divergent matrix elements on the $\Gamma=0$ Friedrichs functions, which behave as $\sqrt x$. The diagonal Green function behaves as $x\log x$, so the corresponding trace contains $\int_0 x^{-7}|\log x|dx$. The finite inherited contour variation in [kk-core-first-variation.md](kk-core-first-variation.md) is a different operation.

The projective reduction resolves this obstruction for the formal connection by replacing the raw singular insertion with the analytic constant/index/momentum derivatives controlled in (22). It does not construct a finite-$\Gamma$ positive spectral family or remove the need for a controlled corrected interior theory.
