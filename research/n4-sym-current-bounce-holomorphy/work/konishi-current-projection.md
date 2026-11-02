# Selected Konishi projection and tensor source

## Result

The selected \(\chi_T\chi_T^\dagger\) channel contains the Konishi spin-two output. Its singlet and adjoint vector contributions do not cancel after the local double variation. In a fixed descendant normalization, its free matching limit is

\[
\boxed{\mathcal T^K_{\mu\nu}\longrightarrow
\Sigma_{\mu\nu}
=T^S_{\mu\nu}+\frac12T^F_{\mu\nu}-T^V_{\mu\nu}.}
\tag{1}
\]

The accompanying scalar contraction also survives at zero spatial momentum. The unrescaled scalar descendant is null at the free shortening point; at nonzero coupling it is a distinct, non-null scalar of dimension \(\Delta_K+2\). Its source normalization must be matched explicitly before using a thermal one-point result.

A common metric source measures the protected stress tensor, while the spin-two operator in (1) requires a relative kinetic source. Its nonconservation Ward identity constrains interaction-force exchange but does not fix its homogeneous one-point. These are concrete distinctions between source directions, not an assumption of thermal supersymmetry.

## Descendant normalization

Use the canonical scalar and Weyl currents and vacuum contractions in [current protected exchange](current-protected-exchange.md). For a traceless diagonal SU(4) matrix \(A\), write

\[
J^A=J_S^A+J_F^A,
\qquad
V^A=2J_S^A-J_F^A.
\tag{2}
\]

At zero coupling, \(V^A\) is vacuum-orthogonal to the protected current \(J^A\), since a Weyl current has twice the norm of a complex-scalar current. Define the singlet and selected adjoint Konishi vectors by

\[
V_{\rm tr}=3F_{\rm total},\qquad
F_{\rm total}=\sum_{A=1}^4j_{F,A},\qquad
H=\operatorname{diag}(-1/3,-1/3,-1/3,1),\qquad V_H=V^H.
\]

This convention gives

\[
V^4{}_4=\frac14V_{\rm tr}+\frac34V_H
=\sum_{i=1}^3(j_{S,i}+j_{F,i}),
\tag{3}
\]

the canonical \(\mathcal N=1\) Konishi vector. All currents here sum over canonical adjoint components. Accordingly its bottom is

\[
K_{\rm can}=\sum_{a,i}|Z_i^a|^2
=\operatorname{tr}\sum_{I=1}^6\phi_I^2
=2\operatorname{tr}\sum_{i=1}^3 Z_i^\dagger Z_i,
\]

for \(\operatorname{tr}T^aT^b=\delta^{ab}/2\). Omitting the factor two in the last expression would change the descendant normalization.

Let \(n^\nu=\sigma^\nu_{\beta\dot\beta}\) specify the supercharge spin component. Define the reduced singlet outputs, modulo translation descendants, by

\[
\boxed{
\mathscr D_qV_\mu(M)\big|_{R\text{-singlet}}
=(\operatorname{tr}M+M^4{}_4)n_\mu\mathcal S_K
+(\operatorname{tr}M-M^4{}_4)n^\nu\mathcal T^K_{\mu\nu}.}
\tag{4}
\]

The two coefficients are the symmetric and antisymmetric SU(4) projectors discussed in [local Ward remainder](local-ward-remainder.md). These are reduced descendants with the normalization fixed by (4), not unit-normalized conformal primaries. In particular,

\[
V_{\rm tr}\mapsto5n_\mu\mathcal S_K+3n^\nu\mathcal T^K_{\mu\nu},
\qquad
V_H\mapsto n_\mu\mathcal S_K-n^\nu\mathcal T^K_{\mu\nu},
\]

\[
\boxed{\mathscr D_qV^4{}_{4,\mu}=2n_\mu\mathcal S_K.}
\tag{5}
\]

The spin-two cancellation in (5) is specific to that one vector combination. It does not imply a cancellation in the actual spinor OPE, whose singlet and adjoint vectors have different spacetime coefficients.

## Actual selected vector coefficient

The Wick vector terms are

\[
\chi_T(x)\chi_T^\dagger(0)\big|_{\rm vector}
=D^+(x)\sigma^\mu\mathcal J_{F\mu}
-iS^+(x)x^\mu\mathcal J_{S\mu},
\qquad
\mathcal J_{S,F}=\sum_i t_i^2j_{S,F,i},
\]

with \((t_1,t_2,t_3)=(1/2,-1/2,0)\). Introduce

\[
B_S=\frac1{12}\operatorname{diag}(0,0,-1,1),
\qquad
B_F=\frac1{12}\operatorname{diag}(1,1,-1,-1).
\]

The full free decomposition, including the orthogonal Konishi part, is

\[
\mathcal J_S=J^{B_S}+V^{B_S},
\qquad
\mathcal J_F=J^{B_F}-\frac12V^{B_F}+\frac1{24}V_{\rm tr}.
\tag{6}
\]

These equalities can be checked field by field. The \(H\) coefficients of \(B_S,B_F\) are \(+1/12,-1/12\). Their remaining SU(3) parts have \(M^4{}_4=\operatorname{tr}M=0\), so their selected singlet output in (4) vanishes. Consequently the relevant Konishi vector term is

\[
\boxed{
\chi_T(x)\chi_T^\dagger(0)\big|_K
=\frac{D^+\sigma^\mu}{24}(V_{\rm tr}+V_H)_\mu
-\frac{iS^+x^\mu}{12}(V_H)_\mu.}
\tag{7}
\]

Applying (4) gives the two distinct thermal structures

\[
\boxed{
\mathcal L_q(\chi_T\chi_T^\dagger)\big|_K
=\frac{(3D^+\sigma^\mu-iS^+x^\mu)n_\mu}{12}
\langle\mathcal S_K\rangle
+\frac{(D^+\sigma^\mu+iS^+x^\mu)n^\nu}{12}
\langle\mathcal T^K_{\mu\nu}\rangle,}
\tag{8}
\]

at the free matching level. The scalar and tensor coefficients are both present. At finite coupling the reduced Clebsches (4) persist, but the vector Wilson tensors and conformal-primary subtraction must be those of the interacting Konishi eigenmultiplet. No protected all-coupling value is assigned to the free tensors in (7)–(8).

More generally, if the renormalized vector coefficient is \(A^\mu V_{{\rm tr},\mu}+B^\mu V_{H,\mu}\), the two singlet outputs are \((5A^\mu+B^\mu)n_\mu\langle\mathcal S_K\rangle\) and \((3A^\mu-B^\mu)n^\nu\langle\mathcal T^K_{\mu\nu}\rangle\). Full superconformal three-point data determine the finite-coupling Wilson functions and their dimension-dependent relations; their evaluation is separate from the internal Clebsch projection.

## Scalar contraction at zero momentum

For \((\alpha,\beta)=(1,2)\), \(n^\nu=(1,0,0,-1)\). Continuing \(t=-i\tau\), the scalar coefficient in (8) is

\[
\frac1{48\pi^2}
\left[\frac6{x_E^2}
-\frac{2(\tau^2+z^2)}{(x_E^2)^2}\right].
\tag{9}
\]

Use the transform \(e^{i\Omega\tau-ikz}\), with \(P^2=\Omega^2+k^2\). The two quadratic-coordinate transforms in the second term add to

\[
\frac1{P^2}-\frac{\Omega^2+k^2}{P^4}=0.
\]

Thus the scalar coefficient is \(1/(2P^2)\), including at \(k=0\):

\[
G_{W,S}^E\big|_{\rm free\ matching}
=\frac{\langle\mathcal S_K\rangle}{2(\Omega^2+k^2)}.
\tag{10}
\]

The unrescaled \(\mathcal S_K\) is null modulo derivatives at exactly zero coupling, so (10) is a coefficient calculation, not a nonzero free scalar expectation. Once the long multiplet is non-null, there is no zero-momentum kinematic cancellation. Its fixed-coupling power is \(|P|^{-\Delta_K}\), with the interacting Wilson coefficient; the rational free coefficient is not an exact finite-coupling formula.

To match a source-normalized scalar, the canonical real-superfield component relation is

\[
\mathcal S_K=-\frac12\Pi_{\mathbf1}(K_{{\rm can},D}).
\tag{11}
\]

At leading weak coupling, the component/source calculation in [Konishi anomaly and thermal normalization](konishi-anomaly-thermal.md) gives

\[
\Pi_{\mathbf1}(K_{{\rm can},D})=-\frac32 S_{\rm alg},
\qquad
\boxed{\mathcal S_K=\frac34 S_{\rm alg},
\quad S_{\rm alg}=\frac{\mathcal O_F}{g_{\rm YM}^2}.}
\tag{12}
\]

The fractions arise from the three of six fermion-pair superpotential couplings and the twelve of fifteen scalar commutator planes in the F-term potential. Together with the separately computed [leading thermal one-point](konishi-thermal-leading.md), \(\langle S_{\rm alg}\rangle=-3\lambda d_AT^4/16\), this gives \(\langle\mathcal S_K\rangle=-9\lambda d_AT^4/64\), and a leading scalar contribution \(-9\lambda d_AT^4/(128P^2)\) to \(G_W\) in this matching convention. The thermal note fixes the leading descendant through the unique renormalized Konishi superfield and its dimension-three anomaly basis; it does not discard potentially enhanced multiple traces merely by color counting. Higher-order finite-rank matching remains separate. The bare expression for \(\mathcal O_F\), source mixing, and anomalous-dimension logarithms must be restored beyond this order. Equation (12) does not identify a bare quartic/Yukawa expression with the exact all-coupling eigenoperator.

## Spin-two identification and free thermal check

[Anselmi, *The N=4 Quantum Conformal Algebra*, the spin-two discussion](https://arxiv.org/html/hep-th/9809192) identifies (1) as the Konishi spin-two descendant and distinguishes it from both the protected stress tensor and the other free spin-two eigenoperator. A directly relevant current-OPE decomposition is given by [Hatta–Iancu–Mueller, appendix C, equations (C.6)–(C.7)](https://arxiv.org/html/0710.5297#A3): its \(T_{\rm II}=2\Sigma\). The free current norm is

\[
C_\Sigma=\frac{7d_A}{\pi^4},
\qquad \langle\Sigma T\rangle_{\rm vac}=0,
\]

as follows from \(C_T^{S,F,V}=d_A(2,4,4)/\pi^4\). At nonzero coupling the renormalized descendant has dimension \(\Delta_K+2>4\), shares the Konishi anomalous dimension, and is not conserved. Equation (1) fixes its weak-coupling normalization, rather than its exact interacting expression.

The free scalar, Weyl, and vector energy densities give

\[
\boxed{
\epsilon_\Sigma:=\langle\Sigma_{00}\rangle_0
=\epsilon_S+\frac12\epsilon_F-\epsilon_V
=\frac{\pi^2d_AT^4}{4}
=\frac12\epsilon_{\rm free}.}
\tag{13}
\]

Thus vacuum orthogonality does not make the thermal mean vanish. The local variation of the full free Konishi singlet current fixes the Lorentz normalization in (4): \(\mathscr D_qF_{{\rm total},\mu}=n^\nu\Sigma_{\mu\nu}\). Since \(V_{\rm tr}=3F_{\rm total}\), this agrees with \(\mathcal T^K\to\Sigma\).

The tensor coefficient in (8) then gives

\[
\boxed{
2G_{W,\Sigma}^E(\Omega,k)\big|_{\rm free}
=\frac{\epsilon_\Sigma[3k^2-\Omega^2-4i\Omega k]}
{9(\Omega^2+k^2)^2}.}
\tag{14}
\]

At \(k=0\), it is \(-\pi^2d_AT^4/(36\Omega^2)\). Adding the protected stress contribution yields the full dimension-four free coefficient

\[
2G_{W,\rm free}^E\big|_{\Delta_{\rm out}=4}
=\frac{(\epsilon_T+\epsilon_\Sigma)
[3k^2-\Omega^2-4i\Omega k]}
{9(\Omega^2+k^2)^2}.
\tag{15}
\]

The other free spin-two eigenoperator does not occur in this leading local-defect combination. At any interacting coupling, the Konishi contribution instead has the higher dimension \(\Delta_K+2\); (14)–(15) must not be extrapolated as fixed-coupling large-frequency formulas. This is another instance where the free limit and the ultraviolet limit do not commute term by term.

## Thermal source and Ward constraint

Choose the renormalized spin-two eigenoperator \(\mathcal T^K(\lambda)\), including its improvement and mixing prescription. A constant traceless tensor source defines

\[
S_E[s]=S_E[0]+\frac12\int d^4x\,
s^{\mu\nu}\mathcal T^K_{\mu\nu},
\qquad
\boxed{
2\frac{\partial f}{\partial s^{\mu\nu}}\bigg|_{s=0}
=\langle\mathcal T^K_{\mu\nu}\rangle,}
\tag{16}
\]

where \(f=-(T/V)\log Z\), with the same vacuum subtraction and local source counterterms. At the free point this is the relative sector-metric direction \((S,F,V)=(1,1/2,-1)\). Common metric variation has direction \((1,1,1)\) and inserts \(T\). Varying \(\lambda\) on the conformal line inserts an exactly marginal Lorentz scalar. Neither variation is the tensor-source derivative in (16).

The source dimension is \(2-\Delta_K\). The corresponding dimensionless source has linear RG eigenvalue \(\Delta_K-2\), distinct from the exactly marginal coupling direction. Thermal scaling and isotropy constrain

\[
\langle\mathcal T^K_{\mu\nu}\rangle
=b_T(\lambda)T^{\Delta_K+2}
\left(u_\mu u_\nu-\frac14\eta_{\mu\nu}\right),
\qquad
p_K=\frac13\epsilon_K,
\tag{17}
\]

but leave \(b_T\) undetermined. The pressure ratio follows from tracelessness and isotropy, not conservation or thermal supersymmetry.

There is an explicit interaction Ward constraint. At the order displayed in [Anselmi, equations (3)–(4)](https://arxiv.org/html/hep-th/9809192), the Konishi tensor divergence is

\[
\partial^\nu\Sigma_{\mu\nu}
=\frac32u_\mu-v_\mu-\frac12z_\mu,
\tag{18}
\]

where the paper defines the gauge/scalar/fermion force-exchange operators \(u,v,z\). A homogeneous expectation therefore obeys \(\langle3u_\mu/2-v_\mu-z_\mu/2\rangle=0\), with the renormalized completion required beyond that order. It constrains force exchange, not \(\epsilon_K\). Likewise a scalar field-rescaling virial identity constrains a redundant equation-of-motion direction; it does not generate the traceless relative metric source (16).

For completeness, a coupling derivative of the tensor one-point has the exact source form

\[
\partial_\lambda\langle\mathcal T^K_{\mu\nu}\rangle
=\langle\partial_\lambda\mathcal T^K_{\mu\nu}\rangle
-\int d^4x\,
\langle\mathcal T^K_{\mu\nu}(0)\,\partial_\lambda\mathcal L_E(x)\rangle_c,
\tag{19}
\]

with mixing and contact terms included in the chosen source scheme. The ordinary free energy \(f(T,\lambda,0)\) supplies neither this mixed response nor its tensor-source derivative. The scalar counterpart also requires matching to a renormalized long-multiplet insertion; the protected and Konishi mixtures of bare interaction operators are explicitly distinguished in [Eden–Jarczak–Sokatchev–Stanev, sections 2.3 and 3.3](https://arxiv.org/html/hep-th/0501077). The corresponding scalar source analysis is recorded in [Konishi source identity](konishi-source-identity.md).

The established inputs are the selected nonzero projections, their free matching normalization, the scalar zero-momentum contraction, and the independent source directions and Ward constraints. They do not determine the finite-coupling spin-two thermal coefficient or a bound on the long-multiplet remainder.
