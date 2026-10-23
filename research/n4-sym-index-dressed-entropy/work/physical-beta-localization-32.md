# Physical beta deformation and its exceptional divisor

An exactly marginal beta deformation preserves the four-variable index in the question, but its physical SU(\(N\)) scalar equations are **traceless-projected** quantum commutators. They are not the ordinary quantum-affine-three-space equations. This note derives the correct equations and an explicit invariant divisor of degree \(N^2-1\) away from which the scalar F-term Koszul complex is elementary. At the anticommutator point the simple representations have dimension at most two, yet the large nilpotent extension families already found in this batch remain present.

These are exact algebraic reductions of a possible deformation route. No bound for the full index pressure or an interior coefficient window follows here: the remaining problem is on the exceptional divisor and in the derivative and gauge parts of the cohomological complex. In particular, no scalar chiral-ring count or motivic Donaldson–Thomas invariant is substituted for the specified superconformal index.

## Index-preserving deformation

Write the theory in \(\mathcal N=1\) language, with three traceless adjoint chiral fields \(X,Y,Z\). The deformation has superpotential

\[
W_\kappa=h\operatorname{Tr}(XYZ-\kappa XZY),
\qquad \kappa\ne0,
\tag{1}
\]

with the gauge and superpotential couplings restricted to the conformal locus. It preserves the two flavor Cartans in addition to the \(\mathcal N=1\) R symmetry. Thus it retains all fugacities of the original four-variable index. Equivalently, write \(x_i=(pq)^{1/3}u_i\), \(u_1u_2u_3=1\). The three adjoint chirals have R charge \(2/3\), the two independent \(u_i\) are flavor fugacities, and the vector multiplet is unchanged. Their index letter expression is exactly the original \(f\), independently of \(\kappa\).

The beta-deformed index equality is discussed explicitly in [Spiridonov–Vartanov, *Superconformal indices of N=4 SYM field theories*, conclusion](https://archive.mpim-bonn.mpg.de/3670/1/preprint_2010_122.pdf). The distinction between SU(\(N\)) and U(\(N\)) deformations is physical: [Freedman–Gursoy, section 3](https://arxiv.org/pdf/hep-th/0506128) stresses the SU(\(N\)) conformal theory, while [Fokken–Sieg–Wilhelm, equations (2.4)–(2.5)](https://arxiv.org/pdf/1308.4420) displays the trace-subtraction term produced by the SU(\(N\)) adjoint projector.

This changes a cohomological presentation, not the function whose coefficients are being compared with the gravitational target.

## Traceless F-term equation

Let \(P(A)=A-\operatorname{Tr}(A)I/N\). Variation of (1) over traceless fields gives

\[
F_X=P(YZ-\kappa ZY),\qquad
F_Y=P(ZX-\kappa XZ),\qquad
F_Z=P(XY-\kappa YX).
\tag{2}
\]

Consequently the physical critical equations are

\[
\boxed{\begin{aligned}
YZ-\kappa ZY&=\frac{1-\kappa}{N}\operatorname{Tr}(YZ)I,\\
ZX-\kappa XZ&=\frac{1-\kappa}{N}\operatorname{Tr}(ZX)I,\\
XY-\kappa YX&=\frac{1-\kappa}{N}\operatorname{Tr}(XY)I.
\end{aligned}}
\tag{3}
\]

The right sides vanish for the undeformed commutator, but not for a general beta deformation. Replacing (3) by zero right sides discards physical solutions and changes the Koszul complex. For example, at \(N=2\), traceless matrices obey \(\{X,Y\}=\operatorname{Tr}(XY)I\), giving

\[
P(XY-\kappa YX)=\frac{1+\kappa}{2}[X,Y].
\tag{4}
\]

For \(\kappa\ne-1\), the SU(2) scalar critical equations are therefore ordinary commutation equations. At \(\kappa=-1\), the cubic superpotential restricted to three traceless two-by-two matrices is identically zero. These are algebraic checks; the latter degenerate point is not used as a claim about an interacting SU(2) conformal deformation.

## Exact mass determinant

Let \(\mathfrak g=\mathfrak{sl}_N\) and define the linear map

\[
L_X^\kappa:\mathfrak g\longrightarrow\mathfrak g,
\qquad L_X^\kappa(Y)=P(XY-\kappa YX).
\]

Its determinant is a homogeneous conjugation-invariant polynomial in \(X\), of degree \(N^2-1\). If \(X\) is diagonal with eigenvalues \(\lambda_1,\ldots,\lambda_N\), \(\sum_i\lambda_i=0\), then

\[
\boxed{\displaystyle
\Delta_\kappa(X):=\det L_X^\kappa
=\frac{(1-\kappa)^{N-1}}{N}
e_{N-1}(\lambda)
\prod_{i\ne j}(\lambda_i-\kappa\lambda_j).}
\tag{5}
\]

For the off-diagonal matrix units, the eigenvalues are \(\lambda_i-\kappa\lambda_j\). On diagonal traceless matrices, the remaining map is \((1-\kappa)PD\) restricted to \(\mathbf1^\perp\), where \(D=\operatorname{diag}(\lambda_i)\). Its determinant equals

\[
\frac1N\mathbf1^{\mathsf T}\operatorname{adj}(D)\mathbf1
=\frac1N e_{N-1}(\lambda).
\]

Multiplying the two blocks proves (5) on diagonalizable matrices, and hence polynomially on all of \(\mathfrak g\). In particular, for \(N\ge3\) and \(\kappa\ne1\), this polynomial is not identically zero: a generic traceless eigenvalue tuple avoids the finitely many hyperplanes and the nonzero polynomial \(e_{N-1}\). At \(N=2\), \(e_1=0\), as required by (4).

The map \(Z\mapsto P(ZX-\kappa XZ)\) is the transpose of \(L_X^\kappa\) under the trace pairing. It has the same determinant. Therefore, on the principal open set \(\Delta_\kappa(X)\ne0\), equations \(F_Z=F_Y=0\) force \(Y=Z=0\), after which \(F_X=0\) automatically.

The exceptional divisor has an explicit geometric decomposition on the eigenvalue cover:

* Some off-diagonal eigenvalue pair is resonant, \(\lambda_i=\kappa\lambda_j\).
* The diagonal compression is singular, \(e_{N-1}(\lambda)=0\); when every \(\lambda_i\ne0\), this is \(\sum_i\lambda_i^{-1}=0\).

The second component is a consequence of the SU(\(N\)) projection and would be missed by using the full-endomorphism quantum-plane mass matrix.

## Localized Koszul reduction

Set \(A=\mathbb C[\mathfrak g][\Delta_\kappa^{-1}]\), and consider the scalar F-term Koszul complex over \(A[Y,Z]\), with odd generators \(\psi_X,\psi_Y,\psi_Z\) in three adjoint copies and differential

\[
d\psi_X=F_X,\qquad d\psi_Y=F_Y,\qquad d\psi_Z=F_Z.
\]

Because \(L_X^\kappa\) and its transpose are invertible over \(A\), the coordinates of \((F_Y,F_Z)\) are an invertible linear change of the \(2\dim\mathfrak g\) coordinates \((Z,Y)\). They are a regular sequence resolving their common zero locus \(Y=Z=0\). Every coordinate of \(F_X\) lies in their ideal, since it is quadratic in \(Y,Z\). Subtracting the corresponding linear combinations of \(\psi_Y,\psi_Z\) from \(\psi_X\) turns the latter into closed generators. Hence there is a conjugation-equivariant quasi-isomorphism

\[
\boxed{\displaystyle
K(F_X,F_Y,F_Z)[\Delta_\kappa^{-1}]
\simeq A\otimes\Lambda(\mathfrak g^*),}
\tag{6}
\]

with zero differential on the displayed exterior factor. All the maps can be chosen equivariantly using \((L_X^\kappa)^{-1}\). Thus taking reductive gauge invariants preserves this statement.

This is a useful localization of the **scalar F-term complex**, not an identification of the full superconformal-index complex. Gauge syzygies, field-strength letters, and both derivative towers have not been removed by (6). Furthermore, inverting a positive-degree invariant destroys finite-dimensionality of individual original charge sectors in general. One cannot take the charge Hilbert series of the localized algebra and substitute it for the original index.

The degree \(N^2-1\) in (5) is macroscopic in the problem's normalization. Thus treating the exceptional divisor as a correction at bounded charge is also unjustified.

## Clifford point and the extension family

At \(\kappa=-1\), (3) says that every pairwise anticommutator is central. It follows that each square is central too; for example,

\[
[X^2,Y]=X\{X,Y\}-\{X,Y\}X=0.
\]

On a finite-dimensional simple module over \(\mathbb C\), all six symmetric products are scalar by Schur's lemma. The representation consequently factors through a three-generator Clifford algebra with a fixed quadratic form. Its semisimple quotient has simple modules of dimension at most two, including when the quadratic form is degenerate. This gives an exact description of the possible simple-block sizes at this deformation point.

It does not bound the non-semisimple representation scheme. For the embedding from [the shifted-jet dimension calculation](ward-native-shifted-jet-dimension-obstruction-32.md), set \(a=b=1\) in that note's notation, so that all three cyclic quantum-commutation ratios equal the present \(\kappa\). Use its strictly three-step blocks of sizes \((s,2s,s)\), at rank \(N=4s\). These matrices are traceless and nilpotent, and every pair product has trace zero. Their ordinary quantum-affine-three-space relations therefore imply (3) without modification. This gives the large family in the physical SU(\(4s\)) critical locus, including the Clifford point. Zero direct summands give compatible traceless embeddings at larger ranks; the appended nonzero \(X\)-eigenvalue lines used in the other note's general-rank dimension argument are not used here, and that general-rank dimension bound is not transferred to SU(\(N\)) by this paragraph. The large nilpotent extensions are compatible with the small dimensions of their simple constituents.

Thus the deformation isolates two mathematically different tasks: elementary localization off \(\Delta_\kappa=0\), and genuinely large derived geometry on that divisor. The latter cannot be replaced by a sum over simple modules.

## Donaldson–Thomas scope

[Cazzaniga–Morrison–Pym–Szendrői](https://arxiv.org/abs/1510.08116) compute motivic Donaldson–Thomas series for the ordinary Jacobian algebra of \(XYZ-\kappa XZY\), with full-endomorphism F-term equations and a vanishing-cycle observable. Their series changes at roots of unity. The physical four-variable superconformal index remains unchanged along the exactly marginal deformation.

There are therefore two independent dictionary requirements before those product formulas could imply an index bound: account for the SU(\(N\)) projection in (3), and relate the motivic vanishing-cycle invariant to the original charge-refined signed Euler trace with its derivative and gauge sectors. No such comparison or domination was established in this batch.

The resulting research target is concrete: control the original graded cohomology supported on the explicit degree-\(N^2-1\) divisor, including its nilpotent extension families, while retaining the complete derivative and gauge complex. The present localization theorem provides no interior entropy inequality by itself.
