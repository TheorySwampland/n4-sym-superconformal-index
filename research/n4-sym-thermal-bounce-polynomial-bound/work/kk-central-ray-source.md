# Positive source on the central radial ray

At the limiting frequency and momentum angles, the actual classical scalar equation becomes a real positive Sturm–Liouville problem on the ray between the physical and clockwise complex horizons. Its origin-regular solution has a strictly positive boundary source, with an explicit lower bound and a positive Fredholm determinant representation. This provides a full-radial denominator that cannot vanish, rather than dividing by a possibly vanishing compact-cycle factor.

The origin-regular solution is not the physical incoming horizon solution. Positivity of its source does not identify the isolated bounce contribution or supply the missing estimate of its numerator. The exact use of this source in the full connection is recorded in [kk-central-ray-connection.md](kk-central-ray-connection.md).

## Exact rotation of the physical scalar

Use horizon units and the actual Lorentzian equation

\[
(r^5f\phi')'+\left(\frac{\Omega^2r}{f}-k^2r+3r^3\right)\phi=0,
\qquad f=1-r^{-4}.
\tag{1}
\]

At the canonical wall choose

\[
\Omega=e^{i\pi/4}W,\qquad k=e^{-i\pi/4}K,\qquad
r=e^{-i\pi/4}x,\qquad W,K\geq0.
\]

Writing $\psi(x)=\phi(e^{-i\pi/4}x)$ gives exactly

\[
\boxed{\mathcal L_{W,K}\psi
=-[x(1+x^4)\psi']'
+\left[K^2x+\frac{W^2x^5}{1+x^4}-3x^3\right]\psi=0,
\quad 0<x<\infty.}
\tag{2}
\]

There is no horizon on this ray. Its origin is the same logarithmic regular singular point, and its far endpoint is the AdS boundary. The physical scalar mass $-3$ has not been replaced by a positive model mass.

Let $f_{W,K}(0)=1$ denote the log-free regular solution. Define its boundary source

\[
a(W,K)=\lim_{x\to\infty}x f_{W,K}(x).
\tag{3}
\]

The subleading normalizable and logarithmic terms do not affect this limit. In the original radial variable, the source coefficient is $e^{-i\pi/4}a(W,K)$.

## Positive ground transform

Put $P=x(1+x^4)$, $\chi=(1+x^4)^{-1/4}$, and $\mathcal L_0=-(P\partial_x)'-3x^3$. Direct differentiation gives

\[
\boxed{\frac{\mathcal L_0\chi}{\chi}
=\frac{x^3}{1+x^4}>0.}
\tag{4}
\]

For a regular-at-zero, normalizable-at-infinity test function $\psi=\chi g$, the boundary terms vanish and

\[
\int_0^\infty(P|\psi'|^2-3x^3|\psi|^2)dx
=\int_0^\infty x\sqrt{1+x^4}|g'|^2dx
+\int_0^\infty\frac{x^3}{(1+x^4)^{3/2}}|g|^2dx>0
\tag{5}
\]

for nonzero $\psi$. The extra $W,K$ terms in (2) are nonnegative. In particular there is no regular normalizable zero mode for these real nonnegative parameters.

For the normalized regular solution, the same transform gives

\[
(p g')'=U_{W,K}g,\qquad p=x\sqrt{1+x^4},
\]

\[
U_{W,K}=\frac{x^3}{(1+x^4)^{3/2}}
+\frac{K^2x}{\sqrt{1+x^4}}
+\frac{W^2x^5}{(1+x^4)^{3/2}}\geq0,
\qquad g(0)=1,\quad (pg')(0)=0.
\tag{6}
\]

Its Volterra kernel is positive. Thus $g$ is increasing, stays positive, and increases pointwise when either squared parameter increases.

## Explicit source bound

The zero-parameter regular solution is

\[
f_{0,0}(x)={}_2F_1\left(\frac14,\frac34;1;-x^4\right),
\qquad
a_0=\frac{\sqrt\pi}{\Gamma(3/4)^2}.
\tag{7}
\]

Its Euler integral is positive. The standard connection at infinity, or rescaling the same integral, gives the coefficient $a_0$ in (7). Monotonicity of the positive Volterra equation therefore gives

\[
\boxed{a(W,K)\geq a_0>1.}
\tag{8}
\]

For an explicit upper bound, observe

\[
G_\chi(t)=\int_t^\infty\frac{dx}{p(x)}
=\frac12\operatorname{arsinh}(t^{-2}).
\]

The Volterra equation and Gronwall's inequality give
$g(\infty)\leq\exp[\int_0^\infty U_{W,K}(t)G_\chi(t)dt]$.
The three convergent integrals are

\[
\begin{aligned}
\int\frac{t^3G_\chi(t)}{(1+t^4)^{3/2}}dt&=\frac14\log2,\\
\int\frac{tG_\chi(t)}{\sqrt{1+t^4}}dt&=\frac{\pi^2}{16},\\
\int\frac{t^5G_\chi(t)}{(1+t^4)^{3/2}}dt&=\frac{\pi(\pi-2)}{16},
\end{aligned}
\tag{9}
\]

with limits zero to infinity. For example, set $t^2=\sinh y$, so $\operatorname{arsinh}(t^{-2})=\log\coth(y/2)$. The second integral becomes one quarter of $\int_0^\infty\log\coth(y/2)dy=\pi^2/4$. For the third, subtract its $\operatorname{sech}^2y$ part, whose integral against that logarithm is $\pi/2$. The first follows by integrating $(1-\operatorname{sech}y)'\log\coth(y/2)$ and then setting $v=\cosh y$.

Since $x\chi(x)\to1$, these estimates prove

\[
\boxed{a_0\leq a(W,K)
\leq2^{1/4}\exp\left[\frac{\pi^2}{16}K^2
+\frac{\pi(\pi-2)}{16}W^2\right].}
\tag{10}
\]

This upper bound is deliberately coarse. The important exact conclusion here is positivity and absence of zeros on the full real $(W,K)$ quadrant, not a sharp high-frequency growth rate.

## Positive determinant representation

On $L^2(\mathbb R_+,x\,dx)$, let

\[
H_0=x^{-1}\mathcal L_0,
\qquad b(x)=\frac{x^4}{1+x^4}\in[0,1],
\tag{11}
\]

with the log-free origin and normalizable far-end boundary conditions. Its inverse is positive and trace class. One direct way to see the trace assertion is to use the zero-parameter regular solution $f_0$ and reduction of order. The Green diagonal for $\mathcal L_0$ is

\[
G_0(x,x)=f_0(x)^2\int_x^\infty\frac{dt}{P(t)f_0(t)^2}.
\tag{12}
\]

The positive ground transform gives $\chi\leq f_0\leq a_0\chi$, so

\[
\operatorname{Tr}H_0^{-1}
=\int_0^\infty xG_0(x,x)dx
\leq a_0^2\frac{\pi^2}{16}<\infty.
\tag{13}
\]

The same argument bounds $\operatorname{Tr}(H_0^{-1}b)$ by $a_0^2\pi(\pi-2)/16$. To construct the inverse without assuming a gap, use the full positive kernel

\[
G_0(x,y)=\int_0^\infty\frac{dt}{P(t)f_0(t)^2}
[f_0(x)\mathbf1_{x<t}][f_0(y)\mathbf1_{y<t}].
\tag{13a}
\]

This is an integral of positive rank-one operators on $L^2(x\,dx)$, whose total trace is precisely (13). It defines a bounded trace-class operator and solves the inverse equation on compact test functions with the stated endpoint conditions. Closure identifies it with the inverse of $H_0$. In particular $H_0\geq16/(a_0^2\pi^2)>0$, and zero is not an accumulation point of its spectrum. This is a gap of the auxiliary central radial operator, not an assumed thermal SYM screening gap.

Define the positive trace-class pencil

\[
T(W,K)=H_0^{-1/2}[K^2+W^2b]H_0^{-1/2}.
\]

Then

\[
\boxed{\frac{a(W,K)}{a_0}=\det(1+T(W,K)).}
\tag{14}
\]

This identity can be obtained without an unnormalized singular-endpoint determinant formula. Along a scalar interpolation of the added potential, Lagrange's identity gives the derivative of $\log a$ as the trace of the corresponding resolvent times that potential. The Fredholm determinant has exactly the same derivative and both sides equal one at zero interpolation. The regular and normalizable endpoint asymptotics make the boundary terms finite, and the trace-class bound permits the limit from finite intervals.

The determinant also defines the analytic continuation in the squared parameters. For nonnegative real parameters it is positive, and $0\leq b\leq1$ implies

\[
\det(1+K^2H_0^{-1})
\leq\frac{a(W,K)}{a_0}
\leq\det(1+(K^2+W^2)H_0^{-1}).
\tag{15}
\]

This is a full-radial positive comparison. It is different from the quartic core determinant and does not assert that their respective Stokes formulas are interchangeable.

## Complex neighborhood of the wall

The zero-free conclusion extends across the reconstruction wall, not just along its real central equation. Keep the same radial ray and set

\[
\Omega=e^{i(\pi/4+\delta)}W,\qquad
k=e^{i(-\pi/4+\delta/3)}K.
\tag{15a}
\]

The central differential operator now has added potential $K^2e^{2i\delta/3}x+W^2e^{2i\delta}x^5/(1+x^4)$. Its trace-class pencil is

\[
T_\delta=K^2e^{2i\delta/3}H_0^{-1}
+W^2e^{2i\delta}H_0^{-1/2}bH_0^{-1/2}.
\tag{15b}
\]

For $|\delta|<\pi/4$, $\operatorname{Re}T_\delta\geq0$. Thus $1+T_\delta$ is invertible with inverse norm at most one. More quantitatively, writing $T_\delta=A+iB$ with self-adjoint $A,B$ and $A\geq0$ gives

\[
1+T_\delta=(1+A)^{1/2}(1+iC)(1+A)^{1/2},
\qquad C=(1+A)^{-1/2}B(1+A)^{-1/2}.
\]

The trace-class self-adjoint $C$ has $|\det(1+iC)|=\prod_j\sqrt{1+c_j^2}\geq1$. Analytic continuation of (14) therefore proves

\[
\boxed{|a_\delta(W,K)|
\geq a\!\left(W\sqrt{\cos(2\delta)},
K\sqrt{\cos(2\delta/3)}\right)
\geq a_0.}
\tag{15c}
\]

In particular, for $|\delta|\leq\delta_0<\pi/4$, one can further lower-bound the first term by $a(W\sqrt{\cos(2\delta_0)},K\sqrt{\cos(2\delta_0)})$. This estimate is exact for all $W,K\geq0$ and has no large-frequency loss. It controls the central Frobenius source and its inverse; it does not control the distinct numerator in the physical incoming response.

## Classical length of the central problem

For a fixed ratio $K=sW$, the positive added potential has Liouville length

\[
\mathcal H(s)=\int_0^\infty
\frac{\sqrt{s^2+(1+s^2)x^4}}{1+x^4}dx.
\tag{16}
\]

Differentiation, followed by $x=r_t(s)u$, gives

\[
\mathcal H'(s)=\sqrt2\ell\,r_t(s),\qquad
\mathcal H(0)=\frac\pi{2\sqrt2}.
\]

Together with [the canonical action gap](kk-canonical-action-gap.md), this proves the exact relation

\[
\boxed{\mathcal H(s)=\frac{\pi/2+\mathcal D(s)}{\sqrt2}.}
\tag{17}
\]

Thus the positive central action contains precisely the same suppressive gap as the two candidate bounce actions. The central spectral length at $W=0$ is $\int_0^\infty dx/\sqrt{1+x^4}=\sqrt2\ell$. Equation (17) is an exact integral identity. The subsequent [uniform action estimate](kk-central-source-action-bound.md) proves two-sided bounds with this exact exponential and a polynomial loss, for all correlated limits. It also controls fixed derivatives of the normalized inverse source. A precise asymptotic prefactor and the physical connection numerator remain separate.

## Remaining connection problem

The central reflection exchanges the physical horizon with the clockwise complex horizon, while preserving the real equation (2). In a real central boundary basis, the regular source $a(W,K)$ can therefore be used in exact Wronskian decompositions of the incoming response. This avoids separate inverse factors of the unit-modulus compact cycle. The boundary logarithm contributes a calculable contact polynomial when converting to the usual radial basis; it must be retained consistently.

Neither the positive source nor the exact Wronskian decomposition says that its remainder is solely the selected one-bounce term. One must still identify and estimate the appropriate open connection numerator, distinguish the transport-free contribution, and control its high-frequency derivatives. The exact finite-rank correlator and all-order string completion remain outside this classical comparison.

The operator rotation, positive ground transform and source constants are checked by [kk-central-ray-source.py](kk-central-ray-source.py). The comparison and determinant arguments above supply their analytic scope; the script is not a test of the missing Stokes numerator.
