# Local all-NS sphere vertex

The existing scalar, ghost-kernel, and finite odd-action estimates combine into a pointwise bound for one specified sphere-CFT vertex convention. The remaining identification is exact: after the same puncture conditions and smooth antighost constraints are imposed, the normalized sphere ghost covariance is the localized Green operator already estimated. The external oscillator coefficients are extracted in the original graft coordinates, so no additional coordinate-change operator on an unbounded Fock space is needed.

The result is a bound for the complete finite local all-NS Berezinian coefficient family at the center of an adapted frozen chart. Its even frame is Weil–Petersson orthonormal and its odd frame is the normalized localized beta frame. It includes arbitrary external oscillator levels in picture \((-1,-1)\), the exact matter seagull, and the prescribed off-shell momenta. It does not identify this local section with a preassigned global section, or establish its vertical transition and BV sewing identities.

## Sphere and state convention

Fix once a sufficiently small intrinsic hyperbolic boundary length \(L\), and use the elementary genus-zero region and the grafted puncture maps

\[
z=f_i(\xi_i),\qquad a_i=f_i'(0),\qquad 1\leq i\leq n.
\tag{1}
\]

The coordinate disks and their reserved collar margins are the same ones used in [the free-matter bound](string-background-valence.md) and [the ghost boundary map](string-ghost-boundary.md). No extra stub is introduced during the comparison.

Use the flat critical Type-II RNS CFT with the OPE, sphere pairing, and incoming NS picture \(-1\) fixed in [the normalization comparison](string-critical-normalization.md). In each chirality the reference ghost state is

\[
|\Omega_{\rm gh}\rangle
=c_1|0\rangle_{bc}\otimes|-1\rangle_{\beta\gamma}.
\tag{2}
\]

Equivalently its local insertion is \(c\,e^{-\varphi}\). Relative \(bc\) creation modes are \(b_{-k}\), \(k\geq1\), and \(c_{-k}\), \(k\geq0\); the \(c_0\) occupancy is finite and has grade zero. The NS superghost creation modes have positive half-integer grades. These are exactly the mode sets used by the boundary-kernel estimate. Tensor them with the complete free boson and NS fermion modules. Fix the positive auxiliary coefficient norm in which their normalized oscillator monomials are orthonormal, and let \(N_{\rm osc}\) be the resulting nonnegative total oscillator grade.

This is an auxiliary Hilbert norm for estimates, including the ghosts. It is not a physical positive inner product on BRST cohomology. GSO and level-matching restrictions, when imposed as the usual diagonal projections of these modules, do not increase it.

At each fixed momentum-conserving fiber, remove the common target-space momentum delta function and its zero-mode volume factor. Real external momenta are allowed off shell. The complex extension has two distinguished imaginary parts \(+\eta,-\eta\), with every other momentum real, as in [the complex-current bound](string-complex-source.md).

## Adapted even and odd frame

Fix a body point \(X\). Put \(k=n-3\), \(r=n-2\), and choose orthonormal hyperbolic zero-mode bases

\[
Q_c:\mathbb C^k\longrightarrow\operatorname{coker}D_c,
\qquad
Q_\gamma:\mathbb C^r\longrightarrow\operatorname{coker}D_\gamma,
\tag{3}
\]

where \(D_c=\bar\partial_{T(-D)}\), \(D_\gamma=\bar\partial_{K^{-1/2}(-D)}\), and \(D=\sum_i p_i\). Here the bundle notation refers to the compactified holomorphic puncture orders; the Hilbert realization is the complete punctured hyperbolic domain already fixed in the ghost notes.

Choose compact-core-supported even representatives \(\mu_a\) normalized against the \(b\) zero modes. The localized cutoff-dual construction gives a synthesis map \(F_c\) with \(Q_c^\dagger F_c=I\), bounded collective worldsheet norms, and support away from every external disk. Its classes form a WP-orthonormal tangent frame at \(X\). Choose the odd representatives from the disjoint sampling construction, with synthesis \(F_\gamma\) and \(Q_\gamma^\dagger F_\gamma=I\). Use independent conjugate copies for the right sector.

Represent these tangent data by a local even metric slice whose deformation is supported off the external coordinate germs. Freeze the component odd representatives in the local Wess–Zumino trivialization, as in [the finite odd-slice theorem](string-finite-odd-slice.md). Thus the puncture coordinate germs have zero vertical variation at the chart center. The exact antighost factor there, to every odd order, is

\[
\prod_{a=1}^{k}b(\mu_a)
\prod_{\alpha=1}^{r}\delta\!\bigl(\beta(\widetilde\chi_\alpha)\bigr)
\quad\text{and its right-sector counterpart}.
\tag{4}
\]

The even metric is independent of the odd coordinates and the gravitino components are frozen in the even directions. Consequently there are no unretained \(\partial_mF_\gamma\) terms in (4). At the center, its even zero-mode factor is precisely \(dV_{\rm WP}\), and its odd zero-mode Jacobian is one.

This prescription defines an adapted local section, rather than asserting that the derivative of every chosen global hyperbolic coordinate section has zero vertical component. If another section varies the puncture germs, its additional \(b\)-insertions must be retained and estimated. Nor is a valence-uniform ordinary chart radius required or proved here: the statement below is at the center of each adapted chart.

## Normalized sphere ghost covariance

The sphere insertions in (2) impose the same compactified puncture domains as (3). The fermionic delta condition \(\delta(c(p_i))=c(p_i)\) makes the fluctuating \(c\) field vanish at each marked point, while its dual \(b\) field may have a simple pole there. Likewise \(e^{-\varphi}\) is the picture-\(-1\) delta insertion for \(\gamma(p_i)\); its fluctuations vanish at the puncture and the dual NS beta field has the allowed simple pole. These statements concern the full relative modules about (2), not removal of their boundary oscillator excitations.

Let \(E\) denote either of the two negative bundles in (3), \(D_E=\bar\partial_E\), and \(Q\) its orthonormal cokernel inclusion. Write an antighost field as

\[
\mathfrak b=Qb_0+\mathfrak b_\perp.
\]

For the normalized dual constraint \(\mathscr L=F^\dagger\), with \(\mathscr LQ=I\), its finite zero-mode factor depends on

\[
b_0+\mathscr L\mathfrak b_\perp.
\tag{5}
\]

For commuting beta, the delta constraints set \(b_0=-\mathscr L\mathfrak b_\perp\), with unit Jacobian. For fermionic \(b\), translating its Berezin zero coordinates by the same expression in the product of saturating linear factors gives the identical conditional covariance rule. The zero modes annihilate the kinetic pairing, so this shift changes no nonzero quadratic action. This derivation retains the dependence of the constraints on nonzero modes.

The normalized sphere Ward identities therefore give, on compactly supported smooth test sources,

\[
D_EK_{\rm sph}=I-FQ^\dagger,
\qquad K_{\rm sph}D_E=I.
\tag{6}
\]

The left projector is the one determined by these actual smooth representatives. A point-PCO covariance would in general have a different projector and would not satisfy (6).

The compactified negative bundles have no holomorphic sections:

\[
\deg T(-D)=2-n<0,
\qquad \deg K^{-1/2}(-D)=1-n<0.
\tag{7}
\]

Their punctured \(L^2\) kernels are likewise zero, by the previously proved negative-weight gap. Thus the solution of the first equation in (6) in the specified puncture domain is unique. If

\[
G_E=(D_E^\dagger D_E)^{-1}D_E^\dagger,
\]

then the already constructed localized inverse satisfies the same equation and domain. Hence

\[
\boxed{K_{\rm sph}=G_E(I-FQ^\dagger)=G_F.}
\tag{8}
\]

The identity extends to separated field kernels, their finite jets, and the annular source lifts by the distributional continuation already used in the boundary and insertion estimates. It is an equality of normalized covariances. It does not assert that the unnormalized scalar partition functions in the two conventions coincide.

## Native oscillator and finite-action identification

The boundary lift \(E_t\) and trace \(T_t\) are defined using \(\xi_i\) in (1). Applying (8) therefore gives the exact sphere oscillator matrix

\[
\boxed{W_t^{\rm sph}=-T_tG_FE_t.}
\tag{9}
\]

The local principal part subtracted in this formula is the same sphere OPE contraction used to define oscillator normal ordering. There is no subsequent passage from a canonical cusp coordinate to \(\xi_i\). In particular, bounded primary coordinate factors are not being promoted to a bound on an arbitrary unbounded-level coordinate-change operator.

The established boundary theorem gives a strict superghost contraction and an \(O(n)\) Hilbert–Schmidt square at one fixed positive external oscillator weight. The \(bc\) Gaussian requires only the latter bound. Their normalized external tensors are therefore the same tensors already estimated in the canonical calculation.

The finite Wess–Zumino action is a finite polynomial in the left and right odd parameters. Its coefficients are Wick functionals of the same matter tensor and the normalized kernels (8), including the specified mixed matter contact and seagull. Their local normal ordering is fixed by the same OPE and component-action convention. Equality (8) consequently identifies every finite-action coefficient, not merely its free or top-odd part. Expanding that action already contains the odd dependence of the ghost determinant; no second determinant of a deformed ghost operator is inserted.

Denote this common normalized coefficient family by \(\mathcal Z_{\mathcal S}(\theta,\bar\theta;p)\). The finite odd-slice theorem states

\[
\sum_{I,J}\left\|
e^{t\sum_iN_{{\rm osc},i}}
[\theta_I\bar\theta_J]\mathcal Z_{\mathcal S}
\right\|
\leq A_L^n
\exp\!\left[-a_L\alpha'\sum_i|\operatorname{Re}p_i|^2
+B_Ln\alpha'|\eta|^2\right].
\tag{10}
\]

The sum covers all \(2^{2r}\) possible odd subsets. For real momenta set \(\eta=0\). Equation (10) is imported in its proved scope; the covariance identification above is the additional step that makes it the normalized sphere coefficient family.

## Scalar conversion and pointwise theorem

To avoid confusing a differential operator with its determinant, write the canonical nonzero scalar factors as \(\mathcal D_c\) and \(\mathcal D_\gamma\). The sphere-to-canonical scalar ratio in the same even and odd tangent frame is exactly

\[
R_{\rm gh}
=\frac{\mathcal D_\gamma}{\mathcal D_c}\,
\mathfrak G_n(X,f),
\qquad
\mathfrak G_n=
\frac{\det G_b}{\det G_\beta}\prod_i|a_i|^{-1},
\tag{11}
\]

where the last formula uses the fixed polynomial bases of [the critical comparison](string-critical-normalization.md). It includes the sphere conformal-Killing determinants and their exact Vandermonde cancellation. The same tangent and odd frames must be used on both sides; otherwise their Jacobians must be included before applying (11).

The canonical body density is \((\mathcal D_c/\mathcal D_\gamma)dV_{\rm WP}\). By (8)–(10), the normalized finite-action coefficient family is common to the two scalar conventions. Their product consequently simplifies before any inequality is taken:

\[
\boxed{
\Xi_{\mathcal S}^{\rm sph}
=\mathfrak G_n(X,f)\,
\mathcal Z_{\mathcal S}(\theta,\bar\theta;p)
\,dV_{\rm WP}\,[d^r\theta\,d^r\bar\theta].}
\tag{12}
\]

Equation (12) uses the common fixed orientation and nonchiral pairing convention. A fixed per-puncture normalization change only changes the eventual constant to the power \(n\). There is no separately adjustable scalar at each valence. In particular, multiplying (12) by an additional spectral determinant ratio would double count a factor which has already canceled.

[The fixed-cap Gram theorem](string-gram-cap-bound.md) proves \(\mathfrak G_n\leq e^{C_Ln}\) on this all-NS geometric region. Combining it with (10) gives constants \(\widetilde A_L,a_L,B_L>0\) and \(t>0\), independent of valence and moduli, such that at the center of every adapted frozen chart,

\[
\boxed{
\sum_{I,J}
\left\|[\theta_I\bar\theta_J]
\Xi_{\mathcal S}^{\rm sph}\right\|_t
\leq\widetilde A_L^n
\exp\!\left[-a_L\alpha'\sum_i|\operatorname{Re}p_i|^2
+B_Ln\alpha'|\eta|^2\right]dV_{\rm WP}.
}
\tag{13}
\]

The norm on the left means the coefficient norm relative to the displayed odd coordinate volume and the WP-orthonormal body frame. This is the full finite local sphere-vertex theorem in the specified convention. It covers the off-shell oscillator modules in (2), not only a fixed number of low-level external states.

The reference ghost primary has weight \(-1+1/2=-1/2\) in each chirality. For a zero-momentum massless NS insertion, its matter factor \(\psi^\mu\) has weight \(1/2\), so \(ce^{-\varphi}\psi^\mu\) has total weight zero. No puncture primary factor is missing in that case. At nonzero off-shell momentum the full matter weight includes \(\alpha'p^2/4\); general descendants retain their complete oscillator transformation. Those factors are already present in the native matter and ghost tensors used in (10), rather than inferred from the massless cancellation.

## Scope of the assembled result

The theorem identifies one coherent all-NS local sphere convention, including its scalar, smooth beta constraints, intrinsic even saturation, native boundary extraction, and complete finite odd action. The canonical auxiliary metric has served to prove estimates; it has not supplied an extra physical normalization choice.

Equation (13) does not yet define a single globally bounded top form on ordinary moduli. Changing the adapted section can shift even moduli by nilpotent terms, change the full Berezinian, and introduce vertical antighost insertions. Those operations can involve even-modulus derivatives of lower odd coefficients. The local coefficient-family bound alone does not justify discarding them, identifying a partition average with the physical integral, or replacing a preassigned sewing section by these frozen charts.

Likewise this all-NS scalar conversion does not bound the separate Ramond cohomology/puncture determinant line. The mixed-spin nonzero spectral theorem does not remove that line. Global vertical descent, NS/R sewing, a covariant curved background and physical current-source map, and exact off-strip continuation remain additional tasks. The new result is the complete pointwise local all-NS sphere-vertex bound (13), with its scalar and covariance identifications now explicit.
