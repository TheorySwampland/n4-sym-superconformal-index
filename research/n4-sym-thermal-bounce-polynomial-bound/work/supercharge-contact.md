# Supercharge reduction and local contact

This note tests a specific supersymmetric route to an energy bound for the normalized cubic. Writing the cubic as the special-supersymmetry variation of a gauge-invariant fermionic descendant is valid in the continuum superconformal multiplet. Bounding that descendant through its canonical anticommutator, however, introduces a positive contact proportional to the diagonal fermion cutoff kernel. The calculation takes place at the conformal origin; it does not invoke a Coulomb-branch vacuum or a flat-space Born–Oppenheimer approximation.

## Gauge-invariant canonical identity

At one spatial point of a canonical regulator, choose a complex scalar polarization $Z_a$ and a canonical complex fermion component $\psi_a$, with adjoint color index $a$. Assume

\[
\{\psi_a,\psi_b^\dagger\}
=\delta_{ab}\delta_\Lambda(x,x),
\qquad
\{\psi_a,\psi_b\}=0.
\tag{1}
\]

The scalar coordinate components commute with each other, their adjoints, and the fermions at equal time. On a spatial lattice in canonical continuum units, $\delta_\Lambda(x,x)=a^{-3}$. A homogeneous spectral regulator gives the corresponding diagonal mode kernel, of order $\Lambda^3$ for one fermion component.

Let $T_{abc}$ be a symmetric invariant tensor proportional to the $SU(N)$ tensor $d_{abc}$, with the normalization of the charged cubic absorbed into $T$. Set

\[
\mathcal O_{3,\Lambda}=T_{abc}Z_aZ_bZ_c,
\qquad
K_a=T_{abc}Z_bZ_c,
\qquad
\Xi_\Lambda=\sum_a\psi_aK_a.
\tag{2}
\]

The composites $\mathcal O_{3,\Lambda}$ and $\Xi_\Lambda$ in (2) are gauge invariant; $K_a$ transforms covariantly in the adjoint. Direct use of (1) gives

\[
\boxed{
\{\Xi_\Lambda,\Xi_\Lambda^\dagger\}
=\delta_\Lambda(x,x)\,\mathcal R_{4,\Lambda},
\qquad
\mathcal R_{4,\Lambda}:=\sum_a K_a^\dagger K_a\geq0.
}
\tag{3}
\]

Indeed, the second term in the anticommutator can be reordered using $K_aK_b^\dagger=K_b^\dagger K_a$, leaving exactly $\{\psi_a,\psi_b^\dagger\}K_aK_b^\dagger$. In particular,

\[
0\leq\Xi_\Lambda^\dagger\Xi_\Lambda
\leq\delta_\Lambda\mathcal R_{4,\Lambda},
\qquad
0\leq\Xi_\Lambda\Xi_\Lambda^\dagger
\leq\delta_\Lambda\mathcal R_{4,\Lambda}.
\tag{4}
\]

The identities survive restriction to the Gauss-invariant Hilbert space: every displayed composite preserves that space. Thus this gauge-invariant route avoids the separate difficulty that a single elementary adjoint fermion takes a physical state out of the physical subspace. It does not avoid the contact kernel in (3).

## What special supersymmetry supplies

For the renormalized half-BPS primary $\mathcal O_3$, choose a Poincaré supercharge $Q$ which does not annihilate it, and let $\Xi_R$ be the corresponding one-fermion descendant, with normalization chosen so its elementary expression is proportional to $\operatorname{tr}(\psi Z^2)$. At the flat conformal origin, a matching special supercharge $S$ gives

\[
[S,\mathcal O_3(0)]=0,
\qquad
\{S,\Xi_R(0)\}=c_3\mathcal O_3(0),
\qquad c_3>0.
\tag{5}
\]

This follows by applying the graded Jacobi identity to $\Xi_R=[Q,\mathcal O_3]$ and using $\{S,Q\}=D+\text{rotation}+\text{R-symmetry}$ on the highest-weight component. The constant $c_3$ depends on conventions for the supercharges and descendant, but only on this fixed short multiplet, not on the gauge rank. The relevant primary and supercharge relations are summarized in [Ryzhov, section 2, Eqs. (4)–(10)](https://arxiv.org/html/hep-th/0109064#S2).

The location in (5) matters. Bare special supersymmetry has position-dependent terms away from the flat origin. At a fixed point $p$, one can conjugate $S$ by translations to obtain $S_p$; since $[P,S]\sim Q$, this is a fixed linear combination of special and Poincaré supercharges. It has the local relation $\{S_p,\Xi_R(p)\}=c_3\mathcal O_3(p)$. A point of the unit cylinder maps to a finite nonzero flat-space point, so this translated charge, or the equivalent cylinder Killing-spinor combination, is needed there. One must not apply $S\psi\propto Z$ without the additional position-dependent terms at an arbitrary cylinder point.

Equation (5) is a continuum identity between renormalized operators. A spatial Wilson or mode cutoff does not preserve the full superconformal algebra automatically. The exact canonical identity (3) and the continuum identity (5) therefore are distinct inputs. A regulator proof must establish a compatible regulated Ward identity or control its limiting error; no such regulator theorem is assumed here.

## Conditional energy inequality and its contact cost

To exhibit the obstruction even under favorable Ward assumptions, suppose the regulated descendant obeys the relevant identity in (5). This grants a compatible exact or restored Ward identity for the norm argument; it is not a property proved for the finite Wilson cutoff. Use dimensionless cylinder energy $D=R(H-E_{\rm vac})$ and its projection $P_E$. Supercharges change $D$ by $1/2$. Positivity of the superconformal anticommutators, summed over the finite set of supercharges, bounds their norms on energy-truncated states by a fixed constant times $\sqrt{E+1}$. Thus, for a fixed insertion point,

\[
\begin{aligned}
\|P_E\mathcal O_{3,\Lambda}P_E\|
&\leq C\sqrt{E+1}
\|P_{E+1/2}\Xi_\Lambda P_{E+1/2}\|\\
&\leq C\sqrt{E+1}\,
\delta_\Lambda(x,x)^{1/2}
\|P_{E+1/2}\mathcal R_{4,\Lambda}P_{E+1/2}\|^{1/2}.
\end{aligned}
\tag{6}
\]

The fixed constant includes the two terms of the anticommutator and $c_3^{-1}$. The first line retains intermediate energy projections. The second line uses (4) after dropping such a projection. That step is valid, but it is precisely where the canonical contact reappears.

The first line is a useful reduction under the stated Ward premise if a uniform energy-compressed descendant norm can be established independently. To use the second line for an interacting renormalized descendant, one must also identify it with the canonical regulated product or control its composite counterterms. No all-coupling identification of $\Xi_R$ with the bare product $\Xi_\Lambda$ is claimed. Even after granting that identification, the second line supplies no uniform estimate: a finite bound on a renormalized quartic does not replace the positive bare quartic on its right. A proof that retains and controls the intermediate projections may still succeed; (6) does not rule it out.

## Explicit free conformal-origin contact

The cutoff dependence can be evaluated without an interacting or Coulomb-branch assumption. Take canonical free complex scalars with

\[
\langle Z_a(x)Z_b^\dagger(0)\rangle
=\frac{\delta_{ab}}{4\pi^2|x|^2},
\]

and normalize the charged cubic by

\[
\langle\mathcal O_3(x)\mathcal O_3^\dagger(0)\rangle
=|x|^{-6}.
\]

Wick contraction fixes

\[
6\|T\|_{\rm HS}^2=(4\pi^2)^3.
\tag{7}
\]

With a common sharp three-momentum cutoff,

\[
\delta_\Lambda(x,x)=\frac{\Lambda^3}{6\pi^2},
\qquad
C_\Lambda:=\langle Z_aZ_a^\dagger\rangle
=\frac{\Lambda^2}{8\pi^2}
\quad\text{for one fixed color component}.
\tag{8}
\]

Then

\[
\langle\mathcal R_{4,\Lambda}\rangle_0
=2\|T\|_{\rm HS}^2 C_\Lambda^2
=\frac{\pi^2}{3}\Lambda^4,
\]

\[
\boxed{
\langle\{\Xi_\Lambda,\Xi_\Lambda^\dagger\}\rangle_0
=\frac{\Lambda^7}{18}.
}
\tag{9}
\]

The numerical coefficient uses the descendant normalization in (2), not a separately unit-normalized spinor descendant. The power $\Lambda^7$ is unaffected by that convention. The normalization removes the color-tensor size, but not the local ultraviolet contact. The same leading power occurs on a fixed smooth sphere at cutoffs much larger than its inverse radius.

Normal ordering $\Xi_\Lambda$ itself does not remove (9). In this charged free component there is no scalar self-contraction among the two $Z$ fields, and no scalar–fermion contraction. The positive anticommutator still contracts the fermion from one insertion with its adjoint from the other insertion.

More explicitly, define

\[
M_{ce}:=\sum_{a,b}T_{abc}\overline{T_{abe}}.
\]

Wick ordering the complete quartic gives

\[
\mathcal R_{4,\Lambda}
=:\mathcal R_{4,\Lambda}:
+4C_\Lambda\sum_{c,e}M_{ce}:Z_cZ_e^\dagger:
+2C_\Lambda^2\|T\|_{\rm HS}^2I.
\tag{10}
\]

The last term is positive and yields (9) after multiplication by $\delta_\Lambda$. Subtracting it and the lower Wick contractions changes the operator in (3). The resulting Wick polynomial is not positive, so (4) cannot be retained with that replacement.

## Result

The protected supermultiplet identity expresses the cubic through a gauge-invariant fermionic descendant and therefore provides the first line of (6). The elementary CAR estimate for that descendant introduces the exact positive contact (3), already of order $\Lambda^7$ in the normalized free conformal-origin vacuum. Supersymmetry does not cancel a positive anticommutator by the same mechanism that cancels Hamiltonian zero-point terms.

This identifies a specific limitation of the proposed supersymmetric Sobolev route, not a counterexample to an ultraviolet-uniform energy bound for the cubic. Such a bound would have to retain intermediate energy damping or supply a distinct renormalized descendant estimate. Protected dimension, individual composite normal ordering, and the canonical fermion anticommutator do not supply that step.
