# Local momentum cycle for the scalar bounce

## Result and limitation

The decaying core momentum ray $\arg\kappa=-\pi/3$ has a concrete relation to the physical real-momentum contour. In the published frequency reconstruction wedge, choose $\pi/2<\arg\omega<3\pi/4$ and keep physical $k\geq0$. The inherited cube root then puts $\kappa=k\omega^{-1/3}$ inside the core decay sector. Its core moment can be rotated to $-\pi/3$ without a boundary contribution at infinity.

There is also an exact exterior result: for the classical dimension-three scalar, the corresponding rotation of the finite physical momentum contour crosses no retarded poles. The radial energy identity below proves this for the entire coupled frequency/momentum family needed to follow the prescribed upper time arc. Thus finite exterior poles do not force an extra residue cycle here.

The noncompact passage remains separate. The core approximation has not been proved uniform over the whole rotated momentum contour, and the large-frequency remainder has not been controlled up to the relevant Stokes boundary. The pole theorem and the core moment identity do not justify replacing the full local correlator by the integrated core asymptotic.

## Exact spatial pole cone

Consider the uncorrected neutral black brane and the actual $\Delta=3$ scalar, in standard Lorentzian retarded convention. Its radial equation is

\[
(r^5 f\varphi')'
+\left(\frac{\omega^2r}{f}-k^2r+3r^3\right)\varphi=0,
\qquad f=1-(r_h/r)^4.
\tag{1}
\]

This is the exterior equation used in [Afkhami-Jeddi et al., arXiv:2510.21673v3, equations (4)–(5)](https://arxiv.org/html/2510.21673v3#S2), specialized to $m^2=-3$. A pole of the renormalized retarded response at fixed $\omega$ requires a nonzero solution that is ingoing at the horizon and normalizable at the boundary:

\[
\varphi\sim a_h(r-r_h)^{-i\omega/(4r_h)},
\qquad \varphi=O(r^{-3})\quad(r\to\infty).
\tag{2}
\]

Let $\operatorname{Im}\omega>0$. All terms in the following integration are finite and the radial boundary term vanishes. Multiplying (1) by $\bar\varphi$ gives

\[
\boxed{k^2=a_\varphi\omega^2-b_\varphi,}
\tag{3}
\]

where

\[
a_\varphi=
\frac{\int_{r_h}^\infty r f^{-1}|\varphi|^2dr}
{\int_{r_h}^\infty r|\varphi|^2dr}>1,
\qquad
b_\varphi=
\frac{\int_{r_h}^\infty[r^5f|\varphi'|^2-3r^3|\varphi|^2]dr}
{\int_{r_h}^\infty r|\varphi|^2dr}>0.
\tag{4}
\]

The positivity in the second quotient is not an assumption about a negative mass. Set $u=r^3\varphi$. A single integration by parts gives

\[
\int_{r_h}^\infty[r^5f|\varphi'|^2-3r^3|\varphi|^2]dr
=\int_{r_h}^\infty
\left[r^{-1}f|u'|^2+9r_h^4r^{-7}|u|^2\right]dr>0.
\tag{5}
\]

Its boundary term $-3r^{-2}f|u|^2$ vanishes at both endpoints. At the horizon, the incoming solution has a positive real Frobenius exponent when $\operatorname{Im}\omega>0$, which also makes the integrals in (4) finite.

Write $\phi=\arg\omega\in(0,\pi)$. Equation (3) yields the following cone restriction on poles with $\operatorname{Re}k>0$:

* If $0<\phi<\pi/2$, then $\operatorname{Im}k^2>0$, so there is no pole in the fourth $k$ quadrant.
* If $\phi=\pi/2$, then $k^2<0$, so poles can only lie on the imaginary $k$ axis.
* If $\pi/2<\phi<\pi$, subtracting the positive number $b_\varphi$ shifts $a_\varphi\omega^2$ to the left in the lower half-plane. Hence every pole with positive real part obeys

\[
\boxed{-\frac\pi2<\arg k<\phi-\pi.}
\tag{6}
\]

The non-strict version suffices for the contour argument. No location of individual screening or quasinormal branches is required.

For positive real $\omega$, the separate horizon-flux identity is

\[
\boxed{
\operatorname{Im}(k^2)\int_{r_h}^{\infty}r|\varphi|^2dr
=\omega r_h^3|a_h|^2>0.
}
\tag{7}
\]

The individual real energy integrals in (4) need not converge on this boundary of the frequency domain, so (7) is obtained by taking the imaginary part with a horizon cutoff, not by applying (3) termwise at real frequency. The advanced condition reverses the flux sign and is not covered by the same clockwise rotation.

## The coupled contour

Choose the cube root by continuous continuation from positive real $\omega$. Keeping $\kappa$ on $e^{-i\pi/3}\mathbb R_+$ means

\[
\arg k=\frac{\phi-\pi}{3}.
\tag{8}
\]

For $\phi>\pi/2$, this angle lies strictly above the entire pole cone (6), since

\[
\frac{\phi-\pi}{3}-(\phi-\pi)
=\frac23(\pi-\phi)>0.
\tag{9}
\]

For $\phi\leq\pi/2$ it lies in the pole-free fourth quadrant. Thus, at every fixed frequency in the upper half-plane, the finite positive-real $k$ segment can be rotated clockwise to the angle (8) without crossing a retarded pole. Varying $\phi$ while retaining (8) also stays in this pole-free joint domain.

The exact exterior response is a ratio of radial connection coefficients. In the upper frequency half-plane the incoming solution is uniquely selected; its finite-parameter dependence is analytic. Turning points of a WKB spectral curve are not singularities of this exact radial boundary problem. The cone theorem therefore rules out the finite denominator zeros relevant to this deformation; it does not invoke a momentum-independent geodesic approximation.

This result applies to the classical two-derivative operator (1). It is not automatically a pole theorem for the truncated eight-derivative equation, an all-order string completion, or exact finite-rank SYM.

## Core moment in the reconstruction wedge

Use the classical reconstruction wedge $\pi/4<\phi<3\pi/4$ recorded in [recent-continuation-reference.md](recent-continuation-reference.md). For its subwedge $\pi/2<\phi<3\pi/4$, physical real $k$ gives

\[
\arg\kappa=-\phi/3\in(-\pi/4,-\pi/6).
\tag{10}
\]

This lies strictly inside the decay sector proved in [kk-core-decay-sector.md](kk-core-decay-sector.md). The global multiplier is entire in $\kappa^2$, as established in [kk-core-momentum-bound.md](kk-core-momentum-bound.md). Therefore, for the multiplier and for the regular parameter derivatives covered by that sectorial theorem, Cauchy's theorem and the decaying large circular arc give

\[
\boxed{
\int_{0}^{e^{-i\phi/3}\infty}\kappa^2\mathcal F(\kappa)\,d\kappa
=\int_{0}^{e^{-i\pi/3}\infty}\kappa^2\mathcal F(\kappa)\,d\kappa
=-\int_0^\infty t^2\mathcal F(e^{-i\pi/3}t)\,dt.
}
\tag{11}
\]

The last minus sign is the full Jacobian $e^{-i\pi}$, including both the radial measure and the contour orientation. It is not an arbitrary prescription for making a divergent real-ray integral finite. The left side is already convergent in the frequency subwedge with physical spatial momentum.

In horizon units, the change of variables also gives the exact core-model identity

\[
\int_0^\infty k^2\mathcal F(k\omega^{-1/3})\,dk
=\omega\int_{0}^{e^{-i\pi/3}\infty}\kappa^2\mathcal F(\kappa)\,d\kappa.
\tag{12}
\]

For example, inserting the normalized one-bounce term from [kk-boundary-resonance.md](kk-boundary-resonance.md) into the radial spatial Fourier measure $dk\,k^2/(2\pi^2)$ formally gives

\[
\widehat G_{R,\rm bounce}^{\rm local}(\omega)
\sim\frac{i\pi}{8}\,\omega^3e^{i\omega t_b}
\int_{0}^{e^{-i\pi/3}\infty}\kappa^2\mathfrak R_0(\kappa)\,d\kappa.
\tag{13}
\]

Equation (12) is an identity for the specified entire core function. The asymptotic replacement in (13) is conditional on uniform exterior matching and tail control; the core decay theorem alone does not prove that replacement.

## Tracking the prescribed time arc

Let $\theta=3\pi s/4$, $r_b=1/\sqrt2$, and

\[
t_\gamma(s)=-i\beta r_be^{i\theta},\qquad
t_b=\frac\beta2(1+i),\qquad
\delta t(s)=t_\gamma(s)-t_b.
\]

For $0\leq s<1$, the difference of the two unit-circle points gives the exact argument

\[
\boxed{\arg\delta t(s)=\frac\theta2-\frac{5\pi}{8}.}
\tag{14}
\]

The prescribed approach to the bounce therefore has limiting direction $\arg\delta t=-\pi/4$. A fixed second-quadrant frequency ray would not make $e^{-i\omega\delta t}$ decay all the way along this approach.

An explicit varying-frequency choice stays inside the reconstruction wedge for every $s<1$:

\[
\boxed{
\phi(s)=\frac\pi4+\frac{3\pi}{10}(1-s),
\qquad
\arg k(s)=\frac{\phi(s)-\pi}{3},
\qquad \arg\kappa=-\frac\pi3.
}
\tag{15}
\]

It begins at $\phi(0)=11\pi/20$, where the physical real-$k$ core ray in (10) is already decaying. Along the entire path,

\[
\arg(\omega\delta t)
=-\frac{3\pi}{40}(1-s)<0,
\tag{16}
\]

so the one-bounce Laplace factor decays. The momentum angle runs from $-3\pi/20$ toward $-\pi/4$, always above the pole cone. No finite exterior pole crosses this coupled cycle, and no frequency Stokes wall is crossed before the endpoint.

The angular Laplace margin in (16) tends to zero as $s\to1$. A fixed positive margin can instead be retained by choosing $\phi=-\arg\delta t-\varepsilon$, but then the path eventually crosses the lower reconstruction wall $\phi=\pi/4$. Finite-pole exclusion does not by itself prescribe the transseries Stokes transformation at that wall. One must retain either the shrinking-margin uniformity problem in (15) or the appropriate Stokes bookkeeping; neither can be discarded.

The retarded commutator leg avoids a separate thermal-kernel complication. In the convention of the boundary-resonance note, its positive-real-time germ is $G_R^{\rm an}(t)=-i[G^>(t)-G^<(t)]$. Translation invariance gives $G^<(t)=G^>(-t)$. Therefore on the inherited branch

\[
G^\gamma(\tau_b)-G(-\tau_b)
=iG_R^{\rm an}(t_b),\qquad \tau_b=it_b,
\tag{17}
\]

with the physical comparison at $-\tau_b$ retained. The step function is not continued; the positive-time analytic germ is. Directly rotating a Wightman frequency representation with a Bose denominator would additionally require its Matsubara residues. Equation (17) states why that denominator is not part of this retarded one-bounce contour argument.

## What the noncompact passage still needs

Pole exclusion gives exact finite-contour identities. For example, at fixed $\omega$ let $\vartheta=(\phi-\pi)/3$ and $F_\omega(k)=\partial_\omega^5G_R(\omega,k)$, with derivatives taken at fixed $k$. At any finite $K$,

\[
\int_0^K k^2F_\omega(k)dk
-\int_0^{Ke^{i\vartheta}}k^2F_\omega(k)dk
=-\int_{\mathrm{arc}(K,\vartheta)}k^2F_\omega(k)dk.
\tag{18}
\]

The arc runs clockwise from $K$ to $Ke^{i\vartheta}$. There is no residue term. Sufficient sectorial ultraviolet decay would make its limit vanish; five frequency derivatives remove the polynomial frequency dependence in the leading $\Delta=3$ ultraviolet momentum terms. This note has not established the required uniform large-$k$ bound on that arc, nor its joint version as $|\omega|\to\infty$. Frequency-polynomial ambiguities in a retarded finite-part definition are contact distributions at $t=0$ and do not change its positive-time analytic germ.

For the desired local bounce coefficient there is a further nonuniform limit: compact-$\kappa$ core matching does not control the regions $|\kappa|\to\infty$ with $|\omega|$, including the crossover to $k/\omega=O(1)$. The whole exact exterior response, its subtraction convention, and its error relative to the one-bounce term must be estimated there. The same issue applies to the formal first eight-derivative variation. The convergent core moment and the absence of finite pole crossings identify a viable relative cycle; they do not establish the interchange of its unbounded momentum integral with the high-frequency limit or the exact finite-rank continuation.
