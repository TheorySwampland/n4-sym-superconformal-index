# Spatial reflection for a canonical SYM regulator

There is an explicit massive canonical lattice model with the field content and classical interactions of four-dimensional $\mathcal N=4$ SYM for which the spatial chessboard hypothesis in [reflection-local-moment.md](reflection-local-moment.md) can be proved. The construction uses Wilson–Majorana fermions, compact $SU(N)$ links, and antiperiodic fermions in each spatial direction. A half-link extension implements the Gauss constraint without sacrificing reflection positivity.

This establishes a fixed-regulator result. The Wilson term breaks internal symmetry and supersymmetry, and the argument does not identify a tuned continuum limit or the prescribed sphere-to-flat state. Those are now concrete remaining identifications, rather than an unspecified fermionic reflection-positivity assumption.

The follow-up [counterterm analysis](sym-counterterm.md) classifies the candidate's onsite tuning space and finds a formally compatible one-loop stability direction at fixed-rank weak coupling. It does not establish the nonperturbative continuum trajectory or the strong 't Hooft sequence.

## Canonical candidate

Take a cubic spatial torus with even side lengths at least four; powers of two can be used for the repeated chessboard construction. At each vertex place six real adjoint scalar coordinates $X_x^I$, $I=4,\ldots,9$, and sixteen real adjoint Majorana components $\chi_x$. Put compact $SU(N)$ gauge coordinates on oriented links and impose the exact vertex Gauss constraints. Bosons and links are periodic. Fermions are antiperiodic around each spatial cycle.

Use nine real symmetric $16\times16$ Clifford matrices and the real antisymmetric matrix

\[
\{\gamma_a,\gamma_b\}=2\delta_{ab},
\qquad B=\gamma_4\gamma_5\gamma_6,
\qquad B^2=-I,
\qquad\{B,\gamma_j\}=0\quad(j=1,2,3).
\tag{1}
\]

This real Clifford convention comes from ten-dimensional Majorana–Weyl SYM; dimensional reduction leaves the four Majorana fermions of the four-dimensional theory. The convention and the Wilson calculation are detailed in [majorana-reflection.md](majorana-reflection.md).

The bosonic Hamiltonian contains scalar kinetic energy, a strictly positive scalar mass, positive covariant nearest-neighbor gradients, the nonnegative commutator quartic, positive electric Casimirs, and Wilson magnetic plaquettes:

\[
\begin{aligned}
H_B={}&\sum_xp_x^2+\mu^2\sum_x|X_x|^2
+\frac{c_s}{2}\sum_{\langle xy\rangle,I}|X_x^I-D(U_{xy})X_y^I|^2\\
&+g^2\sum_xV_{4}(X_x)
+\kappa_E\sum_e C_e
+c_m\sum_p[N-\operatorname{ReTr}U_p],
\end{aligned}
\tag{2}
\]

where $\mu^2,c_s,\kappa_E,c_m>0$, $D$ is the real adjoint representation, and $V_4$ is the usual positive sum of squared scalar commutators. The coefficients can include the conventional powers of lattice spacing needed for the classical continuum normalization.

Let $T_j$ be the real orthogonal adjoint covariant shift, including the antiperiodic fermionic seam. For lattice spacing $a$, define

\[
D_j=\frac{T_j-T_j^{\mathsf T}}{2a},
\qquad W_r=\frac r{2a}\sum_{j=1}^3(2I-T_j-T_j^{\mathsf T}),
\qquad0<r\leq1.
\]

For a real adjoint scalar $X$, denote its real antisymmetric adjoint action by $\mathcal A(X)$. With $\{\chi_A,\chi_B\}=2\delta_{AB}$, take

\[
H_F=\frac i4\chi^{\mathsf T}
\left[
\sum_{j=1}^3\gamma_jD_j+BW_r
+g\sum_{I=4}^9\gamma_I\mathcal A(X^I)
\right]\chi.
\tag{3}
\]

The matrix inside brackets is real antisymmetric, so (3) is Hermitian. Its small-momentum kinetic and Yukawa terms are the canonical dimensional-reduction terms. The Wilson contribution vanishes as $O(a)$ at fixed physical momentum and removes the free spatial doublers. An onsite mass proportional to $i\chi^{\mathsf T}B\chi$ can also be added without changing the reflection argument.

The Gibbs state is the ordinary physical trace

\[
\langle A\rangle_{\beta,\mathrm{phys}}
=\frac{\operatorname{Tr}_{\mathrm{phys}}(e^{-\beta(H_B+H_F)}A)}
{\operatorname{Tr}_{\mathrm{phys}}e^{-\beta(H_B+H_F)}}.
\tag{4}
\]

No fermion-parity insertion appears. The spatial spin structure does not change the usual thermal antiperiodicity in an imaginary-time representation of (4).

## Onsite Yukawa reflection

For a between-site reflection $\vartheta_n$ normal to spatial direction $n$, define the anti-linear algebra reflection on matter by

\[
\Theta_n(i)=-i,
\qquad\Theta_n(X_x^I)=X_{\vartheta_nx}^I,
\qquad\Theta_n(\chi_x)=\gamma_n\chi_{\vartheta_nx}.
\tag{5}
\]

It is multiplicative, preserves adjoints, and squares to the identity. Since the color adjoint action is real and commutes with spin matrices,

\[
\begin{aligned}
\Theta_n\!\left(i\chi_x^{\mathsf T}\gamma_I\mathcal A(X_x^I)\chi_x\right)
&=-i\chi_{\vartheta_nx}^{\mathsf T}
\gamma_n\gamma_I\gamma_n\mathcal A(X_{\vartheta_nx}^I)
\chi_{\vartheta_nx}\\
&=i\chi_{\vartheta_nx}^{\mathsf T}
\gamma_I\mathcal A(X_{\vartheta_nx}^I)\chi_{\vartheta_nx}.
\end{aligned}
\tag{6}
\]

Thus all six Yukawa terms are reflected copies of the onsite terms on the other half. They introduce no crossing interaction and require no simultaneous diagonalization. The same calculation with $B$ proves reflection invariance of the onsite Wilson contribution. Normal derivative reversal and the Clifford signs give reflection invariance of the remaining hopping terms.

The scalar potential in (2) is real and invariant under (5). Scalar momenta change sign under the anti-linear reflection, leaving their squares invariant. The compact gauge reflection reverses normal link orientations and reflects tangential links, as in [gauge-reflection.md](gauge-reflection.md).

## Crossing interaction and the spatial seam

First suppress the color transport on a normal crossing bond. The near interface has

\[
H_{\mathrm{near}}
=i\kappa_a\,\Theta_n(\chi_+)^{\mathsf T}
(I-r\gamma_nB)\chi_+,
\qquad\kappa_a=\frac1{4a}.
\tag{7}
\]

The matrix $S_n=\gamma_nB$ is real symmetric and $S_n^2=I$. In the Majorana reflected product with twist $\zeta=-i$, the coefficient of $-H_{\mathrm{near}}$ is

\[
J_{\mathrm{near}}=\kappa_a(I-rS_n)\geq0.
\tag{8}
\]

The second interface of the torus has the opposite bond orientation. With spatial fermion seam $\eta_n=\pm1$, its coefficient is

\[
J_{\mathrm{far}}=-\eta_n\kappa_a(I+rS_n).
\tag{9}
\]

Antiperiodicity, $\eta_n=-1$, makes both matrices positive semidefinite. Periodic spatial fermions give a negative coefficient at the far interface for this reflection. The precise scope of that failure is stated in [majorana-reflection.md](majorana-reflection.md): it is not a proof that every possible reflection or every purely scalar positivity statement fails with periodic spin structure.

These are the cross-plane signs of the Gibbs-trace criterion in [Jaffe–Janssens, Theorems 4.2–4.4](https://arxiv.org/html/1506.04197v2#S4). The calculation is directly canonical and does not infer a continuous-time Hamiltonian from a finite-time Wilson transfer operator with an unbounded scalar-dependent mass.

For a different reflection plane, a local fermion sign transformation moves the seam to the corresponding far interface. It leaves all onsite even terms, gauge constraints, and scalar observables unchanged. Pulling back the reflection therefore proves the same geometric reflection inequality on the scalar algebra for every required plane. Perpendicular spin reflections differ in order by fermion parity, which acts trivially on this algebra.

## Compact gauge and physical state

For each crossing link use the exact half-link replacement

\[
U=U_-U_+,
\qquad
\kappa_E C_U\longleftrightarrow\frac{\kappa_E}{2}(C_-+C_+)
\tag{10}
\]

on the midpoint-invariant subspace. The map $f(U)\mapsto f(U_-U_+)$ is an isometry onto that subspace. This replacement preserves the electric kinetic operator and the physical thermal trace exactly; it is not a gauge fixing that discards electric terms.

Transport the plus-side matter to the midpoint:

\[
\widetilde X_+=D(U_+)X_+,
\qquad\widetilde\chi_+=D(U_+)\chi_+.
\tag{11}
\]

Their reflected minus copies contain $D(U_-^{-1})$. Real orthogonal color transport commutes with the Clifford matrices, so replacing $\chi_+$ in (7) by $\widetilde\chi_+$ restores the original gauge-covariant hopping while preserving (8) and (9). The scalar gradient similarly gives a negative crossing sum $-c_s\sum_a\Theta(\widetilde X_+^a)\widetilde X_+^a$. A crossing Wilson plaquette is a positive sum of reflected products of half-path matrix entries. All split electric Casimirs belong to individual halves.

Consequently the extended Hamiltonian has the form

\[
H_{\mathrm{ext}}
=H_++\Theta(H_+)-\sum_\alpha\Theta(C_\alpha)\circ C_\alpha,
\tag{12}
\]

with positive coefficients absorbed into the $C_\alpha$. The factors can be even or odd; the twist only affects pairs of odd fermion factors. The reflected-square cone is closed under the products appearing in the Trotter expansion, so (12) gives reflection positivity of the unprojected extended Gibbs functional.

The Gauss projectors preserve this inequality. For the midpoint of a crossing link,

\[
P_{\mathrm{mid}}=\int_{SU(N)}dh\,
\Theta(R_+(h))R_+(h),
\tag{13}
\]

while the original vertex projector factors as $\Theta(P_+)P_+$. The group operators are fermion-even. The spin reflection commutes with the real adjoint color action, so it intertwines the reflected gauge representations, including their canonical fermion lifts. Inserting (13) and the vertex factors into a reflected square leaves a positive integral of reflected squares. The resulting projected extended trace equals (4). The exact identities, including half-link orientation, appear in [gauge-reflection.md](gauge-reflection.md).

For the operator-domain step, restrict each scalar vector to a gauge-invariant ball with Dirichlet boundary conditions. Crossing scalar multipliers and Yukawa terms are then bounded; compact-group and scalar heat operators supply the trace-class half factors in the Trotter proof. Increasing the balls removes this restriction. The common massive stability comparison yields trace convergence at each finite volume. This gives the reflection inequality first for bounded scalar insertions and then, by positive truncation, for the exponential insertions used below.

## Fixed-regulator consequence

For the canonical candidate (2)–(3), with $\mu>0$, $0<r\leq1$, positive bosonic coefficients, exact Gauss projection, and antiperiodic fermions in all three spatial directions, the physical Gibbs state satisfies spatial reflection positivity on its gauge-invariant scalar algebra. Since

\[
Q_x=\sum_{I=4}^9|X_x^I|^2
\]

is carried to $Q_{\vartheta x}$ under every reflection, the scalar chessboard estimate gives

\[
\left\langle e^{tQ_x}\right\rangle_{\beta,\mathrm{phys}}
\leq
\left\langle e^{t\sum_yQ_y}\right\rangle_{\beta,\mathrm{phys}}^{1/|\Lambda|}.
\tag{14}
\]

The proof of (14) uses only bounded scalar functions before the truncation limit. The standard algebraic chessboard argument therefore applies to the scalar restriction of the physical state, without requiring a tensor-product factorization of the physical Hilbert space itself.

Combining (14) with [reflection-local-moment.md](reflection-local-moment.md) proves a volume-uniform local sixth-moment bound for this candidate, including its noncommuting Yukawa interaction, positive commutator quartic, dynamical compact gauge links, and Gauss projection. At fixed mass and lattice spacing the constants are rank-polynomial under the coefficient scaling already used there. The local fermion dimension is $2^{8(N^2-1)}$, whose logarithm is polynomial.

## Remaining relation to problem 117

The construction supplies an ordinary thermal lattice Hamiltonian with the correct classical SYM fields and interactions. It is not an exact supersymmetric lattice formulation. In particular, $B$ selects internal directions; restoring the complete continuum symmetry requires counterterm tuning and a continuum identification. [Elliott, Giedt and Moore](https://arxiv.org/html/0806.0013) explain the tuning problem and use Ginsparg–Wilson fermions to retain more internal symmetry. Their different regulator does not inherit the present canonical proof merely because its field content agrees.

The allowed counterterms must be tracked in both estimates: onsite reflection-invariant terms preserve the decomposition (12), but their stability constants need not remain uniform; changes to crossing couplings must retain the positive matrices. This note has not established a tuned trajectory with all those properties.

Finally, no identification has been proved between local limits of these antiperiodic spatial tori and the R-symmetry-preserving sphere-to-flat Gibbs state in problem 117. The mass removal, ultraviolet normalization of the chiral composite, and analytic-continuation estimate remain separate requirements. Thus the result closes the spatial-reflection and Gauss algebra for a concrete massive regulator, while leaving the requested finite-rank SYM bounce proposition unresolved.
