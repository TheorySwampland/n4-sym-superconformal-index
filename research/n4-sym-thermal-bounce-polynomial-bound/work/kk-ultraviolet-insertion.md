# Ultraviolet coefficient of the completed probe insertion

The full eight-derivative scalar kernel has a simple leading large-momentum coefficient. At fixed physical temperature, its first correction is fifteen times the classical stress contribution, multiplied by $\gamma$. This follows directly from the radial insertion and its temperature conversion; no value is fitted to a thermodynamic or bounce coefficient.

The calculation identifies the coefficient needed in the ultraviolet end of the momentum-contour argument. A uniform remainder for the exact exterior problem is a separate estimate. No large-momentum expansion is continued to the bounce solely from this coefficient.

## Source and radial convention

Use physical horizon radius $r_h$, $F=r^2[1-(r_h/r)^4]$, and Euclidean momentum $p^2=k^2+\omega_E^2$. In the pure-AdS ultraviolet approximation, the unit-source dimension-three solution is

\[
K_0(r)=p r^{-2}K_1(p/r),\qquad K_0(r)\sim r^{-1}\quad(r\to\infty).
\tag{1}
\]

Here $K_\nu$ denotes the modified Bessel function. The scalar action normalization is $\kappa_3=\pi^2/4$, as fixed in [kk-scalar-background.md](kk-scalar-background.md).

The complete functions in [kk-lower-kernel.md](kk-lower-kernel.md) begin as

\[
a_r=-75w+O(w^2),\quad a_t=75w+O(w^2),\quad
a_x=O(w^2),\quad a_0=O(w^2),\qquad w=(r_h/r)^4.
\tag{2}
\]

Thus the coefficient at order $\gamma r_h^4p^{-2}$ is entirely fixed by the first two terms in (2). The direct lower-derivative functions and quartic spatial term start at higher inverse-momentum order. The first black-brane correction to the leading solution also carries another $r_h^4$; it cannot change this leading coefficient.

## Exact Bessel moment

The classical blackening correction to the quadratic source coefficient is

\[
\delta\mathcal Q_{\rm cl}
=\kappa_3r_h^4\int_0^\infty dz\,z
\left[-(\partial_zK_0)^2+\omega_E^2K_0^2\right],
\qquad z=1/r.
\tag{3}
\]

At this ultraviolet order the positive real Euclidean radial integral is extended to infinity in the AdS model. Equation (3) computes the formal leading coefficient; estimating the effect of the actual horizon and the radial remainder requires an exterior argument.

Put $x=pz$. Then $K_0=x^2K_1(x)/p$ and

\[
\partial_zK_0=xK_1(x)-x^2K_0(x).
\]

The two dimensionless moments are

\[
\boxed{I_r=\int_0^\infty x[xK_1(x)-x^2K_0(x)]^2dx=\frac25,
\qquad I_t=\int_0^\infty x^5K_1(x)^2dx=\frac85.}
\tag{4}
\]

For completeness, the Schwinger representation of each $K_\nu$ and the change of variables from its two positive parameters to their sum and ratio give

\[
\int_0^\infty x^{\mu-1}K_\nu(x)^2dx
=\frac{2^{\mu-3}\Gamma(\mu/2+\nu)\Gamma(\mu/2-\nu)\Gamma(\mu/2)^2}{\Gamma(\mu)}
\tag{5}
\]

for $\operatorname{Re}\mu>2|\operatorname{Re}\nu|$. The needed values are $\int x^3K_1^2=2/3$, $\int x^3K_0^2=1/3$, $\int x^5K_0^2=16/15$ and $\int x^5K_1^2=8/5$. Since $K_0'=-K_1$, integration by parts gives $\int x^4K_1K_0=2/3$. Their combination proves (4), with vanishing endpoint terms.

Consequently

\[
\delta\mathcal Q_{\rm cl}
=\frac{2\kappa_3r_h^4}{5}\frac{3\omega_E^2-k^2}{(k^2+\omega_E^2)^2}.
\tag{6}
\]

The connected Euclidean correlator is minus the quadratic on-shell coefficient in the convention $\log Z=-I_{\rm ren}$. Therefore the leading classical stress term is

\[
\boxed{G_{E,\rm stress}^{(0)}
=\frac{\pi^2r_h^4}{10}\frac{k^2-3\omega_E^2}{(k^2+\omega_E^2)^2}.}
\tag{7}
\]

## Fixed horizon and fixed temperature

The two terms in (2) make the first-order insertion exactly $75\gamma$ times (3) at this inverse-momentum order. At fixed $r_h$, the coefficient in (7) is thus multiplied by $1+75\gamma$.

The observable instead holds $T$ fixed. Write $r_0=\pi T$ and use the already calculated $r_h=r_0(1-15\gamma)+O(\gamma^2)$. Then

\[
r_h^4(1+75\gamma)=r_0^4(1+15\gamma)+O(\gamma^2).
\tag{8}
\]

The completed fixed-temperature coefficient is therefore

\[
\boxed{\delta_\gamma G_{E,\rm stress}
=\frac{3\pi^2}{2}\gamma r_0^4
\frac{k^2-3\omega_E^2}{(k^2+\omega_E^2)^2}.}
\tag{9}
\]

This retains the temperature dilation exactly once. It is consistent with the factor $1+15\gamma$ in the pressure contribution of this same protected interaction, but that pressure formula was not used to choose (9). The boundary vacuum normalization has no $\gamma$ correction.

## Next thermal power

The next coefficient also follows from the completed kernel, provided the change of the unperturbed black-brane solution is retained. Let $a=r_h^4$, $v=\omega_E^2/p^2$, $x=pz$ and write

\[
K(z)=\frac1p\left[u(x)+\frac a{p^4}\Psi(x;v)+\cdots\right],
\qquad u=x^2K_1(x).
\tag{9a}
\]

The first blackening equation is

\[
\left[\partial_x^2-\frac3x\partial_x-1+\frac3{x^2}\right]\Psi
=x^4K_1-4x^5K_0+(1+v)x^6K_1.
\]

Its source-preserving, decaying solution is the finite Bessel combination

\[
\boxed{\Psi
=-\frac{1+v}{10}x^7K_0+\frac{2-3v}{10}x^6K_1
+\frac{1-4v}{10}x^5K_0+\frac{1-4v}{5}x^4K_1.}
\tag{9b}
\]

It is $O(x^3)$ at zero and adds no leading source. Direct substitution proves its equation. Define the two exact moments

\[
J=\int_0^\infty x[-u'\Psi'+vu\Psi]dx
=-\frac{16}{35}(272v^2+104v+21),
\qquad \int_0^\infty x^5u^2dx=\frac{1024}{7}.
\tag{9c}
\]

The order-$a^2$ classical source coefficient is $\kappa_3a^2p^{-6}[J+v\int x^5u^2]$. For the order-$\gamma a^2$ insertion, the cross term from (9a) is $150J$. The remaining exact polynomial density is

\[
\mathcal D=-90x^5(u')^2+(1014-810v)x^5u^2
-4050x^3u^2-48(1-v)^2x^7u^2.
\tag{9d}
\]

The coefficients in (9d) come from expanding $a_rf$, $a_t/f$, $a_x$, $a_0$ and the quartic spatial term in the full kernel. In particular, both the explicit density and the solution cross term are required. Equations (5) and integration by parts evaluate every term, giving

\[
\frac{\mathcal Q_{{\rm cl},a^2}}{\kappa_3a^2p^{-6}}
=-\frac{16}{35}(272v^2-216v+21),
\]

\[
\frac{\mathcal Q_{\gamma,a^2}}{\kappa_3\gamma a^2p^{-6}}
=-\frac{96}{77}(137840v^2-145000v+45187)
\quad\text{at fixed horizon}.
\tag{9e}
\]

At fixed temperature, $a^2=r_0^8(1-120\gamma)+O(\gamma^2)$. The resulting Euclidean coefficients, including the sign $G_E=-\mathcal Q$, are

\[
\boxed{\begin{aligned}
G_{E,r_0^8}^{(0)}
&=\frac{4\pi^2r_0^8}{35p^6}(272v^2-216v+21),\\
\delta_\gamma G_{E,r_0^8}
&=\frac{24\pi^2\gamma r_0^8}{77p^6}
(125872v^2-135496v+44263).
\end{aligned}}
\tag{9f}
\]

These are the complete formal coefficients at this thermal power and effective-action order. They include the actual mode's direct interaction and the change of its classical wavefunction. They do not establish a uniform next-order remainder or identify a separately normalized thermal OPE sector at the integer-dimension resonance.

## Retarded convention and frequency derivative

For $G_R=-i\theta(t)\langle[O(t),O(0)]\rangle$, the continuation is $G_R(\omega,k)=-G_E(\omega_E=-i\omega,k)$ in the upper frequency half-plane. Thus

\[
\boxed{\delta_\gamma G_{R,\rm stress}
=-\frac{3\pi^2}{2}\gamma r_0^4
\frac{k^2+3\omega^2}{(k^2-\omega^2)^2}.}
\tag{10}
\]

At fixed bounded $\omega$ its rational factor has expansion

\[
\frac{k^2+3\omega^2}{(k^2-\omega^2)^2}
=\frac1{k^2}+\frac{5\omega^2}{k^4}
+\frac{9\omega^4}{k^6}+\frac{13\omega^6}{k^8}+\cdots.
\]

In particular, the fifth derivative of the calculated term begins as

\[
\boxed{\partial_\omega^5\delta_\gamma G_{R,\rm stress}
=-14040\pi^2\gamma r_0^4\frac\omega{k^8}+O(k^{-10}).}
\tag{11}
\]

For comparison, the unit-normalized vacuum expression is $-\pi^2(k^2-\omega^2)\log(k^2-\omega^2)/8$ up to contact polynomials, and its fifth derivative begins as $-15\pi^2\omega/k^4$. These are ordinary rational/logarithmic expansions, uniform for bounded $\omega$ once $|k|$ is large in the chosen branch sector.

Equations (10)–(11) identify the coefficients of the full exterior asymptotic that must be retained. They do not prove a remainder for that exterior solution. Such a remainder, with analytic frequency control, would allow the finite-pole-free spatial cycle in [local-momentum-cycle.md](local-momentum-cycle.md) to be taken to infinity at fixed frequency. Even that passage would not give the joint large-frequency, large-spatial-momentum bound after extracting the exponentially small bounce sector.

The exact moments, fixed-temperature coefficient and derivative expansions are reproduced by `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-ultraviolet-insertion.py`. No unchanged radial-kernel check is repeated by that script.

The uniform fixed-frequency exterior remainder is now proved in [kk-fixed-frequency-uv.md](kk-fixed-frequency-uv.md), with the horizon argument in [exterior-bessel-matching.md](exterior-bessel-matching.md). The dimension-eight logarithmic consequence of the next coefficient is recorded in [kk-resonant-ope-correction.md](kk-resonant-ope-correction.md).
