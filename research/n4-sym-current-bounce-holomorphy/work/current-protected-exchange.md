# Protected current exchange in the thermal Ward defect

## Result

The actual protected SU(4) current exchange in the \(\chi^T\chi^{T\dagger}\) OPE is nonzero after insertion of \(W_\beta=[Q^4_\beta,Q^{4\dagger}_\beta]\). Both charge density and spatial current contribute. For the transverse choice \((\beta,\alpha)=(2,1)\), spatial momentum \(k\) along \(x_3\), and the Fourier convention specified below, its Euclidean contribution is

\[
\boxed{
G_W^{(R)}(\Omega,k)
=\frac{\epsilon\left(3k^2-\Omega^2-4i\Omega k\right)}
{18(\Omega^2+k^2)^2}.}
\tag{1}
\]

Here \(\epsilon=\langle T_{00}\rangle_\beta\) is the vacuum-subtracted energy density, and the fields and charges have the canonical normalization of [the descendant calculation](current-susy-descendant.md). The opposite transverse spin choice reverses the odd-in-\(k\) term. The momentum-even average and the zero-momentum value are

\[
G_{W,\mathrm{even}}^{(R)}
=\frac{\epsilon(3k^2-\Omega^2)}{18(\Omega^2+k^2)^2},
\qquad
G_W^{(R)}(\Omega,0)=-\frac{\epsilon}{18\Omega^2}.
\tag{2}
\]

The current Ward identity contains \(2G_W\). For the predecessor normalized by \(\sqrt{C_J}\), divide (1)–(2) by \(C_J=3d_A/(8\pi^4)\). These formulas evaluate one protected OPE sector; they do not estimate the remainder of the thermal correlator or prove the requested continuation. The derivation uses a free-field calculation of a protected vacuum three-point coefficient, followed by an interacting local supercurrent identity. It is not a free thermal approximation. The [local double-variation formulation](local-ward-remainder.md) now defines this defect directly through ordinary local correlators; the protected block does not require a separate thermodynamic limit of a global \(W\) insertion.

## Resolvent definition and contact convention

The auxiliary Euclidean symbol in (1) is an imaginary-frequency resolvent, not an ordinary compact-time Matsubara transform. Define

\[
F_W(t,k)=\int d^3x\,e^{-ikx_3}
\mathcal L_{q_\beta}\!\left(
\{\chi^T_\alpha(t,\mathbf x),\chi^{T\dagger}_\alpha(0)\}
\right),
\qquad
w_\chi(\omega,k)=\int dt\,e^{i\omega t}F_W(t,k).
\tag{2a}
\]

Here \(\mathcal L_q(B)=-\tfrac12\langle\delta_{q^\dagger}\delta_q B\rangle_\beta\), with local graded supersymmetry variations. At a conserved-charge Gibbs regulator it equals \(\langle WB\rangle_\beta\). The local definition remains meaningful without asserting the existence of that global product. Use the conventional fermion retarded sign and define

\[
R_W(z,k)=-i\int_0^\infty dt\,e^{izt}F_W(t,k),
\qquad
\boxed{G_{W,E}(\Omega,k)=-R_W(i\Omega,k),\quad\Omega>0.}
\tag{2b}
\]

When written as a dispersion integral, these equations mean

\[
R_W(z,k)=\int\frac{d\omega}{2\pi}
\frac{w_\chi(\omega,k)}{z-\omega},
\qquad
G_{W,E}(\Omega,k)=\int\frac{d\omega}{2\pi}
\frac{w_\chi(\omega,k)}{\omega-i\Omega},
\tag{2c}
\]

with the needed local subtractions understood. More precisely, first keep the common descendant/current regulator, retain its actual contact distributions, and separate their Fourier polynomial from the nonlocal part. Any continuum statement for (2b)–(2c) requires the corresponding subtracted limit. The homogeneous degree-minus-two term (1) is the nonlocal protected Wilson coefficient and cannot be changed by adding such a polynomial. This contact convention concerns the auxiliary Ward decomposition; it does not introduce a subtraction into the target normalized current correlator.

When a global insertion is available, \([\rho_\beta,W]=[H,W]=0\) still does not make \(\operatorname{Tr}\rho_\beta W(\cdot)\) KMS for \(\chi\). Neither the local double-variation functional nor the global shorthand licenses identifying (2b) with an ordinary compact-time fermionic transform. The Euclidean calculation below continues the state-independent local Wilson coefficient and then its retarded resolvent, requiring the ordinary renormalized local descendant expectations and the appropriate OPE limit. It makes no assertion that the entire defect has a compact Euclidean representation.

## Charge and Lorentz convention

Use \(\eta_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)\), \(\sigma^\mu=(1,\boldsymbol\sigma)\), and \(x\!\!/\,=\sigma^\mu x_\mu=t-\mathbf x\cdot\boldsymbol\sigma\). The scalar and fermion charge currents for one canonical chiral field are

\[
j_{S\mu}=i\left[(\partial_\mu Z^\dagger)Z-Z^\dagger\partial_\mu Z\right],
\qquad
j_{F\mu}=-\psi^\dagger\bar\sigma_\mu\psi.
\tag{3}
\]

Their integrated densities obey \([R,Z]=Z\), \([R,\psi]=\psi\). These agree with the linear-multiplet component convention in [Meade–Seiberg–Shih, equation (A.2)](https://arxiv.org/pdf/0801.3278), with fermion ordering made explicit.

For a traceless diagonal SU(4) generator \(A=\operatorname{diag}(a_1,a_2,a_3,a_4)\), the chiral scalars \(Z_i=\phi^{i4}\) have weights \(a_i+a_4\), while the four Weyl fermions have weights \(a_A\). Thus

\[
J^A_\mu
=\sum_{i=1}^3(a_i+a_4)j_{S,i\mu}
+\sum_{A=1}^4a_Aj_{F,A\mu}.
\tag{4}
\]

The supercharge selected by \(\chi=[Q^4,L^T]\) has \([R_A,Q^4]=-a_4Q^4\). In particular,

\[
H=\operatorname{diag}(-1/3,-1/3,-1/3,1),
\qquad [R_H,Q^4]=-Q^4.
\tag{5}
\]

The fourth supersymmetry label must not be interpreted as a charge \(+a_4\) in these field conventions. Reversing every current convention also reverses its charge action and leaves the final contraction invariant.

## Wick coefficient

Retain

\[
\chi^T_\alpha=-i\sqrt2\sum_{a,i}t_iZ_i^{a\dagger}\psi^a_{i\alpha},
\qquad (t_1,t_2,t_3)=(1/2,-1/2,0).
\]

At separated points, use the positive-frequency vacuum contractions

\[
D^+(x)=\frac1{4\pi^2s},\qquad
s=|\mathbf x|^2-(t-i0)^2,
\qquad
S^+_{\alpha\dot\alpha}(x)
=i\sigma^\mu_{\alpha\dot\alpha}\partial_\mu D^+(x)
=\frac{i(x\!\!/\,)_{\alpha\dot\alpha}}{2\pi^2s^2}.
\tag{6}
\]

The scalar contraction leaves a normally ordered fermion bilinear. Its sign is fixed by

\[
:\psi_\alpha\psi^\dagger_{\dot\alpha}:
=\frac12\sigma^\mu_{\alpha\dot\alpha}j_{F\mu}.
\]

The fermion contraction leaves \(Z^\dagger(x)Z(0)\). Its first Taylor coefficient is

\[
(\partial_\mu Z^\dagger)Z
=\frac12\partial_\mu(Z^\dagger Z)-\frac i2j_{S\mu}.
\]

Consequently the dimension-three vector terms are

\[
\boxed{
\chi^T_\alpha(x)\chi^{T\dagger}_{\dot\alpha}(0)
\big|_{\mathrm{vector}}
=D^+(x)\sigma^\mu_{\alpha\dot\alpha}\mathcal J_{F\mu}
-iS^+_{\alpha\dot\alpha}(x)x^\mu\mathcal J_{S\mu},}
\tag{7}
\]

where \(\mathcal J_{S,F}=\sum_i t_i^2j_{S,F,i}\). Derivatives of scalar bilinears have been separated explicitly; their one-point functions after the conserved \(W\) insertion vanish by translation invariance. Scalar and fermion vector terms in (7) have different Lorentz tensors. Their group coefficients alone cannot establish a cancellation.

## Projection onto the conserved SU(4) current

For one color, a unit-charge complex scalar and a unit-charge Weyl fermion have vacuum current norms

\[
C_S=\frac1{4\pi^4},\qquad C_F=\frac1{2\pi^4}.
\]

The total SU(4) current therefore has

\[
\langle J^A_\mu(x)J^B_\nu(0)\rangle
=\frac{3d_A}{4\pi^4}\operatorname{tr}_{\boldsymbol4}(AB)
\frac{I_{\mu\nu}(x)}{(x^2)^3}.
\tag{8}
\]

Let \(M=\operatorname{diag}(1/4,1/4,0,0)\) and \(\tau=\operatorname{tr}M=1/2\). Orthogonal projection in this vacuum two-point form gives

\[
\begin{aligned}
\mathcal J_S\big|_{SU(4)}&=J^{B_S},&
B_S&=\frac13\left[M+\tau E_{44}-\frac{2\tau}{4}\mathbf1\right]
=\frac1{12}\operatorname{diag}(0,0,-1,1),\\
\mathcal J_F\big|_{SU(4)}&=J^{B_F},&
B_F&=\frac23\left[M-\frac\tau4\mathbf1\right]
=\frac1{12}\operatorname{diag}(1,1,-1,-1).
\end{aligned}
\tag{9}
\]

For example, the scalar overlap with \(J^A\) is \(d_AC_S\sum_i t_i^2(a_i+a_4)\); equating it to (8) yields the first line. Off-diagonal generators have zero overlap with these diagonal bilinears. At zero coupling there are additional conserved bilinear combinations; the orthogonal complement in (9) is retained as a different OPE sector, rather than being identified with the interacting R-current.

The \(H\) components of (9) are

\[
J^{B_S}=\frac1{12}J^H+J^{F_S},\qquad
J^{B_F}=-\frac1{12}J^H+J^{F_F},
\qquad (F_S)_4=(F_F)_4=0.
\tag{10}
\]

Here \(F_S,F_F\) are traceless SU(3) flavor generators. Their \(W\)-inserted current one-points vanish by the homogeneous linear-multiplet Ward identity. The only contributing protected direction is therefore \(H\), with coefficient

\[
\boxed{
\chi^T_\alpha(x)\chi^{T\dagger}_{\dot\alpha}(0)
\big|_{H}
=\frac{-D^+(x)\sigma^\mu_{\alpha\dot\alpha}
-iS^+_{\alpha\dot\alpha}(x)x^\mu}{12}J^H_\mu(0).}
\tag{11}
\]

All three operators lie in the N=4 stress-tensor multiplet. Its vacuum three-point normalization is fixed by the protected anomaly coefficient, so (11) is the protected interacting coefficient in these fixed normalizations; see [Howe–Sokatchev–West, *3-Point Functions in N=4 Yang-Mills*](https://arxiv.org/abs/hep-th/9808162). This statement protects the projected three-point function, not the separate scalar and fermion currents in (7).

## Spatial pressure insertion

The integrated R-charge identity fixes only the density. The conformal Ferrara–Zumino multiplet supplies the rest. With its anomaly superfield set to zero, the local transformations have

\[
[Q_\beta,J^H_\mu]=S_{\mu\beta},\qquad
\{\bar Q_{\dot\beta},S_{\mu\beta}\}
=2\sigma^\nu_{\beta\dot\beta}T_{\mu\nu}
+\text{derivatives of currents}.
\]

These are the conformal specialization of [Komargodski–Seiberg, section 2.1, equations (2.2), (2.5), and (2.8)](https://arxiv.org/pdf/0907.2441). Ordinary thermal trace cyclicity and homogeneity give

\[
\boxed{
\langle W_\beta J^H_\mu\rangle
=-\frac12\left\langle
\{q_\beta^\dagger,[q_\beta,J^H_\mu]\}\right\rangle
=-\sigma^\nu_{\beta\dot\beta}\langle T_{\mu\nu}\rangle.}
\tag{12}
\]

No supersymmetric thermal state is assumed. In the rest state, \(\langle T_{\mu\nu}\rangle=\operatorname{diag}(\epsilon,p,p,p)\), with \(p=\epsilon/3\). Thus for \(\beta=2\),

\[
\langle W_2J^H_0\rangle=-\epsilon,
\qquad
\langle W_2J^H_3\rangle=p,
\qquad
\langle W_2J^H_{1,2}\rangle=0.
\tag{13}
\]

A fixed spin component of \(W\) is not a rotational scalar. Isotropy permits the spin-polarized spatial insertion in (13). For any diagonal generator, the same reasoning gives \(\langle W_\beta J^A_\mu\rangle=-a_4\sigma^\nu_{\beta\dot\beta}\langle T_{\mu\nu}\rangle\), agreeing with \(\langle WJ^A_0\rangle=r_A\epsilon\).

Equation (12) can instead be read directly as \(\mathcal L_{q_\beta}(J^H_\mu)=-\sigma^\nu_{\beta\dot\beta}\langle T_{\mu\nu}\rangle\). It then uses only the renormalized local supercurrent algebra and the ordinary local thermal stress expectation. No separate global-charge insertion limit is needed for (12)–(17). If one additionally identifies this local functional with a thermodynamic limit of \(\langle WJ^H_\mu\rangle\), the conserved-regulator and boundary conditions remain necessary; the finite-sphere correction is distinguished in [the local Ward formulation](local-ward-remainder.md).

## Fourier evaluation

Write \(z=x_3\). Equations (11) and (13), for \(\alpha=1\), give the explicit Lorentzian separated-point contribution

\[
G_W^{(R)}(t,\mathbf x)
=\frac1{48\pi^2}
\left[
\frac{\epsilon-p}{s}
+\frac{2(t-z)(-\epsilon t+pz)}{s^2}
\right].
\tag{14}
\]

Set \(t=-i\tau\) with \(\tau>0\), and extend the resulting homogeneous Euclidean Wilson coefficient with the fermionic ordering convention, as calibrated against (2b). This is a local coefficient continuation, not an appeal to thermal periodicity. Then

\[
G_W^{(R)}(\tau,\mathbf x)
=\frac1{48\pi^2}
\left[
\frac{\epsilon-p}{\tau^2+|\mathbf x|^2}
+\frac{2\epsilon\tau^2-2pz^2-2i(\epsilon+p)\tau z}
{(\tau^2+|\mathbf x|^2)^2}
\right].
\tag{15}
\]

This fixes the phases without relying on an implicit Euclidean current convention. Define the coefficient transform with \(e^{i\Omega\tau-ikz}\). For \(P=(\Omega,0,0,-k)\), the required homogeneous transforms are

\[
\mathcal F\!\left[\frac1{4\pi^2x_E^2}\right]=\frac1{P^2},\qquad
\mathcal F\!\left[\frac{x_{E\mu}x_{E\nu}}{4\pi^2(x_E^2)^2}\right]
=\frac{\delta_{\mu\nu}}{2P^2}-\frac{P_\mu P_\nu}{(P^2)^2}.
\tag{16}
\]

Applying (16) to (15) yields

\[
G_W^{(R)}(\Omega,k)
=\frac{\epsilon k^2-p\Omega^2-i(\epsilon+p)\Omega k}
{6(\Omega^2+k^2)^2},
\tag{17}
\]

and substituting \(p=\epsilon/3\) proves (1). Retaining only \(J^H_0\) would give \(\epsilon(k^2-i\Omega k)/[6(\Omega^2+k^2)^2]\), which vanishes at \(k=0\). The omitted pressure term supplies the nonzero value (2).

These are homogeneous Wilson-coefficient transforms, used in a short-distance or large-momentum OPE expansion. They are not exact finite-frequency correlators. Derivative descendants of the inserted current have zero homogeneous one-point functions. Allowed local contact terms and all other primary exchanges must be kept when reconstructing the full response.

As a sign check, (1) corresponds to the protected retarded coefficient

\[
R_W^{(R)}(z,k)
=-\frac{\epsilon(z^2+3k^2-4zk)}{18(z^2-k^2)^2},
\qquad \operatorname{Im}z>0.
\tag{17a}
\]

In particular \(R_W^{(R)}(z,0)=-\epsilon/(18z^2)\), whose signed spectral Wilson distribution is \(\pi\epsilon\,\delta'(\omega)/9\). This distribution is the discontinuity of a Wilson coefficient, not a claim that the exact plasma spectrum has a zero-frequency delta derivative. Its continuation yields exactly the negative value in (2).

The [distribution companion](protected-ward-distribution.md) retains the complete light-cone discontinuity and the three-momentum difference. The independent [stress-exchange calculation](spinor-current-stress.md) obtains the same coefficient by matching the protected predecessor stress exchange to the current Ward identity.

## Directed CPT correction

The earlier assertion that either aligned transverse channel separately has odd-time Ward defect at nonzero directed momentum was too strong. In a standard spin basis, CPT sends \(q_\beta\) to its adjoint with the same component label, up to phase. The adjoint already carries the opposite \(J_3\) weight. An additional spin-label flip would count that reversal twice.

For the spatial transform of the anticommutator defect, Hermiticity and CPT give respectively

\[
F_{\beta;\alpha}(t,k)^*=F_{\beta;\alpha}(-t,k),
\qquad
F_{\beta;\alpha}(t,k)^*=-F_{\beta;\alpha}(t,-k).
\tag{18}
\]

Consequently \(F(-t,k)=-F(t,-k)\), or \(w(\omega,k)=-w(-\omega,-k)\) for its real spectral transform. A spatial rotation relates opposite transverse spin choices and reversed momentum. The momentum-even or explicitly paired-spin channel is pure imaginary and odd in time; the individual directed channel may contain an even-time, odd-momentum part. The \(i\Omega k\) term in (1) is consistent with this corrected statement. At \(k=0\), the earlier odd-time statement remains valid.

The regulated vanishing equal-time scalar contact is unchanged. Neither that cancellation nor the corrected parity forces the protected unequal-time current exchange to vanish.

## Conditional color scaling

Writing the two global supercharges as integrals of their single-trace densities makes \(\langle W\chi\chi^\dagger\rangle\) an integrated four-point function. Its disconnected product \(\langle qq^\dagger\rangle\langle\chi\chi^\dagger\rangle\) cancels between the two terms of \(W\), because \(\langle W\rangle=0\). Every cross pairing vanishes: closure and ordinary cyclicity give \(\langle q\chi\rangle=0\), while \(\langle q^\dagger\chi\rangle=\langle\{q^\dagger,\chi\}\rangle/2=\langle K\rangle/2=0\) in the selected homogeneous state; the adjoint pairings obey the same identities. The remaining term is therefore a connected four-point function, provided these integrated products exist in the common regulator. Standard thermal genus scaling, together with spatial integrability of this connected charge-inserted four-point function uniformly in rank and volume, would give \(O(d_A)\) after the usual volume normalization. These are additional assumptions beyond the physical-strip data. The cancellation of disconnected terms does not establish the required spatial integrability, control possible global-charge infrared effects, or provide a coupling-uniform bound.
