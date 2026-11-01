# Bounce contour

This note connects the boundary continuation in #117 to the classical radial Stokes path, then follows that path into the quadratic oscillator model of [string-reflection.md](string-reflection.md). The resulting model has a definite outer contour and, for the natural decaying Jost condition, **no oscillator mixing**. This is a useful negative result for that proposed damping mechanism, not a bound on the exact SYM correlator.

## Boundary path

The Lorentzian variable is \(t=-i\beta z\). Consequently the prescribed arc becomes

\[
t(s)=\beta r_b e^{i(3\pi s/4-\pi/2)}.
\]

It starts in the lower physical strip, crosses the positive real \(t\)-axis, and ends at
\(t_b=\beta(1+i)/2\). It does not wind around the short-distance point.

For positive real time, the retarded commutator compares \(G^{>}(t)\) with \(G^{<}(t)=G^{>}(-t)\). At \(t_b\), the second term is represented by the regular physical-strip point \(-z_b=(1-i)/2\). Thus the selected continued branch is the one associated with the future retarded bounce, as in the problem's classical baseline. With Fourier convention \(e^{i\omega t}\) and \(\omega>0\), this is the sector

\[
e^{i\omega t_b}=e^{-\beta\omega(1-i)/2}.
\]

The conjugate-sign exponential belongs to a different bounce. KMS replacement of the endpoint would remove this branch information.

## Classical radial path

Set \(r_h=L=1\), so \(\beta=\pi\) and \(F(r)=r^2-r^{-2}\). A radial WKB phase contains

\[
I(r)=\int_0^r\frac{dr'}{F(r')}.
\]

Passing **below** the pole at \(r=1\) gives

\[
I(\infty)=\frac\pi4+\frac{i\pi}4
=\frac\beta4(1+i).
\]

For example, a primitive is
\(\tfrac14\log[(r-1)/(r+1)]+\tfrac12\arctan r\), with the logarithm tracked along that path. Two legs therefore give precisely \(t_b\); passing above the horizon changes the sign of the imaginary part.

The explicit high-frequency connection in [Afkhami-Jeddi et al., 2510.21673v3, Section IV.1, Eqs. (14)–(20)](https://arxiv.org/html/2510.21673v3#S4.SS1) compares the physical infalling solution at \(r=1\) with a solution selected by decay toward \(r=-i\). Its small-radius connection runs from the negative imaginary axis to the positive real axis through the fourth quadrant, followed by passage below \(r=1\). This is the classical WKB/Borel construction used here; its identification with a full string integration cycle is an additional question.

The scalar inner variable explains why this quarter-turn is nontrivial. Put

\[
x=\omega r^3/3,\qquad w=-ix.
\]

On \(r=-i\rho\), \(w>0\). Continuing \(r\) counterclockwise through the fourth quadrant increases the continuously tracked argument of \(w\) from \(0\) to \(3\pi/2\). The endpoint is not the principal value with argument \(-\pi/2\). In particular,

\[
K_0(w e^{2\pi i})=K_0(w)-2\pi i I_0(w)
\]

and the principal identity \(K_0(-ix)=\tfrac{i\pi}{2}H_0^{(1)}(x)\) give, on the selected lift,

\[
K_0(-ix)\big|_{\arg w=3\pi/2}
=\frac\pi{2i}\left[H_0^{(1)}(x)+2H_0^{(2)}(x)\right].
\]

This reproduces the classical local reflection coefficient \(R=-2\). The extra component is fixed by the lifted path, not by a freely chosen prescription for crossing a real singularity.

## Momentum and affine lift

For the scalar wave, the correlated limit \(r=\omega^{-1/3}\zeta\), \(k=\kappa\omega^{1/3}\), with fixed mass, gives the leading inner equation

\[
\phi_{\zeta\zeta}+\zeta^{-1}\phi_\zeta
+(\zeta^4+\kappa^2)\phi=0.
\]

The retarded construction selects the solution decaying on the negative imaginary \(\zeta\)-axis, continued through the same fourth-quadrant homotopy class. The zeros of \(\zeta^4+\kappa^2\) are WKB turning points, not singularities of this exact inner equation. A uniform analysis in \(\kappa\) is needed; a fixed-nonzero-ratio \(k/\omega\) expansion is not automatically uniform in this limit. The degeneracy of the zero-momentum WKB limit is also identified in [Jia and Rangamani, 2604.10803, Section 8](https://arxiv.org/html/2604.10803#S8).

The geodesic/Penrose lift retains more sheet information than this scalar equation. In the notation of [string-reflection.md](string-reflection.md), set \(b=k/\omega\) and \(y=r/\sqrt b\). Its affine differential is

\[
ds=\frac{y^2\,dy}{Q(y)},\qquad Q(y)=\sqrt{1+y^4}.
\]

To inherit a lift from \(b=0\), start with a nonzero-radius \(r\) detour and increase positive \(b\) continuously. The turning point \(r=\sqrt b\,e^{-i\pi/4}\) emerges inside this detour. Maintaining this deformation keeps the contour **outside** that point. In scaled coordinates it can be represented by

\[
-i\infty\ \longrightarrow\ -iR
\ \longrightarrow\ R\ \longrightarrow\ +\infty,
\qquad R>1,
\]

where the middle segment is the counterclockwise quarter-circle in the fourth quadrant. No extra winding is inserted. On this outer sheet \(Q(y)\sim y^2\) on both asymptotic rays, so \(ds/dy\to1\) there.

An inner detour through \(|y|<1\) would lie on the other side of the fourth-quadrant turning point and change the affine lift. In particular, using \(s\sim y^3/3\) to assign a \(3\pi/2\) rotation to the oscillator across the singular affine time would describe that different lift. The scalar's \(r^3\) monodromy cannot simply be transferred to the oscillator's affine frequency.

This outer class is the natural lift obtained by analytic deformation of the selected classical wave cycle. Establishing that the full string path integral is represented by this single lifted saddle remains separate.

## Connection in the quadratic model

For \(h=n/\eta>0\), the oscillator equation derived previously is

\[
X''-\frac{2}{y(1+y^4)}X'
+\left[\frac{h^2y^4}{1+y^4}
-\frac{a}{y^2(1+y^4)}\right]X=0,
\qquad a\in\{4,-2\}.
\]

All finite singularities lie in \(|y|\leq1\). On the outer sheet, put

\[
X=\frac{y}{(1+y^4)^{1/4}}\psi.
\]

Then

\[
\psi''+[h^2+V_h(y)]\psi=0,
\]

\[
V_h(y)=-\frac{h^2}{1+y^4}
-\frac{a}{y^2(1+y^4)}
-\frac{2+5y^4}{y^2(1+y^4)^2}
=O(h^2y^{-4}+y^{-6}).
\]

For every fixed \(h>0\), the normalized decaying Jost solution at \(y=-i\infty\) is the same solution as the incoming Jost solution at positive real infinity approached from below. A direct justification is the Volterra equation for \(\psi=e^{-ihy}m(y)\):

\[
m(y)=1+\frac1{2ih}\int_y^\infty
\bigl[e^{-2ih(t-y)}-1\bigr]V_h(t)m(t)\,dt.
\]

Take the integration ray horizontally to the right, at fixed \(\operatorname{Im}y\leq0\). For \(y\) in the outer fourth quadrant it avoids all finite singularities. The exponential kernel has modulus at most two, and
\(\int_0^\infty|V_h(y+\rho)|\,d\rho=O_h(|y|^{-3})\), uniformly from the positive real ray to the negative imaginary ray. For sufficiently large starting radius the Volterra equation therefore determines one normalized analytic solution with \(m(y)\to1\) throughout this sector. Analytic continuation gives the connection on any outer contour in that class.

Thus, if

\[
X\sim e^{-ihy}\quad(y\to-i\infty)
\]

is the imposed state condition, its connection at positive real infinity is

\[
X\sim A(h)e^{-ihy}+B(h)e^{ihy},
\qquad \boxed{A(h)=1,\quad B(h)=0.}
\]

The prefactor tends to one on the chosen outer sheet. A consistently normalized affine coordinate introduces no relative constant shift: the integral of \(ds/dy-1=O(y^{-4})\) on the outer contour tends to zero when the contour is pushed to large radius.

This result is exact for the stated quadratic connection problem, for each fixed positive \(h\). It does not assert a uniform estimate in the zero-mode limit. Both asymptotic ends lie in the same decaying sector of \(e^{-ihy}\), so there is no analogue of the scalar's \(3\pi/2\) Stokes rotation. Numerical integration would add no information to this conclusion.

## Consequence and remaining obstruction

The natural outer quadratic lift supplies no nonzero-mode particle-production factor and therefore no damping envelope of the type needed in [bounce-scaling.md](bounce-scaling.md). Zero modes and external-state factors are not included in this statement. An arbitrarily imposed real singular crossing or inner affine detour could produce mixing, but would not implement the inherited outer lift just derived.

There are still two distinct gaps between this model result and #117. First, the Hartle-Hawking thermal state and the specific dimension-three KK vertex have not been mapped to the assumed oscillator Jost state and a complete string determinant on this saddle. The complex horizon is at the finite point \(r=-i\); it moves to \(y=-i/\sqrt b\to-i\infty\) in the scaling limit. Replacing its actual worldsheet state by the limiting Jost condition needs a uniform error estimate, especially when the oscillator number and \(\eta\) also vary. Second, as discussed in [string-reflection.md](string-reflection.md), the candidate cutoff lies where \(\alpha'R=O(1)\), without a controlled error estimate for truncating the original string background to this quadratic Penrose model. Additional saddles, corrected geometry, and higher worldsheet interactions remain uncontrolled.

The boundary path does fix the classical scalar sector and its horizon prescription. It does not currently supply the exact string reflection envelope. The present calculation sharpens the obstacle: the most direct inherited quadratic oscillator connection is trivial, so a nontrivial suppression cannot be inferred from that connection alone.
