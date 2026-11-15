# Konishi background insertion

**Correction:** the first-level metric projection also contains the [same-chirality connection mode](same-chirality-connection.md), in which a bosonic oscillator compensates a nonzero fermion-current mode. The displayed current-current and tidal terms remain valid components, but their claimed completeness is superseded. The new term has zero NSNS physical projection at rest and a nonzero descendant output; its RR physical contribution is nonzero.

The intrinsic NSNS background insertion can be evaluated on the first massive reflected scalar components without fitting a strong-coupling dimension. In an explicit transverse, traceless representative of the mixed metric, its compression onto the normalized $44\otimes44$ and $84\otimes84$ scalar kets is $-4k$ times the identity, where $k=f^2/16$. This includes the bosonic, connection, and four-fermion terms of the NSNS vertex. It is a fixed-rest-frame intrinsic compression; the center-of-mass differential operator and its momentum-dependent physical-state dictionary remain part of the full problem.

## Transverse representative

Use the anisotropy tensor $J_{MN}=\operatorname{diag}(0,1_4,-1_4,0)$ and $Q=X^M J_{MN}X^N$ of [cross-flux-backreaction.md](cross-flux-backreaction.md). A metric representative equivalent to $h_{MN}=kQ\eta_{MN}/2$ is

\[
\boxed{h^{\mathrm{TT}}_{MN}
=\frac{k}{70}\left[Q\eta_{MN}+29X^2J_{MN}
-5\bigl(X_M(JX)_N+X_N(JX)_M\bigr)\right].}
\tag{1}
\]

The gauge vector from the conformal representative is

\[
\xi_N=\frac{k}{140}\left[-34X_NQ+29X^2(JX)_N\right].
\]

Its trace and divergence vanish, while $\Box h^{\mathrm{TT}}_{MN}=8kJ_{MN}=-2R^\times_{MN}$. Its constant Hessian is

\[
\begin{aligned}
H_{PQMN}:=\partial_P\partial_Qh^{\mathrm{TT}}_{MN}
=\frac{k}{70}\bigl[&2J_{PQ}\eta_{MN}+58\eta_{PQ}J_{MN}\\
&-5(\eta_{MP}J_{NQ}+\eta_{MQ}J_{NP}
+\eta_{NP}J_{MQ}+\eta_{NQ}J_{MP})\bigr].
\end{aligned}
\tag{2}
\]

In particular, $H_{PQ00}=-kJ_{PQ}/35$ and $\sum_{P=1}^9H_{PP00}=0$.

The associated $(-1,-1)$ background string field has coefficient $h^{\mathrm{TT}}_{MN}/\pi$ multiplying $c\widetilde c e^{-\phi-\widetilde\phi}\psi^M\widetilde\psi^N$, in the CCY normalization. Transversality makes its positive super-Virasoro constraints vanish. Its nonzero $L_0$ is the quadratic background source, rather than a missing physical polarization.

## Picture-zero insertion

Raising the background picture in the three-point function with two physical NSNS $(-1,-1)$ states gives the matter insertion

\[
\begin{aligned}
V_h^{0,0}=\frac1{2\pi\alpha'}\bigl[&h_{MN}\partial X^M\bar\partial X^N\\
&-\frac{\alpha'}2\partial_Ph_{MN}
(\psi^P\psi^M\bar\partial X^N
+\partial X^M\widetilde\psi^P\widetilde\psi^N)\\
&+\frac{\alpha'^2}4H_{PQMN}
\psi^P\psi^M\widetilde\psi^Q\widetilde\psi^N\bigr].
\end{aligned}
\tag{3}
\]

The sign and normalization agree with the explicit plane-wave background vertex in [Cho–Collier–Yin, equations (3.4)–(3.7)](https://arxiv.org/html/1811.00032v4#S3.SS1). The PCO ghost terms lack the required third $c$ or $\widetilde c$ in this three-unintegrated-vertex sphere matrix element and do not contribute. The TT conditions also remove the extra nonprimary matter terms. This argument concerns this NSNS three-point insertion, not a general claim that RR picture changes can be omitted.

The sphere bracket has the factor $2\pi$. Converting its coefficient to the mass-shell operator multiplies it by $4/\alpha'$, because $L_0=\alpha'(p^2+m^2)/4$. Thus the matter expression inside the square brackets of (3) contributes with the overall factor $4/\alpha'^2$.

## Intrinsic oscillator calculation

Keep the target-space center-of-mass coordinate $x$ distinct from the oscillators and use radial quantization at the background puncture one. At fixed rest momentum $p=(m,\mathbf0)$, the mode-one bosonic pieces are

\[
Y^i=i\sqrt{\frac{\alpha'}2}
(a_i-a_i^\dagger+b_i-b_i^\dagger),\quad
\partial X^i=-i\sqrt{\frac{\alpha'}2}(a_i+a_i^\dagger),\quad
\bar\partial X^i=-i\sqrt{\frac{\alpha'}2}(b_i+b_i^\dagger),
\]

and $\partial X^0=\bar\partial X^0=-i\alpha'm/2$. All products in (3) are normal ordered. Removing $x$ here defines the intrinsic part of this radial representation; it is not permission to discard the center-of-mass operator in the physical background.

Write $J_B^{pm}=a_p^\dagger a_m-a_m^\dagger a_p$ for the bosonic rotation generator and $J_F^{pm}$ for the corresponding fermionic current zero mode. On a vector fermion state, $J_F^{pm}|a\rangle=\delta_{ma}|p\rangle-\delta_{pa}|m\rangle$. Projecting onto the first massive NSNS level gives four contributions from (3):

| Term | Intrinsic expression before the common mass-shell factor |
| --- | --- |
| $h\partial X\bar\partial X$, spatial derivatives | $\frac{\alpha'^2}{4}H_{PQMN}J_{B,L}^{PM}J_{B,R}^{QN}$ |
| First connection term | $\frac{\alpha'^2}{4}H_{PQMN}J_{F,L}^{PM}J_{B,R}^{QN}$ |
| Second connection term | $\frac{\alpha'^2}{4}H_{PQMN}J_{B,L}^{PM}J_{F,R}^{QN}$ |
| Four-fermion term | $\frac{\alpha'^2}{4}H_{PQMN}J_{F,L}^{PM}J_{F,R}^{QN}$ |

For example, $P:Y^P\partial X^M:P=-(\alpha'/2)J_B^{PM}$. In the quartic term, the two $Y$ fields must pair with one oscillator on each chiral side; their two assignments cancel the $1/2$ in $h=H_{PQMN}Y^PY^Q/2$. This gives the first row, including its sign. The two connection terms supply the cross terms of the total rotation generator.

Consequently the intrinsic current contribution is

\[
\boxed{\mathsf U_{\mathrm{current}}
=H_{PQMN}J_L^{PM}J_R^{QN},\qquad J=J_B+J_F.}
\tag{4}
\]

There is also the time-momentum tidal term

\[
\mathsf U_{\mathrm{tidal}}
=-\frac{m^2}{2}H_{PQ00}P:Y^PY^Q:P.
\tag{5}
\]

Its diagonal on the $44$ scalar is zero by isotropy and $\sum_P H_{PP00}=0$. It vanishes on the $84$ scalar because that NSNS vertex has no bosonic oscillator. It need not vanish as an operator outside the chosen scalar compression: on the $44$ oscillator sector, it is $(2k/35)(D_{B,L}+D_{B,R})$, with $D_B=\sum_iJ_{ii}a_i^\dagger a_i$, followed by physical-state projection.

## Scalar matrix

For a real $SO(9)$ representation $\mathcal R$ of dimension $d_{\mathcal R}$, define its generator index by

\[
\operatorname{Tr}_{\mathcal R}(J^{pm}J^{qn})
=-I_{\mathcal R}(\delta_{pq}\delta_{mn}-\delta_{pn}\delta_{mq}).
\]

On its normalized reflected entangled scalar,

\[
\langle J_L^{pm}J_R^{qn}\rangle
=\frac{I_{\mathcal R}}{d_{\mathcal R}}r_pr_m
(\delta_{pq}\delta_{mn}-\delta_{pn}\delta_{mq}),
\tag{6}
\]

where $r_i=-1$ on directions one through four and $r_i=1$ on directions five through nine. For the two massive NSNS chiral representations,

\[
(d_{44},I_{44})=(44,22),\qquad
(d_{84},I_{84})=(84,42).
\tag{7}
\]

The first identity follows by taking the generator trace on symmetric two-tensors and removing the invariant trace state; the second follows directly on the exterior three-form basis. Both ratios in (6) are $1/2$.

Contracting (6) with (2) gives

\[
\frac{k}{2}\left[
\Big(\sum_{i=1}^9r_i\Big)\Big(\sum_{i=1}^9r_iJ_{ii}\Big)
-\sum_{i=1}^9J_{ii}\right]
=\frac{k}{2}(1\cdot-8-0)=-4k.
\]

The rotation generators preserve the two chiral irreducible representations. The tidal term cannot turn the two-derivative $44\otimes44$ state into the six-fermion $84\otimes84$ state. Thus, for $P_{\mathrm{NS,scalar}}$ onto the two specified normalized scalar kets,

\[
\boxed{P_{\mathrm{NS,scalar}}\mathsf U_{h,\mathrm{intrinsic}}
P_{\mathrm{NS,scalar}}=-4k\begin{pmatrix}1&0\\0&1\end{pmatrix}.}
\tag{8}
\]

The same compression holds in the $B,D$ basis used in [konishi-flux-mixing.md](konishi-flux-mixing.md). It is a matrix compression, not a proof that either scalar line is invariant under the complete background insertion.

For example, the current term (4) acting on the reflected scalar is represented on one chiral factor by

\[
\mathsf O_{\mathcal R}
=-k\sum_{p<m}(J_{pp}+J_{mm})r_pr_m(J^{pm})^2.
\tag{9}
\]

On the $84$, its expectation is $-4k$ but its squared image norm is $230k^2/7$. This exhibits an off-scalar image of the current contribution. The tidal term (5) has an additional off-scalar image on the $44$, so current-only image norms must not be quoted as the full background image norm.

## Center-of-mass term and stub

Before any intrinsic compression, (3) also contains $h_{MN}(x)$, $\partial_Ph_{MN}(x)$, and the associated center-of-mass derivatives. Its principal kinetic contribution is $-h^{MN}(x)p_Mp_N$, equivalently $h^{MN}(x)\partial_M\partial_N$ in the mass-shell convention used above. The connection terms transport the physical polarizations. Momentum-dependent canonical state frames can redistribute these derivatives and constant terms; (8) does not determine that full differential operator.

For the quadratic TT source,

\[
r^{2L_0}h_{MN}
=h_{MN}-\frac{\alpha'}2\log r\,\Box h_{MN}
=h_{MN}-4\alpha'k\log r\,J_{MN}.
\tag{10}
\]

This constant shift has zero intrinsic scalar matrix element at rest, because $J_{00}=0$. The center-of-mass and finite string-field conventions still have to be matched when combining this background term with the modified RR amplitude.

## RR entry in the canonical rest frame

The RR transfer uses an operator statement and the chosen canonical dual, rather than only equality of representation indices. The metric action (3) is defined before choosing NS or R boundary conditions. Its zero-mode current part gives (4), including boost components. That part does not exhaust the level-preserving connection: a same-chirality bosonic mode can compensate a nonzero current mode while the opposite derivative is a momentum zero mode. The explicit additional operator and its Ramond image are derived in [same-chirality-connection.md](same-chirality-connection.md) and [rr-connection-mode.md](rr-connection-mode.md). The earlier argument excluding those modes is superseded. Here $J_F$ includes the Ramond zero-mode spin action and the nonzero-mode fermion contribution. Its antisymmetry removes possible scalar anticommutator terms from the zero modes. The earlier version of this section omitted the boost-current contribution; [rr-intrinsic-boost.md](rr-intrinsic-boost.md) derives the correction.

Use the explicit dual-picture branch and rest-energy Gram computed in [projected-state-shift.md](projected-state-shift.md). The spatial Lorentz currents commute with the flat BRST operator and the picture map at rest. The dual-picture preimage can thus be chosen $SO(9)$-equivariantly, and the canonical Gram does not change the representation matrices of the zero-mode current operator. This refers to a chosen analytic preimage on the picture-map image. It is not a literal inverse of the worldsheet Ramond supercurrent on its physical kernel.

The physical gamma-traceless vector-spinor representation has $(d_{128},I_{128})=(128,64)$. Its index follows from $16\cdot2+9\cdot4-4=64$ after removing the gamma-trace spinor. Equation (6) consequently gives the spatial-current scalar matrix element $-4k$. The full current operator also has the nonzero inverse-picture boost contraction $\langle\widetilde R,J_L^{0i}J_R^{0j}R\rangle=77r_i\delta_{ij}/324$, giving an additional $154k/81$. The tidal diagonal is zero in this pairing: the dual selects the fermionic-oscillator $B\otimes B$ sector, and the normal-ordered bosonic quadratic cannot preserve and return to that sector. Thus this current/tidal subtotal is $-170k/81$. The new same-chirality connection has zero scalar diagonal in this mixed representative, so the displayed mixed scalar entry is unchanged, although its full source is not exhausted by the current/tidal terms.

In precisely this fixed rest frame the result extends to

\[
\boxed{P_{44,84,R}\mathsf U_{h,\mathrm{intrinsic}}P_{44,84,R}
=k\operatorname{diag}\left(-4,-4,-\frac{170}{81}\right).}
\tag{11}
\]

The NSNS background preserves the worldsheet sector, so it has no NSNS/RR off-diagonal entry. This establishes the intrinsic RR entry in the stated dual-picture frame. It does not commute away derivatives of that frame with respect to energy or spatial momentum. Those derivatives, the center-of-mass terms, and their finite field redefinitions remain in the full covariant background operator discussed in [the quadratic combination](konishi-quadratic-combination.md).

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/konishi-background-insertion.py` for the TT Hessian, spatial-current contractions, NSNS scalar matrix (8), vanishing tidal trace, and spatial-current image datum. Its RR representation-index check covers only the spatial part of the corrected (11). The full Lorentz correction and its non-rest contraction are reproduced by `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-scalar-slice.py`. The canonical dual-picture derivation is supplied by the linked notes.
