# Infrared source and gauge covariance

This note tests whether the spatial reflection-positive construction can immediately improve the mass dependence of [reflection-local-moment.md](reflection-local-moment.md). It identifies a concrete obstruction to the usual gradient-source argument. It also shows that a suitable Duhamel bound would control an equal-time **second** moment, while the sixth moment remains a further step.

## The constant-source step fails for a fixed adjoint source

For ordinary vector oscillators, the Gaussian-domination construction deforms a nearest-neighbor gradient term by

\[
\frac\kappa2\sum_{\langle xy\rangle}
\left|q_x-q_y-(h_x-h_y)\right|^2.
\tag{1}
\]

The reflection argument disseminates the source until it is spatially constant. A constant source disappears from (1), identifying the resulting partition function with the zero-source one. This is the structural step that permits an inverse-Laplacian bound; it requires more than a bound on an arbitrary local exponential insertion.

For adjoint matter coupled to compact gauge links, the corresponding deformation is

\[
\frac\kappa2\sum_{\langle xy\rangle}
\left|D_Uq_{xy}-D_Uh_{xy}\right|^2,
\qquad
D_Uh_{xy}=h_x-\operatorname{Ad}(U_{xy})h_y.
\tag{2}
\]

If $h_x=h$ is spatially constant, then

\[
D_Uh_{xy}=h-\operatorname{Ad}(U_{xy})h,
\tag{3}
\]

which is generally nonzero. The adjoint representation of $SU(N)$ has no nonzero vector fixed by every group element. Consequently a source made constant by geometric reflection cannot be removed from (2) uniformly over gauge configurations. A covariantly constant section can exist for special link configurations, but would depend on the gauge field and its holonomy; it is not the fixed scalar Fourier source used in the ordinary proof.

This calculation invalidates the immediate inference from spatial reflection positivity to the usual color-component inverse-Laplacian bound. It does not exclude a different infrared bound adapted to gauge-invariant observables. In particular, the gauge-Higgs infrared inequalities in [Fröhlich, *On the construction of quantized gauge fields. I. General results*](https://doi.org/10.1016/0003-4916(79)90098-8) use additional diamagnetic and correlation-inequality structure; that source does not establish the proposed bound for the present noncommuting adjoint gauge–Yukawa system.

## Gauss projection changes the source observable

Let $P$ project onto states invariant under all local gauge transformations. For one adjoint component,

\[
Pq_x^aP=0.
\tag{4}
\]

Indeed, group averaging at site $x$ projects the adjoint vector onto its invariant part, which vanishes. Thus a linear adjoint source is not an operator on the physical Hilbert space. The compressed physical perturbation $P(\sum_xh_x^aq_x^a)P$ is zero. Conversely, $\operatorname{Tr}(Pe^{-\beta(H-Jq)})$ allows intermediate charged states and is not the Gibbs partition function of the compressed physical Hamiltonian.

Local gauge invariance also implies

\[
\langle q_x^a q_y^b\rangle_{\mathrm{phys}}=0
\qquad (x\neq y)
\tag{5}
\]

for an untransported two-point function. There is therefore no physical bare-component momentum propagator whose small-momentum dependence can simply be identified with a scalar Laplacian. Wilson-line transport can make a bilocal contraction gauge invariant, but introduces path and gauge-field dependence. Radial composites such as $Q_x=|q_x|^2$ are physical; their source deformation is not the linear gradient deformation (1).

## What a Duhamel bound would control

Suppose temporarily that $A$ is a legitimate Hermitian observable in the Hilbert space under consideration. Define

\[
D_\beta(A)=\frac1\beta\int_0^\beta
\langle A(\tau)A\rangle_\beta\,d\tau,
\qquad
c_A=\langle[A,[H,A]]\rangle_\beta.
\tag{6}
\]

The spectral representation and $x\coth x\leq1+x^2/3$ give

\[
\langle A^2\rangle_\beta
\leq D_\beta(A)+\frac\beta{12}c_A.
\tag{7}
\]

For completeness, a pair of levels with gap $\Delta$ contributes to the equal-time moment $\frac{\beta\Delta}{2}\coth(\beta\Delta/2)$ times its contribution to $D_\beta(A)$, while its contribution to $c_A$ is $\beta\Delta^2$ times that contribution. Applying the displayed scalar inequality pair by pair proves (7), with zero-gap terms obtained by continuity. The related Falk–Bruch bound yields

\[
\langle A^2\rangle_\beta
\leq D_\beta(A)+\frac12\sqrt{\beta c_A D_\beta(A)}.
\tag{8}
\]

The original susceptibility/fluctuation comparison is [Falk and Bruch, *Susceptibility and fluctuation*](https://doi.org/10.1103/PhysRev.180.442). These inequalities apply to unbounded oscillator observables after suitable cutoffs and finiteness limits.

For $H=\sum p^2+$ matrix multiplication potential $+$ gauge electric energy, and a real linear coordinate $A=\sum_{x,a}f_x^a q_x^a$ on the unconstrained space,

\[
[A,[H,A]]=2\sum_{x,a}|f_x^a|^2.
\tag{9}
\]

All Yukawa and scalar multiplication potentials drop out of this commutator. Thus a normalized linear mode obeys

\[
\langle A^2\rangle_\beta\leq D_\beta(A)+\frac\beta6.
\tag{10}
\]

If an appropriate physical counterpart of a bound $D_\beta(A_k)\lesssim[\beta(\mu^2+\kappa\varepsilon(k))]^{-1}$ were obtained, (10) would be sufficient for a finite contribution from nonzero modes in three spatial dimensions at fixed ultraviolet cutoff. The distinction between Duhamel and equal-time correlations is therefore manageable at second order. Equations (4)–(5) explain why the bare linear mode does not directly supply that physical counterpart.

This does not give a sixth moment. For a multiplication operator $A=f(q)$,

\[
[A,[H,A]]=2|\nabla f|^2;
\qquad
[q^3,[H,q^3]]=18q^4.
\tag{11}
\]

An application to a cubic requires a fourth-moment input and a Duhamel estimate for the cubic itself. Linear-source Gaussian domination controls Duhamel derivatives of a source partition function; it is not an upper bound on the equal-time exponential moment. The opposite direction of Golden–Thompson noted in [local-moment-bound.md](local-moment-bound.md) remains relevant.

## Harmonic infrared benchmark

For a free scalar oscillator lattice with $A=\mu^2I+\kappa L$, the exact local variance is

\[
v_{\Lambda,\mu}
=\frac1{|\Lambda|}\sum_k
\frac{\coth[\beta\sqrt{\mu^2+\kappa\varepsilon(k)}]}
{2\sqrt{\mu^2+\kappa\varepsilon(k)}}.
\tag{12}
\]

The nonzero-mode terms are bounded in three dimensions as $\mu\downarrow0$ at fixed cutoff. The zero-mode contribution is at most

\[
\frac1{2|\Lambda|\mu}
+\frac1{2\beta|\Lambda|\mu^2},
\tag{13}
\]

using $\coth z\leq1+1/z$. Hence $|\Lambda|\asymp R^3$ and $\mu\asymp R^{-1}$ make that contribution $O(R^{-1})$. A centered Gaussian then has a sixth moment polynomial in this bounded variance.

At a fixed gauge background, heat-kernel domination for the covariant graph Laplacian likewise bounds the harmonic local covariance by the ungauged scalar covariance: each gauge parallel transport in the random-walk expansion is orthogonal and has norm one. This is a positive comparison for a quadratic conditional problem. It does not control the normalized interacting measure after adding the noncommuting fermion trace and the scalar quartic; in particular, bounded linear forces can shift harmonic means by an amount proportional to $\mu^{-2}$.

The free infrared power count is therefore favorable, but a gauge-compatible source inequality and higher local moment control are still missing. Spatial reflection positivity alone does not close either gap.
