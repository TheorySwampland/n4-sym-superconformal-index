# Fermion counterterm and reflection cone

This note classifies the relevant and marginal fermion bilinears for the continuous-time Wilson candidate in [majorana-reflection.md](majorana-reflection.md). With its actual internal rotation, parity, and time-reversal symmetries, the onsite basis consists of one real mass and two real Yukawa couplings. Those tunings preserve the spatial reflection argument. The marginal spatial kinetic coefficient changes the cross-plane cone through $v\geq|r|$. This is a fermion classification; it does not count scalar counterterms or establish a tuned continuum limit.

## Exact symmetry of the candidate

Use real symmetric $\gamma_a$, $a=1,\ldots,9$, with $\{\gamma_a,\gamma_b\}=2\delta_{ab}$. Define the three volume matrices

\[
A_s=\gamma_1\gamma_2\gamma_3,
\qquad B=\gamma_4\gamma_5\gamma_6,
\qquad C=\gamma_7\gamma_8\gamma_9.
\tag{1}
\]

Choose orientation so $A_sBC=I$. They are real antisymmetric, square to $-I$, and pairwise anticommute. The scalar triplets are $X_A=(X_4,X_5,X_6)$ and $X_C=(X_7,X_8,X_9)$. The connected internal symmetry preserving the Wilson matrix $B$ is $Spin(3)_A\times Spin(3)_C$, acting on these two triplets separately.

Besides proper spatial rotations, or the cubic subgroup relevant at finite spacing, the real Wilson candidate has the following transformations:

\[
\begin{array}{c|ccc}
&\chi_x&X_A(x)&X_C(x)\\ \hline
P_B\ \text{unitary}&B\chi_{-x}&X_A(-x)&-X_C(-x)\\
T_C\ \text{antiunitary}&C\chi_x&X_A(x)&-X_C(x)
\end{array}
\tag{2}
\]

The antiunitary map conjugates $i$. Both transformations preserve the canonical kinetic, Yukawa, and $B$-Wilson terms. Their squares act as fermion parity on an individual Majorana; this is compatible with their ordinary involutive action on even observables. Together with spatial rotations they imply the anti-linear reflection

\[
\Theta_n\chi_x=\gamma_n\chi_{\vartheta_nx},
\qquad
\Theta_n X_I(x)=X_I(\vartheta_nx)
\tag{3}
\]

used for reflection positivity. Boundary seams transform with the spatial antiperiodic convention described in the earlier note.

These symmetries do not exchange $X_A$ and $X_C$. They therefore do not justify importing an enlarged scalar symmetry from a different Wilson discretization. In particular, a real component potential proportional to $\epsilon_{IJK}f^{abc}X_I^aX_J^bX_K^c$, with $I,J,K\in\{4,5,6\}$, is compatible with (2)–(3). No claim about a total number of tunings is made here.

## Completeness of the spin-matrix basis

The real sixteen-component spinor restricts to the product of three spin-$1/2$ representations under the spatial and two internal $Spin(3)$ groups, with its real structure retained. Equivalently, a direct Clifford-blade decomposition gives the rotation-invariant real matrix space

\[
\operatorname{span}_{\mathbb R}\{I,A_s,B,C\}.
\tag{4}
\]

The matrix space transforming as a vector in one chosen triplet and as a scalar in the other two is

\[
\operatorname{span}_{\mathbb R}
\{\gamma_a,\gamma_aA_s,\gamma_aB,\gamma_aC\}.
\tag{5}
\]

One way to verify completeness is to represent the real $16\times16$ matrix algebra by Clifford blades of degrees zero through four. In each triplet, scalar and vector contractions use $\delta$ and $\epsilon$; the relation $A_sBC=I$ removes duplicate higher-degree representatives. The same scalar/vector decomposition applies under the spatial cubic rotation group, so no additional dimension-three or dimension-four bilinear appears merely from replacing proper spatial rotations by that subgroup.

For $SU(N)$, the invariant color tensor for a mass or kinetic bilinear is $\delta^{ab}$. At one scalar and two fermions the possible rank-three tensors are $f^{abc}$ and, for $N\geq3$, $d^{abc}$. Majorana antisymmetry requires a symmetric spin matrix for the $f$ contraction and an antisymmetric spin matrix for the $d$ contraction. These conditions are included below; a $d$ coupling is not discarded by assuming charge conjugation.

## Onsite mass

A nonconstant Hermitian quadratic onsite term has the form $i\chi^{\mathsf T}M\chi$ with real antisymmetric $M$. Equation (4) leaves $M=A_s,B,C$. The transformation signs of the complete operator are

| Spin matrix | $P_B$ | $T_C$ | $\Theta_n$ |
|---|---|---|---|
| $A_s$ | $-$ | $+$ | $-$ |
| $B$ | $+$ | $+$ | $+$ |
| $C$ | $-$ | $-$ | $+$ |

Thus the full remnant symmetry allows only

\[
H_m=i m\sum_{x,a}\chi_{x,a}^{\mathsf T}B\chi_{x,a},
\qquad m\in\mathbb R,
\tag{6}
\]

up to an inessential normalization factor. If only the anti-linear reflection (3) were imposed, the $C$ mass would also be allowed. It is the separate parity symmetry in (2), not reflection positivity alone, that excludes it.

## Onsite Yukawa coupling

For a fixed scalar component $I$ in the $A$ triplet, the spin matrices in (5) split into three symmetric matrices $\gamma_I$, $\gamma_IA_s$, $\gamma_IC$ and one antisymmetric matrix $\gamma_IB$. For $I$ in the $C$ triplet, the symmetric matrices are $\gamma_I$, $\gamma_IA_s$, $\gamma_IB$, while $\gamma_IC$ is antisymmetric.

The complete scalar–fermion operator has the following signs. Each row is summed over the indicated scalar triplet and contracted with the specified color tensor.

| Scalar triplet | Spin matrix | Color tensor | $P_B$ | $T_C$ | $\Theta_n$ |
|---|---|---|---|---|---|
| $A$ | $\gamma_I$ | $f$ | $+$ | $+$ | $+$ |
| $A$ | $\gamma_IA_s$ | $f$ | $-$ | $-$ | $+$ |
| $A$ | $\gamma_IC$ | $f$ | $-$ | $+$ | $-$ |
| $A$ | $\gamma_IB$ | $d$ | $+$ | $-$ | $-$ |
| $C$ | $\gamma_I$ | $f$ | $+$ | $+$ | $+$ |
| $C$ | $\gamma_IA_s$ | $f$ | $-$ | $-$ | $+$ |
| $C$ | $\gamma_IB$ | $f$ | $+$ | $-$ | $-$ |
| $C$ | $\gamma_IC$ | $d$ | $-$ | $+$ | $-$ |

The surviving two-parameter family is therefore

\[
\begin{aligned}
H_Y={}&iy_A\sum_x\sum_{I=4}^6
f^{abc}X_{x,I}^a\chi_{x,b}^{\mathsf T}\gamma_I\chi_{x,c}\\
&+iy_C\sum_x\sum_{I=7}^9
f^{abc}X_{x,I}^a\chi_{x,b}^{\mathsf T}\gamma_I\chi_{x,c},
\qquad y_A,y_C\in\mathbb R.
\end{aligned}
\tag{7}
\]

Signs and numerical factors can be absorbed into the definitions of $y_A,y_C$. The target SYM relation is equality of the two normalized triplet couplings to the common gauge/Yukawa coupling. Symmetry of the regulator alone does not impose that relation.

Equations (6)–(7) are onsite and reflection covariant for every real coefficient. In a decomposition $H=H_-+\Theta_n(H_-)+H_0$, they alter the half-Hamiltonians and leave the cross-plane coefficient matrix unchanged. Thus tuning their coefficients does not itself endanger the fermionic reflection cone. At fixed cutoff their effect on the local stability estimate is through the bounded fermion mass and the scalar-linear Yukawa norm. This does not give bounds uniform in a continuum tuning where the bare mass can diverge.

## Marginal crossing term

For a spatial derivative bilinear, the derivative is antisymmetric in lattice position. The spin matrix must therefore be symmetric. Equation (5), now with spatial $j=1,2,3$, permits $\gamma_j$, $\gamma_jB$, and $\gamma_jC$ before discrete symmetries. The remaining candidate $\gamma_jA_s$ is antisymmetric and gives no such Majorana kinetic term.

| Spin matrix multiplying $D_j$ | $P_B$ | $T_C$ | $\Theta_n$ |
|---|---|---|---|
| $\gamma_j$ | $+$ | $+$ | $+$ |
| $\gamma_jB$ | $+$ | $-$ | $-$ |
| $\gamma_jC$ | $-$ | $+$ | $-$ |

Only a common spatial coefficient survives,

\[
M_{m kin}=v\sum_{j=1}^3\gamma_jD_j.
\tag{8}
\]

Gauge invariance ties the connection part to the derivative in $D_j$; it does not permit a separate unaccompanied gauge-field bilinear. The time-derivative coefficient is a common wavefunction factor, since the only symmetric scalar matrix in (4) is $I$. It can be normalized when positive. A continuous-time regulator can have an independent spatial velocity $v$ relative to that normalization, unlike an isotropic Euclidean discretization.

For the nearest-neighbor Wilson realization, the reflected hopping matrices become

\[
J_{\rm near}=\kappa(vI-r\gamma_nB),
\qquad
J_{\rm far}=\kappa(vI+r\gamma_nB)
\tag{9}
\]

with antiperiodic spatial fermions. Their eigenvalues are $\kappa(v\pm r)$. Hence

\[
\boxed{J_{\rm near},J_{\rm far}\geq0
\quad\Longleftrightarrow\quad v\geq|r|.}
\tag{10}
\]

The target value $v=1$ is compatible with any fixed $0<|r|<1$, leaving room inside the cone. Symmetry does not prove that a desired nonperturbative tuning trajectory stays there. If velocities differ by direction because cubic symmetry is relaxed, the corresponding condition is $v_j\geq|r_j|$ in each direction.

A scalar-dependent hopping term expanded as a covariant derivative has dimension at least five; a Pauli term with a field strength also has dimension five. Four-fermion terms begin at dimension six. They are not additional relevant or marginal crossing operators. However, irrelevant lattice operators can affect reflection positivity at finite spacing: the $B$-Wilson term itself demonstrates this. Equation (10) concerns the stated nearest-neighbor realization, not every lattice discretization with the same continuum symbol.

## Comparison with the Wilson literature

[Catterall–Giedt, Appendix A, Eq. (29)](https://arxiv.org/html/1408.7067#A1) write a Wilson effective action with residual internal $SO(4)$, one real Weyl-fermion mass, and two real Yukawa terms,

\[
y_1\lambda_i[\phi_{ij},\lambda_j]
+y_2\epsilon_{ijkl}\lambda_i[\phi_{jk},\lambda_l]
+\mathrm{h.c.}
\]

With $(*\phi)_{ij}=\epsilon_{ijkl}\phi_{kl}/2$, these correspond to independent self-dual and anti-self-dual triplet couplings $y_\pm=y_1\pm2y_2$. This supplies a direct Wilson-literature counterpart of (6)–(7). Their appendix does not establish the reflection cone (10), analyze this continuous-time Wilson matrix, or justify importing its total eight-parameter count into a regulator with only the exact symmetries specified here.

The onsite sign tables and the kinetic cone are direct Clifford calculations for the present candidate. They show that the required fermion mass and triplet-Yukawa tunings can be carried out within the reflection-symmetric onsite family. They leave the scalar counterterm problem, the existence of a suitable tuning trajectory, and its uniform relation to continuum SYM unresolved.
