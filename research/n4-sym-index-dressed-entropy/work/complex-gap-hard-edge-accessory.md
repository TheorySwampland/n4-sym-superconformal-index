# A hard-edge accessory constraint from the moment curve

Date: 2026-10-22. The lowest hard-edge extension retaining reflection symmetry has one independent inverse-square-root density amplitude at the endpoints \(\pm a\). The original full-kernel moment RH problem imposes an additional algebraic relation on its generic Wronskian accessory:

$$
\boxed{
4M^2(\Xi-\nu)^2
=\pi^2\mathcal C(\Xi-1)(\Xi-c),
\qquad c=\cosh(\pi a),\quad M=-\frac{16}{\pi}.
}
\tag{1}
$$

This is a necessary condition for the actual regular moment curve. It reduces the apparent freedom in \(\Xi,\nu,\mathcal C\), rather than constructing a new saddle. Generically its moving-frame connection lies on a genus-one cover and has additional projectively apparent poles. The soft specialization collapses the cover and recovers \(\Xi=\nu=c\).

The chosen geometry is a reflection-symmetric hard-edge pair, not a nonsymmetric arc with only one hard endpoint. No pole-attached continuation or new occupied contour is assumed here.

## Original kernel and endpoint datum

Keep the original inverse kernel and fixed mass from the [full-kernel gap problem](complex-gap-fredholm.md):

$$
G(s)=\frac{s^2-8}{64}\operatorname{csch}^2\frac{\pi s}{2}
-\frac{s}{16\pi}\coth\frac{\pi s}{2},
$$

$$
\operatorname{FP}\int_{-a}^aG(s-t)W(t)\,dt=-B,
\qquad \int_{-a}^aW(t)\,dt=M.
\tag{2}
$$

The contour and finite-part prescription are the regular straight-gap prescription and its analytic continuation. Assume distinct exponential endpoints and no Fredholm pole. A hard exterior density edge means

$$
W(s)=\mathcal A\sqrt{a-s}+O((a-s)^{3/2}),\qquad
v(a+u)=-\frac{\mathcal A}{4\pi\sqrt u}+O(1),
\qquad \mathcal A\ne0.
\tag{3}
$$

The inverse potential still vanishes at the endpoint. Therefore the finite moment resolvents remain bounded, and their original constant quadratic invariant survives. It is the derivative invariant that develops endpoint poles.

The exact shape identity gives

$$
M B'(a)=\frac{\mathcal A^2}{4},\qquad
\Xi=c+\pi^2\sinh(\pi a)B'(a).
\tag{4}
$$

Thus the nonzero hard-edge amplitude supplies \(\Xi-c\). It is not consistent to retain that amplitude while imposing the constant-speed soft equation \(\Xi=c\).

## Actual moment identities

Use the moment curve \(x(s)\) of the [Wronskian construction](complex-gap-wronskian-equation.md), with bilinear quadratic form

$$
q(x)=x_1^2-x_0x_2,\qquad q(x)=\mathcal C,
\qquad \det Q=-\frac14.
$$

Every prime until the frame section denotes an \(s\)-derivative. Put

$$
\zeta=\cosh(\pi s),\qquad
E=q(x'),\qquad \mathscr D=\det[x,x',x''].
$$

The original moment jumps, cusp normalizations, and regular endpoint orders give

$$
E=M^2\frac{\zeta-\Xi}{\zeta-c},\qquad
\mathscr D^2
=4M^6\frac{(\zeta+1)(\zeta-\nu)^2}{(\zeta-c)^3}.
\tag{5}
$$

The Gram determinant identity is

$$
\boxed{
\mathscr D^2=4E^3+\mathcal C(E')^2
-4\mathcal C E\,q(x'').
}
\tag{6}
$$

The new input is that a zero of \(E\) away from an endpoint is an ordinary point of the actual moment curve. Although a normalized moving frame can be singular there, \(x''\) itself is holomorphic. On an interior bank of the cut, the constant jump provides the same local analytic continuation, so this observation is not restricted to zeros lying outside the drawn arc.

## Apparent-zero cancellation

First suppose

$$
\Xi\notin\{c,1,-1\},\qquad \mathcal C\ne0.
\tag{7}
$$

At either simple zero \(s_0\) with \(\zeta(s_0)=\Xi\), equation (6) gives

$$
\mathscr D(s_0)^2=\mathcal C E'(s_0)^2.
\tag{8}
$$

Because \((\zeta')^2=\pi^2(\zeta^2-1)\), the two sides are

$$
\mathscr D(s_0)^2
=4M^6\frac{(\Xi+1)(\Xi-\nu)^2}{(\Xi-c)^3},
$$

$$
\mathcal C E'(s_0)^2
=\mathcal C M^4\pi^2\frac{\Xi^2-1}{(\Xi-c)^2}.
$$

Cancelling the nonzero factors proves (1). Equivalently, where division is permitted, it is exactly the cancellation needed for

$$
q(x'')
=\frac{4E^3+\mathcal C(E')^2-\mathscr D^2}
{4\mathcal C E}
\tag{9}
$$

to have no pole at a zero of \(E\). A rational third-order equation with arbitrary \(\Xi,\nu,\mathcal C\) need not have this property and need not reconstruct the original moment resolvents.

For \(\mathcal C\ne0\), the generic algebraic alternatives are

$$
\nu=\Xi\pm\frac{\pi\sqrt{\mathcal C}}{2M}
\sqrt{(\Xi-1)(\Xi-c)}.
\tag{10}
$$

The original moment continuation, not the squared relation alone, selects the sign.

## Exceptional scope

The endpoint-collision cases \(c=\pm1\) are excluded throughout. They require a different local problem.

The accessory identity extends through regular values of \(\Xi=\pm1\) or \(\Xi=c\) on the analytic Fredholm family. This extension uses the identity theorem in the gap parameter; it does not divide by a vanished factor in (8). There are also direct checks:

* If \(\Xi=1\ne c\), evaluation of (6) at \(s=0\) gives \(\mathscr D(0)=0\). Formula (5) then forces \(\nu=1\), which is exactly (1).
* If \(\Xi=-1\ne c\) and \(\mathcal C\ne0\), center at \(s=i\). After a constant isometry of the moment coordinates, reflection gives a local form \(y=(a_1u+O(u^3),b_0+b_2u^2+O(u^4),c_1u+O(u^3))\), where \(u=s-i\) and \(b_0^2=\mathcal C\). Since \(E(i)=-a_1c_1=0\), constancy of \(q(y)\) gives \(b_2=0\). Hence \(y''(0)=0\). In (6), the leading \(u^2\) terms are therefore \(\mathscr D^2=\mathcal C(E')^2+O(u^4)\). Substitution of (5) yields (1) at \(\Xi=-1\). This direct parity argument applies on the ordinary fixed-point continuation; the analytic-family argument supplies the corresponding continued identity.
* If \(\Xi=c\), equation (4) and the regular endpoint expansion force \(\mathcal A=0\). The improved soft Wronskian order then gives \(\nu=c\), again agreeing with (1).
* If \(\mathcal C=0\), equation (6) becomes \(\mathscr D^2=4E^3\). Comparing (5) gives the already known degeneracy \(\Xi=\nu=-1\), and (1) holds. The normalized frame below is unavailable in this case.

The genus and local frame statements below are asserted only in the generic case (7), with four distinct roots of the two endpoint polynomials. They are not claimed unchanged at these exceptional values.

## Generic genus-one frame

Choose local square roots and an orthonormal frame for \(q\):

$$
e_0=\frac{x}{\sqrt{\mathcal C}},\qquad
e_1=\frac{x'}{\sqrt E},\qquad e_2\perp e_0,e_1.
$$

Its equations are

$$
e_0'=\omega e_1,\qquad
e_1'=-\omega e_0+\kappa_{\rm fr}e_2,\qquad
e_2'=-\kappa_{\rm fr}e_1,
$$

$$
\omega^2=\frac E{\mathcal C},\qquad
\kappa_{\rm fr}^2=-\frac{\mathscr D^2}{4\mathcal C E^2}.
\tag{11}
$$

Let \(z=e^{\pi s}\), and define

$$
P_c(z)=z^2-2cz+1,\qquad
P_\Xi(z)=z^2-2\Xi z+1,\qquad
P_\nu(z)=z^2-2\nu z+1.
$$

On the biquadratic cover

$$
y^2=P_c(z),\qquad v^2=P_\Xi(z),
\tag{12}
$$

one may choose

$$
\boxed{
\omega=\frac M{\sqrt{\mathcal C}}\frac vy,
\qquad
\kappa_{\rm fr}
=\frac{iM}{\sqrt{\mathcal C}}
\frac{(z+1)P_\nu(z)}{yP_\Xi(z)}.
}
\tag{13}
$$

When the four roots of \(P_cP_\Xi\) are distinct, (12) is a connected degree-four cover of the \(z\)-sphere. Each of those four branch values has two ramification points of index two. Riemann–Hurwitz gives \(2g-2=-8+8=0\), so \(g=1\).

A spin lift, up to the fixed frame convention used in the soft construction, is

$$
\frac{d\psi}{ds}
=\frac12
\begin{pmatrix}
i\kappa_{\rm fr}&\omega\\
-\omega&-i\kappa_{\rm fr}
\end{pmatrix}\psi,
\qquad ds=\frac{dz}{\pi z}.
\tag{14}
$$

The endpoint roots of \(P_c\) are ordinary points of the pulled-back connection: their square-root denominator cancels the zero of \(dz\) in the local covering coordinate. The preimages of \(z=0,\infty\) retain nilpotent cusp residues. The new finite poles are the frame artifacts at the roots of \(P_\Xi\).

At a simple zero of \(E\), (8) gives

$$
\kappa_{\rm fr}(s)
=\frac{\pm i}{2(s-s_0)}+O(1),\qquad
\omega(s)=O((s-s_0)^{1/2}).
$$

In a cover coordinate \(r^2=s-s_0\), the residue of (14) therefore has eigenvalues

$$
\boxed{\{-1/2,1/2\}.}
\tag{15}
$$

Its off-diagonal entries are \(O(r^2)\); the diagonal correction is \(O(r)\). Thus the resonant difference one has no constant off-diagonal obstruction, and no local logarithm is generated. The spin monodromy is the central matrix \(-I\), so the pole is projectively apparent. The original moment curve remains holomorphic there.

Softness makes \(P_\Xi=P_c\). Equation (1) then gives \(\nu=c\), the extra square root cancels, \(\omega\) becomes constant, and (13) reduces to the previous genus-zero four-cusp connection. This identifies the precise invariant step that the hard-edge geometry changes.

## Interpretation and retained diagnostic

A nonzero hard-edge amplitude cannot be an unconstrained free endpoint under the old stationarity condition: (4) supplies a nonzero endpoint variation. A physical hard-edge candidate therefore also needs a pinning or boundary prescription from the original contour problem. The original unitary contour has not acquired such a prescription merely by solving (1).

The new necessary data are explicit: the hard-edge amplitude fixes \(\Xi-c\), the original moments fix \(\mathcal C\), equation (1) fixes the Wronskian accessory up to its continuation sign, and the genus-one connection must still reproduce the original moment monodromy and cusp normalizations. No contour participation or coefficient asymptotic is inferred.

As a small arithmetic diagnostic only, substitution into (1) of the four already stored [generic Wronskian samples](complex_gap_wronskian.json) gives relative discrepancies below \(1.9\times10^{-15}\). No new integral solve, ODE integration, or parameter scan was performed. The proof is the holomorphic cancellation (6)–(9), independent of those floating-point data.
