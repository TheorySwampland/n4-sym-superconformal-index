# Scalar counterterm for the canonical Wilson candidate

The Wilson matrix $B=\gamma_4\gamma_5\gamma_6$ in [sym-reflection.md](sym-reflection.md) distinguishes two scalar triplets. The resulting onsite scalar potential has a larger symmetry-allowed parameter space than an $SO(6)$-invariant potential. For generic $SU(N)$ rank $N\geq4$, a convenient basis consists of two mass operators, one cubic operator, and twelve quartic operators. Spatial reflection positivity does not fix their coefficients: stability and tuning to the desired continuum theory remain separate requirements.

This is a classification of onsite scalar operators of engineering dimension at most four for the explicit canonical candidate. It is not a count of all independent continuum tunings; kinetic anisotropies, fermion masses, Yukawa couplings, field rescalings, and matching conditions are outside this note.

## Exact scalar symmetry

Write the six traceless Hermitian adjoint matrices as

\[
A_i=X^{i+3},\qquad C_i=X^{i+6},\qquad i=1,2,3.
\tag{1}
\]

The notation $C_i$ avoids confusing the second scalar triplet with the Wilson spin matrix $B$. Internal rotations within the $A$ triplet and within the $C$ triplet commute with $B$. The connected internal symmetry is therefore

\[
SO(3)_A\times SO(3)_C.
\tag{2}
\]

A generator mixing the two triplets does not commute with the Clifford three-form $B$, so the six-dimensional rotation symmetry cannot be imposed on counterterms merely because it holds in the target continuum theory.

There is also an exact discrete symmetry enlarging the action on the $C$ scalars. Choose $c\in\{7,8,9\}$ and define an anti-linear transformation on the Majorana algebra by

\[
\mathcal T_c(i)=-i,
\qquad\mathcal T_c(\chi)=\gamma_c\chi,
\qquad\mathcal T_c(X^c)=-X^c,
\qquad\mathcal T_c(X^I)=X^I\ (I\neq c).
\tag{3}
\]

It does not reflect a spatial coordinate. Because

\[
\gamma_c\gamma_j\gamma_c=-\gamma_j\quad(j=1,2,3),
\qquad\gamma_cB\gamma_c=-B,
\]

anti-linearity compensates the signs of the derivative and Wilson terms. For Yukawa matrices, $\gamma_c\gamma_I\gamma_c=-\gamma_I$ unless $I=c$, and the remaining case is compensated by $X^c\mapsto-X^c$. The scalar kinetic, gradient, mass, and commutator terms are invariant. Real adjoint gauge transport and the antiperiodic spatial seam signs are unchanged. Thus the bosonic action of the exact remnant includes

\[
SO(3)_A\times O(3)_C,
\tag{4}
\]

where an improper $C$ rotation may be implemented antiunitarily. A related unitary symmetry is full spatial inversion accompanied by $\chi\mapsto B\chi$: it leaves $A$ even and makes $C$ odd.

No corresponding improper $A$ symmetry follows at fixed Wilson coefficient. The matrix $B$ is the oriented volume form of the $A$ Clifford subspace. A unitary internal transformation preserving the Yukawa span and $B$ preserves this orientation. For an antiunitary transformation, the Wilson bilinear requires the spin image of $B$ to change sign; the Yukawa term simultaneously gives an extra minus sign to each transformed scalar. The determinant of the induced transformation on the three $A$ scalars is again positive. In particular, the analogue of (3) with $c\in\{4,5,6\}$ reverses the Wilson coefficient and is only a spurionic transformation, not a symmetry of the fixed-$B$, fixed-$r$ regulator.

This check rules out using an unproved $A\mapsto-A$ or full $O(6)$ symmetry to discard the cubic below.

## Mass and cubic operator

With traces over the fundamental color matrices, define

\[
Q_A=\sum_i\operatorname{Tr}A_i^2,
\qquad Q_C=\sum_i\operatorname{Tr}C_i^2.
\tag{5}
\]

The quadratic potential is

\[
V_2=m_A^2Q_A+m_C^2Q_C.
\tag{6}
\]

There is no invariant mixed mass: the two triplet indices belong to different rotation groups.

At degree three, $SO(3)_A$ admits its epsilon tensor. A nonzero Hermitian gauge-invariant cubic is

\[
\mathcal C_A=-i\sum_{ijk}\epsilon_{ijk}
\operatorname{Tr}\bigl(A_i[A_j,A_k]\bigr).
\tag{7}
\]

For Hermitian generators normalized by $\operatorname{Tr}T^aT^b=\delta^{ab}/2$, this is the real coordinate polynomial

\[
\mathcal C_A=\frac12\epsilon_{ijk}f^{abc}
A_i^aA_j^bA_k^c.
\tag{8}
\]

The symmetric color tensor cancels under the epsilon contraction. Double-trace cubic terms vanish because every scalar is traceless. Mixed-triplet cubics cannot be singlets under both groups. The analogous $\mathcal C_C$ changes sign under (3), so it is forbidden. Hence

\[
V_3=h_A\mathcal C_A
\tag{9}
\]

must be retained unless an additional exact symmetry is separately established.

The anti-linear spatial reflections of [sym-reflection.md](sym-reflection.md) leave every real scalar coordinate even. Equation (8) makes clear that $\mathcal C_A$ is even under those reflections. Treating only the explicit $-i$ in (7) as conjugated, while not conjugating its imaginary color trace, would give an erroneous prohibition.

There is also no elementary spin-trace selection rule excluding this operator from fermion loops: for distinct $A$ indices,

\[
\operatorname{tr}_{16}(B\gamma_4\gamma_5\gamma_6)
=\operatorname{tr}_{16}(B^2)=-16.
\tag{10}
\]

Equation (10) is a symmetry diagnostic, not a calculation of a nonzero renormalized cubic coefficient.

## Quartic basis

For either $Z=A$ or $Z=C$, define four pure-triplet operators:

\[
\begin{aligned}
S_{1,Z}&=\sum_{ij}\operatorname{Tr}(Z_i^2Z_j^2),&
S_{2,Z}&=\sum_{ij}\operatorname{Tr}(Z_iZ_jZ_iZ_j),\\
D_{1,Z}&=\left(\sum_i\operatorname{Tr}Z_i^2\right)^2,&
D_{2,Z}&=\sum_{ij}\left(\operatorname{Tr}Z_iZ_j\right)^2.
\end{aligned}
\tag{11}
\]

The four mixed operators are

\[
\begin{aligned}
S_{1,AC}&=\sum_{ij}\operatorname{Tr}(A_i^2C_j^2),&
S_{2,AC}&=\sum_{ij}\operatorname{Tr}(A_iC_jA_iC_j),\\
D_{1,AC}&=Q_AQ_C,&
D_{2,AC}&=\sum_{ij}\left(\operatorname{Tr}A_iC_j\right)^2.
\end{aligned}
\tag{12}
\]

All these quantities are real. The general onsite quartic potential is a real linear combination of the twelve operators in (11)–(12).

Completeness at this degree can be seen directly from the invariant tensors. Rank-four invariants of a single three-dimensional rotation group are products of two Kronecker deltas; a single epsilon tensor has the wrong rank. A mixed quartic singlet must have two $A$ and two $C$ factors, with the indices paired within each triplet. Color-conjugation invariants at degree four reduce to single traces of words or products of two quadratic traces, since terms containing a linear trace vanish. Cyclicity then leaves the adjacent and alternating single-trace words in each sector, and the two displayed double traces. Thus no further epsilon-type quartic or three-plus-one mixed invariant is omitted.

The twelve operators are independent for generic $N\geq4$. Lower rank permits trace identities. With the same symbols in any one of the pure or mixed sectors,

\[
\begin{array}{ll}
SU(2):&S_1=\tfrac12D_1,\qquad S_2=D_2-\tfrac12D_1,\\[2pt]
SU(3):&2S_1+S_2=\tfrac12D_1+D_2.
\end{array}
\tag{13}
\]

These follow by polarizing the low-rank trace identities for traceless matrices. In particular, the $SU(3)$ relation follows from $\operatorname{Tr}X^4=\tfrac12(\operatorname{Tr}X^2)^2$. The potential can always retain all twelve as a redundant spanning parametrization if a lower-rank reduction is unnecessary.

## Target potential and stability

Up to the chosen canonical normalization, the $\mathcal N=4$ quartic lies on the ray

\[
\begin{aligned}
V_{4,\mathrm{SYM}}
&=\lambda\left[
(S_{1,A}-S_{2,A})+(S_{1,C}-S_{2,C})
+2(S_{1,AC}-S_{2,AC})\right]\\
&=\lambda\left[
\sum_{i<j}\|[A_i,A_j]\|_{\mathrm{HS}}^2
+\sum_{i<j}\|[C_i,C_j]\|_{\mathrm{HS}}^2
+\sum_{ij}\|[A_i,C_j]\|_{\mathrm{HS}}^2\right],
\qquad\lambda>0.
\end{aligned}
\tag{14}
\]

All double-trace coefficients vanish at this target, $h_A=0$, and the two scalar masses coincide: zero in the flat massless target, or the common prescribed curvature mass before the flat limit. The coefficient $\lambda$ must also have its correct relation to the gauge and Yukawa couplings after canonical normalization; a scalar-potential symmetry classification alone does not establish that relation.

The signs required for stability are not signs required for spatial reflection positivity. Every real onsite invariant above contributes as $V_++\Theta(V_+)$, so the reflected-cone proof does not constrain its coefficient. It only requires that the total Hamiltonian and Gibbs trace remain well defined.

For example, $S_1,D_1,D_2$ are nonnegative in a pure sector, and $S_{1,AC},D_{1,AC},D_{2,AC}$ are nonnegative in the mixed sector, but the alternating $S_2$ operators can have either sign. The commutator combinations in (14) are nonnegative. They vanish on simultaneously commuting scalar matrices, so the SYM quartic sits on the boundary of the cone of stable quartic potentials. A deformation $-\epsilon Q_A^2$ with $\epsilon>0$ is unbounded below along a commuting $A$ ray, even with a positive quadratic mass and arbitrarily small $\epsilon$.

An onsite positive sextic such as

\[
c_6a^2(Q_A+Q_C)^3,\qquad c_6>0,
\tag{15}
\]

can stabilize a finite-cutoff exploration of otherwise unstable quartic directions without violating spatial reflection positivity. Its removal, the control of large scalar fields, and the behavior of lower-comparison constants as $a\to0$ need separate justification. The same distinction applies to a nonzero symmetry-allowed cubic: reflection positivity allows it, whereas a uniform massive stability estimate must be checked for the actual total potential.

## Relation to lattice literature

[Catterall and Giedt, Appendix A of *Real space renormalization group for twisted lattice $\mathcal N=4$ super Yang–Mills*](https://arxiv.org/html/1408.7067), list a conventional Wilson-fermion counterterm benchmark with a surviving $SO(4)$ subgroup and eight adjustable coefficients. Their list is not imported as the symmetry classification of the present canonical $B=\gamma_4\gamma_5\gamma_6$ Hamiltonian; the explicit transformations (2)–(4) and invariant tensors above are what constrain this candidate.

[Elliott, Giedt and Moore, *Lattice four-dimensional $\mathcal N=4$ SYM is practical*](https://arxiv.org/html/0806.0013), instead preserve $SU(4)_R$ using Ginsparg–Wilson fermions and auxiliary fields, thereby restricting the scalar counterterm space. They also discuss adding a cutoff-suppressed positive sextic while exploring quartic tuning. Those results motivate the separation between symmetry, stability, and matching, but do not prove that the present reflection-positive Wilson candidate reaches the desired strongly coupled continuum theory.
