# Konishi anomaly and the thermal scalar normalization

## Result

The Konishi anomaly and field-rescaling Schwinger–Dyson identities do not set the level-four singlet scalar's ordinary thermal one-point to zero. In the source convention below, its leading weak-coupling value is nonzero:

\[
\boxed{
\langle S_{\rm alg}\rangle_{\rm th}
=-\frac3{16}\lambda d_A T^4
+O(\lambda^{3/2}d_AT^4),
\qquad \lambda=g_{\rm YM}^2N.}
\tag{1}
\]

The subscript \({\rm th}\) denotes thermal minus vacuum expectation with a common local prescription, and the displayed renormalized operator is evaluated at \(\mu=T\). At finite coupling its conformal-primary continuation has dimension \(4+\gamma_K=\Delta_K+2\); (1) is its leading perturbative expression, not an all-coupling formula. It rules out a universal anomaly-based vanishing identity. It supplies neither the value at strong coupling nor a bound there.

The [thermal calculation companion](konishi-thermal-leading.md) obtains the same coefficient and vacuum normalization directly. This note records its relation to the anomaly, local descendant, and field-rescaling conventions.

The source-normalized scalar and the reduced scalar used in [the actual current projection](konishi-current-projection.md) are related at the displayed order by

\[
\boxed{S_K=\frac34S_{\rm alg},\qquad
\langle S_K\rangle_{\rm th}
=-\frac9{64}\lambda d_AT^4+\cdots.}
\tag{2}
\]

The exact statement behind this matching is a local superfield-component identity, given below. The bare polynomial used to represent \(S_{\rm alg}\) cannot be used at arbitrary coupling without its anomaly and operator-mixing completion.

## Renormalized anomaly and redundancy

The exact source distinction is developed in [Konishi source and thermal field rescaling](konishi-source-identity.md). A compensated field redefinition includes the matter kinetic variation, its superpotential variation, the gauge Jacobian, and the corresponding regulator contacts. That complete equation-of-motion insertion is redundant. A matter Kähler-source derivative at fixed other couplings is not the compensated direction.

The same distinction is visible in the local anomaly. The renormalized chiral Konishi descendant is a mixture of the cubic superpotential operator and the gauge-field-strength bilinear. Its protected counterpart is a different mixture. [Eden–Jarczak–Sokatchev–Stanev, section 2](https://arxiv.org/pdf/hep-th/0501077) and [Eden, equations (8)–(12)](https://arxiv.org/pdf/0911.4884) explain why the long descendant must be separated from the protected operator in a conformal renormalization scheme. The two bare terms cannot independently be called the renormalized classical and quantum parts of one protected identity.

After two further supersymmetry variations, the singlet scalar has dimension \(4+\gamma_K\), while the exactly marginal Lagrangian has dimension four. A finite protected admixture would change the specified conformal eigenoperator at \(\gamma_K>0\). Operator mixing in the construction must therefore be completed before a thermal expectation is taken. Normalizing the primary by its vacuum two-point function does not permit subtracting a temperature-dependent multiple of the identity or the marginal operator to make its expectation vanish.

For comparison, write the Euclidean component action, before source variation, as

\[
S_E=\kappa\int d^4x\,
\left[\frac12\operatorname{tr}F_E^2+K_s+K_f
-\frac12V-Y\right],
\qquad \kappa=\frac1{g_{\rm YM}^2},
\tag{3}
\]

where \(Y\) and \(V\) are defined in (4). At the classical polynomial level, scalar and fermion rescalings give the combinations \(2K_s-2V-Y\) and \(2K_f-2Y\). Their exact renormalized equations include the measure Jacobian and local equation-of-motion contacts. Eliminating kinetic terms in this way leaves the protected density proportional to \(F_E^2+V+Y\); it does not annihilate \(Y/2+4V/5\). These polynomial relations are not used to discard the Jacobian from the quantum identity. The precise regulated identity is the complete change-of-variable formula in the source note.

## Source convention and thermal coefficient

Set \(\operatorname{tr}T^aT^b=\delta^{ab}/2\), \(d_A=N^2-1\), and \(C_A=N\). Use unrescaled matrix fields and define

\[
Y=\operatorname{tr}\bar\Psi\Gamma_i[\Phi_i,\Psi],
\qquad
V=\operatorname{tr}[\Phi_i,\Phi_j]^2,
\qquad
S_{\rm alg}=\kappa\left(\frac12Y+\frac45V\right).
\tag{4}
\]

The polynomial in parentheses is identified as the singlet Konishi descendant in [Coronado–Komatsu–Zarembo, equations (4.10)–(4.12)](https://arxiv.org/pdf/2506.07222). Their protected Lagrangian is a different eigenoperator. We use that polynomial and its local descendant normalization, not a Coulomb-branch expectation value.

The Lorentzian interaction terms in this convention are \(\kappa(Y+V/2)\); their Euclidean continuations in (3) are \(-\kappa Y-\kappa V/2\). Introduce independent multiplicative sources for these two terms while holding the canonical kinetic terms fixed. If \(f_Y\) and \(f_V\) denote the leading Yukawa and quartic contributions to the free-energy density, differentiation counts two Yukawa vertices and one quartic vertex:

\[
\langle\kappa Y\rangle_{\rm th}=-2f_Y,
\qquad
\langle\kappa V\rangle_{\rm th}=-2f_V.
\tag{5}
\]

In [Fotopoulos–Taylor, Figure 1 and equations (5)–(7)](https://arxiv.org/pdf/hep-th/9811224), the Yukawa diagrams \(G+H\) give \(f_Y=3\mathcal B/V_3\), and the scalar quartic diagram \(J\) gives \(f_V=15\mathcal A/(2V_3)\). Their finite thermal parts and mixed ultraviolet terms are

\[
\frac{\mathcal A_{\rm fin}}{V_3}
=\frac{g_{\rm YM}^2C_Ad_A T^4}{144},
\qquad
\mathcal B_{\rm fin}=5\mathcal A_{\rm fin},
\qquad
\mathcal B_{\rm div}=-4\mathcal A_{\rm div}.
\tag{6}
\]

The coupling is matched by the action, without appealing to string-coupling conventions. Canonical scalar fields are \(\varphi^a_i=\sqrt\kappa\,\Phi^a_i\). Their quartic vertex has coefficient \(1/(4\kappa)\), and its thermal Wick contraction is

\[
\frac{30C_Ad_A}{4\kappa}
\left(\frac{T^2}{12}\right)^2
=\frac5{96}g_{\rm YM}^2C_Ad_A T^4,
\tag{7}
\]

which agrees with the quartic diagram in (6). Equations (4)–(6) then give

\[
\langle S_{\rm alg}\rangle_{\rm th}
=-f_Y-\frac85f_V
=-\frac{3\mathcal B+12\mathcal A}{V_3}
=-\frac3{16}g_{\rm YM}^2C_Ad_AT^4.
\tag{8}
\]

The displayed thermal ultraviolet cross-divergence cancels in this same combination. The leading coefficient is therefore not obtained by dropping a divergent source term. Screening corrections enter at higher order than (8). This derivation is an ordinary thermal source calculation and uses no supersymmetric thermal Ward identity.

## Why a leading multi-trace admixture is absent

A suppression by \(1/N\) in a vacuum mixing coefficient would not suffice here: a factorized thermal one-point can compensate it. The leading matching instead follows from defining the operator as the descendant of the specified finite-rank Konishi superfield.

In SU(N), the engineering-dimension-two gauge-invariant singlet bottom is unique. The renormalized Konishi superfield is therefore multiplicatively renormalized, up to identity, curvature, and equation-of-motion terms, in a scheme preserving the manifest N=1 local Ward identities. Its chiral descendant has the renormalized cubic/bilinear basis

\[
B=\operatorname{tr}\Phi_1[\Phi_2,\Phi_3],
\qquad F=\operatorname{tr}W^\alpha W_\alpha.
\tag{9}
\]

There is no gauge-invariant multi-trace chiral scalar of engineering dimension three: every putative trace partition contains a trace of a single adjoint field, which vanishes for SU(N). The finite-rank anomaly construction in the sources above consequently closes on (9), with descendants and contact representatives treated consistently.

Applying two manifest superspace derivatives to this same renormalized operator, and then projecting to the SU(4) singlet, fixes its top component. The classical cubic term produces the canonical \(g_{\rm YM}Y_{\rm can}\) and \(g_{\rm YM}^2V_{\rm can}\) structures and preserves their single-trace color structure. The leading anomaly bilinear produces a \(g_{\rm YM}^2\operatorname{tr}F^2\) term, whose free thermal-minus-vacuum scalar mean is zero; its quartic pieces start at higher coupling order. Translation-primary subtraction does not introduce an independent multi-trace superprimary.

An additional \(g_{\rm YM}^2[\mathcal K\mathcal K]\) term at the order relevant to (8) would therefore be a change of operator, not a permitted completion of this descendant. It would violate the matched superspace descendant relation and its orthogonality to independent superprimaries. This excludes the potentially thermally enhanced term before taking the large-N limit, rather than neglecting it on the basis of vacuum color counting. The same reasoning fixes the leading finite-rank quartic content; arbitrary higher-order component mixing must still be matched to the exact descendant and is not claimed absent.

The leading color contraction is exactly \(C_Ad_A\). Thus (8) applies to this matched leading descendant at finite \(N\ge2\), and has the stated planar limit. No assumption about a finite-rank trace label replacing a conformal multiplet label is made.

## Reduced local-Ward normalization

The bottom used in the current calculation is

\[
K_{\rm can}=\sum_{a,i}|Z_i^a|^2
=\operatorname{tr}\sum_{I=1}^6\varphi_I^2
=2\operatorname{tr}\sum_{i=1}^3Z_i^\dagger Z_i.
\tag{10}
\]

Let \((K_{m can})_D\) denote the scalar D-component of this real N=1 superfield, and let \(V^4{}_4\) be its vector component. The reduced convention is

\[
\mathscr D_qV^4{}_{4,\mu}\big|_{\mathbf1}
=2n_\mu S_K,
\qquad n_0=1.
\]

Off shell, the density contains \(-\psi^\dagger\psi\), while the D-component contains \(+F^\dagger F\). Since \(\{q,\psi\}\) has coefficient of modulus \(\sqrt2\), the local double variation gives \(\mathscr D_q(-\psi^\dagger\psi)=-F^\dagger F\) in this component. The superfield transformation fixes the remaining terms with the same normalization. Modulo derivatives,

\[
\boxed{S_K=-\frac12\Pi_{\mathbf1}(K_{m can})_D.}
\tag{11}
\]

To match (11) to (4), vary a common chiral Kähler multiplier by \(Z\mapsto e^\eta Z\). Canonical rescaling sends the real cubic superpotential coupling to \(h\mapsto he^{-3\eta/2}\). Its physical interaction insertion is therefore \(-3/2\) times the sum of the superpotential Yukawa term and twice its F-term potential, modulo the equation-of-motion and anomalous Jacobian completion.

The SU(4)-singlet fractions are fixed before any thermal average. The superpotential uses three of the six antisymmetric Weyl-fermion pairs, so its Yukawa projection is one half of \(\kappa Y\). For the potential, SO(6) invariance gives

\[
\Pi_{\mathbf1}\left(F_{IJ}^aF_{KL}^a\right)
\propto\delta_{IK}\delta_{JL}-\delta_{IL}\delta_{JK},
\qquad F_{IJ}^a=f^{abc}\varphi_I^b\varphi_J^c.
\]

The D-term potential selects the three planes \((1,2),(3,4),(5,6)\) out of fifteen; its cross-plane products have zero singlet projection. Hence its fraction is \(1/5\), and the F-term fraction is \(4/5\). Thus the leading matched scalar relation is

\[
\Pi_{\mathbf1}(K_{m can})_D
=-\frac32\kappa\left(\frac12Y+\frac45V\right)
+\text{anomaly and higher-order mixing terms}.
\tag{12}
\]

Equations (11)–(12) prove (2), including the canonical factor of two in (10). At arbitrary coupling, (11) remains the exact local component normalization. Writing it as \(S_K=3S_{\rm alg}/4\) requires defining \(S_{\rm alg}\) through the corresponding renormalized descendant matching; the bare polynomial (4) alone is only its displayed perturbative representative.

## Vacuum unit normalization and scope

Define the separated vacuum coefficient by \(\langle\mathcal O(x)\mathcal O(0)\rangle=C_{\mathcal O}/(x^2)^{\Delta_{\mathcal O}}\), with the renormalization-scale factors restored when using engineering-dimension operators. With canonical fields, the leading coefficients are

\[
C_{K_{\rm can}}=\frac{3d_A}{16\pi^4},
\qquad
C_{S_{\rm alg}}=\frac{3\lambda d_A}{4\pi^6}+O(\lambda^2d_A).
\tag{13}
\]

The second follows from the Yukawa part of (4); its color tensor is \(f^{abc}\), so the leading norm again has the exact color factor \(C_Ad_A\). Dividing (1) by its positive square root gives the unit-normalized leading coefficient

\[
\boxed{
\langle\widehat S_K\rangle_{\rm th}
=-\frac{\sqrt3\,\pi^3}{8}\sqrt{\lambda d_A}\,T^4
+O(\lambda\sqrt{d_A}\,T^4),\qquad\mu=T.}
\tag{14}
\]

Positive rescaling from \(S_{\rm alg}\) to the reduced scalar in (2) leaves this unit-normalized result unchanged. In a conformal-primary convention its one-point is \(b_S T^{4+\gamma_K}\); (14) is the corresponding leading perturbative expression after choosing the renormalization scale \(T\).

The nonzero answer does not relate \(b_S\) to the bottom coefficient \(b_K\), nor does it determine an all-coupling normal derivative from the free energy restricted to the N=4 conformal line. The independent-data statement in [the local remainder note](local-ward-remainder.md) therefore survives, now with a nonzero weak-coupling example. It remains possible for further dynamics to constrain or make this coefficient vanish at particular couplings; no such conclusion follows from the anomaly or the redundant field-coordinate direction.
