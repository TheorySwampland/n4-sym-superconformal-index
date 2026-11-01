# An exact energy bound in protected conformal families

Protected data give more than a vacuum matrix element: they control the cubic between half-BPS scalar primary states, including arbitrary multitraces, arbitrarily large charge, and every R-symmetry polarization. Differentiating these protected three-point functions extends the control to all ordinary conformal descendants in these families. This note transports the free-field energy bound to that complete family block, with sharper estimates on primary subspaces, uniformly in rank and coupling. Transitions involving other conformal families remain uncontrolled, so this is not the all-state bound required in [separated-midpoint.md](separated-midpoint.md).

## Exact protected Hilbert space

Work on the unit cylinder and use the same complex scalar $Z$ as in problem 117. Let $\mathcal B_{N,J}$ be the space of gauge-invariant holomorphic primary states built from $J$ copies of $Z$, with all finite-$N$ trace relations imposed. Every such state has cylinder energy and R charge $J$. Put

\[
\mathcal B_N=\bigoplus_{J\geq0}\mathcal B_{N,J},
\qquad \Pi_N:\mathcal H_N\longrightarrow\mathcal B_N.
\]

This is the primary chiral ring in one fixed highest-weight polarization; it is not the full set of states belonging to half-BPS supermultiplets.

The inner products and multiplication matrix elements in this sector are coupling independent after the elementary normalization is fixed. [Baggio, de Boer and Papadodimas, arXiv:1203.1036, sections 5–6](https://arxiv.org/html/1203.1036#S6) proves the half-BPS three-point and extremal nonrenormalization statements. For arbitrary $SU(N)$, [Gerchkovitz et al., arXiv:1602.05971, section 3.2.1, Eq. (3.30)](https://arxiv.org/html/1602.05971#S3.SS2.SSS1) identifies the exact chiral-ring inner products with their tree expressions, including multitrace operators. Thus this Hilbert space and its multiplication maps are isometric to the invariant holomorphic sector of a Gaussian complex adjoint matrix. Degenerate operators may require a choice of parallel basis along the conformal manifold; the operator norms below are independent of that choice.

Let $C_{3,N}$ be the charge-$+3$ primary normalized by

\[
\langle C_{3,N}(x)\overline C_{3,N}(0)\rangle=|x|^{-6}.
\]

Then the Hermitian observable of problem 117 is

\[
O_N=\frac{C_{3,N}+\overline C_{3,N}}{\sqrt2}.
\tag{1}
\]

At a unit-radius insertion, a matrix element of $C_{3,N}$ between charge-$J$ and charge-$(J+3)$ primary states is an extremal three-point coefficient. It equals multiplication by the normalized cubic in the Gaussian chiral ring. Charge conservation excludes other blocks. Consequently

\[
\Pi_NO_N(0,\Omega)\Pi_N
=\frac{M_{3,N}+M_{3,N}^{\dagger}}{\sqrt2},
\tag{2}
\]

where $M_{3,N}:\mathcal B_{N,J}\to\mathcal B_{N,J+3}$ is chiral multiplication. Scalar primary states make this block independent of $\Omega$.

## Rank-independent creation estimate

Realize the complex adjoint Gaussian space as the bosonic Bargmann space over $h_N\simeq\mathbb C^{N^2-1}$. The degree-$J$ sector is $\operatorname{Sym}^J h_N$. Gauge invariance selects a subspace and cannot increase an operator norm. All finite-rank trace identities are already present in this realization.

Vacuum normalization identifies the cubic with a unit vector $v_{3,N}\in\operatorname{Sym}^3h_N$. Its creation operator acts on a symmetric $J$-particle tensor $\psi_J$ by

\[
M_{3,N}\psi_J
=\sqrt{\frac{(J+3)!}{3!J!}}\,
\operatorname{Sym}_{J+3}(v_{3,N}\otimes\psi_J).
\tag{3}
\]

The symmetrizer is an orthogonal projection and $\|v_{3,N}\|=1$. Therefore

\[
\boxed{
\|M_{3,N}\psi_J\|
\leq\sqrt{\frac{(J+1)(J+2)(J+3)}6}\,\|\psi_J\|.
}
\tag{4}
\]

The bound has no species or rank factor. It applies to arbitrary coherent superpositions within the degree-$J$ invariant space, not just to one trace or one chosen large-charge state. Its interacting validity follows from the protected isometry above, rather than from treating the interacting fields as free outside this sector.

Let $\Pi_{N,\leq L}$ project to primary charges $J\leq L$, with integer $L\geq3$. In a surviving raising block one has $J\leq L-3$. Equations (2)–(4) give

\[
\boxed{
\|\Pi_{N,\leq L}O_N\Pi_{N,\leq L}\|
\leq\sqrt{\frac{L(L-1)(L-2)}3}.
}
\tag{5}
\]

For $L<3$ this compressed operator vanishes. Equation (5) is an actual finite-$N$, all-coupling estimate, including the trajectory $\lambda_N=\sqrt N$, on the stated protected block.

## A two-sided energy bound

Let $H_{\mathcal B}$ act as $J$ on $\mathcal B_{N,J}$ and put $Q_{\mathcal B}=1+H_{\mathcal B}$. The raising block of $Q_{\mathcal B}^{-1}M_{3,N}Q_{\mathcal B}^{-1}$ has norm at most

\[
\frac{\sqrt{(J+1)(J+2)(J+3)/6}}{(J+1)(J+4)}
\leq\frac14.
\tag{6}
\]

The inequality follows after squaring from

\[
6(J+1)(J+4)^2-16(J+2)(J+3)
=6J^3+38J^2+64J\geq0.
\]

Distinct input charges have distinct output charges, so the norm of the entire raising operator is the supremum of its block norms. Adding its adjoint in (2) proves

\[
\boxed{
\left\|Q_{\mathcal B}^{-1}\Pi_NO_N\Pi_NQ_{\mathcal B}^{-1}\right\|
\leq\frac1{2\sqrt2}.
}
\tag{7}
\]

This is a uniform two-sided energy-bound coefficient for the complete one-polarization half-BPS primary ring. On a sphere of radius $R$, the corresponding dimensionless statement uses $R^3O_N$ and $Q_{\mathcal B}=1+RH_{\mathcal B}$.

## Every half-BPS primary polarization

The three-point nonrenormalization theorem in [Baggio, de Boer and Papadodimas, section 5](https://arxiv.org/html/1203.1036#S5) applies to all half-BPS primaries, not just extremal charge alignments. Let $\Pi^{\rm half}_{N,\leq L}$ therefore project to the full space of half-BPS scalar primary states of dimension at most $L$, including every R-symmetry polarization. Its inner products and every matrix element of the cubic within this space equal the free-theory values in compatible normalized bases.

At zero coupling all these primary states lie in the lowest-spherical-mode Fock space of $6(N^2-1)$ real scalar oscillators. The normalized real cubic in that space is

\[
P_3=T_{abc}:(a_a+a_a^\dagger)(a_b+a_b^\dagger)(a_c+a_c^\dagger):,
\qquad T_{abc}=T_{(abc)},\qquad \|T\|_{\rm HS}=\frac1{\sqrt6}.
\]

The four normal-ordered terms have $r$ creations and $s=3-r$ annihilations, with coefficients $\binom3r$. On a fixed degree-$J$ input and degree-$J'=J-s+r$ output, the creation/annihilation tuple estimate gives

\[
\left|\left\langle\phi_{J'},
T\,a^{\dagger r}a^s\psi_J\right\rangle\right|
\leq\frac1{\sqrt6}\sqrt{(J')_r(J)_s}\,
\|\phi_{J'}\|\|\psi_J\|,
\]

where $(J)_s=J(J-1)\cdots(J-s+1)$, interpreted as zero for $J<s$. This follows by summing the squared norms of the annihilation tuples, which gives $(J)_s$, and bounding every rectangular splitting of $T$ by its Hilbert–Schmidt norm. If both degrees are at most $L$, the coefficient is at most $L^{3/2}/\sqrt6$. For each fixed split, distinct input degrees have distinct output degrees. Summing the four split norms therefore proves

\[
\boxed{
\|\Pi^{\rm half}_{N,\leq L}O_N\Pi^{\rm half}_{N,\leq L}\|
\leq\frac8{\sqrt6}L^{3/2}.
}
\tag{8}
\]

The free oscillator estimate bounds a larger space than the half-BPS primary subspace; projection can only reduce its norm. Protected three-point data then transport the compressed bound to every coupling at the same finite rank. Equation (8) therefore includes non-extremal primary matrix elements and all R polarizations. It still does not include transitions to a conformal or superconformal descendant, or to a long multiplet.

## The complete conformal descendant block

There is a direct extension that restores the infinite conformal descendant tower. Let $\Lambda_N$ project to the closed span of all ordinary conformal descendants of all half-BPS scalar primaries, including every charge, trace structure, and R polarization. Here an ordinary conformal descendant is generated by spacetime translations $P_\mu$ from a scalar primary. No identification of additional supercharge-generated conformal primaries is assumed. The subspace is invariant under the cylinder Hamiltonian, with descendant energies $J+n$.

The conformal descendant Gram matrices are determined by the primary inner products, their protected dimensions $J$, and the conformal algebra. Matrix elements of $O_N$ between two descendants are derivatives of the corresponding primary three-point function. The insertion points are separated, so no contact-term inference is involved. Therefore the protected primary data produce an isometry $U_N$ from this interacting family subspace to its free-theory counterpart, satisfying

\[
U_NH\Lambda_NU_N^{-1}=H_0\Lambda_N^{(0)},
\qquad
U_N\Lambda_NO_N\Lambda_NU_N^{-1}
=\Lambda_N^{(0)}O_N^{(0)}\Lambda_N^{(0)}
\tag{9}
\]

as quadratic forms on finite linear combinations of descendants. Possible unitary mixing among protected primaries is included in $U_N$. This conclusion follows from differentiating the nonrenormalized data; it is not a claim that the full interacting Hilbert space is free.

The full free-field estimate already proved in [separated-midpoint.md, Eqs. (8)–(10)](separated-midpoint.md) applies to the right-hand side of (9), and compression cannot increase its norm. With $P(E)$ the cylinder energy projection and $Q=1+H$, it follows that

\[
\boxed{
\|\Lambda_NP(E)O_NP(E)\Lambda_N\|
\leq\frac8{\sqrt6}E^3,
\qquad
\|Q^{-4}\Lambda_NO_N\Lambda_NQ^{-4}\|
\leq\frac{552}{35\sqrt6}.
}
\tag{10}
\]

Both constants are independent of rank and coupling. The bounded continuation of the damped quadratic form follows from the free estimate, so (10) does not assume its finiteness in advance. This gives an interacting, all-energy estimate on an infinite-dimensional block that includes the vacuum and its full $O_3$ conformal tower. Its validity is not limited to a fixed number of protected particles or a fixed charge cutoff.

## Why the full midpoint remains outside this estimate

The projection is essential. The full local operator can send a state in $\Lambda_N\mathcal H_N$ into other conformal families, including long representations. Equation (10) controls $\Lambda_NO_N\Lambda_N$, not $O_N\Lambda_N$ and not $O_N$ on arbitrary states. Since compression decreases operator norm, a bound for the compressed operator cannot upper-bound the full one.

Even the vacuum distinguishes the primary and descendant estimates. The point field creates an infinite conformal-descendant tower; its exact vacuum cylinder spectral tail already forces $s>3$ for $\|(1+H)^{-s}O_N(1+H)^{-s}\|$ in the free benchmark described in [separated-midpoint.md](separated-midpoint.md). The primary-ring projection removes that tower, which explains why the smaller exponent in (7) is possible. The full conformal-family estimate (10) retains it and uses $s=4$.

Likewise, a thermal trace restricted to these families does not upper-bound the full ordinary canonical correlator. Positivity of a filtered norm does not permit dropping the omitted states in an upper estimate. The concrete remaining question is whether an analogue of (10) controls the off-diagonal blocks involving $1-\Lambda_N$ and the block within that complement, uniformly over energy, multiplicity, rank, and coupling. The form-factor kernel criterion in [form-factor-energy-bound.md](form-factor-energy-bound.md) specifies one possible form of that additional information; protected three-point data alone do not supply it.
