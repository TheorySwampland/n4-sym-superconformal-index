# Leading thermal Konishi scalar descendant

## Result

The standard planar perturbative representative of the dimension-four Konishi singlet has a nonzero ordinary thermal one-point function. In canonical field conventions specified below,

\[
\boxed{
\Delta_T\langle\mathcal S_{\rm alg}\rangle
=-12\lambda d_A(I_B-I_F)^2
=-\frac3{16}\lambda d_AT^4
+O(\lambda^{3/2}d_AT^4),
\qquad d_A=N^2-1.}
\tag{1}
\]

Both the Yukawa contraction with one interaction insertion and the scalar quartic contraction are included. Their ultraviolet pieces cancel in (1). Keeping only the quartic term gives a different answer and cannot establish this result.

The subscript “alg” fixes a particular leading operator normalization, not a unit two-point normalization or a claimed all-coupling formula. The calculation establishes a nonzero one-point for the published leading Konishi representative. The leading identification can be made through the multiplicatively renormalized Konishi superfield, rather than by discarding arbitrary multiple-trace admixtures as small. This rules out a symmetry or redundancy argument forcing the matched thermal one-point to vanish at every coupling. It does not determine its exact finite-coupling value or all higher-order finite-rank mixing.

## Canonical operator convention

Use Hermitian generators with

\[
\operatorname{tr}_{\boldsymbol N}T^aT^b=\frac12\delta^{ab},
\qquad f^{acd}f^{bcd}=N\delta^{ab},
\qquad \lambda=g_{\rm YM}^2N.
\]

The six real adjoint scalar components have canonical kinetic term \(\frac12(D_\mu\phi_I^a)^2\). The ten-dimensional Majorana–Weyl notation has canonical fermion kinetic normalization \(i\operatorname{tr}\bar\psi\Gamma^\mu D_\mu\psi\). Define the Minkowski interaction monomials

\[
Y=\operatorname{tr}\bar\psi\Gamma^I[\phi_I,\psi],
\qquad
V=\sum_{I,J=1}^6\operatorname{tr}[\phi_I,\phi_J]^2.
\]

The corresponding interaction terms are

\[
\mathcal L_Y^M=g_{\rm YM}Y,
\qquad
\mathcal L_4^M=\frac{g_{\rm YM}^2}{2}V,
\qquad
V_4=-\mathcal L_4^M\geq0.
\tag{2}
\]

The sum in \(V\) is over ordered pairs; its diagonal terms vanish. The positive scalar potential is equivalently

\[
V_4=\frac{g_{\rm YM}^2}{4}
\sum_{I,J,a}(f^{abc}\phi_I^b\phi_J^c)^2.
\]

Let \(\kappa\) denote the overall coefficient of the noncanonical matrix action, and set \(\Phi=\kappa^{-1/2}\phi\), \(\Psi=\kappa^{-1/2}\psi\), so \(g_{\rm YM}^2=\kappa^{-1}\). [Coronado–Komatsu–Zarembo, equations (4.10)–(4.12)](https://arxiv.org/html/2506.07222v1#S4.SS2) identify the Konishi eigenoperator, in their leading perturbative field basis, as

\[
\mathcal O_F=\operatorname{tr}\left(
\frac12\bar\Psi\Gamma^I[\Phi_I,\Psi]
+\frac45[\Phi_I,\Phi_J]^2\right).
\]

In canonical variables the normalization used here is

\[
\boxed{
\mathcal S_{\rm alg}:=\kappa\mathcal O_F
=\frac{g_{\rm YM}}2Y+\frac{4g_{\rm YM}^2}{5}V
=\frac12\mathcal L_Y^M+\frac85\mathcal L_4^M.}
\tag{3}
\]

This definition avoids any ambiguity between the paper's integrability coupling and the canonical gauge coupling. Its protected Lagrangian eigenoperator is a different linear combination. Terms proportional to equations of motion or translation descendants require their normal contact treatment when comparing local representatives; the thermal result below uses a common vacuum subtraction.

## Source derivative and Yukawa contribution

Introduce independent real bookkeeping sources multiplying the Yukawa and quartic interactions. They are used only to differentiate the perturbative free energy, then set to their SYM values. At order \(g_{\rm YM}^2\), the Yukawa vacuum graph contains two Yukawa vertices, while the quartic graph contains one quartic vertex. Consequently

\[
\langle\mathcal L_Y^M\rangle_T=-2f_Y,
\qquad
\langle\mathcal L_4^M\rangle_T=-f_4,
\tag{4}
\]

for the corresponding leading thermal free-energy contributions per unit spatial volume. The signs follow from Wick rotation of the interaction source, or equivalently from the Hamiltonian Feynman–Hellmann identity: these interaction terms contain no canonical time derivatives, so their Hamiltonian contributions are minus their Minkowski Lagrangian contributions. The same convention is used for both terms in (3).

Let the massless bosonic and fermionic tadpoles be

\[
I_B=\sumint_{P_B}\frac1{P_B^2},
\qquad
I_F=\sumint_{P_F}\frac1{P_F^2}.
\]

In dimensional regularization their vacuum parts vanish and

\[
I_B=\frac{T^2}{12},\qquad I_F=-\frac{T^2}{24}.
\tag{5}
\]

The fermion–fermion–scalar sunset reduces by

\[
\sumint_{P_F,Q_F}
\frac{P\cdot Q}{P^2Q^2(P-Q)^2}
=I_FI_B-\frac12I_F^2.
\tag{6}
\]

The six scalar Yukawa matrices, the Majorana factor, and the adjoint color contraction give

\[
\boxed{
f_Y=12\lambda d_A\left(I_F^2-2I_FI_B\right)
=\frac5{48}\lambda d_AT^4.}
\tag{7}
\]

There are two primary checks on this coefficient. The two types of scalar–fermion Yukawa graph are diagrams \(G,H\) in [Fotopoulos–Taylor, hep-th/9811224, the table following Figure 1](https://arxiv.org/html/hep-th/9811224); together they give \(3\beta\). In the ten-dimensional notation of [Andersen–Du–Strickland–Tantary, equation (19)](https://arxiv.org/html/2111.12160), the full fermion graph has coefficient \(16\lambda d_A(I_F^2-2I_FI_B)\). Restricting its gauge-index contraction to the six internal scalar directions gives coefficient 12, while the four spacetime gauge directions give the remaining coefficient 4. This agrees with (6) and the direct six-scalar Yukawa count.

## Scalar quartic contribution

At zero gauge and Yukawa coupling,

\[
\langle\phi_I^a\phi_J^b\rangle_T
=\delta_{IJ}\delta^{ab}I_B.
\]

For \(I\ne J\), Wick contraction and \(f^{abc}f^{abc}=Nd_A\) give

\[
\left\langle\operatorname{tr}[\phi_I,\phi_J]^2\right\rangle
=-\frac12Nd_AI_B^2.
\]

There are 30 ordered unequal pairs. Thus

\[
\langle V\rangle=-15Nd_AI_B^2,
\qquad
\boxed{f_4=\langle V_4\rangle
=\frac{15}{2}\lambda d_AI_B^2
=\frac5{96}\lambda d_AT^4.}
\tag{8}
\]

This is the scalar quartic graph \(J\) in the Fotopoulos–Taylor table. The contraction here fixes its trace convention and ordered-pair factor independently.

## Combined expectation and ultraviolet cancellation

Equations (3), (4), (7), and (8) imply

\[
\begin{aligned}
\langle\mathcal S_{\rm alg}\rangle
&=-f_Y-\frac85 f_4\\
&=-12\lambda d_A
\left[I_F^2-2I_FI_B+I_B^2\right]\\
&=\boxed{-12\lambda d_A(I_B-I_F)^2.}
\end{aligned}
\tag{9}
\]

The cancellation is not an artifact of setting scaleless integrals to zero. Write \(I_B=I_0+b\), \(I_F=I_0+f\), where \(I_0\) is their common ultraviolet vacuum contribution. The \(I_0^2\) and \(I_0b\) terms cancel in (9); only \((b-f)^2\) remains. In the older diagram notation, the corresponding thermal divergent pieces satisfy \(\beta_{\rm div}=-4\alpha_{\rm div}\), so \(-3\beta-12\alpha\) is finite. The actual Bose and Fermi thermal terms in (5) then prove (1).

This form also identifies the mechanism: with identical periodic bosonic and fermionic sums, \(I_B-I_F=0\) and the leading expression vanishes. With the physical antiperiodic thermal fermions it does not. No supersymmetric thermal Ward identity has been assumed.

The order-\(\lambda\) integrals are infrared finite. The stated \(O(\lambda^{3/2})\) remainder allows the usual electric/scalar screening corrections; the calculation does not determine their coefficient. The equality between (9) and minus three quarters of the complete order-\(\lambda\) free-energy correction is a leading-order numerical relation, not an all-coupling thermodynamic identity.

## Leading unit normalization

The canonical Konishi bottom

\[
\mathcal K_{\rm can}=\operatorname{tr}\sum_I\phi_I^2
\]

has free two-point coefficient \(C_K=3d_A/(16\pi^4)\). The leading term of (3) is \(g_{\rm YM}Y/2\). A free Wick contraction, or the common operator norm in equations (3.5), (4.19) of the descendant paper, gives

\[
\langle\mathcal S_{\rm alg}(x)\mathcal S_{\rm alg}(0)\rangle
=\frac{C_S}{|x|^8}+\cdots,
\qquad
\boxed{C_S=\frac{3\lambda d_A}{4\pi^6}+O(\lambda^2d_A).}
\tag{10}
\]

For completeness, use scalar propagator \(1/(4\pi^2x^2)\) and the canonical chiral ten-dimensional spinor propagator \(x\!\!/\,/(2\pi^2x^4)\), with the fixed Euclidean continuation of the Hermitian bilinear. The two-fermion Wick contraction contributes the Majorana factor \(1/2\); the internal gamma sum contributes six copies of the 16-component spin trace, and the adjoint contraction contributes \(Nd_A\). The loop sign cancels the internal-gamma anticommutation sign. Thus

\[
\langle Y(x)Y(0)\rangle_0
=\frac{\frac12\cdot6\cdot16\,Nd_A\,x^2}
{(2\pi^2x^4)^2(4\pi^2x^2)}
=\frac{3Nd_A}{\pi^6x^8},
\]

which gives (10) after multiplication by \(g_{\rm YM}^2/4\). Counting an unconstrained Dirac spinor as well as this Majorana factor would double-count the fermions.

The ratio is \(C_S/C_K=4\lambda/\pi^2=(16/3)\gamma_K+O(\lambda^2)\), using \(\gamma_K=3\lambda/(4\pi^2)+\cdots\). The vanishing norm at the free shortening point is consistent with the scalar descendant becoming null there.

For the leading unit-normalized representative \(\widehat{\mathcal S}=\mathcal S_{\rm alg}/\sqrt{C_S}\),

\[
\boxed{
\Delta_T\langle\widehat{\mathcal S}\rangle
=-\frac{\sqrt3\,\pi^3}{8}\sqrt{\lambda d_A}\,T^4
+O(\lambda\sqrt{d_A}\,T^4).}
\tag{11}
\]

Equation (11) is a leading weak-coupling normalization statement. At finite coupling the conformal-primary dimension is \(\Delta_K+2\), and the renormalized operator and its scale convention must be specified. Taking the renormalization scale of order \(T\) makes the displayed leading term unambiguous; anomalous-dimension logarithms and higher-loop normalization enter beyond this leading calculation. Multiplying the descendant by a nonzero overall convention factor changes (1), while the correspondingly unit-normalized statement changes only by the operator's chosen sign.

## Operator scope

The published one-loop eigenvector fixes the leading polynomial (3). There is a way to protect this leading matching from an arbitrary thermal-enhanced multiple-trace ambiguity. [Eden–Jarczak–Sokatchev, hep-th/0501077, introduction around equation (2) and equations (5)–(8)](https://arxiv.org/html/hep-th/0501077) state that the Konishi superfield is the unique engineering-dimension-two scalar singlet and is multiplicatively renormalized, \(\mathcal K_R=Z_K\mathcal K\). Its superspace derivative inherits the same factor. The dimension-three chiral descendant is the renormalized mixture of the single-trace cubic superpotential operator and the gauge-field-strength bilinear.

For SU(N), there is no gauge-invariant dimension-three multiple trace built from the elementary fields: a split into traces requires a trace of one adjoint field, which vanishes. Two more local supersymmetry variations of this specified chiral descendant, followed by the SU(4)-singlet projection, fix the leading four-supercharge representative. These operations preserve the trace of the leading field polynomial. A separate \([\mathcal K\mathcal K]\) superprimary cannot be added freely while retaining the definition as the descendant of the unique \(\mathcal K_R\). This is an operator-identification argument, not a claim that its large thermal expectation would be negligible.

At the order evaluated here, the possible anomaly additions are bilinear Lorentz scalars or equation-of-motion/translation terms. Free gauge \(\operatorname{tr}F_{\mu\nu}F^{\mu\nu}\), free kinetic Lorentz scalars, and consistently subtracted equation-of-motion contacts have zero vacuum-subtracted homogeneous thermal expectation. The anomaly coefficient begins at order \(\lambda\), so their first nonzero interacting mean contributes beyond (1). Similarly, \(Z_K=1+O(\lambda)\) multiplies a one-point that already starts at order \(\lambda\). Such terms do not cancel (9).

This reasoning establishes the leading coefficient for the symmetry-generated descendant, up to its chosen nonzero overall supersymmetry-component normalization. The explicit color contraction retains \(d_A=N^2-1\); it does not assume a multiple-trace contribution is small merely because its vacuum mixing coefficient is suppressed. Beyond this leading order, the local anomaly relation, eigenoperator mixing, contact completion, and finite-rank matching must still be kept. No all-orders finite-rank single-trace formula is asserted here.

The scalar reduced matrix element used in a particular local Ward projection can differ from \(\mathcal S_{\rm alg}\) by a fixed normalization factor. That factor must be obtained from the chosen local supersymmetry component action, not from the shorthand \(Q^4\mathcal K\). The anomaly/source and projection analyses in the companion work retain this distinction.

The conclusion needed here is narrower and established: including the actual leading thermal Yukawa and quartic contributions gives a nonzero Konishi scalar-descendant expectation. Non-nullness alone would not prove this, and an integrated redundant source identity does not overturn the explicit local perturbative result.
