# Derived critical function and the DT comparison

Date: 2026-10-28. Sixth analytic batch. Status: exact algebraic identification and finite-grade obstructions, awaiting independent review. The unit entry was read in full. No numerical calculation, report edit, or commit was performed. This note proves no new entropy bound for the macroscopic collision kernel.

The zero-derivative complex is the coherent-function complex of a derived critical quotient with potential \(\operatorname{Tr}X_1[X_2,X_3]\). The complete physical complex additionally includes every double-jet mode and the positive-mode gauge ghosts. These are precise useful identifications with derived geometry, but neither is the vanishing-cycle cohomology entering the ordinary critical CoHA. Two explicit coefficient tests prevent transferring DT purity or a zero-derivative formula to the original index without an additional theorem.

## Zero-mode function complex

Write \(D=x_1x_2x_3\), \(\mathfrak g=\mathfrak{sl}_N\), and \(G=SL_N\). Retain only the \(r=s=0\) generators of the [exact CE complex](signed-cohomology-complex.md). Regrade a generator associated with \(\theta_I\) by

\[
h=1-|I|.
\tag{1}
\]

The resulting generator and weight table is

| Generator | Multiplicity | Degree \(h\) | Parity | Weight |
| --- | --- | --- | --- | --- |
| \(X_i\) | Three copies of \(\mathfrak g^\vee\) | \(0\) | Even | \(x_i\) |
| \(\Psi_i\) | Three copies of \(\mathfrak g^\vee\) | \(-1\) | Odd | \(D/x_i\) |
| \(F\) | One copy of \(\mathfrak g^\vee\) | \(-2\) | Even | \(D\) |

Signs of the \(\Psi_i\) can be chosen so that the differential is

\[
dX_i=0,\qquad
d\Psi_1=[X_2,X_3],\quad
d\Psi_2=[X_3,X_1],\quad
d\Psi_3=[X_1,X_2],\qquad
dF=\sum_{i=1}^3[X_i,\Psi_i].
\tag{2}
\]

The Jacobi identity gives \(d^2F=0\). Each other square is immediate. Matrix commutators in (2) lie in \(\mathfrak g\), so the traceless condition is preserved.

Let

\[
W(X_1,X_2,X_3)=\operatorname{Tr}X_1[X_2,X_3],
\qquad
\mathcal X_N=[\mathfrak g^3/G].
\tag{3}
\]

The trace pairing identifies the three derivatives of \(W\) with the three right sides of \(d\Psi_i\). The infinitesimal conjugation action has moment map \(\sum_i[X_i,\Psi_i]\), which is the right side of \(dF\). Consequently the explicit affine model of \(\mathrm{dCrit}(W:\mathcal X_N\to\mathbb A^1)\), followed by \(G\)-invariants, is exactly

\[
C_N^{(0)}
=
\left(
\mathbb C[X_i,F]\otimes\Lambda(\Psi_i),d
\right)^G.
\tag{4}
\]

Reductivity makes ordinary invariant sections compute derived invariant sections in every finite physical grade. The quotient-stack critical-locus construction used in (4) is described in [Benini–Safronov–Schenkel, arXiv:2104.14886v3, Sections 4–5](https://arxiv.org/html/2104.14886v3#S4). Equations (1)–(4) are also a direct coefficient-by-coefficient derivation, so no conjecture about the cohomology of the critical locus is needed.

Equivalently, (2) is the matrix representation model of the three-loop Ginzburg differential for the potential \(X_1[X_2,X_3]\), with the trace parts removed. The relation between Ginzburg representation stacks and derived critical geometry is treated in [Bozec–Calaque–Scherotzke, arXiv:2006.01069v3, Sections 5.3.2 and 6](https://arxiv.org/html/2006.01069v3#S5.SS3.SSS2). The present statement concerns the displayed dg algebra, not a claimed equality with a numerical DT invariant.

Taking its signed character gives

\[
\operatorname{sch}C_N^{(0)}
=
\int_{SU(N)}dU\,
\operatorname{PE}\!\left[
\left(\sum_i x_i-\sum_{i<j}x_ix_j+D\right)
\chi_{\rm adj}(U)
\right].
\tag{5}
\]

Here \(\operatorname{PE}\) has the usual signed-alphabet meaning. The even \(F\) is necessary. Dropping it replaces the derived quotient critical locus by a different complex.

## Full double-jet quotient

The entire original complex has an equally explicit geometric model. Introduce formal matrix series

\[
\begin{aligned}
c(z_+,z_-)&=\sum_{r+s>0}c_{r,s}z_+^rz_-^s,\\
X_i(z_+,z_-)&=\sum_{r,s\ge0}X_{i;r,s}z_+^rz_-^s,\\
\Psi_i(z_+,z_-)&=\sum_{r,s\ge0}\Psi_{i;r,s}z_+^rz_-^s,\\
F(z_+,z_-)&=\sum_{r,s\ge0}F_{r,s}z_+^rz_-^s.
\end{aligned}
\tag{6}
\]

The ghost \(c\) has degree \(h=1\); the other degrees are those in the table. Give a mode \((r,s)\) the additional weight \(p^rq^s\). With consistent graded-bracket conventions, the differential is the coefficient expansion of

\[
\begin{aligned}
dc&=\tfrac12[c,c],\\
dX_i&=[c,X_i],\\
d\Psi_i&=[c,\Psi_i]+[X_j,X_k],\\
dF&=[c,F]+\sum_i[X_i,\Psi_i],
\end{aligned}
\tag{7}
\]

where \((i,j,k)\) is cyclic. The sign of \(c\) can be reversed together with the CE convention; this changes no character or conclusion.

For a finite jet order, (7) is the BRST model of the jet of the affine critical model in (4), divided by the based jet gauge group, and then by the constant group \(G\). The based gauge group is unipotent; its Lie-algebra CE model gives the ghost coefficients \(c_{r,s}\). Passing to the restricted union of finite jet orders gives precisely

\[
\boxed{
C_N
=
\left[
\text{double-jet critical-function algebra
with based-gauge CE ghosts}
\right]^G.}
\tag{8}
\]

Equation (8) is an equality of the displayed coefficient dg algebras. It does not require identifying an unrestricted mapping stack over arbitrary base schemes.

The original positive grading assigns weight \(2\) to each scalar and \(3\) to each derivative direction. At physical grade \(j\), only modes with \(r+s\le j/3\) can occur. Thus the union defining (8) stabilizes coefficientwise, and subsequently imposing \(pq=D\) is legitimate. All original finite-charge pieces and the physical signs survive. In contrast, replacing (8) by (4) is a genuine truncation; it is not dimensional reduction.

## Exact derivative omission test

The first useful test already lies in the original four-charge grading. Let

\[
a^\circ=(1,1,1,0),\qquad X^{a^\circ}=D=pq.
\tag{9}
\]

Before quotienting the five bookkeeping weights, a monomial mapping to \(a^\circ\) has

\[
b_1+s=b_2+s=b_3+s=1,\qquad r=s,
\qquad b_i,r,s\ge0.
\tag{10}
\]

There are exactly two possibilities: \(r=s=0\), \(b_1=b_2=b_3=1\); or \(r=s=1\), \(b_1=b_2=b_3=0\).

The first is the zero-mode contribution. The second contains only the pure-current ghost letters. The individual \(c_{1,1}\) is adjoint and has no invariant linear form. The product of the two distinct odd letters \(c_{1,0}\) and \(c_{0,1}\) has one gauge invariant, given by the nondegenerate invariant bilinear form on \(\mathfrak g\). Its total parity is even. There are no other monomials allowed by (10). Therefore, for every \(N\ge2\),

\[
\boxed{
[D]\,\mathcal I_N
-
[D]\,\operatorname{sch}C_N^{(0)}
=1.}
\tag{11}
\]

The zero-mode coefficient itself is elementary. The three distinct scalars contribute
\(\dim(\mathfrak g^{\otimes3})^G\); the three scalar–\(\Psi_i\) pairs contribute \(-3\); the linear \(F\) has no invariant trace. For \(\mathfrak{sl}_2\), the invariant cubic tensor is the antisymmetric bracket tensor. For \(\mathfrak{sl}_N\), \(N\ge3\), the symmetric cubic trace supplies one additional tensor. Hence

\[
\begin{array}{c|cc}
&[D]\operatorname{sch}C_N^{(0)}&c_N(1,1,1,0)\\ \hline
N=2&-2&-1\\
N\ge3&-1&0.
\end{array}
\tag{12}
\]

This is not an asymptotic counterexample. It proves that a zero-mode derived-critical formula cannot be inserted for the original index even after the exact physical relation is imposed. The missing derivative-current sector already changes a fixed finite coefficient.

## Vanishing-cycle mismatch

Ordinary critical CoHA uses equivariant compactly supported vanishing-cycle cohomology, with a conventional shift and dual:

\[
\mathcal H_{Q,W,N}
\sim
H_{c,GL_N}\!\left(
\mathfrak{gl}_N^3,\varphi_{\operatorname{Tr}W}\mathbb Q
\right)^\vee.
\tag{13}
\]

Its definition and its dimensional-reduction theorem are given in [Davison, arXiv:1311.7172v5, Section 3 and Appendix A](https://arxiv.org/html/1311.7172v5#S3). Those statements concern constructible sheaves and their cohomology. They do not identify (13) with the coherent-function cohomology of (4), or with the double-jet function algebra (8).

There is a direct flavor-character obstruction to that identification. Let

\[
T_0=\{(t_1,t_2,t_3)\in(\mathbb C^\times)^3:t_1t_2t_3=1\}.
\tag{14}
\]

This connected torus preserves \(W\). Its natural action on ordinary vanishing-cycle cohomology is trivial: a path in \(T_0\) from the identity to a given element gives an isotopy over the same potential, and hence the same action on the cohomology of every Milnor fiber and on the resulting global cohomology. The same statement holds after finite-dimensional gauge-equivariant approximation. The flavor torus can be added to a Borel-equivariant theory, but its equivariant parameters are Chern classes; they are not the character weights of coordinate functions.

In contrast, in the actual \(SU(N)\) complex at physical grade four,

\[
\boxed{
H(C_N)_{j=4}
\cong
\operatorname{Sym}^2(\mathbb C^3)
\quad\text{as a flavor representation},\qquad N\ge2.}
\tag{15}
\]

Indeed, its six classes are the invariant quadratic scalar traces
\(\operatorname{Tr}X_iX_j\), \(i\le j\). All are closed. The only potential boundary generators at this grade are linear \(\Psi_i\), whose traces vanish in \(\mathfrak{sl}_N\). Derivatives have grade at least three and no invariant linear adjoint letter, so they add nothing. The six weights \(x_i x_j\) are nontrivial characters of \(T_0\).

Equations (14)–(15) rule out equality as flavor-character-graded vector spaces with the ordinary critical-cohomology object (13), even before derivative omission is considered. Therefore DT purity cannot be read as a parity theorem for the original four-charge coefficient spaces. This obstruction is specifically to that direct identification; it does not rule out a new transform involving coherent or equivariant \(K\)-theoretic data.

## Framing and the coherent denominator

Equivariant \(K\)-theory retains representation characters, so it avoids the particular topological-character obstruction above. Nevertheless, the usual framed stable DT object is still not (4). This is visible in rank one before imposing the traceless restriction.

For \(\mathfrak{gl}_1\), every commutator in (2) vanishes. The exact unframed derived-critical function character is

\[
Z^{\rm unfr}_{1}
=
\frac{(1-x_1x_2)(1-x_1x_3)(1-x_2x_3)}
{(1-x_1)(1-x_2)(1-x_3)(1-D)}.
\tag{16}
\]

The denominator \(1-D\) is the even degree-\(-2\) generator dual to the stabilizer direction. A nonzero cyclic framing removes the rank-one stabilizer. The resulting critical quotient is the derived critical locus of the zero function on \(\mathbb A^3\), whose unsymmetrized virtual structure-sheaf character is

\[
Z^{\rm framed}_{1}
=
\frac{(1-x_1x_2)(1-x_1x_3)(1-x_2x_3)}
{(1-x_1)(1-x_2)(1-x_3)}.
\tag{17}
\]

Consequently,

\[
\boxed{Z^{\rm unfr}_{1}=(1-D)^{-1}Z^{\rm framed}_{1}.}
\tag{18}
\]

This calculation follows directly from the two displayed critical-function complexes and does not assume a DT normalization. A square-root determinant twist only multiplies a character by a monomial; it cannot remove the denominator in (18).

The original \(SU(N)\) complex removes the full central \(\mathfrak{gl}_1\) coefficient complex, because
\(\mathfrak{gl}_N=\mathfrak{sl}_N\oplus\mathbb C\) is a direct sum of Lie algebras. That removal is already included in (4) and (8). It is not the same operation as imposing a cyclic framing at each rank: framing changes the nonabelian quotient and its unstable locus as well. In particular, enhanced stabilizers along macroscopic collision loci are part of the retained problem. No wall-crossing formula that restores their complete coherent double-jet contribution has been established here.

## Consequence for the collision route

The [small-collision theorem](torsion-collision-entropy.md) identifies the actual retained subspace as
\(\Gamma_{Z_{N,>M}}H(C_N)\). Equations (4) and (8) supply a derived-geometric model of its ambient complex. They do not identify that supported coherent cohomology with a DT BPS sheaf or a framed stable partition function.

A useful DT transfer would need a character-preserving comparison for the restricted double-jet algebra (8), including the based-gauge ghosts, the unframed stabilizer directions, the original \(SU(N)\) quotient, and the complete wall-crossing or unstable-locus term. It would also need a bound after imposing \(pq=D\), in the original positive physical completion. Ordinary critical-CoHA purity, finite-dimensional dimensional reduction, and the framed rank-generating series by themselves satisfy none of these missing character-identification steps.

The exact tests (11), (15), and (18) make the failure specific. They exclude three direct substitutions without making an unproved claim that every possible coherent DT reformulation must fail. No quantitative estimate of the signed macroscopic-collision entropy follows from the current comparison.
