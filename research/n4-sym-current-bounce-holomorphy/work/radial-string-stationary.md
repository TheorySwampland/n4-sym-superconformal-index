# Stationary conversion and backreflection

A stationary channel model can reproduce the radial tidal conversion amplitude while conserving Killing energy and radial flux. Its forward transition samples the difference of longitudinal momenta, whereas reflection samples their sum. The first term that changes inclusive transmitted flux is the reflected probability, not the probability of internal forward conversion.

For a fixed smooth compact profile, the summed first Born reflection is superalgebraically small in \(\nu\), subject to an explicit open-channel threshold condition. For an analytic localized profile with a strip bound, it is exponentially small. Forward conversion remains of order \((\nu/\lambda)^2\) in \(\sqrt\lambda\ll\nu\ll\lambda\). An exact two-channel calibration establishes this separation beyond Born order, while also showing that a small absolute Born error can hide an exponentially large relative error in the reflected sector.

This is an auxiliary stationary scattering model. It is not the complete black-brane string-field equation or the boundary-current source map.

## Bounded stationary embedding

The [inclusive pulse calculation](radial-string-inclusive.md) gives the four-oscillator spectral weights

\[
\rho_m=20\frac{2H_{m-1}^2-H_{m-1}^{(2)}}{m^2},
\qquad m\ge2,
\qquad
C:=\sum_m\rho_m=\frac{19\pi^4}{18}.
\tag{1}
\]

Let \(|m,\alpha\rangle\) label the corresponding degenerate level-matched states, and set

\[
|q\rangle=Q|0\rangle,
\qquad
\sum_\alpha|q_{m\alpha}|^2=\rho_m.
\]

Replace the full quartic operator by the bounded operator

\[
\boxed{
Q_*=|q\rangle\langle0|+|0\rangle\langle q|,
\qquad \|Q_*\|=\sqrt C.}
\tag{2}
\]

It retains every vacuum-to-four-oscillator matrix element and drops interactions among excited states. This is an explicit auxiliary choice, not a truncation claimed to reproduce the full string dynamics at higher orders. It avoids the large-field problem of the isolated negative quartic oscillator Hamiltonian.

Take a slab with constant positive lapse \(F_0\), keeping the original static time coordinate \(t\). Introduce \(x\) by \(dr=F_0dx\). The frequency conjugate to \(t\) therefore retains the normalization of the original Killing energy. Set

\[
\mu_0^2=0,\qquad
\mu_m^2=F_0M_m^2=\frac{4F_0m}{\alpha'},
\]

\[
g(x)=\frac{\alpha'^2F_0r_h^4}{L^2r(x)^6}w(r(x)/r_h),
\tag{3}
\]

where \(w\ge0\) is smooth and supported in a fixed exterior radial interval. Outside the slab the auxiliary channels have constant masses and free asymptotic waves. The quadratic action

\[
S=\frac12\int dt\,dx\,
\left[
\dot\Phi^\dagger(I+2gQ_*)\dot\Phi
-\Phi'^\dagger\Phi'
-\Phi^\dagger\mu^2\Phi
\right]
\tag{4}
\]

is time independent and has positive kinetic energy if

\[
2\|g\|_\infty\sqrt C<1.
\tag{5}
\]

For an exterior segment of order \(r_h\), \(g=O(\lambda^{-1})\). Condition (5) is consequently independent of a channel cutoff and holds at sufficiently large coupling. The diagonal mass operator is unbounded, but the interaction in the stationary equation is bounded. At fixed real \(E\),

\[
\boxed{
[-\partial_x^2+\mu^2-2E^2g(x)Q_*]\psi=E^2\psi.}
\tag{6}
\]

This is a bounded Hermitian perturbation of the free multichannel operator. Its usual Wronskian flux is conserved. The positive quadratic form in (4) also supplies a stable time-dependent auxiliary system. No assertion that (4) comes from an on-shell IIB background is needed for this construction.

At high energy, the forward equation obtained by factoring out the carrier \(e^{iEx}\) contains the interaction \(-EgQ_*\). Since \(dx=dr/F_0\), this is exactly the radial coupling

\[
-\frac{\alpha'^2Er_h^4}{L^2r^6}w(r/r_h)Q_*
\]

of the tidal calculation. The free massive-channel phase is also consistent: \(M_m^2/(2E)=2m/(\alpha'E)\), the lightcone oscillator gap per unit radial affine distance.

## Flux-normalized first Born amplitude

For an incoming massless channel, \(k_0=E\). An excited channel is open only if

\[
k_m=\sqrt{E^2-\mu_m^2}>0.
\]

Normalize its asymptotic wave as \(e^{\pm ik_mx}/\sqrt{k_m}\), so its incoming or outgoing number flux has magnitude one. Its energy flux is \(E\) times that flux. Closed channels have imaginary momentum and carry no asymptotic transmitted or reflected flux.

Define

\[
\ell=\frac{r_h}{F_0},\qquad
G=\int g(x)dx,\qquad
J=EG,\qquad
p(y)=\frac{\ell g(\ell y)}G,
\qquad
\widehat p(z)=\int p(y)e^{izy}dy.
\tag{7}
\]

A translation of the profile changes only phase conventions. With the outgoing Green function \(e^{ik_m|x-x'|}/(2ik_m)\), the first Born amplitudes are

\[
\boxed{
t_{m\alpha,0}^{(1)}
=iJ\sqrt{\frac E{k_m}}\,q_{m\alpha}
\widehat p((E-k_m)\ell),}
\tag{8}
\]

\[
\boxed{
r_{m\alpha,0}^{(1)}
=iJ\sqrt{\frac E{k_m}}\,q_{m\alpha}
\widehat p((E+k_m)\ell).}
\tag{9}
\]

The different signs arise from projecting the scattered wave onto the transmitted and reflected asymptotic branches. For low levels,

\[
(E-k_m)\ell
=\frac{2mr_h}{\alpha'E}
\left[1+O\!\left(\frac{\mu_m^2}{E^2}\right)\right],
\tag{10}
\]

which reproduces the finite-segment Fermi excitation phase. In contrast,

\[
(E+k_m)\ell\ge E\ell
\tag{11}
\]

for every open channel.

Let \(T\) and \(R\) be the full flux-normalized transmission and reflection matrices, including every open outgoing channel. Exact stationary flux conservation gives

\[
\boxed{T^\dagger T+R^\dagger R=I.}
\tag{12}
\]

Thus the first inclusive transmission defect is \(R_1^\dagger R_1\). Forward conversion depletes the elastic component of \(T\), but cancels from its inclusive norm. Since \((Q_*)_{00}=0\), elastic reflection \(r_{00}\) begins at second Born order; the first reflected probability comes from the open excited channels in (9).

## Open-channel sum and the relevant level scale

Introduce

\[
K=\frac{\alpha'E^2}{4F_0},\qquad
\Lambda=E\ell,\qquad
M=\frac{\alpha'E}{2F_0\ell},
\qquad
\frac KM=\frac\Lambda2.
\tag{13}
\]

Only \(m<K\) is open. The exact inclusive Born sums are

\[
P_{\mathrm F}^{(2)}
=J^2\sum_{2\le m<K}
\frac{\rho_m}{\sqrt{1-m/K}}
\left|\widehat p\!\left(\Lambda[1-\sqrt{1-m/K}]\right)\right|^2,
\tag{14}
\]

\[
P_{\mathrm R}^{(2)}
=J^2\sum_{2\le m<K}
\frac{\rho_m}{\sqrt{1-m/K}}
\left|\widehat p\!\left(\Lambda[1+\sqrt{1-m/K}]\right)\right|^2.
\tag{15}
\]

Here \(P_{\mathrm F}\) counts conversion into excited transmitted channels, not total transmission.

The forward Fourier argument obeys

\[
\frac mM\le
\Lambda[1-\sqrt{1-m/K}]
=\frac{2m}{M[1+\sqrt{1-m/K}]}
\le\frac{2m}{M}.
\tag{16}
\]

For \(F_0=f_0r_h^2/L^2\), with fixed \(f_0>0\),

\[
K=\frac{\nu^2}{4\pi^2f_0\sqrt\lambda},
\quad
\Lambda=\frac{\nu}{\pi f_0},
\quad
M=\frac{\nu}{2\pi\sqrt\lambda},
\quad
J=\frac{\nu}{\pi\lambda}\int ds\,s^{-6}w(s).
\tag{17}
\]

The forward profile therefore resolves levels \(m\lesssim M\), while the kinematic ceiling is \(K\gg M\). In the fixed-endpoint window \(\sqrt\lambda\ll\nu\ll\lambda\), the populated forward levels are parametrically far from closure. The weight tail

\[
\sum_{m>A}\rho_m
=O\!\left(\frac{\log^2A}{A}\right)
\tag{18}
\]

makes the forward inclusive coefficient tend to \(C\). More explicitly, away from the exceptional threshold term described below,

\[
\frac{P_{\mathrm F}^{(2)}}{J^2}
=C+O\!\left(\frac{\log^2M}{M}\right)
+O\!\left(\frac{\log^3K}{K}\right)+o(1)_{\mathrm{threshold}}.
\tag{19}
\]

The last term is Fourier suppressed when the threshold distance is only polynomially small. Removing all closed levels changes the leading forward coefficient by a vanishing tail; it does not require pretending that every string level is kinematically open.

## Reflection bound and threshold condition

For \(p\in C_c^\infty\), repeated integration by parts gives, for every integer \(N\ge1\),

\[
|\widehat p(z)|\le B_N(1+|z|)^{-N}.
\]

Using (11),

\[
\boxed{
P_{\mathrm R}^{(2)}
\le J^2B_N^2(1+\Lambda)^{-2N}S_{\mathrm o}(K),
\quad
S_{\mathrm o}(K)=\sum_{m<K}\frac{\rho_m}{\sqrt{1-m/K}}.}
\tag{20}
\]

This is superalgebraic suppression of the Born coefficient. It is not an exponential estimate for an arbitrary smooth function.

For a different class of profiles, analytic in a strip with integrable bounds on displaced contours, one has \(|\widehat p(z)|\le A_b e^{-b|z|}\) for a suitable interior strip width \(b>0\). Then

\[
\boxed{
P_{\mathrm R}^{(2)}
\le J^2A_b^2e^{-2b\Lambda}S_{\mathrm o}(K).}
\tag{21}
\]

These analytic profiles are localized but not compactly supported. A nonzero fixed compact pulse is not being called analytic.

The threshold factor cannot be omitted. Define the highest open integer level by \(N_K=\lceil K\rceil-1\), and put \(\delta=K-N_K\in(0,1]\). From \(\rho_m\le C_\rho\log^2(m+1)/m^2\), splitting the sum at \(K/2\) gives

\[
\boxed{
S_{\mathrm o}(K)\le\sqrt2 C
+O\!\left(\frac{\log^2K}{K}\right)
+O\!\left(\frac{\log^2K}{K^{3/2}\sqrt\delta}\right).}
\tag{22}
\]

The last term comes from the last open channel. In the upper half of the sum, use \(\rho_m=O(\log^2K/K^2)\) and sum \(\sqrt K/\sqrt{K-m}\). Any fixed polynomial exclusion \(\delta\ge K^{-p}\) preserves the superalgebraic conclusion in (20), since its possible growth can be absorbed by choosing \(N\) larger. It also leaves the exponential envelope in (21), up to polynomial factors. Exact thresholds and arbitrarily close approaches need separate scattering control.

Averaging the Born sum over one unit interval in \(K\) removes the square-root singularity, since \(\int_0^1\delta^{-1/2}d\delta=2\). The averaged threshold factor is

\[
\langle S_{\mathrm o}\rangle
=C+O(\log^3K/K).
\tag{23}
\]

The corresponding relative energy width is \(\Delta E/E\asymp1/(2K)\). This is a statement about the averaged Born coefficient, not a proof that all exact near-threshold resonances are small.

An important distinction remains even when (22) is harmless. Low levels have reflected argument approximately \(2\Lambda\); near-threshold levels have argument approximately \(\Lambda\). For an analytic Fourier tail, the latter can dominate the exponentially small reflection despite their small \(\rho_m\). The forward cutoff \(M\ll K\) must therefore not be imposed when predicting the leading reflected exponential rate.

## Exact weak-scattering control in the star model

The operator (2) permits an especially simple remainder estimate, including virtual closed channels. For nonthreshold energy define

\[
\mathcal S(E)=\sum_{m\ge2}\rho_m\frac E{|k_m|},
\quad
k_m=
\begin{cases}
\sqrt{E^2-\mu_m^2},&m<K,\\
i\sqrt{\mu_m^2-E^2},&m>K.
\end{cases}
\tag{24}
\]

The ultraviolet sum converges: its far-closed tail is proportional to \(\sum_m\log^2m/m^{5/2}\). Away from both adjacent thresholds,

\[
\mathcal S(E)=C+O(\log^3K/K)
+O\!\left(\frac{\log^2K}{K^{3/2}\sqrt{\operatorname{dist}(K,\mathbb Z)}}\right).
\tag{25}
\]

Eliminating every excited channel from the Lippmann–Schwinger equation leaves a vacuum-channel integral operator \(\mathcal K_0\) with

\[
\|\mathcal K_0\|_{L^\infty\to L^\infty}
\le\eta_*:=J^2\mathcal S(E).
\tag{26}
\]

Each excited Green function has absolute kernel at most \(1/(2|k_m|)\); the vacuum Green function contributes \(1/(2E)\). The two factors \(-2E^2gQ_*\) then give precisely (26). If \(\eta_*<1\), the Neumann solution yields

\[
\|r_{\mathrm{exc}}-r_{\mathrm{exc}}^{(1)}\|
\le J\sqrt{S_{\mathrm o}}\frac{\eta_*}{1-\eta_*},
\qquad
|r_{00}|\le\frac{\eta_*}{1-\eta_*}.
\tag{27}
\]

Consequently

\[
\begin{aligned}
|P_{\mathrm R}-P_{\mathrm R}^{(2)}|
\le{}&\frac{2J^4S_{\mathrm o}\mathcal S}{1-\eta_*}
+\frac{J^6S_{\mathrm o}\mathcal S^2}{(1-\eta_*)^2}
+\frac{J^4\mathcal S^2}{(1-\eta_*)^2}.
\end{aligned}
\tag{28}
\]

This is a cutoff-independent absolute \(O(J^4)\) bound when the threshold sums are bounded. It identifies (15) as the first formal term changing \(T^\dagger T\), with a controlled absolute remainder. It does not prove relative accuracy for a quantity that is exponentially smaller than \(J^4\). The next example demonstrates that this distinction matters even in an exactly solvable stationary model.

## Exact analytic calibration

Take two degenerate massless channels with

\[
Q_*=q\sigma_x,\qquad
g(x)=g_0\operatorname{sech}^2(x/\ell),
\qquad
\beta=2qg_0\in(0,1),\qquad
\Lambda=E\ell.
\tag{29}
\]

The positivity condition is \(\beta<1\). Diagonalizing \(\sigma_x\) gives two scalar Pöschl–Teller problems,

\[
\psi_\pm''+
E^2[1\pm\beta\operatorname{sech}^2(x/\ell)]\psi_\pm=0.
\]

Put \(s_\pm(s_\pm+1)=\pm\beta\Lambda^2\). The Jost solution is proportional to \(P_{s_\pm}^{i\Lambda}(\tanh(x/\ell))\). Its connection coefficients are

\[
A_s=\frac{\Gamma(1-i\Lambda)\Gamma(-i\Lambda)}
{\Gamma(1+s-i\Lambda)\Gamma(-s-i\Lambda)},
\qquad
B_s=\frac{\Gamma(1-i\Lambda)\Gamma(i\Lambda)}
{\Gamma(-s)\Gamma(1+s)}.
\]

Since \(t_s=1/A_s\), \(r_s=B_s/A_s\), their exact reflection probabilities are

\[
R_\pm=
\frac{|\sin\pi s_\pm|^2}
{\sinh^2(\pi\Lambda)+|\sin\pi s_\pm|^2}.
\tag{30}
\]

For the barrier channel, when \(\beta\Lambda^2>1/4\), the numerator is \(\cosh^2(\pi\sqrt{\beta\Lambda^2-1/4})\). These are the standard exact sech-squared scattering coefficients; see also [Visser, section VI.5](https://arxiv.org/html/quant-ph/9901030#S6.SS5).

An incoming channel-zero state has total reflected probability

\[
\boxed{
P_{\mathrm R}=\frac{R_++R_-}{2}
=O\!\left(e^{-2\pi\Lambda(1-\sqrt\beta)}\right).}
\tag{31}
\]

Meanwhile \(J=2g_0\Lambda\), and the exact weak-star estimate gives

\[
t_{10}=iqJ+O((qJ)^3),\qquad
P_{\mathrm{conversion}}=q^2J^2+O((qJ)^4).
\tag{32}
\]

Thus this stationary model has algebraic depletion of one transmitted component and exponentially smaller loss of total transmitted flux. The channels are degenerate: (31) is an exact calibration of the mechanism, not a replacement for the massive string-channel thresholds in (14)–(25).

It also exposes the danger of identifying the exact reflected exponent with its first Born value. For \(p(y)=\tfrac12\operatorname{sech}^2y\),

\[
\widehat p(2\Lambda)=\frac{\pi\Lambda}{\sinh\pi\Lambda},
\qquad
P_{\mathrm R}^{(2)}
=\frac{\beta^2\pi^2\Lambda^4}{\sinh^2\pi\Lambda}.
\tag{33}
\]

In the scaling \(\beta\asymp\lambda^{-1}\), \(\Lambda\asymp\nu\), the window \(\sqrt\lambda\ll\nu\ll\lambda\) has \(qJ\ll1\) but \(\Lambda\sqrt\beta\gg1\). The exact barrier contribution contains the additional factor \(\exp(2\pi\Lambda\sqrt\beta)\) relative to the common \(\exp(-2\pi\Lambda)\) envelope, up to polynomial and smaller corrections. The relative error of first Born reflection can therefore grow exponentially while its absolute error remains very small and forward conversion remains perturbative.

## Consequence for the current route

The new stationary calculation identifies the first mechanism that can change inclusive transmitted flux: backreflection, with a sum-momentum phase. It supplies a positive-energy auxiliary embedding, explicit flux-normalized amplitudes, a kinematically restricted inclusive sum, threshold bounds, and an exact example separating algebraic conversion from exponential reflection.

It does not identify the reflected spectrum of the full AdS5 string problem. The actual exterior has varying lapse, the boundary source is not a free lead, and the complete string operator contains more than the bounded coupling (2). The exact analytic calibration also shows why an absolute weak-scattering estimate is insufficient for the exponentially small sector relevant to the bounce. A complete current calculation must retain the physical channel map and the reflected asymptotics, including high levels and threshold effects; the previously computed forward excitation probability cannot substitute for them.
