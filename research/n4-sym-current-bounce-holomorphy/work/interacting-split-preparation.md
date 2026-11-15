# Interacting entropy from split preparation energy

A fixed split isometry cannot turn the entire finite-volume Gibbs density into a state localized in a fixed ball at bounded energy as the volume grows. This obstruction holds at every fixed interacting rank. In \(\mathcal N=4\) SYM, the protected stress multiplet alone supplies the spectral input needed to prove it; no estimate of the unprotected high-energy density is required.

A different construction first discards the exterior state and then prepares the retained local state with vacuum outside a fixed larger ball. It gives a precise sufficient condition for the interacting entropy input of [current source entropy](current-source-entropy.md): an energy-weighted split spectral trace must be \(O(N^2-1)\), uniformly in the thermodynamic limit. The condition involves matrix elements of a local preparation map, beyond the ordinary finite-volume partition function. This note proves the reduction and the obstruction, while leaving that interacting estimate open.

## Physical algebra and collar

Work at fixed finite coupling \(\lambda\) and rank \(N\), in the physical vacuum representation of the gauge-invariant observable net. Write \(\mathcal H\) for its Hilbert space, \(\Omega\) for its vacuum, and \(H\geq0\) for the Minkowski time-translation generator, with \(H\Omega=0\). Let

\[
M_a=\mathfrak A(O_a)\subset M_b=\mathfrak A(O_b),
\qquad0<a<b,
\tag{1}
\]

where \(O_a,O_b\) are concentric double cones. The physical collar width \(b-a\) stays strictly positive and fixed as rank and volume vary.

Assume a standard split inclusion, represented by a unitary

\[
W:\mathcal H\longrightarrow\mathcal H\otimes\mathcal H,
\qquad Wxy'W^*=x\otimes y',
\quad x\in M_a,\quad y'\in M_b'.
\tag{2}
\]

The tensor factors in (2) are two vacuum Hilbert-space copies. They are not a factorization of the gauge-theory Hilbert space into spatial or color degrees of freedom. The associated type-I factor

\[
F_W=W^*\big(B(\mathcal H)\otimes\mathbf1\big)W
\tag{3}
\]

satisfies \(M_a\subset F_W\subset M_b\). The split property is a structural input here. Ordinary nuclearity statements may establish split inclusions under their hypotheses, but neither their qualitative conclusion nor the finiteness of a conformal partition trace supplies the energy estimate below.

## Localized-vector entropy bound

The model-independent input is [Longo, Theorem 3.2](https://arxiv.org/html/2409.14408). For a positive-energy translation-covariant wedge-dual net, a unit vector \(\xi\) whose state agrees with vacuum outside a region of width \(2b\) obeys

\[
S_{M_b}(\xi\Vert\Omega)
\leq2\pi b\,\|H^{1/2}\xi\|^2.
\tag{4}
\]

The construction below has the stronger localization property of agreement on the full commutant \(M_b'\). Thus it also fits the commutant-localized formulation of the bound. Energy is understood as a positive quadratic form; if it is infinite, (4) provides no finite estimate.

Define the isometry

\[
L_W\psi=W^*(\psi\otimes\Omega).
\tag{5}
\]

For every unit vector \(\psi\),

\[
\langle L_W\psi,y'L_W\psi\rangle
=\langle\Omega,y'\Omega\rangle,
\qquad y'\in M_b',
\tag{6}
\]

and

\[
\langle L_W\psi,xL_W\psi\rangle
=\langle\psi,x\psi\rangle,
\qquad x\in M_a.
\tag{7}
\]

Each vector in (5) is individually localized. Equivalently, the standard commutant criterion expresses it as \(v_\psi\Omega\) for an isometry \(v_\psi\in M_b\). No charged-sector extension or index contribution is introduced.

For later use, set

\[
q_W[\psi]=\|H^{1/2}L_W\psi\|^2.
\tag{8}
\]

This positive form may have an inadequate domain or infinite expectation in a state of interest. A useful energy-regular split choice must make it densely defined and closed, and must satisfy the state-weighted estimate below. The ordinary split property does not include these requirements.

## Exact obstruction to transporting the entire Gibbs state

Consider first the tempting preparation

\[
\rho\longmapsto L_W\rho L_W^*.
\tag{9}
\]

It preserves the restriction of \(\rho\) to \(M_a\), and every pure term in a spectral decomposition of \(\rho\) satisfies (6). Convexity and (4) therefore imply

\[
S_{M_a}(\rho\Vert\omega_0)
\leq S_{M_b}(L_W\rho L_W^*\Vert\omega_0)
\leq2\pi b\,\operatorname{Tr}(\rho q_W),
\tag{10}
\]

whenever the final trace is finite.

Nevertheless, a fixed \(W\) makes the right side diverge for the full large-volume Gibbs density. To prove this, the vacuum restriction to \(F_W\) is represented by the trace-class density

\[
\sigma_W=\operatorname{Tr}_2
|W\Omega\rangle\langle W\Omega|.
\tag{11}
\]

The restriction of (9) to the same type-I factor is exactly \(\rho\). Consequently

\[
S_{M_b}(L_W\rho L_W^*\Vert\omega_0)
\geq S(\rho\Vert\sigma_W).
\tag{12}
\]

Let \(D\geq0\) be the vacuum-subtracted compact-cylinder Hamiltonian. A large-sphere Gibbs approximant, identified with the fixed physical region, has the form

\[
\rho_R
=U_R\frac{e^{-s_RD}}{Z(s_R)}U_R^*,
\qquad s_R\longrightarrow0,
\quad Z(s)=\operatorname{Tr}e^{-sD}.
\tag{13}
\]

Here \(s_R\) is proportional to \(\beta/R\), with the proportionality fixed by the conformal-coordinate convention. The unitary \(U_R\) includes the dilation needed to keep the physical ball fixed. Assume the Gibbs trace exists at the values used. For any finite-rank projection \(P\),

\[
\operatorname{Tr}(P\rho_R)
\leq\frac{\operatorname{rank}P}{Z(s_R)}.
\tag{14}
\]

Thus \(Z(s_R)\to\infty\) implies escape from every finite-dimensional subspace, independently of \(U_R\).

Choose \(P\) so that \(\operatorname{Tr}(P\sigma_W)>1-\varepsilon\). Measuring \(P,1-P\), and using monotonicity of relative entropy, gives

\[
\liminf_{R\to\infty}S(\rho_R\Vert\sigma_W)
\geq-\log\varepsilon.
\]

Since \(\varepsilon>0\) is arbitrary, equations (10)–(12) imply

\[
\boxed{
S(\rho_R\Vert\sigma_W)\longrightarrow\infty,
\qquad
\operatorname{Tr}(\rho_R q_W)\longrightarrow\infty.}
\tag{15}
\]

If any preparation energy is already infinite, the same conclusion holds in the extended-value sense. This is an obstruction to the fixed construction (9), not to finite relative entropy on the smaller target ball.

The needed divergence of \(Z\) is exact interacting \(\mathcal N=4\) information. At every \(N\geq2\), the stress multiplet contains a protected dimension-two scalar. A chain of non-null conformal descendants has energies \(2+n\), \(n\geq0\), so already

\[
Z_{N,\lambda}(s)
\geq\sum_{n\geq0}e^{-s(2+n)}
=\frac{e^{-2s}}{1-e^{-s}}
\longrightarrow\infty.
\tag{16}
\]

Equation (16) does not use planar integrability, an assumed string spectrum, or a uniform strong-coupling estimate. The failure occurs at each fixed rank. A bound \(\log Z\leq C_\lambda(s)d_A\), even if independently proved, cannot repair the full-state preparation (9).

## Discarding the exterior before preparation

For a normal global density \(\rho\), first form its left split marginal

\[
\rho_{\mathrm L}=\operatorname{Tr}_2(W\rho W^*).
\tag{17}
\]

Then define the normal state-preparation channel

\[
\Phi_W(\rho)
=L_W\rho_{\mathrm L}L_W^*
=W^*\big(\rho_{\mathrm L}\otimes
|\Omega\rangle\langle\Omega|\big)W.
\tag{18}
\]

This state has the same restriction as \(\rho\) to \(M_a\), and agrees with vacuum on \(M_b'\). More is true, and is necessary for applying (4): if

\[
\rho_{\mathrm L}=\sum_j p_j|\psi_j\rangle\langle\psi_j|,
\]

then (18) decomposes as

\[
\Phi_W(\rho)
=\sum_jp_j|\xi_j\rangle\langle\xi_j|,
\qquad \xi_j=W^*(\psi_j\otimes\Omega),
\tag{19}
\]

and every \(\xi_j\) satisfies (6). If the total preparation energy is finite, every positive-weight component has finite energy. Thus (4) applies component by component, and convexity gives

\[
\boxed{
S_{M_a}(\rho\Vert\omega_0)
\leq2\pi b\,\operatorname{Tr}(\rho_{\mathrm L}q_W).}
\tag{20}
\]

There is no extra mixed-state entropy assumption in this step. The explicit localized-vector decomposition (19) supplies what a generic mixed state with the right exterior marginal would not supply by itself.

The right tensor factor in (18) is a full vacuum Hilbert copy. It is not obtained by taking an arbitrary spatial tensorization and replacing a mixed exterior reduced density by a pure vector. The vacuum vector in that copy reproduces the required state only on \(M_b'\), which is exactly the localization condition used in (6).

If \(q_W\) is densely defined, its positive self-adjoint operator defines the affiliated preparation-energy observable

\[
Q_W=W^*(q_W\otimes\mathbf1)W,
\qquad Q_W\text{ affiliated with }F_W\subset M_b.
\tag{21}
\]

Then \(\operatorname{Tr}(\rho_{\mathrm L}q_W)=\rho(Q_W)\). The same construction works directly for a locally normal thermal state: its restriction to \(F_W\) is a density matrix, and that density replaces (17). No globally normal infinite-volume thermal density is needed.

## Exact spectral condition for the flat thermal state

For the finite-volume states (13), define

\[
\begin{aligned}
\Xi_{N,\lambda,R}
&=\operatorname{Tr}\big((\rho_R)_{\mathrm L}q_W\big)\\
&=\frac{\left\|
(q_W^{1/2}\otimes\mathbf1)
W U_R e^{-s_RD/2}\right\|_{\mathfrak S_2}^2}
{Z_{N,\lambda}(s_R)}.
\end{aligned}
\tag{22}
\]

Equivalently, in compact-energy eigenstates \(|n\rangle\),

\[
\Xi_{N,\lambda,R}
=\frac1{Z_{N,\lambda}(s_R)}
\sum_n e^{-s_R\Delta_n}
\left\|(q_W^{1/2}\otimes\mathbf1)W U_R|n\rangle\right\|^2.
\tag{23}
\]

The expression is interpreted as infinity if the required form domains or Hilbert–Schmidt norm fail. It differs essentially from \(\operatorname{Tr}(\rho_Rq_W)\) in (15): the exterior has been traced out before the localization isometry is applied.

Suppose the restrictions of \(\rho_R\) to the fixed physical ball converge to the specified flat thermal state at each finite \(N,\lambda\), and suppose a family of standard split maps at the fixed collar obeys

\[
\boxed{
\sup_{N\geq2}\liminf_{R\to\infty}
\frac{\Xi_{N,\lambda,R}}{N^2-1}
\leq E_\lambda(\beta;a,b)<\infty.}
\tag{24}
\]

Lower semicontinuity and (20) prove

\[
\boxed{
S_{M_a}(\omega_{\beta,N,\lambda}\Vert\omega_{0,N,\lambda})
\leq2\pi b\,E_\lambda(\beta;a,b)(N^2-1).}
\tag{25}
\]

Restriction to the current-generated algebra preserves the inequality. This is the desired rank scaling of the entropy input. The thermodynamic limit is taken at each finite rank before the uniform rank conclusion is used. If a common ultraviolet regulator is introduced, the form and trace bounds in (24) must also remain uniform as it is removed. The collar stays fixed; no zero-collar limit is part of the theorem. Constants may depend on each fixed finite coupling, as the target proposition permits.

## What an ordinary partition estimate leaves open

The partition function controls the denominator in (22) and the unweighted Hilbert–Schmidt norm of \(e^{-sD/2}\). It does not include the matrix elements of \((q_W^{1/2}\otimes\mathbf1)WU_R\). A quantitative nuclearity argument would have to provide this energy-weighted regularity for a suitable split preparation, or another estimate that implies (24). Qualitative split existence is insufficient: (15) shows that a natural full-state choice fails even when all finite-volume traces exist.

At a fixed compact volume, an operator-form estimate \(Q_W\leq A D+B d_A\), together with a partition bound, would imply an entropy estimate there. For example,

\[
\operatorname{Tr}(\rho_sD)
\leq\frac2s\big[\log Z(s/2)-\log Z(s)\big]
\leq\frac2s\log Z(s/2),
\qquad \rho_s=\frac{e^{-sD}}{Z(s)}.
\tag{26}
\]

But \(s_R\to0\) in the flat-volume limit. A bound through total compact energy need not remain finite on a fixed physical ball. What (24) requires is control of the preparation cost after the exterior reduction, not a total-volume energy estimate.

Even the rank-uniform interacting partition estimate needs a stated input if it is used quantitatively. One sufficient all-state condition would be an ordered physical-energy comparison

\[
\Delta_{k,N,\lambda}
\geq c_\lambda\Delta_{k,N,0}-b_\lambda d_A,
\qquad c_\lambda>0,
\tag{27}
\]

uniform in rank and regulator. It would bound the interacting trace by the corresponding free singlet trace, and then by the unprojected free trace. The protected spectrum and planar QSC data used in this research do not establish (27), nor do they control the split-map overlaps in (23). The supersymmetric index is a signed trace and cannot replace either estimate.

## Scope of the advance

The exact interacting conclusion is the obstruction (15), supported in \(\mathcal N=4\) by the protected descendant tower (16). The positive result is the conditional preparation theorem (20)–(25), whose pure localized decomposition is explicit. It isolates an energy-weighted spectral condition on a gauge-invariant collar construction, rather than assuming the desired local relative entropy itself.

No estimate of (24) has been proved for interacting \(\mathcal N=4\) SYM. Consequently the interacting entropy input remains open, alongside the all-order current exponential norm and the representation of the prescribed transported winding source. The proposition remains undecided. This note has not received a separately commissioned independent review.
