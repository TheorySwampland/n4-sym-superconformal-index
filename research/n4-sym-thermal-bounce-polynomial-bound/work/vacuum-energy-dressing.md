# Vacuum dressing and free conformal energy

Restoring supersymmetry does not by itself transfer the free-field point-operator bound to the interacting theory through a comparison with the positive free conformal Hamiltonian. There is a concrete obstruction already at the conformal origin: at second order, the Yukawa vertex produces a positive free-energy expectation in the dressed vacuum proportional to $g_{\rm YM}^2N(N^2-1)V\Lambda^4$. Vacuum-energy and mass counterterms do not remove that coefficient. This is a perturbative obstruction to the proposed comparison, not a nonperturbative disproof of an interacting point-field energy bound.

The exact finite-mode counterpart is derived in [supersymmetric-coercivity.md](supersymmetric-coercivity.md): supersymmetric zero-point cancellation is compatible with an ultraviolet-divergent expectation of a different, positive free Hamiltonian. The present note identifies the corresponding canonical mechanism in the actual SYM Yukawa interaction.

## The proposed comparison

At a finite canonical ultraviolet cutoff $\Lambda$, identify the physical perturbative Hilbert space with the free Coulomb-gauge Fock space, with the residual global color-singlet condition. Longitudinal gauge variables are eliminated by Gauss law; their Coulomb interaction starts at second order in the coupling. Let $H_{0,\Lambda}\geq0$ be the free part of the same canonical regulator, with its vacuum energy subtracted. It tends at low energy to the massless free conformal Hamiltonian on $S^3_R$. Its vacuum is $|0\rangle$, with a gap on the orthogonal subspace. For a Wilson regulator the free Wilson term is included in this reference, avoiding a separate mismatch already at zero coupling.

A possible shortcut to the interacting point-field estimate would require a comparison such as

\[
H_\Lambda\geq c H_{0,\Lambda}-C,
\qquad c>0,
\tag{1}
\]

with constants uniform in $\Lambda$, followed by graph-norm control sufficient for the two-sided powers used in [separated-midpoint.md](separated-midpoint.md). Even (1) is not supplied by the identity expressing the total supersymmetric energy as a sum of supercharge squares. The free energy on its right is a different positive operator.

## A counterterm-independent second-order coefficient

Write the canonical weak-coupling expansion at fixed rank as

\[
H_\Lambda(g)=H_{0,\Lambda}+gV_{1,\Lambda}
+g^2V_{2,\Lambda}+\cdots,
\qquad g=g_{\rm YM}.
\tag{2}
\]

The renormalized vacuum energy is set to zero, as appropriate for the cylinder dilatation generator. Put $Q_0=1-|0\rangle\langle0|$ and assume $\langle0|V_1|0\rangle=0$. Ordinary ground-state perturbation theory gives

\[
|\Omega_\Lambda(g)\rangle
=|0\rangle-gH_{0,\Lambda}^{-1}Q_0V_{1,\Lambda}|0\rangle+O(g^2).
\tag{3}
\]

It follows that

\[
\boxed{
\langle H_{0,\Lambda}\rangle_{\Omega(g)}
=g^2\mathcal S_\Lambda+O(g^3),
\qquad
\mathcal S_\Lambda
=\langle0|V_{1,\Lambda}Q_0H_{0,\Lambda}^{-1}Q_0V_{1,\Lambda}|0\rangle\geq0.
}
\tag{4}
\]

The $O(g^2)$ correction to the vacuum vector, its normalization, and $V_2$ cannot alter (4), because $H_0|0\rangle=0$. In particular, scalar mass counterterms, the order-$g^2$ scalar quartic and Coulomb terms, and an additive vacuum-energy counterterm do not cancel this coefficient.

The total vacuum-energy cancellation is instead

\[
E^{(2)}_\Lambda=\langle0|V_{2,\Lambda}|0\rangle-\mathcal S_\Lambda=0.
\tag{5}
\]

At this order, the expectations of the three terms in (2) contribute $+g^2\mathcal S_\Lambda$, $-2g^2\mathcal S_\Lambda$, and $+g^2\mathcal S_\Lambda$. Their sum vanishes while the positive free energy remains nonzero. This is the relevant distinction between total supersymmetric cancellation and coercivity by $H_0$.

## A positive Yukawa sector at the conformal origin

The dimensionally reduced SYM action contains nonzero interactions of a complex adjoint scalar with two distinct Weyl-fermion flavors. In canonical notation one component has the form

\[
V_Y=c_Y\int d^3x\,
f^{abc}Z^a\epsilon^{\alpha\beta}\psi^b_{i,\alpha}\psi^c_{j,\beta}
+\mathrm{h.c.},
\qquad i\neq j,
\tag{6}
\]

with $c_Y\neq0$ fixed independently of rank after the coupling $g$ is extracted. This is a component of the ordinary SYM Yukawa term, for example in [Elliott–Giedt–Moore, Eq. (1)](https://arxiv.org/html/0806.0013). No Coulomb-branch expectation value is used in (6).

Acting on the free vacuum, (6) creates a scalar and two fermions. This final Fock sector is orthogonal to the sectors created by gauge cubic vertices. Choosing a fixed nonzero scalar/flavor polarization therefore gives a positive contribution to $\mathcal S_\Lambda$ that cannot be canceled by a different cubic interaction.

In local flat-space mode coordinates, the contribution per spatial volume has the form

\[
\frac{\mathcal S_{Y,\Lambda}}{V}
=c'_Y\sum_{abc}|f^{abc}|^2
\int_{\mathcal R_\Lambda}\frac{d^3p\,d^3q}{(2\pi)^6}
\frac{1-\widehat p\cdot\widehat q}
{|p+q|\,[|p|+|q|+|p+q|]},
\tag{7}
\]

where $c'_Y>0$ absorbs normalization and the fixed flavor choice, and $\mathcal R_\Lambda$ restricts all three individual momenta below the canonical cutoff. The scalar mode contributes $1/(2|p+q|)$, the resolvent in (4) contributes the inverse total energy, and the unit-normalized Weyl spinors give the displayed nonnegative angular factor. The exact overall coefficient is immaterial for the lower bound.

To isolate a strict lower bound, restrict $|p|$ and $|q|$ to $[\Lambda/4,\Lambda/3]$ and restrict their angle to $-1/2\leq\widehat p\cdot\widehat q\leq0$. Then $|p+q|$ and the total energy are comparable to $\Lambda$, every constituent is below cutoff, and the angular factor is bounded below. The integration region has volume proportional to $\Lambda^6$. Consequently

\[
\boxed{
\mathcal S_{Y,\Lambda}
\geq c\,C_A\dim SU(N)\,V\Lambda^4
=c\,N(N^2-1)V\Lambda^4,
}
\tag{8}
\]

for a fixed $c>0$ in these conventions. This is a hard-momentum contribution; no soft or collinear singularity is needed. The color factor follows from $f^{acd}f^{bcd}=C_A\delta^{ab}$ with $C_A=N$.

Equation (7) uses a continuum canonical spectral cutoff. The power and strict positivity persist for the nearest-neighbor Wilson candidate: choose $a|p|$ and $a|q|$ in a sufficiently small but fixed interval and keep the noncollinear angular patch. The free spinors and dispersions are continuous deformations of the massless ones there, while $|p|,|q|$ still scale as $a^{-1}$. The lower-bound coefficient changes, but it remains positive and the contribution scales as $a^{-4}$.

On a fixed sphere the same leading local phase-space density gives the $V\Lambda^4$ ultraviolet term; curvature changes lower-order terms. Equivalently, for $D_0=RH_0$ the leading term is proportional to $N(N^2-1)(R\Lambda)^4$. The statement on the sphere is the ultraviolet asymptotic of the canonical perturbative coefficient, not an asserted finite-cutoff equality with plane-wave momentum sums.

In a positive canonical mode regulator, the contribution (8) is a sum of squared matrix elements. A regularization convention that discards power divergences does not turn this positive finite-mode expectation into a uniformly bounded one.

## What this excludes and what it does not

If (1) is tested on the interacting vacuum, its right-hand side requires

\[
C\geq c\langle H_{0,\Lambda}\rangle_{\Omega(g)}.
\tag{9}
\]

Thus a perturbative comparison with cutoff-controlled remainder must retain an additive term of order $g^2N(N^2-1)V\Lambda^4$. Restoring the counterterms in [sym-counterterm.md](sym-counterterm.md) does not remove that term at order $g^2$.

The perturbative expansion of the vacuum is itself not uniform in the ultraviolet. Accordingly, (8) is not promoted to an exact lower bound on $\langle H_0\rangle$ at a fixed nonzero coupling after the cutoff is removed. It proves failure of a termwise perturbative coercivity argument and identifies the missing vacuum-dressing control. The exact supersymmetric model in [supersymmetric-coercivity.md](supersymmetric-coercivity.md) separately proves that supercharge positivity alone cannot resolve this issue.

Subtracting a divergent expectation from $H_0$ gives up its positive free number-operator meaning. Using a coupling-dependent unitary to define a dressed free Hamiltonian instead moves the task to controlling that unitary, its action on energy, and its action on the normalized local cubic. No cutoff-uniform control of those operations is obtained here. In particular, a quadratic-form comparison, even if repaired, would still not automatically compare arbitrary powers of two noncommuting Hamiltonians.

The desired interacting estimate for $O_N$ may still hold directly. Its protected two-point normalization and the complete protected-family block established in [protected-sector-energy.md](protected-sector-energy.md) are consistent with such an estimate. The result here is narrower: exact supersymmetric cancellation does not justify replacing the interacting conformal energy by the undressed positive free energy in the all-state point-field argument. No large-rank conclusion follows from the weak-coupling coefficient along $\lambda_N=\sqrt N$.
