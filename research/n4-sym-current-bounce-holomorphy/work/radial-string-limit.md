# Radial string limit at the classical bounce

The classical zero-spatial-momentum radial null ray in the AdS5 black brane has a flat Penrose limit: its transverse tidal matrix and limiting five-form flux vanish. The resulting quadratic light-cone string modes are free and do not generate a curvature-induced frequency-logarithm phase. This is a local statement on the classical background away from the singular endpoint. It does not determine the string matching across that endpoint or imply persistence of the exact finite-coupling bounce.

Nonradial rays behave differently. Any fixed nonzero boundary momentum produces an inverse-square tidal plane wave near the singularity, with Bessel indices \(5/6\) and \(1/6\). That limit does not commute with setting the boundary momentum to zero. The local singular mode equations also leave a crossing prescription undetermined.

## Classical geometry and tidal definition

Use the ten-dimensional classical black-brane metric with constant dilaton,

\[
ds^2=-F(r)dt^2+\frac{dr^2}{F(r)}
+\frac{r^2}{L^2}d\mathbf x_3^2+L^2d\Omega_5^2,
\qquad
F(r)=\frac{r^2}{L^2}\left(1-\frac{r_h^4}{r^4}\right).
\]

Einstein and string frames differ only by a constant here. Let \(u\) be an affine null parameter and \(e_I\) a parallel orthonormal screen frame. In the Brinkmann convention

\[
ds_{\rm P}^2=2du\,dv+dX_I dX_I
+A_{IJ}(u)X^I X^Jdu^2,
\]

the profile is \(A_{IJ}=-R_{\mu\nu\rho\sigma}\dot\gamma^\mu e_I^\nu\dot\gamma^\rho e_J^\sigma\). This covariant characterization is established in [Blau–Borunda–O'Loughlin–Papadopoulos](https://arxiv.org/abs/hep-th/0312029). It extracts the curvature components seen by null geodesic deviation, not every curvature component of the original spacetime.

## Radial null ray

For a ray with fixed \(\mathbf x\) and fixed position on \(S^5\), the conserved energy and null constraint give

\[
E=F(r)\dot t,
\qquad
\dot r^{\,2}=E^2,
\qquad
r(u)=r_0\pm E(u-u_0).
\]

The radial coordinate is exactly affine-linear, including across the horizon when regular coordinates are used. In ingoing Eddington–Finkelstein coordinates, followed by the standard Penrose scaling, the Rosen transverse metric is

\[
ds_{\rm P}^2=2du\,dv
+\frac{r(u)^2}{L^2}d\mathbf y_3^2
+L^2d\mathbf z_5^2.
\]

The boundary-space Rosen scale factor is \(a(u)=r(u)/L\). Transforming to Brinkmann coordinates \(X_i=a(u)y_i\) gives

\[
A_{ij}(u)=\frac{\ddot a(u)}{a(u)}\delta_{ij}=0,
\qquad
A_{AB}(u)=0
\quad\text{for the five sphere directions}.
\]

Thus

\[
\boxed{A_{IJ}(u)=0\qquad(r(u)\ne0).}
\]

The classical self-dual five-form is proportional to the AdS5 and sphere volume forms. Its Penrose limit retains only components with one null \(u\) index and four screen indices. For a null ray wholly within AdS5, there are only three AdS5 screen directions; the AdS volume term requires the second null direction, while the sphere volume has no \(u\) leg. Both terms vanish in the limit. The dilaton remains constant.

This is the planar-AdS version of the flat radial Schwarzschild limit discussed in [The Universality of Penrose Limits near Space-Time Singularities](https://arxiv.org/abs/hep-th/0403252). The calculation above uses the black-brane metric directly.

### The endpoint is not removed

The original radial geodesic reaches \(r=0\) at finite affine parameter. The Rosen-to-Brinkmann transformation becomes singular there because \(a(u)=0\). The flat Brinkmann metric could be extended mathematically, but the local Penrose limit does not select that extension as the physical continuation of the black-brane string background.

The distinction is visible in the original curvature: black-brane Weyl components grow as \(r_h^4/(L^2r^4)\), even though their radial null tidal contraction cancels. Hence the vanishing profile is not a bound on the terms omitted from the Penrose expansion near the endpoint. The separate [current string-scale analysis](current-string-scale.md) treats the radial wave and its string-scale matching region.

## Quadratic worldsheet consequence

Choose light-cone gauge \(u=\alpha'p^+\tau\), with \(\sigma\) of period \(2\pi\). A bosonic transverse Fourier oscillator satisfies

\[
\frac{d^2X_n^I}{d\tau^2}
+\left[n^2\delta_{IJ}
-(\alpha'p^+)^2A_{IJ}(\alpha'p^+\tau)\right]X_n^J=0.
\]

For the radial classical limit this reduces to

\[
\ddot X_n^I+n^2X_n^I=0.
\]

There is no tidal oscillator production on a regular segment of this limiting geometry. After the usual flat-background normalization, the local curvature contribution to the quadratic determinant is trivial. In particular, this approximation supplies no universal phase proportional to \(\omega\log\omega\) of the kind obtained from an exact string reflection factor in other backgrounds.

This conclusion concerns the local oscillator problem. A singular-endpoint matching operator, boundary normalization, finite-width corrections to the Penrose expansion, and the completed background have not been computed. None can be replaced by extending the free mode equation across the endpoint by fiat.

## Nonradial comparison

Now allow boundary momentum along \(x_1\), with no sphere motion:

\[
P=\frac{r^2}{L^2}\dot x_1,
\qquad
\dot r^{\,2}=E^2-P^2+P^2\frac{r_h^4}{r^4}.
\]

The two transverse boundary directions \(x_2,x_3\) have Jacobi scale factor \(r/L\). Differentiating the radial equation gives

\[
\ddot r=-2P^2\frac{r_h^4}{r^5},
\qquad
A_\perp=\frac{\ddot r}{r}
=-2P^2\frac{r_h^4}{r^6}.
\]

There are three screen directions within AdS5. Since the geodesic is null within its Einstein factor, \(R_{\mu\nu}\dot\gamma^\mu\dot\gamma^\nu=0\), so their profile trace vanishes. The remaining direction therefore has

\[
A_\parallel=4P^2\frac{r_h^4}{r^6}.
\]

The sphere profile and limiting five-form remain zero. In a suitable parallel frame,

\[
\boxed{
A_{IJ}=\frac{P^2r_h^4}{r^6}
\operatorname{diag}(4,-2,-2,0,0,0,0,0).
}
\]

For any fixed \(P\ne0\), the near-singularity radial equation gives

\[
r^3\sim3|P|r_h^2|u-u_s|,
\]

and hence

\[
A_{IJ}\sim\frac1{9(u-u_s)^2}
\operatorname{diag}(4,-2,-2,0,0,0,0,0).
\]

The corresponding light-cone oscillator equations are scale-invariant:

\[
\ddot X_n+\left(n^2-\frac a{\tau^2}\right)X_n=0,
\qquad
a_\parallel=\frac49,
\qquad a_\perp=-\frac29.
\]

Solutions are \(\sqrt{|\tau|}\,J_\mu(n|\tau|)\) and \(\sqrt{|\tau|}\,Y_\mu(n|\tau|)\), with

\[
\mu_\parallel=\sqrt{\frac14+\frac49}=\frac56,
\qquad
\mu_\perp=\sqrt{\frac14-\frac29}=\frac16.
\]

The near-endpoint powers are \(|\tau|^{4/3},|\tau|^{-1/3}\) in the defocusing direction and \(|\tau|^{2/3},|\tau|^{1/3}\) in each focusing direction. These formulas determine local bases on either side; they do not identify the two bases across \(\tau=0\).

### Noncommuting radial limit

For \(|P|<E\), the singular term becomes dominant only below

\[
\frac{r_{\rm cross}}{r_h}
\sim\left(\frac{P^2}{E^2-P^2}\right)^{1/4}.
\]

As \(P/E\to0\), this region shrinks toward the singularity. Setting \(P=0\) first gives the exactly vanishing profile; taking \(r\to0\) first at fixed nonzero \(P\) gives the inverse-square profile. The zero-spatial-momentum current has a radial classical principal characteristic, so the latter limit cannot be substituted for its local leading characteristic problem. A BMN limit with sphere angular momentum likewise selects a different ray and operator scaling regime.

## Singular mode matching is additional data

The local inverse-square ODE does not supply a unique physical crossing prescription. [Papadopoulos–Russo–Tseytlin, section 6.6](https://arxiv.org/html/hep-th/0211289#S6.SS6) chooses an analytic contour below the singularity and obtains trivial oscillator scattering in its model; zero-mode matching needs an additional prescription. This is a specified continuation, not a consequence of the local profile alone.

[Craps–De Roo–Evnin, sections 3–5](https://arxiv.org/html/0812.2900) instead studies real smooth resolutions with no extra scale. When a modewise limit exists, a real nonzero matching parameter \(q\) remains dependent on the resolution. For a focusing equation with Bessel index \(\mu\), its Bogoliubov coefficient is

\[
\beta_n=
\frac{i(e^{-i\pi\mu}+q^2e^{i\pi\mu})}
{2q\sin(\pi\mu)},
\]

independent of oscillator number. Applying this formula to \(\mu=1/6\) gives

\[
|\beta_n|^2=q^2+1+q^{-2}\geq3.
\]

The total excitation sum \(\sum_{n\geq1}n|\beta_n|^2\) then diverges. This excludes finite-energy crossing within that real, scale-only, diagonal resolution class, even if every fixed oscillator has a limit. It is not an exclusion of the full AdS5 string completion, a complex-frequency reflection amplitude, or a resolution with additional scales or coupled channels. The defocusing direction of the present profile is not needed for this restricted obstruction.

## Corrected radial geometry

Radial flatness was derived from the classical relation \(g_{tt}g_{rr}=-1\) and the linear transverse scale factor. It is not an all-orders statement in \(\alpha'\). For a general corrected string-frame metric

\[
ds^2=-\mathcal A(r)dt^2+\mathcal B(r)dr^2
+a(r)^2d\mathbf x^2+\cdots,
\]

a radial null geodesic obeys \(\dot r=\pm E/\sqrt{\mathcal A\mathcal B}\), and its transverse profile is

\[
A_\perp(u)=\frac{E^2}{\mathcal A\mathcal B}
\left[
\frac{a''(r)}{a(r)}
-\frac{a'(r)}{2a(r)}\partial_r\log(\mathcal A\mathcal B)
\right].
\]

Primes here denote radial derivatives. The classical values \(a=r/L\) and \(\mathcal A\mathcal B=1\) give zero. Corrected warp factors and sphere/dilaton profiles can change the result. A finite higher-derivative truncation does not determine these profiles in the string-scale core.

The radial Penrose limit therefore provides a useful negative diagnostic for a proposed universal tidal mechanism: the leading classical radial oscillator determinant cannot supply the required nonlinear frequency phase. A string matching calculation would have to obtain the complete connection data and their coupling to the current channel. This is not permission to impose an independent boundary condition at the future singularity: the retarded response is fixed by the exterior thermal problem, and any complex connection data must be inherited from it. The [string-scale analysis](current-string-scale.md) identifies the different scaling problem; neither local limit computes those data.

The [subsequent quartic calculation](radial-string-interaction.md) establishes a nonzero interaction beyond this flat quadratic limit. In true null Fermi coordinates, the black-brane term is \(g_{uu}|_{V=0}=2r_h^4(X^2)^2/(3L^2u^6)+O(X^6)\), and the pure AdS contribution cancels exactly. Its local bosonic strength reproduces the current's \(\lambda^{-3/2}\nu^4\) scale. The complete Green–Schwarz/current matrix element and its global connection remain uncomputed, so the quadratic diagnostic above is not a statement that every radial string interaction vanishes.
