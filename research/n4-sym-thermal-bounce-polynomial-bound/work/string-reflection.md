# String reflection

This batch asks whether string propagation in a Penrose limit can supply the missing finite-coupling envelope in [bounce-scaling.md](bounce-scaling.md). It produces a concrete oscillator problem and a useful obstruction: the exactly radial null Penrose limit is flat, while a nearby nonradial limit is singular and requires extra matching data. Neither limit currently determines the exact correlator of #117.

The follow-up [bounce-contour.md](bounce-contour.md) derives a natural outer affine lift from the classical retarded contour and proves that its decaying quadratic Jost connection has no oscillator mixing. The local singular matching prescriptions discussed below do not implement that outer lift. This later result narrows the remaining question to the actual string-state identification and corrections beyond the quadratic model.

## Radial limit

Set the AdS and horizon radii to one. The classical ten-dimensional background is

\[
ds^2=-F(r)dt^2+F(r)^{-1}dr^2+r^2d\mathbf{x}^2+d\Omega_5^2,
\qquad F(r)=r^2-r^{-2}.
\]

A null geodesic with energy \(E\), boundary spatial momentum \(P\) along \(x^1\), and no classical motion on \(S^5\) obeys

\[
\dot t=E/F,\qquad \dot x^1=P/r^2,
\qquad \dot r^2=E^2-P^2+P^2/r^4.
\]

The Penrose profile is the transverse geodesic-deviation matrix
\(A_{ab}=-R_{aubu}\) in a parallel screen frame. For the two directions perpendicular to \(x^1\), the Jacobi fields have length \(r(u)\), giving

\[
A_{22}=A_{33}=\frac{\ddot r}{r}=-\frac{2P^2}{r^6}.
\]

The AdS factor is Einstein, so its null Ricci contraction vanishes. Its three transverse eigenvalues therefore sum to zero:

\[
\boxed{A_{11}=\frac{4P^2}{r^6},\qquad
A_{22}=A_{33}=-\frac{2P^2}{r^6}.}
\]

The five sphere directions have zero profile for this geodesic. The limiting RR five-form also vanishes: contracting its AdS volume form with a null tangent leaves only three AdS screen directions available, whereas a plane-wave five-form component would require four; the sphere volume form has zero contraction with the tangent.

Consequently \(P=0\) gives flat ten-dimensional Minkowski space in the Penrose limit, with free transverse string oscillators. This does not mean that the original radial trajectory encounters small curvature. Curvature invariants diverge as \(r\to0\); the Penrose limit retains the particular null contractions \(R_{aubu}\), which vanish along this principal radial null direction. Equivalently, \(r(u)\) is linear for \(P=0\), so the Rosen transverse scale factor has \(r''/r=0\).

The covariant characterization is given in [Blau, Borunda, O'Loughlin and Papadopoulos, hep-th/0312029v3, Eq. (1.2)](https://arxiv.org/html/hep-th/0312029). The same nonzero profile appears in [Dodelson and Ooguri, 2010.09734v2, Eq. (31)](https://arxiv.org/html/2010.09734v2#S4), and the planar expression with its explicit momentum dependence appears in [Arnold, Szepietowski, Vaman and Wong, 1212.3321v2, Eq. (42)](https://arxiv.org/html/1212.3321v2#S5).

Thus the damping of exterior photon-sphere singularities studied by Dodelson and Ooguri cannot simply be assigned to the radial bounce. Their relevant tidal matrix is nonzero. At exactly radial momentum the leading quadratic tidal mechanism is absent.

## Noncommuting limit

For any nonzero \(P\), the last term of the radial geodesic equation eventually dominates. Close to the singular affine time \(u_0\),

\[
r^3\simeq3|P|\,|u-u_0|,
\qquad
A\simeq\frac{\operatorname{diag}(4,-2,-2)}{9(u-u_0)^2}.
\]

The limits \(P\to0\) and \(u\to u_0\) therefore do not commute. Small boundary momentum does not imply uniformly small tidal effects near the singularity.

In dimensionless lightcone worldsheet time, the transverse oscillator equations in this local model are

\[
\frac{d^2X_n^a}{d\tau^2}
+\left[n^2-\frac{a_a}{9\tau^2}\right]X_n^a=0,
\qquad (a_1,a_2,a_3)=(4,-2,-2).
\]

They are solvable:

\[
X_n^a(\tau)=\sqrt{\tau}\left[
C_{n,a}J_{\nu_a}(n\tau)+D_{n,a}Y_{\nu_a}(n\tau)\right],
\qquad (\nu_1,\nu_2,\nu_3)=(5/6,1/6,1/6).
\]

The stretched direction has local powers \(\tau^{-1/3}\) and \(\tau^{4/3}\); the compressed directions have \(\tau^{1/3}\) and \(\tau^{2/3}\). In particular, the quadratic model itself remains singular. Its scale invariance removes \(\alpha' p^u\) from this local equation. A finite-coupling crossover function cannot be extracted from the inverse-square region alone.

## Rescaled oscillator problem

A less truncated equation retains the transition from approximately radial motion to the inverse-square region. Normalize the affine geodesic energy to \(E=1\), let

\[
b=P/E=k/\omega>0,
\qquad r=\sqrt b\,y,
\qquad u-u_0=\sqrt b\,s.
\]

Here \(k\) and \(\omega\) are boundary momentum and frequency in horizon units; constants involving \(\pi\) do not affect the powers. Then

\[
\left(\frac{dy}{ds}\right)^2=1-b^2+y^{-4}.
\]

At small \(b\), the leading equation is \((dy/ds)^2=1+y^{-4}\). In affine worldsheet time, the transverse string mode equation is

\[
\frac{d^2X_n^a}{du^2}
+\left[\frac{n^2}{(\alpha'\omega)^2}-A_a(u)\right]X_n^a=0.
\]

Consequently the correlated limit gives

\[
\boxed{
\frac{d^2X_n^a}{ds^2}
+\left[\frac{n^2}{\eta^2}-\frac{a_a}{y(s)^6}\right]X_n^a=0,
\qquad
\eta=\frac{\alpha'\omega}{\sqrt b}.
}
\]

An equivalent equation suitable for a specified complex \(y\)-contour is

\[
\frac{d^2X_n^a}{dy^2}
-\frac{2}{y(1+y^4)}\frac{dX_n^a}{dy}
+\left[\frac{h^2y^4}{1+y^4}
-\frac{a_a}{y^2(1+y^4)}\right]X_n^a=0,
\qquad h=n/\eta.
\]

This is a concrete quadratic-worldsheet boundary-value problem, but no boundary conditions through the singularity have been supplied by the exact SYM problem. Its singular points at \(y=0\) and \(y^4=-1\), and the asymptotic sectors at infinity, matter for a complex connection calculation. Assigning a real-time scattering prescription by convenience would change the problem.

The local scalar wave equation suggests the correlated momentum scale \(k=\kappa\omega^{1/3}\). At fixed positive \(\kappa\),

\[
b=\kappa\omega^{-2/3},
\qquad
\eta=\kappa^{-1/2}\lambda^{-1/2}\omega^{4/3}.
\]

Thus \(\eta=O(1)\) reproduces the candidate frequency
\(\omega_s\sim\lambda^{3/8}\), now from the first string oscillator rather than only from curvature dimensions. Although \(k/\omega\to0\), at \(r\sim\omega^{-1/3}\) one has \(b^2/r^4=O(1)\): the momentum correction cannot be omitted in this region.

These statements concern a correlated approximation. The original observable is local in space, so it integrates all momenta. Neither fixing \(k=0\) nor assuming fixed \(\kappa\) replaces the required control of that integral, including \(\kappa\to0\) and large \(\kappa\).

## Matching ambiguity

Even the explicitly solvable inverse-square equation shows why its solutions do not automatically give an envelope. For \(v>0\), the Hankel identity

\[
H_{\nu}^{(2)}(e^{-i\pi}v)
=-e^{i\pi\nu}H_{\nu}^{(1)}(v)
\]

continues a single frequency branch through one side of the origin into a single branch on the other side. The opposite rotation contains a second branch with coefficient \(2\cos(\pi\nu)\), whose magnitude is \(\sqrt3\) for both indices above. These analytic connection coefficients are independent of oscillator number. They are not, without additional reality and normalization conditions, probabilities or a unitary Bogoliubov transformation. In particular, the continuation with one branch supplies no suppression at high oscillator number.

[Papadopoulos, Russo and Tseytlin, hep-th/0211289v2, Section 6.6](https://arxiv.org/html/hep-th/0211289v2#S6.SS6) select a complex continuation in their singular plane-wave model and obtain no oscillator production. A different question is whether a singular plane wave arises as a limit of smooth real profiles with finite string excitation. [Craps, De Roo and Evnin, 0812.2900v2, Section 5, Eqs. (96)–(98)](https://arxiv.org/html/0812.2900v2#S5) obtain oscillator-number-independent Bogoliubov coefficients in their scale-invariant matching class. Any nonzero limiting production then makes \(\sum_n n|\beta_n|^2\) diverge. These are distinct prescriptions and models, not competing answers for #117.

There is therefore no canonical damping function supplied solely by the singular Bessel equation. The selected boundary arc \(\gamma\) would have to determine an appropriate full string integration cycle, including its mode determinant and external state. That map has not been derived here or provided by the cited calculations.

## Validity at onset

The oscillator reduction gives a more concrete onset scale, but it also exposes a limitation of the approximation. At fixed \(\kappa=O(1)\) and \(\omega\sim\lambda^{3/8}\),

\[
r\sim\lambda^{-1/8},
\qquad \alpha'|\mathrm{Riemann}|\sim1.
\]

The local curvature length is of order \(r^2\), hence of order \(\sqrt{\alpha'}\) at onset. Generic transverse variations of curvature over a string-length fluctuation need not be small. A quadratic Penrose truncation on the uncorrected black-brane geometry therefore has no demonstrated uniform error estimate in precisely this region. This differs from tidal excitation driven by a large boost in an exterior region whose ambient curvature remains small in string units.

The fact that an exact plane wave can be an exact string background does not establish that its approximation to the original geometry remains accurate through this correlated limit. Higher transverse terms, corrected background fields, and the vertex for the specific dimension-three supergravity mode remain to be controlled. A finite internal spherical harmonic is not a classical large-angular-momentum string trajectory on \(S^5\).

## What an envelope would require

If a valid string connection problem produced oscillator factors \(d_a(n/\eta,\kappa)\), its renormalized determinant would schematically involve a product over \(n\). Under summability assumptions, the leading large-\(\eta\) logarithm would be proportional to

\[
\eta\sum_a\int_0^\infty \log d_a(x,\kappa)\,dx,
\]

with fermionic and vertex factors included in the actual superstring calculation. The real part and sign of this quantity are the relevant missing data. Real-time vacuum survival probabilities in a nonsingular plane wave do not determine that sign on the complex bounce cycle.

A sufficiently uniform negative real part could give damping of the form
\(e^{-K\lambda^{-1/2}\omega^{4/3}}\), leading to the quartic moment estimate described in [bounce-scaling.md](bounce-scaling.md). No such sign, determinant formula for this observable, or remainder bound has been established. Neither a purely oscillatory connection nor exponential enhancement is excluded by the calculations above.

[Dodelson, Iossa and Karlsson, 2511.09616, Introduction and Outlook](https://arxiv.org/html/2511.09616) explicitly leave the near-singularity AdS worldsheet calculation unavailable and use SYK to demonstrate their finite-coupling scenario. Their result supplies no missing connection prescription or amplitude bound here.

The useful outcome is the rescaled oscillator equation and the identification of its failed shortcut: exactly radial tidal propagation is trivial; nonradial singular propagation is solvable locally but not sufficient to define the relevant reflection determinant. A complete answer still needs controlled string dynamics and a uniform bound after the prescribed continuation.
