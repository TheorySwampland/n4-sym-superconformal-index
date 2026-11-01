# Dirac equation for the cubic descendant

This note retains the energy projections in the supersymmetric route of [supercharge-contact.md](supercharge-contact.md) and examines the actual SYM fermion equation. The gauge-Yukawa source cancels exactly inside the charged cubic descendant. The surviving source involves a specific quartic commutator operator, rather than an elementary charged field. That operator has a nonzero planar one-loop anomalous dimension, so a protected-multiplet identity alone does not close the proposed norm estimate.

## Equation and exact trace cancellation

Write $\mathcal N=4$ SYM as an $\mathcal N=1$ vector multiplet $(A_\mu,\lambda)$ and three adjoint chiral multiplets $(Z_i,\psi_i,F_i)$, $i=1,2,3$. The component gauge and superpotential Yukawa terms are displayed in [Ryzhov, Appendix A, Eq. (104)](https://arxiv.org/html/hep-th/0109064#A1). The equation of the left-handed chiral fermion can be written

\[
i\bar\sigma^{\mu\dot\alpha\alpha}D_\mu\psi_{1\alpha}
=c_g[Z_1,\bar\lambda^{\dot\alpha}]
+c_W\left(
[\bar Z_2,\bar\psi_3^{\dot\alpha}]
-[\bar Z_3,\bar\psi_2^{\dot\alpha}]
\right).
\tag{1}
\]

Here $c_g$ and $c_W$ denote the Yukawa coefficients in the chosen field and phase conventions. They are fixed multiples of the common SYM coupling after canonical normalization; their numerical phases have no role below. Equation (1) specifies their convention. In particular, its gauge-Yukawa scalar is $Z_1$, while the superpotential term contains the two conjugate transverse scalars.

Let

\[
\Xi_\alpha=\nu\operatorname{tr}(\psi_{1\alpha}Z_1^2).
\tag{2}
\]

The ordinary derivative of the gauge-invariant trace is the trace of the covariant derivative. Applying the Leibniz rule gives

\[
i\bar\sigma^{\mu\dot\alpha\alpha}\partial_\mu\Xi_\alpha
=c_W\mathcal S^{\dot\alpha}
+\mathcal R^{\dot\alpha},
\tag{3}
\]

where

\[
\mathcal S^{\dot\alpha}
=\nu\operatorname{tr}\left[
Z_1^2\left(
[\bar Z_2,\bar\psi_3^{\dot\alpha}]
-[\bar Z_3,\bar\psi_2^{\dot\alpha}]
\right)\right],
\tag{4}
\]

\[
\mathcal R^{\dot\alpha}
=i\nu\bar\sigma^{\mu\dot\alpha\alpha}
\operatorname{tr}\left[
\psi_{1\alpha}\bigl((D_\mu Z_1)Z_1+Z_1D_\mu Z_1\bigr)
\right].
\tag{5}
\]

There is no $c_g$ term in (3), because

\[
\boxed{
\operatorname{tr}([Z_1,\bar\lambda]Z_1^2)=0.
}
\tag{6}
\]

This uses only trace cyclicity and the bosonic nature of $Z_1$. It holds for every $SU(N)$ and does not require a commuting-scalar background, planar approximation, or weak coupling. It is more specific than replacing the fermion equation by a generic source of the form $A\psi+X\psi$.

Equations (1)–(6) are exact classical local identities and identities for suitably point-split bare expressions with the equation-of-motion prescription understood. A continuum quantum statement requires matched composite renormalization and permits the usual contact terms at coincident external insertions. A finite Wilson lattice neither preserves the full supersymmetry nor obeys the continuum Leibniz rule exactly. Thus this note does not assert an uncorrected equality of all bare finite-cutoff composites. The algebraic disappearance of the gauge commutator is the part which does not depend on operator normalization.

## The surviving quartic operator

Define

\[
\mathcal U_4=\nu\operatorname{tr}
\left(Z_1^2[\bar Z_2,\bar Z_3]\right).
\tag{7}
\]

Choose the $\mathcal N=1$ antichiral supercharge normalization so that $[\bar Q, Z_i]=0$ and $[\bar Q_{\dot\alpha},\bar Z_i]=\bar\psi_{i\dot\alpha}$. Its graded action gives

\[
\boxed{
[\bar Q_{\dot\alpha},\mathcal U_4]
=\mathcal S_{\dot\alpha}.
}
\tag{8}
\]

A conventional $\sqrt2$ in the supercharge transformation simply rescales (8). This source is gauge invariant, so Gauss projection is not an obstruction at this stage.

The fact that (8) is a supersymmetry variation does not make $\mathcal U_4$ protected. For example, with superpotential $W=h\operatorname{tr}(Z_1[Z_2,Z_3])$, the auxiliary equation has $F_1=-\bar h[\bar Z_2,\bar Z_3]$. The highest component of the chiral superfield $\nu\operatorname{tr}\Phi_1^3$ is proportional to

\[
\mathcal D_4
=\nu\operatorname{tr}(Z_1^2F_1-Z_1\psi_1\psi_1)
=-\bar h\mathcal U_4-\mathcal V_4,
\qquad
\mathcal V_4=\nu\operatorname{tr}(Z_1\psi_1\psi_1).
\tag{9}
\]

It is the appropriately renormalized **combination** $\mathcal D_4$ that belongs to the protected cubic multiplet. In the full interacting theory the component representatives and their mixing must be matched in a supersymmetric renormalization scheme.

Attempting to replace $\mathcal U_4$ by (9) does not yield an independent bound. Antichiral supersymmetry maps the top component $\mathcal D_4$ to a spacetime derivative of $\Xi$, while acting on $\mathcal V_4$ produces the derivative-product terms in (5). Substitution therefore reconstructs (3), up to the same normalization and contact prescriptions. It does not eliminate the unknown matrix elements on the right-hand side.

## Explicit one-loop long-sector contribution

There is a direct perturbative check that $\mathcal U_4$ alone is not protected. Conjugating two of the three complex scalar planes is an $SO(6)$ rotation, so

\[
X=Z_1,\qquad Y=\bar Z_2,\qquad Z=\bar Z_3
\]

can be treated as a holomorphic $SU(3)$ scalar sector. The trace contraction in the planar scalar spin chain vanishes on this sector. [Minahan–Zarembo, Eq. (2.13)](https://arxiv.org/html/hep-th/0212208#S2) therefore gives

\[
\Gamma_{\rm 1\ loop}
=\frac{\lambda}{8\pi^2}\,h,
\qquad
h=\sum_{\ell=1}^4(1-P_{\ell,\ell+1}),
\tag{10}
\]

with cyclic site labels. In the cyclic-word basis

\[
A=\operatorname{tr}(XXYZ),
\qquad B=\operatorname{tr}(XXZY),
\qquad C=\operatorname{tr}(XYXZ),
\]

the four adjacent exchanges give

\[
hA=3A-B-2C,
\qquad
hB=3B-A-2C.
\tag{11}
\]

Since $\mathcal U_4/\nu=A-B$,

\[
\boxed{
h\mathcal U_4=4\mathcal U_4,
\qquad
\gamma_{\mathcal U_4}
=\frac{\lambda}{2\pi^2}+O(\lambda^2)
\quad\text{at planar weak coupling}.
}
\tag{12}
\]

This is a calculation of the leading scalar representative in perturbation theory. Mixing with fermion-containing representatives enters beyond the scalar one-loop analysis; it is consistent with protection of the different combination (9). Neither (12) nor the cited spin-chain formula establishes an exact finite-$N$ anomalous dimension or an estimate at $\lambda_N=\sqrt N$.

The nonzero result suffices for the present purpose: an individual source in the actual descendant equation is not fixed by the protected dimension and normalization of $\mathcal O_3$. It is not a generic hypothetical long operator inserted into the argument. In the complete renormalized right-hand side of (3), any long-multiplet components must cancel between the superpotential source and the derivative product, because the left-hand side is a protected descendant. Estimating those terms separately by a triangle inequality discards that cancellation. Keeping their full protected combination instead gives the original derivative of $\Xi$, rather than a new bound.

## What energy projection leaves unresolved

Insert energy projections on both sides of (3). Time differentiation becomes the energy-transfer operation

\[
P_E\partial_t\Xi P_F
=i\bigl(H_E(P_E\Xi P_F)-(P_E\Xi P_F)H_F\bigr).
\tag{13}
\]

Spatial spectral calculus or an elliptic estimate can then relate the compressed spinor to the compressed source

\[
c_WP_E[\bar Q,\mathcal U_4]P_F
+P_E\mathcal R P_F.
\tag{14}
\]

The supercharge in the first term costs only an energy factor and shifted energy projections, as in [supercharge-contact.md](supercharge-contact.md). It does not bound $P_{E'}\mathcal U_4P_{F'}$. The second term contains differentiated scalar–fermion products; replacing them by a derivative of the entire descendant returns the original equation.

On a fixed sphere the conformal map adds known geometric lower-order terms and replaces the flat spatial derivative by the spinor covariant derivative. It does not remove the interaction source (7). Finite energy and angular-momentum transfer restrict spatial harmonics, but do not set the norm of the surviving local composite on those harmonics.

Thus the projected Dirac route gains an exact gauge-Yukawa cancellation and identifies a smaller, gauge-invariant set of quantities to control. It does not presently close on the protected multiplet: it requires an all-state bound for the explicit unprotected quartic source, or a new inequality controlling its combination with the derivative product. No rank-polynomial bound on those matrix elements is established here.
