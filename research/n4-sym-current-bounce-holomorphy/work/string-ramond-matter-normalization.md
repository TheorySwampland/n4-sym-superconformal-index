# Ramond matter determinant and spin polarization

The untwisted spin determinant in the mixed cap identity can be replaced exactly by the unnormalized Ramond matter Gaussian. The replacement retains its genuine fermion zero modes and their Gram determinant. It does not divide by a physical spin block, which can vanish.

For one complex fermion pair, choose the same highest Ramond ground state at every Ramond puncture. A single twisted operator then represents all polarizations through finite Clifford zero-mode insertions. A Vandermonde identity fixes the common holomorphic scalar, and the smooth Deligne pairing fixes its cap norm. Across five complex pairs and both chiralities, the factor \(D_{1/2}^5\) in the mixed scalar identity cancels exactly against the normalization of these twisted Gaussians. Only fixed cap constants remain.

This note supplies the scalar and cohomology identification. The twisted operator domain, uniform geometry, source maps, and Gaussian estimates are addressed in [the Ramond matter domain calculation](string-ramond-matter-domain.md). The result does not establish recursive odd sewing or exact current continuation.

## One reference ground and its two bundles

Let the sphere have \(n_R=2t\) Ramond punctures \(p_i\), in addition to its NS punctures. Set

\[
P_R(z)=\prod_{i=1}^{2t}(z-p_i),
\qquad J_R=\mathcal O(D_R),
\qquad F_R^2=J_R,
\qquad S=K^{1/2}.
\tag{1}
\]

Use the same ordinary holomorphic root and smooth root metric as in [the mixed Deligne identity](string-ramond-deligne.md). The branch expressions below are physical differential frames for ordinary bundles, not a second choice of a half-integral divisor.

Bosonize one pair of real fermions as \(\psi^\pm=e^{\pm iH}\), with \(\langle H(z)H(w)\rangle=-\log(z-w)\). The Ramond grounds are \(S_\pm=e^{\pm iH/2}\), of weight \(1/8\). Choose \(S_+\) at all \(2t\) punctures as the reference. The operator domains are

\[
\boxed{
E_+=S F_R^{-1},\qquad E_-=S F_R,
\qquad E_+E_-=K.}
\tag{2}
\]

In the physical coordinate \(\xi_i\), \(\psi^+\) begins at \(\xi_i^{1/2}(d\xi_i)^{1/2}\), while \(\psi^-\) may begin at \(\xi_i^{-1/2}(d\xi_i)^{1/2}\). These are the OPE behaviors with \(S_+\), and implement its occupation convention. The local Clifford operator \(\psi^-_0\) flips it to \(S_-\); \(\psi^+_0\) annihilates the chosen ground.

Since \(\deg E_+=-1-t\) and \(\deg E_-=t-1\),

\[
H^0(E_+)=0,
\qquad h^0(E_-)=h^1(E_+)=t.
\tag{3}
\]

The reference Gaussian therefore has \(t\) unpaired \(\psi^-\) zero modes. Its source-free integral is zero when \(t>0\). No normalized covariance obtained by dividing by that integral is used.

The compact zero sections in the physical frame are

\[
s_k(z)=\frac{z^k(dz)^{1/2}}{\sqrt{P_R(z)}},
\qquad 0\leq k\leq t-1.
\tag{4}
\]

Let \(G_R\) be their positive Gram matrix in the fixed smooth cap metric, and let \(D_R^{\rm mat}\) be the nonzero Dolbeault determinant on \(E_-\). By Serre duality it is the corresponding nonzero determinant on \(E_+\). Write \(D_S\) for the acyclic untwisted determinant on \(S\). The notation \(D_R^{\rm mat}\) does not denote a Ramond puncture divisor or a ghost determinant.

## Exact zero-mode evaluation

Write \(z=f_i(\xi_i)=p_i+a_i\xi_i+O(\xi_i^2)\). The half-pole coefficient of (4) is

\[
s_k=\frac{p_i^k}{\sqrt{P_R'(p_i)}}
\xi_i^{-1/2}(d\xi_i)^{1/2}
+O(\xi_i^{1/2})(d\xi_i)^{1/2}.
\tag{5}
\]

The factors \(a_i^{1/2}\) cancel between numerator and denominator. Thus the matrix for external Clifford flips is

\[
R_{ik}=\frac{p_i^k}{\sqrt{P_R'(p_i)}}.
\tag{6}
\]

For a subset \(I\) of exactly \(t\) flipped grounds, define

\[
\Delta_R=\prod_{i<j}(p_i-p_j),\qquad
C_{I,I^c}=\prod_{i\in I,\,j\notin I}(p_i-p_j),
\]

with one consistent ordering and square-root phase. The Vandermonde determinant and
\(\prod_{i\in I}P_R'(p_i)=\text{phase}\,\Delta_I^2C_{I,I^c}\)
give

\[
\boxed{\det R_I=\text{phase}\,C_{I,I^c}^{-1/2}.}
\tag{7}
\]

There is no factorial: the columns in (4) are monomials and (6) is an ordinary evaluation determinant.

In orthonormal zero coordinates, the same insertion has coefficient

\[
\frac{\det R_I}{\sqrt{\det G_R}}.
\tag{8}
\]

The Gram factor in (8) must be retained together with the nonzero determinant. It is not independently replaced by a coarse inverse bound.

## Physical spin block and common section

After flipping the grounds in \(I\), their charges are \(q_i=-1/2\) for \(i\in I\), and \(q_i=+1/2\) otherwise. For a neutral ground block, free-boson Wick contraction gives

\[
M_I=
\prod_i a_i^{1/8}
\prod_{i<j}(p_i-p_j)^{q_iq_j}.
\tag{9}
\]

Using (7), this is

\[
\boxed{
M_I=\text{phase}\,\mathcal N_R\det R_I,
\qquad
\mathcal N_R=\Delta_R^{1/4}\prod_i a_i^{1/8}.}
\tag{10}
\]

The scalar \(\mathcal N_R\) is common to every polarization. Formula (10) is an algebraic identity of sections; it is not defined as a ratio by a chosen spin block. Ground choices with a different number of flips give zero in the absence of other insertions, exactly as the unsaturated or oversaturated zero-mode integral requires. Bulk fermions and excited external states can supply the remaining charge and zero-mode insertions, so such choices are not discarded from the full functional.

The OPE phases, Clifford cocycles, and ordering signs are fixed consistently. They have unit modulus in the positive auxiliary norm and do not alter the determinant normalization below.

## Deligne isometry with the cohomology section

Use the inverse-determinant Quillen convention already fixed in [the all-NS cap identity](string-cap-deligne.md):

\[
\lambda(E)=\det H^0(E)\otimes\det H^1(E)^{-1},
\qquad
\|\cdot\|_Q^2=
\frac{\|\cdot\|_{L^2}^2}{\det{}'\Delta_E}.
\tag{11}
\]

The square-level smooth Deligne isometry gives

\[
\left(\frac{\lambda(SF_R)}{\lambda(S)}\right)^2
\simeq\langle F_R,F_R\rangle.
\tag{12}
\]

Indeed the mixed \(S,F_R\) pairings cancel because \(S^2=K\). Since \(F_R^2=J_R\), taking positive norms identifies the determinant quotient with the eighth root of the ordinary self-pairing section of \(J_R\).

The section matters. Let \(s_R\) be the canonical divisor section, and \(e_R=s_R/P_R\), whose divisor is \(2t\infty\). In the polynomial frame (4), the quotient section

\[
\frac{s_0\wedge\cdots\wedge s_{t-1}}{1_S}
\tag{13}
\]

maps under (12) to the corresponding root of the primitive symbol \(\langle e_R,s_R\rangle\). This is the same monic coefficient-jet normalization used in the mixed ghost calculation: adjoining infinity one degree at a time adds the top monomial with coefficient one; its Serre-dual Laurent class has residue pairing one. Replacing the monomial divisor by the monic polynomial \(P_R\) changes no leading coefficient at infinity. Thus no factorial or unbounded normalization is introduced. Fixed choices of residue scale can contribute only a fixed constant per puncture.

The exact self-pairing norm, [equation (18) of the mixed Deligne note](string-ramond-deligne.md#cross-and-self-pairing-norm), is

\[
\|\langle e_R,s_R\rangle\|^2
=C_{\rm div}^{2t}
|\Delta_R|^{-4}\prod_i|a_i|^{-2},
\tag{14}
\]

The factor \(C_{\rm div}>0\) depends only on the fixed one-cap metric. Its norm formula includes both evaluation at the punctures and the integrable local curvature term; omitting the evaluation factor would lose \(\Delta_R\).

Taking the eighth root of this squared norm and evaluating (11) on (13) yields

\[
\boxed{
\frac{D_S\det G_R}{D_R^{\rm mat}}
=C_R^{n_R}|\Delta_R|^{-1/2}
\prod_i|a_i|^{-1/4}
=\frac{C_R^{n_R}}{|\mathcal N_R|^2}.}
\tag{15}
\]

All powers and the spectral orientation are fixed. The left side is the Quillen norm squared of the cohomology quotient, not the reciprocal determinant with its zero Gram omitted. When \(t=0\), the empty Gram determinant is one and \(D_R^{\rm mat}=D_S\), recovering the untwisted identity.

## Replacement by the unnormalized Gaussian

For one chiral complex fermion, the absolute square of the nonzero Gaussian determinant is \(D_R^{\rm mat}\). With the zero modes integrated in an orthonormal basis, a saturated ground coefficient has

\[
|Z_{{\rm cap},I}|^2
=D_R^{\rm mat}\,
\frac{|\det R_I|^2}{\det G_R}.
\tag{16}
\]

Combining (10), (15), and (16) gives the exact paired relation

\[
\boxed{D_S|M_I|^2
=C_R^{n_R}|Z_{{\rm cap},I}|^2.}
\tag{17}
\]

No estimate of \((\det G_R)^{-1}\), \(M_I^{-1}\), or a normalized low-spin covariance has been made. Their apparent problematic factors have been combined algebraically before taking a norm.

The equality extends to the full source polynomial. The two constructions obey the same free-fermion Ward equation in the bundles (2), the same local ground occupation and puncture OPE, and the same unnormalized wedge of the zero modes (4). Wick contraction of the nonzero modes and exterior multiplication of the zero sources consequently determine every coefficient, with the common section (10). This retains arbitrary NS fermion descendants, Ramond nonzero oscillators, finite zero-mode flips, and smooth core sources. It is not a claim that the normalized two-point function of the vanishing reference vacuum exists.

If the low Grassmann dimension is odd, its integral is still

\[
\int d\psi_<\,
e^{\psi_<^TA_{\rm eff}\psi_</2+\psi_<^Tj_{\rm eff}}.
\tag{18}
\]

The auxiliary exterior-algebra top-coefficient bound used in [the external Gaussian theorem](string-external-gaussian-bound.md#bounding-the-unnormalized-low-integral) works for every dimension. It must not be replaced by a source-free Pfaffian of an artificially even space. The \(O(n_R)\) external Clifford slots are finite fermionic modes; their grade-zero smoothing eigenvalue is one, which causes no bosonic Bargmann divergence.

## Ten real fermions and the mixed scalar

Five complex pairs in each chirality generate the ten-real-fermion Type-II matter system. Their reference domain is (2) in each pair. Every external spin polarization is obtained by finitely many local Clifford flips; the GSO restrictions select an orthogonal subspace of these finite ground modules and do not increase the positive norm. No sum over separately inverted polarization-dependent Gaussian operators is required.

For one chiral pair, (17) says that \(D_S^{1/2}\) times the physical spin amplitude is the unnormalized twisted cap amplitude up to a fixed cap constant per puncture and phase. Across the five pairs and both chiralities, the multiplier is exactly \(D_S^5\). This is the untwisted spin determinant power in the established mixed scalar identity

\[
C_0C_{\rm NS}^{n_{\rm NS}}C_R^{n_R}
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A}{\widehat D_0}\right)^5D_S^5.
\tag{19}
\]

Therefore replace the product of \(D_S^5\) and the physical normalized matter spin functional by the complete unnormalized twisted Gaussian, with changed fixed cap constants. The remaining scalar factor is the already controlled ghost quotient and bosonic determinant. The Ramond zero-mode Gram belongs to the twisted integral and is not attached a second time.

This closes the missing scalar-normalization step for that twisted realization. Combining it with [the actual twisted operator/source estimates](string-ramond-matter-domain.md), [the diffuse ghost state](string-diffuse-ghost-boundary.md), and [the local finite-prescription comparison](string-finite-prescription.md) extends the frozen local \(A_L^n\) coefficient bound to the stated native NSNS/RR modules. Every Ramond matter polarization and positive oscillator level is included. The finite Clifford slots do not alter the separately restricted superghost zero-mode convention.

The [momentum-damping argument](string-diffuse-momentum-damping.md) also transfers with changed fixed constants. Its charge energy and bosonic Bargmann matrix are unchanged, while its fermion hypotheses are exactly the uniform high inverse, \(O(n)\) low dimension, and source budget proved for (2). The additional Ramond zero slots add only \(O(n)\) to that budget. The scalar replacement (17) is independent of target momentum. Consequently the mixed frozen vertex retains

\[
\sum_A\|[\eta_A]\mathcal V_{\rm mix}(p)\|_t
\leq A_L^n
\exp\left[-a_L\alpha'\sum_i|\operatorname{Re}p_i|^2
+b_Ln\alpha'|\zeta|^2\right]
\tag{20}
\]

for neutral real background momenta and the specified two opposite imaginary probe momenta \(\pm\zeta\), with one fixed odd scaling. The same energy-resolved qualification applies for more general imaginary momenta. No unrestricted Ramond zero-to-zero ghost module or frequency-dependent normalization is introduced.

Moving-frame source insertions and the recursive sewing construction must still be combined with this frozen local estimate. The imaginary-momentum cost in (20) retains the known finite-frequency limitation. Neither this determinant identity nor the resulting local norm proves a global BV family or the finite-coupling thermal continuation proposition.
