# Thermal winding as a possible string mechanism

A thermal winding sector is a distinct candidate mechanism from the radial plane-wave determinant tested earlier. The local Rindler thermal-scalar equation has a string-scale zero mode, but it does not determine a planar R-current reflection factor. The missing ingredients are a completed background deformation, its coupling to the current vertex, and the required Lorentzian continuation.

## Local winding mode

Near a smooth nonextremal Euclidean horizon,

\[
ds^2=d\rho^2+\kappa^2\rho^2d\tau_E^2+\cdots,
\qquad \beta\kappa=2\pi.
\]

In the type-II Rindler thermal-scalar approximation, the radial operator at this period is

\[
\mathcal L_T=-\partial_\rho^2-\rho^{-1}\partial_\rho
+\frac{\rho^2}{\alpha'^2}-\frac2{\alpha'}.
\]

This is the smooth-horizon specialization of the operator and spectrum in [Mertens–Verschelde–Zakharov, equations (55)–(58)](https://arxiv.org/html/1307.3491#S5.SS1). Their calculation concerns the thermal scalar's contribution to genus-one string thermodynamics.

Direct substitution gives

\[
\mathcal L_T e^{-\rho^2/(2\alpha')}=0,
\qquad
\int_0^\infty \rho\,e^{-\rho^2/\alpha'}d\rho=\frac{\alpha'}2,
\qquad
\langle\rho^2\rangle=\alpha'.
\]

Thus the mode has proper width of order \(\ell_s\). Its amplitude is not fixed by this homogeneous linear equation.

For the AdS5 black brane, \(F'(r_h)=4r_h/L^2\), so

\[
r-r_h=\frac{r_h}{L^2}\rho^2+\cdots,
\qquad
\frac{r-r_h}{r_h}\asymp\lambda^{-1/2}
\quad(\rho\asymp\ell_s).
\]

This exterior layer is parametrically different from the interior curvature scale \(r_s/r_h\asymp\lambda^{-1/8}\) in [the current wave analysis](current-string-scale.md). A universal local Rindler mode does not equate those two matching problems.

## What fixes the nonlinear phase

The exact cigar phase is stronger information than a near-tip zero mode. In the coset model, its winding deformation and reflection coefficient are known independently. The generality discussion in [Stringy Horizons and UV/IR Mixing, section 3.4](https://arxiv.org/html/1506.07323#S3.SS4) explicitly distinguishes the established cigar factorization from its proposed extension to other backgrounds.

The mathematical ingredient can be seen in a zero-mode Mellin integral. For \(b,\mu>0\) and \(\operatorname{Re}s>0\),

\[
\int_{-\infty}^{\infty}d\phi\,
e^{-sb\phi-\mu e^{-b\phi}}
=\frac{\mu^{-s}}b\Gamma(s).
\]

Its continuation to imaginary \(s\), and ratios of incoming and outgoing factors, can yield a momentum-log-momentum phase by Stirling's formula. That conclusion uses the complete exponential interaction and its vertex weights over the zero-mode integration range. A quadratic Gaussian mode near one point fixes none of those data. The integral illustrates the necessary information; it is not a derived AdS5 worldsheet amplitude.

Lorentzian continuation is also a substantive step. [Stringy Black Hole Interiors](https://arxiv.org/abs/1908.05000) identifies a difficulty with directly continuing the cigar sine-Liouville winding operator and proposes a fused winding description. That construction is in the solvable two-dimensional setting, not an exact current vertex prescription in the RR-supported AdS5 black brane.

## Planar and current-channel requirements

The thermodynamic thermal-scalar calculation is at genus one. A correction with that genus, without a compensating enhancement, is suppressed by \(g_s^2\) relative to the tree-level boundary two-point function and vanishes in the stated planar limit at fixed coupling. A classical winding background could instead contribute at leading order if its canonical field amplitude scales as \(g_s^{-1}\). Establishing that background is additional information, not a consequence of the linear zero mode.

There is another warning against retaining only that mode. [String Theory in Polar Coordinates](https://arxiv.org/html/1606.06632), especially its introduction and section 10, analyzes the full type-II spectrum in the flat polar limit and motivates cancellation of the genus-one Rindler entropy. It emphasizes that the isolated polar modes do not by themselves reproduce coordinate-invariant observables.

For the selected current, the lowest winding mode with no S5 excitation is an \(SU(4)_R\) singlet. Symmetry therefore forbids a linear charged mixing between that mode and the adjoint R-current gauge field. A singlet condensate can still alter the metric, dilaton, and gauge kinetic terms, or interact with charged higher harmonics. This selection rule does not exclude an effect on the current; it prevents identifying the lowest scalar mode with its full reflection amplitude.

A more controlled cigar approximation also exists at large spacetime dimension: [Halder–Jafferis](https://arxiv.org/abs/2402.00932) use a cigar, sphere and timelike-Liouville description to study Schwarzschild thermodynamics. Large spacetime dimension is distinct from large gauge rank. That result does not supply an error-controlled fixed-AdS5, RR-supported current amplitude.

## Remaining test

An affirmative winding-based argument would need a genus-zero deformation appropriate to the RR background, its exact R-current coupling, and a complex-frequency estimate after continuation. The local mode, a thermodynamic loop, and the exact cigar factor supply different pieces and cannot be substituted for one another.

No such AdS5 current construction was obtained here. Winding remains a possible mechanism, while the binary common-neighborhood proposition remains undecided.
