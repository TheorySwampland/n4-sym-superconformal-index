# The cyclic packet and the spin-two difference Lamé boundary

Date: 2026-10-22. The effective three-center equation of every cyclic packet is the three-pole Volterra equilibrium equation. Its actual resolved base is the spin-two difference Lamé string. This identifies the distinguished three-center branch with the corresponding Lamé component at generic parameters, and identifies the physical regulated branch with its algebraic continuation. The rank-\(3k\) packet is obtained by pullback through the degree-\(k\) elliptic isogeny.

The statement identifies an integrable component and its boundary operator. It does not identify the full physical source with a spectral measure, bound a transverse soft group, or assert that all rank-\(3k\) components are Lamé components. The derivation awaits independent review.

## Actual quotient equation

Let \(E=\mathbb C/\Lambda\) be the original elliptic curve, let \(H\subset E\) be the chosen cyclic subgroup of order \(k\), and let

\[
\pi_H:E\longrightarrow \bar E=E/H
\tag{1}
\]

be the quotient isogeny. Write \(\eta=\pi_H(\alpha_\delta)\) for the actual additive flavor point on \(\bar E\). The regulator is retained. In a period-one coordinate on \(\bar E\), put

\[
R_\eta(z)=
\frac{\theta_1(z+2\eta)\theta_1(z-\eta)^2}
{\theta_1(z-2\eta)\theta_1(z+\eta)^2}.
\tag{2}
\]

The exponential factors relating odd additive theta functions to multiplicative theta functions cancel in (2): both numerator and denominator have total argument \(3z\). Thus (2) is precisely the normalized quotient multiplier, with

\[
(R_\eta)=2[\eta]+[-2\eta]-2[-\eta]-[2\eta],
\qquad R_\eta(0)=-1.
\tag{3}
\]

The exact fusion statement is recorded in [cyclic ramification](finite-beta-cyclic-ramification.md). For the original configuration

\[
\{u_a+h: a=1,2,3,\ h\in H\},
\tag{4}
\]

the factors within each packet multiply to one, and the factors between two packets fuse to \(R_\eta(\pi_Hu_a-\pi_Hu_b)\). Hence its full Bethe equations reduce exactly to

\[
\boxed{
\prod_{b\ne a}R_\eta(v_a-v_b)=1,\qquad a=1,2,3,
\quad v_a=\pi_Hu_a.
}
\tag{5}
\]

No change of regulator to a rank-three regulator occurs. The number three counts effective centers, while the original source still has \(3k\) particles.

Equation (5) is the three-pole specialization of equation (6.6) in [Zabrodin, Finite-gap difference operators with elliptic coefficients and their spectral curves, Section 6](https://arxiv.org/html/math/9910097#S6). That source obtains the locus by matching the two pole velocities of a Volterra flow. The identification here is an equality of the actual theta ratios, not an analogy between their small-parameter limits.

## The pole coefficient and the physical string

For a determinant-characteristic theta section with divisor \(v_1+v_2+v_3\), use an additive representative

\[
Q(z)=\prod_{a=1}^3\theta_1(z-v_a)
\tag{6}
\]

and define the elliptic coefficient

\[
c_Q(z)=
\frac{Q(z+\eta)Q(z-2\eta)}
{Q(z)Q(z-\eta)}.
\tag{7}
\]

A scalar or linear exponential rescaling of \(Q\) cancels from (7). The difference operator is

\[
L_Q=T_\eta+c_Q(z)T_{-\eta},
\qquad (T_\eta f)(z)=f(z+\eta).
\tag{8}
\]

The actual cyclic zero base has the three consecutive positions

\[
(v_1,v_2,v_3)=(b,b+\eta,b+2\eta).
\tag{9}
\]

This is the configuration used in [the physical base extension](finite-beta-packet-base-extension.md); its multiplicative positions are \((b,ab,a^2b)\). Translating the center by \(b+\eta\) gives the string \((-\eta,0,\eta)\), with

\[
Q_0(z)=\theta_1(z-\eta)\theta_1(z)\theta_1(z+\eta).
\tag{10}
\]

There is an exact cancellation in (7):

\[
\boxed{
c_{Q_0}(z)=
\frac{\theta_1(z+2\eta)\theta_1(z-3\eta)}
{\theta_1(z)\theta_1(z-\eta)}.
}
\tag{11}
\]

All canceled factors occur once on each side; no singular limit of a quotient of separately divergent products is needed. The right side is the difference Lamé coefficient at spin \(\ell=2\), as displayed in equation (1.5) of the same source. Its pole ansatz has \(N_{\rm eff}=\ell(\ell+1)/2=3\).

The inverse physical base represents the same centered string after relabeling. Both physical bases therefore lie over this same distinguished Lamé boundary operator, with their own resolved physical source charts retained.

## Local component identification

There are two independent local facts.

First, the three-center branch selected by the physical finite target is unique at (9). In the actual weighted chart, write the middle displacement as \(w\) and the extreme displacement as

\[
u=w^2\xi.
\tag{12}
\]

The quotient multiplier has a double zero at \(\eta\) and a simple zero at \(-2\eta\). Consequently its inverse fiber has

\[
\lambda=c_\eta w^2[1+O(w)],
\qquad \xi=\xi(w),\qquad \xi(0)\ne0,
\tag{13}
\]

with one regular normal equation. The finite nonzero target fixes the limiting \(\xi\); the endpoints \(\xi=0,\infty\) are not alternative finite-target directions. This is the rank-three part of the cited base-extension proof and does not require division by any nonzero Fourier character.

Second, for generic parameters the distinguished Volterra equilibrium component whose boundary contains (10) has dimension two before common translation. Its isospectral interpretation is described in Section 6 of the cited paper, using the finite-gap construction of [Krichever–Zabrodin, Spin generalization of the Ruijsenaars–Schneider model, Sections 4–5](https://arxiv.org/html/hep-th/9505039). Common translation accounts for one of those dimensions.

These facts identify the component rather than only its boundary point. A generic nearby point of that isospectral component satisfies (5) and approaches the string through a finite-target direction. By (12)–(13) it lies on the one resolved three-center branch. Conversely, the latter has the same local dimension after restoring translation. Their germs therefore agree. Continuing that irreducible branch identifies its generic component with the distinguished spin-two component.

The irreducibility needed here is also concrete. When the degree-three map (2) has its six simple branch values, its connected degree-three monodromy contains transpositions and is \(S_3\). Its ordered inverse-fiber cover is consequently connected. The normalized ordered ratio curve has genus four, as proved in the ramification note. This identifies the continuation of the local branch without selecting a second disconnected inverse-fiber component.

At the physical regulated parameters, that same ordered curve is simply ramified for all sufficiently large ranks, uniformly in the cyclic slope. It is thus the algebraic specialization of the distinguished component just identified. This statement uses continuation of the actual theta family. It does not require a quantitative lower bound for the discriminant of a separately introduced spectral curve.

## Isogeny pullback and its normalization

The operator construction can be compared before and after fusion. Choose additive theta representatives of the full divisor (4) and of the three quotient centers. In a universal-cover coordinate \(v=z/\omega\) for the quotient, their product identity has the form

\[
Q_{\rm full}(z)
=C_H\,e^{A_Hz^2+B_Hz}\,\bar Q(z/\omega),
\tag{14}
\]

where the constants encode the chosen theta and period frames. One can obtain (14) by matching the common zero divisor and quasi-periods; the residual entire nonvanishing ratio is an exponential of a quadratic polynomial. The constant \(C_H\) and the linear coefficient \(B_H\) may depend on the characteristic and frame. They will cancel from the next ratio.

Let \(\alpha\) denote the original additive flavor lift, so \(\eta=\alpha/\omega\) modulo quotient periods. Applying the shifts in (7) to (14) gives

\[
\boxed{
c_{Q_{\rm full}}(z)
=\kappa_H\,c_{\bar Q}(z/\omega),
\qquad
\kappa_H=e^{4A_H\alpha^2}\ne0.
}
\tag{15}
\]

The quadratic difference is
\((z+\alpha)^2+(z-2\alpha)^2-z^2-(z-\alpha)^2=4\alpha^2\); the constant and linear terms cancel. Changing an additive lift transports the known period factors on both sides. Equivalently, \(\kappa_H\) is fixed by evaluating the ratio at any common regular point. It is not silently replaced by one.

Locally choose \(s_H^2=\kappa_H\) and a scalar exponential gauge with \(g(z+\alpha)/g(z)=s_H\). The resulting full difference operator is conjugate to

\[
s_H\bigl(T_\eta+c_{\bar Q}(v)T_{-\eta}\bigr).
\tag{16}
\]

Its spectral energy and Bloch characters carry the corresponding scale and gauge. This comparison concerns the auxiliary difference operator. It does not rescale the physical gamma source, the original index contour, or the physical period cocycle.

## Spectral and physical scope

On the smooth distinguished component, the spin-two spectral curve is the finite-gap curve of that difference Lamé operator. Its standard generic genus is four. The normalized ordered particle-ratio curve also has genus four, but no isomorphism follows from this numerical equality. The particle labeling, common translation, spectral Bloch characters, and physical Weyl quotient are different pieces of data.

The identification is useful because it specifies which small-rank integrable component is being pulled back, even when \(3k\) itself is not a triangular number. It does not extend the spin-\(\ell\) dimension formula to every component at arbitrary rank. In particular, a new transverse branch at a soft Fourier crossing need not stay in the fixed-\(H\) locus (4).

The original regulator gives the quotient flavor order

\[
\operatorname{ord}(\eta)=
\frac{180k^2}{\gcd(k,1-10s)}\ge180k.
\tag{17}
\]

Thus the short shifts \(\eta,2\eta,3\eta,4\eta\) entering the boundary operator are not accidentally zero on the quotient torus. Degenerate spectral data, if encountered in continuation, must still be treated by their actual algebraic specialization rather than by an unproved uniform inverse discriminant.

Finally, the equilibrium locus in the cited construction is open and can approach pole collisions. The resolved physical source and finite-target class established in this project are still needed at those contacts. A compact spectral or divisor model alone does not give a proper support for the full soft group or an upper bound for its gamma source. Those analytic and source questions remain separate from the exact component identification above.
