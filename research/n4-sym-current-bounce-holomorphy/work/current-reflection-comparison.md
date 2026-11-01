# Current reflection comparison

## Result

The positive three-momentum observable \(B_n(Q)\) has an exact representation as a spatial reflection norm with a smearing that vanishes at the reflection plane. This explains its ultraviolet finiteness, but also shows why the ordinary self-variance comparison in [the quantum source bound](quantum-source-bound.md) does not control it. Two direct calculations in the SYM interaction further prevent an immediate Brascamp–Lieb extension: the scalar commutator potential is not jointly convex, and integrating the finite fermionic trace reduces scalar curvature.

These are limitations of the proposed comparison method. They do not imply an instability of the full thermal theory or a failure of the desired holomorphic continuation.

## Exact reflection norm

Use the positive spatial spectral measure of [the transverse screening difference](transverse-screening-difference.md). For a nonstatic Matsubara sector, write

\[
C_n(t)=\int d\mu_n(M^2)\frac{e^{-M|t|}}{2M},
\qquad M\geq|\omega_n|>0.
\tag{1}
\]

The measure includes the transverse spectral numerator. Its second spatial-momentum difference is

\[
B_n(Q)=\int d\mu_n(M^2)
\frac{2Q^4}{M^2(M^2+Q^2)(M^2+2Q^2)}.
\tag{2}
\]

Define a real smearing on the positive transfer-time half-line by its Laplace transform,

\[
H_Q(M):=\int_0^\infty e^{-Mt}h_Q(t)\,dt
=\frac{2Q^2}{\sqrt M\sqrt{M^2+Q^2}\sqrt{M^2+2Q^2}}.
\tag{3}
\]

The square roots are the branches analytic for \(\operatorname{Re}M>0\) and positive for real positive \(M\). An explicit inverse is the half-line convolution

\[
h_Q=2Q^2\left[
\frac{t^{-1/2}}{\sqrt\pi}*J_0(Qt)*J_0(\sqrt2Qt)
\right].
\tag{4}
\]

Here \(J_0\) is the Bessel function. The standard Laplace identities \(\mathcal L[t^{-1/2}/\sqrt\pi]=M^{-1/2}\) and \(\mathcal L[J_0(at)]=(M^2+a^2)^{-1/2}\) prove (3). Substituting (1) gives exactly

\[
\boxed{
\int_0^\infty dt\int_0^\infty ds\,
h_Q(t)h_Q(s)C_n(t+s)=B_n(Q).}
\tag{5}
\]

Indeed, the spectral weight on the left is \(H_Q(M)^2/(2M)\), equal to the kernel in (2). Equation (5) is an Osterwalder–Schrader norm: the compact-frequency operator is paired with its adjoint mode and its spatial reflection. Positivity does not require \(h_Q\) itself to have one sign.

For the nonstatic sector the interchange can be justified absolutely. Since \(|J_0(t)|\leq1\) for real \(t\), (4) bounds \(|h_Q(t)|\) by a constant times \(Q^2t^{3/2}\). Its absolute Laplace transform is therefore \(O(Q^2M^{-5/2})\). The resulting spectral majorant is \(O(Q^4M^{-6})\), integrable against the current's ultraviolet measure \(d\mu_n(x)=O(x\,dx)\), while the nonstatic gap controls the lower endpoint. A static extension needs separate infrared control.

Near the reflection plane,

\[
h_Q(t)=\frac{2Q^2}{\Gamma(5/2)}t^{3/2}+O(t^{7/2})
=\frac{8Q^2}{3\sqrt\pi}t^{3/2}+O(t^{7/2}).
\tag{6}
\]

At fixed compact frequency, the short-distance transfer covariance is proportional to \(|t|^{-3}\). Thus the integrand of (5) is locally integrable near \(t=s=0\): its potentially singular factor is \(t^{3/2}s^{3/2}(t+s)^{-3}\).

## Why ordinary Gaussian domination does not transfer

The previously derived scalar inequality bounds ordinary self-variances, whose transfer kernel is \(C_n(t-s)\). The reflection norm instead uses \(C_n(t+s)\). Applying ordinary Cauchy–Schwarz to the latter replaces it by self-variances and restores the ultraviolet diagonal at every \(t=s>0\), where \(h_Q\) need not vanish.

For a smooth compactly truncated smearing, the ordinary pairing with a short-distance kernel \(|t-s|^{-3}\) has a quadratic cutoff divergence proportional to

\[
\epsilon^{-2}\int h_Q(t)^2\,dt,
\]

and logarithmic derivative contact contributions. Vanishing at the reflection plane does not remove these bulk-diagonal terms. The fixed-cutoff Gaussian upper bound therefore remains divergent after this substitution, even though (5) is finite.

Equivalently, ordinary positive-semidefinite domination of current covariances can be tested against nonnegative Fourier weights \(|\widehat f(k)|^2\). The combination \(F_n(0)-2F_n(Q^2)+F_n(2Q^2)\) uses a signed momentum weight, with a negative coefficient at \(Q\). That test does not preserve ordinary covariance order. Its positivity arises from the spatial Stieltjes representation, a stronger and different structure.

A successful comparison must therefore establish domination of the reflection quadratic form or of the corresponding positive screening measure, or control the subtraction remainder directly. The existing conditional-Gaussian self-variance inequality establishes none of these statements.

## Scalar nonconvexity

The obstruction to a direct jointly log-concave measure argument appears already in an actual \(SU(2)\) scalar subsector. With two adjoint scalars identified with three-vectors, the commutator potential is, up to a positive normalization,

\[
V(x,y)=g|x\times y|^2,\qquad g>0.
\]

Choose

\[
x(t)=(v+t)e_1,\qquad y(t)=(v-t)e_2.
\]

Then

\[
V(t)=g(v^2-t^2)^2,
\qquad V''(0)=-4gv^2.
\tag{7}
\]

A common positive mass term \(m^2(|x|^2+|y|^2)/2\) contributes only \(2m^2\) to this second derivative. The full curvature along the displayed direction becomes negative for sufficiently large \(v\). Constant lattice configurations give the same conclusion in the presence of a fixed positive kinetic or curvature regulator.

This does not contradict conditional Gaussianity in one scalar species with the others fixed: the negative direction varies both species. It shows that joint convexity cannot be assumed when invoking a Brascamp–Lieb variance inequality or its matrix-weight analogue.

## Yukawa curvature calibration

Let \(x_a\) denote one scalar direction at a canonical regulator site, and let \(F^a\) be its Hermitian fermionic Yukawa force. At a fixed static bosonic background, the finite fermionic trace contributes

\[
S_{\mathrm{eff}}(x)
=\frac\beta2x^TKx
-\log\operatorname{Tr}_F
e^{-\beta(H_{F,\mathrm{kin}}+x_aF^a)}.
\]

Its Hessian is

\[
\partial_a\partial_bS_{\mathrm{eff}}
=\beta K_{ab}
-\beta^2\operatorname{Cov}^{\mathrm{KM}}_x(F^a,F^b),
\tag{8}
\]

where the Kubo–Mori covariance matrix is nonnegative. Consequently even a positive finite fermionic trace does not preserve the scalar Gaussian curvature bound. The trace term reduces curvature; compensating effects of other fields cannot be discarded.

The coefficient can be evaluated using the actual on-site force conventions of [the Yukawa force bound](yukawa-force-bound.md). For one scalar Clifford direction,

\[
\mathcal F^a=-g(G_+^a-G_-^a),\qquad
G_\pm^a=\sum_{r=1}^4c_{\pm,r}^\dagger T_{\mathrm{adj}}^a c_{\pm,r},
\quad g^2N=\lambda.
\]

There are four complex adjoint species in each sector, hence eight in total. Set \(H_{F,\mathrm{kin}}=0\) for this on-site calibration and evaluate at \(x=0\); the fermionic state is maximally mixed. For one complex species,

\[
\langle c_i^\dagger c_j\rangle=\tfrac12\delta_{ij},
\qquad
\langle(c^\dagger T^ac)(c^\dagger T^bc)\rangle
=\tfrac14\operatorname{Tr}_{\mathrm{adj}}(T^aT^b)
=\tfrac N4\delta^{ab}.
\]

The generators are traceless, so cross-species mean terms vanish. Summing four species gives \(\langle G_\pm^aG_\pm^b\rangle=N\delta^{ab}\), while the independent sectors have zero cross covariance. Therefore

\[
\boxed{\langle\mathcal F^a\mathcal F^b\rangle
=2g^2N\delta^{ab}=2\lambda\delta^{ab},}
\tag{9}
\]

and the calibrated curvature is \(\beta K_{ab}-2\beta^2\lambda\delta^{ab}\). For the canonically rescaled spatial-lattice force \(F=a^{-3/2}\mathcal F\), the covariance in (9) acquires \(a^{-3}\).

This is an unprojected on-site fermion-trace calibration, not the complete gauge-singlet thermal system. Gauge projection, fermion hopping, bosonic fluctuations, counterterms and supersymmetric vacuum cancellations must be retained in the full problem. Equation (8) identifies why the conditional Gaussian proof does not extend automatically; equation (9) fixes its color scaling without asserting a physical thermal instability.

## Status

The reflection smearing supplies an exact positive formulation of the ultraviolet-finite target. The two interaction calculations identify why ordinary Gaussian domination and joint-convexity arguments do not yet bound that formulation. No continuum, uniform-in-\(N\) upper bound on \(B_n(Q)\) or its Matsubara sum is established by this note.
