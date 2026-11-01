# Nonstatic current and the infrared bound

## Result

The external zero Matsubara mode is time independent and has no retarded discontinuity, but subtracting it locally creates an ultraviolet spatial singularity that was canceled in the full correlator. Direct subtraction is therefore poorly suited to the spatial integral and angular inversion used here. Differentiating the original correlator in time removes that mode without introducing the artificial singularity, and the original response can be recovered from integration constants on its physical strip.

This permits the positive KK estimate to focus on nonstatic external current sectors, whose screening energies satisfy \(E\geq2\pi T\). It does not replace all internal scalar denominators by a nonstatic gap. The current is composite, and static scalar modes still affect its nonstatic matrix elements. There is nevertheless a useful exact spatial cancellation: covariantly constant scalar modes drop out of the integrated bosonic current vertex. The blanket scalar-amplitude bound in [the Yukawa force estimate](yukawa-force-bound.md) therefore controls some directions that need not be controlled directly for this observable.

## Static projection and spatial singularity

At fixed nonzero spatial separation, write the Euclidean correlator as

\[
G_E(\tau,\mathbf x)
=T\sum_{n\in\mathbb Z}e^{i\omega_n\tau}G_n(\mathbf x),
\qquad \omega_n=2\pi nT,
\]

with the usual regulated or distributional interpretation. Its zero-frequency contribution

\[
G^{(0)}(\mathbf x)=T\int_0^\beta d\tau\,G_E(\tau,\mathbf x)
\tag{1}
\]

is independent of \(\tau\). At fixed \(\mathbf x\neq0\), this term has a constant continuation in time and makes no contribution to the current commutator. It is a projection in Euclidean frequency, not an isolation of physical zero-energy transitions: \(G_n\) at \(n=0\) also contains dispersive contributions from nonzero real frequencies.

The leading spatial singularity of (1) follows exactly from the vacuum-normalized current OPE. For the spatial component,

\[
G_{11,\mathrm{vac}}^E(\tau,\mathbf x)
=\frac1{(\tau^2+r^2)^3}
-\frac{2x_1^2}{(\tau^2+r^2)^4}.
\]

The two ends of the thermal interval together reproduce the full vacuum \(\tau\)-integral at small \(r\). Using

\[
\int_{\mathbb R}\frac{d\tau}{(\tau^2+r^2)^3}
=\frac{3\pi}{8r^5},\qquad
\int_{\mathbb R}\frac{d\tau}{(\tau^2+r^2)^4}
=\frac{5\pi}{16r^7},
\]

gives

\[
G_{11}^{(0)}(\mathbf x)
\sim\frac{\pi T}{8r^5}
\left(3-5\frac{x_1^2}{r^2}\right),
\qquad
\overline G_{11}^{(0)}(r)\sim\frac{\pi T}{6r^5}.
\tag{2}
\]

The Euclidean trace similarly has \(G_{\mathrm{tr}}^{(0)}(r)\sim3\pi T/(4r^5)\). By contrast, the complete local correlator at \(0<\tau<\beta\) is regular at \(r=0\). The nonstatic sum must cancel (2).

Consequently neither \(G^{(0)}\) nor \(G_E-G^{(0)}\) is separately ordinarily integrable at the spatial origin. A renormalized projected distribution can be defined, but its contact extension must be kept consistently with the complementary sector. The fact that a static spatial background connection is pure gauge constrains the source-completed static response; it does not justify discarding (2) before that extension and its seagull terms are included.

Direct subtraction also damages the angular analytic structure. In \(z=\tau+i x_E=rw\), \(\bar z=r/w\), the artificial singularity at \(x_E=0\) occurs at \(w=\pm1\), inside the original OPE angular annulus for \(r<1\). Thus the subtracted local function cannot simply replace the original trace in the previously derived angular inversion formula.

## Differentiation instead of subtraction

Time differentiation kills (1) as a distribution and preserves the separated-point analytic domain of the original correlator. It does not require separately defining its divergent spatial integral. The problem's locally uniform spatial and planar limits on \(S\) imply locally uniform convergence of their time derivatives by Cauchy's formula. Thus this operation is compatible with the specified integrated response on its physical strip.

For positive KK control, use the descendant two-point function

\[
G_{DD}^E(\tau,\mathbf x)
=\langle\partial_\tau j_1(\tau,\mathbf x)
\partial_\tau j_1(0)\rangle
=-\partial_\tau^2G_{11}^E(\tau,\mathbf x).
\tag{3}
\]

Its reflected KK measure is \(\omega_n^2d\mu_n(E)\). The \(n=0\) sector vanishes, and every remaining sector satisfies \(E\geq|\omega_n|\geq2\pi T\). This uses the causal screening bound established in [thermal angular analyticity](thermal-angular.md), following [Caron-Huot–Moore, arXiv:2209.02641v2, Section II and footnote 1](https://arxiv.org/html/2209.02641v2). The extra derivative raises the local UV dimension from three to four, so its positive norm has short-distance order \(s^{-8}\), rather than \(s^{-6}\).

With \(\tau=\beta(1/2+iz)\), the dimensionless spatial integral of (3), multiplied by \(\beta^5\), is \(C_\lambda''(z)\). If that exact second derivative extends holomorphically to \(\Omega_\epsilon\), the original response is recovered there by

\[
F_\lambda(z)=C_\lambda(z_0)
+C_\lambda'(z_0)(z-z_0)
+\int_{z_0}^{z}(z-w)D_\lambda(w)\,dw,
\tag{4}
\]

where \(D_\lambda=C_\lambda''\) on \(S\), \(z_0=1/2\), and the integral follows the straight segment in the star-shaped domain. Equation (4) agrees with \(C_\lambda\) on \(S\). It is an analysis of the original observable, not a new frequency-dependent subtraction or normalization.

This removes an external static ambiguity, including any genuinely time-constant Wightman contribution. It does not resolve continuation by a finite number of nonstatic modes. Every finite Matsubara sum is entire and periodic in \(\tau\), so its two KMS-edge continuations have zero commutator. The nonzero retarded function, and its possible bounce, arise from the nonuniform infinite-frequency sum. Differentiation does not eliminate that resummation problem.

## Static constituents of a nonstatic current

The scalar contribution to one charged current pair is

\[
J_i=q\bigl(XD_iY-YD_iX\bigr).
\]

In a trivial gauge background, Fourier expansion gives at zero external spatial momentum

\[
J_{i,n}(\mathbf0)
=2iqT\sum_m\int_{\mathbf p}
p_iX_m(-\mathbf p)Y_{n-m}(\mathbf p).
\tag{5}
\]

Even for \(n\neq0\), the terms \(m=0\) and \(m=n\) contain a static scalar. The spatially homogeneous constituent \(\mathbf p=0\) vanishes at this vertex, while soft nonzero momenta remain.

For one canonically normalized real scalar pair of common infrared mass \(M\), the free separated bubble is

\[
G_{E,ii}(i\omega_n,\mathbf0)
=4q^2d_AT\sum_m\int_{\mathbf p}
\frac{p_i^2}
{(p^2+M^2+\omega_m^2)(p^2+M^2+\omega_{n-m}^2)}.
\]

The mixed static/nonstatic part is

\[
G_{ii}^{\mathrm{mix}}
=8q^2d_AT\int_{\mathbf p}
\frac{p_i^2}{(p^2+M^2)(p^2+M^2+\omega_n^2)}.
\tag{6}
\]

For clarity, all these formulas describe the unnormalized scalar-pair contribution; division by \(C_J\), and summation over the physical charge pairs, gives its contribution in the unit's normalization. Source seagull contact terms are not part of this separated bubble.

Inside an infrared ball \(|\mathbf p|<\Lambda\), the integrand is bounded uniformly in \(M\geq0\) by its massless value. At \(M=0\), angular integration gives exactly

\[
G_{ii}^{\mathrm{mix}}\big|_{p<\Lambda}
=\frac{4q^2d_AT}{3\pi^2}
\left[\Lambda-|\omega_n|\arctan\frac{\Lambda}{|\omega_n|}\right]
=\frac{4q^2d_AT}{9\pi^2}
\frac{\Lambda^3}{\omega_n^2}
+O\!\left(\frac{\Lambda^5}{\omega_n^4}\right).
\tag{7}
\]

Thus the crude curvature-mass inverse is absent in this current calculation. The spatial vertex and the nonstatic partner provide an explicit infrared cancellation. Other Matsubara terms are also infrared safe at fixed nonzero external \(n\). In a trivial fixed gauge background, the full free Gaussian current trace, before selecting its mixed static terms, bounds the positive interacting scalar measure through the conditional-Gaussian estimate in [quantum source bound](quantum-source-bound.md), retaining arbitrary nonnegative scalar commutator coupling. It is not a bound for the dynamical gauge and Yukawa theory.

## Covariant zero mode

The direct homogeneous-mode cancellation has an exact covariant form for the flat-space zero-momentum observable. On a flat periodic spatial box, or with vanishing boundary terms in flat space, integration by parts gives

\[
\int d^3x\,J_i=2q\langle X,D_iY\rangle,
\qquad D_i^\dagger=-D_i.
\tag{8}
\]

For \(K_{\mathrm{sp}}=\sum_jD_j^\dagger D_j\), let \(P_0\) project onto its kernel. Positivity implies \(D_iP_0=0\), and antisymmetry then gives \(P_0D_i=0\). Hence

\[
B_iP_0=P_0B_i=0,\qquad B_i=2D_i.
\tag{9}
\]

The integrated bosonic current directly couples only the complement of the covariantly constant scalar subspace. This is one reason the full bound on \(\sum X^2\) is stronger than necessary for the target.

It does not make the static sector disappear from the dynamics. A constant color Cartan matrix need not be covariantly constant in a general gauge background. The current contains gauge vertices such as \(\operatorname{tr}X[A_i,Y]\), which in frequency space include \(X_0A_\ell Y_{n-\ell}\). Static scalar backgrounds also change off-diagonal masses and Yukawa matrix elements. General time-dependent gauge backgrounds mix Matsubara labels in the colored kinetic operator. The physical current's screening gap cannot be assigned separately to every colored constituent.

## Remaining control

The external static projection can be avoided by studying a time derivative of the exact response, and true covariantly constant scalar modes decouple from its direct integrated spatial vertex. These are useful restrictions on the infrared estimate that is actually needed.

A complete argument must nevertheless control the nonstatic current's screening residues uniformly in \(N\), retain the gradient and Ward cancellations in the interacting measure, and justify the infinite Matsubara resummation on the prescribed continuation. The spectral gap controls the location of nonstatic screening support, not its amplitude. Replacing every inverse kinetic operator in the Yukawa completion by \((2\pi T)^{-2}\) would discard the static internal contributions visible in (5) and is unjustified.
