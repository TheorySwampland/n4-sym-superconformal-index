# Local gravitational backreaction

This route asks whether the localized high-frequency scalar bounce acquires a calculable self-gravity phase whose resummation regulates the selected endpoint before string corrections become important. The available calculations do not give that phase in AdS\(_5\). They do give a local null self-contraction cancellation, a distinction between five- and ten-dimensional gravitational scales, and a precise description of the missing response kernel. Recent bulk-cone work supplies useful formulas but explicitly does not cover higher-dimensional bouncing geodesics.

## Local scale

Use horizon units. For the fixed-dimension wave, take

\[
r=\omega^{-1/3}y,\qquad
t=\omega^{-1}T,\qquad
\mathbf x=\omega^{-1/3}\mathbf X,
\qquad k\sim\omega^{1/3}.
\]

The five-dimensional near-singularity metric obeys

\[
ds_5^2=\ell^2d\hat s_5^2,
\qquad \ell=\omega^{-2/3},
\]

with \(d\hat s_5^2\) the dimensionless Kasner metric used in [string-scale-core.md](string-scale-core.md). A one-quantum wavepacket resolved on this scale has

\[
E_{\rm loc}\sim\omega r\sim\omega^{2/3}=\ell^{-1},
\qquad
b_\perp\sim r/k\sim\ell.
\]

Its radial proper wavelength is also of order \(\ell\). This is a localized packet, not a fluctuation of the homogeneous black-brane mass.

For the fixed \(l=3\) sphere profile, the classical quadratic stress source contains only finitely many sphere harmonics. Projecting the gravitational response onto this profile therefore involves a finite set of five-dimensional fields with masses of order the AdS scale. Their masses are small relative to \(\ell^{-1}\). The natural dimensionless classical response parameter is

\[
\mathfrak g_5=G_5\ell^{-3}
\asymp\frac{\omega^2}{N^2}.
\]

This follows either from \(\nabla^2h\sim G_5T\), with \(T\sim\ell^{-5}\), or from the five-dimensional action after rescaling. A prospective nonzero phase of this order would become large at \(\omega\sim N\). This is power counting, not a computation of its coefficient or sign.

A packet localized on the sphere as well would instead involve

\[
\mathfrak g_{10}=G_{10}\ell^{-8}
\asymp\frac{\omega^{16/3}}{N^2},
\qquad \omega_{\rm grav,10}\sim N^{3/8}.
\]

Such localization requires angular momenta growing with \(\ell^{-1}\), and is not the fixed sphere profile of \(O_3\). Unrestricted ultraviolet Kaluza-Klein loops can nevertheless exhibit ten-dimensional power counting, so the classical projected-source estimate must not be presented as a bound on every quantum correction.

At the candidate string onset \(\omega_s\sim N^{3/16}\),

\[
\mathfrak g_5(\omega_s)\sim N^{-13/8},
\qquad
\mathfrak g_{10}(\omega_s)\sim N^{-1}.
\]

Thus ordinary local gravitational power counting does not produce an earlier strong-backreaction scale. This does not exclude nonlocal or complex-contour enhancements; bounding their coefficients is part of the unresolved problem.

## First response kernel

With \(g=g_0+\kappa h\), \(\kappa^2=32\pi G_D\), and linear coupling \((\kappa/2)\int h_{\mu\nu}T^{\mu\nu}\), integrating a quadratic graviton action formally gives

\[
\delta S_C^{(2)}=-\frac{\kappa^2}{8}
\int_C dV_X\int_C dV_{X'}\,
T^{\mu\nu}(X)
(\mathcal K_C^{-1})_{\mu\nu\rho\sigma}(X,X')
T^{\rho\sigma}(X').
\]

Here \(\mathcal K_C\) includes gauge fixing and the thermal state/contour boundary conditions; the formula uses the convention \(S_h=\tfrac12h\mathcal K_Ch\). A physical open-line calculation also needs endpoint terms, constraints, and ultraviolet subtraction. Writing this quadratic form does not determine it for the bounce.

There is an explicit cancellation in its simplest proposed local approximation. The flat de Donder numerator contracts to

\[
p^\mu p^\nu P_{\mu\nu\rho\sigma}p'^\rho p'^\sigma
=(p\cdot p')^2-\frac{p^2p'^2}{D-2}.
\]

It vanishes for parallel null momenta. Therefore a straight null segment cannot acquire a self-delay by replacing this tensor contraction with a positive number \(E_{\rm loc}^4\). A nonzero coefficient must arise from the curved and nonlocal kernel, interactions between distinct legs, finite mass corrections, or other terms in the complete calculation.

For two distinct high-energy rays, the flat gravitational eikonal \(G_Ds/b^{D-4}\) has the dimensional size \(G_D\ell^{2-D}\) when \(s\sim\ell^{-2}\), \(b\sim\ell\). But at the reflection region \(E_{\rm loc}\ell=O(1)\). There is no local geometric-optics separation that would justify using that flat collision formula to calculate the numerical coefficient. The fixed-dimension scalar reflection has to be retained as a wave problem.

The unresolved object is consequently a gauge-invariant contraction of the thermal curved graviton propagator with the scalar response on the inherited complex contour. Its real-time positive spectral representation does not fix the real part of \(i\delta S_C^{(2)}\) after continuation. A result for one tensor channel or one pair of legs would also require control of the complementary contributions before yielding an upper bound.

## Recent self-force calculation

[Batra, 2610.22478](https://arxiv.org/html/2610.22478), Sections 3.1–3.2, derives for a real nonprompt null ray

\[
\delta S_{\rm total}=-\frac E2\delta T_{\rm start},
\qquad
G_\eta\sim\int_0^\infty dE\,E^{2\Delta-d}
e^{-iET_b+(i/2)c_\eta G_NE^2}.
\]

Real time delay gives an oscillatory quadratic phase; radiation can add damping in that causal setup. The paper explicitly excludes higher-dimensional bouncing geodesics from this argument because they enter the high-curvature region.

Its Appendix C does provide an exterior AdS\(_5\) tensor-emission kernel:

\[
\mathcal A_{\omega_g}
=\frac{i\sqrt{32\pi G_N}\,E b^2}{\pi\sqrt3}
\int_{r_{\min}}^\infty
\frac{R_{\omega_g}^{*}(r)\cos[\omega_g t(r)]}
{r^2\sqrt{1-b^2f(r)/r^2}}\,dr,
\]

\[
(r^3fR')'+r^3(\omega_g^2/f-8/r^2)R=0,
\qquad R\sim r^{-4}.
\]

The source trajectory, harmonic, and normalization are those of that exterior spherical problem. This demonstrates a calculable kernel at fixed real impact parameter. It supplies neither the shrinking-impact-parameter limit \(b\sim\omega^{-2/3}\) nor the complex trajectory and complete channel sum required here. In particular, replacing the conjugation in a real emission probability by an unexplained complex continuation would not establish damping.

## Two-dimensional comparison

[Batra, Levine and Shenker, 2609.32071, Section 4.1](https://arxiv.org/html/2609.32071#S4.SS1) obtains a backreacted bounce integral of the form

\[
G_{1,0}\sim\int d\widetilde\omega\,
\widetilde\omega^{2\mu}
e^{-i\widetilde\omega(t-t_c)+G_N\gamma(\beta)\widetilde\omega^2}.
\]

For their large black-hole branch, \(\operatorname{Re}\gamma>0\); the derived steepest contour has
\(\arg\widetilde\omega=-(\pi+\arg\gamma)/2\). The endpoint then scales as \(G_N^{-\mu-1/2}\). The leading correction comes from black-hole entropy and the canonical energy saddle, with the near-turning-point contribution suppressed. This is a codimension-one junction calculation, not the localized transverse response in five dimensions. Its value here is methodological: the phase and frequency contour must be derived together, and the coefficient need not be damping on the original real frequency axis.

[2610.31610, Section 4](https://arxiv.org/html/2610.31610#S4) instead averages an AdS\(_3\) defect-state response over a Gamma distribution. It does not provide the missing self-force kernel. Its real-delay damping likewise has no automatic sign after complex continuation.

## Outcome

The local null cancellation and scale analysis are concrete results. They do not yield a nonzero \(G_N\omega^q\) phase for the specified bounce. Known real bulk-cone and two-dimensional bounce calculations identify how such a phase can be obtained in their settings, but neither is uniform in the high-curvature, shrinking-impact-parameter regime needed here.

Within ordinary local power counting, string effects become important while gravitational response parameters are still small. Pursuing a gravitational regulator at \(\omega\sim N\) or \(N^{3/8}\) would therefore first require control of the intervening string regime. No pre-string-scale self-gravity resummation, definite complex damping sign, or polynomial bound on the exact SYM endpoint has been established.
