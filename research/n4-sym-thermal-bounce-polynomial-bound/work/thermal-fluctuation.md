# Thermal fluctuation and bounce averaging

This route tests whether canonical energy fluctuations, or local stress fluctuations, can supply a polynomial regulator of the quartic classical bounce in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). The global canonical mechanism is incompatible with the prescribed order of limits as a standalone regulator: its width disappears in the sphere-to-flat limit at each fixed rank. Local fluctuations survive that limit, but their real-time positivity does not fix the sign of the continued influence functional. No bound on the exact SYM endpoint is obtained.

## Global canonical mode

The bath inverse temperature $\beta$ is a fixed parameter, not a random variable. A possible averaging model instead assigns an effective microcanonical inverse temperature $\beta_{\mathrm{eff}}(E)=\partial_E S(E)$ to the fluctuating total energy. Identifying a correlator in an energy shell with the classical black-brane correlator at this effective temperature is an additional semiclassical/ensemble-equivalence assumption.

At finite volume the canonical identity is exact:

\[
\operatorname{Var}_\beta E=\partial_\beta^2\log Z=T^2C_V,
\qquad C_V=\partial_T\langle E\rangle.
\]

Use the ordinary extensive conformal plasma equation of state

\[
p_N(T)=\mathfrak p_N T^4,
\qquad
\log Z=\mathfrak p_NVT^3+o(V),
\qquad
C_V=12\mathfrak p_NVT^3+o(V).
\tag{1}
\]

Only a finite positive $\mathfrak p_N$ at each fixed rank is needed for the volume argument. Its uniform rank dependence is not assumed. Equation (1) is the standard thermodynamic regime invoked by the proposed energy-averaging mechanism, rather than a new consequence of the problem's minimal finite-rank physical inputs. The leading strong-coupling result is $\mathfrak p_N\sim\pi^2N^2/8\sim\pi^2c_N/2$; see [Gubser, Klebanov and Tseytlin, hep-th/9805156v4](https://arxiv.org/html/hep-th/9805156v4), sections 1–2.

Around the canonical saddle, $\partial_E\beta_{\mathrm{eff}}=-\beta^2/C_V$. Linearizing the effective temperature therefore gives

\[
\operatorname{Var}\!\left(\frac{\delta\beta_{\mathrm{eff}}}{\beta}\right)
\simeq\frac1{C_V}.
\tag{2}
\]

For $S^3_R$, $V=2\pi^2R^3$. In the leading strong-coupling plasma,

\[
C_V\sim12\pi^4c_N(R/\beta)^3,
\qquad
\frac{\sigma_{\beta_{\mathrm{eff}}}}\beta
\asymp c_N^{-1/2}(R/\beta)^{-3/2}.
\tag{3}
\]

The fluctuation of the dimensionless bounce location is correspondingly $\delta z_b=z_b\,\delta\beta_{\mathrm{eff}}/\beta$. Its width tends to zero as $R/\beta\to\infty$ at every fixed $N$. Holding a sphere size fixed while sending $N$ large would be a different observable from the one specified in the problem.

The same conclusion follows directly from density concentration: $\operatorname{Var}(E/V)=O(V^{-1})$ under (1). Under the usual local ensemble-equivalence assumption, averaging a smooth physical-strip correlator over this global mode reduces to the correlator at the limiting energy density. Continuing before taking the thermodynamic limit can fail to commute with this operation near a singularity. Such a failure does not change the definition in #117, which takes the physical-strip local limit first.

## Gaussian pole model

Even granting a favorable prescription for averaging the classical pole does not produce a volume-uniform estimate. Let $\chi=\delta\beta_{\mathrm{eff}}/\beta$ be Gaussian with variance $\sigma^2=C_V^{-1}$ and model a quartic pole by

\[
\mathcal G_\sigma(z)
=\int_{\mathbb R}\frac{e^{-\chi^2/(2\sigma^2)}}{\sqrt{2\pi}\sigma}
\frac{A\,d\chi}{[z-z_b(1+\chi)]^4}.
\tag{4}
\]

At $z=z_b$ this is not an ordinary convergent integral: the real integration contour goes through a fourth-order pole. The model already needs an analytic boundary-value or finite-part prescription. For the symmetric Gaussian, its Hadamard finite part is

\[
\operatorname{Fp}\int_{\mathbb R}
\frac{e^{-\chi^2/(2\sigma^2)}}{\sqrt{2\pi}\sigma}\frac{d\chi}{\chi^4}
=\frac1{3\sigma^4}.
\]

For example, integration by parts first gives $\operatorname{Fp}\int P_\sigma(\chi)\chi^{-2}d\chi=-\sigma^{-2}$, and a second application using $P_\sigma''=(\chi^2/\sigma^4-\sigma^{-2})P_\sigma$ gives the displayed result. Thus this prescribed model gives

\[
\mathcal G_\sigma(z_b)=\frac{A}{3z_b^4\sigma^4}
=-\frac{4A}{3}C_V^2.
\tag{5}
\]

Its magnitude scales as $c_N^2(R/\beta)^6$ in the plasma approximation. The apparent polynomial in rank has a coefficient diverging in the required flat limit. Smooth prefactors or linearized changes in the pole residue do not alter this leading width dependence. Equation (5) is a model calculation, not an estimate of the exact finite-volume or flat-space correlator.

Consequently global energy averaging cannot by itself explain finite-rank bounce regularity after the prescribed thermodynamic limit. It may regulate a finite-volume approximation with an additional continuation prescription, but that is insufficient for this task.

## Local fluctuation

Local stress fluctuations are not removed by global volume concentration. For a smooth energy-density average on a scale $L\gg\beta$, the leading equilibrium susceptibility estimate is

\[
\operatorname{Var}(\delta e_L)
\simeq T^2\frac{\partial e}{\partial T}\int d^3x\,f_L(x)^2,
\qquad \int f_L=1,
\]

where $f_L=L^{-3}f(x/L)$. With $e=3\mathfrak p_NT^4$, the inferred temperature fluctuation has the scale

\[
\operatorname{Var}(\delta T_L/T)
\simeq\frac{\int f^2}{12\mathfrak p_N(TL)^3}.
\tag{6}
\]

This is a coarse-grained long-wavelength approximation, not the variance of the unsmeared local energy density; the latter has ultraviolet singularities. At fixed $L/\beta$, the local variance can remain of order $c_N^{-1}$ as the total volume goes to infinity. It is therefore a legitimate distinct mechanism to investigate. Replacing $V$ by an arbitrarily chosen thermal-cell volume in (3), however, does not derive a fluctuation of the bounce location. One must first find the gauge-invariant response of the specified continued correlator to the inhomogeneous stress fluctuation.

## Complex noise kernel

For a real stochastic stress fluctuation $\xi$ with Gaussian covariance $\mathcal N$, the analytic characteristic functional is

\[
\left\langle e^{i\int J\xi}\right\rangle
=\exp\!\left[-\frac12 J\mathcal N J\right].
\tag{7}
\]

The contraction is bilinear. On real smearings, the symmetric stress covariance is positive because it is the variance of a Hermitian smeared operator. Its occurrence in the quadratic influence action and its Gaussian stochastic representation are described in [Hu and Verdaguer, 0802.0658v1](https://arxiv.org/html/0802.0658v1#S4.SS2), sections 3.2 and 4.2. That construction does not make (7) a positive quadratic form on arbitrary complex source functions.

Writing $J=J_R+iJ_I$ gives

\[
\left|\left\langle e^{i\int J\xi}\right\rangle\right|
=\exp\!\left[-\frac12
\left(J_R\mathcal N J_R-J_I\mathcal N J_I\right)\right].
\tag{8}
\]

Positivity of $J^*\mathcal N J$ therefore does not determine damping on a continued contour. A real source gives damping; a purely imaginary source gives enhancement; a source proportional to $e^{i\pi/4}$ gives a pure phase. To use a fluctuation mechanism at the bounce, the continued response kernel and the sign of the real part in (8) have to be calculated.

Temperature rescaling illustrates this issue without any tensor algebra. The retarded bounce location is $t_b=(1+i)\beta/2$. For real Gaussian $\delta\beta_{\mathrm{eff}}$,

\[
\delta t_b=\frac{1+i}{2}\delta\beta_{\mathrm{eff}},
\qquad
\left\langle e^{i\omega\delta t_b}\right\rangle
=\exp\!\left[-\frac{i\omega^2}{4}
\operatorname{Var}(\delta\beta_{\mathrm{eff}})\right]
\tag{9}
\]

for real frequency $\omega$. Replacing $(\delta t_b)^2$ by $|\delta t_b|^2$ would incorrectly turn this phase into damping. The frequency contour appropriate to the full continuation must itself be derived; (9) is a check of the simple linear rescaling model, not a choice of contour for the exact correlator.

A pure phase does not rule out a polynomial point estimate. Oscillatory integration can have a finite analytic boundary value, as (5) illustrates. But real-time noise positivity supplies neither the required oscillatory prescription nor a bound on its error or on the rest of the correlator.

## Hydrodynamic scope

For a conformal fluid, the leading stochastic constitutive stress has covariance

\[
\langle\tau_{ij}(x)\tau_{kl}(x')\rangle
=2T\eta\left(
\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}
-\frac23\delta_{ij}\delta_{kl}\right)\delta^{(4)}(x-x').
\tag{10}
\]

This is the long-distance white-noise model in [Kovtun, 1205.5040v1](https://arxiv.org/html/1205.5040v1#S4.SS2), section 4.2, not the full thermal stress two-point function at arbitrary separations. At strong coupling, $\eta=\pi N^2T^3/8$ and hydrodynamic fluctuations generate calculable relative-$N^{-2}$ low-frequency corrections; [Kovtun and Yaffe, hep-th/0303010v1](https://arxiv.org/html/hep-th/0303010v1#S4), section IV, gives the SYM example.

Low-frequency noise can in principle modulate a high-frequency probe, so the difference between the two frequencies is not by itself a no-go. What is absent here is the map from those long-wavelength fluctuations to a finite, gauge-invariant complex bounce-delay kernel. Evaluating the local delta function on a complex geodesic is not such a map. The white-noise approximation also leaves the contribution of shorter-wavelength stress modes and other fields unspecified.

Gaussian truncation creates a separate uniformity requirement. If a dimensionless delay $X_N$ had connected cumulants $\kappa_m(X_N)=O(c_N^{1-m})$, then at probe frequency $\beta\omega=O(\sqrt{c_N})$ each fixed $m\geq3$ contribution to its cumulant exponent would scale as $O(c_N^{1-m/2})$. This motivates a Gaussian approximation at that scale. It is not a theorem about the sum over all cumulants, rare fluctuations, or the continued frequency tail. Fixed-order factorization alone supplies no needed uniform remainder.

The possible fluctuation scale $\beta\omega\sim\sqrt{c_N}\asymp N$ would in any case lie well above the candidate string onset $N^{3/16}$ derived in [string-reflection.md](string-reflection.md). Applying a pure-gravity Gaussian model all the way to that frequency would require control of intervening string effects.

## Outcome

The global canonical-width explanation is eliminated as a standalone route to the specified flat-space result under ordinary extensive plasma thermodynamics. Its regulator vanishes before continuation, and even its prescribed Gaussian model lacks a bound uniform in sphere radius.

The local route remains possible but needs new data: a gauge-invariant continued response kernel, a finite smeared stress covariance with the appropriate complex sign or controlled oscillatory behavior, an all-cumulant remainder, and a bound on the complementary sectors. The known susceptibility, transport coefficient, and real-time fluctuation–dissipation relations do not provide these. No polynomial SYM bound, or superpolynomial SYM subsequence, follows from the fluctuation analysis.
