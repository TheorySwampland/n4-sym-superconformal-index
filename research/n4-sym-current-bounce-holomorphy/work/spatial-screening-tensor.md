# Spatial screening measure and the longitudinal current sector

Exact spatial rotation symmetry gives a useful refinement of the positive KK representation. At each nonzero Matsubara frequency, a conserved current has two positive screening measures: a spatial spin-one measure and a scalar measure that couples the charge component to the longitudinal spatial component. The scalar measure contributes to the positive local KK norm but is absent from the spatial-current zero-momentum value of the canonical screening distribution.

This identifies a restriction used in [the Gaussian comparison](gaussian-local-comparison.md): its single invariant-mass measure fixes both screening sectors and their relation across Matsubara frequencies. Spatial reflection positivity and the screening gap alone do not impose that relation. They also do not produce a physical counterexample: physical-time KMS positivity and the locality of contact terms impose additional relations across frequencies.

## Convention and representation

Let

\[
G_{\mu\nu,n}(\mathbf x)
=\int_0^\beta d\tau\,e^{-i\omega_n\tau}
\langle J_\mu^E(\tau,\mathbf x)J_\nu^E(0)\rangle,
\qquad \omega_n=2\pi nT.
\tag{1}
\]

Then the original correlator is \(T\sum_n e^{i\omega_n\tau}G_{\mu\nu,n}\). Current conservation reads \(i\omega_nJ_{0,n}+\partial_iJ_{i,n}=0\). Use the covariant Euclidean current convention in which reflection across a coordinate hyperplane changes the sign of the component normal to that plane. Its tangential components have positive reflected norms. In particular, for transfer along \(x_1\), the positive diagonal sum is \(G_{00,n}-G_{11,n}+G_{22,n}+G_{33,n}\) at a separated transfer point. A fixed factor of \(i\) converts the normal component into the corresponding auxiliary Hermitian Lorentzian operator.

The Fourier modes are three-dimensional local fields, with \(J_{0,n}\) a scalar and \(J_{i,n}\) a vector under spatial rotations. Spatial reflection positivity reconstructs the ordinary auxiliary \(2+1\)-dimensional vacuum spectral representation. Its dispersion is

\[
E=\sqrt{m^2+|\mathbf k_\perp|^2}.
\tag{2}
\]

Original-time causality supplies the further support condition \(m\geq|\omega_n|\), as established in [thermal angular analyticity](thermal-angular.md). This is an additional input beyond spatial reflection positivity.

For \(n\neq0\), parity invariance and current conservation give the following momentum-space spectral part:

\[
\begin{aligned}
G_{00,n}(\mathbf k)
&=P_{00,n}(\mathbf k)
+\int\frac{m^4/\omega_n^2}{\mathbf k^2+m^2}\,d\rho_{L,n}(m^2),\\
G_{0i,n}(\mathbf k)
&=P_{0i,n}(\mathbf k)
+\int\frac{m^2k_i/\omega_n}{\mathbf k^2+m^2}\,d\rho_{L,n}(m^2),\\
G_{ij,n}(\mathbf k)
&=P_{ij,n}(\mathbf k)
+\int\frac{\delta_{ij}+k_i k_j/m^2}{\mathbf k^2+m^2}\,d\sigma_{T,n}(m^2)
+\int\frac{k_i k_j}{\mathbf k^2+m^2}\,d\rho_{L,n}(m^2),
\end{aligned}
\tag{3}
\]

where both measures are nonnegative and supported on \(m\geq|\omega_n|\). The opposite-frequency measures agree in the reflection-invariant state. The symbols \(P_{\mu\nu,n}\) denote spatial contact polynomials and the subtractions needed to define the momentum-space distributions. If the displayed integrals do not converge without subtraction, (3) specifies their positive spectral measures and their separated spatial kernels; it does not assign finite values to divergent moments.

The first spatial tensor is the standard massive vector polarization sum in three dimensions. A scalar atom in the second measure can instead be represented by

\[
J_{i,n}=c\,\partial_i\sigma_n,
\qquad
J_{0,n}=ic\,\frac{m^2}{\omega_n}\sigma_n,
\qquad
\langle\sigma_n\sigma_{-n}\rangle(\mathbf k)
=\frac1{\mathbf k^2+m^2}.
\tag{4}
\]

The equation \((\nabla^2-m^2)\sigma_n=0\) away contact makes (4) conserved. Pairing the \(n\) mode with its adjoint at \(-n\) produces (3), with \(d\rho_{L,n}=|c|^2d\mu\). In particular, the mixed sign in (3) is fixed: \(\omega_nG_{00,n}+k_iG_{i0,n}\) has only a contact contribution.

These are screening spin sectors, not the transverse and longitudinal projectors of the full four-dimensional momentum. The usual finite-temperature Ward relation between the charge and spatial-longitudinal correlators, with independent transverse data, appears for example in [Brandt–Francis–Laine–Meyer, Section 2, equations (2.5)–(2.6)](https://arxiv.org/html/1404.2404). Equation (3) resolves that relation into positive spatial spectral measures in the conventions above.

## What zero spatial momentum sees

Assume temporarily that the following moments are finite and that the contact prescription has been fixed. The canonical spectral part of the spatial-current coefficient at zero momentum is

\[
A_n^{\mathrm{spec}}
=\int\frac{d\sigma_{T,n}(m^2)}{m^2},
\qquad n\neq0.
\tag{5}
\]

Thus the spin-one measure contributes a positive inverse screening-mass moment. The entire scalar measure \(d\rho_{L,n}\) is absent from (5), despite being nonnegative and having the same causal screening gap.

The distributional qualification matters. For one scalar atom let

\[
D_m(\mathbf x)=\frac{e^{-mr}}{4\pi r}.
\]

Its spatial tensor is \(-\partial_i\partial_jD_m\). This distribution contains \(\delta_{ij}\delta^{(3)}(\mathbf x)/3\), in addition to its ordinary function at \(r>0\). For \(m>0\),

\[
\int_{|\mathbf x|<L}d^3x\,(-\partial_1^2D_m)
=\frac13(1+mL)e^{-mL}\longrightarrow0.
\tag{6}
\]

Integrating only its \(r>0\) part instead gives \(-1/3\) as \(L\to\infty\). Therefore (5) is a statement about the canonical spatial distribution. It is not permission to split the actual separated four-dimensional ball integral into independently integrable Matsubara sectors. Their spatial singularities and contact contributions must first be recombined consistently.

The physical-strip response determines the separated zero-momentum function for \(0<\tau<\beta\), but a single Matsubara coefficient also probes the ultraviolet endpoints. For the dimension-three current with unit vacuum normalization,

\[
\int d^3x\,G_{11}^{E,\mathrm{vac}}(\tau,\mathbf x)
=\frac{\pi^2}{6\tau^3},\qquad \tau>0.
\tag{7}
\]

Consequently the ordinary Fourier integral over \(\tau\in[0,\beta]\) diverges. It needs a distributional extension, whose local contact terms are not fixed by the separated strip function. The assumption of bounded strip values does not itself bound the positive moment in (5), even before asking about the missing scalar measure.

## Positive local norm of the invisible sector

The scalar measure in (3) is visible at every positive transfer separation. Its one-atom contribution to the sum of four reflected diagonal norms is

\[
\begin{aligned}
Q_{L,n,m}(s)
&=\int\frac{d^2p}{(2\pi)^2}\,
\frac{e^{-sE}}{2E}
\left[\frac{m^4}{\omega_n^2}+m^2+2|\mathbf p|^2\right]\\
&=\frac{e^{-ms}}{4\pi}
\left[
\frac{m^2+m^4/\omega_n^2}{s}
+\frac{4m}{s^2}+\frac4{s^3}
\right],
\qquad E=\sqrt{m^2+|\mathbf p|^2}.
\end{aligned}
\tag{8}
\]

The \(J_0\) term supplies \(m^4/\omega_n^2\), the two tangential spatial components supply \(|\mathbf p|^2\), and the reflected normal component supplies \(E^2\). All contributions are nonnegative.

The spin-one atom gives

\[
Q_{T,n,m}(s)
=\frac{e^{-ms}}{2\pi m^2}
\left[\frac{m^2}{s}+\frac{2m}{s^2}+\frac2{s^3}\right].
\tag{9}
\]

Hence the nonstatic local norm is

\[
\mathcal Q_{\ne0}(s)
=T\sum_{n\ne0}
\left[
\int Q_{T,n,m}(s)\,d\sigma_{T,n}(m^2)
+\int Q_{L,n,m}(s)\,d\rho_{L,n}(m^2)
\right].
\tag{10}
\]

If the positive inverse moment in (5) were controlled, the spin-one part at fixed \(n\) would be bounded by it, because the remaining factor in (9) is bounded for \(m\geq|\omega_n|\). No such estimate of the scalar part follows from (5): multiplying \(d\rho_{L,n}\) by an arbitrary constant leaves (5) unchanged and increases (8) by that constant. This is a precise obstruction at the level of fixed-frequency spatial spectral data.

## Static sector

At \(n=0\), conservation does not constrain the charge component. It may have a positive scalar screening measure \(d\sigma_{D,0}(m^2)\). Its local norm is

\[
Q_{D,0}(s)=\int\frac{e^{-ms}}{4\pi s}\,d\sigma_{D,0}(m^2).
\tag{11}
\]

The spatial current still has its spin-one measure. A scalar contribution to \(J_i\) must now be a massless gradient: conservation rules out \(c\partial_i\sigma\) with \(m>0\). Denote its weight by \(\ell_0\geq0\). It contributes

\[
G_{ij,0}^{\mathrm{grad}}(\mathbf k)
=\ell_0\frac{k_i k_j}{\mathbf k^2},
\qquad
Q_{\mathrm{grad},0}(s)=\frac{\ell_0}{\pi s^3}.
\tag{12}
\]

Its ball integral is \(\ell_0/3\), not zero. This is the massless endpoint retained in [the Gaussian comparison](gaussian-local-comparison.md). With finite positive moments and no additional spatial contact polynomial, the static spatial-current coefficient is therefore

\[
A_0^{\mathrm{spec}}
=\int\frac{d\sigma_{T,0}(m^2)}{m^2}+\frac{\ell_0}{3}.
\tag{13}
\]

The full local covariance contains the factor \(T\) multiplying each of (11)–(13) when the Matsubara sum is restored. The compact-time reflection symmetry of the state makes the mixed static component vanish. Possible zero-energy contributions beyond these ordinary screening kernels would have to be displayed separately; none is needed for the nonstatic obstruction in (8).

## Ward contact and a conditional positive sum rule

For \(n\neq0\), contraction of the spectral terms in (3) gives

\[
\begin{aligned}
\omega_nG^{\mathrm{spec}}_{00,n}+k_iG^{\mathrm{spec}}_{i0,n}
&=\omega_nD_n,\qquad
D_n=\int\frac{m^2}{\omega_n^2}\,d\rho_{L,n},\\
\omega_nG^{\mathrm{spec}}_{0j,n}+k_iG^{\mathrm{spec}}_{ij,n}
&=k_jB_n,\qquad
B_n=\int\frac{d\sigma_{T,n}}{m^2}+\int d\rho_{L,n}.
\end{aligned}
\tag{14}
\]

When these moments are finite, the spatial polynomials \(P_{00,n}=-D_n\), \(P_{ij,n}=-B_n\delta_{ij}\), and \(P_{0i,n}=0\) complete the Ward identity. They also shift the zero-momentum values. They cannot be discarded independently when interpreting the physical current.

A polynomial in spatial momentum at one fixed \(n\) is supported at \(\mathbf x=0\), but it need not be local in all four coordinates. A genuine four-dimensional contact distribution is supported also at \(\tau=0\) modulo \(\beta\); its Matsubara dependence is polynomial in \(\omega_n\), with the relevant tensor and symmetry constraints. Arbitrary choices of \(B_n\) or \(D_n\) generally describe a spatial contact that remains nonlocal in Euclidean time. Such terms must cancel or combine correctly in a physical local covariance.

There is a useful restricted consequence. Suppose all positive moments are finite, the canonical spectral kernels have no further polynomial contributions, and the spatial Ward defect is precisely one local seagull with coefficient \(B\), independent of \(n\). Then

\[
B_n=B,\qquad
B_0=\int\frac{d\sigma_{T,0}}{m^2}+\ell_0
\leq3A_0^{\mathrm{spec}},
\]

so

\[
\boxed{\int d\rho_{L,n}\leq B\leq3A_0^{\mathrm{spec}}.}
\tag{15}
\]

This shows why independent changes of the scalar measure need not survive the full Ward identity and a fixed local contact prescription. It is not yet a continuum estimate. Already for a conformal Gaussian current with \(d\rho(M^2)=c\,d(M^2)\), the common positive Ward moment is \(B=\int d\rho=\infty\). Equation (7) likewise makes the unsubtracted \(A_0\) divergent. Renormalizing these moments subtracts contact terms and removes the positive inequalities used in (15). A finite separated strip value is not a bound on their divergent endpoint integrals.

## Physical-time positivity is an additional constraint

A set of positive spatial screening measures for every \(n\) need not be the Matsubara data of a positive thermal state in physical time. At real spatial momentum, or after a Hermitian spatial smearing, a spatial-current autocorrelation has the positive KMS form

\[
G_O(\tau)
=q_O+\int_{(0,\infty)}
\frac{\cosh[\nu(\beta/2-\tau)]}{\sinh(\beta\nu/2)}\,d\eta_O(\nu),
\qquad q_O\geq0,\quad d\eta_O\geq0,
\tag{16}
\]

for \(0<\tau<\beta\). The factors here refer to an original-time Hermitian spatial current. The covariant Euclidean charge component has a different Wick phase and must not be inserted into (16) without that phase.

If all unsubtracted moments are finite, (16) implies

\[
G_{O,n}
=\beta q_O\delta_{n0}
+\int_{(0,\infty)}\frac{2\nu}{\nu^2+\omega_n^2}\,d\eta_O(\nu).
\tag{17}
\]

The nonzero-frequency coefficients are therefore restrictions of a Stieltjes function of \(\omega_n^2\). In particular, they are not independently assignable positive numbers. With ultraviolet singularities, the separated positivity in (16) remains valid, while (17) requires the appropriate subtractions or regulated insertions.

For example, put a positive scalar screening atom only in one pair \(n=\pm N\), \(N\neq0\), and set the other sectors to zero. At any spatial momentum with \(k_i\neq0\), the reconstructed spatial-current function is proportional to

\[
\frac{k_i^2}{\mathbf k^2+m^2}\cos(\omega_N\tau).
\tag{18}
\]

It changes sign inside \((0,\beta)\), contradicting (16). Contacts supported at \(\tau=0\) cannot repair that failure. Thus the scalar example proves insufficiency of fixed-frequency spatial data; it is not an actual thermal-current counterexample.

## What the common mass hypothesis adds

For the Gaussian thermal current of [the earlier note](gaussian-local-comparison.md), a physical vacuum mass \(M\) contributes at screening mass

\[
m^2=M^2+\omega_n^2,
\]

with the correlated screening measures

\[
d\sigma_{T,n}=M^2\,d\rho(M^2),
\qquad
d\rho_{L,n}=\frac{\omega_n^2}{M^2+\omega_n^2}\,d\rho(M^2).
\tag{19}
\]

The massless vacuum atom supplies the static gradient weight \(\ell_0\). Both measures, their screening locations, and their full frequency dependence therefore come from the same positive measure. The integrated physical-strip response bounds Laplace moments of that measure, which control both terms in (10) without using the divergent contact moment \(B\).

Spatial rotation symmetry alone supplies (3), but not (19). The new remaining estimate is consequently specific: control the scalar-longitudinal screening measure, together with its allowed contact and frequency dependence, by separated physical-strip data or another positive observable. The causal screening gap gives exponential damping in (8), but no bound on its residue. No proof of such a bound for the interacting SYM current, and no realizable counterexample satisfying its physical inputs, has been obtained here.
