# Current OPE and the string tower

A finite collection of current thermal OPE power tails, including tails from unprotected operators, continues holomorphically through every prescribed bounce corridor. An actual nonzero power correction would dominate the classical exponentially small bounce term at sufficiently large real frequency, but this dominance does not determine whether the bounce survives. The remaining issue is the complete operator sum and its analytically continued remainder. The derivation below identifies the exact scalar-current kinematic coefficient and the thermal data that a theory-specific resummation would require.

## Convention and scope

Set \(\beta=1\), use the vacuum-normalized spatial current in the [problem](../input/116-planar-n4-current-bounce-holomorphy.md), and write

\[
C(z)=\int_{\mathbb R}\frac{d\nu}{2\pi}e^{-i\nu z}f(\nu),
\qquad
\rho(\nu)=2\sinh(\nu/2)f(\nu).
\]

Here \(\rho\) is the dimensionless commutator spectral response. The [classical normalization](classical-benchmark.md) is \(A=\pi^3/12\), so its leading positive-frequency vacuum tail is \(\rho_\infty(\nu)\sim2A\nu^2\).

The local Euclidean OPE and its tensor algebra below do not assume a holographic model. Interpreting its continued coefficients as pointwise real-frequency spectral asymptotics requires that the spectral response admit the relevant power/logarithm expansion. [Caron-Huot, section II](https://arxiv.org/html/0903.3958#S2) makes this assumption explicit in its dispersive argument. Its conclusion about the absence of medium-dependent power corrections for currents at infinite coupling is stated in section IV.6. Neither statement supplies an exponentially small finite-coupling remainder estimate.

## Scalar singlet contribution

Let \(\mathcal O_\Delta\) be a scalar R-symmetry singlet primary, with thermal one-point coefficient

\[
\langle\mathcal O_\Delta\rangle_\beta=b_\Delta\beta^{-\Delta}.
\]

Choose its current OPE coefficient \(a_\Delta\) by writing the scalar primary contribution, after taking the homogeneous thermal expectation value, as

\[
\langle j_\mu(x)j_\nu(0)\rangle_\beta
\supset a_\Delta b_\Delta\,
\frac{\displaystyle\delta_{\mu\nu}
-\frac{6-\Delta}{3-\Delta}\frac{x_\mu x_\nu}{x^2}}
{(x^2)^{3-\Delta/2}}.
\]

This coefficient convention is singular at \(\Delta=3\); that special dimension requires a regular tensor basis. All translation descendants have zero homogeneous one-point function. Away from contact points, current conservation fixes the displayed ratio: for \(p=6-\Delta\),

\[
\partial_\mu\left[r^{-p}\left(\delta_{\mu\nu}
-q\frac{x_\mu x_\nu}{r^2}\right)\right]
=\bigl[-p-q(3-p)\bigr]x_\nu r^{-p-2},
\]

so \(q=p/(p-3)=(6-\Delta)/(3-\Delta)\). No positivity of the product \(a_\Delta b_\Delta\) follows from vacuum reflection positivity.

### Spatial integral

For positive Euclidean time \(\tau\), initially in a convergence region \(\operatorname{Re}\Delta<3\), let \(p=3-\Delta/2\). Then

\[
I_p(\tau)=\int_{\mathbb R^3}\frac{d^3x}{(r^2+\tau^2)^p}
=\pi^{3/2}\frac{\Gamma(p-3/2)}{\Gamma(p)}\tau^{3-2p},
\]

and

\[
\int_{\mathbb R^3}\frac{x_1^2\,d^3x}{(r^2+\tau^2)^{p+1}}
=\frac13(I_p-\tau^2I_{p+1})=\frac{I_p}{2p}.
\]

Thus the nonanalytic local contribution to the integrated current response is

\[
\delta C_E(\tau)
=a_\Delta b_\Delta\,K(\Delta)\tau^{\Delta-3},
\qquad
K(\Delta)=\pi^{3/2}\frac{2-\Delta}{3-\Delta}
\frac{\Gamma((3-\Delta)/2)}{\Gamma(3-\Delta/2)}.
\]

For higher dimensions, this formula means analytic continuation of the local nonanalytic term. It is not a justification for spatially integrating the local OPE over all space. Infrared completion can change analytic terms; poles of this expression at special integer dimensions can produce logarithms after taking a finite part.

### Spectral coefficient

A positive-frequency commutator tail \(B_\Delta\nu^{2-\Delta}\) contributes the nonanalytic Euclidean term

\[
\frac{B_\Delta}{2\pi}\Gamma(3-\Delta)\tau^{\Delta-3}.
\]

Matching and using the duplication formula gives

\[
\boxed{
B_\Delta
=a_\Delta b_\Delta\,
\frac{2^{\Delta-1}\pi^3(2-\Delta)}{3-\Delta}
\frac1{\Gamma(3-\Delta/2)\Gamma(2-\Delta/2)}.
}
\]

Accordingly, when the spectral OPE applies,

\[
\delta\rho(\nu)\sim B_\Delta\nu^{2-\Delta},
\qquad
\delta f(\nu)\sim B_\Delta\nu^{2-\Delta}e^{-\nu/2}
\quad (\nu\to+\infty).
\]

At the identity, \(\Delta=0\) and \(a_0b_0=1\), the formula gives \(B_0=\pi^3/6=2A\), recovering the fixed vacuum normalization. This also fixes the Fourier and time-shift factors in the calculation.

The formula describes the nonlocal high-frequency coefficient. At special dimensions one must take the appropriate distributional limit, allowing contact terms, analytic low-frequency contributions, and logarithms. In this scalar coefficient convention, regular finite \(a_\Delta b_\Delta\) gives zero at \(\Delta=2,4,6,\ldots\); poles in the OPE data caused by operator mixing can change a limiting answer and must be combined before taking the limit. The scalar calculation does not by itself determine the spin-two stress-tensor contribution.

## Continuation of a power tail

Fix a positive cutoff \(u\), a dimension \(\Delta\), and a coefficient \(B\). Consider the even two-sided spectral term corresponding to the odd commutator power tail:

\[
f_{\Delta,u}(\nu)
=\mathbf1_{|\nu|\geq u}
\frac{B|\nu|^{2-\Delta}}{2\sinh(|\nu|/2)}.
\]

For \(\nu>0\), expand the thermal factor as

\[
\frac1{2\sinh(\nu/2)}=\sum_{k=0}^{\infty}e^{-(k+1/2)\nu}.
\]

The positive-frequency \(k=0\) transform is exactly

\[
\frac{B}{2\pi}\int_u^\infty d\nu\,\nu^{2-\Delta}e^{-s\nu}
=\frac{B}{2\pi}s^{\Delta-3}\Gamma(3-\Delta,us),
\qquad s=\frac12+iz,
\]

initially for \(\operatorname{Re}s>0\). Continue using the logarithm with cut \(s\in(-\infty,0]\). Its pullback is the imaginary-time ray \(z=iy\), \(y\geq1/2\), which the attached corridor avoids. On the corridor, \(\operatorname{Im}s=\operatorname{Re}z>3/8\), so the continuation is single-valued and holomorphic there. The negative-frequency \(k=0\) term has \(s=1/2-iz\) and remains in the right half-plane on the attached corridor.

All \(k\geq1\) terms together are holomorphic on \(|\operatorname{Im}z|<3/2\): the lower cutoff makes their summed thermal factor bounded by a constant times \(e^{-3\nu/2}\), with all derivative moments integrable on compact substrips. This strip contains the full attached tube for every \(\epsilon\leq1/8\).

It follows that the entire cutoff power-tail response is holomorphic on every \(\Omega_\epsilon\). Derivatives with respect to \(\Delta\) insert powers of \(\log\nu\) and give the same conclusion. Any finite linear combination therefore remains holomorphic there.

This is an exact statement about the specified tail functions. It does not identify an exact subtraction of the SYM response with a controlled remainder. In particular, an asymptotic error of another inverse power is not sufficient to continue its Fourier integral beyond the physical strip.

## Noncommuting large dimension and frequency limits

For generic large real \(\Delta\), reflection gives the exact alternative form

\[
\frac{B_\Delta}{a_\Delta b_\Delta}
=\frac{2^\Delta\pi}{3-\Delta}
\Gamma(\Delta/2)\Gamma(\Delta/2-2)
\sin^2(\pi\Delta/2).
\]

Stirling's formula then yields

\[
\frac{B_\Delta}{a_\Delta b_\Delta}
\sim-16\pi^2\Delta^{\Delta-4}e^{-\Delta}
\sin^2(\pi\Delta/2).
\]

Thus, apart from the actual thermal OPE product and oscillating factor, the power tail scales as

\[
\delta\rho_\Delta(\nu)
\sim-16\pi^2a_\Delta b_\Delta\,
\nu^2\Delta^{-4}
\left(\frac{\Delta}{e\nu}\right)^\Delta
\sin^2(\pi\Delta/2).
\]

The strong growth of the momentum-space kinematic coefficient is explicit. Suppression of a heavy operator at fixed Euclidean separation cannot be exchanged without a bound with a sum over arbitrarily large dimensions at fixed frequency. Knowledge of dimensions alone does not control the product \(a_\Delta b_\Delta\), its sign, or mixing near special dimensions.

At a fixed finite coupling, any actual nonzero finite-dimension power correction eventually dominates the classical commutator bounce tail \(4A\nu^2e^{-\nu/2}\cos(\nu/2)\). The preceding incomplete-gamma calculation shows why this dominance is not an obstruction to the prescribed time continuation. The infinitely many OPE terms, or the part beyond their controlled asymptotic expansion, must still be analyzed.

For a theory-specific scale, [the integrability and localization analysis, equations (38) and (49)](https://arxiv.org/html/2412.00249) gives \(\Delta_K=2\lambda^{1/4}+O(1)\) for the lightest unprotected scalar at strong coupling, and logarithmically growing leading-trajectory twist at large spin at fixed coupling. These are distinct limits. That work constrains vacuum stress-multiplet OPE data, not the flat-plasma thermal coefficients \(b_{\Delta,J}\). The coefficient derived here makes explicit which further data a spectral application needs.

## Thermal data beyond the vacuum spectrum

The missing thermal coefficient has an exact source interpretation. With \(S_h=S+h\int\mathcal O_\Delta\) and renormalized free-energy density \(f(T,\lambda,h)\),

\[
b_\Delta=T^{-\Delta}
\left.\frac{\partial f(T,\lambda,h)}{\partial h}\right|_{h=0}.
\]

Changing \(\lambda\) instead inserts the exactly marginal Lagrangian operator. The coupling derivative of a Konishi scaling dimension is therefore not this derivative of the thermal free energy with respect to a Konishi source.

The canonical ensemble in the problem also identifies the required vacuum data through the sphere trace:

\[
\langle\mathcal O_\Delta\rangle_{\beta,R}
=\frac{\sum_a e^{-\beta\Delta_a/R}\langle a|\mathcal O_\Delta|a\rangle}
{\sum_a e^{-\beta\Delta_a/R}}.
\]

The Casimir shift cancels between numerator and denominator; descendants are included in the state sum. The diagonal matrix elements are heavy-heavy-light data, as organized by [Thermal Conformal Blocks, equation (6)](https://arxiv.org/html/1802.10537). For a four-dimensional plasma with energy density of order \(N^2T^4\), the thermodynamically relevant dimensions scale as

\[
E\sim N^2R^3T^4,
\qquad \Delta_a\sim ER\sim N^2(RT)^4.
\]

This is far beyond a limit that keeps the operator charges and trace length fixed before taking \(N\to\infty\). Fixed-charge single-trace spectral data and light-light-heavy coefficients do not justify this thermal state sum or the specified flat limit. The formula does not imply that full exact CFT data could never determine the answer; it identifies the additional data and uniformity that the available vacuum computations do not supply.

## Massive string estimate and its limit

A concrete bulk estimate exists in the probe model with interaction \(\alpha\varphi W^2\). [Grinberg–Maldacena, equation (4.9) and Appendix F](https://arxiv.org/html/2011.01004) obtains, up to normalization and polynomial factors,

\[
b_\Delta\propto
\alpha\left(\frac{4\pi}{d}\right)^\Delta
\frac{\Gamma(h)^2}{\Gamma(2h)}
\frac{h(1-h)}{\sin(\pi h)},
\qquad h=\frac\Delta d.
\]

For \(d=4\), the magnitude away from mixing resonances has exponential scale \((\pi/\sqrt2)^\Delta\). The formula has poles associated with mixing with multistress operators and is not a uniform real-dimension estimate. It describes a chosen massive-field coupling on a classical black-brane background.

There is a direct power-counting obstruction to using this truncation for the full fixed-coupling string tower. In its large-mass saddle, the distance in proper time to the classical singularity scales as \(\delta\tau\sim m^{-1}\). Schwarzschild curvature has \(|\mathrm{Riemann}|\sim\delta\tau^{-2}\), equivalently \(W^2\sim\delta\tau^{-4}\). Therefore the local string derivative-expansion parameter behaves as

\[
\alpha'|\mathrm{Riemann}|\sim\alpha'm^2\sim n
\]

for a massive string state at level \(n\), using \(m^2\alpha'\sim n\). Even fixed-level saddles reach string-scale curvature; at increasing level and fixed finite coupling, the omitted interactions have no suppressing parameter there. This is power counting within the stated classical-saddle approximation, not an exact claim about the completed string background. It excludes treating the probe formula as the uniform large-level thermal-one-point estimate required for the present continuation problem.

## Consequence for the research target

The scalar current kinematic coefficient is fixed, and a nonzero thermal OPE product would produce an algebraic tail under the stated spectral-OPE hypothesis. Neither the exact value nor nonvanishing of the needed finite-coupling thermal coefficient is established here. More decisively, even establishing such a tail would leave the bounce proposition undecided because each finite power-tail contribution extends through the prescribed tube.

A useful next input would be a bound or resummation for the complete current thermal OPE, including the large-dimension/spin thermal products and their mixing, with an error controlled after continuation along the fixed corridor. Fixed-level string asymptotics, QSC dimensions, and a finite set of thermal coefficients do not provide that error control.
