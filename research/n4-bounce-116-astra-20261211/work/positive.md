# Off-diagonal sign and a finite-rank dispersive moment

Under the same fixed-rank unitary vacuum and crossing inputs as in [the diagonal calculation](diagonal.md#vacuum-input), the following paper argument gives

* $\mathcal H\le0$ for Euclidean conjugate cross ratios and also for independent real $0<z,\bar z<1$,
* a positive representation by iterated one-dimensional integrals,
* the unexpanded $B_1$ moment, with an explicit correction for any threshold scalar. This supplies the input used for the detailed spin estimate in [the earlier vacuum calculation](vacuum.md).

The change of variables and initial single-variable Cauchy argument use [Ferragatta and van Rees, (7), (9), (13) and Appendix B.1](https://arxiv.org/html/2609.20924). We use a different prefactor suited to the dynamical function of this supermultiplet. The positive transition, its invariant measure and the endpoint argument below avoid needing a two-dimensional distributional kernel prescription. These are vacuum statements. The thermal projection is separate.

## Domain and one-dimensional integral

Write $f=\mathcal H=F-F^0$ with $u=z\bar z$, $v=(1-z)(1-\bar z)$ in the [stress multiplet convention](diagonal.md). The long part is
$$
 F=(z\bar z)^{-4}\sum_{\alpha,\beta} b_{\alpha\beta}
                    y(z)^\alpha y(\bar z)^\beta,\qquad
 y(z)=\frac{1-\sqrt{1-z}}{1+\sqrt{1-z}} .
 \tag{1}
$$
Here $\alpha,\beta\ge3$, $\alpha-\beta\in2\mathbb Z$, $b_{\alpha\beta}=b_{\beta\alpha}\ge0$. Indeed the ordinary shifted block has dimension $\Delta+4$, spin $J$ even, $\Delta\ge J+2$, and the symmetric radial pair only has even descendant levels and even spins. At level $n$ the plane weights have modulus at most $J+n$. The two radial exponents are the half-sum and half-difference of energy and plane weight. The free comparison has integer exponents. All statements concern the unexpanded spectrum.

Set
$$
 X=(\sqrt v+\sqrt u)^2,\quad Y=(\sqrt v-\sqrt u)^2,\qquad
 h(X,Y)=-(X-Y)^2 f(u,v)=-16 u v f(u,v).
 \tag{2}
$$
We use $X\ge1$ real and $Y<X$ real first, continuing in $Y$ on the plane cut at $[X,\infty)$. The roots are
$$
 z,\bar z=\frac{1-\sqrt X\sqrt Y\ \pm\sqrt{X-1}\sqrt{Y-1}}2 .
$$
With $\Re\sqrt Y\ge0$, both real parts are at most $1/2$ since $|\Re\sqrt{Y-1}|\le\Re\sqrt Y$. Thus the radial series converges, allowing the log determinations continued from Euclidean conjugate roots. Exchanging the two roots is harmless by symmetry. In particular the negative-real coalescence at $Y=1<X$ is regular. One may factor each symmetric pair of radial monomials into a power of the product $y(z)y(\bar z)$ and ordinary integer powers of the roots. The product has a holomorphic nonvanishing logarithmic argument away from $Y=X$ on the chosen $\sqrt Y$ chart. Across the choice at $Y=0$ the full difference agrees by $u,v$ crossing, as in the cited single-variable argument.

At $Y=X$ the bound $\alpha,\beta\ge3$ gives $f=O_X(|X-Y|^{-2})$ at fixed rank since $u=(\sqrt X-\sqrt Y)^2/4$. At complex infinity $|z|,|\bar z|\asymp_X |Y|^{1/2}$ and $1-|y(z)|,1-|y(\bar z)|\gtrsim_X |Y|^{-1/4}$. The diagonal positive sum grows at most as $(1-|y|)^{-8}$ by [the ordinary diagonal comparison](diagonal.md#vacuum-input). Hence $f=O_{N,X}(|Y|^{-2})$. These bounds allow Cauchy integration of $h(X,Y)/\sqrt{X-Y}$, with neither an inner nor an outer arc contribution. No rank-uniform Regge estimate has been inserted.

For $U>X\ge1$ let $d(U,X)$ denote $(U-X)^2$ times the $s$-channel double discontinuity of $f$ at
$$
 u=(\sqrt U-\sqrt X)^2/4,\qquad v=(\sqrt U+\sqrt X)^2/4 .
$$
It is an ordinary interior function here. More explicitly set
$$
 A(T)=\operatorname{arcosh}\sqrt T,\quad
 a=\tanh^2\frac{A(U)-A(X)}2,\quad
 b=\tanh^2\frac{A(U)+A(X)}2,\quad
 V=(1-a)(1-b)=\frac4{(\sqrt U+\sqrt X)^2}.
$$
The negative-real roots sent by $z\mapsto z/(z-1)$ become $a,b\in[0,1)$. We have
$$
 \begin{aligned}
 h(U,X)&=-16 a b V^2 f(a,b),\\
 d(U,X)&=\frac{16 V^2}{(ab)^3}
   \sum_{\alpha,\beta} b_{\alpha\beta}
   [1-\cos\pi(\alpha+\beta)]\,y(a)^\alpha y(b)^\beta\ge0 .
 \end{aligned}
 \tag{3}
$$
In the first line $f(a,b)$ means the two ordinary root arguments. For the physical value of $f$ the negative roots carry opposite arguments, which cancel since $\alpha-\beta$ is even. On the two banks of the $Y$ cut **both** roots carry the same sign of argument. This follows by continuing across $Y=X$, or by the change of square roots in [Ferragatta–van Rees (9)](https://arxiv.org/html/2609.20924). The real part multiplies each monomial by $\cos\pi(\alpha+\beta)$. The free comparison disappears in $d$. The prefactor follows from $ab=u/v$ and $V=1/v$.

The real part of $h(X,U+i0)$ is therefore $h(U,X)+d(U,X)$. On the upper bank $1/\sqrt{X-U-i0}=i/\sqrt{U-X}$. With $l=X-Y>0$ Cauchy's formula gives
$$
 \boxed{\displaystyle
 h(X,Y)=\int_0^\infty P_l(s)\,[h(X+s,X)+d(X+s,X)]\,ds,\qquad
 P_l(s)=\frac{\sqrt l}{\pi\sqrt s(s+l)}.}
 \tag{4}
$$
This is a probability kernel. The sign of the source in (4) uses the minus sign in (2).

## Vanishing at large real arguments

At fixed rank $h(U,X),d(U,X)$ are bounded for $U>X\ge1$ and $h(U,X)$ tends to zero uniformly as $U\to\infty$. To prove it, bound both by a constant times $ab V^2(F(a,b)+F^0(a,b))$ when one transformed root is small. Compact $U$ presents no problem by (1). For large $U$ we have $b\to1$ and $V\to0$ uniformly.

Fix $0<\delta<1/4$. When $a\ge\delta$, crossing bounds $f(a,b)$ by $O_{N,\delta}(V^{-1})$ from (1) in the crossed channel. For $F^0$ use the positive identical real polarization projection of [the vacuum input](diagonal.md#vacuum-input). On $0<a,b<1$ the long subsector is positive and bounded by the full reflected sum, also for independent real roots by the positive plane-weight expansion. Its factor is $(ab)^2 s(a,b)/c$, with $s$ the projected Ward polynomial. For control as $a\to1$ one only needs $V^2 F^0(a,b)$ bounded, not necessarily vanishing. In fact this **unit exchange** need not vanish for the individual functions. It cancels in $h$, which is already bounded here by crossing of the difference. For $d$ a bound by a fixed-rank constant suffices in the iteration. To verify this bound without requiring uniform nonvanishing of a chosen polarization at all $a$, observe that the $b=1$ polynomial is the projection of
$$
 \tau_R\,[1-(1+\sigma_R-\tau_R)a+\sigma_R a^2]
$$
in standard R-ratios. The projection of $\tau_R$ and $\tau_R^2$ on identical unit real components is one and the projection of $\tau_R\sigma_R$ is $\operatorname{tr} S^4\le1$ for the real polarization matrix with $\operatorname{tr} S^2=1$. Hence $s(a,1)=1-a(1-a)\operatorname{tr} S^4\ge3/4$. The free rational answer times $V^2$ has boundary value $(ab)^2$ at $b=1$ from the crossed identity. This proves the needed bound on this region.

For $a\le\delta$, positivity and $\alpha\ge3$ imply $aF(a,b)\le\delta F(\delta,b)$ and likewise for $F^0$, since $y(a)/a$ increases. At fixed $\delta$ the preceding argument gives
$$
 \limsup_{b\uparrow1} (1-\delta)^2(1-b)^2
             [F(\delta,b)+F^0(\delta,b)]\le C c
$$
with $C$ independent of $\delta$, by crossed-channel cancellation in $f$. The contribution at $a\le\delta$ to the limsup of the bound for either $h$ or $d$ is therefore $O(c\delta)$. Letting $\delta$ tend to zero proves the assertions needed below: $h$ tends to zero uniformly and $d$ is bounded. For $d$ one need not claim uniform decay when both $a,b\to1$.

## Positive iteration

Start with $X_0=X$, $s_0=l>0$ and take independent $t_i$ of density $P_1$. Put $s_i=s_{i-1}t_i$ and $X_i=X_{i-1}+s_i$. Then $X_i\to\infty$ almost surely. Indeed $\log t$ has a symmetric, nondegenerate law with exponential tails. The partial sums of this centered finite-variance random walk are almost surely unbounded above, for instance by the law of the iterated logarithm. Thus arbitrarily many $s_i$ exceed $s_0$. Iterating (4), using bounded convergence for the last $h$ and monotone convergence for $d$, proves
$$
 \boxed{\displaystyle h(X,Y)=\mathbb E\sum_{i\ge1} d(X_i,X_{i-1})\ge0 .}
 \tag{5}
$$
For Euclidean roots $X=(|z|+|1-z|)^2\ge1$, proving $f\le0$. The first line of (3) gives $f(a,b)\le0$ for independent positive $a,b<1$, since every ordered pair arises by choosing $A(U),A(X)$ as the sum and difference of the two inverse hyperbolic tangents. A nonzero non-even weight makes (5) strictly positive throughout. This argument does not give the lower supergravity bound away from the real diagonal.

## An exact entrance measure

There is an explicit normalization of (5) at $Y\uparrow X$. For fixed $X\ge1$ write
$$
 d_X(x,s)=d(X+x+s,X+x),\qquad
 Q_X(x,s)=h(X+x+s,X+x)+d_X(x,s).
$$
For the transition $(x,s)\mapsto(x+s,t)$ with density $P_s(t)\,dt$, (5) says that $Q_X$ is the expected total of the sources starting with the present state. The measure
$$
 \mu(dx\,ds)=\frac{2}{\pi^2}\frac{dx\,ds}{s\sqrt{x(x+s)}}\qquad (x,s>0)
 \tag{6}
$$
is invariant. Indeed
$$
 \int_0^x\frac{dr}{r\sqrt{(x-r)x}}\,
             \frac{\sqrt r}{\pi\sqrt s(r+s)}
   =\frac1{s\sqrt{x(x+s)}} .
$$
The mass of edges crossing any fixed level $\epsilon>0$, $x<\epsilon\le x+s$, is one. With $y=x+s$, $z=x/y$ it is $(2/\pi^2)\int_0^1[-\log z]/[\sqrt z(1-z)]\,dz=1$.

For rigor the reverse transition from $(x,s)$ goes to $(x-r,r)$ with density
$$
 \frac{\sqrt{s(x+s)}}{\pi(r+s)\sqrt{r(x-r)}}\,dr,\qquad 0<r<x.
$$
Equivalently $1/(x-r)-1/x$ is $[1/x-1/(x+s)]$ times a fresh random variable with density $P_1$. Thus the reverse path reaches $x<\epsilon$ almost surely, by the same random-walk argument in inverse coordinates. Integrate the total expected source starting at a crossing edge against (6). Each later edge with $x\ge\epsilon$ occurs with intensity $\mu$ restricted to that region. Indeed reverse each finite sequence of transitions by the displayed density and sum the disjoint events of first crossing $\epsilon$ in reverse. By nonnegativity this proves
$$
 \int_{x<\epsilon\le x+s} Q_X\,d\mu
 =\int_{x<\epsilon\le x+s} d_X\,d\mu+
   \int_{x\ge\epsilon} d_X\,d\mu .
 \tag{7}
$$
This use of a crossing section avoids subtracting two infinite integrals of an invariant measure.

On the crossing section scale both coordinates by $\epsilon$ to a fixed probability measure. At fixed rank $d_X$ tends to zero at the corner and $h$ has a finite corner limit $h_0(X)$. This follows termwise from (3) on compact $a,b<1$ after extracting the powers three, using positivity to dominate by an interior radial majorant. Surviving zero-excess exponents have zero phase. Bounded convergence on the two section integrals and monotone convergence on the last term give
$$
 \boxed{\displaystyle h_0(X)=\frac{2}{\pi^2}
 \int_0^\infty\!\!\int_0^\infty
 \frac{d(X+x+s,X+x)}{s\sqrt{x(x+s)}}\,ds\,dx .}
 \tag{8}
$$

## The spin-sensitive moment

At $X=1$, both transformed roots go to zero at the corner. Only the scalar at superprimary dimension two survives, hence $h_0(1)=16(1/3-p_{2,0})$ by the free normalization of [the diagonal calculation](diagonal.md#contour-identity-and-endpoint). This includes the threshold coefficient if present. In (8) use negative roots $-a,-b$ with $a,b>0$ here, so $u'=ab$, $v'=(1+a)(1+b)$,
$$
 x=(\sqrt{v'}-\sqrt{u'})^2-1,\qquad
 s=4\sqrt{u'v'},\qquad \sqrt{x(x+s)}=|a-b| .
$$
The Jacobian from $(u',v')$ to $(x,s)$ has absolute value $2(v'-u')/\sqrt{u'v'}$. The map from $(a,b)$ to $(u',v')$ has Jacobian $|a-b|$ and covers twice. Using $d=s^2\operatorname{dDisc}_s f$ gives
$$
 \int_0^\infty\!\!\int_0^\infty
 (1+a+b)\operatorname{dDisc}_s f(-a,-b)\,da\,db
       =2\pi^2(1/3-p_{2,0}).
 \tag{9}
$$
Here the double discontinuity is the **open** positive spectral contribution. The endpoint term is already on the right. In particular in the block normalization of [the spin calculation](vacuum.md#a-positive-shell-estimate),
$$
 \boxed{\displaystyle
 \sum_{\Delta>J+2,J} p_{\Delta,J}\sin^2\!\frac{\pi(\Delta-J)}2
 \int_0^\infty\!\!\int_0^\infty
 \frac{1+a+b}{a^4 b^4}G_{\Delta+4,J}(-a,-b)\,da\,db
       =\pi^2(1/3-p_{2,0}).}
$$
Terms at any exact higher-spin threshold have zero interior phase and no scalar corner term. The integrand before summation is nonnegative in the opposite-argument convention. Thus the interchange is by Tonelli, and the positive shell estimate in the earlier note now follows at **unexpanded finite rank**. This establishes the relevant moment without postulating a bound on a planar Regge intercept. It makes no assertion about interchanging a planar limit with this identity.
