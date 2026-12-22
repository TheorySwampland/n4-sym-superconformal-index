# A displaced singularity and sharp width in the first-order Maxwell model

We treat **exactly the same model** as [the scale bound](scale.md), with real $\gamma>0$. All frequencies are governed by its specified second-order coefficients. This continuation of the first-order equation is an auxiliary choice and does not include the unknown higher terms of the physical string problem.

Put
$$
 a=\frac{1+i}{4},\quad k_0=\frac{2\sqrt2}{\pi},\quad
 c_0=\frac{265}{8},\quad A_4=\frac{2600}{16},\quad
 A_8=\frac{9081}{16},\quad A_{12}=\frac{5951}{16},
$$
$$
 D(v)=1+\gamma(c_0-A_4 v^4-A_8 v^8-A_{12}v^{12}),\qquad
 R_\gamma=k_0\int_0^{v_*}\frac{\sqrt{D(v)}}{1+v^4}\,dv ,
 \tag{1}
$$
where $v_*$ is the unique positive zero of $D$. Let $d_\gamma=(1-R_\gamma)/2$, and let $W_\gamma$ be the supremum of admissible tube widths in [the question](../input/problem.md#common-continuation-domain-and-proposition) for this one model response, at this value of $\gamma$.

**Result.** For sufficiently small positive $\gamma$ there is a singularity on the prescribed incident continuation at
$$
 z_\gamma=\tfrac i2+2aR_\gamma=z_b-(1+i)d_\gamma,\qquad
 C_\gamma(z)=\frac{i\pi^2}{6(z-z_\gamma)^3}
                       +O_\gamma(|z-z_\gamma|^{-7/3}).
 \tag{2}
$$
The estimate holds on approach along the inward diagonal and on discs with sufficiently small relative radius about that approach. The rest of the function need not be meromorphic. The **maximal width** has the sharp leading asymptotic
$$
 \boxed{\displaystyle
 W_\gamma\sim d_\gamma\sim
 \frac{\sqrt2}{6\pi}\,{\rm B}(3/4,1/2)
                   (A_{12}\gamma)^{1/4}.}
 \tag{3}
$$
Thus this model is regular at the old point itself for every sufficiently small positive $\gamma$, with a nearby displaced singularity. For $\gamma=\zeta(3)/(8\lambda^{3/2})$ the width is asymptotic to a positive constant times $\lambda^{-3/8}$.

## Liouville coordinate and normalization

Use $u=q^2$ and the integrating factors $a_\gamma(u),b_\gamma(u)$ of [the exterior model, (3)–(4)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/exterior-resolvent-bound.md#a-fixed-temperature-operator-family). In this paragraph only these two letters with an argument denote Sturm–Liouville coefficients. Define
$$
 x=\frac1\pi\int_0^q \frac{\sqrt{1+\gamma c(s^2)}}{1-s^4}\,ds,\qquad
 p=(a_\gamma b_\gamma)^{1/4}
    = e^{\gamma P(u)/2} (1+\gamma c(u))^{1/4} u^{-1/4}.
$$
Here $c$ is the polynomial in [(1) of the scale analysis](scale.md#equation-and-claim) and $P(0)=0$, $P'(u)=-5u(2340-19450u^2+8493u^4)/72$. For $\nu_{\rm freq}=2\pi w$, $\Psi=pB$ obeys
$$
 -\Psi_{xx}+V_\gamma(x)\Psi=\nu_{\rm freq}^2\Psi,\qquad
 V_\gamma=p_{xx}/p .
$$
At zero $p$ is a constant times $x^{-1/2}(1+O(x^4))$. Hence $V_\gamma=3/(4x^2)+O(x^2)$. If $\mathcal N$ denotes the regular coefficient of $u$ in the frequency solution with source one, the first-channel wave response is $\pi^2\mathcal N/(1+\gamma c_0)$ up to a real contact polynomial. This follows from $u=\pi^2 x^2/(1+\gamma c_0)+O(x^6)$ and the $u\log u$ term.

With $A=\pi^3/12$, the thermal density of this model is $4\pi A\,\Im(\mathcal N/(1+\gamma c_0))/\sinh(\nu_{\rm freq}/2)$ by [the trace normalization](reciprocal.md#trace-normalization) applied to the exact coefficients as in [the scale analysis](scale.md#equation-and-claim). Equivalently the causal kernel of the wave problem satisfies at separated positive time
$$
 -i[C_\gamma(t+i/2)-C_\gamma(t-i/2)]
             =-\frac{\pi^2}{3}\mathcal R^{\rm w}_\gamma(t).
 \tag{4}
$$
Indeed the Fourier transform of the bracket with $-i$ is $-2i\sinh(\nu_{\rm freq}/2) f_\gamma(\nu_{\rm freq})$. The causal wave response minus its time reverse has transform $2i$ times the imaginary part of the frequency solution. The incoming real-frequency solution is the boundary value of the retarded one by the positive exterior operator, including at zero by the regular source there. The wave response is tempered, for example by the polynomial exterior resolvent bound with inverse powers of the imaginary shift in [the exterior analysis](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/exterior-resolvent-bound.md). Equivalently the retarded inverse of the nonnegative spatial operator with the two fixed source lifts has at most polynomial growth on translates of compact tests, by the $L^2$ sine bound. No zero-frequency subtraction affects (4).

Thus at positive real $t$ the holomorphic wave germ from [the separated response theorem](front.md#analyticity-of-a-separated-wave-response) carries the physical strip across its upper edge. Explicitly in $0<\Im t<1$ one uses
$$
 C_\gamma(t+i/2)=C_\gamma(t-i/2)-i\pi^2\mathcal R^{\rm w}_\gamma(t)/3 .
 \tag{5}
$$
Equality of the distributional edge values in (4) gives the gluing, by the one-variable edge-of-the-wedge theorem, or by taking sufficiently many local primitives to get continuous boundary values. The second strip term is regular throughout the region used below.

## A disc and its first boundary point

On $x=aX$, $q=e^{i\pi/4}v$, one has
$$
 X=k_0\int_0^v\frac{\sqrt{D(w)}}{1+w^4}\,dw .
$$
The inverse $v(X)$ has nonnegative Taylor coefficients at zero, by the equation $v'=(1+v^4)/(k_0\sqrt{D(v)})$. The first positive real obstruction is $X=R_\gamma$, a simple zero of $D$ in the direct coordinate. The inverse has a convergent Puiseux expansion
$$
 v=v_*-c_*(R_\gamma-X)^{2/3}+O_\gamma((R_\gamma-X)^{4/3}),
 \qquad c_*>0 .
$$
The positivity theorem for power series gives radius $R_\gamma$. Neither a zero of $D$ nor a root of $1+v^4$ is reached inside this disc. This follows from the squared differential equation for the former, and uniqueness of the analytic differential equation at an equilibrium for the latter, since $D=1$ there.

There is also no further zero of $v$ in the open disc. If $v(X_0)=0$ there, the squared equation and uniqueness give $v(X_0+z)=\pm v(z)$ locally and hence throughout the intersection of the two discs. The solutions satisfy $v(iz)=i v(z)$, so at the four points $X_*=i^j R_\gamma$ on the circle the same Puiseux obstruction occurs. Choose one with $|X_*-X_0|<R_\gamma$, possible for every such nonzero $X_0$ by the projection on the closest of the four rays. The identity would continue the inverse across $X_*$. This contradiction proves the assertion.

It follows that $V_\gamma$ is holomorphic off zero throughout the open disc in $X$ and that at the incident end $p$ is a nonzero multiple of
$$
 (R_\gamma-X)^{1/6}\big(1+O_\gamma((R_\gamma-X)^{2/3})\big).
$$
Consequently the scaled potential for $b=aR_\gamma$ satisfies
$$
 b^2 V_\gamma(bY)=-\frac5{36(1-Y)^2}
                       +O_\gamma(|1-Y|^{-4/3}).
$$
The hypotheses of [the first-return theorem](front.md#endpoint-hypothesis) hold with $\nu=1/3$ and $\alpha=2/3$. The incident germ is connected to real positive time by straight segments inside $|t|<2|b|$, staying in $\Re t>0$. Formula (5) and that theorem give (2) because $\cos(\pi/3)=1/2$.

For small $\gamma$ we will have $R_\gamma<1$ and $R_\gamma\to1$. If a tube of width greater than $d_\gamma$ existed, the intersection of its upper retarded part with $\Re t>0$, $|t|<2|b|$ would be convex and connected to the positive seed. It includes the last part of the incident radial approach to $2b$. The extension would be bounded at that point, contradicting (2). Hence $W_\gamma\le d_\gamma$ once the asserted size is checked.

## A square in the inner optical plane

Define
$$
 \eta=(A_{12}\gamma)^{1/4},\quad \delta=k_0\eta/3,\qquad
 w=v^{-3}/\eta,\quad P_0=(1-X)/\delta .
$$
Here $w$ is now an inner spatial variable. For positive fixed $w>1$, as $\eta\downarrow0$ the direct map $w\mapsto P_0$ tends to
$$
 H(w)=w+\int_w^\infty(1-\sqrt{1-s^{-4}})\,ds,\qquad
 L:=H(1)=\frac12{\rm B}(3/4,1/2).
 \tag{6}
$$
The endpoint also satisfies $(1-R_\gamma)/\delta\to L$. For a proof write $1-X$ as the classical tail from $v$ to infinity plus the integral of $(1-\sqrt{D})/(1+v^4)$ up to $v$, both with factor $k_0$. After rescaling, the first term divided by $\delta$ is $\int_0^w(1+(\eta s)^{4/3})^{-1}ds$. The second is
$$
 \int_w^\infty
 \frac{1-\sqrt{1+\gamma c_0
    -(A_4/A_{12})\eta^{8/3}s^{-4/3}
    -(A_8/A_{12})\eta^{4/3}s^{-8/3}-s^{-4}}}
 {1+(\eta s)^{4/3}}\,ds .
$$
At the endpoint the lower limit $w_*=v_*^{-3}/\eta$ tends to one. By rationalizing, the constant change $\gamma c_0$ has integral cost $O(\eta^3)$. The other terms have an integrable majorant on $s\ge1/2$. Dominated convergence proves both formulas. An integration by parts gives $L=2\int_1^\infty s^{-4}/\sqrt{1-s^{-4}}\,ds$ and the beta integral. This proves the second equivalence in (3).

The normalization $H(w)-w\to0$ and $H'(w)=\sqrt{1-w^{-4}}$ define $H$ on $|w|>1$. It maps this exterior conformally onto the exterior of the square with vertices $L,iL,-L,-iL$. Indeed $H(iw)=iH(w)$ and on $w=e^{i\theta}$, $0<\theta<\pi/2$, its tangential derivative has argument $3\pi/4$ and magnitude $\sqrt{2\sin(2\theta)}$. The other sides follow by rotation and the boundary is simple. The argument principle on large truncated annuli gives the claim, with one preimage of each exterior point and none of an interior point.

Write $P_0=p+iq_0$. The inverse on $p+q_0>L$ continues across the open first side and to the **whole** strip
$$
                    |p-q_0|<L .
 \tag{7}
$$
For $p+q_0<L$ use $1/\overline{H^{-1}(L(1+i)-i\overline{P_0})}$ by Schwarz reflection. Along the open side the inverse derivative is finite and nonzero. Throughout (7) this inverse avoids zero, infinity and the four critical points $w^4=1$. In particular the center $P_0=0$ is regular on the incoming branch.

For every fixed compact subrectangle of (7) the actual inverse converges there to this determination, with a holomorphic inverse on a neighborhood for all sufficiently small $\eta$. Here and below take rectangles in the coordinates $p+q_0,p-q_0$. To justify this assertion, the direct differential is
$$
 \frac{dP_0}{dw}=
 \frac{\sqrt{1+\gamma c_0
    -(A_4/A_{12})\eta^{8/3}w^{-4/3}
    -(A_8/A_{12})\eta^{4/3}w^{-8/3}-w^{-4}}}
 {1+(\eta w)^{4/3}} .
 \tag{8}
$$
On the limit inverse image of a slightly larger rectangle its powers and square root have consistent analytic branches. This also follows directly on the rectangle by using the nonzero limit inverse $w(P_0)$ and taking logarithms there. The reciprocal of (8) is a holomorphic differential equation on a neighborhood of the resulting compact graph, converging with its derivative to the limiting one. The inverse at a positive real $P_0>L$ converges by (6). One may first transport this initial value within the exterior, for instance to $M(1+i)$ with $M>L+2$ following a path with $p>L+1$ from a sufficiently large real starting point. This transport is within $|X|<R_\gamma$ at small $\eta$. It agrees with the branch at zero of $v(X)$. Uniform convergence over the larger rectangle now follows by ordinary local continuation on finitely many overlapping discs. More explicitly, integrate along straight segments from a base point in the rectangle. Uniform continuous dependence on the initial value and the vector field holds over their bounded lengths since the limit graph stays a positive distance from the excluded points. Nearby segments agree by the same bounds on the homotopy between them and local uniqueness. This constructs a single branch on the rectangle. The recovered potential is holomorphic there, since the factors of its formula have no zero or pole on these compact graphs for small $\eta$.

## A tube all the way through the old point

We prove $W_\gamma\ge (1-\epsilon)L\delta/2$ for every fixed $0<\epsilon<1$ and sufficiently small $\gamma$. All widths here are in $z$ units. Put $t=z-i/2$, $X=t/(2a)$. In the upper retarded part of this tube the scaled coordinate $P_0$ obeys
$$
 |p-q_0|<(1-\epsilon)L,\qquad p+q_0>-(1-\epsilon)L ,
 \tag{9}
$$
since $z-z_b=-(1+i)\delta P_0/2$. Apart from a fixed bounded region of $P_0$, the points have $|X|<R_\gamma$. Indeed $0<\Im t$ implies $\delta(p+q_0)<1$, and
$$
 |X|^2=1-\delta[(p+q_0)+(p-q_0)]
        +\delta^2[(p+q_0)^2+(p-q_0)^2]/2 .
$$
For $p+q_0$ large enough the linear decrease beats $1-R_\gamma^2\sim2L\delta$. Straight characteristics suffice in this outer disc.

There is a reason to bend the characteristics in the remaining region. Holomorphy of the potential at the final spatial argument alone does not ensure that a straight chord stays on its regular part. Choose a fixed large $M$ with the preceding outer estimate valid for $p+q_0\ge M$, and work on a bounded rectangle with $p+q_0$ between $-2L$ and $3M$, $|p-q_0|<(1-\epsilon/2)L$. Use (7)–(8) on a slightly larger rectangle and also on the bounded continuation of that rectangle in the positive $1+i$ direction as needed below. Its potential agrees with the disc branch on the overlap, which is convex in $P_0$ and contains points like $M(1+i)$.

Choose a small fixed $\kappa>0$ and a real smooth $g$ on $[0,1]$, equal to $u$ near the first end for $u\le\kappa$ and to $u-1$ at the second for $u\ge1-\kappa$, supported near these ends, $|g|\le 2\kappa$ and $|g'|\le C$. Use the optical path
$$
 \Gamma_X(u)=a\big[Xu+(1+i-X)g(u)\big].
 \tag{10}
$$
This choice has the same slope $a(1+i)$ at each end. For $X=1+O(\delta)$ the real parts of the divided differences after division by $a$ are $1+O(\delta)$, uniformly positive. With $0\le v\le u\le1$, put $D_1=1-(u-v)$.

* For $D_1\ge\kappa$ the real part of the forward difference divided by $a$ is between zero and $1-\kappa+O(\delta)$, and its imaginary part has size at most $4\kappa+O(\delta)$. Choosing $\kappa$ small first puts this difference strictly in the outer disc.
* For $0\le D_1\le\kappa$ the difference divided by $a$ is exactly $X-(1+i)D_1$. The new scaled point is $P_0+(1+i)D_1/\delta$. While its coordinate sum is bounded it lies on the rectangle continued in the indicated direction. When the sum is large enough the outer disc estimate applies again, since $\delta$ times that sum is at most $2\kappa+O(\delta)<1$.

These facts allow the slight extension of both affine ends needed in [(1) of the wave analyticity proof](front.md#analyticity-of-a-separated-wave-response). For each fixed small $\delta$ the extension can be arbitrarily short. At $P_0=M(1+i)$ one may turn on the second term of (10) from zero within the outer disc. For $D_1\le\kappa$ the forward difference then has a decrement $[(1-s)X+s(1+i)]D_1$ for $0\le s\le1$, strictly decreasing the modulus for small $\kappa$. The first bullet is unchanged. Thus this continuation is the same germ as the one in the outer disc. Holomorphic dependence in (10), (1)–(3) of [the analytic wave argument](front.md#analyticity-of-a-separated-wave-response), and agreement on the connected overlap give a single analytic retarded kernel covering (9) in the required tube. The pure imaginary end slope $a(1+i)$ is harmless here. Its divided differences after division by $a$ still have positive real part, and the regular part at the input has an ordinary convergent power series.

Finally use (5) and gluing along the real retarded interval. This proves the lower bound and hence (3). In particular the inward approach used to detect (2) and the path used for the lower bound have a common incident germ.

The calculation isolates a mechanism for displacement within a specific completion of the first-order coefficients. Near the critical turning point $\gamma v^{12}$ has order one. Higher terms there cannot be estimated by the smallness of $\gamma$ alone. Neither this sharp width nor the nature of the turning point has therefore been obtained for the exact correlator of [#116](../input/problem.md).
