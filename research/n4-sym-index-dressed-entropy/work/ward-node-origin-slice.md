# Formal origin slice of the complete marked fiber

Near a closed node configuration containing exactly \(k\) copies of the origin, the complete normalized marked complex is formally the rank-\(k\) complex times the ordinary nonzero-axis background. The off-diagonal matrix fields and all normalized mark components meeting a nonzero-axis block disappear after taking the relative central invariants. This is a statement about the full complex, including positive homology.

Consequently the \((\alpha,\beta)\) source component is supported on configurations containing at least \(\max(D(\alpha),D(\beta))\) origins, where \(D\) is the Durfee side. This improves the one-origin support statement for the complete source. It does not provide a global filtration with controlled multiplicities or a uniform Wiener estimate. The derivation below is new and awaits review.

## Formal statement

Let

\[
\mathcal C_{N,r}
=\left(
K_N\otimes U_Y^{\otimes r}\otimes U_X^{\otimes r}
\right)^{GL_N},
\qquad
U_Y=[uV\xrightarrow{Y}V],
\qquad
U_X=[qV^*\xrightarrow{X^*}V^*],
\tag{1}
\]

with \(d\Theta=XY\), as in [the enlarged source construction](ward-node-enlarged-littlewood-source.md).

Fix a closed configuration \(z\in\operatorname{Sym}^N\{xy=0\}\). Write its semisimple representation as

\[
V=U\oplus O\oplus W,
\qquad
\dim U=a,\quad \dim O=k,\quad \dim W=b,
\qquad a+k+b=N.
\tag{2}
\]

The \(U\)-summand consists of the nonzero \(X\)-axis points, \(W\) of the nonzero \(Y\)-axis points, and \(O\) of the \(k\) origins. Repeated nonzero axis points are allowed.

Let \(R_z^{\mathrm{axis}}\) be the completed local ring of
\(\operatorname{Sym}^a\mathbb G_m\times\operatorname{Sym}^b\mathbb G_m\)
at the nonzero-axis configuration. It is an ordinary ring in homological degree zero. Formal completion of the node quotient decomposes as

\[
\widehat{\mathcal B}_{N,z}
\cong
R_z^{\mathrm{axis}}
\widehat\otimes
\widehat{\mathcal B}_{k,0}.
\tag{3}
\]

Here \(0\) on the right denotes the configuration of \(k\) origins. This follows by separating the nonzero support from the origin in the formal symmetric-power neighborhood.

The analogous statement for the complete marked complex is

\[
\boxed{
\widehat{\mathcal C}_{N,z,r}
\simeq
R_z^{\mathrm{axis}}
\widehat\otimes
\widehat{\mathcal C}_{k,0,r}.
}
\tag{4}
\]

The completion on the left means the formal invariant matrix complex at the closed orbit representing \(z\). It can be constructed before taking invariants by completing along that orbit and its invariant formal neighborhood. On homology this is completion of the finite \(\mathcal B_N\)-modules at \(z\). Equation (4) respects the independent \(\mathfrak S_r\times\mathfrak S_r\) actions.

## Matrix normal form

The spectra of the nonzero \(X\)-block and its complementary block are disjoint in the formal neighborhood. The Sylvester map for the off-diagonal change-of-basis directions is therefore invertible. Formal conjugation first puts \(X\) into block diagonal form for \(U\oplus(O\oplus W)\), with an invertible \(U\)-block \(A\).

The \(U\)-row of \(XY\) is then \(A\) times the \(U\)-row of \(Y\). These are regular coordinates, so their Koszul factors contract and the \(U\)-row of \(Y\) is set to zero.

The residual \(Y\)-block on \(O\oplus W\) has disjoint zero and nonzero spectra. A second formal conjugation, now in \(GL(O\oplus W)\), makes it block diagonal with blocks \(G\) and invertible \(B\). The \(W\)-column of the remaining product equations is the \(W\)-column of \(X\) multiplied by \(B\). These are again regular coordinates and their Koszul factors contract.

The surviving matrices have the form

\[
X=
\begin{pmatrix}
A&0&0\\
0&D&0\\
0&E&0
\end{pmatrix},
\qquad
Y=
\begin{pmatrix}
0&0&0\\
F&G&0\\
C&0&B
\end{pmatrix},
\qquad A,B\ \text{invertible}.
\tag{5}
\]

The remaining four blocks of odd generators have differentials

\[
\begin{array}{c|c}
\text{block}&\text{differential}\\ \hline
OO&DG\\
OU&DF\\
WO&EG\\
WU&EF.
\end{array}
\tag{6}
\]

This elimination is a Koszul equivalence. For example, before eliminating the \(W\)-column of \(X\), a relation in the \(U\)-column contains the term \(X_{\bullet W}C\). Subtracting the corresponding \(W\)-column Koszul generator multiplied by \(B^{-1}C\) removes that term. Thus setting the regular coordinates to zero produces exactly (6), including the product \(EF\). The unconstrained coordinate \(C\) remains present at this stage.

## Relative central charge

Use the coordinate-representation convention from [the one-origin support proof](ward-node-connected.md#support-at-the-node-origin). Under the scalar centers of \(GL(U)\) and \(GL(W)\), record the two integer weights. The surviving off-diagonal coordinate generators have weights

\[
\begin{array}{c|c|c}
\text{generator}&\text{coordinate representation}&
(\text{\(U\)-weight},\text{\(W\)-weight})\\ \hline
F&U\otimes O^*&(1,0)\\
E&O\otimes W^*&(0,-1)\\
C&U\otimes W^*&(1,-1).
\end{array}
\tag{7}
\]

The odd generators in the \(OU,WO,WU\) blocks have those same respective weights. The \(A,B,D,G\) coordinates and the \(OO\) odd block have weight zero.

Consequently every monomial involving an off-diagonal generator has either strictly positive \(U\)-weight or strictly negative \(W\)-weight. No surviving generator has the opposite charge needed to cancel it. The formal completion permits nonnegative powers of these off-diagonal coordinates; it does not invert them. The inverse matrices and Sylvester operators used in the elimination have zero relative central weight. Taking the relative central invariant subcomplex therefore removes every off-diagonal coordinate and odd generator from (7).

Without marks, what remains is

\[
\widehat{\mathbb C[A,B]}\otimes K_k,
\qquad d\Theta_{OO}=DG.
\tag{8}
\]

Taking the remaining \(GL(U)\times GL(W)\) invariants supplies the ordinary axis factor \(R_z^{\mathrm{axis}}\).

## Normalized mark

It remains to check the mark complexes before applying the charge argument. In (5), the invertible \(B\)-block contracts from \(U_Y\). The surviving two-step complex is supported on \(U\oplus O\), with matrix

\[
\begin{pmatrix}0&0\\F&G\end{pmatrix}.
\tag{9}
\]

Likewise the invertible \(A^*\)-block contracts from \(U_X\). Its remaining matrix on \(O^*\oplus W^*\) is

\[
\begin{pmatrix}D^*&E^*\\0&0\end{pmatrix}.
\tag{10}
\]

Each surviving \(U\)-component in (9) has relative charge \((1,0)\), and each \(W^*\)-component in (10) has charge \((0,-1)\). The \(O\)-components have charge zero. These charges have the same one-sided signs as (7), so they cannot occur in an invariant tensor together with off-diagonal fields to produce weight zero.

After taking the relative central invariants, (9) and (10) reduce exactly to

\[
[uO\xrightarrow{G}O],
\qquad
[qO^*\xrightarrow{D^*}O^*].
\tag{11}
\]

The contractions are applied identically to every left or right tensor slot. They therefore commute with the independent graded permutations. Equations (8) and (11), followed by the remaining invariants, prove (4).

The argument also applies to finite source alphabets and graded symmetric powers. Thus (4) holds componentwise for every pair of source Schur labels.

## Durfee support

Let \(\mathcal C_{N;\alpha,\beta}\) denote the \(\alpha\boxtimes\beta^*\) multiplicity complex in (1), for \(\alpha,\beta\vdash r\). At rank \(k\), each of the underlying graded vector spaces of the two mark cones has \(k\) even and \(k\) odd dimensions. The graded Schur functor \(S_\alpha\) of such a space is zero unless

\[
\alpha_{k+1}\le k,
\tag{12}
\]

the ordinary \((k,k)\)-hook condition. This is a termwise statement for the Schur complex, not just cancellation of its Euler character. Equivalently, \(D(\alpha)\le k\). The same applies to \(\beta\).

Equation (4) consequently implies

\[
\boxed{
\operatorname{Supp}_{\mathcal B_N}
H_\bullet(\mathcal C_{N;\alpha,\beta})
\subseteq
\{\text{configurations with at least }
\max(D(\alpha),D(\beta))
\text{ origins}\}.
}
\tag{13}
\]

For a nonempty source this includes the previous one-origin support theorem. Degree-zero homology has the stronger length support in [the exact corank decomposition](ward-node-degree-zero-corank.md); positive homology need not satisfy that stronger condition.

The statement (13) is set-theoretic. It does not bound the power of the origin-incidence ideal annihilating the homology, nor identify the module over the reduced incidence locus.

## Quantitative limitation

Equation (4) proves that all nonzero-axis directions contribute one ordinary local background to the complete complex. It also identifies the residual object exactly: the full rank-\(k\) normalized source at the origin, including its extension data and higher homology.

It does not turn that local object into its degree-zero corank quotient or a passive exterior factor. A source-minor chart is a different localization: there the surviving off-diagonal fields can carry canceling charges and produce an enlarged Littlewood complex. Likewise, taking homology before a further derived source fiber can lose cancellations between its homology modules.

Finally, the formal conjugations and contractions use inverses of nonzero spectral blocks. A formal factorization at a fixed nonzero configuration is not a bound on global graded coefficients; the corresponding localized expressions can contain negative parameter degrees. No common convergent background expansion or quantitative global filtration is asserted. Controlling that passage, together with the rank-\(k\) origin complex itself, remains necessary for a subquadratic-rank source estimate.
