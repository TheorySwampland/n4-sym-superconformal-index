# Protected stress contribution to the current OPE

## Result

For the generator and current normalization in the research question, the stress-tensor contribution to the vacuum-subtracted Euclidean spatial-current correlator at zero spatial momentum is

\[
\boxed{\left.\delta G_E(Q,\mathbf0)\right|_T
=-\frac4{45}\frac{\epsilon}{C_JQ^2},
\qquad Q\to+\infty,}
\tag{1}
\]

where \(\epsilon=\langle T_{00}^{\rm Lor}\rangle_\beta\), \(G_E\) uses the normalized current \(j_1=J_1/\sqrt{C_J}\), and the vacuum energy is zero. Equation (1) identifies one protected OPE contribution. It does not assert the absence of other dimension-four or lower operators, and it does not justify an unsubtracted positive moment bound or a spectral sum rule without the appropriate remainder control.

The coefficient follows from the exact vacuum \(JJT\) tensor and a free-field projection onto the total stress tensor. No strong-coupling spectral formula is used to fix it.

## Free spectral extraction

Write \(d_A=N^2-1\). A canonically normalized complex scalar of charge \(q\) and a Weyl fermion of charge \(q\) have vacuum current coefficients

\[
C_J^{\rm complex\ scalar}=\frac{q^2}{4\pi^4},
\qquad
C_J^{\rm Weyl}=\frac{q^2}{2\pi^4}.
\]

These follow directly by Wick contraction with the scalar propagator \(1/(4\pi^2x^2)\) and the corresponding Weyl propagator. With the commutator spectral convention

\[
G_E(Q)=\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega\rho(\omega)}{\omega^2+Q^2},
\]

the vacuum density is \(\rho_{\rm vac}=\pi^3C_J\omega^2/6\). The two-particle thermal factors are \(1+2n_B(\omega/2)\) and \(1-2n_F(\omega/2)\), where \(n_{B,F}(E)=(e^{E/T}\mp1)^{-1}\). These factors are the differences of pair-creation and pair-annihilation occupations. A zero-frequency free transport contribution does not affect the frequency-weighted moment below.

The selected R-generator charges two complex scalar planes by \(1/2\), and two of the four Weyl fermions by \(1/2\) and \(-1/2\). Consequently, for the unnormalized current,

\[
\rho_S(\omega)=\frac{d_A\omega^2}{48\pi}
\left[1+2n_B(\omega/2)\right],
\qquad
\rho_F(\omega)=\frac{d_A\omega^2}{24\pi}
\left[1-2n_F(\omega/2)\right].
\tag{2}
\]

Their vacuum coefficients add to \(C_J=3d_A/(8\pi^4)\). The thermal differences in (2) decay exponentially, so their first moments can be taken without a regulator or an exchange-of-limit assumption. Define \(M_{1,a}=\int_0^\infty d\omega\,\omega\delta\rho_a(\omega)/\pi\). The elementary Bose and Fermi integrals give

\[
\begin{aligned}
M_{1,S}
&=\frac{d_A}{24\pi^2}\int_0^\infty d\omega\,
\omega^3n_B(\omega/2)
=\frac{2\pi^2d_A}{45}T^4,\\
M_{1,F}
&=-\frac{d_A}{12\pi^2}\int_0^\infty d\omega\,
\omega^3n_F(\omega/2)
=-\frac{7\pi^2d_A}{90}T^4.
\end{aligned}
\tag{3}
\]

Thus the nonlocal large-\(Q\) term in each free sector is \(M_{1,a}/Q^2+O(Q^{-4})\). Local contact choices cannot change its \(Q^{-2}\) coefficient.

Let \(T_S,T_F,T_V\) denote the improved stress tensors summed over all six real scalars, all four Weyl fermions, and the vector, respectively. Their free thermal energy densities are

\[
\epsilon_S=\frac{\pi^2d_A}{5}T^4,
\qquad
\epsilon_F=\frac{7\pi^2d_A}{30}T^4,
\qquad
\epsilon_V=\frac{\pi^2d_A}{15}T^4.
\]

The R-singlet spin-two contribution extracted by (3) therefore has coefficients

\[
b_S=\frac29,\qquad b_F=-\frac13,\qquad b_V=0.
\tag{4}
\]

At this free Wick order, the dimension-four R-singlet bilinear in each matter sector is its improved stress tensor, modulo descendants and equations of motion. Homogeneous one-point functions of descendants vanish. The uncontracted term in the product of two currents has dimension six, so it does not introduce a dimension-four scalar primary into this extraction. Nonsinglet bilinears have vanishing expectation in the R-invariant state. Equation (4) is a linear functional of the respective full \(JJT_a\) tensor structures, evaluated at temporal momentum and on an isotropic stress expectation.

## Projection onto the total stress tensor

Use the convention

\[
\langle T_{\mu\nu}(x)T_{\rho\sigma}(0)\rangle
=\frac{C_T}{x^8}\mathcal I_{\mu\nu,\rho\sigma}(x).
\]

[Osborn–Petkou, hep-th/9307010](https://arxiv.org/pdf/hep-th/9307010), Eqs. (2.23), (5.5), (5.6), and (5.16), give

\[
C_T^{\rm real\ scalar}=\frac1{3\pi^4},
\qquad
C_T^{\rm Weyl}=\frac1{\pi^4},
\qquad
C_T^{\rm Maxwell}=\frac4{\pi^4}.
\]

For example, their scalar and Dirac values are \(d/[(d-1)S_d^2]\) and \(d2^{d/2-1}/S_d^2\), with \(S_4=2\pi^2\); a Weyl fermion contributes half the Dirac value. Therefore

\[
(C_{T,S},C_{T,F},C_{T,V})
=\frac{d_A}{\pi^4}(2,4,4),
\qquad C_T=\frac{10d_A}{\pi^4}.
\tag{5}
\]

The three sectors are vacuum-orthogonal at zero coupling. The Ward-normalized total stress tensor is \(T=T_S+T_F+T_V\), so its projection inside each sector is

\[
T_a=\frac{C_{T,a}}{C_T}T+T_a^\perp,
\qquad \langle T_a^\perp T\rangle_{\rm vac}=0.
\]

Apply this identity to the complete OPE tensor before taking its temporal-momentum, isotropic contraction. Linearity gives

\[
b_T
=\sum_{a=S,F,V}b_a\frac{C_{T,a}}{C_T}
=\frac{(2/9)2-(1/3)4}{10}
=-\frac4{45}.
\tag{6}
\]

The projection is weighted by vacuum two-point coefficients, not by thermal energy fractions. The latter would retain the extra conserved spin-two operators of the free theory. In particular, the full free moment is \(M_{1,S}+M_{1,F}=-\pi^2d_AT^4/30=-\epsilon_{\rm free}/15\), which does not identify the protected coefficient in (6).

## Protection and scope

The current and total stress tensor belong to the same stress-tensor supermultiplet. [Korchemsky–Sokatchev, arXiv:1504.07904](https://arxiv.org/pdf/1504.07904), Eqs. (2.3)–(2.5), give the component extraction and the exact two- and three-point supercorrelators, with coefficient \(c=N^2-1\). Their component derivatives fix the separated \(JJT\) correlator to its free-field value. The underlying half-BPS three-point nonrenormalization theorem has a nonperturbative Ward-identity proof in [Baggio–de Boer–Papadodimas, arXiv:1203.1036, section 5.2](https://arxiv.org/pdf/1203.1036). Hence the Wilson coefficient in (6), divided by the protected \(C_J\), gives (1) at finite coupling.

This protection concerns the coefficient multiplying the physical total stress tensor. It does not protect the thermal energy density, the remaining operator one-point functions, or the thermal spectral density. Additional operators and the validity of converting an asymptotic Euclidean OPE coefficient into a signed real-frequency moment must be handled separately.
